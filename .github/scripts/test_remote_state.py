"""Recovery and stale-writer contracts with no external network calls."""
import base64
import importlib.util
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
import urllib.error

spec = importlib.util.spec_from_file_location('remote_state', Path(__file__).with_name('remote_state.py'))
state = importlib.util.module_from_spec(spec)
spec.loader.exec_module(state)


def remote(value=None, sha='blob-sha'):
    value = {'cursor': 1} if value is None else value
    return {'content': base64.b64encode(json.dumps(value).encode()).decode(), 'sha': sha}


class RemoteStateTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name) / 'state.json'
        env = patch.dict(os.environ, {'DELIVERY_STATE_KEY': 'bot.json',
            'GITHUB_REPOSITORY': 'test/repo', 'GH_TOKEN': 'TEST'})
        env.start()
        self.addCleanup(env.stop)

    def operation(self, operation):
        with patch.object(sys, 'argv', ['remote_state.py', operation, str(self.path)]):
            state.main()

    def test_only_confirmed_absence_permits_migration(self):
        with patch.object(state, 'api', side_effect=[None, None, {'default_branch': 'main'}]):
            with self.assertRaises(SystemExit) as result:
                self.operation('restore')
            self.assertEqual(result.exception.code, 3)
        self.assertEqual(state.receipt(self.path).read_text(), state.BOOTSTRAP)
        for responses in ([None, {'object': {'sha': 'existing'}}], [None, None, None]):
            with patch.object(state, 'api', side_effect=responses):
                with self.assertRaises(RuntimeError): self.operation('restore')

    def test_network_auth_and_corruption_fail_closed(self):
        for error in (urllib.error.URLError('offline'),
                      urllib.error.HTTPError('https://invalid', 403, 'denied', {}, None),
                      TimeoutError()):
            with patch.object(state.time, 'sleep'), \
                    patch.object(state.urllib.request, 'urlopen', side_effect=error):
                with self.assertRaises(RuntimeError): self.operation('restore')
        for value in ([], 'not state'):
            with patch.object(state, 'api', return_value=remote(value)):
                with self.assertRaises(RuntimeError): self.operation('restore')
        self.assertFalse(self.path.exists())

    def test_stale_writer_and_missing_receipt_cannot_overwrite(self):
        with patch.object(state, 'api', return_value=remote()): self.operation('restore')
        for value in (None, remote({'newer': True}, 'new-sha')):
            with patch.object(state.time, 'sleep'), \
                    patch.object(state, 'api', return_value=value) as api:
                with self.assertRaisesRegex(RuntimeError, 'changed since restore'): self.operation('save')
                # Initial GET plus every CAS poll, then refusal.
                self.assertEqual(api.call_count, 1 + state.CAS_RETRIES)
        state.receipt(self.path).unlink()
        with patch.object(state, 'api', return_value=remote()):
            with self.assertRaises(FileNotFoundError): self.operation('save')

    def test_cas_mismatch_settles_when_read_after_write_lags(self):
        with patch.object(state, 'api', return_value=remote()): self.operation('restore')
        self.path.write_text(json.dumps({'cursor': 2}))
        responses = [remote({'newer': True}, 'stale-read'), remote(), {'content': {'sha': 'saved'}}]
        with patch.object(state.time, 'sleep'), patch.object(state, 'api', side_effect=responses):
            self.operation('save')
        self.assertEqual(state.receipt(self.path).read_text(), 'saved')

    def test_transient_http_errors_on_get_are_retried(self):
        class FakeResponse:
            def __enter__(self): return self
            def __exit__(self, *args): return False
            def read(self): return b'{"sha": "blob-sha", "content": ""}'

        errors = [urllib.error.HTTPError('https://invalid', 503, 'busy', {}, None),
                  urllib.error.HTTPError('https://invalid', 429, 'slow down',
                                         {'Retry-After': '0'}, None)]
        with patch.object(state.time, 'sleep'), \
                patch.object(state.urllib.request, 'urlopen',
                             side_effect=[*errors, FakeResponse()]):
            self.assertEqual(state.api('/contents/x?ref=delivery-state')['sha'], 'blob-sha')

    def test_intent_and_ack_use_previous_blob_and_update_receipt(self):
        with patch.object(state, 'api', return_value=remote()): self.operation('restore')
        self.path.write_text(json.dumps({'awaiting_ack': True}))
        with patch.object(state, 'api', side_effect=[remote(), {'content': {'sha': 'intent'}}]) as api:
            self.operation('save')
            payload = api.call_args.args[2]
            self.assertEqual(payload['sha'], 'blob-sha')
            self.assertTrue(json.loads(base64.b64decode(payload['content']))['awaiting_ack'])
        self.assertEqual(state.receipt(self.path).read_text(), 'intent')
        intent = remote({'awaiting_ack': True}, 'intent')
        self.path.write_text(json.dumps({'cursor': 2, 'awaiting_ack': False}))
        with patch.object(state, 'api', side_effect=[intent, RuntimeError('conflict')]):
            with self.assertRaises(RuntimeError): self.operation('save')
        self.path.unlink()
        with patch.object(state, 'api', return_value=intent): self.operation('restore')
        self.assertTrue(json.loads(self.path.read_text())['awaiting_ack'])

    def test_unchanged_state_skips_write(self):
        with patch.object(state, 'api', return_value=remote()) as api:
            self.operation('restore')
            api.reset_mock()
            self.operation('save')
            self.assertEqual(api.call_count, 1)

    def test_save_strips_bulky_history_and_restore_merges_archive(self):
        archive = {'cursor': 1, 'snapshots': [{'full_name': 'org/old'}],
                   'editions': {'version': 1, 'daily_covered': {'org/old': '2026-01-01'},
                                'analyses': {'org/old': {'description': 'cached'}}}}
        self.path.write_text(json.dumps(archive))
        slim = {'cursor': 2, 'covered': {'org/new': '2026-01-02'},
                'sent_slots': {'daily:2026-01-02': True}, 'delivery_progress': {},
                'llm_daily_requests': {'2026-01-02': 3},
                'uncertain_delivery': 'chat/issue/chunk-00',
                'editions': {'version': 1, 'daily_covered': {'org/new': '2026-01-02'},
                             'daily_retry_at': {'org/new': '2026-01-03T00:00:00Z'}}}
        with patch.object(state, 'api', return_value=remote(slim)):
            self.operation('restore')
        merged = json.loads(self.path.read_text())
        self.assertEqual(merged['cursor'], 2)
        self.assertEqual(merged['snapshots'], archive['snapshots'])
        self.assertEqual(merged['editions']['analyses'], archive['editions']['analyses'])
        self.assertEqual(merged['editions']['daily_covered'], {'org/new': '2026-01-02'})
        merged['cursor'] = 3
        self.path.write_text(json.dumps(merged))
        with patch.object(state, 'api', side_effect=[remote(slim), {'content': {'sha': 'saved'}}]) as api:
            self.operation('save')
            saved = json.loads(base64.b64decode(api.call_args.args[2]['content']))
        self.assertNotIn('snapshots', saved)
        self.assertNotIn('analyses', saved['editions'])
        self.assertEqual(saved['cursor'], 3)
        for key in ('covered', 'sent_slots', 'delivery_progress',
                    'llm_daily_requests', 'uncertain_delivery'):
            self.assertIn(key, saved)
        self.assertIn('daily_retry_at', saved['editions'])
        self.assertEqual(state.receipt(self.path).read_text(), 'saved')
        # The local archive state keeps the bulky history for the archive push.
        self.assertIn('snapshots', json.loads(self.path.read_text()))

    def test_legacy_full_checkpoint_restores_wholesale(self):
        full = {'cursor': 1, 'snapshots': [{'full_name': 'org/legacy'}],
                'editions': {'analyses': {'org/legacy': {'description': 'cached'}}}}
        self.path.write_text(json.dumps(
            {'cursor': 0, 'snapshots': [{'full_name': 'org/archive'}]}))
        with patch.object(state, 'api', return_value=remote(full)):
            self.operation('restore')
        restored = json.loads(self.path.read_text())
        self.assertEqual(restored['cursor'], 1)
        self.assertEqual(restored['snapshots'], full['snapshots'])
        self.assertEqual(restored['editions']['analyses'], full['editions']['analyses'])

    def test_unchanged_service_state_skips_write_despite_bulky_history(self):
        self.path.write_text(json.dumps({'cursor': 1, 'snapshots': [{'big': 'x' * 100}]}))
        with patch.object(state, 'api', return_value=remote({'cursor': 1})) as api:
            self.operation('restore')
            api.reset_mock()
            self.operation('save')
            self.assertEqual(api.call_count, 1)

    def test_corrupt_archive_fails_closed_on_restore(self):
        for content in ('   ', '[]', 'not json'):
            self.path.write_text(content)
            with patch.object(state, 'api', return_value=remote()):
                with self.assertRaises(Exception): self.operation('restore')

    def test_pretty_local_file_with_unchanged_service_state_skips_write(self):
        with patch.object(state, 'api', return_value=remote({'cursor': 1})):
            self.operation('restore')
        self.path.write_text(json.dumps(
            {'cursor': 1, 'snapshots': [{'big': 'x' * 100}]}, indent=2))
        with patch.object(state, 'api', return_value=remote({'cursor': 1})) as api:
            self.operation('save')
            self.assertEqual(api.call_count, 1)

    def test_fetch_merged_state_merges_archive_under_checkpoint(self):
        slim = {'cursor': 2, 'editions': {'daily_covered': {'org/new': '2026-01-02'}}}
        archive = {'cursor': 1, 'snapshots': [{'full_name': 'org/old'}],
                   'editions': {'analyses': {'org/old': {'description': 'cached'}}}}
        with patch.object(state, 'api', side_effect=[remote(slim), remote(archive)]) as api:
            merged, sha = state.fetch_merged_state()
        self.assertEqual(sha, 'blob-sha')
        self.assertEqual([call.args[0] for call in api.call_args_list],
                         ['/contents/bot.json?ref=delivery-state',
                          '/contents/data/state.json?ref=bot-state'])
        self.assertEqual(merged['cursor'], 2)
        self.assertEqual(merged['snapshots'], archive['snapshots'])
        self.assertEqual(merged['editions']['analyses'], archive['editions']['analyses'])
        with patch.object(state, 'api', return_value=None) as api:
            self.assertEqual(state.fetch_merged_state(), (None, None))
            self.assertEqual(api.call_count, 1)
        with patch.object(state, 'api', side_effect=[remote(slim), None]):
            with self.assertRaises(RuntimeError): state.fetch_merged_state()
        with patch.dict(os.environ):
            os.environ.pop('DELIVERY_STATE_KEY', None)
            with patch.object(state, 'api', side_effect=[remote(slim), remote(archive)]) as api:
                state.fetch_merged_state()
            self.assertEqual(api.call_args_list[0].args[0],
                             '/contents/weekly-gh-digest.json?ref=delivery-state')

    def test_large_state_uses_blob_api_and_keeps_contents_sha(self):
        with patch.object(state, 'api', side_effect=[{'sha': 'large', 'encoding': 'none'}, remote()]) as api:
            self.operation('restore')
            self.assertEqual(api.call_args.args, ('/git/blobs/large',))
            self.assertEqual(state.receipt(self.path).read_text(), 'large')


if __name__ == '__main__': unittest.main()
