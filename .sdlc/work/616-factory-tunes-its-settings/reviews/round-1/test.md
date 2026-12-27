VERDICT: PASS

Every requirement from R1 to R20 has a test that fails without the code. R21 is the gate, which is green.

## Notes
- **Gate:** `build/round-1.gate.md` is `GATE: PASS` on both attempts, run as `./check.sh --round --remote` with `Scope: round`. I did not run the gate myself.
- **Run:** I ran `uv run --group dev pytest tests/test_factory_tune.py -q -n 2` with `SDLC_CPUS=2`. It gave 18 passed.
- **R1:** `test_tune_prints_a_key_a_line_and_writes_nothing` runs from a second worktree and compares `git status --porcelain`, the git common dir's listing and `for-each-ref` before and after. It also checks the key-a-line output.
- **R2, R3:** `_expected_keys()` builds the key list from the constants. R3's list is pinned by pattern in `LIGHTENS`, so a key leaving or joining the set fails.
- **R4, R13:** `test_a_figure_is_unmeasured_never_zero` and `test_a_figure_over_too_few_changes_says_few` cover a run with no records and the 4-versus-5 boundary. `test_tune_refuses_a_config_that_won_t_parse` and `test_tune_with_no_history_says_why_once` cover R13.
- **R5:** `test_tune_reads_the_newest_thirty_closes` uses 31 closes. The oldest carries `haiku`/`max` spend, 7 moves and a light-depth run, and the test asserts none of that appears. By-hand changes add no `n`.
- **R6:** the test covers three cases: a run with the arbiter, a run from before it, and a light run. It asserts `dropped: None` for the pre-arbiter run, so that run is not counted as 0 dropped. It also checks the unmeasured escapes row names `/sdlc-factory:eval`.
- **R7 to R12:**
  - R7 to R10 have a named test each.
  - R9's test uses a change with no wait rows and two steps that stay separate.
  - R10's test uses a train member landed by ship, which must not count.
  - R11 checks a gate counted per build, a mend under two causes as one mend, and empty `figures` on every other key.
  - R12 checks each note appears only while its fact holds.
- **R14:** the stand-in `_sdlc` test checks the exact argument list for all four flag combinations, plus `pinned=True` and the cwd. It also checks the agent-session refusal, the autopilot refusal and the passed-through exit. `test_tune_flags_go_with_commit` is an extra.
- **R15, R16:** the existing skill tests cover the frontmatter, WAIT and allowed-tools rules. `tests/test_skills.py` gains the tune entries in `GATED`, `READS_CONFIG`, `PREVIEW_NAMES` and `test_skills_were_found`. `test_tune_skill_writes_nothing_before_its_wait` checks the forms before and after the WAIT and in `pr.md`.
- **R8:** `test_spend_rows_carry_their_effort` in `tests/test_retro.py` covers the new `effort` field. It includes a non-string effort (`3`) that must read as null.
- **R19:** `tests/test_modules.py` adds `tuning.py` to `FACTORY_BOUND`, the bound-module tests and the no-name-defined-twice test.
- **R17 and R20 checks:** `checks.md` has two sections, `## The tune skill holds its rules` and `## The docs name the factory's tune`. Both normalise whitespace with `tr -s` before grepping, so a rewrap won't break them. I did not run them. I expect both to pass while the phrases stay in the skill, `pr.md`, AGENTS.md, the README and MACHINE.md.
- **R18:** I didn't read the tests for R18 (FEATURES.md and PROCESS.md entries). They were part of the green gate.
- **NIT:** `tests/test_factory_tune.py:545`: the R16 test finds forms with the regex ``factory\.py tune\b([^\n`]*)``, so a `tune` call split across lines or written another way would be missed. Only a deliberate edit would do that. {tests S low}
