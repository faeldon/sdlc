---
id: 591
slug: groom-the-register
tier: 2
impact: minor
stage: shipped
created: 2026-12-26
opened: 2026-12-26T03:40Z
updated: 2026-12-26
shipped: 2026-12-26
idea: 2026-12-26-15
depends_on: [581, 584, 585, 586, 587, 588, 590]
serves: [O4, O6]
origin: self
---

# 591 — Groom the register against the code as it is now

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

A seed is written against the code as it was the day it was filed, and the register never looks at
it again. As changes land, a seed's lines and function names move, a landed change does part of it
or all of it, another seed comes to say the same thing, and its kind turns out wrong; and nothing
says which seeds should be built together. On 2026-12-26 the supervisor checked the register against
the code by hand: it retired 2026-12-26-3 and 2026-12-23-15, reworded seven seeds (commit
`2412ab47`), retagged 2026-12-24-10 as a bug, and proposed the bundles that became 586, 587 and 588.
That took a long session of reading, which no skill asks for and nothing prompts. In the person's
words, a pass to "look at the ideas and try to update them based on a lot of the changes that has
happened over the code base", useful "especially if there's been a lot of code changes and the seed
is already old", with a nudge "if grooming is needed, especially if there are many changes have
passed".

- **Moves O4:** the register is where direction is acted on; a seed that describes code that no
  longer exists ranks work that isn't there.
- **Moves O6:** the factory and autopilot open changes from seeds unseen; a stale seed becomes an
  intent built against moved code, and its first round is spent finding that out.

## Outcome

- `/sdlc:idea --groom` proposes, behind one approval, for every open seed whose code moved: keep it,
  reword it (names and lines that moved, what a landed change already did), retire it (superseded,
  stale, duplicate, by its kind's reasons), or retag it; and which seeds to build together, as the
  command `status` would name for each group (`/sdlc-factory:build <ids>` with the factory enabled,
  `/sdlc:intent <id>` otherwise). Its yes writes one `inbox-commit` of the `Update` and `Retire`
  lines, carrying an `Sdlc-Groomed:` trailer.
- `sdlc.py` gives the per-seed facts the pass reads, so it reads only the seeds that moved: each
  seed's age, the changes landed since it was filed that touched the paths or names it cites, the
  cited names that no longer exist, and a landed change that already names it.
- `/sdlc:status` prints `■ Groom due: <why>  /sdlc:idea --groom` once enough changes have landed
  since the last groom and at least one open seed cites code that changed since it was filed.
- On the issues register (558), the same pass writes through the register's backend, and the last
  groom is recorded where that backend can read it.

## Adds or removes

Adds a pass to `/sdlc:idea`, read from a side file only when `--groom` is given, so `SKILL.md`
grows by a line or two; a read-only `sdlc.py` command for the per-seed facts; a `status` nudge; a
config key with a default; and a trailer. A new skill of its own was turned down by the person: it
adds a description to every session (O7), while `/sdlc:idea` already owns every register edit and
has a batch pass behind one approval (`--themes`). Status was turned down as the pass's home: it is
read-only and token-budgeted, and never opens the register. The orienting prompt was turned down as
the nudge's home: it already relays status, and a computed fact beats prose asking the model to
notice. Nothing underneath does this today: `entries` lists seeds and `status --all` groups them by
theme, but neither reads a seed against the code.

## Affected

- **Area:** the register and its skills; `status`.
- **Files & components:** `skills/idea/SKILL.md` and a new side file beside it; `scripts/sdlc.py`
  (the facts command, `cmd_inbox_commit()`'s trailer, `status`'s nudge, `DEFAULTS`' `[register]`);
  `scripts/register_file.py` and `scripts/register_github.py`; `docs/REFERENCE.md`,
  `docs/FEATURES.md`, `docs/PROCESS.md`; `skills/status/SKILL.md`'s order of picks; tests.
- **Downstream:** every host's `/sdlc:status`, which gains a line; the register's history, which
  gains a trailer `retro` and `closed_changes()` must not misread; the factory's seed path and
  autopilot's planner, which read the groomed text.
- **Contracts:** a skill's WAIT step (a new question in `/sdlc:idea`); `inbox-commit` as the only
  writer of the register, on the base branch, never riding a change's branch; `INBOX_SUBJECTS`;
  `Sdlc-*` trailers as a contract (extend, never redefine); `READS_CONFIG`; narrow `allowed-tools`;
  the issues backend (`register_of()`); `status` never reading the register itself.

## Constraints

- The pass edits only the register, through `inbox-commit`, and never opens a change, an intent or
  code.
- It never retires or rewords an entry an open change takes (its `idea:` or `fixes:` line, or a
  `Nits taken in:` line); it names it and leaves it.
- A retirement's reason is one of its kind's (`RETIRE_REASONS`); a `[bug]` is reworded or retired
  only as `/sdlc:bug` would.
- The facts command writes nothing, and runs in `READ_ONLY`.
- Status works out `Groom due` from history alone, cheaply; it never reads seed bodies against code.
- With no groom yet, the nudge's window starts at the oldest open seed, so a new host is not told
  to groom on its first day.

## Open questions

- ~~The rule for `Groom due`?~~ Resolved: spec R8: `[register] groom_after_changes` (default 10)
  `Close` commits since the last groom, counted from the oldest open seed's day with none yet, and
  an open seed no change takes whose cited path was touched since its baseline or is gone.
- ~~Where the last groom is recorded?~~ Resolved: spec R3, R12, R14: an `Sdlc-Groomed:` trailer
  on the groom's `inbox-commit` (an empty commit when nothing changes); on the issues backend,
  `GROOM_RECORD` in the git common dir.
- ~~How a seed's cited code is found?~~ Resolved: spec R2, R4, R5: `cited_code()` reads the
  `Paths:` line, backticked paths and backticked `name()` calls, matched from each seed's baseline.
- ~~Whether the build groups are stored?~~ Resolved: spec R7, R19: shown as commands from
  `groom --group`, stored only as `After:` lines where one seed must wait.
- ~~Where `Groom due` sits in status and in its order of picks?~~ Resolved: spec R10, R20: in the
  nudge block right after `Retro due`, picked after it.
