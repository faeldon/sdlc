# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1a273d6f-cecc-4d24-933d-440e9e144057
Task: review

### Call 1

Command:
    F=.sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits; ls -R $F; git log --oneline -8; git status --short
Exit: 0
Output:
    e2058c41 Close 419-a-reviewer-that-could-not-run-is-asked-again
    55c53086 A reviewer that couldn't run is asked again, never a dead stop
    80d5ce87 Close 410-say-one-thing-about-each-small-reading
    889628c1 A missing serves: line, the tracker's refusal and a command written message-first each read one way
    73f081ee Close 416-train-tests-build-each-setup-once
    0d43c04c The train tests build each setup once
    e7435448 Close 415-landing-follow-ups-ignore-retry-and-behind
    f43f6039 Three landing follow-ups: the staleness signal honours the base's ignore, a retried fix keeps its note, a far-behind change is brought up to date once
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/holding.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/board.html
     M scripts/board.py
     M scripts/factory_records.py
     M tests/test_holding.py
     M tests/test_modules.py
     M tests/test_unrun.py
    ?? .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits/

### Call 2

Command:
    F=.sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits; ls $F; cat $F/decisions.md $F/notes.md $F/build/round-1.md $F/build/round-1.gate.md; git diff -- plugins scripts AGENTS.md
Exit: 0
Output:
    # Notes

    - [ ] The `tell` tests in `tests/test_factory_edits.py` (378, 412) fail when the suite runs inside
      a factory agent's session, which has `SDLC_FACTORY_AGENT_SESSION` set, so `tell` refuses. They
      pass with it unset. A conftest fixture that unsets it for the tests would let a builder run them
      as they are.
    - [ ] `UNRUN_FORGED` says "remove it, then rerun", which doesn't fit a note that is missing (421
      reads one gone after the ledger vouched for it as forged). The way back is to restore the last
      version the script wrote (the session's `runs/unrun.<session>.before` copy, or git). A wording of
      its own for the missing case could say so.
    All three gaps in 421 are fixed and their tests pass, but not across the full suite. I ran seven test files plus ruff on the changed files. Nothing is committed.

    **1. `runs/unrun` is now guarded.**
    - It is in `WATCHED`, so a builder or resolver session that edits or deletes it stops the run with a `runs/edited.md` record, the same as for `runs/unrecorded`.
    - It is in `RECORD_GLOBS`, so landing refuses a copy the script didn't write.
    - If the ledger once vouched for the file and it is now gone, it reads as `UNRUN_FORGED` (nit 2026-12-17-17). A new helper, `ever_vouched()`, checks this.
    - A later reviewer's note can't clear that stop: once the vouched file has gone, the script writes new notes unvouched.

    ...
    </persisted-output>

### Call 3

Command:
    grep -n "card_reading\|round_counts" scripts/*.py | head -20; echo ---; grep -n "reset\", \"--keep\|\"--keep\"\|def eject\|def _eject" plugins/factory/scripts/landing.py | head; echo; grep -n "runs/unrun\|UNRUN\b" plugins/factory/scripts/*.py | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2474:# Why every reply stops when `UNRUN` is there and the records ledger doesn't vouch for it (R9).
    plugins/factory/scripts/factory.py:2475:UNRUN_FORGED = f"{UNRUN.as_posix()} isn't a record the script wrote: remove it, then rerun"
    plugins/factory/scripts/factory.py:2482:    """The problem a reply `runs/unrun` lists is (419 R8): its path, why, and `UNRUN_MARK`."""
    plugins/factory/scripts/factory.py:2492:    """`UNRUN`'s text as `{reply path from the folder: why}`, a later line for a reply over an
    plugins/factory/scripts/factory.py:2503:    """The replies `UNRUN` lists, `{reply path from the folder: why}`, and `UNRUN_FORGED` when the
    plugins/factory/scripts/factory.py:2507:    path = folder / UNRUN
    plugins/factory/scripts/factory.py:2509:        return {}, UNRUN_FORGED if ever_vouched(root, folder, UNRUN.as_posix()) else None
    plugins/factory/scripts/factory.py:2518:    """`UNRUN` with the reply at `target`'s line dropped, and, when `why` is given (this run's
    plugins/factory/scripts/factory.py:2524:    path = folder / UNRUN
    plugins/factory/scripts/factory.py:2529:        fresh = not path.exists() and not ever_vouched(root, folder, UNRUN.as_posix())
    plugins/factory/scripts/factory.py:2694:    once its docs reviewer replied and never beyond `[light]`; and the replies `runs/unrun` lists
    plugins/factory/scripts/factory.py:4610:# and `runs/unrun` (`_vouch()`, 298 R3, R4, 421), in the git common dir beside the train's state
    plugins/factory/scripts/factory.py:4634:    "runs/unrun",
    plugins/factory/scripts/factory.py:4742:# whose session couldn't run its commands, for the same reason (`UNRUN`, 421).
    plugins/factory/scripts/factory.py:4743:WATCHED = ("decisions.md", "spec.md", EDITED.as_posix(), "runs/unrecorded", UNRUN.as_posix())
    plugins/factory/scripts/factory.py:8622:UNRUN_RE = re.compile(r"^\s*UNRUN:")
    plugins/factory/scripts/factory.py:8626:    """Whether a reply's first line that isn't blank opens `UNRUN:` (419 R13)."""
    plugins/factory/scripts/factory.py:8641:    refused for room (`_refused_for_room()`), or when one was and the reply opens `UNRUN:`
    plugins/factory/scripts/factory.py:9734:    # `runs/unrun` dropped, and added only when this run's session couldn't (419 R7).
    plugins/factory/scripts/run_state.py:14:`spec.md`, a stop), the vouched `runs/unrun` (a reviewer reply whose session couldn't run its

### Call 4

Command:
    git diff -- tests/test_holding.py tests/test_unrun.py
Exit: 75
Output:
    421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits: the machine's slots stayed short for 301.9s, so the command didn't run

### Call 5

Command:
    git diff -- tests/test_holding.py tests/test_unrun.py
Exit: 75
Output:
    421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 6

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -p no:cacheprovider tests/test_unrun.py tests/test_holding.py tests/test_modules.py -k "unrun or hold_still_waiting or read_unrun"
Exit: 0
Output:
    .............................                                            [100%]
    29 passed, 222 deselected in 6.48s

