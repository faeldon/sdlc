# Build report: 569-builder-lays-out-light-review, round 2 (rework)

I fixed the security gap the reviewers found. A change could edit its own config to drop `code` from the light reviewers and then skip `behaviour`, leaving its build rounds with no reviewer. Now every skip is refused while the change's own light panel lacks a reviewer the base branch's `[light] reviewers` holds. The full `check` ran green after the last edit, and the work is uncommitted.

## The kept changes

- **security, C1:** fixed in `panel_reading()` (`plugins/factory/scripts/factory.py`).
  - It works out which of the base branch's `[light] reviewers` are missing from the run's own panel (`before`, read from the change's config).
  - While any are missing, every skip is refused with the new fixed reason `REFUSED_UNFLOORED`, "the run's light panel lacks the base branch's floor".
  - The panel's why then reads "this run's light panel lacks the base branch's floor (code), so it runs whole".
  - In the case the reviewer described, the run now keeps `behaviour`.
  - I updated the docstring and the comment above the refusal reasons.
- **The new test:** `test_a_change_that_drops_the_base_floor_can_skip_no_reviewer` in `tests/test_factory_depth.py`. The change's own `[light] reviewers = ["behaviour"]` plus a `behaviour` skip must leave `behaviour` among the reviewers, with no skip standing and the refusal recorded.
  - Before the fix it failed on its assertion. The reviewers were `['docs']`, and `docs` was only there because the changed config file is in the diff.
- **Docs:** the factory README's *The builder lays out the panel* paragraph now says no skip counts while the change's own `factory.toml` leaves out a reviewer the base branch's list holds.
  - I left `builder.md` alone: the builder only needs to know which skips are refused, not how a change could get around the floor.
- **The code nit:** added to `notes.md` as an unticked line. Once the first real light runs have written `- SKIP REVIEW:` lines, add a few from a change folder's `build/` to `tests/test_run_records.py`.

## Broken run

- **R4 (the floor rule):** I broke the missing-reviewer list to always be empty. The new test went red on its assertion, with the reviewers back to `['docs']`. I put the line back with Edit and the test passed again.

## Tests run

- 16 of `tests/test_factory_depth.py`'s tests, chosen by keyword (the panel, skip and floor tests): 16 passed.
- `ruff check .`: all checks passed.
- `ruff format --check .`: 495 files already formatted.
- `sdlc.py accept 569`: all six checks passed.
- The full `check`: the remote gate passed, and `claude plugin validate --strict` passed on both plugins. It ran last, with no edits after it.

## plan.md and notes.md

- **plan.md:** the R4 deviation note now covers the floor refusal and the case it closes.
- **notes.md:** two unticked lines.
  - Retro reads `pipeline_counts()` twice and could read it once.
  - The real-reply cases for `skipped_reviews()`.

## Decisions

- DECISION: [default: spec] A change whose own light panel lacks a reviewer from the base branch's floor gets every skip refused, rather than having the skips work out from the base branch's panel. Going ahead unless told otherwise.
  - OPTION: refuse every skip — the run's reviewers stay the change's own list, as before this change; nothing new can be taken off it
  - OPTION: take skips off the base branch's panel — the skips still stand; a change's own list and the base's would then mix in one run
  - WHY: before this change, the change's own config already shaped its light list; refusing keeps that as it was and only stops a skip from emptying it

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py -k "panel or skip or floor or host_s_light or answered_round or resolved_conflict or full_run_never"
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ uv run --quiet --script scripts/sdlc.py accept 569
$ git grep -n "joins by its own rule\|leaves out a reviewer the base" -- docs README.md plugins/factory/README.md plugins/factory/agents
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 569
```
