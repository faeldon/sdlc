---
id: 520
slug: autopilot-ranking-file-safe
tier: 1
impact: patch
stage: shipped
created: 2026-12-22
opened: 2026-12-21T22:59Z
updated: 2026-12-22
shipped: 2026-12-22
idea: 2026-12-22-1
depends_on:
serves: [O5, O6]
origin: self
---

# 520 — Autopilot's ranking file is ignored before it is written, and its ranking never pushes the bounds out of the dialog

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

513 let autopilot take seeds nobody ranked, under a ranking the supervisor drafts and the person
approves. Its landing left two gaps in how that ranking reaches the person:

- **The ranking file can show up untracked (seed 2026-12-22-1).** The autopilot skill's session
  writes `.sdlc/reports/autopilot-ranking.md` (`RANKING_FILE` in
  `plugins/factory/scripts/autopilot.py`) with its `Write` tool before the question. It is kept out
  of git only by the `.gitignore` (`*`) that `factory._reports()` writes in `.sdlc/reports/`, and
  any factory step makes that file, but `autopilot --preview` is pinned to write nothing
  (`test_autopilot_preview_writes_nothing`). In a host where no factory step has run yet, the
  folder and its `.gitignore` don't exist, so the ranking file sits untracked in the main checkout
  from the preview until `--begin` removes it, and `inbox-commit` or `setup-commit` would refuse
  the dirty checkout in between.
- **A long ranking hides the bounds (nit 2026-12-22-2, from 513's security review).** In
  `preview()` (`autopilot.py`, about line 2161) the `shown` text puts the whole ranking block,
  uncapped, after the goal and before `Bounds:` and the budgets and guards. The dialog's preview is
  cut at 40 lines, so a ranking of thirty seeds pushes the dollar cap, the hours, the debt and risk
  limits and the guards below the cut: the person approves a run whose bounds they may not have
  seen.

## Outcome

- In a repo with no `.sdlc/reports/`, the first `autopilot --preview` that reports
  `ranking.needed` (or is run with `--seeds`) leaves `.sdlc/reports/` with its `.gitignore`, so the
  ranking file the skill writes next is ignored: `git status --porcelain` in the main checkout is
  empty after the skill writes it. A preview that needs no ranking still writes nothing, and the
  pin says exactly what the preview may write.
- `shown` puts `Bounds:`, the budgets and the guards before the ranking, and the ranking block shows
  at most a fixed number of seeds, the rest as one line naming how many more and the ranking file
  that holds them all. With a ranking of 30 seeds, every bounds, budget and guard line is within
  the dialog's first 40 lines.
- What the yes approves is unchanged: the question's text, the hash `--begin` checks and the
  ranking `--begin` takes are the same for the same ranking.
- Tests show both, each first seen to fail, and `./check.sh` passes.
- **Moves O5:** autopilot leaves nothing untracked in a host's main checkout before its yes.
- **Moves O6:** the person sees the run's bounds whatever the ranking's length.

## Adds or removes

Adds one write to `--preview` (the reports folder and its ignore file, only when a ranking is
needed) and a cap on the ranking block. Removing the preview's pin outright would allow any write;
narrowing it to the one ignored folder keeps it meaningful. The alternative, having the skill write
the `.gitignore` itself, adds a second write before the WAIT in prose, where a script can do it.

## Affected

- **Area:** the factory's autopilot preview.
- **Files & components:** `plugins/factory/scripts/autopilot.py` (`preview()`, `read_ranking()` or
  where `ranking.needed` is decided), `plugins/factory/skills/autopilot/SKILL.md` if its words on
  what the preview writes change, `tests/test_autopilot.py`, the factory README's *Autopilot* and
  AGENTS.md's line on the ranking file if they say the preview writes nothing.
- **Downstream:** the person at autopilot's question; a host's main checkout.
- **Contracts:** writes before a WAIT (AGENTS.md's list names the ranking file and the `.gitignore`
  it relies on); `autopilot.py` is `[review] sensitive`; autopilot's WAIT approves what `shown`
  shows, by the hash `--begin` checks.

## Constraints

- The preview writes nothing outside `.sdlc/reports/`, and nothing there but the folder's
  `.gitignore` (the same `*` `_reports()` writes), never the ranking itself.
- The ranking `--begin` fixes and the hash it checks stay the full ranking, not the capped view.
- No other autopilot behaviour changes.

## Open questions

- How many seeds the ranking block shows before the "… more" line: enough that a typical run shows
  all of them, few enough that the bounds always fit.

## Approach

In `preview()`, when the ranking is needed or `--seeds` names any, call `factory._reports(main)`
before returning, so the folder and its `.gitignore` exist before the skill writes the ranking.
Narrow `test_autopilot_preview_writes_nothing` to "writes nothing but `.sdlc/reports/.gitignore`,
and only when a ranking is needed", and add a test that a preview with no ranking needed writes
nothing at all, and one that `git status --porcelain` is empty after a ranking file is written in a
bare repo. Move the `RANK_HEAD` block in `shown` after the budgets and guards line and before the
first-candidates part, cap it with a `- … <k> more in .sdlc/reports/autopilot-ranking.md` line, and
test that with 30 ranked seeds every `Bounds:` and budget line is within the first 40 lines of
`shown`. Update AGENTS.md's *Writes before a WAIT* line on the ranking and the README's *Autopilot*
where they say the preview writes nothing.

Nits taken in: 2026-12-22-2.
