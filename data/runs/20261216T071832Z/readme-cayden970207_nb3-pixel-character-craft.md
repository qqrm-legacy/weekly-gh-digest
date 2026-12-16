# 🎨 Nano Banana 3 Pixel Character Craft **V2** (`nb3-pixel-character-craft`)

> **V2 (`v2.0.0`) — Now Supporting 3 Camera Perspectives: Isometric 8-Dir (`iso8`) · Top-Down 4-Dir (`topdown4`) · 🆕 2D Side-Scroller Chibi (`side2`, MapleStory Style)!**  
> **Pick a Studio Style Starter → Restyle into Your Character in Nano Banana 3 → Stamp onto 100% Clean-Room CC0 2-Bone IK Mannequins → Native-Pitch Extract & Auto-Mirror into a Game-Ready Sprite Sheet for Godot 4 / Unity / Phaser 3 / RPG Maker.**  
> **V2 重磅升级：新增「2D 横版萌系视角（`side2` / 冒险岛风格）」——头身解耦 + 1px 对称轻弹步态 + 原生像素步距自动提取器，只需 1 次 1×4 生图即可自动镜像出左右双向完整行走动画！**

---

## 🆕 What's New in **V2** (`v2.0.0`)?

1. **🍄 New 3rd Camera Perspective — `side2` 2D Side-Scroller Chibi (`side_chibi_64`, MapleStory Style)**:
   - **Decoupled Head & Body Kinematics**: Cute `24°` 3/4 face (both big glossy eyes clearly visible) paired with a flat `72°` 2D side-scroller body (`pitch = 0`, flat horizontal shoes locked on `y = 58–59`).
   - **Authentic Symmetric `1px` Bounce (`180ms/frame`) & Protruding Chubby Hands**: `f0 / f2` lift `+1px` with BOTH hands clearly outside hair/clothes so dark outfits or long wavy hair never bury the front fist; `f1 / f3` drop `-1px` into crisp horizontal scissor strides.
   - **4 Full CC0 Action Cycles**: `idle`, `walk`, `run`, `jump` (`256×128` R+L sheets + `192×108` → `2560×1440` `1×4` NB3 cards + `1024×1024` `ref_pose_idle_R.png`).
   - **Ultra-Low Cost**: **ONLY 1 NB3 `1×4` call** generates a complete Left + Right cycle (`L` auto-mirrored from `R`!).
2. **🔬 V2 Native-Pitch Auto-Extractor (`--auto-pitch`)**:
   - Gradient autocorrelation detects NB3's exact rendered virtual-pixel block size automatically (`6.99×` / `7.15×` / `8.39×`, zero doubled outlines!), plus strict per-slot clamping (prevents wide curly hair neighbor bleed), enclosed magenta-hole keying, and outer black/warm outline JPEG despill (**`0.00%` leak**, **`< 1%` head pixel boil**).
3. **🦴 V5.2 Natural Arm Kinematics + True `59px` `studio_64` Parity + Single-Shot `2×4` (`iso8` / `topdown4`)**:
   - Single-shot `4:3 2×4` cards halve generation calls (`5 calls` for full 8-dir `iso8`, `3 calls` for full 4-dir `topdown4`), eliminate `h0/h1` seam drift, keep `studio_64` at full `56–59px` parity with the Style Starters, and fix straight-plank / far-arm kinematics across all 1,152 isometric & top-down frames.

---

## 🍄 1. V2 Highlight — 2D Side-Scroller Chibi Suite (`side2` / `side_chibi_64`)

### 100% Clean-Room CC0 4-Cycle Mannequins (`Idle · Walk · Run · Jump`)
![V2 CC0 2D Side-Scroller Chibi Mannequins](./samples/gifs/demo_side2_mannequin_cycles.gif)

### Multi-Character Live Proof (Only **2 NB3 Calls/Char** · **`0.00%` Leak** · **`< 1%` Head Boil** · `180ms/f`)
Notice how passing one verified `side2` sprite as the **Art Style Master** locks bright porcelain skin, rosy blush, glossy horizontal hair highlights, tiny neutral closed dot mouths, and **1px pure black (`#000000`) outer outlines** across completely different hairstyles (long wavy hair, side-swept hoodie dev, wild curly halo!):

![V2 side2 3-Character Live In-Place Showcase](./samples/gifs/demo_side2_trio_showcase.gif)

![V2 side2 Multi-Character Frame Breakdown](./samples/side2/showcase_side2_trio.png)

---

## 📦 What's Included in V2? / 你安装后会拿到什么？

Everything below is **100% clean-room original**, bundled right inside this repository (procedural CC0 mannequins, zero 3D-to-pixel blur, ready for commercial indie games):

| Module | What You Get in V2 | License |
|---|---|---|
| **⭐ `starters/`** | **12 Studio-Grade Style Starters** (`4 archetypes × 3 art styles` + 2 bonus Xianxia `64×64` starters), each with a 1:1 transparent pixel PNG, a ready-to-drop `512×512 #FF00FF` NB3 card, and a copyable restyle prompt | **CC0-1.0** |
| **🦴 `mannequins/`** | **28 Procedural CC0 2-Bone IK Mannequin Sheets (1,184 frames total, zero clipping)** covering **Isometric 8-Dir (`iso8`)** + **Top-Down 4-Dir (`topdown4`)** (`V5.2` 8-frame `idle/walk/run`) + **🆕 2D Side-Scroller (`side2` / `side_chibi_64`, 4-frame `idle/walk/run/jump`)**, plus **72 Single-Shot `4:3 2×4` cards** and **`16:9 1×4` cards** | **CC0-1.0** |
| **🎭 `mannequins/actions/`** | **14 Universal Everyday NPC Action Skeletons** (`studio_64`, 2-dir & 4-dir, 4-frame loops — sleeping, tea-toasting, eating, chatting, arguing, bowing, clapping, waving, stretching, etc.) with strict `propScope` rules (zero furniture baked in!) | **CC0-1.0** |
| **🛠️ `tools/`** | **5 Zero-Setup Python CLI Scripts** (`uv run --with pillow --with numpy`): V5.2 `iso8`/`topdown4` generator (`build_mannequin_library.py`), **🆕 V2 `side2` generator (`build_side2_mannequins.py`)**, V2 native-pitch `--auto-pitch` + `2×4`/`1×4` extractor (`extract_nb3_strip.py`), rigid head/hat stabilizer & gait physics QC (`stabilize_strip.py`), and one-click auto-mirroring sheet assembler (`assemble_sheet.py`) | **MIT** |
| **📖 `SKILL.md` & `references/`** | **Full V2 Agent Runbook** (4-question onboarding, Pilot Gate anti-waste brake, Mode A Auto + Mode B Zero-API Web Relay), battle-tested NB3 prompt cookbook (`prompt-templates.md`, incl. **Templates S1/S2** for `side2`), and Godot 4 / Unity / Phaser 3 / RPG Maker import cheat sheet (`engine-import-guide.md`) | **MIT** |
| **🖥️ `viewer/index.html`** | **Interactive Local Browser Viewer** with strict integer pixel scaling, 12-starter prompt copier, 8-dir compass inspector, **V2 `side2` showcase**, and a **live WASD playable Top-Down 4-dir courtyard sandbox** | **MIT** |

---

## 🦴 2. CC0 Original 8-Direction Isometric 2-Bone IK Mannequins (`iso8`)

All 8 isometric directions (`S, SE, E, NE, N, NW, W, SW`) built with an analytic **V5.2 2-Bone IK gait engine** (Richard Williams Contact / Down / Passing / Up curves, heel-strike/toe-off, gentle 2px bob, relaxed curved-elbow arm swing with continuous far-side arms, 4-tone left/right limb coding so Nano Banana 3 never confuses left vs. right limbs).  
**Only 5 canonical directions (Gold) need NB3 generation — the 3 mirrored directions (Mint) are generated automatically by `assemble_sheet.py`, saving 37.5% generation cost!**

![Isometric 8-Direction CC0 Mannequin Walk and Run Compass](./samples/gifs/demo_iso8_compass_walk.gif)

---

## 📊 3. All 5 Iconic Game Body Archetypes (`32 / 48 / 64 / 128 / Side-64`)

Never blindly upscale or downscale one skeleton! Each resolution tier and perspective has its own anatomically tailored proportions, virtual grid density (`>= 10.6×` real pixels per virtual pixel at NB3 2K), and resolution-aware facial detail budget:

![4 Body Archetypes Live CC0 Mannequin and NB3 Stamped Walk](./samples/gifs/demo_4_archetypes_ik_walk.gif)

| Archetype | Perspective(s) | Cell | Char Height | Proportions | Reference Games | Recommended NB3 Card (2K) |
|---|---|---|---|---|---|---|
| **`chibi_32`** | `iso8`, `topdown4` | `32×32` | `22–28px` | `~1.8` heads | Pokémon GBA/DS, Zelda: Minish Cap | **`4:3 2×4`** `104×78` (`22.2×`) ⭐ |
| **`cozy_48`** | `iso8`, `topdown4` | `48×48` | `33–39px` | `~2.2` heads | Stardew Valley, Eastward, Moonlighter | **`4:3 2×4`** `140×105` (`16.5×`) ⭐ |
| **`studio_64`** ⭐ | `iso8`, `topdown4` | `64×64` | `54–59px` | `~2.7` heads | Witchbrook, Sea of Stars, Chrono Trigger | **`4:3 2×4`** `180×135` (`12.8×`) ⭐ |
| **`heroic_128`** | `iso8`, `topdown4` | `128×128` | `85–91px` | `~3.7` heads | Fire Emblem, Octopath HD, Castlevania | **`16:9 1×4`** `h0+h1` `256×144` (`10.6×`) ⭐ |
| **`side_chibi_64`** 🆕 | **`side2`** | `64×64` | `54–58px` | `~1.8` heads | MapleStory, 2D Side-Scroller MMO/Platformer | **`16:9 1×4`** `192×108` (`13.3×`) ⭐ |

---

## ⭐ 4. 12 Studio-Grade Style Starters (`4 Archetypes × 3 Art Styles`)

Stop fighting pure text prompts to get clean pixel craft. Pick any bundled starter card (`starters/<arch>/<style>_nb3_card.png`), drop it into Nano Banana 3 to redesign hair/outfit/palette into your own character, and keep 100% identical studio pixel quality:

![4 Archetypes x 3 Style Starters](./starters/showcase_style_starters_4x3.png)

---

## ⚡ 5. End-to-End Proof: Starter → 1-Prompt Cyberpunk Restyle → 8-Frame Live Walk

Watch how our cozy **Tokyo Schoolgirl starter** transforms into a **Cyberpunk Neon Hacker Girl** in a single prompt (`0.10%` leak), then locks onto our **CC0 2-Bone IK mannequin** (`0.04%` leak) for a zero-wobble 8-frame isometric walk:

![Cyberpunk End-to-End Animated Demo](./samples/gifs/demo_restyle_cyberpunk_walk.gif)

![Cyberpunk End-to-End Story Breakdown](./samples/restyle_case_cyberpunk/showcase_cyberpunk_restyle_story.png)

---

## 🎮 6. Complete Playable Top-Down 4-Direction Suite (`topdown4`)

Need a classic 4-direction RPG (`S / E / N / W`) instead of 8-dir isometric? Generate **only 3 canonical directions (`S / E / N` = 3 NB3 calls via `2×4`)** — `W` is auto-mirrored from `E` cleanly (`0.00%–0.26%` leak, `0.0px` horizontal head wobble):

![Top-Down 4-Direction Animated Demo](./samples/gifs/demo_topdown4_playable.gif)

![Top-Down 4-Direction Showcase](./samples/topdown4/showcase_topdown4_poster.png)

---

## 🎭 7. 14 Universal Everyday NPC Action Skeletons (`mannequins/actions/`, CC0)

Make towns, teahouses, taverns, and classrooms feel genuinely alive without drawing bespoke animations per NPC. Every template strictly separates character pixels from scene furniture (`propScope: none` or `handheld`-only) so NPCs slot right behind Y-sorted tables and chairs:

![Universal Everyday NPC Actions Animated Demo](./samples/gifs/demo_universal_actions.gif)

| Action ID | Label | Directions | `propScope` | NB3 Calls |
|---|---|---|---|---|
| `uni_sleep_bed` | 🛏️ Sleep in Bed (Breathing) | 2-dir (`SE/SW`) | `none` | 1 |
| `uni_nap_desk` | 💤 Nap on Desk | 4-dir (`SE/SW/NE/NW`) | `none` | 2 |
| `uni_chat` | 💬 Casual Conversation | 4-dir (`SE/SW/NE/NW`) | `none` | 2 |
| `uni_argue` | 💢 Heated Argument | 4-dir (`SE/SW/NE/NW`) | `none` | 2 |
| `uni_happy` | 🎉 Happy Cheer / Jump | 2-dir (`SE/SW`) | `none` | 1 |
| `uni_toast_tea` | 🍵 Seated Tea Toast | 4-dir (`SE/SW/NE/NW`) | `handheld` | 2 |
| `uni_eat_bowl` | 🍚 Seated Eating Bowl | 4-dir (`SE/SW/NE/NW`) | `handheld` | 2 |
| `uni_snack` | 🍡 Standing Snack | 2-dir (`SE/SW`) | `handheld` | 1 |
| `uni_surprised` | ❗ Surprised Startle | 2-dir (`SE/SW`) | `none` | 1 |
| `uni_sad_sigh` | 😔 Sad Sigh | 2-dir (`SE/SW`) | `none` | 1 |
| `uni_bow_greet` | 🙏 Respectful Bow / Salute | 2-dir (`SE/SW`) | `none` | 1 |
| `uni_wave_beckon` | 👋 Wave & Beckon | 2-dir (`SE/SW`) | `none` | 1 |
| `uni_stretch_yawn` | 🥱 Stretch & Yawn | 2-dir (`SE/SW`) | `none` | 1 |
| `uni_clap_cheer` | 👏 Clap & Applaud | 4-dir (`SE/SW/NE/NW`) | `none` | 2 |

![Studio 64 Xianxia Benchmark and Universal Actions](./samples/xianxia_showcase/showcase_xianxia_studio64_display.png)

---

## ⚡ 3-Step Ultra-Simple Workflow & Generation Budget

### 💬 Copy-Paste Agent Prompts (Just Say This After Installing!)
- **🆕 冒险岛风 2D 横版萌系角色（仅 2 次生图！）**：*"用 `nb3-pixel-character-craft` 的 `side2`（`side_chibi_64`）横版萌系档，把我的角色照片做成冒险岛风格的左右双向行走精灵表（纯黑 1px 外描边 + 对称 1px 轻弹），导出一张 `180ms/帧` 原地行走 GIF 给我看！"*
- **试水体验（仅 2 次生图）**：*"用 `nb3-pixel-character-craft`，拿 `studio_64` 的东方仙侠母版改成一个白发红衣女剑客，先试跑 1 个方向的走路动画给我看看。"*
- **俯视 4 向咖啡师（3 次生图，56–59px 顶配档）**：*"Use `nb3-pixel-character-craft` to restyle the `studio_64` `jp_urban` starter (keep full 56–59px height & 2×3 jewel eyes!) into a café barista and generate a complete `topdown4` 4-direction walk spritesheet for Godot 4."*
- **等距 8 向 + 日常动作**：*"用 `nb3-pixel-character-craft`，把我的角色图套上 `studio_64` 的 `iso8` 8向行走，再配一个坐桌喝茶和聊天通用动作。"*

| Target Output | Canonical Dirs Generated | Auto-Mirrored Dirs | Total NB3 Calls (**V2 ⭐**) | Legacy `h0+h1` |
|---|---|---|---|---|
| **🆕 Complete `side2` Walk / Run / Jump / Idle** (L+R × 4f) | `R` (1 dir, `1×4` card) | `L ← R` | **1 call** *(+1 `ref1`)* | — |
| **Pilot Check** (`ref1` restyle + 1 dir 8-frame `iso8`/`topdown4` walk) | `1` dir (`2×4` card) | — | **2 calls** | 3 calls |
| **Complete `topdown4` Walk / Run / Idle** (4 dirs × 8 frames) | `S, E, N` (3 dirs) | `W ← E` | **3 calls** | 6 calls |
| **Complete `iso8` Walk / Run / Idle** (8 dirs × 8 frames) | `S, SE, E, NE, N` (5 dirs) | `NW←NE`, `W←E`, `SW←SE` | **5 calls** | 10 calls |
| **Universal Everyday NPC Action** (`studio_64`, 4 frames) | `SE` (2-dir) / `SE, NE` (4-dir) | `SW←SE`, `NW←NE` | **1–2 calls** | 1–2 calls |

> Works in **both Mode A** (Agent built-in image tool / API) and **Mode B** (Zero-API Web Relay with Gemini / Flow / AI Studio — your agent prepares exact `ref1`/`ref2` paths + prompts, and runs extraction & assembly as soon as you drop the downloaded images into `raw/`).

---

## 🚀 Installation / 安装为 Agent Skill

Works with **Antigravity**, **Claude Code**, **Cursor**, **Codex**, or standalone CLI + Gemini/Flow web!

```bash
# Antigravity (global — one-line install)
git clone https://github.com/cayden970207/nb3-pixel-character-craft.git ~/.gemini/config/skills/nb3-pixel-character-craft

# Or project-local (.agents/skills/ — works across Antigravity / Claude Code / Cursor / Codex)
git clone https://github.com/cayden970207/nb3-pixel-character-craft.git ./.agents/skills/nb3-pixel-character-craft
```

---

## 🛠️ CLI Quickstart & Interactive Viewer

All Python tools run zero-setup with [`uv`](https://docs.astral.sh/uv/) (requires only `pillow` + `numpy`):

```bash
# 🆕 1A. V2 2D Side-Scroller (side2) — Native-Pitch Extract + Auto-Mirror Left & Right (256x128 @ 180ms/f!)
uv run --with pillow --with numpy python3 tools/extract_nb3_strip.py \
  --input my_char/raw/hero_side2_walk_R_1x4.jpg \
  --archetype side_chibi_64 \
  --output my_char/strips/hero_R.png

uv run --with pillow --with numpy python3 tools/assemble_sheet.py \
  --perspective side2 \
  --archetype side_chibi_64 \
  --input-dir my_char/strips \
  --prefix hero \
  --output my_char/out/hero_walk_side2.png \
  --emit-meta
# (Optional: add --lock-head if NB3 introduced subtle 1px hair highlight shimmer; auto-uses head_ratio=0.50!)

# 1B. Isometric 8-Dir / Top-Down 4-Dir — Single-Shot 4:3 2x4 Extract (--layout auto also supports 16:9 1x4!)
uv run --with pillow --with numpy python3 tools/extract_nb3_strip.py \
  --input my_char/raw/hero_SE_2x4.jpg \
  --archetype studio_64 \
  --output my_char/strips/hero_SE_2x4.png

# 2. One-click assemble + auto-mirror + honest Gait Physics QC (foot planting, bob span, neck shear!)
uv run --with pillow --with numpy python3 tools/assemble_sheet.py \
  --perspective topdown4 \
  --archetype studio_64 \
  --input-dir samples/topdown4 \
  --prefix cn_wuxia_studio_64 \
  --output my_char/out/cn_wuxia_walk_4dir.png \
  --emit-meta

# 3. Launch the Interactive Viewer (Style Starters + 8-Dir Compass + V2 Side-Scroller + WASD Sandbox!)
python3 -m http.server 8899
# Open http://127.0.0.1:8899/viewer/
```

See [references/engine-import-guide.md](./references/engine-import-guide.md) for Godot 4, Unity, Phaser 3, and RPG Maker `foot_y` pivot & FPS cheat sheets.

---

## 📁 Repository Structure (V2)

```text
nb3-pixel-character-craft/
├── SKILL.md                       # V2 Agent Skill instructions, 3-perspective onboarding & dual-channel guide
├── README.md                      # Bilingual V2 visual tour & quickstart
├── LICENSE                        # Dual License: CC0-1.0 (art/starters/mannequins) + MIT (code)
├── starters/                      # ⭐ 12 Studio-Grade Style Starters (4 archetypes × 3 styles)
│   ├── STARTER_CATALOG.json       # Machine-readable catalog + copyable restyle prompts
│   ├── showcase_style_starters_4x3.png
│   └── {chibi_32,cozy_48,studio_64,heroic_128}/
├── mannequins/                    # 🦴 100% Clean-Room CC0 2-Bone IK Mannequins (1,184 frames total)
│   ├── MANNEQUIN_CATALOG.json
│   ├── {chibi_32,cozy_48,studio_64,heroic_128}/{iso8,topdown4}/
│   ├── side_chibi_64/side2/       # 🆕 V2 2D Side-Scroller Chibi (idle/walk/run/jump + 1x4 cards + idle guide)
│   └── actions/                   # 14 CC0 universal everyday NPC action skeletons & cards
├── references/
│   ├── prompt-templates.md        # Restyle, 2x4 / h0-h1, V2 side2 S1/S2, action & troubleshooting prompts
│   └── engine-import-guide.md     # Godot 4 / Unity / Phaser 3 / RPG Maker pivot & FPS guide (incl. side2)
├── tools/
│   ├── build_mannequin_library.py # Procedural V5.2 2-Bone IK CC0 mannequin generator (iso8/topdown4)
│   ├── build_side2_mannequins.py  # 🆕 V2 2D Side-Scroller Chibi CC0 generator (idle/walk/run/jump)
│   ├── extract_nb3_strip.py       # Lossless virtual-grid + V2 --auto-pitch native-pitch extractor
│   ├── stabilize_strip.py         # Rigid head/hat stabilizer & honest gait physics QC
│   └── assemble_sheet.py          # One-click sheet stitcher, auto-mirror & QC auditor (iso8/topdown4/side2)
├── samples/                       # Verified showcase posters, 7 animated GIFs & playable strips
└── viewer/
    └── index.html                 # Interactive integer-zoom live previewer + WASD playable sandbox
```

---

## 📜 License

- **All Style Starters, Mannequins, `ref2` Pose Cards, Action Skeletons, and Showcase Samples (`starters/`, `mannequins/`, `samples/`)**: **CC0 1.0 Universal (Public Domain)** — 100% clean-room original; free for commercial and indie games with no attribution required.
- **All Scripts, Viewer, and Documentation (`tools/`, `viewer/`, `*.md`)**: **MIT License**.
