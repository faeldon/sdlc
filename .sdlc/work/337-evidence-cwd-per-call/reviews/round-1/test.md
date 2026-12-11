VERDICT: CHANGES

- CHANGE: tests/test_evidence_record.py: R7 and R8's "ran any of its citations (as a part, or as the rest of a `cd` home)" has no test. With `_ran_in()` cut to `return call is not None`, all three copied tests still pass, so an honest reply could be named copied. Add cases where the reask's own session ran one cited command only as a part of a chain (`<cmd> && git status`), and only bare while the reply cites it as `cd <path-to-clone> && <cmd>`. Each should repeat the replaced citations, include one command that never ran, and assert `CITED_NEVER_RAN`, not `CITED_COPIED`.
- CHANGE: tests/test_evidence_record.py: D1 lets only a call that exited non-zero keep the session at home, but no test covers a call with no exit. With `failed = call["exit"] != 0` in `_home_calls()`, the three new `cd` tests and `test_a_cd_home_after_a_trip_elsewhere` all pass, so a timed-out or background call's move would be accepted. In `test_a_failed_call_s_move_inside_the_checkout_moves_nothing`, add `_call(moving, None, why="it ran in the background")` followed by `_call(PYTEST, 0)`, and assert `CITED_NEVER_RAN`.
- CHANGE: .sdlc/work/337-evidence-cwd-per-call/checks.md: R11 has no test and no acceptance check, because the file doesn't exist. Add one section that checks each of the three files separately for `copied reply`, since the spec's single `grep` over all three exits 0 when only one file matches. Also check the README and `evidence.py` for `inside the checkout`. Join each file's lines and squeeze its spaces first (`tr '\n' ' ' < FILE | tr -s ' ' | grep -q 'copied reply'`) so a rewrap can't break it.

## Notes

**Gate.** `build/round-1.gate.md` records PASS for `./round-check.sh`, round scope. The recorded tail holds only the plugin validation output, so it shows no test count. I didn't run the gate or the suite.

**Checks I ran.** I broke the code in memory only, with no file edits, and ran the named tests in the foreground with `uv run --group dev python -c`:

| Broken version | Result |
|---|---|
| `_ran_in()` matches whole runs only | all three copied tests still pass |
| `_home_calls()` treats no exit as failed | the three new `cd` tests and the 322 test still pass |
| `_home_calls()` counts the moving call as run at home | the R1/R2 test fails, as it should |

**Coverage.**
- **R1–R3, as D1 narrowed them:** covered for worktree and main-checkout sessions and for each shape that leaves home, apart from the no-exit case above.
- **R4:** covered. Both fixtures are byte-identical to `c8015fc5`.
- **R5:** the existing evidence tests are unedited.
- **R6:** covered. Taking the digest after the overwrite would fail the "nothing cited was replaced" assertion. `land-reask` is covered through the cause assertion in `tests/test_land.py`.
- **R9 and R10:** covered. The changed expectation in `tests/test_land.py`, from `never-run` to `copied`, matches R7.

**checks.md.** There is none, so there are no checks to predict.

- NIT: tests/test_evidence_record.py:1718: the 327 test only asserts that no problem names the commands that ran, so a single "isn't one the script wrote" problem would pass it; also assert that no problem mentions `evidence record` {tests S med}
- NIT: tests/test_factory_agent.py:1963: no test fails if a non-mending run over an existing reply with `## Evidence` also gets a `Replaced:` line, because the first reply's target doesn't exist yet {tests S low}
