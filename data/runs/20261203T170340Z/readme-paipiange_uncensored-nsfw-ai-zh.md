# 无审查 NSFW AI 工具导航（八语完整开源版）

[![LINUX DO](https://img.shields.io/badge/LINUX_DO-社区认可-111111?style=flat-square)](https://linux.do/)
[![GitHub Pages](https://img.shields.io/badge/Live_Demo-GitHub_Pages-2ea44f?style=flat-square)](https://paipiange.github.io/uncensored-nsfw-ai-zh/)
[![Languages](https://img.shields.io/badge/Languages-8_Languages_%2B_RTL-0969da?style=flat-square)](#多语言直达)
[![Tools](https://img.shields.io/badge/Tools-54_Tools_%2F_8_Guides-6f42c1?style=flat-square)](#8-款精选开源模型显存速查)
[![License: MIT](https://img.shields.io/badge/License-MIT-black?style=flat-square)](./LICENSE)

> **18+ 提示与底线说明**：本项目面向成年开发者与 AI 创作者，收录 **54 款**无审查 AI 图像、视频与大语言模型工具，以及 **8 款**主流开源模型的本地部署参数与示例教程。**不收录**任何涉及未成年人、未经同意的真实人物换脸/深度伪造（Deepfake）、脱衣（Undress / Nudify）应用及盗版内容。

- **在线体验（GitHub Pages）**：https://paipiange.github.io/uncensored-nsfw-ai-zh/
- **开源仓库**：https://github.com/paipiange/uncensored-nsfw-ai-zh（**全部代码、语言包与静态资源 100% 完整开源，无任何未开源后端或付费限制**）
- **特别致谢社区**：感谢 **[LINUX DO](https://linux.do/)** 社区与各位佬友的支持与反馈，本项目遵循社区开源精神完整开放，欢迎 Fork、魔改与二开。
- **英文原站致谢**：原始内容清单与原始视觉设计来自 [@alannnfx](https://x.com/alannnfx) 的 [uncensored-nsfw-ai.pages.dev](https://uncensored-nsfw-ai.pages.dev/)，本项目在其基础上完成了离线镜像化与八语工程改造。

---

## 相比原站做了哪些二次增强

| 对比维度 | 英文原站 | 本开源版 |
| :--- | :--- | :--- |
| **多语言支持** | 仅英文单页 | **8 国语言实时无缝切换**（中/英/西/日/韩/法/越/阿），含**阿拉伯语完整 RTL 布局** |
| **搜索检索** | 仅英文关键词 | **本土语言 + 英文双语混合检索**（切到任意语言都能用本地词或英文原名搜） |
| **静态资源** | 仅在线站点 | **60 个媒体文件全量离线镜像**（56 WebP + 1 PNG + 3 MP4，总计仅 `2.29 MB`） |
| **开源与自部署** | 无公开仓库 | **零依赖纯静态完整开源**，无需打包构建，Fork 后 30 秒即可上线 GitHub / Cloudflare Pages |
| **中文与多语细节** | 无 | 年龄弹窗按语言自动重排年月日/日月年；提示词代码块保留英文原词方便直接复制进 ComfyUI / Forge |

---

## 核心数据一览

- **54 款工具全收录**：`32` 款可在本地 PC 离线运行 · `36` 款完全免费 · `26` 款支持视频生成
- **8 款主流模型保姆级教程**：覆盖 SDXL、Pony、Illustrious、Chroma、Wan 2.2，附显存门槛、采样器/CFG 参数和一键复制 Prompt
- **12 张快速上手卡片**：8 款免安装在线平台 3 步指引 + 4 款本地一键/进阶方案

<a id="多语言直达"></a>
### 多语言直达（支持 `?lang=` 参数与自动记忆）

| 中文（默认） | English | Español | 日本語 | 한국어 | Français | Tiếng Việt | العربية (RTL) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| [打开](https://paipiange.github.io/uncensored-nsfw-ai-zh/?lang=zh) | [Open](https://paipiange.github.io/uncensored-nsfw-ai-zh/?lang=en) | [Abrir](https://paipiange.github.io/uncensored-nsfw-ai-zh/?lang=es) | [開く](https://paipiange.github.io/uncensored-nsfw-ai-zh/?lang=ja) | [열기](https://paipiange.github.io/uncensored-nsfw-ai-zh/?lang=ko) | [Ouvrir](https://paipiange.github.io/uncensored-nsfw-ai-zh/?lang=fr) | [Mở](https://paipiange.github.io/uncensored-nsfw-ai-zh/?lang=vi) | [فتح](https://paipiange.github.io/uncensored-nsfw-ai-zh/?lang=ar) |

---

<a id="8-款精选开源模型显存速查"></a>
## 8 款精选开源模型显存速查

| # | 模型 | 类型 | 建议显存（VRAM） | 推荐前端 | 核心特点 |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 01 | **Lustify SDXL** | 图像 · 写实 | 6–8 GB（v10 需 8–24 GB） | Forge Neo / ComfyUI | 写实人像与光影自然，提示词门槛低 |
| 02 | **Juggernaut XL Ragnarok** | 图像 · 写实 | 6–8 GB | Forge Neo / ComfyUI | 经典 SDXL 写实底模，电影氛围感强 |
| 03 | **RealVisXL V5** | 图像 · 写实 | 6–8 GB | Forge Neo / ComfyUI | 人脸肤质干净，提供 Lightning 极速版 |
| 04 | **Pony Realism** | 图像 · 写实 Pony | 8 GB | Forge Neo / ComfyUI | 兼容全套 Pony 标签与海量 LoRA |
| 05 | **CyberRealistic Pony** | 图像 · 写实 Pony | 8 GB | Forge Neo / ComfyUI | 五官细腻，可省略 score 评分标签 |
| 06 | **CyberRealistic CyberIllustrious** | 图像 · 写实 Illustrious | 8 GB | Forge Neo / ComfyUI | Illustrious 标签控制 + 相机实拍质感 |
| 07 | **UnCanny Chroma** | 图像 · 写实 Chroma | 8 GB (GGUF) / 12 GB (fp8) / 24 GB | ComfyUI | 无审查 Chroma1 HD 微调，自然语言直出 |
| 08 | **Smooth Mix Wan 2.2** | 视频 · Wan 2.2 | 8–12 GB (GGUF) / 16 GB+ (fp16) | ComfyUI | 内置 Lightx2v 加速 LoRA，4–6 步出视频 |

---

## 本地运行与一键自部署

### 本地预览
由于首页维纳斯点阵画布（`media/venus-dots.png`）使用 `<canvas>` 读取像素，且多语言包通过 `fetch()` 按需加载，请通过本地 HTTP 服务打开（不要直接双击 `file://`）：

```bash
git clone https://github.com/paipiange/uncensored-nsfw-ai-zh.git
cd uncensored-nsfw-ai-zh
python -m http.server 18080
```

浏览器访问 `http://127.0.0.1:18080/` 即可。

### 一键自建（零构建）
- **GitHub Pages**：Fork 本仓库 → 进入 `Settings` → `Pages` → Source 选 `Deploy from a branch`，分支选 `main`、目录选 `/ (root)` 保存即可上线。
- **Cloudflare Pages**：直接关联 Fork 后的仓库，构建命令留空、输出目录填 `.` 即可部署。

---

## 参与贡献（欢迎提 PR / Issue）

- **新增语言**：复制 `locales/en.json` 为 `locales/<lang>.json` 完成翻译，在 `i18n.js` 的 `SUPPORTED` / `HTML_LANG` 及 `index.html` 的两处 `.lang-sel` 下拉框中登记即可。
- **补充工具或反馈失效链接**：直接提 Issue 或 PR，欢迎各位佬友一起维护。

## 目录结构

```text
.
├── index.html          # 单页静态站点（默认简体中文，内联 CSS 与核心逻辑）
├── i18n.js             # 八语实时切换、双语搜索与 RTL 引擎
├── locales/            # 八语完整翻译包（zh / en / es / ja / ko / fr / vi / ar）
├── media/              # 60 个本地化静态图像与示例视频（总计 2.29 MB）
├── .nojekyll           # 禁用 GitHub Pages 的 Jekyll 构建
├── LICENSE             # MIT 开源协议
└── README.md
```

## 作者其他开源项目

- **[paipiange/nvzhuang](https://github.com/paipiange/nvzhuang)** — AI 服装参考图集与虚拟试穿项目（支持多模型 API 与本地 ComfyUI，MIT 开源）

## 协议与版权致谢

- 本项目的代码改造、八语切换引擎（`i18n.js`）与多语言翻译包（`locales/*.json`）基于 **[MIT License](./LICENSE)** 开源。
- 原始工具清单与初始页面设计归属原作者 [@alannnfx](https://x.com/alannnfx)（[uncensored-nsfw-ai.pages.dev](https://uncensored-nsfw-ai.pages.dev/)）。
- 页面展示图片与视频均为各开源/在线项目的官方示例图、OG 预览图或应用截图，本项目与所列工具无商业关联。
- 主视觉素材：米洛的维纳斯（卢浮宫，公有领域照片）；波浪背景图：Christian Ferrer，CC BY-SA 4.0，Wikimedia Commons。
- 特别致谢 **[LINUX DO](https://linux.do/)** 社区。

## Star History

<a href="https://www.star-history.com/?repos=paipiange%2Funcensored-nsfw-ai-zh&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=paipiange/uncensored-nsfw-ai-zh&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/chart?repos=paipiange/uncensored-nsfw-ai-zh&type=date&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=paipiange/uncensored-nsfw-ai-zh&type=date&legend=top-left" />
 </picture>
</a>
