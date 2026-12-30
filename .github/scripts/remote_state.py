"""CAS checkpoints independent of the final, best-effort source archive push."""
import base64
import json
import os
from pathlib import Path
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BRANCH = 'delivery-state'
BOOTSTRAP = 'confirmed-absent'
# The Contents API does not guarantee read-after-write visibility: a GET
# issued seconds after a checkpoint PUT can still return the previous blob.
# Poll briefly before declaring a genuine concurrent writer; a mismatch
# that persists past the window is still refused (CAS safety preserved).
CAS_RETRIES = 5
CAS_DELAYS = (1, 2, 4, 8, 16)
API_RETRIES = 3
API_DELAYS = (1, 2, 4)
RETRYABLE_HTTP = (403, 429, 500, 502, 503, 504)
# The checkpoint carries only service/delivery state. Observation snapshots
# and cached analyses are bulky history: they live in the bot-state archive
# (data/state.json, pushed as plain git at the end of a run) and are merged
# back on restore. PUT-ing the whole history on every message made
# checkpoint saves fail with HTTP 403/504 once the state grew past ~19 MB.
# If the end-of-run archive push is lost (runner killed between the last
# acknowledgement checkpoint and the push), that run's snapshot/analysis
# additions roll back to the previous archive generation; delivery-critical
# keys are checkpointed independently and unaffected.
BULKY_KEYS = ('snapshots',)
BULKY_EDITION_KEYS = ('analyses',)


def strip_for_checkpoint(value):
    result = dict(value)
    for key in BULKY_KEYS:
        result.pop(key, None)
    editions = result.get('editions')
    if isinstance(editions, dict):
        result['editions'] = {key: item for key, item in editions.items()
                              if key not in BULKY_EDITION_KEYS}
    return result


def merge_checkpoint(archive, checkpoint):
    result = dict(archive)
    for key, value in checkpoint.items():
        if (key == 'editions' and isinstance(value, dict)
                and isinstance(result.get('editions'), dict)):
            merged = dict(result['editions'])
            merged.update(value)
            result[key] = merged
        else:
            result[key] = value
    return result


def fetch_merged_state():
    """(state, checkpoint blob sha) with the slim checkpoint merged over the
    bot-state archive; (None, None) when no checkpoint exists yet."""
    key = os.environ.get('DELIVERY_STATE_KEY', 'weekly-gh-digest.json')
    if '/' in key or key in ('', '.', '..'):
        raise RuntimeError('Checkpoint key must be a filename')
    remote = api('/contents/' + urllib.parse.quote(key, safe='') + '?ref=' + BRANCH)
    if remote is None:
        return None, None
    archive_remote = api('/contents/data/state.json?ref=bot-state')
    if archive_remote is None:
        raise RuntimeError('Archive state unavailable')
    archive = json.loads(decode(archive_remote))
    if not isinstance(archive, dict):
        raise RuntimeError('Invalid archive state')
    return merge_checkpoint(archive, json.loads(decode(remote))), remote['sha']


def receipt(path):
    return Path(str(path) + '.remote-sha')


def remember(path, sha):
    if not isinstance(sha, str) or not sha:
        raise RuntimeError('Checkpoint response omitted the committed blob')
    destination = receipt(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = Path(str(destination) + '.tmp')
    temporary.write_text(sha)
    temporary.replace(destination)


def _retry_delay(error, attempt):
    headers = getattr(error, 'headers', None) or getattr(error, 'hdrs', None)
    retry_after = headers.get('Retry-After') if headers else None
    if retry_after is not None:
        try:
            return min(float(retry_after), 60.0)
        except (TypeError, ValueError):
            pass
    return API_DELAYS[min(attempt, len(API_DELAYS) - 1)]


def api(endpoint, method='GET', payload=None):
    request = urllib.request.Request(
        'https://api.github.com/repos/' + os.environ['GITHUB_REPOSITORY'] + endpoint,
        data=None if payload is None else json.dumps(payload).encode(), method=method,
        headers={'Authorization': 'Bearer ' + os.environ['GH_TOKEN'],
                 'Accept': 'application/vnd.github+json', 'X-GitHub-Api-Version': '2022-11-28'},
    )
    for attempt in range(API_RETRIES + 1):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 404 and method == 'GET':
                return None
            # Only GETs are retried on HTTP errors: a retried PUT with the
            # pre-write sha would conflict with the write it repeats.
            if (method == 'GET' and error.code in RETRYABLE_HTTP
                    and attempt < API_RETRIES):
                time.sleep(_retry_delay(error, attempt))
                continue
            raise RuntimeError(f'Checkpoint API failed: HTTP {error.code}') from None
        except (urllib.error.URLError, TimeoutError):
            if attempt < API_RETRIES:
                time.sleep(API_DELAYS[min(attempt, len(API_DELAYS) - 1)])
                continue
            raise RuntimeError('Checkpoint API connection failed') from None


def decode(remote):
    # Contents responses omit content beyond 1 MiB; the blob API supports it.
    if remote.get('encoding') == 'none':
        remote = api('/git/blobs/' + remote['sha'])
    content = base64.b64decode(''.join(remote['content'].split()), validate=True)
    if not isinstance(json.loads(content), dict):
        raise RuntimeError('Invalid checkpoint state')
    return content


def main():
    operation, local_file = sys.argv[1:]
    path = Path(local_file)
    key = os.environ['DELIVERY_STATE_KEY']
    if '/' in key or key in ('', '.', '..'):
        raise RuntimeError('Checkpoint key must be a filename')
    endpoint = '/contents/' + urllib.parse.quote(key, safe='')
    remote = api(endpoint + '?ref=' + BRANCH)
    content = None if remote is None else decode(remote)
    if operation == 'restore':
        if remote is None:
            if api('/git/ref/heads/' + BRANCH) is not None:
                raise RuntimeError('Existing checkpoint branch has no state')
            if api('') is None:
                raise RuntimeError('Repository unavailable; cannot establish initial state')
            remember(path, BOOTSTRAP)
            sys.exit(3)
        archive = {}
        if path.exists():
            raw = path.read_bytes()
            if not raw.strip():
                raise RuntimeError('Invalid archive state')
            archive = json.loads(raw)
            if not isinstance(archive, dict):
                raise RuntimeError('Invalid archive state')
        merged = merge_checkpoint(archive, json.loads(content))
        path.parent.mkdir(parents=True, exist_ok=True)
        temporary = Path(str(path) + '.tmp')
        temporary.write_bytes(json.dumps(merged).encode())
        temporary.replace(path)
        remember(path, remote['sha'])
        return
    if operation != 'save':
        raise RuntimeError('Unknown checkpoint operation')
    expected = receipt(path).read_text()
    attempts = 0
    while not ((remote is None and expected == BOOTSTRAP)
               or (remote is not None and remote['sha'] == expected)):
        if attempts >= CAS_RETRIES:
            raise RuntimeError('Checkpoint changed since restore; refusing stale state')
        time.sleep(CAS_DELAYS[min(attempts, len(CAS_DELAYS) - 1)])
        attempts += 1
        remote = api(endpoint + '?ref=' + BRANCH)
        content = None if remote is None else decode(remote)
    local = json.loads(path.read_bytes())
    if not isinstance(local, dict):
        raise RuntimeError('Invalid local checkpoint state')
    local = json.dumps(strip_for_checkpoint(local)).encode()
    if remote is None:
        if api('/git/ref/heads/' + BRANCH) is not None:
            raise RuntimeError('Existing checkpoint branch has no state')
        repository = api('')
        head = api('/git/ref/heads/' + repository['default_branch'])
        api('/git/refs', 'POST', {'ref': 'refs/heads/' + BRANCH, 'sha': head['object']['sha']})
    if local == content:
        return
    payload = {'message': 'Checkpoint delivery progress', 'branch': BRANCH,
               'content': base64.b64encode(local).decode()}
    if remote is not None:
        payload['sha'] = remote['sha']
    response = api(endpoint, 'PUT', payload)
    remember(path, response.get('content', {}).get('sha'))


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'Delivery checkpoint failed: {error}', file=sys.stderr)
        sys.exit(1)
