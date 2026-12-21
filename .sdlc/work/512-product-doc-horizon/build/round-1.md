Drift couldn't get a slot this time. It ran clean after `record`, nothing under `defaults/` has changed since, and `tests/test_defaults.py`, which fails while drift reports anything, passed on the final tree.

## Report: 512-product-doc-horizon (Tier 1), round 1

The product doc now has a `## Horizon` section for long-term ideas. The retrospective reads it but never edits it, setup doesn't draft it, and no script parses it. This repo's own Horizon holds the autopilot levels 2–4 idea. The work is uncommitted.

**Plan.** I wrote `plan.md` because the Approach touches seven files. On the open question, `retro`'s JSON gets no Horizon field: the skill already reads the product doc whole, and a field would mean a script reading the section, which the constraints rule out. The build didn't depart from the plan.

**Slices built**
1. **The shipped doc and its record.** `defaults/PRODUCT.md` gets `## Horizon` after `## Bets`, with one `<…>` prompt. Running `sdlc.py record` rewrote `.sdlc/setup.json`, which now hashes the `## Horizon` block, and drift then reported nothing to refresh. `record` also moved the file's `version` from 2.0.0 to 2.1.0, the plugin's current version; it had been behind.
2. **The retrospective and setup's prose.**
   - `skills/retro/SKILL.md`: Step 1 names the Horizon. The direction pass gets one sentence: a Horizon idea that the evidence or a new goal makes due gets a seed or milestone for its first buildable piece, never the whole idea, and the idea stays put. The draft paragraph and *Out of scope* both add "bets or Horizon".
   - `skills/setup/drafts.md`: one line after *Bets* saying the Horizon gets no question and no draft.
3. **The docs.**
   - `docs/REFERENCE.md` (*The product doc*) names the Horizon in its section list, plus a paragraph on what it's for, that nothing parses it, that a doc without one is valid, and how an idea leaves it.
   - `docs/FEATURES.md`: the `product doc` line names it.
   - `.sdlc/PRODUCT.md` gets `## Horizon` with the autopilot levels 2–4 text from the retired `2026-11-21-33`, written as a paragraph with a bold lead rather than a `- ` item. The outcome reader in `doc_items()` only reads `- O<n>.` lines, so it never takes the paragraph for an outcome.

**Tests.** Every requirement here is prose or document shape, which only a deliberate revert could break, so each one is a section of `checks.md` rather than a suite test. That's six checks: the default's Horizon sits after its Bets with its prompt; the retro skill reads the Horizon and never edits it; setup drafts none; the reference and feature map name it; this repo's Horizon holds the autopilot levels; no script reads it (`! git grep -n 'Horizon' -- scripts plugins/factory/scripts`).

**Proof each check can fail.** The first `accept 512` run, before any edit, had checks 1–5 red, each failing its own grep. Check 6 passed from the start, because it guards a constraint rather than something built. Since these are `checks.md` checks, they need no separate broken run.

**Suite tests run by name.** `test_defaults.py`, `test_feature_map.py`, `test_skills.py` and `test_nothing_local.py`: 727 passed.

**Docs that list the product doc's sections.** The `bets` search found every place that lists them, and each one now names the Horizon. The match at retro line 370 ("the bets the evidence breaks") isn't a list of sections.

**Environment.** Partway through, the machine's slots stayed full, and a few commands exited 75 without running: `config`, a `sed`, and a second `drift`. None of them is cited below.

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script scripts/sdlc.py record
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_defaults.py tests/test_feature_map.py tests/test_skills.py tests/test_nothing_local.py
$ uv run --quiet --script scripts/sdlc.py accept 512
$ git grep -n -i -e "bets" -- skills docs/REFERENCE.md docs/FEATURES.md README.md guide defaults
```
