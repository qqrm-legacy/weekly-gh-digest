<p align="center">
  <img src="docs/assets/banner.svg" alt="not-just-x: anti-slop and humanizer for every medium" width="100%">
</p>

<p align="center">
  <a href="https://github.com/farrashaykar/not-just-x/actions/workflows/test.yml"><img src="https://github.com/farrashaykar/not-just-x/actions/workflows/test.yml/badge.svg" alt="tests"></a>
  <a href="https://github.com/farrashaykar/not-just-x/releases/latest"><img src="https://img.shields.io/github/v/release/farrashaykar/not-just-x?label=version&color=0f172a" alt="latest release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green.svg" alt="License: MIT"></a>
  <a href="https://nodejs.org"><img src="https://img.shields.io/badge/node-%E2%89%A520-339933.svg" alt="Node.js 20 or newer"></a>
  <img src="https://img.shields.io/badge/dependencies-0-blue.svg" alt="Zero dependencies">
  <a href="#what-it-handles"><img src="https://img.shields.io/badge/languages-EN%20%7C%20ID%20%7C%20ZH%20%7C%20JA%20%7C%20KO%20%7C%20FR%20beta-7c3aed.svg" alt="English, Indonesian, Chinese, Japanese, Korean and French"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-yellow.svg" alt="PRs welcome"></a>
</p>

<p align="center">
  <a href="https://www.npmjs.com/package/not-just-x"><img src="https://img.shields.io/npm/v/not-just-x?label=npm&color=CB4007&logo=npm" alt="npm version"></a>
  <a href="https://www.npmjs.com/package/not-just-x"><img src="https://img.shields.io/npm/dm/not-just-x?label=downloads&color=CB3837&logo=npm" alt="npm downloads"></a>
  <a href="https://github.com/farrashaykar/not-just-x/stargazers"><img src="https://img.shields.io/github/stars/farrashaykar/not-just-x?label=stars&color=0f172a" alt="GitHub stars"></a>
  <a href="https://upstar.dev/t/agent-skills"><img src="https://img.shields.io/badge/Upstar-%235%20Agent%20skills%20this%20week-0f172a?style=flat" alt="Upstar: #5 in Agent skills this week (Dec 24-30, 2026)"></a>
  <a href="#install"><img src="https://img.shields.io/badge/Claude%20Code-plugin-8A2BE2.svg" alt="Claude Code plugin"></a>
</p>

<p align="center">
  <a href="https://clawhub.ai/farrashaykar/skills/not-just-x"><img src="https://img.shields.io/badge/ClawHub-listed-ff6a3d.svg" alt="ClawHub"></a>
  <a href="https://toolindex.org/tools/not-just-x/"><img src="https://toolindex.org/badges/not-just-x.svg" alt="Listed in ToolIndex" height="20" width="156"></a>
  <a href="https://skills.sh/farrashaykar/not-just-x"><img src="https://skills.sh/b/farrashaykar/not-just-x" alt="skills.sh installs" height="20"></a>
  <a href="https://trendoday.com/github/repo/farrashaykar/not-just-x"><img src="https://trendoday.com/badge/github/repo/farrashaykar/not-just-x.svg?size=s&style=flat" alt="Trendoday: best rank #3 on Rising, 28 Dec 2026"></a>
  <a href="https://skillsdepository.com/skills/gh-farrashaykar-not-just-x/"><img src="https://skillsdepository.com/badges/scan-a.svg" alt="Skills Depository: scan A"></a>
</p>

<p align="center">
  <a href="https://github.com/farrashaykar/not-just-x/issues"><img src="https://img.shields.io/badge/support-GitHub%20issues-181717.svg?logo=github" alt="Support: GitHub issues"></a>
  <a href="#tested-models-and-harnesses"><img src="https://img.shields.io/badge/harness%20%26%20IDE-Claude%20Code%20%7C%20OpenCode%20%7C%20any%20agent-8A2BE2.svg" alt="Harness and IDE: Claude Code, OpenCode or any agent"></a>
  <a href="#toolbox"><img src="https://img.shields.io/badge/interfaces-CLI%20%7C%20MCP%20%7C%20Action-blue.svg" alt="Interfaces: CLI, MCP server and GitHub Action"></a>
</p>

<p align="center">
  <a href="https://upstar.dev/r/farrashaykar/not-just-x"><picture><source media="(prefers-color-scheme: dark)" srcset="https://upstar.dev/badge/farrashaykar/not-just-x/day/claude-code-dark.svg"><img alt="Upstar: #1 Riser Of The Day in Claude Code, December 28, 2026" src="https://upstar.dev/badge/farrashaykar/not-just-x/day/claude-code.svg" width="250" height="55"></picture></a>
</p>

<p align="center">
  <strong>English</strong> &middot; <a href="README.id.md">Bahasa Indonesia</a> &middot; <a href="README.ms.md">Bahasa Melayu</a> &middot; <a href="README.es.md">Español</a> &middot; <a href="README.ja.md">日本語</a> &middot; <a href="README.zh.md">简体中文</a>
</p>

# not-just-x

An anti-slop and humanizer skill for every medium, in English, Indonesian and Mandarin Chinese, with beta packs for Japanese, Korean and French.

It finds the habits that make text sound machine-made, explains why, and rewrites them so they read like a careful person wrote them. Facts stay where they are. It works on prose, captions, product pages, career documents, papers, code comments and developer text, UI strings, documentation, prompts and data narratives. One skill folder, plain Markdown references, small Node scripts, zero dependencies.

The name comes from the sentence every model loves: "It's not just X, it's Y."

**You don't need a frontier model to avoid AI slop or write like a person.** The rules, checks and rewrite guidance live in plain files and small scripts, so they work alongside the model you already use.

## Proof at a glance

| Signal | Result |
|---|---|
| Tests and size | 453 tests, zero dependencies, CI on Linux and Windows (macOS manual workflow); 11 domains, 46 sub-mediums and 197 rules across English, Indonesian, Mandarin and beta Japanese, Korean and French |
| Facts and meaning | Kept 100% of listed facts in English and 100% in Indonesian in the official comparison; 0.0 added statements per text and 0.1 changed statements per text in both languages; units, time windows and leftover `[fill in: ...]` gaps are now checked too |
| Rule score | Held-out AUC 0.920 in Indonesian, 0.806 in English and 0.614 in Mandarin (beta corpus: HC3, Wikipedia, Wikinews and generated texts) |
| Trigger and behaviour | 20/20 trigger prompts on Claude Code and the default OpenCode model; the 1 January 2027 105-case run on the default OpenCode model (same editor and judge, no baseline) had 85/105 clean runs and 826/865 checks (95.5%) |
| Peer and detector | Mean rank 3.5/7 in English (first of 7) and 4.3/9 in Indonesian (third of 9); on the 30 December 96-text set, texts above threshold fell from 50.0% to 8.3% on desklib, from 91.7% to 58.3% on tropa-mini and from 100.0% to 41.7% on vanguard, and stayed at 91.7% on greyscope (12 pairs each) |
| Test compute | CPU-only reruns on 2 cores (Intel Core i3-7020U, 8 GB RAM); GPU runs on NVIDIA T4 16 GB and NVIDIA RTX 3090 24 GB with a 96-vCPU host and 110 GB RAM |

The peer comparison is the 30 December 2026 held-out run (0.23.0 snapshot); all four headline English detectors were rerun on that set. See [RESULTS.md](evals/compare/RESULTS.md) and [evals/detectors/README.md](evals/detectors/README.md).

**Start now:** install the npm CLI (`npm install -g not-just-x`, then `not-just-x slop draft.md`; `npx not-just-x` works too), install the Claude Code plugin (`claude plugin marketplace add farrashaykar/not-just-x`, then `claude plugin install not-just-x@not-just-x`), copy [`skills/not-just-x`](skills/not-just-x) for another agent, use the [playground](https://farrashaykar.github.io/not-just-x/), or use the [GitHub Action](docs/ACTION.md).

**The workflow kit for not-just-x:** [`content-agent-kit`](https://github.com/farrashaykar/content-agent-kit) carries one idea from brief and research to outline, draft, humanizing, fact-check, QA and repurposing across 12 formats and 11 channels. It vendors this skill as its quality layer, so the anti-slop, voice and fact guard travel with the whole content workflow.

### No Node? Copy and paste

You do not need Node, a CLI or a plugin. Open [`skills/not-just-x/SKILL.md`](skills/not-just-x/SKILL.md), paste it into TypingMind, ChatGPT, Claude Web or any chat that accepts Markdown instructions, then paste your draft with a request such as:

> Check this text for AI slop and rewrite it in my voice. Keep every number, name, date, qualifier and duty. Ask if a fact is missing.

For a reusable setup, fill [`examples/brand-voice-template.md`](examples/brand-voice-template.md) with two or three writing samples and paste the filled template with the draft. The Markdown path uses the same rules and fact guard as the scripts, without installing anything.

## See it on a real edit

<img src="docs/assets/demo.png" alt="Real terminal output of check.mjs showing slop score 92 to 0, words 41 to 25, no known pattern left, one fact to check, and one gap left for the user." width="100%">

**Before**

> Failure isn't the opposite of success, it's part of it. Last year I launched a course that sold just 7 seats. It taught me the real value of listening to your audience. Most creators skip this step. Don't be most creators.

**After**

> Last year I launched a course and sold 7 seats. I should have listened to my audience first. [fill in: what they told you afterwards]

The gap at the end is on purpose. The draft does not say what the audience told them, so the skill asks instead of making it up.

## Structure, not just word swaps

Three edits where the order and flow change, not only the banned words. Each one keeps the original facts and qualifiers.

**1. Status update: lead with the change**

Before:

> In today's fast-paced world, our returns process has been undergoing a comprehensive transformation. A number of changes have been implemented across various teams with the aim of improving the overall customer experience. As a result of these efforts, refund time has been reduced from 9 days to 4 days, and the new portal is scheduled to launch on 12 May.

After:

> The new returns portal launches on 12 May. Refunds now take 4 days instead of 9.

Note: the event and date move to the first sentence; the empty opener and process narration go. Facts kept: 9 days, 4 days, 12 May. Qualifiers kept: no "up to", "around" or "only" added or dropped.

**2. Product page: scannable specs, protected bound**

Before:

> The Trail Bottle is the perfect companion for every adventure. Crafted from stainless steel, it keeps drinks cold for up to 12 hours. Available in Black, Sage and Sand, this premium bottle is leak-proof and priced at just $24.

After:

> Trail Bottle: stainless steel, keeps drinks cold up to 12 hours, leak-proof lid, Black, Sage or Sand. Only $24.

Note: the sentence becomes a spec line with the price and colors in front. "up to 12 hours" stays a bound, not "12 hours"; "just $24" keeps the same limiter as "Only $24". No material, test or guarantee is added.

**3. Community notice: put doers and dates in order**

Before:

> A new bench was installed in the pocket park on 3 May. The bench was funded by a grant of 1,200 pounds from the town council. Volunteers painted it over one weekend. A thank-you event will be held on 14 June at 4 pm.

After:

> A new bench went into the pocket park on 3 May. Volunteers painted it over one weekend, paid for by a 1,200 pound town council grant. Thank-you event: 14 June, 4 pm.

Note: press-release passives and "will be held" become people and dates. Facts kept: 3 May, 1,200 pounds, town council, volunteers, 14 June, 4 pm. No name, quote or extra fact appears.

## What it does

| Job | What it does | What you get |
|---|---|---|
| Detect | Marks weak sentences with reasons and a 0 to 100 score; every point traces to a rule and a sentence | Findings you can check, not a black-box percentage |
| Transform | Checks, edits, writes from notes or retells machine-shaped sentences while keeping good lines, jokes, sign-offs, paragraph breaks and register | Text at the writer's own level, not generic slang |
| Guard | Compares numbers, units, time windows, dates, names, quotes, links, citations, qualifiers, bounds, duties, hedges and leftover `[fill in: ...]` gaps before and after | Facts stay exact; missing facts become `[fill in: ...]` gaps, not inventions |
| Match and check | Profiles a voice from two or three samples, checks citations and p-values for papers, keeps English, Indonesian, Mandarin and beta Japanese, Korean and French separate, and checks fonts, sizes, line height and margins from CSS/HTML and alt text in HTML, SVG or Markdown | A reusable voice profile, paper, layout and alt text checks, and no cross-language translation |

## What it handles

Every request starts from the universal contract [core.md](skills/not-just-x/references/core.md), the language files ([english.md](skills/not-just-x/references/language/english.md), [indonesian.md](skills/not-just-x/references/language/indonesian.md), [chinese.md](skills/not-just-x/references/language/chinese.md), [japanese.md](skills/not-just-x/references/language/japanese.md), [korean.md](skills/not-just-x/references/language/korean.md), [french.md](skills/not-just-x/references/language/french.md), [register.md](skills/not-just-x/references/language/register.md), [voice.md](skills/not-just-x/references/language/voice.md), [slang-abbreviations.md](skills/not-just-x/references/language/slang-abbreviations.md)), the seven-check [hardening.md](skills/not-just-x/references/hardening.md), one domain core and the closest sub-medium file. The [manifest](skills/not-just-x/references/manifest.json) lists all 11 domains and 46 sub-mediums, and `route.mjs` reads it to suggest a domain and sub file. Formatting guidance lives in [formatting.md](skills/not-just-x/references/formatting.md). Locale adaptation guidance is in [localisation.md](skills/not-just-x/references/localisation.md).

| Medium | Status | Sub-mediums |
|---|---|---|
| **[Content](skills/not-just-x/references/mediums/content/core.md)** | Ready | [caption](skills/not-just-x/references/mediums/content/caption.md), [email](skills/not-just-x/references/mediums/content/email.md), [newsletter](skills/not-just-x/references/mediums/content/newsletter.md), [long-form](skills/not-just-x/references/mediums/content/long-form.md), [ads](skills/not-just-x/references/mediums/content/ads.md), [script](skills/not-just-x/references/mediums/content/script.md) |
| **[Product](skills/not-just-x/references/mediums/product/core.md)** | Ready | [landing](skills/not-just-x/references/mediums/product/landing.md), [listing](skills/not-just-x/references/mediums/product/listing.md), [pricing-support](skills/not-just-x/references/mediums/product/pricing-support.md), [seo](skills/not-just-x/references/mediums/product/seo.md) |
| **[Career](skills/not-just-x/references/mediums/career/core.md)** | Ready | [cv](skills/not-just-x/references/mediums/career/cv.md), [cover-letter](skills/not-just-x/references/mediums/career/cover-letter.md), [profile](skills/not-just-x/references/mediums/career/profile.md), [reviews](skills/not-just-x/references/mediums/career/reviews.md) |
| **[Academic](skills/not-just-x/references/mediums/academic/core.md)** | Ready | [abstract](skills/not-just-x/references/mediums/academic/abstract.md), [paper](skills/not-just-x/references/mediums/academic/paper.md), [citations-stats](skills/not-just-x/references/mediums/academic/citations-stats.md) |
| **[Code](skills/not-just-x/references/mediums/code/core.md)** | Ready | [comments](skills/not-just-x/references/mediums/code/comments.md), [commits-pr](skills/not-just-x/references/mediums/code/commits-pr.md), [readme-docs](skills/not-just-x/references/mediums/code/readme-docs.md), [api-reference](skills/not-just-x/references/mediums/code/api-reference.md), [quality](skills/not-just-x/references/mediums/code/quality.md), [errors-logs](skills/not-just-x/references/mediums/code/errors-logs.md) |
| **[UI/UX](skills/not-just-x/references/mediums/ux/core.md)** | Ready | [errors](skills/not-just-x/references/mediums/ux/errors.md), [microcopy](skills/not-just-x/references/mediums/ux/microcopy.md), [notifications-a11y](skills/not-just-x/references/mediums/ux/notifications-a11y.md), [alt-text](skills/not-just-x/references/mediums/ux/alt-text.md) |
| **[Docs](skills/not-just-x/references/mediums/docs/core.md)** | Ready | [readme-api](skills/not-just-x/references/mediums/docs/readme-api.md), [runbook-adr](skills/not-just-x/references/mediums/docs/runbook-adr.md), [changelog-release](skills/not-just-x/references/mediums/docs/changelog-release.md), [guide](skills/not-just-x/references/mediums/docs/guide.md) |
| **[Prompts](skills/not-just-x/references/mediums/prompt/core.md)** | Ready | [system](skills/not-just-x/references/mediums/prompt/system.md), [tools](skills/not-just-x/references/mediums/prompt/tools.md), [rag-structured](skills/not-just-x/references/mediums/prompt/rag-structured.md), [image-prompts](skills/not-just-x/references/mediums/prompt/image-prompts.md) |
| **[Data](skills/not-just-x/references/mediums/data/core.md)** | Ready | [dashboard](skills/not-just-x/references/mediums/data/dashboard.md), [charts](skills/not-just-x/references/mediums/data/charts.md), [metrics-dictionary](skills/not-just-x/references/mediums/data/metrics-dictionary.md) |
| **[Education](skills/not-just-x/references/mediums/education/core.md)** | Ready | [feedback](skills/not-just-x/references/mediums/education/feedback.md), [rubric-lesson](skills/not-just-x/references/mediums/education/rubric-lesson.md), [quiz](skills/not-just-x/references/mediums/education/quiz.md) |
| **[Formal](skills/not-just-x/references/mediums/formal/core.md)** | Ready | [letters](skills/not-just-x/references/mediums/formal/letters.md), [notices](skills/not-just-x/references/mediums/formal/notices.md), [policy-sop](skills/not-just-x/references/mediums/formal/policy-sop.md), [speech](skills/not-just-x/references/mediums/formal/speech.md), [slides](skills/not-just-x/references/mediums/formal/slides.md) |

## Install

**npm package** (the same scripts through one command; no install needed with `npx`):

```
npm install -g not-just-x
not-just-x slop draft.md
not-just-x check before.md after.md
not-just-x format page.html --json
```

Claude Code plugin:

```
claude plugin marketplace add farrashaykar/not-just-x
claude plugin install not-just-x@not-just-x
```

For other agents, copy the folder [`skills/not-just-x`](skills/not-just-x) to your agent's skills directory, for example `.claude/skills/`, `.opencode/skills/` or `.agents/skills/`. The skill is plain `SKILL.md`, Markdown references and Node scripts, so any agent that reads skills can use it. Scripts need Node 20 or newer and no packages. Without Node the skill still works from the reference files.

**Stay updated.** In Claude Code, turn on auto-update for the `not-just-x` marketplace in `/plugin` (Marketplaces), or run `claude plugin marketplace update not-just-x` and then `claude plugin update not-just-x`. In a copied skill folder, `node scripts/update.mjs` checks GitHub for a newer release and `--apply` updates it in place; in a git clone, `git pull` works too. Releases are listed in [CHANGELOG.md](CHANGELOG.md).

You can also run the scripts directly:

```
node skills/not-just-x/scripts/slop.mjs draft.md
node skills/not-just-x/scripts/check.mjs --start draft.md
node skills/not-just-x/scripts/check.mjs draft.md
node skills/not-just-x/scripts/facts.mjs before.md after.md
node skills/not-just-x/scripts/voice.mjs mine1.md mine2.md --draft new.md
node skills/not-just-x/scripts/paper.mjs thesis.md --lookup
node skills/not-just-x/scripts/route.mjs "bikinin caption ig"
```

### Toolbox

| Tool | Use |
|---|---|
| [`slop.mjs`](skills/not-just-x/scripts/slop.mjs) | Score and findings for one text; `--json` and `--fail-on` |
| [`check.mjs`](skills/not-just-x/scripts/check.mjs) | Before/after comparison with facts, gaps and new patterns; one report for each file in a multi-file run |
| [`changes.mjs`](skills/not-just-x/scripts/changes.mjs) | Sentence-level change list with ids, safe/guessed labels, safe-only filter and rollback by change id |
| [`repro.mjs`](skills/not-just-x/scripts/repro.mjs) | One command for your own text: score, rule frequencies, facts and timing as JSON |
| [`facts.mjs`](skills/not-just-x/scripts/facts.mjs) | Numbers, dates, names, quotes, qualifiers, duties and hedges changed between versions |
| [`format.mjs`](skills/not-just-x/scripts/format.mjs) | Font piles, tiny text, tight line height, wide line length and cramped margins in CSS or HTML |
| [`alt.mjs`](skills/not-just-x/scripts/alt.mjs) | Missing, generic, filename, redundant, keyword-list and long alt text in HTML, SVG or Markdown |
| [`register.mjs`](skills/not-just-x/scripts/register.mjs) | Dropped casual terms, added officialese, pronoun shifts or collapsed line breaks between a draft and edit in English or Indonesian |
| [`seo.mjs`](skills/not-just-x/scripts/seo.mjs) | HTML SEO title, meta description and H1 checks for length, keyword stuffing, ranking claims, stock phrases and duplicates |
| [`slides.mjs`](skills/not-just-x/scripts/slides.mjs) | Markdown slide decks: dense slides, long or missing titles, long lines, buzzwords, all-caps lines, emoji bullets, stock closers and placeholder claims |
| [`voice.mjs`](skills/not-just-x/scripts/voice.mjs) | Voice profile from two or three samples |
| [`paper.mjs`](skills/not-just-x/scripts/paper.mjs) | Citation, p-value and percentage checks; optional DOI lookup |
| [`route.mjs`](skills/not-just-x/scripts/route.mjs) | Suggests a domain core and sub-medium from the request |
| [`rhythm.mjs`](skills/not-just-x/scripts/rhythm.mjs) | Descriptive sentence rhythm, punctuation, script and formatting metrics; not an authorship test |
| [`effort.mjs`](skills/not-just-x/scripts/effort.mjs) | Suggests a light, standard or heavy editing path from the local pre-score |
| [MCP server](tools/mcp-server.mjs) | Six tools over stdio for MCP clients; see [MCP.md](docs/MCP.md) |
| [GitHub Action](action.yml) | Checks changed docs and UI strings; see [ACTION.md](docs/ACTION.md) |
| [Playground](https://farrashaykar.github.io/not-just-x/) | Live browser page with the same rules, findings, rule hits, fact guard and short-text warning; offline copy in [playground/index.html](playground/index.html), no install or network for that copy; [docs and project links](https://farrashaykar.github.io/not-just-x/site/index.html) sit beside it |

`slop.mjs`, `check.mjs` and `repro.mjs` accept `--preset` (`caption`, `email`, `listing`, `landing`, `cv`, `paper`, `code-comment` and six more), `--only <ids>` (alias `--rules`) and `--skip <ids>` to narrow the rule pack, plus `--lang <en|id|zh|ja|ko|fr>` and `--stdin`. `slop.mjs --list-rules` shows what applies to your mode and language, and `--json` includes `ruleHits` with each rule id and count plus the active `selection`. `slop.mjs` and `check.mjs` also accept `--fail-on <score>`; `check.mjs` takes three or more files as a batch with one report per file and exits with code 2 if any scored file reaches the threshold. A `.notjustx.json` file in the working directory or a parent can set `mode` or `preset`, `lang`, `failOn`, `only` and `skip`; add `glossary` there to protect exact terms in `check.mjs` and `changes.mjs`. The [rule guide](docs/RULES.md) has the preset table, rule counts per mode and recommended defaults. For a hard fact gate, `check.mjs original.md edited.md --fail-on-facts` exits with code 3 when a `changed` fact is outside `--allow-facts`; set `failOnFacts` and `allowFacts` in `.notjustx.json` to keep it. A script-only demo with no model is in [examples/script-only-demo.md](examples/script-only-demo.md). `--redact` on `facts.mjs`, `check.mjs`, `slop.mjs` and `repro.mjs` masks emails, links, phone numbers and common token shapes in text and JSON reports. The npm binary exposes the same commands, and `format.mjs` checks typography with `--json`, `--redact` and `--fail`; [references/formatting.md](skills/not-just-x/references/formatting.md) gives font, size, leading and margin guidance for each medium. `alt.mjs` checks alt text in HTML, SVG and Markdown with `--json`, `--redact` and `--fail`; [references/mediums/ux/alt-text.md](skills/not-just-x/references/mediums/ux/alt-text.md) has the guidance. `register.mjs` compares a draft and edit with `--json` and `--fail` for lost casual register or added officialese in English and Indonesian; [references/language/register.md](skills/not-just-x/references/language/register.md) has the guidance. `seo.mjs` checks HTML titles, meta descriptions and H1s with `--json`, `--redact` and `--fail`; [references/mediums/product/seo.md](skills/not-just-x/references/mediums/product/seo.md) has the guidance. `slides.mjs` checks Markdown decks for dense slides, long or missing titles, long lines, buzzwords, all-caps, emoji bullets, stock closers and placeholder claims with `--json`, `--redact` and `--fail`; [references/mediums/formal/slides.md](skills/not-just-x/references/mediums/formal/slides.md) has the guidance.

For GitHub Actions, the composite action in [docs/ACTION.md](docs/ACTION.md) checks changed docs and UI strings and fails at a chosen score; the same helper works as a local pre-commit check.

Everything runs on your computer. Only `paper.mjs --lookup` (sends the DOI) and `scripts/update.mjs` (checks GitHub for a new release) use the network. You can ask in your own words:

```
this sounds like ChatGPT, fix it but keep the numbers
rapihin caption ini dong, jangan kaku, tetep pake gue
does this read as AI? don't change it, just tell me where
rewrite this error message and keep the error code
humanize these three prompts without making them vague
```

## How it works

The skill first decides whether you want a check, an edit, a new text from notes or a voice match. It loads the matching language and medium reference, uses deterministic rules when Node is available, then does a second pass for what editing breaks: a lost fact or qualifier, a deleted joke or sign-off, merged paragraphs, flattened wording, a register shift or a run of choppy sentences. More detail is in [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md).

## How well it works

### Evaluation overview

| Evaluation | Scope | Latest result | Details |
|---|---|---|---|
| Unit and rule tests | `tests/`, no model | 453 tests pass | `npm test` |
| Trigger cases | 20 prompts (10 should start, 10 should stay quiet) | Claude Code 20/20, default OpenCode 20/20 | [docs/MODELS.md](docs/MODELS.md) |
| Behaviour cases | 105 cases (42 English, 42 Indonesian, 6 Chinese beta, 5 each Japanese, Korean and French beta); the 1 January 2027 run covers all 105 cases (one run per case, no baseline); earlier 61-case runs are historical | Default OpenCode model (same editor and judge): 85/105 clean runs (39/42 English, 31/42 Indonesian, 6/6 Chinese beta, 3/5 each French, Japanese and Korean); 826/865 checks (95.5%); 2 runs did not call the skill (`injection-tool-en`, `slang-register-ja`); earlier 61-case rows are historical | [docs/MODELS.md](docs/MODELS.md) |
| Peer comparison | 24 held-out tasks, 7 English and 9 Indonesian arms, 3 judge readings; plus a 12-task Mandarin pilot (plain vs not-just-x) | `not-just-x` mean rank 3.5/7 English (first of 7) and 4.3/9 Indonesian (third of 9); listed facts kept 100% / 100%. Mandarin pilot tied at mean rank 1.5 with facts kept 100% in both arms | [evals/compare/RESULTS.md](evals/compare/RESULTS.md); [RESULTS-ZH.md](evals/compare/RESULTS-ZH.md) |
| Detector benchmark | 9 open detectors, 5% false-alarm threshold | greyscope 96.0% at 5% FPR (AUC 0.991); 30 Dec 96-text rerun: desklib 50.0% to 8.3%, tropa-mini 91.7% to 58.3%, greyscope 91.7% to 91.7% and vanguard 100.0% to 41.7% before/after (12 pairs each) | [evals/detectors/README.md](evals/detectors/README.md) |
| Model and harness matrix | Claude Code, OpenCode, 7 models | trigger and behaviour results per model | [docs/MODELS.md](docs/MODELS.md) |
| Routing and classifier experiments | BM25 router, TF-IDF classifier | router applied as an optional helper; classifier rejected after the confound audit | [experiments/README.md](experiments/README.md) |

### Real-world tests

Three licensed before/after cases are in [docs/CASE-STUDIES.md](docs/CASE-STUDIES.md): an English product page from a CC-BY-4.0 machine-text corpus (slop score 99 to 0, no listed fact changed), an Indonesian academic paragraph from a CC0 corpus (93 to 0, zero changed facts, one qualifier flag from a removed frame) and a realistic Mandarin release note from the beta draft suite (98 to 0, no fact changed; the Mandarin HC3 corpus covers only open QA and finance answers, so this release-note example is not corpus evidence). Each case includes the source text, the edit, the saved JSON and the command to reproduce it. Run the same command on your own text with `repro.mjs before.md after.md --json`; it reports score, rule frequencies, changed facts and timing locally without calling the network.

### Peer comparison

The comparison had 24 held-out drafts, 12 English and 12 Indonesian. A plain prompt, not-just-x and the peer skills edited each draft, and a judge who did not know which arm made which version ranked every version three times. This is the 30 December 2026 run on the 0.23.0 files (snapshot `a2f4ec8e7e8c`), with editor `deepseek/deepseek-v4.1-flash-1214` and judge `deepseek/deepseek-v4.1-flash-1214`.

| English arm | Mean rank | Indonesian arm | Mean rank |
|---|---|---|---|
| **not-just-x** | **3.5** | avoid-ai-writing | 4.0 |
| no-ai-slop | 3.7 | humanizer-indonesia | 4.2 |
| anti-slop | 4.0 | **not-just-x** | **4.3** |
| avoid-ai-writing | 4.1 | anti-slop | 4.4 |
| stop-slop | 4.2 | plain | 4.7 |
| plain | 4.2 | no-ai-slop | 5.4 |
| humanizer | 4.4 | humanizer-id | 5.8 |
| | | stop-slop | 5.8 |
| | | humanizer | 6.4 |

`not-just-x` kept 100% of listed facts in English and Indonesian, with 0.0 statements added per text and 0.1 changed statements per text in both languages. Its strongest scores were clarity (4.9/5 in both languages) and keeping the meaning (4.4/5 in both). It ranked first of seven arms in English (mean 3.5, 95% interval 2.6 to 4.5) and third of nine in Indonesian (mean 4.3, 3.2 to 5.4). The intervals are wide, and the judge was the same model as the editor. Full tables, intervals and judge reasons are in [evals/compare/RESULTS.md](evals/compare/RESULTS.md). A summary is in [docs/BENCHMARKS.md](docs/BENCHMARKS.md).

These are the 0.23.0 files at the time of the run; later tuning happens on a separate practice set, which never counts as a result.

### Detectors

Detectors are a secondary measure, not proof of authorship. Share of texts above each detector's 5% false-alarm threshold:

| Detector | Text set | Before | After not-just-x | Plain prompt |
|---|---|---|---|---|
| desklib | 30 Dec set, 96 texts | 50.0% | 8.3% | 18.2% |
| tropa-mini | 30 Dec set, 96 texts | 91.7% | 58.3% | 63.6% |
| greyscope | 30 Dec set, 96 texts | 91.7% | 91.7% | 90.9% |
| vanguard (held out) | 30 Dec set, 96 texts | 100.0% | 41.7% | 63.6% |

Desklib and tropa-mini were rerun on CPU and greyscope and held-out vanguard on an NVIDIA RTX 3090 (24 GB) on the 96 English texts of the 30 December held-out comparison: for not-just-x, desklib's share above threshold fell from 50.0% to 8.3% (five of 12 pairs crossed down, none crossed up; exact McNemar p=0.063), tropa-mini's from 91.7% to 58.3% (four down, none up; p=0.125) and vanguard's from 100.0% to 41.7% (seven down, none up; p=0.016), while greyscope stayed at 91.7% (none crossed either way; p=1.000; median change -0.32). The plain prompt went from 54.5% to 18.2% on desklib, from 90.9% to 63.6% on tropa-mini and on vanguard, and stayed at 90.9% on greyscope (11 pairs each). Other skill arms ended lower on tropa-mini (no-ai-slop and stop-slop at 33.3%) and on desklib (no-ai-slop at 0.0%), stayed at 91.7% on greyscope except stop-slop at 83.3%, and on vanguard not-just-x ended lowest (other arms 50.0% to 66.7%). All four headline English detectors now use the 30 December 96-text set. English calibration on 200 human and 200 machine texts found greyscope 96.0% at 5% false alarms (AUC 0.991), tropa-mini 80.0% (0.945), vanguard 69.5% (0.896, held out), desklib 56.5% (0.870) and fast-detectgpt 12.0% (0.533, left out of before/after). No Indonesian detector reached the 50% bar; indobert-platina found 39.5% and saksara 27.0% at 5% false alarms. Full tables and limits are in [evals/detectors/README.md](evals/detectors/README.md).

Chinese calibration (1 January 2027, balanced 200 human + 200 machine): sloptotal found 63.5% of machine texts at 5% false alarms (AUC 0.909) and mokawa-zh 90.5% (AUC 0.976); mokawa-zh fine-tuned on HC3-Chinese, so its result may be optimistic.

### Tested models and harnesses

The skill has been tested in Claude Code (`claude-sonnet-5-6`) and in OpenCode (`deepseek-v4.1-flash-1214`, `kimi-k3`, `deepseek-v4-pro`, `particle-1:free`, `flint-v1.1:free`, `intellect-4:free`). On the 20-prompt trigger suite, Claude Code and the default OpenCode model both passed 20/20. The first complete 105-case behaviour run (42 English, 42 Indonesian, 6 Chinese beta, 5 each French, Japanese and Korean) used the default OpenCode model as both editor and judge, one run per case and no baseline: 85/105 clean runs (81%) and 826/865 checks (95.5%), with 39 failed checks across 20 runs and 2 runs that did not call the skill (injection-tool-en, slang-register-ja). By language: English 39/42, Indonesian 31/42, Chinese beta 6/6, French, Japanese and Korean 3/5 each. Earlier 61-case runs on 0.19.0 and 0.21.0 files are historical. Full numbers and failures are in [docs/MODELS.md](docs/MODELS.md).

## Data and evidence

Shareable texts in `data/texts/` hold 1,994 human and 1,592 machine texts in English, 2,777 human and 232 machine texts in Indonesian, 420 human and 311 machine texts in Mandarin, and 200 human each for Japanese, Korean and French with 129 Japanese, 122 Korean and 124 French machine texts: human journalism, Wikipedia, blogs, Wikipedia discussions from 2022 to 2026, curated IndoNLU reviews, 29 Karya spoken transcripts, 40 Jakarta Lisan spoken narratives, 108 Indonesian academic abstracts, 278 Indonesian technical docs, 100 Hoppscotch Indonesian UI strings, 100 Jitsi Meet Indonesian UI strings, 100 Zulip Indonesian UI strings, 100 Medusa Indonesian UI strings, 100 Strapi Indonesian UI strings, 157 English Kubernetes docs, 100 Hoppscotch English UI strings, 100 Jitsi Meet English UI strings, 100 Zulip English UI strings, 100 Medusa English UI strings, 100 Strapi English UI strings, 180 Dolly prompts, 440 HC3 Mandarin answers, 100 Wikipedia articles, 100 Wikinews articles and 91 generated texts for Mandarin, 100 Wikipedia articles, 100 Global Voices journalism rows for Korean and French, 100 Aozora Bunko literature rows for Japanese and 129 Japanese, 122 Korean and 124 French generated texts, and machine texts across genres. Every source and licence is listed in [data/README.md](data/README.md).

The rules number 197: 19 shared, 44 English, 35 Indonesian, 39 Mandarin Chinese and 20 each for beta Japanese, Korean and French. Mandarin is still beta: its rules are tested against 17 focused and 3 casual drafts and measured on 420 human and 311 machine texts (`hc3-zh`, `wiki-zh`, `news-zh` and `generated-zh`: HC3 answers, 100 Wikipedia articles, 100 Wikinews articles and 91 generated texts), which gives a held-out AUC of 0.614; the list is still evolving. Japanese, Korean and French are beta too: each is measured on 100 human Wikipedia articles plus 100 non-Wikipedia human rows (Global Voices journalism for Korean and French, Aozora Bunko literature for Japanese) and 122 to 129 generated texts, giving held-out AUCs of 0.538, 0.569 and 0.568, with more than one model and three prompt sets and no native review yet. The references are a universal core, language files, formatting guidance and 11 domains with 46 sub-mediums, all listed in `references/manifest.json`. On held-out texts the score reaches AUC 0.806 in English and 0.920 in Indonesian. Per-rule tables are in [docs/evidence.md](docs/evidence.md). The suite has 453 tests and runs on Linux and Windows in CI; macOS runs in a manual workflow while GitHub-hosted macOS capacity settles. Language readiness checklist: [docs/LANGUAGE-READINESS.md](docs/LANGUAGE-READINESS.md). Code quality standards: [docs/CODE-QUALITY.md](docs/CODE-QUALITY.md).

## Roadmap

| Phase | Focus | Status |
|---|---|---|
| 0 | Foundation: skill, references, rules, evaluation harness | Done |
| 1 | Evidence and data: held-out comparison, detector reruns, data gaps | In progress |
| 2 | Engineering hardening: gates, coverage, redaction, injection cases, playground | Planned |
| 3 | Distribution: npm and one-command install, integrations | Planned |
| 4 | Language expansion: beta Japanese, Korean and French; Brazilian Portuguese | Beta packs live; pt-BR deferred behind gate |

Read the itemised plan in [docs/ROADMAP.md](docs/ROADMAP.md).

## What it cannot do

| Limit | What it means |
|---|---|
| It does not prove who wrote a text | The score counts habits. People have some of these habits, and careful machine text has few. Do not use it to accuse a student or an applicant. |
| It does not promise to pass an AI detector | We test on detectors and publish what we find, but we do not tune the skill to them. |
| It does not know your story | Where a detail is missing, it asks or leaves a gap. Thin notes give a short text. |
| It does not replace your reading | Compare the facts yourself before something important goes out. |
| It is less proven in casual text | We have few human-written casual texts with a licence that lets us share them. See [data/README.md](data/README.md). |
| The ranking is a small sample | In the 30 December 2026 official comparison it ranked mean 3.5/7 in English (first of seven) and 4.3/9 in Indonesian (third of nine), on 12 drafts per language and three judge readings. The intervals are wide, the judge shares the editor's model family, and the run used the 0.23.0 snapshot. |
| Its rules are curated heuristics | The 197 rules (19 shared, 44 English, 35 Indonesian, 39 Mandarin beta, 20 each Japanese, Korean and French beta) catch known habits; every language can miss one or flag a plain sentence. Mandarin has a broader but still limited corpus (`hc3-zh`, `wiki-zh`, `news-zh` and `generated-zh`); Japanese, Korean and French each have 200 human rows (100 Wikipedia articles plus 100 non-Wikipedia rows) and 122 to 129 generated texts; none of the four beta packs has native review, so all four stay beta. |
| It checks fidelity, not truth | The fact guard reports what changed between a draft and its edit, or between two texts you pass to it. It cannot tell whether the original source is right. Verify sources yourself and use `paper.mjs` for citations and lookups. |

Where it is strongest: exactness. The fact guard tracks numbers, units, time windows, dates, names, quotes, links, citations, qualifiers, bounds, duties, hedges, polarity, future or completed tense markers, actor changes and leftover placeholder gaps, and reports changes in all six languages; some checks, such as actor swaps, are Latin-script heuristics and remain limits. English and Indonesian have corpus evidence and recorded behaviour evidence (the current 105-case run and earlier 61-case harness rows); Indonesian also has rules for local habits that English-first skills do not cover. Mandarin, Japanese, Korean and French are beta with small corpora.

If your school or journal asks you to say that you used AI, say so. The skill never removes such a note.

## FAQ

**Is this tested on real text, not just a demo?**
Yes. [docs/CASE-STUDIES.md](docs/CASE-STUDIES.md) shows three licensed before/after edits with slop scores, changed facts and timings, including a CC-BY-4.0 English product page and a CC0 Indonesian academic paragraph. The official comparison used 24 held-out drafts, and the shareable texts in `data/texts/` are public. You can rerun any case or test your own text with `node skills/not-just-x/scripts/repro.mjs before.md after.md --json`.

**Do I need Claude Code or Node?**
No. The skill is plain Markdown and works without Node. The scripts need Node 20 or newer and zero packages. It has been tested in Claude Code and OpenCode and works in any agent that reads `SKILL.md`. A script-only demo that uses no model is in [examples/script-only-demo.md](examples/script-only-demo.md).

**Does it prove who wrote a text, or help pass an AI detector?**
No. It counts habits, and people write like this too. It never promises a detector pass and refuses requests to hide AI use; it offers an honest edit and disclosure wording instead. The fact guard checks fidelity to your draft, not whether the facts in it are true.

**Which languages are strongest?**
English and Indonesian have corpus evidence, the current 105-case behaviour run (one run per case, no baseline) and complete references. English has 44 language-specific rules and Indonesian 35, with 19 shared rules running on both. Mandarin is beta: 39 rules tested on examples, 17 focused drafts and a 731-text corpus (`hc3-zh`, `wiki-zh`, `news-zh`, `generated-zh`; 420 human and 311 machine; AUC 0.614). Japanese, Korean and French are beta packs with 20 rules each, four focused drafts each and a small corpus (200 human rows: 100 Wikipedia articles plus 100 non-Wikipedia rows, and 122 to 129 generated texts each; held-out AUC 0.538, 0.569 and 0.568), with no native review yet. The fact guard is the part we would rely on most in every language.

**How good is it compared with other skills?**
Top of the 7 English arms and third of 9 Indonesian arms in the 30 December 2026 official comparison: mean rank 3.5/7 in English and 4.3/9 in Indonesian, with 12 tasks per language and three judge readings. Listed facts were kept 100% in both languages, with 0.1 changed statements per text. Intervals are wide and the judge was the same model as the editor; treat the numbers as a small sample, not a leaderboard. Scores on short texts (under about 80 words, or 80 characters in Chinese) are flagged as unreliable.

**Can I block a publish when a fact changes?**
Yes. `check.mjs before.md after.md --fail-on-facts --allow-facts "40 loaves,18 April"` exits with code 3 when a `changed` fact falls outside the allowlist. In `.notjustx.json`, set `failOnFacts` and `allowFacts`; add `--strict-facts` or `strictFacts` to block check-level items too. The allowlist accepts exact values (`"40,50"`) or contextual phrases (`"40 loaves"`, `"18 April"`); bare class names such as `"date"` do not approve every change. Changed numbers, names, dates, quotes, links and citations trigger the gate; check-level warnings such as a removed hedge are reported without failing it unless strict mode is on. The composite Action takes `fact-gate`, `strict-facts` and `allow-facts` inputs, and the CI recipe is in [docs/QA-GATE.md](docs/QA-GATE.md).

**Can I run only a few rules?**
Yes. Pick a preset such as `caption`, `paper` or `code-comment`, then use `--only` or `--skip`, or set `preset`, `only` and `skip` in `.notjustx.json`. `--list-rules` shows what applies and `--json` returns `ruleHits` with counts. [docs/RULES.md](docs/RULES.md) explains the packs.

**Does it send my text anywhere?**
No. All scripts run locally and offline. Only `paper.mjs --lookup` (sends a DOI) and `scripts/update.mjs` (checks GitHub for a release) use the network.

**Is it free?**
Yes, MIT licence. You can use it, fork it, or send a rule or data proposal; more questions are answered in [docs/FAQ.md](docs/FAQ.md).

## In this repository

| Folder | What is in it |
|---|---|
| [skills/not-just-x](skills/not-just-x/SKILL.md) | The skill: instructions, references per language and medium, rules, scripts |
| [data](data/README.md) | Human and machine texts in English, Indonesian and Mandarin (HC3, Wikipedia and generated texts), with the licence of each source |
| [examples](examples/brand-voice-template.md) | Ready-to-fill brand voice template for the no-Node copy-paste workflow |
| [docs](docs/ROADMAP.md) | Roadmap, architecture, benchmarks, evidence, FAQ and assets |
| [evals](evals/README.md) | Behaviour and trigger cases, comparison with other skills, detector benchmark |
| [tests](tests) | Checks without a model; every rule carries its own examples |
| [tools](tools) | Data fetching, generation, measurement, repository metadata, routing, updates and visual generation |
| [agents](agents/social-data-curator.md) | Subagent workflow for collecting and curating licence-clear social media data |
| [experiments](experiments/README.md) | Classifier and reference-retrieval experiments, with run scripts and results |

## Community and feedback

The maintainer reads criticism and suggestions across platforms, especially X and Threads, and turns useful ones into tests, rules and docs. The 30 December 2026 feedback summary and follow-up plan are in [docs/COMMUNITY.md](docs/COMMUNITY.md). False alarms, rule ideas and licensed data are welcome in [issues](https://github.com/farrashaykar/not-just-x/issues).

**Sponsor:** [GitHub Sponsors](https://github.com/sponsors/farrashaykar) funds licence-clear data collection, GPU detector runs and native language review. The sponsor button also appears at the top of the repository.

## Unofficial token notice

not-just-x has no official token. A third-party Solana meme token using the project name and GitHub link was launched without permission and is not affiliated with or endorsed by this project. Read the [unofficial token notice](docs/TOKEN-DISCLAIMER.md) before interacting with it. Do not buy it as a donation; use [GitHub Sponsors](https://github.com/sponsors/farrashaykar) instead.

## Contributing

Reports of false alarms help most: send the sentence and why it is fine. Rule ideas, new examples, data with a clear licence and new medium references are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Security reports go through [SECURITY.md](SECURITY.md).

## Licence and credits

Code and instructions are under the [MIT licence](LICENSE). Texts in `data/` keep the licence of their source. [CREDITS.md](CREDITS.md) names the skills, papers and data sets this work learned from. Citation metadata is in [CITATION.cff](CITATION.cff).
