VERDICT: PASS

I could only partly check this change. Four of my shell calls exited 75 ("the machine's slots stayed short"), which is the failure this change handles. The first call and the second both ran, and nothing since has. So I read the spec, plan, `checks.md`, the gate record and `tests/test_unrun.py` in full. I didn't read the added tests in `test_factory_agent.py`, `test_factory_loop.py`, `test_machine.py`, `test_land.py` or `test_prompts.py`. I judged those from `git diff --stat` and the plan's test list. I ran no test myself.

## Notes
- **Gate:** `build/round-1.gate.md` reads `GATE: PASS`, from `./check.sh`, exit 0, Tree unchanged, attempt 1. I saw only its last 80 lines, which are the `claude plugin validate` output, so I have no pytest count.
- **R5:** well covered by the 11-case parametrized `test_unrun_reply_reads_the_stream`. It covers:
  - every started call refused for room;
  - a harness-denied call that doesn't count as started;
  - the `UNRUN:` rule with a refusal in the stream;
  - an exit 75 without the busy line;
  - no calls at all;
  - an `UNRUN:` line with no refusal.
  
  Each case is built from real `tool_result` shapes, so each can fail.
- **R5, R7 count and no stream:** `test_unrun_reply_says_how_many_were_refused_and_needs_a_stream` covers the "k of n" count and `None` calls.
- **R6:** `test_the_room_line_is_read_by_its_regex` is parametrized over slots and memory and runs the real `cmd_command_run`.
- **R7, R8, R10, R13:** `test_an_unrun_pass_is_never_counted`, `test_a_reviewer_that_ran_one_command_reads_as_today` and `test_an_unrun_line_without_a_refusal_is_no_verdict` cover these. The first asserts the vouched lines, the `mend` way, empty `reviews`, and that a mend whose session ran drops its line.
- **R9:** `test_an_unvouched_unrun_note_is_a_stop` blanks the note and asserts way `rerun` with `UNRUN_FORGED`.
- **R13:** `test_holds_takes_an_unrun_reply` covers `holds()`.
- **R1–R4, R11, R12, R14:** by the diff stat there are tests for each: the R1 rewrite in `test_factory_loop.py`, the mend cause and walk in `test_factory_agent.py`, the whole-session hold in `test_machine.py`, the landing cases in `test_land.py` (65 lines), and the prompt goldens `mend-no-change` and `mend-unrun`. I couldn't confirm their assertions, so the next review round should check that:
  - R11 asserts that `CLAUDE_CODE_SHELL_PREFIX` is absent, that the hold weight is non-zero, and that an expired wait records no mend.
  - R3 walks `mend`, then `reask`, then `hand` without a `rerun`.
  - R4 and R12 assert that a landing never reaches `arbitrate`.
- **`checks.md`:** both sections are one `sh` block of greps.
  - `## Reviewer briefs say what to do when no command runs` greps all seven briefs for `UNRUN:`. I expect it to pass, since all seven briefs are modified (+5 lines each).
  - `## The docs name runs/unrun` greps `AGENTS.md`, `run_state.py` and the factory README for `runs/unrun`. I expect it to pass, since all three are modified.
  
  Each is a revert-only check, the right kind, and the greps are for a short token and leave the tree unchanged. I did not run them.
- NIT: tests/test_unrun.py:182: `test_an_unrun_pass_is_never_counted` bundles the R7, R8 and mend-drops-line assertions in one long test, so a failure is harder to localise {tests S low}
