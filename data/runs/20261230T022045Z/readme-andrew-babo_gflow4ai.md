<div align="center">

<img src="docs/assets/banner.en.jpg" alt="GFlow4AI — GFlow for AI Agents. A Windows creative studio your agent can drive." width="100%" />

# GFlow4AI

### GFlow for AI Agents.

GFlow4AI is a free, open-source Windows app that turns your own Google Flow accounts into a creative studio — a prompt box, a durable queue and a local library — and lets Claude, ChatGPT, Cursor or any MCP or REST agent make images and videos with it.

[**Website**](https://gflow4ai.andrewbabo.com) ·
[**Features**](https://gflow4ai.andrewbabo.com/features) ·
[**Download**](https://gflow4ai.andrewbabo.com/download) ·
[**Guide**](https://gflow4ai.andrewbabo.com/docs) ·
[**For agents**](https://gflow4ai.andrewbabo.com/agents) ·
[Changelog](CHANGELOG.md) ·
[Tiếng Việt](docs/README-vi.md)

![license MIT](https://img.shields.io/badge/license-MIT-0C8054?style=flat-square)
![version 0.5.15 · public beta](https://img.shields.io/badge/version-0.5.15%20%C2%B7%20public%20beta-E0704F?style=flat-square)
![Windows 10 / 11 x64](https://img.shields.io/badge/Windows-10%20%2F%2011%20x64-1A50D7?style=flat-square)
[![CI](https://github.com/andrew-babo/gflow4ai/actions/workflows/ci.yml/badge.svg)](https://github.com/andrew-babo/gflow4ai/actions/workflows/ci.yml)
![MCP 14 tools](https://img.shields.io/badge/MCP-14%20tools-0C8054?style=flat-square)
![tests 700+](https://img.shields.io/badge/tests-700%2B-0C8054?style=flat-square)
![interface English · Tiếng Việt](https://img.shields.io/badge/interface-English%20%C2%B7%20Ti%E1%BA%BFng%20Vi%E1%BB%87t-5F5A52?style=flat-square)

</div>

> GFlow4AI is in public beta. **Independent of Google:** it is not an official Google product, is not sponsored or endorsed by Google, and grants no Flow access or credits. Google Flow, Veo and Gemini are Google products. The app drives *your own* signed-in Google account; following Google's terms is your responsibility, and Google may restrict accounts that use automation.

**0.5.15 (29 Dec 2026):** installer and portable ZIP with SHA-256 on the [download page](https://gflow4ai.andrewbabo.com/download).

## One request, start to finish

<img src="docs/assets/demo-create.en.gif" alt="Four real screenshots of GFlow4AI: writing a video prompt, the queue, a finished turn with follow-up actions, the local library" width="100%" />

You describe a scene — or your agent does. The request becomes a job in a queue that survives restarts; a free profile picks it up, GFlow4AI creates it in Google Flow through that profile's real Chrome, and the finished image or video is downloaded into a library on your disk.

## Quick start

1. **Install.** Windows 10 / 11 x64 with Google Chrome installed: run the installer from the [download page](https://gflow4ai.andrewbabo.com/download). It is unsigned for now: **More info → Run anyway**, and compare the SHA-256 shown on the page. [Step by step](https://gflow4ai.andrewbabo.com/docs/install).
2. **Add a profile.** Open **Profiles → Add profile**, give it a name and, if you want, a proxy. One profile = one Google account = its own Chrome. [Add a profile](https://gflow4ai.andrewbabo.com/docs/add-profile).
3. **Sign in to Google.** Click **Sign in to Google**, sign in inside the normal Chrome window that opens, then click **Done**. The app checks the session and closes Chrome. [Sign in](https://gflow4ai.andrewbabo.com/docs/sign-in-google).
4. **Create something.** In **Studio**, type a prompt, choose Image or Video and the model, and send. [Create a video](https://gflow4ai.andrewbabo.com/docs/create-video).
5. **Connect your agent (optional).** Open **Settings → API & agent**, turn the server on and create a key (`fsk_…`, shown once). Point an MCP agent at the address below, or use REST. [Setup for each agent](https://gflow4ai.andrewbabo.com/agents).

```json
{
  "mcpServers": {
    "gflow4ai": {
      "type": "http",
      "url": "http://127.0.0.1:47831/mcp",
      "headers": { "Authorization": "Bearer fsk_…" }
    }
  }
}
```

```text
# then, in plain words, to the connected agent
Check GFlow4AI's status, then make a 3-second 360p video of a paper boat floating down a rainy street. Wait for it and tell me where the file is.
```

## How it fits together

<img src="docs/assets/how-it-fits.en.jpg" alt="You ask your agent in plain words; the agent reaches GFlow4AI on your PC over MCP or REST; GFlow4AI works through your own Flow accounts; files are saved on your disk" width="100%" />

```text
  You ──▶ your agent (Claude · ChatGPT · Cursor · Codex · n8n · a script)
                 │   MCP · REST                 asks in plain words
                 ▼
        ┌────────────────────────────┐   profiles, queue, characters, library,
        │  GFlow4AI on your Windows  │   keys and logs stay on your disk
        └────────────────────────────┘
           │            │            │      one profile = one Google account,
       Profile A    Profile B    Profile C  its own real Chrome and its own proxy
           └────────────┴────────────┘
                 ▼
            Google Flow  (does the generating, with that account's own credits)
```

There is no GFlow4AI account, no server of ours in the middle and no telemetry — the only call to our website checks whether a newer version exists. The app keeps its data in `%APPDATA%\Flow Studio` (the folder and `FlowStudio.exe` keep their earlier name so existing profiles are not broken). Google, your proxy provider if you use one, and the company behind your agent still process what you send them.

## What you can do

| | |
| --- | --- |
| **Images and videos** | Text to image, text to video, video from a first or last frame, video from ingredient images, with the Flow models your account offers. Tested in December 2026 with Nano Banana 2 Lite / 2.1 / 3, Omni 1.2 Flash (3–15 s, 360p or 720p) and Veo 3.1 Lite. |
| **Follow-ups** | Extend a finished video by 4 seconds, edit it with a prompt, make a higher-resolution copy, or edit a video from your computer. |
| **A queue, not a juggling act** | Batch prompts, rotate across profiles, pause, cancel, retry. A job Flow already accepted is never submitted twice — after a crash the app only reads status and downloads. |
| **Separate accounts, one workspace** | Every profile is a real Chrome with its own data folder and optional proxy (HTTP, HTTPS or SOCKS5). If the proxy fails, Chrome does not open, so your real IP is not exposed. |
| **Watch every browser** | A wall of live screens for all running profiles; open one to click, type and scroll inside the app. |
| **Characters and voices** | Keep portraits and voice choices on your computer; the app rebuilds the character in each profile's Flow when it is first needed. |
| **Credit guards** | An estimate before you send, Flow's own price read back just before the click, and a cap per job and per day. Over the cap, the job stops with 0 credits spent. |
| **Logo removal** | Optionally removes the visible Gemini logo from downloaded files on your own PC; the original is always kept. |
| **English and Vietnamese** | Full interface and a built-in offline guide in both. Flow itself is recognised by icons and layout, not words, so accounts in other languages work too. |

[All features →](https://gflow4ai.andrewbabo.com/features)

## Let Flow work. Let Chrome rest.

<img src="docs/assets/chrome-rests.jpg" alt="A sleeping moon mascot on a closed laptop while a star mascot carries a film strip and a photo into a folder" width="100%" />

Twenty signed-in accounts should not mean twenty open browsers.

- **After signing in**, Done checks the session and leaves Chrome closed.
- **After work**, a profile's Chrome closes 15 seconds after its last job and after 10 unused minutes; both are settings. It reopens when new work arrives.
- **While Flow renders**, you can choose *Keep Flow open* (default), *Chrome resting*, or *Chrome off*: once Flow has accepted a supported video job, the app closes that profile's Chrome, asks Flow for the status through the profile's own proxy, and downloads the result. [Which jobs are supported](https://gflow4ai.andrewbabo.com/docs/chrome-off-waiting).

## What your agent can do

<img src="docs/assets/demo-agent.en.gif" alt="Three real screenshots of Settings → API & agent: turning the API on and creating a key, the per-agent setup, remote access" width="100%" />

The API is off until you turn it on, listens only on `127.0.0.1`, and every agent gets its own key. A key sees only the jobs, files and references it created, can carry a daily credit cap, and is limited to 60 requests a minute. Websites calling from a browser are always rejected.

Two ways in: [MCP](https://gflow4ai.andrewbabo.com/docs/mcp-setup) at `/mcp` with 14 tools, and [REST](https://gflow4ai.andrewbabo.com/docs/rest-api) under `/v1` with an OpenAPI 3.1 file at `/v1/openapi.json`.

Scopes build on each other: `read` (see and download) → `generate` (upload references, create and cancel) → `characters` (create and edit shared characters).

| To do this | MCP | REST |
| --- | --- | --- |
| See profiles, queue and credits | `flow_status` | `GET /v1/status` |
| List models and measured prices | `flow_models` | `GET /v1/models` |
| Upload a reference image or video | `flow_upload_reference` | `POST /v1/references` |
| Make an image or a video | `flow_generate` | `POST /v1/jobs` |
| Wait for the result | `flow_wait_job` | `GET /v1/jobs/{id}/wait` |
| Extend, edit or upscale a video | `flow_extend_video` · `flow_edit_video` · `flow_upscale` | `POST /v1/outputs/{id}/extend` · `edit` · `upscale` |
| Download a result | — (the job result carries the file) | `GET /v1/outputs/{id}/content` |
| Use a character with a voice | `flow_list_characters` · `flow_create_character` · `flow_list_voices` | `GET /v1/characters` · `GET /v1/voices` |
| Cancel | `flow_cancel_job` | `POST /v1/jobs/{id}/cancel` |

Every create call carries a `request_id` (MCP) or an `Idempotency-Key` (REST): retrying with the same key returns the same job instead of spending credits again.

Guides for [Claude Code](https://gflow4ai.andrewbabo.com/agents/claude-code), [Cursor](https://gflow4ai.andrewbabo.com/agents/cursor), [Codex](https://gflow4ai.andrewbabo.com/agents/codex), [GitHub Copilot](https://gflow4ai.andrewbabo.com/agents/vscode-copilot), [n8n](https://gflow4ai.andrewbabo.com/agents/n8n), [Gemini CLI](https://gflow4ai.andrewbabo.com/agents/gemini-cli) and [more](https://gflow4ai.andrewbabo.com/agents). For machines: [llms.txt](https://gflow4ai.andrewbabo.com/llms.txt) and the agent guide you can download from the same Settings tab.

## Remote access for cloud agents

Claude.ai, ChatGPT and other agents that run in the cloud cannot reach `127.0.0.1`. From 0.5.12, **Settings → API & agent → Remote access** publishes the same API through a Cloudflare tunnel that the app starts and stops itself — no port is opened on your PC.

| Mode | What you get |
| --- | --- |
| **Off** (default) | Only programs on this PC can connect. |
| **Cloudflare quick link** | A temporary `https://….trycloudflare.com` address, no Cloudflare account needed; it changes every time you turn it on. |
| **Your own domain** | A fixed address through your Cloudflare Tunnel token. |

- A key works remotely only if you switched on **Remote use** for it.
- Cloud agents connect with **OAuth**: paste the `…/mcp` address into the agent, and on the approval page paste a key that allows remote use. **Connected apps** lists every app and disconnects any of them at once.
- Remote calls cannot read file paths on your PC; results come back as signed download links valid for 1 hour, and the activity log marks remote calls with masked IPs.
- It works only while your PC and the app are on.

[Remote access](https://gflow4ai.andrewbabo.com/docs/remote-access) · [Your own domain](https://gflow4ai.andrewbabo.com/docs/remote-domain) · [Security](https://gflow4ai.andrewbabo.com/docs/remote-security)

## Screenshots

The real app interface with labelled sample data; proxy addresses, IPs, emails, keys and paths are blurred.

<table>
  <tr>
    <td width="50%"><img src="docs/assets/shots/studio-home.en.webp" alt="Studio — past turns above, the prompt box below." width="100%" /></td>
    <td width="50%"><img src="docs/assets/shots/composer-settings.en.webp" alt="Model and settings — model, way, quality, length, ratio and outputs." width="100%" /></td>
  </tr>
  <tr>
    <td align="center"><b>Studio</b> — past turns above, the prompt box below.</td>
    <td align="center"><b>Model and settings</b> — model, quality, length, ratio, outputs.</td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/assets/shots/queue-list.en.webp" alt="Queue — every job, its stage and its profile." width="100%" /></td>
    <td width="50%"><img src="docs/assets/shots/library-grid.en.webp" alt="Library — everything you made, on your disk." width="100%" /></td>
  </tr>
  <tr>
    <td align="center"><b>Queue</b> — every job, its stage and its profile.</td>
    <td align="center"><b>Library</b> — everything you made, on your disk.</td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/assets/shots/profiles-list.en.webp" alt="Profiles — session, Chrome and proxy status per account." width="100%" /></td>
    <td width="50%"><img src="docs/assets/shots/browsers-wall.en.webp" alt="Browsers — every running profile live at once." width="100%" /></td>
  </tr>
  <tr>
    <td align="center"><b>Profiles</b> — session, Chrome and proxy status per account.</td>
    <td align="center"><b>Browsers</b> — every running profile live at once.</td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/assets/shots/viewer.en.webp" alt="Live viewer — watch and control one profile's Chrome." width="100%" /></td>
    <td width="50%"><img src="docs/assets/shots/characters-list.en.webp" alt="Characters — portraits and voices kept on this PC." width="100%" /></td>
  </tr>
  <tr>
    <td align="center"><b>Live viewer</b> — watch and control one profile's Chrome.</td>
    <td align="center"><b>Characters</b> — portraits and voices kept on this PC.</td>
  </tr>
  <tr>
    <td width="50%"><img src="docs/assets/shots/output-menu.en.webp" alt="Follow-ups — extend, edit or upscale a finished video." width="100%" /></td>
    <td width="50%"><img src="docs/assets/shots/settings-api-remote.en.webp" alt="Remote access — quick link or your own domain." width="100%" /></td>
  </tr>
  <tr>
    <td align="center"><b>Follow-ups</b> — extend, edit or upscale a finished video.</td>
    <td align="center"><b>Remote access</b> — quick link or your own domain.</td>
  </tr>
</table>

## What we measured

| | What | Conditions |
| --- | --- | --- |
| **43 / 43** | Windows self-test steps passed | The exact 0.5.15 release package on a Windows Server 2019 machine, 168 seconds, including 3 logo-removal videos (29/12/2026). Run it yourself: `FlowStudio.exe --self-test=C:\report`. |
| **913 → 64 MiB** | memory of app + Chrome while a video renders | *Chrome off* waiting, measured on a Windows VPS. |
| **16 s** | until Chrome closed after the last job | Real Flow account, 0.5.14, default 15-second setting (29/12/2026). |
| **~9 s** | to open a Cloudflare quick link | Real Internet; OAuth, MCP tool calls and a signed download then ran through it. |

Credit prices observed on one test account on 29/12/2026 — Flow sets them and can change them, which is why the app reads the price again before every send: images 0 credits; Omni 1.2 Flash 1 credit per second at 360p and 3 at 720p; Veo 3.1 Lite (8 s, 720p) 10; extending by 4 seconds 4 credits for a 360p source and 12 for a 720p or Veo source.

## Limits, privacy and safety

- Generation uses your Flow account's credits and limits. GFlow4AI changes no limit and is not a way around Google's policies.
- It works while your computer is on and the app is open. Schedules are your agent's job.
- It drives *your* signed-in Flow session through the Flow website and can break when Google changes that site. (It did in December 2026; 0.5.13 followed.)
- Characters are rebuilt per account; identical faces or voices across accounts are not guaranteed.
- Proxy passwords are encrypted with Windows' own protection (DPAPI); if that is unavailable the app refuses to store them. There is no fingerprint spoofing and no patched Chromium — it is the Chrome you have installed.
- Logo removal only removes the visible mark. Google's invisible AI marker stays, and you remain responsible for how you label and use generated media.

[Privacy](https://gflow4ai.andrewbabo.com/legal/privacy) · [Disclaimer](https://gflow4ai.andrewbabo.com/legal/disclaimer) · [Safety and data](https://gflow4ai.andrewbabo.com/docs/safety-and-data)

## Roadmap

Intentions, not promises; no dates.

- A code-signed Windows installer.
- A limit on open Chrome windows that follows the PC's free memory.
- Approving a cloud agent with one click in the Windows app instead of pasting a key.

## Build it yourself

```bash
# the Windows app
cd desktop            # Node.js 22+ and bun
bun install           # ELECTRON_SKIP_BINARY_DOWNLOAD=1 if you only run tests
bun run typecheck
bun run test
bun run package:win   # Windows folder + ZIP (needs a zip tool)

# the website and the shared Studio UI (sample data at /studio)
cd ..
bun install
bun run test
bun run dev
```

| Folder | What it is |
| --- | --- |
| `desktop/` | The Electron app: Chrome sessions, per-profile proxy forwarder, queue, Flow driver, local store, REST/MCP server, tunnel. Its own package and tests — see [`desktop/README.md`](desktop/README.md). |
| `src/studio/` | Every app screen, written once in React and used by both the desktop app and the `/studio` web sample; pure rules in `src/studio/domain/`, the user guide in `src/studio/guide/`. |
| `src/site/`, `src/routes/` | The website (TanStack Start), English and Vietnamese. |

On every push, GitHub Actions runs the tests, a type check and a build; every day it also audits dependencies, scans for secrets and smoke-tests the live website, and opens an issue if anything fails.

## Community

Bugs and ideas: [open an issue](https://github.com/andrew-babo/gflow4ai/issues/new/choose) in English or Vietnamese. To help: [CONTRIBUTING.md](CONTRIBUTING.md) · [Code of Conduct](CODE_OF_CONDUCT.md). Security reports, privately: [SECURITY.md](SECURITY.md).

Also by the same author: [Muse4AI](https://github.com/andrew-babo/muse4ai).

## License

[MIT](LICENSE) © 2026 Andrew Babo. Third-party notices: [NOTICE.md](NOTICE.md). “Google”, “Google Flow”, “Veo”, “Gemini” and “Chrome” are trademarks of Google LLC; agent names and logos belong to their owners, and no endorsement is implied. Mascots and the banner are AI-generated illustrations; screenshots are the real app interface with sample data — [sources](docs/assets/README.md).
