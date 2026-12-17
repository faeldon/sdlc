---
id: 428
slug: output-checks-replace-the-user-only-guard
tier: 2
impact: major
stage: shipped
created: 2026-12-17
opened: 2026-12-17T14:32Z
updated: 2026-12-18
shipped: 2026-12-18
idea: 2026-12-17-20
depends_on:
serves: [O3, O5]
origin: self
---

# 428 — Output checks and a plain-request consent replace the user-only guard

## Problem

The user-only guard (`scripts/guard.py`, the plugin's `PreToolUse` hook in `hooks/hooks.json`,
added by 377 after issue #236) refuses a user-only skill's `sdlc.py` write steps unless the person
started that skill. It enforces a process rule by parsing shell, which it can never finish: 392
and 425 each taught it more shapes (command position, quoted heredocs) and reviews found new
bypasses each time, and a run behind a wrapper it doesn't know (`flock f bash -c "…sdlc.py new
x"`) still slips past. It changed four times in three days. In this repo's sessions it has fired
almost only on commands that merely mentioned a step, and it has never fired in a host. It adds a
process to every shell call in every session where `sdlc` is enabled.

The incident it was built for (#236) was a missing-field defect: a model ran `/sdlc:intent`'s
steps by hand and skipped proposing `serves:`, so the change reached the board's Needs you column.
Nothing in the script checks what a skill's step writes, so any path that skips a step (a model by
hand, the person by hand, a skill's own bug) leaves the same gap, and the guard only covers one of
them.

Meanwhile the factory and autopilot already treat one yes as covering many writes, and a check of
Claude Code 2.1.351 in a scratch project showed that a host's own `ask` permission rule holds even
inside a skill whose `allowed-tools` grants the same command, so Claude Code itself can ask for a
step where the plugin wants a person's word, with no code of the plugin's.

## Outcome

- Every `sdlc.py` step that publishes or commits a change's artifact (`sync`, `ship`, `close`,
  `inbox-commit`) checks it against the fields its skill requires (for an intent: `serves:` when
  the repo has a product doc, `origin:`, every section filled, no scaffold prompt left; the
  equivalent for a spec, a register entry and what ship commits) and refuses, writing nothing,
  with each missing field and the skill step that supplies it, so a model that wrote it by hand
  fixes it or hands back to the skill. A test covers each check and its refusal's words, on a
  skill's output and on a hand-written one alike.
- A plain request is consent: `guide/process.md`'s *Confirm before write* rule that a user-only
  skill's steps are never run by hand becomes that the script checks what is written, wherever it
  came from; `docs/REFERENCE.md` and `AGENTS.md` say the same.
- Close's `measure` step records which of a change's stages ran outside their skill, read from the
  session transcripts as approvals already are, as one `Sdlc-*` trailer on the `Close` commit
  (extending the metrics contract, never redefining it), and the retrospective counts hand-run
  stages and their escapes against skill-run ones.
- `scripts/guard.py`, its `PreToolUse` entry in `hooks/hooks.json`, `tests/test_guard.py` and every
  doc and test that names them are removed; the hooks test pins the one hook left.
- `/sdlc:setup` can write one Claude Code `ask` rule on `sdlc.py new`, so a public issue never opens
  unasked; whether it does by default is the open question below.
- `./check.sh` passes.
- **Moves O3:** no stop or refusal for a command that only mentions a step, and a skipped field is
  caught where it is written, on any path.
- **Moves O5:** one process fewer on every shell call in every host session.

## Affected

- **Area:** the process contract, the plugin's hooks, the script's write steps, metrics and the
  retrospective.
- **Files & components:** `scripts/guard.py` (removed), `hooks/hooks.json`, `scripts/sdlc.py`
  (`sync`, `ship`, `close`, `inbox-commit`, `vet`'s field rules, setup's rules), `scripts/metrics.py`
  (the trailer), `scripts/retro.py`, `guide/process.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`,
  `docs/CONTRIBUTING.md`, `AGENTS.md`, `tests/test_guard.py` (removed), `tests/test_skills.py`,
  `tests/test_metrics.py`, `tests/test_windows.py`, and the skills whose text names the guard.
- **Downstream:** every host session with `sdlc` enabled (the hook goes); every host's `sync`,
  `ship`, `close` and `inbox-commit` (new refusals for incomplete artifacts); a host upgrading
  whose own process doc repeats the old rule.
- **Contracts:** the metrics trailer format is extended, never redefined; `stamp_shipped` edits
  frontmatter in place; nothing public names the agent; `READ_ONLY` and `ALLOW_RULES` stay as they
  are; the factory and autopilot, which run `sdlc.py` as a subprocess, behave as today; a change
  that edits `guide/` reruns `sdlc.py record`.

## Constraints

- No check refuses a change built today by its skill: each skill's output already holds every
  field the check requires.
- A refusal never writes part of a step: each check runs before the step's first write.
- Removing the hook is a breaking change only if a host relied on it; the release note says so.

## Open questions

- ~~Does `/sdlc:setup` write the `ask` rule on `sdlc.py new` by default, offer it as a question, or
  leave it to the host's docs?~~ Resolved: setup offers it as its own question, default no (spec
  R15).
- ~~Does `ship`'s check also cover `spec.md` and `plan.md` for a Tier 2, and `findings.md`, or only
  the intent and the register entries it files?~~ Resolved: spec and plan yes, `findings.md` no,
  since ship already checks it (spec R2).
- ~~Should a hand-run stage that the check passed still show anywhere before close (the board, or
  `status`), or only in the trailer and the retrospective?~~ Resolved: only the `Sdlc-ByHand`
  trailer and the retrospective (spec R13, R14).
