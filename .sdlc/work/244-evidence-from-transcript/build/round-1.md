Change 244 is built and left uncommitted; `HEAD` is still `a9d3dbd`. Every requirement has a test, and the named test files pass. The one full-suite run had a single failure in my own new test (it declared fixtures it never used). I fixed it and reran that test, but I didn't rerun the whole suite; the script's gate will.

## Slices built
1. **R1, the mend names its problems.** `prompts/mend.md`'s `evidence` part now takes `${problems}`. A new `evidence_mend()` passes in only the problems for that reply's own path, for a builder mend, a behaviour mend and a behaviour land-mend.
2. **R11, one exit rule.** `EXIT_RE` and `sdlc.py`'s `EVIDENCE_EXIT_RE` are now the same pattern, `^\s*exit:\s*(-?\d+)(?:\s.*)?$`, and a test pins them equal. Ship now accepts `exit: 2 (hook refusal)` and an indented `exit: 0`.
3. **R2–R3, reading the session.** `session_calls()` sits beside `_stream()`. It reads each top-level Bash call with its real exit, or none with a reason, and drops sub-agent calls and other tools. A call ending in `; echo "exit: $?"` takes the exit it echoed. `_claude()` now returns the calls as a fifth value.
4. **R4–R6 and R10, the record.** After each builder, resolver or behaviour run, `cmd_agent()` appends a `## Run <k>` section to `build/*.evidence.md`, vouched before it is written. `RECORD_GLOBS` covers these files, so `land` refuses an edited one. If the record can't be written, the reply is still filed and the run falls back to the old rules.
5. **R7–R9, one judge.** `evidence_problems()` is now the only caller of `read_evidence()`, and all four call sites go through it. Citations match whole commands with whitespace collapsed, and the last matching run across all runs counts. A failing command a behaviour check cites is its finding, never a stop. With no record it can trust, the old parser applies exactly as before.
6. **R12, the agents cite.** `builder.md`, `resolver.md` and `reviewer-behaviour.md` now ask for one `$ <command>` line per command, exactly as run, with no `exit:` line and no copied output, and to run cited commands unpiped. The factory README, `AGENTS.md`, the build skill and `docs/REFERENCE.md` are updated to match.

## Beyond the spec
- **The resolver's edit check** would have stopped a train, because it saw the new record as a file "edited outside its conflicted files". `landing.py` now lets that record through, as it already did the report.
- **Both fake `claude` scripts used by the tests** now stream a Bash call for each command their reply cites, the way a real session would.
- **Two older tests rewritten.** One in `test_factory_depth.py` and one in `test_skills.py` pinned the "every command, reads included" and `exit: <n>` wording that R12 removes. They now check the new citation wording.
- **Three recorded mend prompts were re-recorded**, and the mend cases in `test_prompts.py` now include a behaviour problem so those prompts name one.

## Tests added
`tests/test_evidence_record.py` has 20 tests across R1–R10 and R12. It reads a new fixture, `tests/fixtures/stream-bash-calls.jsonl`, built from real transcripts on this machine with paths replaced by the factory's marks. Also added: `test_the_exit_rule_is_one_rule` in `test_modules.py` and `test_an_exit_with_a_note_is_evidence` in `test_findings.py`.

## Changes to `plan.md`
It was written first, and now also lists the resolver-check change, the fake `claude` scripts, the two rewritten prompt tests, `docs/REFERENCE.md` and the mend test cases.

## Left in `notes.md`
- [ ] The mend asks for citations without `exit:` lines, but a reply judged by the fallback (no record) still needs them, so that rare case fails its mend and stops.
- [ ] Retire `read_evidence()`, `is_read()` and the fallback once no run in flight started before 244.
- [ ] `docs/REFERENCE.md` covers only ship's evidence; the factory's evidence record is described in its README alone.

Before shipping: `plugins/factory/skills/build/SKILL.md` changed, so the skills' cases may be due (a paid run, your call).

- DECISION: [default] Test reading a result given as text blocks on the Agent call's real blocks placed under a Bash call, since no real Bash result in any kept transcript is a list. Going ahead with that unless told otherwise.
  - OPTION: the Agent call's real blocks under a Bash call — every value in the fixture is recorded; the Bash pairing is built
  - OPTION: a hand-written Bash result with list content — the case R2 names; not copied from a real transcript
  - WHY: R2 asks for fixture entries copied from real transcripts, and Claude Code has never given a Bash result as a list here
- DECISION: [default] Read a `$ ` line that the session never ran, but that one of its calls printed, as copied output rather than a citation. Going ahead with that unless told otherwise.
  - OPTION: ignore it as copied output — a reply that still pastes a `cat` of an old report doesn't stop
  - OPTION: count every `$ ` line as a citation — a stricter reading of R7; old-style replies stop on lines they copied
  - WHY: R7 says copied output in a reply is ignored
- DECISION: [default] Don't append to a record that is already there and unvouched: file the reply without a record and leave the forged file for `land` to refuse. Going ahead with that unless told otherwise.
  - OPTION: refuse to append — never vouches for edited runs; the round falls back to the old rules until `land`
  - OPTION: append and vouch the whole file — keeps the run's calls; would vouch for the forged runs too
  - WHY: no agent writes a record the script vouches for (intent's Constraints)
- DECISION: [default] Rewrite the two older prompt tests (215's in `test_factory_depth.py`, and `test_skills.py`'s) to check the citation wording, though R9 says `test_factory_depth.py`'s evidence tests pass unchanged. Going ahead with that unless told otherwise.
  - OPTION: rewrite the two prompt tests — R12 holds; the parser tests in that file are untouched
  - OPTION: keep them — R12 can't hold, since they require the `exit:` wording R12 removes
  - WHY: R12 and those two tests contradict each other; R9 is about the parser's tests
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -5; echo "exit: $?"
FAILED tests/test_evidence_record.py::test_the_evidence_mend_names_each_problem
1 failed in 0.23s
exit: 0
(red before R1, as intended; the exit is `tail`'s)

$ uv run --group dev pytest -q tests/test_modules.py::test_the_exit_rule_is_one_rule tests/test_findings.py::test_an_exit_with_a_note_is_evidence 2>&1 | tail -4
FAILED tests/test_modules.py::test_the_exit_rule_is_one_rule - AssertionError...
FAILED tests/test_findings.py::test_an_exit_with_a_note_is_evidence - Asserti...
2 failed in 15.82s
exit: 0
(red before R11)

$ uv run --group dev pytest -q tests/test_evidence_record.py 2>&1 | tail -6
FAILED tests/test_evidence_record.py::test_an_echoed_exit_is_the_command_s_own
4 failed, 1 passed in 0.17s
exit: 0
(red before `session_calls()`)

$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 244 > /tmp/ev244/check.log 2>&1; echo "exit: $?" >> /tmp/ev244/check.log
FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
1 failed, 4261 passed, 29 skipped in 283.34s (0:04:43)
exit: 1

$ uv run --group dev pytest -q tests/test_suite_shape.py tests/test_evidence_record.py 2>&1 | tail -1
22 passed in 7.15s
exit: 0

$ uv run --group dev pytest -q -m portable tests/test_evidence_record.py tests/test_modules.py tests/test_windows.py 2>&1 | tail -1
177 passed, 12 deselected in 6.26s
exit: 0

$ uv run --group dev ruff check . --output-format concise 2>&1 | grep -v warning; uv run --group dev ruff format --check . 2>&1 | tail -1
All checks passed!
351 files already formatted
exit: 0

$ claude plugin validate --strict . 2>&1 | tail -3; echo "exit: $?"
✔ Validation passed
exit: 0

$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_evidence_headings.py tests/test_factory_depth.py tests/test_modules.py tests/test_findings.py tests/test_prompts.py tests/test_skills.py tests/test_suite_shape.py tests/test_nothing_local.py 2>&1 | tail -1; echo "exit: $?"
790 passed in 24.27s
exit: 0

$ uv run --group dev pytest -q -n 4 tests/test_train.py tests/test_autopilot.py tests/test_factory_agent.py tests/test_land.py tests/test_resolve.py tests/test_records_ledger.py 2>&1 | tail -1; echo "exit: $?"
482 passed, 1 skipped in 451.99s (0:07:31)
exit: 0

$ git status --short; git log --oneline -1; echo "exit: $?"
?? tests/test_evidence_record.py
a9d3dbd File 2026-12-04-11
exit: 0
