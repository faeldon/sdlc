VERDICT: CHANGES

- CHANGE: tests/test_land_direct_train.py: R11 has two branches with no test. Add one where a marked change's `close --check` reports no record, and assert the mark is cleared and the step goes on as a first direct close. Add one where `--check` is unreadable, and assert the mark is kept and the refusal names `/sdlc:close <NNN>`. The "no record" branch of `_direct_resume()` (`landing.py` ~4130) and its unreadable branch (~4134) could each be deleted and the suite would stay green. Only the "record found" branch is covered. A monkeypatch of `landing._close_check`, as the fold case at line 455 does, is enough.

## Notes
- The gate record `build/round-1.gate.md` is PASS (`./check.sh --round --remote`, exit 0). I ran `uv run --group dev pytest tests/test_land_direct_train.py -q -n 2` myself, and 30 passed.
- Covered with tests that can fail:
  - R1: five cases checked against close `--check`, plus the no-role-read case.
  - R2: parametrised against recorded text (`TODAY`).
  - R3–R5.
  - R6: one case per refusal.
  - R7.
  - R8, with R14 asserted in the same test.
  - R9: three cases.
  - R10.
  - R12: the lost race.
  - R13.
  - The R11 "record found" case, plus the "finished but never recorded" case.
- R15 and R16 are covered by the existing suites and the `checks.md` sections.
- I did not run `accept` or the `checks.md` blocks. Both sections grep for stable short tokens, or use `grep -z` with `[[:space:]]+` where a phrase can be rewrapped, so a rewrap won't break them. The first checks that the skill prose carries `yes, land directly`, `--by person` and `--way direct`. The second checks AGENTS.md, the README and REFERENCE.md for the direct-train wording. Each should pass against the current tree and fail on a revert of that prose.
- I did not read the R9 "deploy" case in full. It loops over `_close` calls and only asserts after the loop, so check that it still reaches the refusal it names.
