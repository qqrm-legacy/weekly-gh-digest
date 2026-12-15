<p align="center">
  <img src="Sources/Assets.xcassets/AppIcon.appiconset/AppIcon.png" alt="Facet" width="112" height="112">
</p>

<h1 align="center">Facet</h1>

<p align="center">
  <a href="https://github.com/huami1314/Facet/releases/latest"><img src="https://img.shields.io/badge/version-0.1.10-blue" alt="Version"></a>
  <a href="#download"><img src="https://img.shields.io/badge/iOS-16.0%E2%80%9327.3%20RC-black?logo=apple" alt="Platform"></a>
  <a href="https://github.com/huami1314/Facet"><img src="https://img.shields.io/badge/Swift-SwiftUI-orange?logo=swift" alt="SwiftUI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-GPLv3-blue" alt="License"></a>
</p>

<p align="center">
  <a href="README.md">English</a> · <a href="README_ZH-CN.md">简体中文</a>
</p>

An iOS customization utility for Wallet card artwork, custom app icons, app badges, status bar overrides, camera switches, system tweaks, call recording tones, Shortcuts, and Control Center widgets. Supports **iOS 16.0–27.3 RC**. Developed by [huamidev](https://github.com/huami1314).

## Features

| Category | Tools |
| --- | --- |
| Wallet Card Face | Browse Wallet passes, card detail page, interactive drag & pinch-to-zoom crop (`1536×969`), automatic backup, backup history & one-tap restore |
| Custom App Icons | Replace Home Screen app icons with square drag/zoom crop, auto-hide original apps in place, single or full layout restore |
| App Badges | Customize any app's Home Screen red badge (number or text), or clear all badges at once |
| Status Bar | Carrier name (dual-SIM), network type (`5G` / `5GA` / `5G+` / `4G` / `LTE` / Satellite, iOS 27+), cellular bars, clock text, battery percentage, Wi-Fi bars, hide system icons (VPN, Location, Rotation Lock, Alarm, Silent Bell, Focus, Bluetooth on iOS 27+), one-tap restore |
| Camera | Verified native Camera switches (Live histogram, Telephoto zoom PIP, Viewfinder pro indicators / shutter speed / white balance, Dual front & rear video) |
| System Tweaks | Show seconds in system time (`HH:mm:ss`, Date & Time — does not affect status bar), status bar build version, freeze Clock icon second hand, Metal performance HUD, accessory developer mode |
| Call Recording Tones | Silence call recording start/stop disclosure tones, automatic backup & restore |
| Shortcuts & Control Center | App Intents (Clear Badges & Respring, Clear All App Badges, Clear App Badge for a single app, Refresh SpringBoard) & iOS 18+ Control Center widgets |
| Refresh SpringBoard | Built-in NeoSpring respring |
| Diagnostics & Languages | Built-in log viewer; English, Simplified Chinese, Traditional Chinese |

## Compatibility

- **iOS 16.0 – 27.3 RC** (requires `hotd0g`-compatible build).
- **Status Bar**: automatically uses the classic `statusBarOverrides` struct on **iOS 16–26** and `StatusBarOverrides.archive` on **iOS 27+**.
- **Control Center Widgets**: requires **iOS 18.0+**.

## Screenshots

<p align="center">
  <img src="docs/facet-tools.png" alt="Tools" width="22%">
  <img src="docs/app-card-list.png" alt="Wallet Cards" width="22%">
  <img src="docs/statusbar-page.png" alt="Status Bar" width="22%">
  <img src="docs/facet-about.png" alt="About" width="22%">
</p>

## Download

Download the IPA from [Releases](https://github.com/huami1314/Facet/releases/latest). No App Group or pairing file required.

When self-signing, make sure the app's Bundle ID matches your provisioning profile's App ID (or use a wildcard profile), or install via SideStore, AltStore, or LiveContainer.

## Credits

- [lostfnm / Simon Münch — hotd0g](https://github.com/lostfnm/hotd0g)
- [YangJiiii / rooootdev — blobswap](https://github.com/YangJiiii/blobswap)
- [rooootdev — NeoSpring](https://github.com/rooootdev/neospring)
- [LinkPass888 — AirBeep](https://github.com/LinkPass888/AirBeep)
- [leminlimez — Nugget](https://github.com/leminlimez/Nugget)
