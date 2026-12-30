The gate is green, and the change is built and left uncommitted.

**The fix.** A default the person answered the other way no longer counts as built just because a `- BUILT: D<n>` line names it, since that line may only say the default was built. It now counts as built only when the record shows a builder had the answer:
- a vouched directed or answered record names it (as before);
- a done patch round whose ask record was sent it says `- BUILT:` for it (the rule 693 already uses for an overturned call);
- or a restart record names it and a round from that restart on says `- BUILT:` for it.

This holds whoever raised the default, the builder included. Kept defaults, blocking answers, looks answered `fix:` and overturned calls follow today's rules.

## Slices

1. **The factory's rule.** `unbuilt_answers()` now uses a new `changed_default()` to decide which lines need that proof.
2. **The restart record.** `cmd_restart()` adds an `ANSWER: D<n>` line for each changed default decided by then, and the record is now vouched before it is written. A new `restart_answers()` reads only vouched records, and `read_restarts()` returns their `answers`. A record without the new lines still reads, and clears nothing.
3. **The same edit in core.** `run_records.unbuilt()` carries the same rule, with a new `_restart_answers()`, and the parity test covers the new cases.
4. **Docs.** The factory README's *The patch round* says the rule, and its list of a run's files names the new `ANSWER:` lines.

## Tests

New in `tests/test_factory_decisions.py`:
- `test_a_changed_default_waits_for_a_build_sent_its_answer`: the bug itself. D2 is built in round 2 and then answered `no`; D1 is a builder's own default built in its own round after its raise. A kept default and a blocking answer still read as built.
- `test_a_changed_default_is_built_only_by_a_patch_round_sent_it`
- `test_a_changed_default_sent_in_the_loop_is_built`: today's directed-record path. It passed before the change too, as intended.
- `test_a_restart_records_the_changed_answers_it_starts_from`: what the record holds and that it is vouched. A `BUILT` line before the restart round doesn't count; one in it does; an answer given after the restart waits.
- `test_a_restart_record_that_vouches_no_answer_builds_none[written-before-760, edited-by-hand]`

New in `tests/test_modules.py`: `test_core_reads_a_changed_default_as_the_factory_does`, which runs every case above through both copies, with the ledger and without one.

Every new test except the directed-record one failed before the code. Two existing tests changed where the rule itself changes:
- **The R28 test** (and its line in the parity test): D6, a builder's default answered `by name`, is now listed as unbuilt. The Approach names this case.
- **The board fixture's `_patched()`** used a patch ask that named no answer to stand for "every ticked answer is built". Its ask now names each answer its report builds, which keeps what the fixture means.

## Each requirement broken on purpose

- **Step 1:** breaking the `changed_default(d)` guard turned `test_a_changed_default_waits_for_a_build_sent_its_answer` and both `vouches_no_answer` cases red on their assertions. Dropping the `in sent` check turned `test_a_changed_default_is_built_only_by_a_patch_round_sent_it` red.
- **Step 2:** writing no `ANSWER:` lines turned `test_a_restart_records_the_changed_answers_it_starts_from` red on the record's text. Dropping the "the record names it" check turned it red on `[] == ['D3']`; loosening `>= r` to `>= 0` turned it red on `[] == ['D1']`. Skipping the vouch check turned `vouches_no_answer[edited-by-hand]` red.
- **Step 3:** guarded by the unchanged tests: the R1 fixture, the kept and blocking lines in the new fixture, and the 693 tests, all green.
- **Step 4:** disabling the default branch in `run_records.unbuilt()` turned the new parity test red. Dropping its "the record names it" check turned it red on D3.

Each piece was put back with Edit and its test rerun green.

## Checks along the way
- `uv run --group dev pytest -q tests/test_factory_decisions.py -n 4`: 241 passed (after the R28 update).
- `uv run --group dev pytest -q -n 1 tests/test_board.py`: 697 passed, 87 skipped.
- A wider run of seven files showed errors in `tests/test_train_lifecycle.py` that are not from this change: `cmd_train` refuses `--by auto` while `SDLC_FACTORY_AGENT_SESSION` is set in my session. The gate's run had no such failure.

## Left in `notes.md`
`built_after_raise()` and its copy now matter only for blocking lines, so their `(supersedes D<n>)` parsing can no longer change an outcome. Removing it is a separate cleanup.

- UNTESTABLE: none

## Evidence

The first `factory.py check 760` was red on one test, `test_every_portable_test_names_its_encoding[test_modules.py]`: line 3931 of my parity test wrote a file with no encoding (2672 passed, 1 failed). I added `encoding="utf-8", newline="\n"`; `ruff format --check tests/test_modules.py` said already formatted, and that test plus the parity test passed (156 passed). The second `factory.py check 760`, after the last code edit, ended with `claude plugin validate --strict`'s "✔ Validation passed", the last step of `./check.sh`. `ruff format` and `ruff check` on the five touched Python files: unchanged, all checks passed. A search of `README.md`, `docs/`, the factory README, its skills and `run_records.py` for restart-record and `WORDS: R` mentions found only the two README places, both updated.
