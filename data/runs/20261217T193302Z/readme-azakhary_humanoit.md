<h1 align="center"><img src="docs/images/banner.webp" width="100%" alt="Humanoit — Shape, dress and animate 3D characters in your browser"></h1>

<div align="center">

[![Code license MIT](https://img.shields.io/badge/code-MIT-388160?style=flat-square)](LICENSE)
[![Editor built with Three.js](https://img.shields.io/badge/editor-Three.js-c47352?style=flat-square)](#your-first-character)
[![Desktop Chrome and Edge](https://img.shields.io/badge/desktop-Chrome_%C2%B7_Edge-496eaa?style=flat-square)](#run-locally)
[![Node.js 22.12 or newer](https://img.shields.io/badge/Node.js-22.12%2B-567846?style=flat-square)](#run-locally)
[![GLB and OBJ export](https://img.shields.io/badge/export-GLB_%C2%B7_OBJ-82609d?style=flat-square)](#save-and-export)

[![Donate any amount via Stripe](https://img.shields.io/badge/Donate-any_amount-46672f?style=for-the-badge)](https://humanoit.dev/donate)

[Run locally](#run-locally) · [First character](#your-first-character) · [Editor guide](docs/editor.md) · [Export](#save-and-export) · [Contribute](CONTRIBUTING.md)

</div>

## Three creative workflows. One browser tab.

Think of the body and face controls in **MetaHuman Creator**, the strand grooming tools in **Ornatrix** and the pattern-based clothing design in **Marvelous Designer**. Humanoit brings these workflows together in one open-source 3D editor.

Sculpt a smile. Comb and trim individual locks of hair. Draw a 2D pattern, sew the panels together and simulate how the fabric drapes. Then change the character’s proportions and check the fit again without moving files between apps.

**One character. One project. One editor.**

[![Humanoit’s Style workspace showing a blonde character in a knit sweater beside the skin controls](docs/images/editor.webp)](docs/images/editor.webp)

<p align="center">
<a href="docs/images/iris.webp"><img src="docs/images/iris.webp" width="32%" alt="A blue-grey iris, individual lashes and reflections along the lower eyelid"></a>
<a href="docs/images/ribbon.webp"><img src="docs/images/ribbon.webp" width="21.6%" alt="A dark ribbon tied in a bow just above the knee"></a>
<a href="docs/images/stance.webp"><img src="docs/images/stance.webp" width="24%" alt="A relaxed stance with one foot turned slightly outward and soft shadows on the floor"></a>
<a href="docs/images/tiptoe.webp"><img src="docs/images/tiptoe.webp" width="17.2%" alt="Side view of a raised heel with the toes flexed against the floor"></a>
</p>

The editor runs in desktop Chrome or Edge. **Humanoit Companion is required**, even for the first character. It prepares the character files on your computer and runs optional tools such as [cloth simulation](docs/companion.md#optional-models-and-solvers). You choose where to save your projects.

## Run locally

Use **Node.js 22.12 or newer**. From the repository root, run

```sh
npm ci
npm run dev
```

Open [localhost:5848/editor](http://localhost:5848/editor). The first setup downloads up to about **186 MB** of editor files, plus the installer and any missing tools. No AI account is required.

1. **Start Companion.** Review **Show command**, copy the Terminal or PowerShell command and run it in a second terminal. Leave it open. If Companion is already running, go straight to **Connect**.
2. **Connect and download.** Verify the editor address in the approval window, choose **Allow connection**, review the listed packages and terms, then choose **Download**.
3. Choose your Projects folder from **Open** or **Save As**. With **Remember this connection** enabled, Humanoit reconnects until you choose **Disconnect** in **Settings → Integrations → Companion**. If Companion stops, use the same command to start the installed copy.

[First launch and troubleshooting](docs/editor.md#first-launch) · [System requirements](docs/packages.md#what-a-new-computer-still-needs) · [What runs locally](docs/companion.md#what-runs-where)

## Your first character

Start a new **Petite** project. In **Body → Params**, pin **Height** and adjust another measurement. Press <kbd>F</kbd> to frame the body, then hold <kbd>Alt</kbd> and drag to orbit. Each image below opens at full size.

<table>
<tr>
<td width="50%" valign="top">
<a href="docs/images/face.webp"><img src="docs/images/face.webp" alt="Face sculpting landmarks with the nose tip selected" width="100%"></a>
<br><b>01 · Sculpt the face</b>
<p>In <b>Face → Sculpt</b>, turn on <b>Markers</b>. Drag the nose tip, then hold <kbd>Shift</kbd> and drag to change its depth. Try <b>Expression → Smile</b> to check the result.</p>
</td>
<td width="50%" valign="top">
<a href="docs/images/hair.webp"><img src="docs/images/hair.webp" alt="Using the Tint brush to paint violet streaks into a blue bob" width="100%"></a>
<br><b>02 · Groom the hair</b>
<p>Choose <b>Shadow Blonde · Layered Waves</b> in <b>Hair → Hairstyle</b>. Open <b>Edit hairstyle → Edit</b>, select <b>Strands → Tint</b> and choose an accent color. Click a lock to add a streak.</p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="docs/images/pattern.webp"><img src="docs/images/pattern.webp" alt="Front and back pattern panels beside the fitted 3D skirt and its pleat controls" width="100%"></a>
<br><b>03 · Edit a garment pattern</b>
<p>In <b>Clothing → Library</b>, add the <b>Foldover sweater</b> and <b>Knife-pleated skirt</b>. In <b>Outfit</b>, select the skirt and open <b>Pattern</b> to edit the panels. Select the sweater to <a href="docs/images/clothing.webp">change its color</a> under <b>Material → Dye</b>.</p>
</td>
<td width="50%" valign="top">
<a href="docs/images/hand.webp"><img src="docs/images/hand.webp" alt="Hand wireframe with a measurement following the middle finger from the wrist to the fingertip" width="100%"></a>
<br><b>04 · Check the proportions</b>
<p>Choose <b>Hands → Pose → Fan</b>. In <b>Measure</b>, select <b>Wrist to tip · chain</b> and turn on <b>Show guide</b>. Switch to <b>Wire</b> to see where the measurement runs.</p>
</td>
</tr>
</table>

To see your character move, open **Animation → Library** and play **Idle**. Pause and choose **Keep this frame** to keep editing the pose, or press <kbd>Esc</kbd> to restore the original pose.

## Save and export

Save the editable project first. Then choose **Export** in the top bar.

| Choose | Result |
| --- | --- |
| Editable project | A `.humanoit` file you can reopen with the wardrobe and character settings intact |
| Rigged model | A GLB in the current pose with the visible wardrobe |
| Animation rig | A neutral GLB with clips selected in **Pose → Rigging** |
| Surface model | An OBJ of the posed geometry |
| Measurements | A CSV of targets, fitted values and slider bounds |
| Viewport image | A PNG from the current camera |

See the [editor guide](docs/editor.md) for shortcuts, cloth previews, texture maps and rig setup. Check the [terms for the assets you use](LICENSES.md) before sharing a project or export.

## Development

- **Test without character files** with `npm run test:public`. Run `npm test` for the full suite with local packages.
- **Explore the code** in the [editor](src/app/), [hair tools](src/hair-studio/), [clothing tools](src/clothing/), [Companion](companion/) and [package catalog](services/package-catalog.mjs).
- **Host the editor or connect an assistant** using the [browser and MCP guide](docs/browser-and-mcp.md). The [Companion guide](docs/companion.md) covers native tools and hardware support.
- **Report a bug or send a change** using the [contribution guide](CONTRIBUTING.md). Please [report security issues privately](SECURITY.md).

## License and credits

Created and maintained by [Avetis Zakharyan](AUTHORS). Humanoit’s original code, documentation and three Soft Porcelain v1 texture maps use the [MIT License](LICENSE). Keep the copyright and permission notices in copies or substantial portions of the software or maps. A visible credit such as “Based on Humanoit by Avetis Zakharyan” is welcome and optional.

[Third-party components and assets](LICENSES.md) have their own terms. The editor lists them under **About Humanoit → Licenses and credits**.
