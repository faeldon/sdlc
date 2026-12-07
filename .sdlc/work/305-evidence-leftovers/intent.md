---
id: 305
slug: evidence-leftovers
tier: 1
impact: patch
stage: shipped
created: 2026-12-07
opened: 2026-12-07T13:27Z
updated: 2026-12-08
shipped: 2026-12-08
idea: [2026-12-07-32, 2026-12-07-29, 2026-12-05-6]
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-07-32, 2026-12-07-29]
---

# 305 — The evidence check accepts a cd into the session's own checkout, reads a symlinked checkout path, and drops the echoed-exit reader

## Problem

Three evidence gaps are left after 292 and 300:

- A behaviour reviewer cites `cd <path-to-clone>/.claude/worktrees/<change> && <command>`, though
  its session already ran from that worktree and so ran `<command>` alone; the check reads the whole
  chain as never run, and a mend repeats it, so the reply needs a paid reask. 301's landing review
  hit it on 2026-12-07 (2026-12-07-32).
- `_placeholders()` doesn't write the main checkout's path as `<path-to-clone>` when it is reached
  through a symlink, so a citation through the link and the record disagree (2026-12-07-29).
- `EXIT_RE` and `sdlc.py`'s behaviour-finding exit reader (`EVIDENCE_EXIT_RE`) serve only an
  echoed `exit:` line, which the factory's prompts no longer ask for; ship's behaviour brief
  (`skills/ship/behaviour.md`) still does, so both readers stay (2026-12-05-6).

## Outcome

- A cited leading `cd <dir> && ` whose `<dir>` is the session's own checkout, written as a path or
  through `<path-to-clone>`, is satisfied when the session's commands ran from that directory, and
  the rest of the chain is judged as cited; a `cd` into any other directory still has to have run.
- `_placeholders()` writes the main checkout's path as `<path-to-clone>` whether it is reached
  directly or through a symlink.
- Ship's behaviour brief no longer asks for an echoed `exit:` line, and `EXIT_RE`,
  `EVIDENCE_EXIT_RE` and the readers that only they served are gone, with their pins in
  `tests/test_modules.py` updated, unless something still reads them, in which case the build says
  what and keeps them.
- Every other evidence refusal reads as it does today, and each change has a test that fails
  without it.

## Approach

- In `plugins/factory/scripts/evidence.py`, strip a leading `cd <own checkout> && ` from a citation
  when the session's commands ran there, before matching; keep 300's one-way placeholder rule.
- Resolve symlinks in `_placeholders()` before comparing against the main checkout's path.
- Edit `skills/ship/behaviour.md`, then remove the echoed-exit readers and their pins; grep for any
  other reader first.
- **Moves O6:** a run stops only for evidence it can't trust.
