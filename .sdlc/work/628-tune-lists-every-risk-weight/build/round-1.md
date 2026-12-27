I ran each cited command again unpiped. All passed, including the full gate, which ran remotely (GitHub Actions run 52065937099). Nothing changed in the tree since the first report, and nothing is committed.

`factory.py tune` now lists every risk weight autopilot reads: all 26 landing signal kinds plus `pushed` and `stacked`, where before it listed only the 7 in `RISK_WEIGHTS`.

## Slices built

1. **One source for the risk weights.** A new `autopilot.risk_defaults()` builds the weights in a fixed order: every `landing.SIGNAL_KINDS` kind at `run_records.RISK_OTHER`, then `RISK_WEIGHTS` over them, then `RISK_FACTORS`. `autopilot_config()` now uses it in place of its inline `base_risk` and `kinds`. The accepted keys are unchanged, since every `RISK_WEIGHTS` key is already a signal kind. No default changed.
2. **`tune` reads it.** `tuning._settings()` lists the risk weights from `ap.risk_defaults()` instead of `ap.RISK_WEIGHTS`. A signal kind added to the landing now shows up in `tune` with no edit to `tuning.py`.
3. **Docs.** The `tuning.py` and `autopilot_config()` docstrings are updated. The README's `[autopilot.risk_weights]` line now says `tune` lists every kind it weighs.

## Tests
- `test_tune_lists_every_key_once`: `_expected_keys()` now builds the risk names from `autopilot.risk_defaults()`.
- `test_tune_lists_every_risk_weight_autopilot_reads` (new) checks that:
  - every signal kind and factor is listed once, and no `RETIRED_RISK` kind is;
  - each default matches both what `autopilot_config()` resolves with no table and the constants;
  - `deploy = 4` shows value 4, default `RISK_OTHER` and `set`, and `stacked = 2.5` shows its value;
  - every risk key has `guards_review` true.
- The new test first failed on its assertion: the listed set lacked `stacked`, `auto_off` and others.
- Results: `tests/test_factory_tune.py` 19 passed; the autopilot risk, config and weight tests, 4 passed.

## Prove it can fail
- **Every key listed:** with `tuning.py` reverted to `ap.RISK_WEIGHTS`, both tests went red on their assertions: index 60 differed, and the new test's set comparison failed. Put back, green.
- **Defaults unchanged:** with `**RISK_WEIGHTS` removed from `risk_defaults()`, at first only `test_a_retired_risk_weight_is_a_warning` in `tests/test_autopilot.py` failed. So I added the check against the constants to the new test, and it went red on that assertion (differing items). Put back, green.
- **Fixed order:** pinned by the exact list in `test_tune_lists_every_key_once`, which the first break turned red.
- **Retired keys stay unlisted:** pinned by the set-equality and `RETIRED_RISK` assertions in the new test, which got no separate break.
- **`guards_review` true:** already covered by R3's wildcard in `test_tune_marks_the_keys_that_can_lighten_a_review`, which passes over the wider list.

## The lists your docs restate
I searched `git grep -n "RISK_WEIGHTS\|risk_weights\|risk weight" -- README.md docs plugins/factory/README.md plugins/factory/skills`. It found only `plugins/factory/README.md` lines 1669 and 1867. I updated 1669; 1867 names no keys, so it still holds.

During the build, a failed one-off edit script emptied `tests/test_factory_tune.py`. I restored it from HEAD with `git show HEAD:… >` and applied the edit again; the diff contains only the intended changes.

No `plan.md`; nothing left in `notes.md`.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff only moves how a key list is built, with no default changed, which a test pins against the constants; tune's output grows by rows and nothing else changes
- FINDING: the remote gate warns that the gate mirror's Actions budget runs out today (2026-12-27), before the month resets on 2027-01-01; raising it by $162 would carry it there. Until then, later round gates will run on this machine instead.

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_tune.py
$ uv run --group dev pytest -q -n 4 tests/test_autopilot.py -k "risk or config or weight"
$ uv run --group dev ruff check plugins/factory/scripts/autopilot.py plugins/factory/scripts/tuning.py tests/test_factory_tune.py
$ uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py plugins/factory/scripts/tuning.py tests/test_factory_tune.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 628
```
