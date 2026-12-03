<div align="center">

<img src="https://sherwinvishesh.github.io/clara/docs/media/logo.svg" width="96" height="96" alt="Clara logo: three columns of a board">

# Clara

**Jira tracks work. Clara ships it.**

Guardrails and memory for AI-written code, living in your repo.

Project management for software teams that work with coding agents. The board is a folder of
Markdown files in your repository, so there is no server, no database and no account. People
use the command line or a web board; agents use the same board over MCP, claim tickets, work
in their own git worktrees and hand their work in for review. Around the board sits a second
brain: a wiki of the project that the agents keep, linked to every ticket, document and file
of code it names.

[![npm](https://img.shields.io/npm/v/clara-ipm?label=npm&color=18181b&logo=npm&logoColor=white)](https://www.npmjs.com/package/clara-ipm)
[![License: Apache-2.0](https://img.shields.io/badge/license-Apache--2.0-18181b)](https://www.apache.org/licenses/LICENSE-2.0)
[![Node 22+](https://img.shields.io/badge/node-22%2B-18181b?logo=nodedotjs&logoColor=white)](#try-it-in-ten-seconds)
[![MCP: 19 tools](https://img.shields.io/badge/MCP-19%20tools-18181b)](https://sherwinvishesh.github.io/clara/docs/MCP.html)
[![Telemetry: none](https://img.shields.io/badge/telemetry-none-2fbf71)](#what-clara-can-and-cannot-do-on-your-machine)

**[Website](https://sherwinvishesh.github.io/clara/)** ·
**[Try the demo](#try-it-in-ten-seconds)** ·
**[Getting started](https://sherwinvishesh.github.io/clara/docs/GETTING-STARTED.html)** ·
**[Commands](https://sherwinvishesh.github.io/clara/docs/CLI.html)** ·
**[MCP tools](https://sherwinvishesh.github.io/clara/docs/MCP.html)** ·
**[Concepts](https://sherwinvishesh.github.io/clara/docs/CONCEPTS.html)** ·
**[Status](https://sherwinvishesh.github.io/clara/docs/STATUS.html)** ·
**[Contributing](CONTRIBUTING.md)**

<br>

[![A tour of Clara: the demo board as agents work, then Clara's own board with its second brain](https://sherwinvishesh.github.io/clara/docs/media/demo.gif)](https://sherwinvishesh.github.io/clara/docs/media/demo.mp4)

</div>

<br>

| | At a glance |
| ---: | --- |
| **1** | folder, `.clara/`, holds the whole board: tickets as Markdown, the history as an append-only log, both merged by git |
| **102** | operations in one registry, behind the command line, the web board, MCP, REST and the TypeScript library alike |
| **19** | MCP tools for agents: find the next ready ticket, claim it, read its context, ask a question, hand it in |
| **1** | second brain: notes, tickets, sprints, people, labels, your docs and the code they name, as one linked graph |
| **5** | kinds of note the brain writes by itself: a chat's summary at hand-in, a sprint's planning and its retro, a plan's phases and the day's standup |
| **7** | coding agents set up by one command, plus a custom adapter for anything with a command line |
| **7** | importers: Jira, Linear, GitHub issues, Trello, Beads, Backlog.md and Vibe Kanban |
| **0** | servers, databases, accounts or telemetry. The web board listens on 127.0.0.1 only |

## Guardrails and memory

**Guardrails.** Each agent works a ticket on a branch, in a git worktree of its own. The
board's checks must pass on the commit it hands in, and a person approves: an agent cannot move
its own work to done, change who reviews, or trust a command. Nothing a repository's config
names runs until a person on this machine has read it and said yes.

**Memory.** A chat forgets everything when it ends; the project does not. Handing a ticket in
writes a note of what the chat did, its files, its checks, the questions it asked and how they
were answered, linked to the ticket, its epic and the people. Starting a sprint writes its
planning note, closing it a retro, and `clara standup --save` the day. The next chat on related
work opens with the notes that bear on it, so no one explains the same thing twice, and git
keeps all of it.

<br>

<details>
<summary><b>Contents</b></summary>

- [Guardrails and memory](#guardrails-and-memory)
- [Try it in ten seconds](#try-it-in-ten-seconds)
- [The loop](#the-loop)
- [A second brain for the project](#a-second-brain-for-the-project)
- [How it compares](#how-it-compares)
- [How it works](#how-it-works)
- [What Clara can and cannot do on your machine](#what-clara-can-and-cannot-do-on-your-machine)
- [Set up your agent](#set-up-your-agent)
- [Use it as a library](#use-it-as-a-library)
- [Hosting](#hosting)
- [Clara's roadmap is a Clara board](#claras-roadmap-is-a-clara-board)
- [Develop](#develop)
- [FAQ](#faq)
- [More](#more)
- [Licence](#licence)

</details>

## Try it in ten seconds

```sh
npx clara-ipm demo
```

`clara demo` makes a throwaway project in a temporary folder and works its board with
scripted agents and Clara's real work loop: each agent claims a ticket and works in a worktree
of its own, one asks its lead a question, the checks fail once and pass on the second try, and
each ticket reaches review and is merged. The board opens in your browser, labelled a
simulation, until Ctrl-C. No keys, agent or model are needed, and nothing leaves your
machine.

To use it on your own repository (Node 22 or later):

```sh
npm install --save-dev clara-ipm
npx clara init           # makes .clara/ and asks what it needs
npx clara add "Send sign-in links" --points 3
npx clara serve          # the web board on 127.0.0.1
```

The package is `clara-ipm`, short for Clara Intelligent Project Management. It installs one
program under two names, `clara` and `clara-ipm`, so `clara serve` and `clara-ipm serve` do the
same thing; type whichever you like. Before Clara is installed, run it as `npx clara-ipm …`:
on npm, `clara` is another package's name, so `npx clara` only finds Clara once it is
installed.

Then, day to day (put `npx` in front of each while Clara is installed in the project):

```sh
clara trust                   # once: lets Clara run the checks it found, such as npm test
clara serve                   # the board on 127.0.0.1: Home, Sprint, Brain and the rest
clara start APP-1             # a Claude Code chat on APP-1 in its own worktree
clara start APP-1 --headless  # or let it run to the end without you
clara work                    # or start every ready ticket
clara review                  # what's waiting for you
clara approve APP-1           # lands it: merges into main, or opens a pull request
clara request-changes APP-1 "what to fix"
```

Or leave it to your coding agent. Run `npx clara-ipm setup claude` once (or codex, cursor and
the others below), then tell it to use Clara. It makes the board, writes down the idea, plans
the tickets and works them, and `clara serve --open` shows you the board as it moves. Approving
finished work is the one step it leaves to you.

To run it from a clone instead:

```sh
git clone https://github.com/sherwinvishesh/clara.git && cd clara
npm ci && npm run build
node dist/cli.js demo
```

In another repository, `node <path to Clara>/dist/cli.js init` and `serve` work the same way.

## The loop

**1. Plan.** Write the idea, and `clara plan` has an agent propose epics, stories with
acceptance criteria, sizes and dependencies. Nothing lands until you apply it.

![The backlog](https://sherwinvishesh.github.io/clara/docs/screenshots/backlog-1440-light.png)

**2. Work each ticket in a chat.** `clara start 12 --model sonnet --effort high`, or Start in
terminal on the ticket's page, opens Claude Code on that ticket in a git worktree of its own,
with what the board has on it as the first message. It pushes the branch, opens the pull
request and hands the ticket in; merging the pull request approves it. `--agent codex` opens the
chat on Codex instead, and Gemini CLI, Cursor, Copilot and Antigravity work too. The board shows
every chat live. `clara work` also runs ready tickets with nobody typing, in waves that respect
dependencies and your limits.

![The board](https://sherwinvishesh.github.io/clara/docs/screenshots/board-1440-light.png)

**3. Answer what they ask.** An agent that is stuck blocks its ticket with a question. It shows
up under "Needs you", in `clara`, in the browser and in `clara inbox`.

![What needs you](https://sherwinvishesh.github.io/clara/docs/screenshots/needs-1440-light.png)

**4. Review.** A finished ticket arrives with its summary, its acceptance criteria, the result
of the board's checks and the diff. Approve it as a pull request or a local merge, send it
back, or reject it.

![A ticket](https://sherwinvishesh.github.io/clara/docs/screenshots/ticket-1440-light.png)

**5. See where you are.** Home shows the project on one page: the brief, how its work flows,
what waits for you, the sprint or what is up next, each epic's progress, this week against the
last, the brain's most linked notes and the latest activity. Behind it are the sprint with its
burndown, insights with a forecast, and the activity log, which can replay the board as it
stood at any moment.

![A project's home](https://sherwinvishesh.github.io/clara/docs/screenshots/home-1440-light.png)

## A second brain for the project

A chat forgets everything when it ends; the brain is how the project remembers. Every Markdown
file in `.clara` is a note, and Clara links them into one graph together with every ticket,
sprint, person, agent and label on the board, the repository's own documents and each file of
code a note names. Tickets that touch the same file meet, decisions link to the work they
settled, and you can see at a glance where the project's knowledge lives and where it is thin.

<picture>
  <source srcset="docs/screenshots/brain-1440-dark.png" media="(prefers-color-scheme: dark)">
  <img src="https://sherwinvishesh.github.io/clara/docs/screenshots/brain-1440-light.png" alt="The Brain page on Clara's own board: 398 notes as one graph of tickets, people, tags, the repository's documents and the code they name, with the file tree beside it">
</picture>

- **It remembers by itself.** Handing a ticket in writes a note in `conversations/`: what the
  chat did, the files, the checks, the questions and their answers, and the review notes,
  linked to the ticket, its epic and the people. Starting a sprint writes its planning note in
  `meetings/` and closing it a retro; applying a plan writes a note in `phases/` for each
  sprint; `clara standup --save` writes the day in `daily/`. The next chat on related work
  starts with those notes in its first message. `brain.remember: false` turns it off.
- **Meetings go in too.** `clara meeting "Sprint 2 planning" --type planning --with ana,raj
  --from notes.md` files a meeting linked to the people and tickets it names, and a chat can
  file the notes you paste into it.
- **It is a wiki the agents keep.** After Andrej Karpathy's LLM wiki: `index.md` lists every
  page with a line on each and `log.md` records what changed and when. A chat reads the index
  first. When it settles something, it writes the page, links it with `[[wikilinks]]` and runs
  `clara brain index`.
- **Your documents and code are sources, read and never written.** `README.md`, `CHANGELOG.md`
  and `docs/**/*.md` come in under `@repo/` unless `brain.sources` says otherwise, and code
  under `@code/`. Paths are checked, and nothing outside the repository is read.
- **`clara brain lint` keeps it honest.** It finds links to pages not written, pages nothing
  links to, tickets in no epic, labels with no page, decisions no ticket names, documents
  nothing links to and an index that is out of date. The skill runs it at the end of a sprint.
- **It reads like Obsidian.** Notes are sized by their links and named as you zoom; hovering
  one lights its neighbours. Filters, display options and forces are one click away. Open a
  note to read it, edit its Markdown with a preview, see what links to it and walk its local
  graph.
- **Agents and people share it.** Agents use the `clara_brain` MCP tool to search, read,
  write, lint and index; people use `clara brain` and the Brain page.

![A note open on the Brain page, with its fields, its text and its local graph](https://sherwinvishesh.github.io/clara/docs/screenshots/brain-note-1440-light.png)

## How it compares

Facts read from each project's own README and GitHub on 2026-11-25 and 2026-11-30. Sources and
the exact wording are in [`docs/VERIFIED.md`](https://sherwinvishesh.github.io/clara/docs/VERIFIED.html#other-tools-read-2026-11-30). If one of
them is out of date, an issue saying so is welcome.

| | Clara | Backlog.md | Vibe Kanban | Multica |
|---|---|---|---|---|
| Where the board lives | **Markdown files in your repository** | Markdown files in your repository | Its own app, local or on its cloud | PostgreSQL, on its cloud or your servers |
| What you run | **A command; the web board on demand** | A command, with a terminal and web board | `npx vibe-kanban` | A server, a web app and a database, plus a daemon on each machine that runs agents |
| Starts and supervises agents | **Yes, in git worktrees, with review before merge** | Not described in its README | Yes, in workspaces | Yes, through its daemon |
| A second brain | **One linked graph of notes, tickets, sprints, people, your docs and the code they name, with `[[links]]`, backlinks, lint, and Open in Obsidian** | Documents and decisions, found by search; a map of the code is a separate tool, Groma.md | Not described in its README | Docs attached to a project as context, and skills as playbooks |
| Memory written for you | **Each chat's summary at hand-in, with its questions, answers and review notes; sprint planning and retro notes; the day's standup; meetings** | The plan, notes and final summary the agent writes into a task | Not described in its README | The run and its decisions stay on the issue |
| A new chat starts with | **The ticket, what it builds on and the notes that bear on it, in one pack, inside a budget** | The task it is told to work on, with its plan | Not described in its README | The project's repos and docs |
| Checks before review | **Your checks run on the commit handed in; a failure goes back to the agent with its output, then to a person** | A Definition of Done checklist; tests run by the person | Not described in its README | Not described in its README |
| MCP for agents | **Yes, 19 tools** | Yes | Yes | Not described in its README |
| Sprints | **Yes, with burndown and forecast** | Milestones | Not described in its README | No, by its own README |
| Insights | **Cycle and lead time, time waiting for a person, tokens per ticket and per model, forecast** | Statistics in its web UI | Not described in its README | Cost per run, per agent and per issue |
| Imports from | **Jira, Linear, GitHub issues, Trello, Beads, Backlog.md and Vibe Kanban** | Not described in its README | Not described in its README | Not described in its README |
| Accounts and telemetry | **None** | None | Not described in its README | An account for its cloud; a self-hosted server sends an anonymous daily snapshot unless turned off |
| Static export for Pages | **Yes** | Yes | Not described in its README | Not described in its README |
| Licence | **Apache-2.0** | MIT | Apache-2.0 | Apache-2.0 with added conditions on hosting and branding |

Vibe Kanban's README says it is sunsetting. Jira and Linear are hosted services: the board
lives on their servers, not in your repository, neither starts coding agents on your machine,
and their documents live there too, not beside the code.

## How it works

```mermaid
flowchart LR
  subgraph repo["Your repository"]
    board[".clara/<br/>tickets, sprints, notes,<br/>config, activity log"]
    code["Your code"]
  end
  you["You"] -- "command line" --> lib
  you -- "browser" --> serve["127.0.0.1 only<br/>clara serve"] --> lib
  agent["Coding agent<br/>(Claude Code, Codex, ...)"] -- "MCP" --> mcp["clara mcp"] --> lib
  lib["Clara library<br/>one set of operations,<br/>one set of rules"] --> board
  work["clara work"] -- "starts, in a git worktree" --> agent
  agent -- "commits" --> code
  ci["GitHub Action"] -- "validate, sync, routines" --> board
```

Every way in, the command line, the web board, MCP, REST and the TypeScript library, calls
the same operations, which apply the same rules and write the same files. Each change is one
line in an append-only activity log, so `git merge` keeps both sides, and `clara doctor`
repairs what a merge leaves behind, such as one ticket number used on two branches.

## What Clara can and cannot do on your machine

- **It reads and writes inside your repository**, under `.clara/`, and its own cache under
  `CLARA_HOME` (`~/.clara-pm` by default). Paths from the board are checked, and links out of
  the repository are refused.
- **It runs nothing from a repository until you trust it.** The board's checks, setup commands
  and custom agents run only after a person says yes in a terminal; a changed command asks
  again. An agent cannot grant trust.
- **Agents run with their own controls.** Clara starts Claude Code with a guarded permission
  profile by default, in a worktree of its own, and refuses the profile with no limits. A
  Claude Code chat may not merge, force-push or push to your base branch. Each other agent runs
  under its own sandbox or approval prompts, and is told the same rules.
- **The web board listens on 127.0.0.1 only**, with a fresh key each start, and shows ticket
  text as text: no scripts, no raw HTML, images only from your board.
- **It sends nothing unless you set it up.** No telemetry. The network is used only for what
  you configure: git when you sync, webhooks you trust, `gh` when you approve work as a pull
  request, and GitHub when you use the hosted board. The agents you start use the network as
  they do on their own.
- **It does not push for you** unless you ask (`clara sync --push`, or approving as a pull
  request).

[`docs/SECURITY-MODEL.md`](https://sherwinvishesh.github.io/clara/docs/SECURITY-MODEL.html) has the full model and the tests behind it.

## Set up your agent

```sh
npx clara-ipm setup claude # or codex, cursor, gemini, antigravity, opencode, copilot
```

This writes Clara's MCP server into the agent's settings, Clara's skill where it reads skills,
and a short block about the board into `CLAUDE.md`, `AGENTS.md` or `GEMINI.md`. Running it
again changes nothing; `--dry-run` shows what it would write.

| Agent | State |
|---|---|
| Claude Code | Done. The server it writes was started and connected by Claude Code 2.1.327, and a real headless run claimed, fixed and handed in a ticket with Claude Code 2.1.332; there is also a Claude Code plugin with `/clara:plan`, `/clara:next`, `/clara:standup` and `/clara:review` |
| Codex, Cursor, Gemini CLI, Antigravity, OpenCode, Copilot CLI | Set up the same way, from each tool's documentation |
| Anything else with a command line | A custom agent in the board's config, trusted like the checks |

`clara agents` shows which agent programs are installed, signed in, and ready to start.

## Use it as a library

Everything the command line does is in the package, `clara-ipm` (Clara Intelligent Project
Management), as a typed library, with no UI and no argument parsing. Every change goes through the same operation the command line, the web
board and MCP use, so the rules, the activity log and the commit happen the same way.

```ts
import { join } from 'node:path';
import { execute, projectInit, systemEnv, ticketCreate, ticketList } from 'clara-ipm';
import { diskStorage } from 'clara-ipm/node';

const session = { storage: diskStorage(join(process.cwd(), '.clara')), env: systemEnv() };

await execute(projectInit, session, 'sherwin', { key: 'APP', name: 'My app' });
const { value } = await execute(ticketCreate, session, 'sherwin', {
  title: 'Send sign-in links',
  points: 3,
});
console.log(value.ticket.id); // APP-1

const { value: found } = await execute(ticketList, session, 'sherwin', {
  query: 'status:todo points>=3',
});
console.log(found.tickets.map((ticket) => ticket.title)); // [ 'Send sign-in links' ]
```

| Import | What it holds |
| --- | --- |
| `clara-ipm` | The model, the file format, the operations and `execute`, the query language, the doctor, insights and `memoryStorage`. It runs anywhere JavaScript runs |
| `clara-ipm/node` | Adds `diskStorage`, which reads and writes a `.clara` folder with a lock and a journal |
| `clara-ipm/server` | The REST API and live updates behind `clara serve`, as a Hono app |
| `clara-ipm/schemas/*` | JSON Schemas for the board's files, such as `ticket.schema.json` and `config.schema.json` |

The third argument to `execute` is who is acting, as it will appear in the activity log.
Queries are written in Clara's query language, [`docs/QUERY.md`](https://sherwinvishesh.github.io/clara/docs/QUERY.html). The public
API is a semver contract: a test holds it to a list of every name it exports.

## Hosting

Clara needs no server. When a team wants one shared board in the browser:

- **The hosted board**: deploy the same web board on Vercel or any host that runs a `fetch`
  handler. People sign in with GitHub, and every read and write is a GitHub API call made with
  their own token, so the repository stays the only storage. See
  [`docs/HOSTED.md`](https://sherwinvishesh.github.io/clara/docs/HOSTED.html).
- **A read-only board on GitHub Pages**: `clara export --static` writes the board, sprint,
  graph, activity and insights views as static files.
- **The GitHub Action**: checks the board on pull requests, moves a ticket to done when a
  commit that closes it lands, makes routine tickets on a schedule and posts digests.
  `clara github setup` writes the workflows. They run the published package, and have so far
  run only in tests.

## Clara's roadmap is a Clara board

Clara was built using its own board, in [`.clara/`](.clara). Its next tickets, sprints and
history are there, and [the board itself](https://sherwinvishesh.github.io/clara/board/) is on
the website, read-only. `pages.yml` publishes the landing page in `website/`, these docs as
HTML and the board under `board/`.

## Develop

```sh
npm ci                  # install
npm run build           # the CLI, the library and the web board into dist/
npm test                # the unit, integration and security suites
npm run e2e             # the browser journeys, in Chromium
npm run ci              # every gate CI runs, in order
```

| Script | What it runs |
| --- | --- |
| `npm run typecheck` | TypeScript in strict mode, no emit |
| `npm run lint` | Biome, for lint and format |
| `npm run test:coverage` | The tests with the coverage gate on the library |
| `npm run budgets` | The performance and size budgets, such as `clara list` on 1,000 tickets under 200 ms |
| `npm run docs` | Writes the generated references (commands, MCP tools, REST) and the Claude Code plugin's files |
| `npm run package` | Packs the tarball and runs the CLI from it in a clean folder |
| `npm run screenshots` | Takes the screenshots in this README |

Built with TypeScript, Preact with signals, zod, Hono and esbuild, and tested with Vitest and
Playwright.

<details>
<summary><b>Project structure</b></summary>

```
library/    the core: model, file format, rules, operations, query language, doctor,
            the conductor that runs agents, importers, insights, exports
cli/        the command line
mcp/        the MCP server: tools, resources and prompts for agents
server/     clara serve and the hosted board: REST, live updates, sign-in
web/        the web board, in Preact
action/     the GitHub Action
plugin/     the Claude Code plugin and Clara's skill
templates/  the demo project, and the GitHub workflows that setup writes
scripts/    the build, the budgets, the docs generator, the site, the demo recording
test/       unit, integration, security and browser tests, with their fixtures
docs/       the user docs, the references, the decisions and the evidence per milestone
```

</details>

`npm run ci` runs every gate in order: Biome, TypeScript, the docs check, the tests with the
coverage gate, the build, the budgets, the packed tarball's smoke test and the browser
journeys. The latest full run was 5,186 tests across 280 files, with the coverage gate on the
library, and 82 browser journeys, with axe checking every view. CI runs the tests on Linux, macOS and Windows, on Node 22, 24 and 26, and under
Bun.

## FAQ

<details>
<summary><b>Do I need to run a server?</b></summary>

No. The command line works on the files directly. `clara serve` starts a web board on
127.0.0.1 while you want it.

</details>

<details>
<summary><b>What happens when two branches change the board?</b></summary>

Each ticket is its own file, so most merges touch different files and need nothing. The
activity log is merged by git keeping both sides. When both branches changed the same ticket,
`clara doctor --fix` keeps the newer version and repairs the rest.

</details>

<details>
<summary><b>Can I use Clara without any agents?</b></summary>

Yes. It is a full board for people: tickets, sprints, releases, a web board, insights and
GitHub sync. Agents are optional.

</details>

<details>
<summary><b>What does it cost?</b></summary>

Clara is free and open source. Agent runs are billed by the agent's vendor, on your account,
and the board limits what each run and each day may spend.

</details>

<details>
<summary><b>Can I edit the ticket files by hand?</b></summary>

Yes. They are Markdown with front matter. Clara keeps keys it does not know and writes files
the same way every time, so hand edits survive.

</details>

More in [`docs/FAQ.md`](https://sherwinvishesh.github.io/clara/docs/FAQ.html).

## More

- [Getting started](https://sherwinvishesh.github.io/clara/docs/GETTING-STARTED.html), [concepts](https://sherwinvishesh.github.io/clara/docs/CONCEPTS.html) and the
  [FAQ](https://sherwinvishesh.github.io/clara/docs/FAQ.html)
- Reference: [commands](https://sherwinvishesh.github.io/clara/docs/CLI.html), [MCP tools](https://sherwinvishesh.github.io/clara/docs/MCP.html), [REST](https://sherwinvishesh.github.io/clara/docs/REST.html),
  [the file format](https://sherwinvishesh.github.io/clara/docs/FORMAT.html), [queries](https://sherwinvishesh.github.io/clara/docs/QUERY.html)
- How it was built: [the brief](https://sherwinvishesh.github.io/clara/docs/SPEC.html), [decisions](https://sherwinvishesh.github.io/clara/docs/DECISIONS.html),
  [status](https://sherwinvishesh.github.io/clara/docs/STATUS.html), [evidence per milestone](docs/EVIDENCE/)
- [Contributing](CONTRIBUTING.md), the [security policy](SECURITY.md) and the
  [code of conduct](CODE_OF_CONDUCT.md)

## Licence

Licensed under [Apache-2.0](LICENSE); see also [NOTICE](NOTICE). The published package
bundles third-party software, each under its own licence, listed in
`dist/THIRD-PARTY-LICENSES.txt`.

<div align="center">
<br>

Made by **[Sherwin Vishesh Jathanna](https://github.com/sherwinvishesh)**

Copyright © 2026 Sherwin Vishesh Jathanna

</div>
