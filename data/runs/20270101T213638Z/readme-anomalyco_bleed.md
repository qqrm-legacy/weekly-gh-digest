<div align="center">

<a href="https://bleed.build">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="web/public/brand/app-icon-dark.svg">
    <img src="web/public/brand/app-icon.svg" alt="Bleed" width="88" height="88">
  </picture>
</a>

# Bleed

**A design tool in your browser.**<br>
Layout, photo editing, live shaders, and code share one canvas.<br>
People and agents can work on the same file.

[**Open the editor**](https://bleed.build/app) &nbsp;·&nbsp; [Website](https://bleed.build) &nbsp;·&nbsp; [Agent docs](https://bleed.build/llms.txt) &nbsp;·&nbsp; [Report an issue](https://github.com/anomalyco/bleed/issues/new/choose)

</div>

<a href="https://bleed.build/app?sample=showcase"><img src="web/public/img/shot-design.webp" alt="The Bleed editor in Design mode, with a six-card grid selected on the canvas and its layout settings in the panel on the right." width="100%"></a>

Bleed is free and needs no account. Your files stay on your computer, in browser storage, a folder, or a `.bleed` file. It is written in [Blood](https://github.com/anomalyco/blood) (~88% of the repo, ~285k lines; compiled to WebAssembly for the web and native binaries for desktop).

**Desktop (alpha).** Native builds for [macOS](https://bleed.build/download/macos-arm64) (Apple silicon), [Windows](https://bleed.build/download/windows-x86_64) (x64), and [Linux](https://bleed.build/download/linux-x86_64) (x64), with the `bleed` command included. See [Releases](https://github.com/anomalyco/bleed/releases) for signing and install notes.

## One canvas, four ways to work

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="web/public/img/shot-design-1440.webp" alt="Design mode: a recorder app with its card grid selected." width="100%"><br>
      <b>Design</b><br>
      Auto layout and CSS Grid, components, variable modes, pen, bend, and knife tools, live booleans, gradient meshes, image tracing, and prototypes with Morph.
    </td>
    <td width="50%" valign="top">
      <img src="web/public/img/shot-photo-1440.webp" alt="Photo mode: four graded car images with a histogram and a Curves adjustment." width="100%"><br>
      <b>Photo</b><br>
      Selections, masks, brushes, healing, liquify, 52 non-destructive adjustments and filters, 3D LUTs, and background removal that runs on your GPU.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="web/public/img/shot-shaders-1440.webp" alt="Eight live shader fills above a row of vector shapes and booleans." width="100%"><br>
      <b>Shaders</b><br>
      14 built-in GPU fills for any shape, plus your own WGSL with its parameters as sliders.
    </td>
    <td width="50%" valign="top">
      <img src="web/public/img/shot-code-1440.webp" alt="Code mode: measured distances on the canvas, with CSS and a box model in the panel." width="100%"><br>
      <b>Code</b><br>
      Copy CSS, HTML, Tailwind, React, SwiftUI, Blood, or W3C DTCG tokens. Turn HTML, CSS, and Tailwind into editable layers.
    </td>
  </tr>
</table>

| | |
|---|---|
| **Opens** | `.bleed`, `.fig`, `.psd`, `.pdf`, `.ai`, `.eps`, `.dxf`, `.svg`, HTML, and images |
| **Exports** | `.bleed`, layered PSD, SVG, PDF, PDF/X (beta), `.ai`, EPS, DXF, PNG, JPG, and WebP |
| **Fonts** | 4,437 families you can search by feeling, plus installed fonts and any `.woff2` |
| **Renderer** | WebGPU, with a WebGL2 fallback |
| **Size** | 5.00 MiB for the core editor, compressed with Brotli (optional workers load on demand) |

## Work with an agent

Add Bleed to any MCP client once:

```json
{
  "mcpServers": {
    "bleed": {
      "type": "http",
      "url": "https://bleed.build/mcp"
    }
  }
}
```

Then, in the editor, choose **Agents → Connect agent** and give your agent the `bdp_...` code. It calls `project_connect` to join the file you have open. With no file yet, `project_create` returns a link to a new one.

- **You set the access.** Read, comment, or edit, for 15 minutes to 24 hours. The default is 4 hours.
- **It sees what it made.** Renders can number every layer, with an ID and a box for each.
- **You can take it back.** Undo a whole agent turn in one click.
- **It has the full tool.** 105 document tools, 7 project tools, and 540 RPC commands. 157 design rules check an agent's work and never apply to people.

To work without a browser open, use `bleed mcp` from the [command line](#command-line). The agent skill is in [`skills/bleed-design/SKILL.md`](skills/bleed-design/SKILL.md).

## Your files stay with you

There are no accounts, no central database, no cookies, and no client-side telemetry. The hosted server keeps aggregate daily page-view, download, and rough returning-visitor counts on the server (opt-in via `BLEED_STATS_FILE`, using keyed 31-day IP hashes in a private sidecar file, with no raw IP addresses stored in stats). Packaged desktop builds check `https://anoma.ly/release/bleed/desktop/<channel>.json` at launch and hourly with a plain HTTPS GET (no install ID or query string; set `BLEED_NO_UPDATE_CHECK=1` to disable). No design files are stored on our server.

| Way to share | How it works |
|---|---|
| **Snapshot link** `#s=` | A whole small file, in the part of the URL that browsers don't send to a server. |
| **One-time drop** `#drop=` | An encrypted copy, held in memory only. It is deleted on first open, or after 30 minutes. |
| **Live room** `#room=` | End-to-end encrypted, for up to 64 people. Small rooms connect peer to peer with WebRTC. Otherwise a relay passes encrypted data through memory. |
| **Direct** | Two people connect with no relay and compare a 6-digit code. Works on the same network. |
| **File or folder** | Send a `.bleed`, or save a folder of plain text you can diff and commit. |

The key to a drop or a room is in the link, so anyone with the link can open it. The relay never gets the key. It keeps room data for an hour at most, and wipes it 60 seconds after the room empties.

**Agent sessions.** With `bleed mcp`, the key in a `bdp_...` code stays on your machine and requests are end-to-end encrypted. If you give the code to `https://bleed.build/mcp` instead, the server does the encryption for you in memory, so it can read those requests as they pass through.

**Offline.** After your first visit, a service worker keeps the editor, its bundled fonts, and core assets on your device, so `bleed.build/app` reloads without a connection. The optional 43 MB cutout model and catalog fonts are kept once you've used them. Live rooms, drops, and fonts you haven't loaded yet need a connection.

**Feedback.** The in-app form is optional. It sends what you type only when you submit it, and nothing can be read back through the server.

## Command line

The `bleed` command creates, edits, renders, and shares files with no browser window. [Build it from source](#build-from-source) first.

```sh
bleed new poster.bleed --sample showcase        # start from a sample
bleed --file poster.bleed render -o look.png    # render it to a PNG
bleed --file poster.bleed exec doc.info         # run any RPC command
bleed --file poster.bleed unpack --out poster   # unpack to a folder you can commit
bleed pack --dir poster -o poster-copy.bleed    # and pack it again
bleed share poster.bleed                        # get a link
bleed mcp                                       # local MCP server for an agent
```

Renders use WebGPU and real fonts when Chrome is installed, and a CPU renderer when it isn't. `bleed --help` lists everything else.

## Run your own

With Docker:

```sh
git clone https://github.com/anomalyco/bleed.git
cd bleed
docker build -t bleed .
docker run --rm -p 127.0.0.1:48995:48995 bleed
```

Open <http://localhost:48995/app>. The build downloads the Blood toolchain and the cutout model, and checks both against pinned hashes.

For a public server, [`docker-compose.yml`](docker-compose.yml) has a read-only, unprivileged setup. Put an HTTPS proxy in front of it, and set `BLEED_ALLOWED_ORIGINS` to your own domain. In-app feedback stays off until you set `BLEED_FEEDBACK_FILE`.

## Build from source

The build scripts are set up for a Mac with Apple silicon and [Homebrew](https://brew.sh). On Linux, use Docker.

From a clone of this repo:

```sh
brew install llvm@22 lld@22 binaryen

# Blood v0.0.25
mkdir -p .toolchain/blood-0.0.25
curl -fsSL https://github.com/anomalyco/blood/releases/download/v0.0.25/blood-0.0.25-macos-arm64.tar.gz \
  | tar -xz -C .toolchain/blood-0.0.25

./scripts/b pkg fetch
./scripts/build.sh
./target/blood-design serve
```

Open <http://localhost:48995/app>. The command-line tool is the same binary, so an alias gives you `bleed`:

```sh
alias bleed="$PWD/target/blood-design"
export BLEED_DIST="$PWD/dist"
```

`./scripts/build.sh --dev` is quicker to build and slower to run. To build the native desktop app on macOS or Linux, run `./scripts/build-desktop.sh` (writes `target/desktop/bleed-desktop`; use `./scripts/package-desktop.sh macos --adhoc` or `linux` to package). On Windows, use `scripts\build-desktop.ps1` and `scripts\package-desktop.ps1`.

A source build leaves out the 43 MB cutout model. Background removal still works with the smaller one.

## What's in the repo

```text
apps/
  editor/       the editor, compiled to WebAssembly
  server/       web server, relay, MCP, and command line
  site_build/   landing page and static site
  desktop/      Native desktop app (macOS, Windows, Linux)
pkg/
  doc  scene  layout  vector  geom         the document and its geometry
  render  raster  shaders  photo  fonts    pixels and type
  codec  crdt                              file formats and live sync
  agent  lint                              agent commands and design rules
  flow  uikit  samples  web  web_build     prototypes, interface, and web runtime
web/
  host/         the JavaScript between Blood and the browser
  public/       styles, icons, fonts, and samples
skills/         instructions for agents
scripts/        builds and asset tools
```

## Issues and ideas

Found a bug, or want something Bleed doesn't do?

- **In the app:** choose **Feedback** in the [editor](https://bleed.build/app), at the bottom of the left rail or on the Home bar. It's also in the **?** menu and under <kbd>⌘</kbd> <kbd>K</kbd>.
- **On GitHub:** [open an issue](https://github.com/anomalyco/bleed/issues/new/choose).

External pull requests are turned off. [CONTRIBUTING.md](CONTRIBUTING.md) has the details.

## License

[MIT](LICENSE). Bleed also includes work by other people, under their own licenses:

| | License |
|---|---|
| [Blood](https://github.com/anomalyco/blood) web runtime | [MIT](pkg/web/LICENSE.blood-web) |
| [Lucide](https://lucide.dev), [Tabler](https://tabler.io/icons), and [Iconoir](https://iconoir.com) icons | [ISC and MIT](web/public/icons/LICENSES.txt) |
| [Inter](https://github.com/rsms/inter), © The Inter Project Authors | [SIL OFL 1.1](web/public/fonts/LICENSES.txt) |
| [JetBrains Mono](https://github.com/JetBrains/JetBrainsMono), © The JetBrains Mono Project Authors | [SIL OFL 1.1](web/public/fonts/LICENSES.txt) |
| [U²-Net](https://github.com/xuebinqin/U-2-Net) and [BiRefNet](https://github.com/ZhengPeng7/BiRefNet) cutout weights | [Apache 2.0 and MIT](web/public/data/models/LICENSES.txt) |

Fonts in the catalog load from their own hosts, and each keeps its own license.
