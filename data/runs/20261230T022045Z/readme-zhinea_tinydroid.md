<p align="center">
  <img src="assets/banner.svg" alt="Tinydroid: an entire Android emulator in 50 MB of RAM" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-free%20for%20personal%20use-2747FF" alt="License: free for personal use"></a>
  <img src="https://img.shields.io/badge/runs%20on-Windows%20%C2%B7%20Linux%20%C2%B7%20browser-2747FF" alt="Runs on Windows, Linux and in the browser">
  <img src="https://img.shields.io/badge/Android-11%20(API%2030)-2747FF" alt="Android 11, API 30">
</p>

> [!WARNING]
> Tinydroid is not affiliated with any token, coin or crypto community. If anyone uses the name Tinydroid for one, it is not us. That includes the token on Solana.

**The same app on the same Android™ 11: 2,962 MB of RAM in Android Studio's emulator, 6 MB in Tinydroid.**

Tinydroid runs Android apps without running a phone. There is no emulated computer, no kernel to boot and nothing to switch on in the BIOS. Start it, drag an APK into the window, and use the app.

So it is not an emulator. It is a compatibility layer, like [Wine](https://www.winehq.org), but for Android apps.

| [Markor](https://f-droid.org/packages/net.gsantner.markor/) open on Android 11 | Android Studio's emulator | Tinydroid |
|---|---|---|
| Memory | 2,962 MB | 6 MB |
| On the disk | 3.2 GB | 120 MB |
| Virtualization | needed to be fast | not needed |

An app that somebody is using takes more than one that waits: 25 MB on average over 84 open-source apps, Android included. [How this was measured](docs/usage.md#measurements)

It is experimental. Most of the open-source apps we tried work, some do not: see [what works](#what-works).

**Tinydroid must not be used for botting, mass account creation, cheating or any other kind of abuse.** That is why it runs [one device per computer](#one-device-per-computer), and no setting changes that.

## Get it

Tinydroid is free for personal use and for developers who work alone, also for apps that they sell. Companies need a [paid license](#license).

**Windows** (64-bit, Windows 10 1803 or newer): download the ZIP from [Releases](https://github.com/zhinea/tinydroid/releases), unpack it, run `tinydroid-v<version>.exe` and drag an APK into the window. The program is not signed, so Windows may warn that the publisher is unknown, and Windows Defender may flag the download. [Why, and how to check](docs/usage.md#a-virus-warning).

**Linux** (x86-64): unpack the `.tar.xz` from the same place or [build it](docs/building.md), then

    ./tinydroid --serve 8080 --net

and open http://localhost:8080.

**Browser**: the same runtime as WebAssembly, slower, without a JIT. See [building.md](docs/building.md).

Once a day the packages report how well Tinydroid ran, which apps crashed, and what kind of computer it runs on. The home screen says so before anything is sent. [What is sent, and how to turn it off](docs/privacy.md)

## For app developers

    adb connect localhost:5555
    adb install app-debug.apk
    adb logcat

Android Studio, Gradle, Flutter and React Native find the device like any other. On Linux, start it with `--adb` for that. `logcat`, `am instrument`, `run-as`, `forward` and `reverse` work, and your app reaches the computer as `10.0.2.2`, as in the official emulator. Only a debugger (JDWP) is missing so far. [More about adb](docs/usage.md#developing-with-adb)

## How it fits into 50 MB

Emulators run a whole phone: a kernel, its drivers, some hundred processes. Tinydroid leaves the phone away and keeps what apps see of it.

- **One process.** The framework of AOSP 11 runs on an own virtual machine for DEX code with a JIT, next to the app.
- **ARM64 libraries** are translated to x86-64 while they run. There is no guest kernel: their system calls are answered by Tinydroid.
- **System services**, windows, text, OpenGL ES and video decoders are written anew in Rust and Java, and take memory only when an app uses them.
- **Memory that nobody touches** is packed after a moment and unpacked when it is needed again.

The details are in [an architecture document](docs/architecture.md).

## One device per computer

Tinydroid is made for trying and developing apps, so it cannot be used to run a farm of phones. This is part of the source code, not a setting:

- A computer runs one Tinydroid. Starting it again shows the window that is already open.
- `adb` and scripts can tap, type and read the views only in apps that you are developing (debuggable ones).
- It has no replacement for Google's services, no root, and says honestly that it is Tinydroid. Apps that insist on a certified phone will not run.

## What works

Apps made with Android's own views, Jetpack Compose, Flutter, React Native, web pages inside, or C and C++. OpenGL ES 3, video in H.264 and H.265, sound, files, the clipboard, split APKs, and the network.

368 free apps from F-Droid were tried with it: 169 do what they are for, 179 start but mostly want an account, a server or a second device before they show more, and 20 do not work. [The list](docs/apps.md)

Not there: camera, Bluetooth, Google Play and everything that needs it, 32-bit libraries. Heavy 3D games stutter without a graphics card. Web pages inside apps need Chrome or Chromium on the computer. [All limitations](docs/usage.md#limitations)

## Contributing

An app that does not work is the most useful report there is: its name, where to get it, and the log. [CONTRIBUTING.md](CONTRIBUTING.md) says how to build, test and send a change. Tinydroid speaks English, Indonesian and Simplified Chinese so far, and [another language is one text file](CONTRIBUTING.md#translating). [Documentation](docs/)

## Support

If you want to support the development of Tinydroid, you can do that through [GitHub Sponsors](https://github.com/sponsors/zhinea).

A report about an app that fails, or a repair, helps just as much.

## License

Tinydroid is under the [PolyForm Noncommercial License 1.0.0](LICENSE), with one more permission for developers who work alone.

**Free:**

- Personal and other noncommercial use.
- Individual developers who work alone may use Tinydroid to develop and test their own apps, also if those apps cost money or earn some. The license itself does not say this, so it is given here and in [NOTICE](NOTICE) in addition.
- Charities, schools, universities, public research and the other organizations that the [license](LICENSE) names under "Noncommercial Organizations".

**A paid license is needed** if

- a company uses Tinydroid, whether the app that it works on is free or paid, or
- Tinydroid becomes a part or a feature of another product.

For a paid license, or if you are not sure what holds for you, write to [fadla@biome.id](mailto:fadla@biome.id).

Android's system files and some libraries belong to others and have their own licenses, listed in [NOTICE](NOTICE).

Android is a trademark of Google LLC. Tinydroid is an independent project and has no connection with Google.
