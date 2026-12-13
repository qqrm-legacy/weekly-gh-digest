<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="public/brand/walzer.svg" />
    <img src="public/brand/walzer-black.svg" alt="Walzer" width="320" />
  </picture>
</p>

<p align="center">
  Songs in a few lines of JavaScript, small enough to ship in any app,<br />
  with sampled instruments and studio effects instead of a plain MIDI synth.
</p>

<p align="center">
  <a href="https://github.com/DominikScholz/walzer/actions/workflows/ci.yml"><img src="https://github.com/DominikScholz/walzer/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License: MIT" /></a>
</p>

<p align="center">
  <a href="https://dominikscholz.github.io/walzer/">Open the browser editor</a>
</p>

![The Walzer editor](docs/images/screenshot.png)

> [!NOTE]
> **Walzer is at an early stage and we are still figuring things out.** The whole language (its functions, their parameters and the notation inside the strings) and many design decisions of the project may still change.

## Why Walzer

Walzer aims to be the three.js of audio. It has two parts:

- **An interactive editor** in the browser, where you (or an agent) write a song and hear every edit live.
- **A rendering library** that plays the finished song inside your app: in the browser as WASM, or natively as a Rust crate or C library.

Most apps that want music either ship large audio files or play them through a stock General MIDI synth. Walzer gives you a third option: a song is a short text file, and a small engine (about 350 KB of gzipped WASM, plus the samples you use) renders it at runtime with sampled instruments, filters, reverb and sidechain mixing.

Walzer is **AI-first**. Its design assumes an agent will write many of the tracks:

- A song is a few lines of JavaScript: short notation strings for the notes and plain method calls for the sound ([language reference](docs/API.md)).
- Mistakes fail fast with a plain message and a line number, such as `Line 3: sound(...).revreb is not a function`, and a valid song compiles to a JSON score an agent can read and check.
- `npm run render -- song.music.js --wasm` turns a song into a WAV file from the command line, so an agent can render its work without a browser. If a sample cannot be loaded, the render stops with an error that names it; `--fetch-samples` downloads on-demand samples too.
- The WASM engine in the browser and the native engine render the same audio, so the WAV an agent checks is what your app plays.

## A song in a few lines

To write and play songs in your app, install the library:

```sh
npm install walzerjs
```

<!-- prettier-ignore -->
```js
import { chord, note, song, sound } from "walzerjs";

const kick = sound("bd*4");
const bass = note("c2 ~ g1 ~").sound("bass").gain(0.2).duck(0.4);
const keys = chord("<Cm7 Abmaj7>").voicing().sound("keys").gain(0.06).room(0.3)
  .during("2-4 6-8");

export default song(
  { title: "Eight bars", bpm: 104, bars: 8 },
  { kick, bass, 0.5: { keys } },
);
```

Each constant is a named track, and `song()` exports one eight-bar loop that repeats seamlessly. `.during("2-4 6-8")` picks the bars of the loop a track plays in (counted from 0, end excluded). Grouping `keys` under `0.5` makes it fade in once your app raises the intensity (0 to 1) to 0.5, so the music follows what happens in your app or game.

Because a song is a plain JavaScript module, you can import it directly: `const player = await play(mySong)` starts it and `player.setIntensity(0.9)` brings in the upper layers ([playing a song in an app](docs/API.md#playing-a-song-in-an-app)).

## The language

A song is built from **parts**: `note("c3 e3 g3")`, `sound("kick ~ snare ~")`, `degree("0 2 4")` or `chord("<Dm7 G7>")`, joined with `stack()` when a track needs layers. Function and parameter names are whole words; there are no one-letter names. The string is one bar of steps in a short notation (`"bd*2 [~ sd]"`, `"<c3 g2>"`, `"hh(3,8)"`). Methods change the part: its rhythm (`.fast()`, `.struct()`, `.every()`), its pitch (`.scale()`, `.voicing()`, `.inversion()`, `.transpose()`) and its sound (`.sound()`, `.lpf()`, `.room()`, `.duck()`). `song()` takes the settings (`bpm`, `bars`, `seed`, `each`, `master`) and the parts by track name.

Walzer expands every notation string bar by bar into a plain list of notes and compiles that list into a score. There is no pattern engine behind it: a setting such as `.lpf("400 800")` or `.pan(rand)` is read once for each note, when the note starts.

> [!IMPORTANT]
> **The notation inside the strings is experimental and subject to change.** Function names, the notation's symbols and their meaning may change between versions. **AI agents should always reference the latest docs**, [docs/API.md](docs/API.md) of the version in use, and not rely on what they remember of this or any similar language.

Notation of this kind, the mini-notation, was originated by [Tidal Cycles](https://tidalcycles.org) and Alex McLean; Walzer's strings use its best-known symbols and owe the idea to that work. The evenly spread rhythms written as `"x(3,8)"` follow E. Bjorklund's algorithm, which Godfried Toussaint described for music as Euclidean rhythms. Walzer's reader for the notation, its functions and its engine are its own. They cover only what the [language reference](docs/API.md) lists, and code written for other environments does not run in Walzer.

Thanks to the Tidal Cycles and Strudel communities, and to Alex McLean and Felix Roos in particular, for pioneering this way of writing music as code.

## How it plays

A song compiles to a portable JSON **score**: one loop of notes, sounds and effects, with no JavaScript left in it. A small Rust engine plays it:

| Engine                 | Where                                | Use it for                           |
| ---------------------- | ------------------------------------ | ------------------------------------ |
| **Rust engine (WASM)** | Browser, in an AudioWorklet          | The editor, and web apps and games   |
| **Rust engine**        | Native: Rust crate, C library or CLI | Native apps and games, WAV rendering |

Both are the same Rust code and render the same audio, so what you hear in the editor is what your app plays. The engine repeats the loop seamlessly, carrying notes, echoes and reverb tails across the wrap.

## Try it

You need Node.js 22.12 or newer. Rust is only needed to change the engine or use the native one: a prebuilt WASM build is checked in.

```sh
npm ci
npm run dev
```

Open http://127.0.0.1:4173, pick an example and press **Play** (or Ctrl/Cmd+Enter). Edits take over at the next bar without stopping the music. Press Play again to pause, and click the timeline to jump to any position.

## Features

- **Notes:** notation strings for the steps of a bar, builders (`seq()`, `cat()`, `euclid()`) for computed notation, methods for time, rhythm and layering, signals (`sine`, `saw`, `tri`, `square`, `rand`, `perlin`, `curve()`) for values that move, and seeded randomness that repeats with the loop.
- **Harmony:** scales from [Tonal](https://github.com/tonaljs/tonal)'s scale dictionary (`@tonaljs/scale-type`, MIT), and chord symbols (`"<G A Bm7 D/F#>"`) in root position or voiced with Tonal's voicing packages (`@tonaljs/voicing`, MIT). `.voicing()` defaults to `"full"`, with `"rootless"`, `"drop2"` and `"close"` as alternatives, plus `.inversion()`. Write a progression once and let voiced chords, bass (`.rootNotes()`) and arpeggios (`.arp()`) follow it.
- **Sounds:** synths (supersaw, pulse, FM, additive, noise, ZzFX), the uzu-drumkit as the default drums, a sampled grand piano, orchestral percussion and vocal syllables, with General MIDI soundfonts and VCSL instruments loaded on demand; filters with envelopes, distortion, phaser, delay, reverb and sidechain ducking.
- **Editor:** live highlighting of the notes that are sounding, completion, hover help for every notation string, interactive controls for sound settings, and a timeline with clips you can drag and gain sliders that rewrite the code.
- **Embedding:** seamless loops, sample-accurate scheduling, an intensity control that fades layers in and out, and a C ABI for native apps and game engines (with an optional [Firewheel](https://github.com/BillyDM/firewheel) node).
- **Sandboxed:** the editor compiles each song in a sandbox with no network access, so you can try code someone sends you.

## Render from the command line

```sh
npm run render -- examples/melange-fable.music.js --wasm
npm run render -- examples/kanal-fable.music.js --wasm
```

This writes WAV files to `artifacts/`. The render uses the bundled sounds; add `--fetch-samples` to download on-demand ones too (General MIDI soundfonts, VCSL instruments, `samples()` packs). If a sample cannot be loaded, the render stops with an error that names it; `--allow-missing` renders the song without those notes. To use the native engine instead, run `npm run native:build` once and drop `--wasm`. See [native integration](docs/NATIVE.md) to embed it in an app or game.

## Documentation

- [Language reference](docs/API.md): songs, notation, functions, sounds, and embedding in apps
- [Changelog](CHANGELOG.md): what changed in 0.2.0, and how to migrate a song from 0.1.0
- [The editor](docs/EDITOR.md): playback, live editing and the timeline
- [Native integration](docs/NATIVE.md): Rust API, C ABI and Firewheel
- [Architecture](docs/ARCHITECTURE.md) and [sound design](docs/SOUND-DESIGN.md)

## Contributing

Issues and pull requests are welcome. Walzer's language is its own and is developed from its own docs: contributors and AI agents must not read Strudel or Tidal Cycles source code, consult their documentation, or run or test against them. See [CONTRIBUTING.md](CONTRIBUTING.md) for the full rules, setup and tests.

## License

Walzer's own code, example songs and sounds are [MIT](LICENSE). Third-party code, dependencies and bundled sounds retain their own licenses and notices; see [docs/LICENSING.md](docs/LICENSING.md) and [THIRD_PARTY_NOTICES.txt](THIRD_PARTY_NOTICES.txt).
