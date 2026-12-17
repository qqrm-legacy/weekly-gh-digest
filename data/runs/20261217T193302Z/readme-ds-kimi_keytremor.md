# keytremor

[![test](https://github.com/ds-kimi/keytremor/actions/workflows/test.yml/badge.svg)](https://github.com/ds-kimi/keytremor/actions/workflows/test.yml)

keytremor reads what you type on a MacBook from the laptop's built-in motion sensor.

![keytremor reading keystrokes from a MacBook's motion sensor in real time](docs/media/demo.gif)

The red line is the motion sensor, live. Each spike is one keystroke, and the tag above it is the letter the model read from that spike's 130 ms of vibration. The clip replays a real typing session the model never trained on. It read the Declaration of Independence back as *"that they are endowed by their creator with"*.

Apple Silicon MacBooks have an accelerometer and a gyroscope inside. On macOS 26 and macOS 27 any app can read them 800 times a second, with no permission prompt and no indicator. Every keystroke shakes the laptop a tiny bit, and each key shakes it a little differently because it sits at a different spot on the chassis. I trained a small neural network on those vibrations. It needs no microphone, no camera and no keylogger.

On typing sessions it never saw, it recovers 87.9% of the characters when it knows *when* each key went down. An app can get that timing with no permission either: macOS's `HIDIdleTime` counter, the trick [BRUTUS](https://arxiv.org/abs/2609.21569) uses, caught 99.7% of key presses within 3 ms of the keyboard ([details below](#what-these-numbers-assume)). Its first guess is the right key 68% of the time. With 31 keys, guessing blindly gets 3%.

**Update, 2026-12-15:** on the same recordings, with no new data, a better language model and a test-time adaptation step raise this from 87.9% to 91.5% of characters, and the first guess from 68% to 70%. The 87.9% figure is the one published at release and stays below for reference. [What changed](#update-2026-12-15-same-data-better-decoding).

**Update, 2026-12-16:** a larger word list for the language model, still from public-domain books and never from the typing prompts, takes this to 93.0% of characters and 81.8% of whole words. The first guess does not change. [Details](#update-2026-12-16-a-larger-word-list).

**About "trained on your own typing":** this is a proof of concept, one person on one laptop. Today the model learns from a few minutes of the target's own typing, because I only had my own typing to train on. That is a limit of this demo, not a protection. Much of the signal comes from where each key sits on the chassis, and that is the same on every MacBook of a given model, whoever types. Someone with more data could record many people, typing styles and machines of the same model, and train one general model that reads a new person with no training on them at all. I have not built or measured that model. It is the obvious next step for anyone with the resources, so do not count on the per-person training as a defense. More in [Limits](#limits).

The attack is not mine. [BRUTUS](https://arxiv.org/abs/2609.21569) described it first, without code. I wanted to know how bad it really is on my own laptop, and whether it can be detected or jammed, so this repo has the attack, the full evaluation and a few defenses.

## Try it

You need an Apple Silicon MacBook, Python 3.11+ and the Xcode command line tools (`xcode-select --install`). I tested on a MacBook Air M5 with macOS 26.6.2, and rechecked on macOS 27.3 (build 26C62) on 2026-12-15: both sensors still stream at 800 Hz and `HIDIdleTime` is still readable, with no permission prompt. M1 to M4 are untested, so please report what you get. Apple's `/usr/bin/python3` is 3.9: if `make` complains, `brew install python@3.12` and use `make PY=python3.12 venv helpers`.

```bash
git clone https://github.com/ds-kimi/keytremor && cd keytremor
make venv helpers
.venv/bin/keytremor play
```

Your browser opens a small game with three steps.

1. You teach it. Type the sentences on screen, mistakes and all. 3 minutes unlocks the game, but I recommend 15, because the model improves a lot with more of your typing. (The full evaluation used about 1,200 keystrokes per session, over 7 sessions.)
2. It trains, which takes about 10 seconds on the Mac's GPU.
3. You play. Type anything. Your keys appear on top and the sensor's guesses below, in white when right and red when wrong. The big number is how much of your typing it is reading.

After a short teaching round you will score lower than the numbers on this page, which come from about 30 minutes of recorded typing. "Teach it more" adds another round, and every round you type is kept and used.

![The game: what you typed on top, what the motion sensor read below, the score on the right](docs/media/hero.png)

Everything runs on your Mac and nothing is uploaded. Your recordings stay in `data/`, which is gitignored (see [Privacy](#privacy)). The game needs no permission at all, because it gets key timing from the browser page. By default it uses your keyboard only to know *when* a key went down, so the display lines up, and *which* key it was comes from the motion sensor. `keytremor play --sensor-only` finds the keystrokes from the vibrations too. That is harder and it misses some.

## How it works

Pressing a key flexes and twists the laptop's body by a few hundredths of a g. The gyroscope picks up the twist and the accelerometer picks up the tap, both at 800 Hz. Reading them takes no root, no prompt, and nothing shows up in Privacy settings.

A small residual network learns what each of your keys feels like from a few minutes of your typing. After that it guesses each new key from its 130 ms of vibration, and a language model turns the guesses into words.

The sensors and the keyboard are read by three small Swift helpers in `swift/` (`make helpers`). They stamp everything with the same clock, `mach_absolute_time`, so vibrations and keys line up to the millisecond. The machine learning is Python (PyTorch, scikit-learn).

## Results

One typist (me), one MacBook Air M5, 17,458 labelled keystrokes over 12 short sessions on a desk, a lap and a towel. Every number is measured on whole sessions the model never trained on (leave one session out), so the test session has a different surface and posture from the training ones.

The table uses the 7 sessions that also recorded the gyroscope: 8,212 keystrokes, 4 on a lap, 2 on a desk, 1 on a towel, all recorded in one sitting of about an hour. I have not measured cross-day performance yet.

These are the numbers as published at release (results at commit [`a555062`](https://github.com/ds-kimi/keytremor/blob/a555062/results/attack_extra.json)). The [update below](#update-2026-12-15-same-data-better-decoding) improves them on the same data.

| sensor channels | right key, 1st guess | in top 3 | characters after the language model |
|---|---|---|---|
| accelerometer only | 38.4% | 63.9% | 55.4% |
| accelerometer + gyroscope | 67.9% | 88.3% | 87.9% |
| guessing blindly | 3.2% | 9.7% | |

Both rows use the same folds, the same seeds and the same model, a residual CNN. That is the architecture nested model selection picked most often on the 12 accelerometer-only sessions. Nested selection itself, on all 12 sessions with the accelerometer only, scores 33.4% right key and 41.9% characters.

Many papers split keystrokes at random, which puts the test session in the training set too. In that easier setting keytremor recovers 94.0% of characters. I give it for comparison only, and it is not the number I report.

The full report, with confusion matrices, learning curves and per-surface numbers, is in [`reports/attack.md`](reports/attack.md).

### Update, 2026-12-15: same data, better decoding

After release I looked for accuracy the pipeline was leaving on the table, without recording anything new. Same 7 sessions, same folds, same seeds, same model, same leave-one-session-out protocol ([`results/attack_extra.json`](results/attack_extra.json), `keytremor ablation --part gyro`):

| accelerometer + gyroscope | right key, 1st guess | in top 3 | words after the LM | characters after the LM |
|---|---|---|---|---|
| as published | 67.9% | 88.3% | 69.3% | 87.9% |
| + word-pair language model | 67.8% | 88.4% | 73.1% | 89.2% |
| + word pairs and test-time adaptation | 70.2% | 90.3% | 78.7% | 91.5% |
| + larger word list (2026-12-16) | 67.8% | 88.4% | 76.7% | 91.0% |
| + larger word list and test-time adaptation (2026-12-16) | **70.2%** | **90.3%** | **81.8%** | **93.0%** |

Two changes, neither needs more training data:

- **Word-pair language model.** The decoder used to pick each word on its own frequency. It now also weighs the previous word (`keytremor/bigrambeam.py`), with word pairs counted from the same public-domain novels as the word list, never from the typing prompts.
- **Test-time adaptation (AdaBN).** The network's normalisation statistics come from the training sessions, and a new surface shifts them. They are now re-estimated on the unlabelled session being read (`keytremor/models/adapt.py`). No labels are used, so a real attacker can do the same. It helps most where the surface differs from training (towel: +6 points right key) and does nothing or slightly hurts on the others. It needs a whole session of keystrokes, so the live game does not use it.

Caveats. The character and word numbers still come from the same 42 prose lines, so a 1-point difference is about 24 characters. The right-key gain is measured on all 8,212 keystrokes and is the more solid of the two. Every session was still recorded in one sitting. The other figures on this page (41.9% with the accelerometer on 12 sessions, 94.0% paper-style) were computed with the release decoder and have not been rerun yet.

### Update, 2026-12-16: a larger word list

Same 7 sessions, same folds, seeds and model, rerun with `keytremor ablation --part gyro` ([`results/attack_extra.json`](results/attack_extra.json)). Only the decoder's word list changed, so the right-key numbers are identical and the table above has two new rows.

- **What changed.** The word list and word pairs used to come from 10 novels (16,000 words). They now come from the English books of Project Gutenberg's own top-100 list (61,000 words seen at least 3 times, `scripts/gutenberg.py`). The books were taken from that outside ranking, not picked by hand. Before counting, any book sharing 6 words in a row with the typing prompts is dropped. That filter matters: the top-100 list contains Lincoln's collected papers, which include the Gettysburg Address, the main test text. It also removed 4 other books that share a 6-word phrase with the prompts (an analysis of the US Constitution, The Republic, The Souls of Black Folk, De Officiis).
- **Why it helps.** With the old list, 34 of the 445 words in the scored lines were unknown to the decoder. About half were real typos (nothing can fix those), but the rest were ordinary words like *testing*, *boxing*, *honored* or *dedicate*, which the decoder then forced into a known word. With AdaBN, characters go from 91.5% to 93.0% and words from 78.7% to 81.8%. Without it, characters go from 89.2% to 91.0%. Capping the list at 20,000 or 50,000 words scored lower overall than keeping every word, and higher on no session.
- **Speed.** A 4× larger list made decoding slower at first. Sorting only the 8 best words per span instead of the whole list, and caching each word's character score, brings a 64-key line to about 125 ms on the M5, against about 140 ms before.

Tried in the same pass and not kept, all leave-one-session-out on the same out-of-fold outputs:

- **Soft backspace and Enter decisions.** Even with the true backspace and Enter positions handed to the decoder, characters improve by only 0.3 points (0.7 with AdaBN). The classifier already finds 97% of backspaces.
- **Calibration** (temperature plus per-key bias, fit on the other 6 sessions): from -0.5 to +0.4 points, noise.
- **Timing between keys** as extra evidence: +1.2 points right key at best, and only when the previous key is known for sure. Not worth a decoder term.
- **Re-tuning the decoder constants** (LM weight, out-of-list share, probability floor, word-pair mix): without AdaBN, a heavier LM (+1.2 points) does what a higher temperature did, and it overwrites confident out-of-list words such as names and passwords. With the new list and AdaBN the same choice gives +0.7 points, under the noise level of these 42 lines. The constants stay as they are.
- **Self-training on the session being read** (this retrains the network on the existing data). Each line is decoded with the LM, the decoded characters become labels for the unlabelled test session, and the network is fine-tuned on them. To keep the measure honest, the lines are split in two and each half is read by a network fine-tuned on the other half only. The right key goes from 70.2% to 72.7%, up on all 7 sessions, but characters after the LM only go from 93.0% to 93.4%, under the noise level. Scored on the same lines it was trained on, the right key reaches 82%. That figure only measures how well the network learned to copy the LM's output. It costs a second training per session, so it is not part of the pipeline.

The same caveats hold: 42 prose lines (1 point is about 24 characters), one sitting. The accelerometer-only 41.9% and the paper-style 94.0% further up still use the release decoder.

### What these numbers assume

They measure how well the vibration identifies a keystroke. This is a long way from a finished end-to-end keylogger.

- In the evaluation, keystroke timing comes from the keyboard. Each 130 ms window is cut at the real key-down time, so no keystroke is missed and none is invented.
- An attacker gets the same timing without any permission from `HIDIdleTime`, the method [BRUTUS](https://arxiv.org/abs/2609.21569) uses. It is an `IOHIDSystem` registry value, readable by any process, that resets on each key press. The `kt-hidtime` helper reads it about 400,000 times a second and uses `CGEventSourceSecondsSinceLastEventType` to drop trackpad and mouse events. It calls no Input Monitoring or Accessibility API, so there is no prompt and nothing appears in Privacy & Security. Typing 317 keys with both running ([`scripts/compare_onsets.py`](scripts/compare_onsets.py)), it found 99.7% of the key presses with 99.7% precision, 84% of them within 1 ms of the keyboard's time and 95% within 2.85 ms (worst 4.4 ms). On this Mac, releasing a key almost never resets the counter, so every non-pointer reset is counted as a key-down.
- That timing match is why these numbers should hold with no permission, but it has not yet been measured end to end with `HIDIdleTime` timing. `keytremor record` now saves `hid.csv` beside the keyboard ground truth, and [`scripts/hid_timing.py`](scripts/hid_timing.py) scores it. `keytremor play --hid-timing` uses this timing in the game.
- With keyboard timing, the language model knows how many keys were pressed and where each line ended (Enter is cut at the real key). It is not told where the spaces are. It decodes those itself, and backspaces too.
- The character numbers (87.9% at release, 91.5% after the first update, 93.0% after the second) come from 42 prose lines, about 2,400 characters, which is small. Per-surface right-key rates with the gyroscope are 70.8% on a desk, 70.0% on a lap and 53.5% on a towel.

### Checking the gyroscope

The gyroscope adds 29.5 points, which is large enough that I suspected a leak and audited it ([`results/gyro_audit.json`](results/gyro_audit.json), [`scripts/gyro_audit.py`](scripts/gyro_audit.py)).

| control | right key, 1st guess |
|---|---|
| gyroscope only, no accelerometer | 66.6% |
| gyroscope moved 7.3 s out of line with the keys | 35.2% |
| gyroscope shuffled between keystrokes of the same session | 35.0% |

The gain disappears as soon as the gyroscope stops lining up with the keystrokes, so it comes from the keystrokes themselves and not from some timing or session artefact. It is largest on a desk (+48 points) and smallest on a lap (+21). The chassis twists differently for every key position, and the gyroscope sees that better than the accelerometer does.

## Commands

| command | what it does |
|---|---|
| `keytremor play` | the browser game above |
| `keytremor record` | record the sensor and your keystrokes while you type prompts (for research; needs Input Monitoring) |
| `keytremor eval` | the full evaluation: kNN, CNNs, gradient boosting, nested model selection by session |
| `keytremor live` | the same decoder as a terminal app |
| `keytremor whoreads` | defense: list every process that has the motion sensor open, no root needed |
| `keytremor shield` | defense (experimental): jam the sensor by buzzing the trackpad's haptic motor while you type |
| `keytremor leakcheck` | how much your setup leaks (needs Input Monitoring) |

The shield has four jamming modes (noise, burst, decoy, sync). Strength is capped, the motor runs at most 50% of the time, and `keytremor stop` kills it. I have not yet measured any of them against an attacker who retrains with the jamming on, so do not count on them for protection.

## Limits

- The attacker is ordinary code running as you: an app, a script, a package dependency. On macOS 26.6.2 and 27.3 that is enough to read both motion sensors.
- It needs labelled typing from the same person on the same laptop to train on. There is one typist so far, so I do not know whether one person's model reads another person's typing.
- This repo is a proof of concept, not the ceiling. An attacker with more resources could train a general model on many typists, keyboards and typing techniques (touch typing, hunt-and-peck, different hand positions) so it works without per-victim training data. Treat the per-person requirement above as a limit of this demo, not a defense.
- All numbers are from one MacBook Air M5 on macOS 26.6.2 (sensor access rechecked on macOS 27.3, 2026-12-15). Other models and macOS versions may differ. If you try it, please open an issue with yours and include the output of `bin/kt-imu --probe`.
- keytremor is an independent implementation of the BRUTUS attack, published so the risk and the defenses can be measured in the open. See [`docs/disclosure.md`](docs/disclosure.md).

Only run it on your own typing, on your own Mac. Reading what someone else types without their consent is illegal in most countries. See [Legal](#legal).

## Privacy

keytremor infers keystrokes, so here is exactly what it stores.

- `play` saves your teaching rounds in `data/me/play-*/`: the sensor trace and the characters you typed (`keys.csv`).
- `record` and `leakcheck --keep` save the same in `data/<typist>/<session>/`. They use a system-wide keyboard tap (Input Monitoring permission), so keys you type in other apps during a recording are saved too. Password fields are protected by macOS secure input.
- The shield writes logs to `~/.keytremor/`. The `sync` mode log holds keystroke timings, without the characters.

Delete everything with `rm -rf data/ ~/.keytremor/`. Nothing leaves your Mac.

## Legal

keytremor is non-commercial security research, published so a known side channel can be measured and defended against. It is for your own typing on hardware you own or are authorized to test. You are responsible for how you use it and for following the law where you are. It comes with no warranty and no support, and `shield` drives the trackpad motor at your own risk. It is an independent project, not affiliated with or endorsed by Apple Inc.; Apple, MacBook and macOS are trademarks of Apple Inc.

Full text: [DISCLAIMER.md](DISCLAIMER.md). Third-party notices: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

## Credits

- BRUTUS, "Et Tu, MacBook?" ([arXiv:2609.21569](https://arxiv.org/abs/2609.21569)), for describing the attack.
- [olvvier/apple-silicon-accelerometer](https://github.com/olvvier/apple-silicon-accelerometer) and [taigrr/apple-silicon-accelerometer](https://github.com/taigrr/apple-silicon-accelerometer) (MIT) for the sensor's device and report layout.
- [os6/nospeaker](https://github.com/os6/nospeaker) (MIT) for driving the trackpad's haptic motor.
- The language model's word list comes from public-domain Project Gutenberg books ([`corpus/README.md`](corpus/README.md)).

## Star history

[![Star History Chart](https://api.star-history.com/svg?repos=ds-kimi/keytremor&type=Date)](https://star-history.com/#ds-kimi/keytremor&Date)

## Cite

```bibtex
@software{keytremor,
  title  = {keytremor: reading keystrokes from a MacBook's motion sensors},
  author = {Kuc, Kimi},
  year   = {2026},
  url    = {https://github.com/ds-kimi/keytremor},
  license = {MIT}
}
```

Made by Kimi Kuc. MIT license, see [LICENSE](LICENSE) and [DISCLAIMER.md](DISCLAIMER.md).
