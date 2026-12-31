<div align="center">

<img src="docs/assets/logo-256.png" width="144" height="144" alt="Kaban app icon: a red boar">

# Kaban: Browser & Workspace

**A Mac browser where every window is a separate profile — with documents, spreadsheets, notes and mail next to it.**

[**Website**](https://browser.free/en) · [**Download**](https://github.com/AffPapa/Kaban/releases/latest) · [**Help**](https://browser.free/en/kaban/help) · [**Privacy**](https://browser.free/en/privacy)

[![Latest release](https://img.shields.io/github/v/release/AffPapa/Kaban?label=release&color=d92b2b)](https://github.com/AffPapa/Kaban/releases/latest)
[![macOS 14.4+](https://img.shields.io/badge/macOS-14.4%2B-1f2937?logo=apple&logoColor=white)](#install)
[![Apple silicon](https://img.shields.io/badge/Apple%20silicon-arm64-1f2937)](#install)
[![License: MIT](https://img.shields.io/github/license/AffPapa/Kaban?color=1f2937)](LICENSE)

English · [Русский](README.ru.md)

</div>

<p align="center">
  <img src="docs/assets/01-main-en.jpg" width="900" alt="Kaban browser window: a profile badge in the address bar and three tabs">
</p>

Kaban is built on WebKit, the engine of Safari. Each profile opens in its own window and keeps its own cookies, sign-ins, history, proxy and passwords, so you can use several accounts of the same website side by side. Kaban Hub is one window for all profiles and for your working files. Everything is stored on your Mac.

## What it does

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="docs/assets/03-profiles-en.jpg" alt="Kaban Hub: the table of profiles with groups, tags and stages">
      <p><b>Profiles.</b> Separate cookies, history, bookmarks and passwords for each profile. Groups, tags, stages, filters and saved lists keep dozens of profiles in order.</p>
    </td>
    <td width="50%" valign="top">
      <img src="docs/assets/04-proxies-en.jpg" alt="Proxy list with address, country, time zone and delay for each proxy">
      <p><b>A proxy per profile.</b> HTTP, HTTPS and SOCKS5. Paste a list and Kaban checks address, country and delay. If the proxy is down, the profile does not connect directly unless you allow it.</p>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <img src="docs/assets/02-home-en.jpg" alt="Home in Kaban Hub: the profiles table with blocks for documents, tables, notes and email">
      <p><b>Home.</b> Profiles, recent documents, tables, notes and new mail on one page. You choose the blocks and their order.</p>
    </td>
    <td valign="top">
      <img src="docs/assets/05-documents-en.jpg" alt="Documents section with previews of text documents">
      <p><b>Documents.</b> Write your own texts, open and save Word files, view PDF. Deleted documents stay in Trash for 30 days; an earlier version opens as a copy.</p>
    </td>
  </tr>
  <tr>
    <td valign="top">
      <img src="docs/assets/06-sheet-en.jpg" alt="Spreadsheet editor with formulas">
      <p><b>Spreadsheets.</b> Tables with formulas. Opens CSV and Excel files, filters rows, saves back to Excel.</p>
    </td>
    <td valign="top">
      <img src="docs/assets/07-mail-en.jpg" alt="Email section: a message with a sign-in code and a Copy button">
      <p><b>Mail with codes.</b> Read Gmail, Yandex and other IMAP mailboxes, each through its profile's proxy. Copy a confirmation code in one click. Read-only: nothing changes in the mailbox.</p>
    </td>
  </tr>
</table>

Also inside:

- **Notes** — shared and per profile, kept as plain Markdown files.
- **Temporary Mail** — an address for sign-ups in one click (optional, see [Privacy](#privacy)).
- **Quick Search (⌘K)** — finds a profile, tab, bookmark, note, document, saved message or command.
- **Backup** — the Kaban database (profiles, groups, bookmarks, history, settings) in one file, by button or on a schedule; a password protects the copy, and a single profile can be restored from it. Documents, notes and mail are not part of the backup: export them separately.
- **Kaban Lock** — hides every window until Touch ID or your Mac password. It is a curtain, not disk encryption.

The full list is in the [user guide](https://browser.free/en/kaban/help).

## Install

1. Download `Kaban-1.2.1-arm64.dmg` from the [latest release](https://github.com/AffPapa/Kaban/releases/latest).
2. Open the disk image and drag **Kaban** into **Applications**.
3. Start Kaban, create a profile and open a website. Press **⌘N** in Kaban Hub for a second profile: it has its own session.

**Requirements:** a Mac with Apple silicon and macOS 14.4 or later. The build is signed with a Developer ID certificate and notarized by Apple.

Updating? Quit Kaban, back up the database and export important documents and notes first, then replace the app in Applications.

## Privacy

- Profiles, documents, spreadsheets and notes are stored on your Mac. Passwords for websites, proxies and mailboxes are kept in the macOS Keychain.
- No telemetry, no analytics, no ads.
- Each profile can have its own proxy. A mailbox connects through the proxy of its profile.
- Websites and services you connect receive network requests, as in any browser. Search suggestions go to the search engine you chose; a proxy check uses external services to find the network address.
- One exception to "everything on your Mac" is the optional **Temporary Mail**: its addresses and incoming messages are stored on the service's server, and its requests go directly, not through profile proxies. Until you open that section, Kaban does not contact the service.
- Separate profiles do not guarantee anonymity.

Details: [Privacy Policy](https://browser.free/en/privacy).

## Build from source

You need a Mac with Apple silicon, Xcode 26 or later and [XcodeGen](https://github.com/yonaskolb/XcodeGen) (`brew install xcodegen`).

```sh
git clone https://github.com/AffPapa/Kaban.git
cd Kaban
xcodegen generate
open Kaban.xcodeproj
```

In Xcode choose the **Kaban** scheme and **My Mac**, then press **⌘R**. The project is set up for local signing; if Xcode asks for a team, pick yours in **Signing & Capabilities**. A build from this repository uses its own macOS container, `com.github.affpapa.kaban`, so it does not touch the data of an installed copy.

## Questions and bugs

- Something does not work or is unclear — [open an issue](https://github.com/AffPapa/Kaban/issues).
- How-to answers — the [user guide](https://browser.free/en/kaban/help) ([in the repository](docs/help.en.md)).
- Security reports — see [SECURITY.md](SECURITY.md). Changes to the code — [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)

---

<div align="center">

<img src="docs/assets/logo-256.png" width="48" height="48" alt="">

**[browser.free](https://browser.free/en)** · [Download](https://github.com/AffPapa/Kaban/releases/latest) · [Help](https://browser.free/en/kaban/help) · [Privacy](https://browser.free/en/privacy)

</div>
