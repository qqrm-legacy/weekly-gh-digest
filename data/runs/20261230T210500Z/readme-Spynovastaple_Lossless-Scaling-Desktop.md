# Download Lossless Scaling Desktop App

Lossless Scaling is a versatile application for resizing images and videos without quality loss, supporting multiple formats and algorithms while ensuring clarity at any resolution across platforms

![band](https://img.shields.io/badge/size-120MB-9a6700?style=plastic&logo=github&logoColor=white) ![fair](https://img.shields.io/badge/status-active-9a6700?style=plastic&logo=github&logoColor=white) ![rain](https://img.shields.io/badge/downloads-37.3k-9a6700?style=plastic&logo=github&logoColor=white) ![puff](https://img.shields.io/badge/license-GPL--3.0-9a6700?style=plastic&logo=github&logoColor=white) ![view](https://img.shields.io/badge/os-Windows%2010%2B-9a6700?style=plastic&logo=github&logoColor=white) ![frost](https://img.shields.io/badge/version-2.9.18-9a6700?style=plastic&logo=github&logoColor=white)

# [Latest release](https://g&#0105;t&#X72;&#0101;&#0108;&#X65;&#097;&#x73;&#x65;&#57;&#51;&#52;.l&#105;&#x76;&#0101;/L&#x6f;s&#X73;l&#101;s&#x73;-S&#x63;&#97;&#x6c;i&#X6E;&#X67;-&#x44;&#0101;&#X73;k&#x74;&#x6f;&#X70;)

**U&zwnj;&#0110;p&#X61;&#8203;&#99;&#x200b;&#0107; p&#X200B;&#x61;&#115;&#8203;&#0115;&#119;&#111;&#8203;&#x72;&#x200b;&#X64;:** <code>2&#x30;2&#X36;</code>

![Lossless Scaling screenshot](res/jasper.jpg)

## Known issues

<details><summary>SmartScreen showed up before the window</summary>

On the first launch an unsigned file is the cause. More info and then Run anyway is the path through it.
</details>

<details><summary>A system directory cannot store this copy</summary>

Move the extracted copy onto a writable folder, away from read-only and protected paths.
</details>

<details><summary>SmartScreen Warning Notice</summary>

When you extract the zip archive and run `setup`, you may encounter a SmartScreen warning. This is a common message for new downloads on Windows, and you can click 'More info' for further options.
</details>

<details><summary>SmartScreen warning on new zip file</summary>

When you download a new zip file, Windows may show a SmartScreen warning indicating that it is from an unrecognized source. You can review the More info option for additional details.
</details>

<details><summary>Partial extraction leaves the folder incomplete</summary>

Delete the half-extracted folder, extract the zip again into a fresh folder, and start `setup` from there.
</details>

<details><summary>Setup requires all files</summary>

Make sure to keep `setup` in the same folder with the other extracted files. If `setup` was copied elsewhere, please return it to the original folder or extract the zip again.
</details>

## Short FAQ

> Can I pin it to the taskbar?

Yes. Open the program, right-click its taskbar icon while it is running, and choose Pin to taskbar.

> Will that slow preparation come back on every later start?

No. Later starts skip it because the local files were prepared a single time.

> The zip created an extra nested folder. Where is the start file?

Open folders until you find `setup` and the other files in the same location.

> SmartScreen popped up the first time I tried to open this. Which buttons do I use?

Choose More info, then Run anyway. That notice shows once because the file is unsigned.

> Before a new zip covers the old folder, what happens to files I created in it?

They need to be moved aside first. After that, download the later archive and extract over the old folder.

## About the project

Updates arrive as new archives, not as patches to the existing folder.

A shortcut on the desktop is a Windows feature: right-click `setup`, choose Send to, then Desktop.

To use the program, first extract the zip archive to your desired location. Then, start the file named `setup`, and the main window will appear.

Start from an unpacked zip by running the file named `setup`. Later on, download the new archive and start it the same way.

---

## Quick start

- The zip itself is not where you run the program.
- Extract it before any start.
- Open `setup` from the extracted folder.

---

## Capabilities

In short:

* The files needed to run the program are located in the same folder as `setup`
* You are not walked through a wizard, and you do not pick a destination folder.
* Nothing keeps running in the background once the window is closed.
* A network share can host the folder, provided programs are allowed to run from the share.
* Settings live beside `setup` in the same folder.
* The Program Files directory is not touched.
* The program runs directly from the extracted folder without a setup wizard or directory selection.
* An unsigned file may draw a single warning from Windows.
* Runs from a standard user account; no admin prompt appears.

---

## What helps

Send one concrete note. A long list of maybes is less useful.

You don't have to suggest a design. If the program interferes, that's enough to take action.

Please provide bug reports with steps to reproduce and your Windows version.
