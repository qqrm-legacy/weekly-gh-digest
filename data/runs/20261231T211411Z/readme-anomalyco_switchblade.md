[![Switchblade, a small, sharp launcher](site/og.png)](https://anoma.ly/switchblade/)

# Switchblade

A small, sharp launcher for macOS, Windows and Linux, written in [Blood](https://github.com/anomalyco/blood). Press a key to open apps, find files, search your clipboard and get quick answers.

[Try it in your browser](https://anoma.ly/switchblade/), no install needed.

## Download

| Platform | |
| --- | --- |
| **macOS 15+**, Apple Silicon | [Disk image](https://anoma.ly/release/switchblade/desktop/stable/macos-arm64-dmg) · [Zip](https://anoma.ly/release/switchblade/desktop/stable/macos-arm64) |
| **Windows 11 x64** (Windows 10 21H2 / build 19044+ best-effort) | [Installer](https://anoma.ly/release/switchblade/desktop/stable/windows-x64-setup) · [Zip](https://anoma.ly/release/switchblade/desktop/stable/windows-x64-zip) |
| **Linux x64**, Wayland or X11 | [AppImage](https://anoma.ly/release/switchblade/desktop/stable/linux-x64-appimage) · [DEB](https://anoma.ly/release/switchblade/desktop/stable/linux-x64-deb) · [RPM](https://anoma.ly/release/switchblade/desktop/stable/linux-x64-rpm) · [AUR](https://aur.archlinux.org/packages/switchblade-bin) · [Executable](https://anoma.ly/release/switchblade/desktop/stable/linux-x64) |

Or install with a package manager:

```sh
brew install --cask anomalyco/tap/switchblade   # macOS and Linux x64
yay -S switchblade-bin                          # Arch Linux (AUR)
```

The Mac app is signed and notarized, the Windows builds are Authenticode-signed, and both update themselves.

Linux needs glibc 2.38 or newer (`getconf GNU_LIBC_VERSION`). Make the AppImage or executable runnable with `chmod +x` and start `switchblade --background`. The built-in Summon Hotkey defaults to `Alt+Space` on X11 and on Wayland compositors whose `GlobalShortcuts` portal assigns keys (configurable in onboarding and Settings › Hotkeys). On Hyprland, the portal registers the shortcut without assigning a key, so add a bind in your Hyprland config for `switchblade --toggle` (or bind the `global` dispatcher to `switchblade:sb-1`); on compositors without the portal, bind a shortcut to `switchblade --toggle`.


## What’s inside

- **Search:** apps, files, settings and commands, ranked by what you use most.
- **Answers:** type `20% off 150`, `72 F to C` or `3pm pst in est` and press Return to copy the result.
- **Clipboard history:** find a clip by app or by day, or queue several and paste them together. It stays in files only your account can read, and skips password managers.
- **Windows:** snap windows into place and switch between them.
- **Storage and Uninstall** (macOS): see what fills your disk, and remove apps with the files they leave behind.
- **Everyday tools:** emoji, snippets, Quicklinks, translation, weather and timers.
- **Extensions:** add commands with a text file, or write sandboxed WebAssembly plugins in Blood.
- **Command line:** script the launcher with `switchblade <command>`, or connect an agent with `switchblade mcp`.

> [!WARNING]
> Uninstall normally moves apps to the Trash, but Homebrew removals are permanent. The optional Deep Clean runs Homebrew’s `--zap`, which can also delete data that isn’t on the list you reviewed.

## Build

```sh
git clone https://github.com/anomalyco/switchblade
cd switchblade
```

**macOS** on Apple Silicon, with the Xcode Command Line Tools:

```sh
./scripts/bootstrap.sh   # installs the pinned Blood compiler and a local signing certificate
./scripts/build.sh
./scripts/run.sh
```

**Linux x64**, with Clang, [wgpu-native](https://github.com/gfx-rs/wgpu-native) and the packages listed in the [release workflow](.github/workflows/release.yml):

```sh
./scripts/install-toolchain.sh linux-x86_64
./scripts/build-linux.sh   # builds .build/switchblade
```

**Windows 11 x64** (Windows 10 21H2 / build 19044+ best-effort), from Git Bash with LLVM, the MSVC Build Tools and the Windows SDK:

```sh
./scripts/install-toolchain.sh windows-x86_64
./scripts/build-windows.sh   # builds .build/win/switchblade.exe
```

To report a bug or suggest a feature, [open an issue](https://github.com/anomalyco/switchblade/issues). Pull requests are currently limited to collaborators.

## Docs

- [Deep links](docs/DEEP-LINKS.md)
- [Extensions](docs/EXTENSIONS.md)
- [WebAssembly plugins](docs/PLUGINS.md)
- [Moving from Raycast or Alfred](docs/MIGRATING-FROM-RAYCAST.md)
- [Syncing your settings](docs/SYNC.md)
- [Architecture](docs/ARCHITECTURE.md)

## License

[MIT](LICENSE)
