# Repository Agent Instructions

## Core Principles
- Keep automation simple and deterministic.
- Favor standard crates and clear error handling.
- Treat schedules as production jobs and monitor failures.

## Validation Loop
- `cargo fmt --all -- --check`
- `cargo check --tests --benches`
- `cargo clippy --all-targets --all-features -- -D warnings`
- `cargo nextest run`

## Workflow Rules
- Never bypass failing checks on `main`.
- Keep secrets only in GitHub Actions secrets.

## Bot State Branch (Git as State Store)

- The `bot-state` branch is a small append-only data store, not code: bot runs
  checkpoint `data/state.json` and per-run payloads under `data/runs/<UTC
  timestamp>/` there; commit history is the run audit log.
- Never merge `bot-state` into `main` (or vice versa), never commit code to it,
  and never rewrite its history.
- Never add branch protection to `bot-state`: required checks or review rules
  would block checkpoint pushes from GitHub Actions and break the bot.
