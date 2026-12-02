<h1 align="center">
  <img src="assets/banner.png" alt="VILauncher 2.0: install, update and play community game projects. Shown over GTA VI art by Rockstar Games." width="960">
</h1>

<p align="center">
  <b lang="en">English</b> ·
  <a href="README.zh-TW.md" lang="zh-Hant" hreflang="zh-Hant">繁體中文</a> ·
  <a href="README.zh-CN.md" lang="zh-Hans" hreflang="zh-Hans">简体中文</a>
</p>

<p align="center">
  <a href="LICENSE"><img alt="License: GPL-3.0-or-later" src="https://img.shields.io/badge/license-GPL--3.0--or--later-ff4fa8"></a>
  <a href="https://github.com/dazacode/vilauncher/actions/workflows/build.yml"><img alt="Build status" src="https://github.com/dazacode/vilauncher/actions/workflows/build.yml/badge.svg"></a>
  <a href="https://github.com/dazacode/vilauncher/releases/latest"><img alt="Latest release" src="https://img.shields.io/github/v/release/dazacode/vilauncher?color=ff4fa8&cacheSeconds=300"></a>
</p>

A launcher for community game projects, for Windows, macOS and Linux. It lists projects from [VIPortLive](https://viportlive.com), downloads and builds them with Git and Cargo, and starts them with **your own copy of the game files**.

![VILauncher library: the project list, and the selected build over the GTA VI art with its Play button](assets/screenshots/library.png)

> **No game is included.** VILauncher ships no game files, downloads none, and is not affiliated with Rockstar Games, Take-Two Interactive, or any other publisher. See [LEGAL.md](LEGAL.md).

## Where it came from

VILauncher is a fork of [Mandyhub](https://github.com/TheGameOnAddict/mandyhub-sinkfinger) by Zettrox, redesigned and extended by the VIPortLive team. It has grown well past what Mandyhub did:

- Its project library is not limited to VIctory builds. Any Rust project with a Git URL, any prebuilt ZIP, and any build already on your PC can be added and managed the same way.
- It checks a project's own notes and reports for known problems, and can fix and verify many of them (see [Features](#features)).
- It has a one-level rollback for updates, a disk-space manager, a problem-report button that opens a GitHub issue, and an optional AI-agent interface for developers.

Mandyhub's settings and installed projects are carried over on first start, so nothing is rebuilt needlessly.

## What you can and can't do with it

**You can fork it, and we want you to.** The code is GPL-3.0-or-later. You may use, study, change and redistribute it, including as a base for your own launcher or to contribute back. The license requires that any copy or modified version you distribute:

- stays under GPL-3.0-or-later and comes with its source code,
- keeps the copyright and license notices and credits Mandyhub and VILauncher's authors,
- marks clearly what you changed.

**You can't take it closed-source.** A modified version you distribute must be released under the same license. That is the rule the GPL sets, not a courtesy we are asking for.

**The projects are not ours.** VILauncher manages projects made by other people. It does not review, certify or vouch for their code. Read what you run.

**Rockstar and GTA.** VILauncher shows community projects for a game whose files you must already own. It never includes, downloads or distributes game files. Rockstar Games and Take-Two Interactive are not affiliated with this project and have not endorsed it. Their names and marks belong to them.

## What's new in 2.0

The full notes are in [CHANGELOG.md](CHANGELOG.md#200) and on the [release page](https://github.com/dazacode/vilauncher/releases/latest).

- **Redesign.** The selected build sits over official GTA VI art, with one main button, its status and details under it. The library folds to icons, *Mods* has its own page, and *Settings → Appearance* picks the background and makes up to three looks of your own, shared with a code.
- **Community benchmark.** Numbers here are measured from the build's own output on players' PCs, not typed in. *Players with a card like yours* (Overview) shows what players with the same graphics card class got on a project: median frame rate and its spread, 1 % low, crashes per hour, memory. Results come from [dazacode/vilauncher-bench](https://github.com/dazacode/vilauncher-bench); the design is in [docs/COMMUNITY-BENCHMARK.md](docs/COMMUNITY-BENCHMARK.md).
- **Session reports.** Each Play gets its own report in *Activity*: frame rate with lows and bands, length and how it ended, peak memory, what the build reported, and *This build vs your last one* after an update. Nothing leaves the PC.
- **Share this session…** opens a public GitHub issue with the exact payload shown first. The launcher only fills in GitHub's form; you press Submit.
- **Trust notice.** Before a project's first install, the launcher says where its code comes from and that nobody here reviews it, and asks you to confirm you trust its author.
- **Changes tab and *What's new?*** Installed commit, the available update and the previous build, with the commits between them and *Restore previous build*.
- **Save protection** (off by default): a verified checkpoint of the active save before an update or rollback; the build change stops if the backup fails.
- **HTTP proxy** for places where GitHub is hard to reach.
- **Favourites, watched projects and bulk actions.** Right-click a project, or Ctrl/Cmd+click several to install, update, warm up or uninstall them together.
- **PS4 and PS5 controllers** as Xbox pads in every project (Windows, off by default), with no Steam Input or DS4Windows.
- **Nine languages:** Polish, Hungarian and Brazilian Portuguese join the six from before.
- **Privacy.** Problem reports and saved logs hide folders, names, MAC addresses and Steam IDs.

## Download

Get these from [Releases](https://github.com/dazacode/vilauncher/releases/latest):

- **Windows:** `VILauncher.exe` (portable) or the installer.
- **macOS:** the `.dmg` (universal: Apple silicon and Intel). Drag VILauncher to Applications. Gatekeeper and checking the download: [docs/MACOS.md](docs/MACOS.md).
- **Linux:** the AppImage or the `.deb`.

On Windows and macOS the launcher checks for its own updates at start and replaces itself (the portable exe, or the whole app on macOS) after verifying the download's SHA-256 digest. On Linux, update from Releases.

Prebuilt builds in the list are Windows programs. On macOS and Linux you can install them, but running one needs a compatibility runner; Rust projects build and run natively.

### Antivirus flags

A signed release verifies with `Get-AuthenticodeSignature` (signer: VIPortLive team) and a SHA-256 digest on the release page; while a release is unsigned, compare its SHA-256 instead. Machine-learning engines such as Trapmine still flag fresh builds now and then. Why, and how to report it: [docs/FALSE-POSITIVES.md](docs/FALSE-POSITIVES.md).

### Linux

The launcher runs natively on Linux. Use the **AppImage** (`VILauncher_<version>_amd64.AppImage`) or the **.deb** from the same release page:

```sh
chmod +x VILauncher_*_amd64.AppImage
./VILauncher_*_amd64.AppImage
```

- The `VILauncher.exe` file is the Windows build. Under Proton it needs Microsoft's WebView2 runtime, which Proton does not provide. Install it into the Proton prefix you run it in, with Protontricks (`protontricks <appid> webview2`) or Winetricks (`WINEPREFIX=<prefix> winetricks webview2`). Prefer the AppImage or .deb.
- If the window stays white, the launcher turns off WebKit's DMA-BUF renderer at startup. To try the other setting, start it with `WEBKIT_DISABLE_DMABUF_RENDERER=0`.
- The games are Windows programs. The launcher can build and start them on Linux, but whether a particular game runs depends on the game and on Proton.

## Features

- **Library.** Projects from VIPortLive, your own Git repos, and prebuilt ZIPs. Each shows its reported frame rate, the graphics cards it was made for, and whether it is verified. Projects VIPortLive has taken down are hidden by default; you can show them, and they open VIPortLive's page. A copy you already installed stays listed and can still be played; its repo is not checked for updates.
- **Fit warnings.** The launcher reads your graphics card, memory and processor, and compares them with what each build's author reported. A build that doesn't fit shows a warning; this is usage the author saw, not a minimum. You can set your own RAM and video memory under *Advanced: by PC spec*. There is no "recommended" list: these projects are too new for their reports to rank them.
- **Filter and sort.** Sort by name, frame rate, stars or recent commits; filter by tier and graphics card.
- **Tool setup.** Finds Git, Rust and the build tools Rust links with, and installs missing ones: with winget on Windows (the C++ build tools), with Apple's installer and rustup on macOS (Xcode Command Line Tools). The system asks for permission.
- **Install, update, play.** Downloaded and built once, then kept. Updates save any uncommitted edits as a patch file, keep the previous build for one-step rollback, and show a warning first.
- **Known-problem fixes.** Before Play, and from the Activity tab, the launcher checks the project's own notes and build for known problems and fixes what it can. Agility SDK files are fetched from Microsoft's NuGet package and checked against pinned SHA-256 hashes; missing files are searched for; tools are installed; caches are cleared; graphics settings are lowered after out-of-memory or lost-device crashes. Every result is read back.
- **Report a problem.** After a failed job, one click opens a GitHub issue with the log filled in. Names and folders are removed first. Nothing is sent until you press Submit on GitHub.
- **Storage.** Settings shows how much disk each project uses (sources, builds, previous build, shader cache, saves). You can clear previous builds and shader caches. Saves are never cleared from here.
- **Saves.** Continue a save, start fresh, copy from another build, or start from a named checkpoint. Import or export save ZIPs. Turn on **Save Protection** in Settings to create a SHA-256-verified checkpoint before updating or rolling back a managed build. This includes shared saves. Find checkpoints in Favourites. If the backup fails, the build change stops. Close externally launched games first and back up standalone programs manually.
- **Launch presets and graphics.** Named argument and environment presets per project, and per-project graphics overrides. The graphics presets (Fast, Balanced, Best quality) each set a whole setup: console profile, render scale, an output fitted to your screen, and a memory saver for 16 GB PCs and 8 GB cards. The Graphics tab says which one suits your PC.
- **Shader warm-up.** Builds the shader cache before the first launch where a project supports it. On builds that offer it, Play translates the game's shaders once per shader translator and makes the pipelines earlier runs recorded, so the game doesn't compile them while you play.
- **Session reports.** After each Play the *Activity* tab and the log give the average, median, 5 % and 1 % lows, and the time spent in each frame-rate band, leaving out the first two minutes, plus peak memory and what the build reported. The last 20 sessions per project are kept on the PC.
- **Community benchmark.** *Players with a card like yours* on the Overview tab, from sessions players chose to share. See [docs/COMMUNITY-BENCHMARK.md](docs/COMMUNITY-BENCHMARK.md).
- **Activity log.** Full Git and Cargo output, copyable and exportable. Each job's log is also kept on disk.
- **AI-agent access (off by default).** Lets an AI agent read logs and, after you confirm, apply a patch and run the project's build. See [Agent tools](#agent-tools).
- **Screenshot mode.** Hides names, paths, notes and logs for sharing pictures.
- **Languages.** English, Deutsch, 繁體中文, 简体中文, Français, Magyar, Español, Русский, Português (Brasil), Polski and Türkçe: the system's language by default, or your choice under *Settings → Appearance → Language*. Project names and notes, and build logs, stay as written. See [docs/I18N.md](docs/I18N.md) to add or improve a language.

## Screenshots

| | |
| --- | --- |
| ![Overview tab: Your PC and Players with a card like yours, with the median frame rate, 1 % low, crashes per hour and memory from the community benchmark](assets/screenshots/community.png) | ![Activity tab: recent sessions, This build vs your last one, and a session report with frame-rate bands and memory](assets/screenshots/session-report.png) |
| *Players with a card like yours* (Overview) | Session report (Activity) |
| ![The Share this session dialog: a public GitHub issue, what is in it, and the exact text](assets/screenshots/share-session.png) | ![Settings, Appearance: the Dark and Light looks, Import a look, Language and the library background picker](assets/screenshots/settings-appearance.png) |
| *Share this session…* | Settings → Appearance |

The screenshots use example data from the browser mock, not a real PC or account. The GTA VI key art and logo on the banner and the library page belong to Rockstar Games and are shown only to identify the game; see [assets/gta6-src](assets/gta6-src/README.md).

## Requirements

- Windows 10 or 11, 64-bit, with WebView2 (it ships with Windows; the installer fetches it if missing)
- or macOS 13 or later, Apple silicon or Intel
- or a 64-bit Linux desktop with WebKitGTK 4.1
- Your own copy of any game a project needs
- To build Rust projects: Git, Rust and the build tools: the C++ build tools on Windows, Xcode Command Line Tools on macOS, a C compiler on Linux (VILauncher can install them on Windows and macOS)

## Data folders

| Path | Holds |
| --- | --- |
| `%LOCALAPPDATA%\VILauncher` (Windows), `~/Library/Application Support/VILauncher` (macOS), `~/.local/share/VILauncher` (Linux) | Repos, builds, shader caches, saves and profiles (`data`), previous builds, patches, logs. The install folder can be changed in Settings. |
| `%APPDATA%\VILauncher\settings.json` (Windows); `settings.json` in the folder above on macOS and Linux | Settings |

Saves live in `data`. By default, updates and rollbacks leave this folder untouched.

## Build from source

Needs Node.js 22, pnpm 10 and Rust stable. The UI also runs in a plain browser with a mock backend during development.

```sh
pnpm install
pnpm tauri dev     # run with hot reload
pnpm tauri build   # release build
```

Output:

- Windows: `src-tauri\target\release\VILauncher.exe` and `src-tauri\target\release\bundle\nsis\VILauncher_<version>_x64-setup.exe`
- macOS: `src-tauri/target/release/bundle/macos/VILauncher.app` and `bundle/dmg/` (one app for both processors: see [docs/MACOS.md](docs/MACOS.md#building-on-a-mac))
- Linux: `src-tauri/target/release/bundle/appimage/` and `bundle/deb/`

### Check the build like CI

```sh
pnpm ci:check                                  # install, typecheck, translations, vite build, cargo test
node scripts/ci.mjs --only typecheck,test      # run a subset
node scripts/ci.mjs --tauri --keep-going       # also build the installer, run every step
node scripts/ci.mjs --json                     # also write .ci/last-run.json
```

Each step prints PASS or FAIL with its timing; a failing step shows the last 40 lines of its output. The exit code is 0 only when every step that ran passed. CI runs the same checks on every push and pull request; a `v*` tag publishes a release.

## Agent tools

`scripts/vilauncher-agent.mjs` (run with `pnpm agent <command>`) lets an AI agent look at the launcher's projects and builds, read the logs, run the launcher's own Fix and verify, and turn an agent's fix into a patch you review first. Read-only commands always work. Anything that changes files needs the **AI agent access** setting turned on in the launcher, and `--yes` on the command. Run `pnpm agent help` for the list and the safety rules.

Optional: the REA MCP server (`npx rea-agents@6.10.1 mcp`, MIT, from [morluto/rea](https://github.com/morluto/rea)) gives an agent reverse-engineering tools. Its native analysis needs Hopper, Ghidra, IDA or Kuna installed by you. Only point it at builds you are allowed to analyse. VILauncher does not bundle REA.

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before you open a pull request. In short: open an issue for anything large, run `pnpm ci:check`, and keep the change focused.

Problems with a *project* (its game, its code, its results) belong to that project's authors. Problems with the *list* belong to VIPortLive. Problems with *VILauncher itself* belong here.

## Project layout

| Path | Contents |
| --- | --- |
| `src/` | React UI (TypeScript, Tailwind CSS) |
| `src/dev/mock.ts` | Mock backend for the browser |
| `src-tauri/` | Rust launcher (Tauri 2): project list, Git and Cargo jobs, saves, presets, updates, diagnostics |
| `src-tauri/src/brand.rs` | Names, links, folders and project list sources |
| `src-tauri/src/platform/` | What differs between Windows, macOS and Linux |
| `scripts/` | CI checks (`ci.mjs`) and the agent tool (`vilauncher-agent.mjs`) |

The project list comes from `https://viportlive.com/api/launcher`. If that is unavailable, PortWatch's `tracker.json` is used.

## Legal notice

VILauncher is a project manager. It does not include, download or distribute any game, game build or game files. You must provide your own copy of any game a project needs. You are responsible for what you install, build and run, and for having the right to use the files you supply. The software comes with no warranty, and VILauncher is not affiliated with any game publisher or developer.

The full text is in [LEGAL.md](LEGAL.md). The app shows it on first start and asks you to agree before the library opens.

## Credits

- Forked from [Mandyhub](https://github.com/TheGameOnAddict/mandyhub-sinkfinger) by Zettrox, and the Mandyhub contributors
- Launcher redesign by ellion369
- macOS port by Dolo22
- Linux support by karrot0
- Save picker, checkpoints, presets and build tracking by TheGameOnAddict
- Brazilian Portuguese translation, and renamed VIctory programs, by ySKELLETONX
- Hungarian translation by akosd127
- What's new for project updates by neocromicon
- Changes tab and save protection by Matartos
- PS4 and PS5 controller support by donpolloasd
- Safety feedback and the trust notice before a first install by [GTA SIX Whispers](https://x.com/GTA6Whisper)
- VIctory by Marvisak and contributors
- Project list and tracker from PortWatch, via VIPortLive
- Fonts: Inter and Schibsted Grotesk (SIL Open Font License), Yellowtail (Apache License 2.0), via Fontsource

## License

GPL-3.0-or-later. See [LICENSE](LICENSE). Third-party components keep their own licenses.
