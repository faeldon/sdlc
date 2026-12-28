DECISION: READY

## Why
All 15 requirements are built, and the reviewers' round 1 verdicts are all PASS. Each requirement has a test, or a `checks.md` section, that the builder showed going red when its code was broken. The gate record is `GATE: PASS` for `./check.sh --round --remote`. Reviewers also ran the three test files (245 passed). Every doubtful case falls back to today's `--round`, and `gate.yml`, `pyproject.toml` and `uv.lock` are unchanged. The real map build and the real remote round need the coverage package and runner minutes. The spec puts them under Verification as the person's, so they don't stand in for a test the repo could run.

## Open items
- None. Each round 1 NIT is `minor` or `recorded`. Those are code F1 (the `shares` zero-seconds fallback), test F3, docs F4 (rewrap `check.sh:17`) and docs F5. Security F2 is `recorded` too.

## Decisions to confirm
- SETTLED: D1: R11's "kept tests' seconds" was weighed as today's weight times the kept share. The split balances only in one unit, and the map's seconds are local while the kept times are the runner's, or bytes. It changes only how files are balanced across shards, never which tests run. `test_split_weighs_the_kept_tests_and_keeps_the_browser_pin` covers it, and the reviewers found no gap.
- SETTLED: D2: crediting a test that listed a directory with the files directly in it only keeps more tests, never fewer. That is the safe side of R9, which already flags `whole`. The spec's own reasoning, that a deletion changes a listing and a deleted path is one the map knows, answers it.
- SETTLED: D3: R9's `test_lazy` goes `whole` without the filter on the import system's listings, as the builder showed in its R9 break run. Ignoring only `<frozen importlib…>` listings is what R9 needs for the flag to mean something. A test's own listings still count.

## What the person should see at the landing
- SHOWN: `tests/remote_gate.py: carry_impact()` leaves a planted untracked `tests/remote_gate_impact.json` in the scratch commit when it finds no usable map or a step fails (security F2, recorded as a nit, Medium by the reviewer's own words) — on the runner such a file would narrow a round with no local check. `--full` and landings never carry it. The reviewer's fix is to force-remove the path from the temp index and gitignore it.
- SHOWN: D1 weighs a file by share × today's weight, where R11's wording says the map's kept seconds — this is a departure from the spec's wording, settled above.
- SHOWN: `--rest` stays the complement of the `TRIGGERS` leave-out alone, so under a map the tests the map cut are run by neither. Setting `land_rest` in this repo fails the gate (R13).

## A check only the person runs
- PERSON: after 2 days with no rebuild, run the same local round and check it deselects only what `TRIGGERS` does — this shows the age limit taking effect (spec Verification).

## For the person at ship
- Look first at `tests/impact_gate.py` (the reader), `tests/conftest.py`'s `--round` branch and R6's exit-5 rule, and `tests/remote_gate.py`'s `carry_impact()`, `carried()` and `split()`. The sensitive paths touched are `check.sh` and `tests/remote_gate.py`.
- The spec's *Contracts touched* names no published interface for the person to approve, only the narrowed 484 `--round`/`--rest` pair. The person approved it in the spec, on condition that no landing stands on a round.
- Nothing under `scripts/`, `plugins/`, `defaults/`, `guide/` or `templates/` changed.

- IMPACT: none — this changes this repo's own test gate only, and nothing a host or a holder of the previous release receives.

There is no `notes.md`, so no undone items.
