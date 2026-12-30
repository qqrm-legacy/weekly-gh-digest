<!-- Built with github-readmes. The pictures are generated files, edit the spec and build again. -->

<a id="top"></a>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (min-width: 760px)" srcset="docs/img/readme/wet-pixels.lg.still.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/img/readme/wet-pixels.sm.still.svg">
    <source media="(min-width: 760px)" srcset="docs/img/readme/wet-pixels.lg.svg">
    <img src="docs/img/readme/wet-pixels.sm.svg" width="100%" alt="Wet Pixels. Pixel art, solved. With dynamic lighting.">
  </picture>
</p>

<blockquote>
  <p align="center">
    <em>“Pixel artists, I'm sorry.”</em><br>
    — numbers
  </p>
</blockquote>

<p align="center">
  <a href="#agent-skill">Install</a> · <a href="https://github.com/DeadInternetStudios/wet-pixels/releases/tag/v0.2.0-alpha.1">0.2.0&nbsp;alpha.1</a> · <a href="#light-at-three-sizes">Light</a> · <a href="#docs">Docs</a> · <a href="LICENSE">MIT</a>
</p>

<p align="center">
  <strong>Real 2D pixel art on your canvas. The same pixels act as smart objects in your game engine.</strong><br>
  Make any kind of pixel art game in Godot or any other engine with the Wet Pixels AI skill.<br>
  In Godot, control real-time 3D lighting, weather and time of day across the entire scene.
</p>

<p align="center">
  <a href="#agent-skill"><strong>To install, just point your agent to this page.</strong></a><br>
  Then type <code>/pixel XXX</code> in Claude Code or <code>$pixel XXX</code> in Codex.<br>
  For best results, I recommend <strong>Astra 6.3</strong>, <strong>Opus 5.6</strong> or <strong>Sonnet 5.6</strong>.
</p>

<p align="center">
  <strong>What I’m tackling</strong><br>
  Inconsistent art &nbsp;·&nbsp; Mixed pixel sizes<br>
  Inconsistent palettes &nbsp;·&nbsp; Flat lighting<br>
  Sliding feet &nbsp;·&nbsp; Jittery animation<br>
  Flickering outlines &nbsp;·&nbsp; Broken parallax<br>
  Static shadows &nbsp;·&nbsp; Rain through roofs
</p>

<p align="center">
  <a href="launch/moon-gate.mp4">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="launch/moon-gate.png">
      <img src="launch/moon-gate.webp" width="768" alt="A fox parries a bolt in the rain. The view swings around the stage, then separates the paint, normals, shadows and reflections.">
    </picture>
    <br>
    <strong>▶ Moon Gate</strong> · 32 seconds · Full video
  </a>
</p>

At the parry, the fight freezes and the camera turns to show the stage in profile. Watch the red light cross the fox’s mask. The highlights and shadows move while the drawing stays still.

**Every scene makes the next one easier.** When I solve a problem in one scene, I turn the fix into a tool you can use in the next. The same [hand socket](docs/game.md#give-each-light-a-home) that keeps a lantern in place can hold a sword or a fishing rod through an entire walk cycle.

## Agent skill

Send your agent the link to this page with one request.

> Install the [Wet Pixels skill](skills/pixel/SKILL.md) in this project. Follow the [setup instructions](docs/install.md#skill-in-an-existing-game) and run the health check.

Replace `XXX` with what you want. Try the bundled ghost first, even in an empty project.

```text
/pixel Show the ghost at 3×.
Export its sprite sheet.
Include the frame data.
```

In Codex, start with `$pixel`. Here’s a request you can try with your own art pack.

```text
$pixel Find my run cycle.
Keep the original timing.
Show where the feet slide.
```

Your LLM uses the same local tools you can call from Python or the command line. Drawing, animation and [sprite sheet export](docs/program.md#export-a-sprite-for-any-engine) work without Godot. [See which commands write files](docs/program.md#what-touches-disk).

## Try it

<p align="center">
  <a href="./docs/install.md">
    <img src="docs/img/readme/badges.svg" width="400" alt="Requires: Python 3.10+, Pillow 10+; Export: PNG, JSON, WebP.">
  </a>
</p>

To export the ghost yourself, you only need Python and Pillow. On macOS or Linux, run these commands from the source folder.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install .
pixel doctor
```

[Windows and ZIP installs](docs/install.md)

```sh
pixel import skills/pixel/scripts/wet_pixels/screen/ghost.png --clip ghost -o build/ghost
pixel proof build/ghost --scale 3 -o build/proof.png
pixel export build/ghost --no-godot -o build/sheets
```

Open `build/proof.png` to check the drawing. In `build/sheets`, **ghost.png** holds the pixels and **actor.json** says where each frame starts, how long it lasts and where to put it. The editable layers stay in `build/ghost`.

<details>
<summary><strong>Use Python</strong><br>Read the pivot and save a frame</summary>

```python
from wet_pixels import Drawing

ghost = Drawing.load("build/ghost")
print(ghost.size, ghost.pivot)
ghost.flatten(0).save("build/frame.png")
```

</details>

<details>
<summary><strong>Use your own artwork</strong><br>Open a ZIP or Aseprite export</summary>

```sh
pixel catalog pack.zip -o build/inventory.json
pixel plan pack.zip --member "Knight/Run.png" --cell 48 48 --ms 80 -o build/run.json
pixel stage build/run.json --no-godot -o build/layout.png
```

Use the member name from your inventory. With a matching Aseprite file or exported JSON, leave out `--cell` and `--ms` to read the artist’s timing. [See how the importer matches files](docs/program.md#inspect-the-source).

</details>

<p align="center">
  <picture>
    <source media="(prefers-reduced-motion: reduce) and (min-width: 760px)" srcset="docs/img/readme/workflow.lg.still.svg">
    <source media="(prefers-reduced-motion: reduce)" srcset="docs/img/readme/workflow.sm.still.svg">
    <source media="(min-width: 760px)" srcset="docs/img/readme/workflow.lg.svg">
    <img src="docs/img/readme/workflow.sm.svg" alt="Import, Bring a sheet or a ZIP. Edit, Mark hands, feet and pivots. Inspect, Trace a pixel to its layer. Export, Save sheets and frame data">
  </picture>
</p>

## What the camera sees

<p align="center">
  <a href="launch/moon-gate-layers.png"><img src="launch/moon-gate-layers.png" width="768" alt="Nine views of a single parry. The bridge turns sideways, revealing the flat scenery, the unlit paint and the normal map."></a>
</p>

The fox stands on a flat cutout. The paving runs back to the railing. The sky sits behind both. Turn the scene sideways and you can see which drawings stand upright, which lie flat and where the shadows fall.

I moved the camera for this film. In a game, the stage keeps the camera fixed to the pixel grid. Moon Gate is a studio demo. To run a scene and edit its source, try the [first room](docs/game.md).

## Fix a pixel once

Draw a leaf once. Its pixels keep their link to the original layer as the branch sways. Move a lamp and the leaf casts a moving shadow.

Spot a wrong color mid-sway? Pick the pixel to trace it back to the drawing. See which poses use it before you apply the fix. If the mistake only appears when two branches cross, limit the correction to that overlap.

[Trace a pixel](docs/corrections.md#trace-a-screen-pixel) · [Edit a pose](docs/corrections.md#edit-a-pose) · [Check what moves](docs/game.md#check-what-the-motion-uncovers)

<p align="center">
  <a href="./docs/game.md#wind-through-a-tree">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="docs/img/readme/maple.still.svg">
      <img src="docs/img/readme/maple.svg" width="400" alt="One maple in the wind: 84 wind poses, 5 painted layers, 39 distinct arrangements.">
    </picture>
  </a>
</p>

## Light at three sizes

<p align="center">
  <a href="launch/light-and-weather.mp4">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="launch/light-and-weather.png">
      <img src="launch/light-and-weather.webp" width="768" alt="Three drawings of the same mechanic at 16, 32 and 64 pixels under moving blue and amber lamps.">
    </picture>
    <br>
    <strong>▶ Light at three sizes</strong> · 24 seconds · Full video
  </a>
</p>

Watch the orange light travel from the mechanic’s helmet to the wrench. As snow covers the stones, the reflections disappear. They come back when the snow melts.

### Work on a running scene

The real-time lighting and weather renderer uses **Godot 4.8 stable**. Continue with the ghost from the first example.

```sh
pixel plan build/ghost --cycle --interaction --size 160 96 -o build/lights.json
pixel live build/lights.json --at 5600 --view lit
```

Drag the blue lamp past the ghost. Click a pixel and check the terminal to see where it came from. Save a new lamp color in the plan. If the edit fails, the viewer keeps the last good scene.

### Change the whole scene

Press **D** for noon or **N** for midnight. Watch the light change on the ghost, the ground and the backdrop. Press **S** for snow and **C** to clear the weather. In the [standalone viewer](docs/program.md#make-a-playable-stage), press **R** for rain and watch the wet ground pick up the lamps’ reflections. In the live editor, **R** rebuilds the scene.

| Take it further | What to use |
| --- | --- |
| Share a scene that opens offline in Chrome | `pixel stage build/lights.json -o build/lights.html` with the [matching Web export templates](docs/install.md#offline-chrome-export) |
| Capture a lit still, GIF, APNG or WebP | [Render a take](docs/program.md#direct-a-take) with Godot and a graphics device |
| Run inside a game | [Sync a stage](docs/program.md#hand-off-to-a-game) and control the lamps, weather and actors from GDScript |
| Keep footprints and water after loading a save | [Record and replay the stage](docs/state.md) |

See the [alpha notes](docs/alpha.md) for renderer limits and experimental features.

## Studio stills

<p align="center">
  <a href="launch/spin-cycle.png"><img src="launch/spin-cycle.png" width="400" alt="A calico reaches for a soap bubble outside a neon laundromat, reflected in the rain."></a>
  <a href="launch/bigger-fish.png"><img src="launch/bigger-fish.png" width="400" alt="A puffin in oilskins leans toward a whale at sunset. Blue light runs down the fishing line."></a>
</p>

**Spin Cycle** catches the instant Miso’s paw meets a soap bubble. In **Bigger Fish**, the whale lights up the water all the way to Kip’s fishing line.

## Docs

| Start here | What you can do |
| --- | --- |
| [Install Wet Pixels](docs/install.md) | Set up the skill in one project or run the program on its own. |
| [Commands and examples](docs/program.md) | Import a pack, inspect timing and export sprites for any engine. |
| [Your first room](docs/game.md) | Give a moving hand a lamp and make a planted foot leave a print. |
| [Corrections](docs/corrections.md) | Trace a pixel, preview the poses a change would affect and undo it. |
| [Light](docs/light.md) · [Weather](docs/weather.md) · [Depth](docs/ranks.md) | Try the experimental controls and see where they still need work. |
| [Stage API](skills/pixel/scripts/wet_pixels/addons/wet_pixels/README.md) · [Save and replay](docs/state.md) | Run a stage in Godot and restore a scene in motion. |
| [Accessibility](ACCESSIBILITY.md) | Find still previews, keyboard controls and known limits. |
| [Security](SECURITY.md) | See which files the tools touch and how to verify a download. |
| [Contributing in depth](docs/contributing.md) | Find the code behind a change and choose what to test. |

## Contributing

[Show me what you made](https://github.com/DeadInternetStudios/wet-pixels/issues/new?template=built-with.yml), [ask a question](https://github.com/DeadInternetStudios/wet-pixels/discussions) or [report a bug or contribute a fix](CONTRIBUTING.md). If a character slips for one frame, tell me which foot and which frame. That’s often enough to start.

Please follow the [Contributor Covenant](CODE_OF_CONDUCT.md). Use the [private reporting instructions](SECURITY.md) for security issues.

## Sponsors wanted

I’m **numbers**, the creator of Wet Pixels. Sponsorship helps me test how a scene looks and runs on different hardware and keep the tools free.

[Sponsor Dead Internet Studios](https://github.com/sponsors/DeadInternetStudios) or [email me](mailto:numbers@deadinternet.com) about sponsoring Wet Pixels.

## Credits

I maintain Wet Pixels with help from [contributors](https://github.com/DeadInternetStudios/wet-pixels/graphs/contributors), reviewers and artists who share examples. Thank you for catching the details I miss.

[MIT license](LICENSE) · [Artwork and third-party credits](NOTICE.md)

<p align="center">
  <sub><a href="#try-it">Try&nbsp;it</a>&nbsp;· <a href="./docs/program.md">CLI</a>&nbsp;· <a href="./VERIFY.md">Checks</a>&nbsp;· <a href="./CONTRIBUTING.md">Contribute</a>&nbsp;· <a href="./SECURITY.md">Security</a>&nbsp;· <a href="./CODE_OF_CONDUCT.md">Conduct</a></sub>
</p>

<p align="center">
  <a href="#top">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="docs/img/readme/star.still.svg">
      <img src="docs/img/readme/star.svg" width="400" alt="Star Wet Pixels to find it again">
    </picture>
  </a>
</p>
