# jinsb

iOS 27.0 - 27.2.1, and the betas from 27.0 beta 3 to 27.2.

**Does not work in LiveContainer** (it converts the app to arm64). Install the IPA directly, with a signing tool that keeps arm64e.

<img src="docs/duo_home.jpg" width="320" alt="iPhone Duo home screen with Atria, NetHUD and 2nd">

![status cluster on the iPhone Duo](docs/duo_cluster.png)

![MilkyWay on the iPad](docs/milkyway_ipad.jpg)

![NetHUD on the iPad](docs/nethud_ipad_zoom.png)

## Tweaks included

| tweak | what it does |
|---|---|
| NetHUD | upload and download speed in the status bar |
| 2nd | date under the status bar clock |
| MilkyWay | apps in floating windows, opened by a long press in the app switcher |
| Atria | home screen layout; off by default |
| Dock5 | five icons in the dock; iPhone Duo only |
| DuoMirror | for the left hand: dock on the left edge, and Reachability; iPhone Duo only |
| Cylinder | page effects on the home screen |
| RealActionButton | one press and two presses of the Action button do what you choose; holding it stays as set in iOS |
| ClipLog | history of copied text and images, opened with a swipe up on the keyboard. iOS may ask "Allow Paste" when something is copied: ClipLog keeps it once you allow it |
| Themes | icon themes in the SnowBoard / Anemone format, from the Files app: jinsb/Themes |
| Fonts | another font for SpringBoard: one that iOS has, or your own from the Files app: jinsb/Fonts |
| KeyboardStyle | black keyboard, or a picture or colour behind the keys, in all apps; pictures from the Files app: jinsb/Keyboard |

## Tweaks in the built-in source

| tweak | what it does |
|---|---|
| ClearDock | removes the glass behind the floating dock (iPhone Duo, iPad) |
| LabelFade | fades or hides the names under the icons |
| NoPageDots | hides the page dots |

## Tweaks for apps

In the Apps tab: choose the app and tap Inject. It lasts until the app is closed.

| tweak | what it does |
|---|---|
| Facebook Plus Lite | no ads in posts and Reels, stories seen anonymously, tabs hidden |
| YouTube Lite | no ads, playback in the background |
| X Lite | no promoted posts |
| TikTok Lite | no ads in For You |

A source of your own: `source_template/`.

## Keeping the tweaks running

Tweaks from sources are scripts. Once started they live in SpringBoard itself, or in the app they are for, and need jinsb no more: they go on when it is closed, until a respring, a restart or the end of that app. The next Inject finds them there and carries on with them. "Stay without jinsb" (the gear on the Log tab, on at first) turns that off; a script this does not work for runs in jinsb, like the rest.

Of the tweaks that are part of jinsb, 2nd, NetHUD (the line at the top), ClipLog, RealActionButton and Themes do the same. The effect of Cylinder stays until a respring too. The others run inside jinsb: without more, they stop when it is closed. And no tweak outlives a respring. Three more switches are for that, all off at first:

| switch | what it does |
|---|---|
| Keep the tweaks running | swiping jinsb away in the app switcher only removes its card: it goes on in the background. If jinsb ends all the same, and after a respring, it comes back in the background and injects again |
| Also after a restart of the iPhone | the same after a restart, once the iPhone has been unlocked |
| Apps with tweaks cannot be swiped away | an app entered in the Apps tab keeps its tweaks until it ends for another reason |

- It needs Background App Refresh (Settings > General) for jinsb; Low Power Mode may switch that off.
- Coming back takes some ten seconds after jinsb has ended and about half a minute after a respring, at worst some minutes. The tweaks that run in jinsb are off in between; the others only after a respring.
- Every start is a full injection, with the same risk as a tap on Inject. After a crash during one or in the minute after it, after four such starts without a quiet hour in between, and after a second restart of the iPhone within an hour, jinsb waits for you.
- Respring in jinsb is the way to turn the tweaks off: they stay off until the next Inject.
- An app's tweaks are not started again when the app was closed. Do that in the Apps tab.

How it works is at the top of `jinsb/resident.js`, `jinsb/Resident.m` and of `jinsb/KeepRunning.m`.

## Build

    TEAM=<team id> BID=<bundle id> ./build.sh
    tools/make_stay.py                                                      # before a build in Xcode: jinsb/stay.json (build.sh does it)
    tools/make_fat.sh build/Build/Products/Debug-iphoneos/jinsb.app out     # one app for every device

## Licence

terminus is GPL-3.0. Its third-party parts and the tweak sources keep their own licences. `jinsb/Cylinder` is from [ios-cylinder](https://github.com/vishalvinjapuri/ios-cylinder) (AGPL-3.0), with Lua (MIT) and the effect scripts of Cylinder and Cylinder Reborn (MIT); the licence texts are in that folder.
