# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1eee31e4-01ca-4725-a1cf-60ae283ca301
Task: review

### Call 1

Command:
    grep -n "NO_REASON\|unwrapped" AGENTS.md | head; cat .sdlc/work/246-own-files-and-readable-escalations/build/round-2.gate.md | head -20; ls .sdlc/work/246-own-files-and-readable-escalations; sed -n 1,80p .sdlc/work/246-own-files-and-readable-escalations/spec.md
Exit: 0
Output:
    8. **R8.** When a landing finds an untracked path outside the change's own files and there is no
       snapshot for the newest build round, it refuses its ship step through `_land_refused()`. The
       refusal names the paths, and nothing is staged or stamped. Two tests check this.
       `test_land_without_a_snapshot_refuses_an_untracked_path` fails if the landing goes on. A rerun
       case added to `test_land_commits_the_builds_new_file_and_leaves_a_stray` fails if the rerun
       after a failed commit (`_commit_failed()`) passes different flags.

    **Readable escalations (2026-12-04-19)**

    9. **R9.** `escalation_reasons()` reads a reason line wrapped in one pair of backticks as the same
       line unwrapped. That holds whether the whole line is wrapped (`` `- ESCALATED: look: x — y` ``)
       or only what follows its bullet (`` - `ESCALATED: look: x — y` ``). The reason's text drops
       only the wrapping backticks, and keeps any backticks inside it.
       `test_a_backticked_look_line_is_a_reason` (`tests/test_factory_decisions.py`) fails today: the
       reason list is empty, and `decisions` files no look line.
    10. **R10.** `approver_weighing()` reads a backticked `- ESCALATED:` line for a default (`D` and its
        number) in both wrapped forms, along with the `OPTION` and `WHY` lines under it.
        `test_a_backticked_escalated_default_is_weighed` fails if the default is missing from
        `escalated`.
    11. **R11.** `scripts/factory_records.py`'s `reasons()` reads both wrapped forms exactly as

### Call 2

Command:
    sed -n 358,368p AGENTS.md; uv run --group dev pytest -q tests/test_land.py -k "untracked or new_file" tests/test_factory_decisions.py -k "backticked or untracked or new_file" 2>&1 | tail -5; ls .sdlc/work/246-own-files-and-readable-escalations/checks.md
Exit: 1
Output:
    `agent` writes from the session's own stream (`session_calls()`, `build/*.evidence.md`, vouched),
    never the reply's own `exit:` lines; with no record it can trust, `read_evidence()`'s old rules
    apply (`is_read()`); a reply whose evidence fails, holding verdict or decision lines that disagree,
    none of them first (`opening()`, `preamble()`, `decision_preamble()`), a READY decision that leaves
    an open default it may not carry to the landing (`uncarried()`), an ESCALATE with no reason the
    script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read
    unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned), or a `verified.md` the
    script can't read, is the one stop a run mends, once a round for each role, a landing round counting
    as its own (`agent --task mend` or `--task land-mend`, recorded in `runs/mended`). No agent but the
    builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). Only the current
    `decision.md` is ever a run's decision: an ESCALATE sent back for another build (`restart_state()`,
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 215 deselected in 19.17s
    ls: .sdlc/work/246-own-files-and-readable-escalations/checks.md: No such file or directory

