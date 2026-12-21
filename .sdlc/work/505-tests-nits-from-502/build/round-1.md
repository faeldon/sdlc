I built all five nits as tests and the gate hasn't run yet. No production code changed: every edit I made under `scripts/` and `plugins/` to prove a test can fail has been put back, and `git status` shows only test files and the change folder modified. One of the nits rested on a wrong premise (the "unlisted" half, slice 4).

## Slices

1. **The driver's reask branch.** The new test is `test_a_landing_reask_with_no_mend_writes_a_vouched_reply` in `tests/test_train.py`. Change 2's behaviour reply has no evidence record, and its landing mend is already marked spent in `runs/mended`. So the round goes straight to `reask`, and the driver's own reask branch runs with no `mend` or `reask` callback.
   - My first try passed without the fix: the stand-in had recorded the bad reply, and that leftover record also vouched for the reask's reply. I removed that recording.
   - It then failed for the right reason: the reask ran, 002 was ejected, and only `001-aa` landed.
   - I added `_recorded(reply)` to the branch in `tests/train_driver.py`, and it passed.
2. **Driver steps read from the source.** `test_the_train_driver_takes_every_step_a_reading_names` now reads `drive_train`'s `nxt == "<step>"` and `nxt in (…)` branches with `inspect.getsource` and checks `TRAIN_STEPS` against them. I deleted `DRIVER_STEPS` and its import; nothing else used it.
3. **Seed routing, both sides.** `test_start_routes_a_seed_to_its_form` now also stubs `cmd_start`. It checks that `008` reaches it with its purpose and model (`spec`, `fable`), and that a register id never does.
4. **The "unlisted" half.** I kept it rather than removing it, because it can already fail. I added `assert factory._docs_round_can(out)` so that a change to the defaults can't quietly make it vacuous.
5. **The four indicators.** Unit tests in `tests/test_indicators.py`, one per function, each at its bound:
   - `repeat_runs`: three changes within 7 days, a span one day too wide, too few changes, a skipped path, a date that doesn't parse, and the sort order. When two runs are equally long, the first is kept.
   - `rework_chains`: the `least` length, the default 2, and a loop.
   - `bullet_leads`: the lead's form, including the optional `(n)` suffix.
   - `prompt_keys`: one key per prompt line.

## Proof each test can fail

Each break was a single edit, put back afterwards, followed by a green run.
- **Reask:** without `_recorded(reply)` in the driver's reask branch, the new test failed on `landed == ['001-aa']`. That run came before the fix.
- **Driver steps:** I renamed the driver's `nxt == "checks"` branch to `"checkz"`, and the step test failed with `{'checks'}` missing.
- **Routing:** with `cli_start`'s `ENTRY_ID_RE.match` set to `if True`, the routing test failed: `started == []` where `008` was expected.
- **"Unlisted" half:** I dropped `sensitive and` from `build_preview`'s docs clause and it failed on the preview; with `build_question`'s `if sensitive:` set to `if True:` it failed on the details.
- **`repeat_runs`:** `> days` → `>= days` failed it (line 651).
- **`rework_chains`:** `> least` → `>= least` failed it (line 668).
- **`bullet_leads`:** with the `$`-anchored suffix removed from `BULLET_KEY_RE`, it failed (line 681).
- **`prompt_keys`:** counting a block once instead of once per prompt failed it (line 692).

## Runs and docs
- The five named tests, the existing reask test (`test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change`) and all of `tests/test_indicators.py`: 102 passed.
- `ruff check` and `ruff format --check` on `tests`: clean.
- No doc mentions `DRIVER_STEPS` (search below). The only other mention is the nit's own register entry.

`plan.md` is written and matches what I built, apart from the test names, which are below. I left nothing in `notes.md`.

- FINDING: the nit behind the "unlisted" half is wrong. The default `[light] rounds` (2) are below `rounds` (3), so with no sensitive list, breaking either the question's or the preview's no-sensitive-list rule already turns that half red. I kept it and pinned the premise, rather than removing a test that does catch a bug.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_train.py::test_a_landing_reask_with_no_mend_writes_a_vouched_reply tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names tests/test_train.py::test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change tests/test_factory_seed.py::test_start_routes_a_seed_to_its_form tests/test_factory_depth.py::test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full tests/test_indicators.py
$ uv run --group dev ruff check tests && uv run --group dev ruff format --check tests
$ ! git grep -n "DRIVER_STEPS" -- tests docs README.md plugins scripts AGENTS.md
```
