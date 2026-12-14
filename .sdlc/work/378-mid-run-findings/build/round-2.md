## Builder report: round 1 rework, 378-mid-run-findings

I fixed all five kept changes and the three nits. Every new or changed test was red against the old code first. I proved that by putting the old code back for the run, then restoring the new code. The changed tests pass, ruff is clean, and both acceptance checks pass. Nothing is committed.

**Kept changes:**
- **code, `landing.py:1142` (`land_signals()`):** the `open` signal ("decisions still open or assumed…") now counts only blocking, default and look lines. An unread finding still makes the landing ask, as autopilot already holds on one, but under its own wording: `a finding no person has read: D<n>`, with a new `finding` kind in `SIGNAL_KINDS`. `test_the_landing_reads_an_unread_finding_as_no_decision` failed on the old code (the `open` signal was there), and passes now. I added a finding line to `test_every_signal_has_a_kind`, so its "every kind reached" check covers the new kind.
- **code, `landing.py:720` (`escalation_lines()`):** findings are skipped, and the docstring now says a finding is never a reason. `test_an_escalation_never_lists_a_finding_as_its_reason` builds an ESCALATE change with a look reason and an open finding. On the old code it got an extra `D2: not cleared` line; now it gets only `D1: not cleared`, before and after the finding is read.
- **test, `test_an_open_finding_stops_nothing`:** it now checks that `verdicts` lists finding D1 at both the `review` and the `approve` readings, so it fails if the finding code is switched off.
- **test, `tests/test_machine.py` (R4):** `test_a_held_command_keeps_the_agent_session_marker` runs a held command through `command-run` with `AGENT_SESSION_ENV` set, has it write the variable to a file, and checks the file says `1`. With `**session_marker()` removed from `cmd_command_run()`, the file was empty.
- **docs, `docs/REFERENCE.md:915`:** the board's Needs you list now includes an open finding at `build` or `test` (`read finding D<n>`). A READY change with one sits in Needs you rather than Ready until the person ticks it. I checked `column()`: any need sends a card to `needs-you`.

**Nits:**
- **`cmd_tell` output:** it now prints the `words` it wrote. The build skill tells the supervisor to show the person those exact words, after a direction and after a finding's answer.
- **`autonomy_counts`:** `test_autonomy_counts_read_each_ledger_answer_by_its_mark` now adds an open and a read finding to its ledger. With the skip removed, the read finding was counted as a seen look and the test failed.
- **`tell --to D2`:** `test_tell_ticks_an_open_finding_and_refuses_any_other_line` now checks that `person_chain()` is true from the ledger before to the ledger after, and that the reported `words` are exact.

**Test runs:**
- The seven new or changed tests, run by name: 7 passed.
- The skill, docs, landing, hand-gate and module test files: 1,053 passed.
- A larger run over 11 files (decisions, loop, autopilot, machine, retro and others) also passed, 2,456 tests. It finished in the background after the shell's 900-second limit, so it isn't cited below, and the named run above covers what changed.
- I didn't do a full-suite run for this rework.

**plan.md:** `landing.py` is now under Files to change, and the Tests section lists the new tests under R4 and R7.

**notes.md:** unchanged; its two follow-ups still stand.

The two `[default]` decisions and the three `PERSON` steps from round 1 still stand, and I raised no new decisions this round.

- UNTESTABLE: none

## Evidence

$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && uv run --group dev pytest -q -p no:xdist tests/test_factory_decisions.py::test_the_landing_reads_an_unread_finding_as_no_decision tests/test_factory_decisions.py::test_an_escalation_never_lists_a_finding_as_its_reason tests/test_factory_decisions.py::test_tell_ticks_an_open_finding_and_refuses_any_other_line tests/test_factory_loop.py::test_an_open_finding_stops_nothing tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_machine.py::test_a_held_command_keeps_the_agent_session_marker tests/test_retro.py::test_autonomy_counts_read_each_ledger_answer_by_its_mark
$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_factory_docs.py tests/test_land.py tests/test_hand_gate.py tests/test_modules.py
$ cd <path-to-clone>/.claude/worktrees/378-mid-run-findings && python3 -c "import re,subprocess,sys; s=open('.sdlc/work/378-mid-run-findings/checks.md').read(); rs=[subprocess.run(['sh','-c',b]).returncode for b in re.findall(r'\`\`\`sh\n(.*?)\`\`\`', s, re.S)]; print(rs); sys.exit(any(rs) or len(rs) != 2)"
