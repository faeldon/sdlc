---
id: 335
slug: change-folder-paths-ignored
tier: 2
impact: patch
stage: shipped
created: 2026-12-11
opened: 2026-12-11T06:39Z
updated: 2026-12-11
shipped: 2026-12-11
idea: 2026-12-11-4
depends_on: []
serves: [O2, O6]
origin: host
fixes: [2026-12-11-4]
---

# 335 — A host ignore rule can't silently drop part of a change's folder

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Bug 2026-12-11-4, found on a Windows host on 1.14.1. That host's `.gitignore` held a bare `runs/`,
meant for a folder of its own, which also matches every change's `.sdlc/work/NNN-slug/runs/`. Ship
and the factory's landing stage the change folder through git, git skips ignored paths without a
word, and nothing in the plugin notices: the landed commit carried `build/`, `reviews/`,
`decision.md` and the rest, but no `runs/` at all, so no `*.sessions`, `costs.jsonl` or `step.md`.

At close, `measure` reads the factory's agent roles from the change's `runs/<role>.sessions` on its
branch (`closing._agent_sessions()`, `factory_records.session_roles()`), found none, wrote no
`Sdlc-Role:` or `Sdlc-Calls:` trailers, and counted the agents' transcripts as the person's own:
the builder's `factory.py check` showed up under `Sdlc-Tool:`. Everything that later reads a landed
change's `runs/` from history (the retrospective's costs and roles, the factory's per-change
records) gets nothing for that host, and the loss can't be repaired once the worktree is gone.

The plugin already guards the folder itself: `work_ignored()` (`scripts/sdlc.py`) asks
`git check-ignore` about `.sdlc/work/`, `new` refuses when it is ignored, and `config` and `vet`
report it. It never asks about the paths inside a change folder, so a rule that matches only a
part of one (`runs/`, `build/`, `*.jsonl`, `*.md`) gets through.

## Outcome

- Before a change is opened (`new`), and whenever `config`, `vet` or `status` report the repo's
  setup, a rule that would ignore any path a change folder holds (its `runs/`, `build/`, `reviews/`
  and its artifact files, by the names the plugin writes) is named: the rule, its file and line, as
  `git check-ignore -v` gives them, and the path it catches, so the host can fix it in one edit.
- `new` refuses on such a rule as it refuses on an ignored `.sdlc/work/` today, saying the same
  kind of thing, before any number, branch or issue is made.
- Ship (`sdlc.py ship`) and the factory's landing commit (`land`) refuse to stage a change folder
  that holds an ignored file, naming each one and the rule that ignores it, rather than commit the
  folder without it; nothing is committed and nothing is lost on a refusal.
- A test builds a repo whose `.gitignore` holds `runs/`, and shows `new`, `ship` and the landing's
  commit each refusing with the rule named, and a repo without the rule behaving as today.
- This repo, and every host whose rules match nothing inside `.sdlc/work/`, behaves exactly as
  today.
- **Moves O2:** no host loses a change's records to an ignore rule it never meant for them.
- **Moves O6:** a factory change's own figures (roles, calls, cost) reach history on every host,
  so its record of autonomy can be trusted there.

## Affected

- **Area:** how the plugin checks and stages a change's folder
- **Files & components:** `scripts/sdlc.py` (`work_ignored()`, `ignored_message()`, `cmd_new()`,
  `cmd_ship()`, `config`, `vet`, the setup report), `plugins/factory/scripts/landing.py` (the
  landing's commit through `sdlc.py ship`), `docs/REFERENCE.md` (*`.sdlc/work/` and worktrees*),
  `tests/`
- **Downstream:** every host's `new`, ship and factory landing; `status`'s setup nudge
- **Contracts:** "`.sdlc/work/` is committed, one folder per branch"; "Every path to the folder…
  is built from `work_rel()`"; `git_env()` on every git call (333); the scripts run on Windows;
  `readiness`'s `complete` errs towards false; `landing.py` is `[review] sensitive`

## Constraints

- No host file is edited by the plugin: it names the rule; the host fixes it.
- No new git write, no `git add -f`, and nothing staged that the host's rules exclude.
- A repo whose rules match nothing in a change folder sees no new output, refusal or warning.

## Open questions

- ~~Which paths does the check probe?~~ Resolved: both a fixed list (core's names and
  `factory_records.RECORD_PROBES`) and, at ship, the plugin's files actually in the folder
  (spec R1, R3, R9).
- ~~Problem or setup nudge in `config`, `vet` and `status`?~~ Resolved: a problem, as
  `work.ignored` is, since `new` refuses on it (spec R5, R6).
- ~~Does the landing check before ship, or refuse through ship?~~ Resolved: through `sdlc.py
  ship`'s own refusal; `landing.py` is untouched (spec R12).
