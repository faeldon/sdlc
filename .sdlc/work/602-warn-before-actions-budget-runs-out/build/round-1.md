# 602: the budget warning is built and the full check is green

R1–R17 are built; nothing is committed. The full check through `factory.py check 602` passed, and nothing has been edited since. I reran every command cited below on its own, unpiped, and each exited 0. The forecast already warns on this clone: the full check's first output line was the real warning, and `budget` says the mirror's Actions budget runs out in about 1.3 days. So the gates may start falling back here from about Dec 27 unless the budget is raised.

## Slices

1. **The forecast (R1–R3):** in `tests/remote_gate.py`, `figures()` works out the numbers and `forecast()` gives the warning or None. Neither reads anything outside its arguments. The two warning lines are fixed words, checked by `WARN_SHAPE`.
2. **Billed minutes (R4):** `billed_minutes()` and `Gate.log_billed()`. `poll()` logs each finished run's minutes before acting on its verdict, so a 75 is logged too. Rows older than 40 days are dropped when the file is rewritten.
3. **The billing read (R5–R8):** `budget_of()`, `usage_of()`, `parse_billing()`, `read_billing()`, and `billing()` with its once-a-day cache. `budget_warning()` turns any error into None.
4. **`run` and `budget` (R9, R10):** `run()` prints the warning first in every mode. `main()` now takes `budget [--fresh]`.
5. **The factory (R11–R13):** `REMOTE_WARN_RE`, `remote_warning()` and `_keep_remote_warning()`. `_held_run()` keeps the note or clears it, and returns `warning`. `gate`'s JSON gets `remote_warning`, and `check` prints the stderr line.
6. **`status` (R14):** `run_records.REMOTE_WARNING`, `WARNING_CUT` and `read_remote_warning()`. `machine_use()` returns `remote_warning`, and status prints the `⚠` line with the warning's age.
7. **Spike names (R17):** a new `_spike_names(seed)`, now used by all seven readers the spec lists. R16 already held at the base, so nothing was edited for it.
8. **Docs (R15):** `REFERENCE.md`, the factory README (the remote paragraph and the *reads and writes* list), `CONTRIBUTING.md`, the `remote_gate.py` docstring and `cmd_gate`'s docstring. `checks.md` holds `## The budget warning is documented`, and it passes.

## Proving each test can fail

For each requirement I broke the code with an Edit, ran its test by name and saw it fail on an assertion, then put the code back and saw it pass:

- **R1:** dropped the "runs out after the reset" check. The `lasts past the reset` case went red.
- **R2:** made the rate take `min` instead of `max`. `test_forecast_figures` went red (rate 10, expected 12).
- **R3:** added words to the spent line. `test_the_warning_is_fixed_words_and_figures` went red on `WARN_SHAPE`.
- **R4:** logged minutes only after the 75 check, so a 75 logged nothing. `test_a_finished_run_logs_its_billed_minutes[fallback]` went red. I also removed the `except` in `log_billed`, and `test_logging_minutes_never_changes_a_gate` went red: the exit became 75 instead of 1.
- **R5:** made the cache never go stale. `test_a_fresh_billing_cache_makes_no_call[stale]` went red.
- **R6:** added `--method GET` to the read. `test_the_billing_read_never_writes` went red.
- **R7:** removed the `try` in `budget_warning`. The `forecast raises` case went red with a 75 instead of a 1.
- **R8:** compared `product` without `.lower()`. My first fixture still passed because the item I'd changed affected no figure. I moved the mixed-case item to the newest day, and then the `product case` case went red.
- **R9:** printed the warning after `attempt()`. `test_run_prints_the_warning_first_on_every_exit` went red.
- **R10:** made `main` ignore `--fresh`. `test_budget_prints_the_figures_and_fresh_rereads` went red ("warn: no" not in the output).
- **R11:** skipped `_keep_remote_warning`. It first failed on a `TypeError`, so I added `assert kept is not None`, and it then failed on that assertion.
- **R12:** added a `Warned: yes` record line. `test_a_remote_warning_never_changes_a_gate` went red on the lines above the tail.
- **R13:** silenced the `check` stderr line. `test_gate_and_check_say_the_remote_warning` went red (count 0, expected 1).
- **R14:** left the warning out of the condition that shows `■ Machine`. It first failed on a `ValueError` from `index`, so I added an assertion, and it then failed on it. Separately, I let control characters through `read_remote_warning`, and the `low\x1b[31m` case went red.
- **R15** is proved by the `checks.md` check, not a suite test.
- **R16** is the existing `test_a_spike_row_why_is_fixed_words_and_the_exit`, which passes; no code changed.
- **R17:** made `_spike_drop_branch` read `state["branch"]` again. `test_a_spike_names_its_branch_and_worktree_from_its_id` went red: `--end` exited 1.

## Other changes and notes

- `test_remote_gate.py`'s stand-in `gh` now answers the two billing paths and can sleep. The `world` fixture writes a fresh failed-read cache, so every gate test written before 602 makes no billing call, as before.
- `test_modules.py` now also requires the README's *reads and writes* list to name `REMOTE_WARNING`.
- The first full check went red on `test_no_test_takes_a_fixture_it_never_uses`: one of my tests took `capsys` and never used it. I dropped it, and the rerun was green.
- **Test runs:** the two remote-gate and spike files, 163 passed; the warning tests, 17 passed; the contract files, 702 passed.
- **plan.md:** a "Settled while building" list was added: the two defaults below, the captured reply shape (its `date` is a timestamp, so days are grouped by the first ten characters), and the `world` cache. `notes.md` is not written.
- **Lists the docs restate:** no doc lists `remote_gate.py`'s subcommands, `gate`'s JSON keys or `machine_use()`'s keys. The only places naming those commands are `CONTRIBUTING.md`'s, which now include the budget paragraph.

- FINDING: Verification step 1 (capturing a real reply before the build) hadn't been done, so the builder did it on this clone: two read-only `gh api` GETs, whose token has `admin:org`. Only the reply's shape went into the fixtures, with every name replaced and every figure made up, and the capture was deleted. The real replies differ from the docs' examples in one way that matters: `date` is a timestamp, and one day can hold several items.
- FINDING: the forecast already warns on this clone. `remote_gate.py budget` says the Actions budget runs out in about 1.3 days, before the month resets, so the remote gates may fall back here from around Dec 27 unless it is raised.
- DECISION: [default: spec] A spent budget with nothing burning still warns, with a raise of at least $1. Going ahead with that unless told otherwise.
  - OPTION: spent wins — the warning stays up all the time gates fall back; the amount is a floor, not a forecast
  - OPTION: a rate of 0 wins — matches R1's list literally; the warning disappears a day after the budget is spent, while every gate still falls back
  - WHY: R1 names both cases, and they meet once a spent budget stops every run and the report's newest day reads 0
- DECISION: [default: spec] A malformed entry that the readers would count, or can't tell the product of, fails the whole read (no warning). An entry for another product is skipped, whatever its shape. Going ahead with that unless told otherwise.
  - OPTION: fail the read — a guess never under-counts spend; a GitHub shape change silences the warning until the readers are fixed
  - OPTION: skip the entry — the warning survives one odd entry; the spend it misses makes the forecast late
  - WHY: the intent says a failed read gives no warning, and a late forecast is the failure this change exists to prevent

- UNTESTABLE: none
- PERSON: Verification 2–4: after landing, run `uv run --quiet --group dev python tests/remote_gate.py budget --fresh`, run one real round gate and check `sdlc.py status`'s `⚠` line; after raising the budget, run `budget --fresh` and one gate, and the line goes. The maintainer, on the clone whose `gh` has `admin:org`.

No skip lines: the diff touches `tests/remote_gate.py`, which is a sensitive path, so every reviewer runs.

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_remote_gate.py tests/test_factory_spike.py
$ uv run --group dev pytest -q -p no:xdist tests/test_factory_gate.py tests/test_gate_queue.py -k "remote_warning"
$ uv run --group dev pytest -q -p no:xdist tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_gate_queue.py tests/test_feature_map.py
$ uv run --group dev ruff format --check .
$ uv run --group dev ruff check .
$ uv run --quiet --script scripts/sdlc.py accept 602
$ uv run --quiet --group dev python tests/remote_gate.py budget
```

The green full run was `factory.py check 602`. I ran it with its output sent to a file and an `; echo` after it, so I can't cite it here; the script records that green run as the round's gate itself.
