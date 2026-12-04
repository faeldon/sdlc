The change is built, and the lint and format checks now pass. The evidence was rejected because I'd cited a combined ruff command whose last run was the failing one, from before I fixed a long line. I've rerun each check on its own and the named tests after formatting; all pass. I didn't get a full-suite run: `factory.py check 254` waited over 20 minutes for the only gate slot, so I killed it, and the script's own gate on this build will be the first full run. Nothing is committed.

## What changed, in the order built

1. **Reading the ledger.** `scripts/factory_records.py` has a new reader for open lines in `decisions.md`. It lists the open defaults (with their options and why), the open blocking lines, and any problems. It skips look lines and anything already ticked. It uses copies of the factory's own parsing, pinned so they can't drift (R1, R9). A second small reader finds the defaults the landing has already confirmed, so ship can be rerun safely.
2. **Preflight and the branch file.** `preflight` has a `decisions` part. An open blocking line or an unreadable open line makes preflight exit 1, naming the line (R3). Ship's branch list now names a new file, `skills/ship/assumed.md`, whenever a default or blocking line is open, with or without a `decision.md` (R2).
3. **The question.** The script reads the ledger itself and adds a clause such as "with assumed decisions D2 and D3 confirmed as shown and D4 changed as shown". `--changed D<n>` marks one the person changed, and an id that isn't an open default is refused (R4, R5). The example sentence in `SKILL.md` carries the new clause.
4. **The preview.** It has an `Assumed decisions:` block between findings and paths. `--changed` is the one question flag allowed with `--preview`, and a bad id is refused there too (R6). A change with no ledger gets exactly the same question and preview as before (R10).
5. **The stamp.** `ship --confirmed D2,D3` ticks each named default exactly as the landing does, changing no other byte of the file. It refuses an id that is blocking or unknown. It also refuses, before writing anything, while any default or blocking line is still open, naming each by id and line number. Open look lines never cause a refusal (R7, R8). `plugins/factory/` is untouched (R11).
6. **The skill and docs.**
   - `assumed.md` has three steps: stop on an open blocking line (pointing to `/sdlc-factory:decide`), show each default with its options, and after the yes write the person's changed answers before passing `--confirmed` the rest.
   - `factory.md` no longer repeats the open-defaults rules; it keeps the approver's reasons, which it now places beside the default `assumed.md` shows.
   - `SKILL.md` points to the new file and flag.
   - `AGENTS.md` now says that core's ship ticks a run's open defaults; this is the contract change the spec asked you to approve.
   - `docs/REFERENCE.md` describes the new part and flags.

## Tests added and what they prove

- **`tests/test_preflight.py`:**
  - Reading the ledger and the empty part with no ledger (R1).
  - Three new rows in the branch-condition table, plus a check that `assumed.md` comes right after `factory.md` (R2).
  - Refusing an open blocking line or an unreadable one (R3).
  - Each default confirmed, or named as changed (R4), and a bad `--changed` id refused (R5).
  - The preview block, and `--changed` being the only flag allowed with `--preview` (R6).
  - A change with no ledger shipping as before (R10).
- **`tests/test_ship_ledger.py` (new):**
  - Refusing on an open default or blocking line, then shipping once each is answered (R7), and refusing an unreadable open line.
  - Ticking exactly as the landing does: the test reads the landing's tick from `landing.py`'s source and compares the result, and the factory's counts read the tick as confirmed (R8).
  - Refusing blocking, unknown, look and superseded ids (R8).
  - A rerun neither refuses nor ticks twice, and the command-line flag is split as `--fixed` is (R8).
  - A change with no ledger ships as before (R10).
- **`tests/test_modules.py`:** the new names are in the pinned list, plus a test that the copied option parser reads samples the same as the factory's (R9). I broke one copied regex on purpose to check the pin fails; it did. That check left a stale cache file that failed the pin once, and touching the file cleared it.
- **`tests/test_skills.py`:** a new test for the skill text (R12). Two existing tests now read the rules that moved to `assumed.md`. Ship's line budget rose from 483 to 488, for the pointers in Steps 0, 4, 5 and 6.

Each new test failed for the expected reason before its code went in. One exception: the test that `--changed` is the only flag allowed with `--preview` already passed when I wrote it, because the step before had added `--changed`.

## Runs

- The five changed or new test files, rerun after formatting: 726 passed.
- `tests/test_land.py` and `tests/test_train.py`: 292 passed, 1 skipped.
- `ruff check` on `scripts` and `tests`: clean.
- `ruff format --check` on `scripts` and `tests`: 129 files already formatted.

**`plan.md`:** written before the code. An "As built" section records where the build differs from the spec's design:
- each listed ledger item also carries its line number;
- the extra confirmed-defaults reader;
- the preview also refuses a bad `--changed`;
- where the tick runs;
- the new test file;
- the higher line budget.

**`notes.md`:** nothing added.

- UNTESTABLE: none

No decisions raised this round.

## Evidence

$ uv run --group dev pytest -q tests/test_ship_ledger.py tests/test_preflight.py tests/test_modules.py tests/test_skills.py tests/test_findings.py
$ uv run --group dev pytest -q -n 4 tests/test_land.py tests/test_train.py
$ uv run --group dev ruff check scripts tests
$ uv run --group dev ruff format --check scripts tests

I fixed all 11 failures from the round-1 gate. The three files that failed now pass, along with the change's own two test files: 293 tests, with ruff clean. I didn't run the whole suite; the gate runs it again on this build.

The failures had three causes:

- **Nine `tests/test_archive.py` tests:** their factory fixture shipped a change while D2, a default, was still open. That is exactly what the new rule R7 refuses, so the failures were the change working as specified. The helper `_ship_all` now confirms each open default, as ship's yes would, before calling `cmd_ship()`. One side effect: in `test_close_records_rework_and_the_happy_path_from_the_factorys_files` the `Sdlc-Rework` trailer's `defaults_open` is now 0 instead of 1, because any shipped change now lands with no default left open. Counting open defaults is still tested in `tests/test_metrics.py` and `tests/test_factory_decisions.py`.
- **`tests/test_registry.py`:** a command's adapter must come straight after the function it calls, and my two new helpers sat between `cmd_ship()` and `cli_ship()`. I moved `_ledger_refusal()` and `_tick_confirmed()` above `cmd_ship()`; the code itself is unchanged.
- **`tests/test_suite_shape.py`:** `test_preview_refuses_question_only_flags_but_changed` took a `monkeypatch` argument it never used. I dropped it.

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_archive.py tests/test_registry.py tests/test_suite_shape.py tests/test_ship_ledger.py tests/test_preflight.py
$ uv run --group dev ruff check scripts tests
$ uv run --group dev ruff format --check scripts tests
