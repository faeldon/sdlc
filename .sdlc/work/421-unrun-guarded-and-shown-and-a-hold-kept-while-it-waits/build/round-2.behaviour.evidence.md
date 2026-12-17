# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bc30f4b1-252a-4fe1-b4d1-2e9889e9010d
Task: review

### Call 1

Command:
    echo $SDLC_CPUS; git status --short; git log --oneline -6; ls .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits -R
Exit: 1
Output:
     M scripts/factory_records.py
     M tests/test_holding.py
     M tests/test_modules.py
     M tests/test_unrun.py
    ?? .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits/
    e2058c41 Close 419-a-reviewer-that-could-not-run-is-asked-again
    55c53086 A reviewer that couldn't run is asked again, never a dead stop
    80d5ce87 Close 410-say-one-thing-about-each-small-reading
    889628c1 A missing serves: line, the tracker's refusal and a command written message-first each read one way
    73f081ee Close 416-train-tests-build-each-setup-once
    0d43c04c The train tests build each setup once
    ls: -R: No such file or directory
    .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits:
    build
    decisions.md
    intent.md
    notes.md
    plan.md
    reviews
    runs

### Call 2

Command:
    d=.sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits; cat $d/intent.md $d/decisions.md; ls $d/build $d/runs $d/reviews/*; cat $d/checks.md 2>/dev/null; cat $d/notes.md
Exit: 0
Output:
    arbiter.sessions
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-ui.sessions
    reviewer-ux.sessions
    step.md
    # Notes

    - [ ] The `tell` tests in `tests/test_factory_edits.py` (378, 412) fail when the suite runs inside
      a factory agent's session, which has `SDLC_FACTORY_AGENT_SESSION` set, so `tell` refuses. They
      pass with it unset. A conftest fixture that unsets it for the tests would let a builder run them
      as they are.
    - [x] `UNRUN_FORGED` says "remove it, then rerun", which doesn't fit a note that is missing. Done
      in round 2: a note the ledger once vouched for, edited or gone, is `UNRUN_CHANGED`, which says to
      restore the copy `runs/edited.md` names, or ship by hand.

### Call 3

Command:
    grep -n "UNRUN_FORGED\|def unrun_replies\|def _note_unrun\|def ever_vouched" plugins/factory/scripts/factory.py scripts/factory_records.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2475:UNRUN_FORGED = f"{UNRUN.as_posix()} isn't a record the script wrote: remove it, then rerun"
    plugins/factory/scripts/factory.py:2510:def unrun_replies(root: Path, folder: Path) -> tuple[dict[str, str], str | None]:
    plugins/factory/scripts/factory.py:2515:    vouched for a version, whose way out is restoring it, else `UNRUN_FORGED`, whose way out is
    plugins/factory/scripts/factory.py:2527:    return read_unrun(text), UNRUN_CHANGED if ever else UNRUN_FORGED
    plugins/factory/scripts/factory.py:2530:def _note_unrun(root: Path, folder: Path, target: Path, why: str | None) -> None:
    plugins/factory/scripts/factory.py:2708:    (`unrun`, 419), each left out of its round, an unvouched note a problem (`UNRUN_FORGED`,
    plugins/factory/scripts/factory.py:4725:def ever_vouched(root: Path, folder: Path, record: str) -> bool:
    scripts/factory_records.py:186:UNRUN_FORGED = f"{UNRUN.as_posix()} isn't a record the script wrote: remove it, then rerun"
    scripts/factory_records.py:763:def ever_vouched_in(ledger: Path, change: str, record: str) -> bool:
    scripts/factory_records.py:787:    `ledger` once vouched for that is now edited or gone, `UNRUN_FORGED` for one it never did.
    scripts/factory_records.py:802:        problems.append(UNRUN_CHANGED if ever else UNRUN_FORGED)

### Call 4

Command:
    sed -n 2460,2575p plugins/factory/scripts/factory.py; sed -n 4670,4860p plugins/factory/scripts/factory.py; sed -n 175,200p scripts/factory_records.py; sed -n 735,900p scripts/factory_records.py; cat .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits/build/round-2.gate.md; git diff AGENTS.md plugins/factory/README.md; grep -n "def test_" tests/test_unrun.py
Exit: 0
Output:
    # Why every reply stops when the ledger once vouched for `UNRUN` and it is now edited or gone
    # (421): removing it can't clear that, so the way out is the version the script wrote, kept as the
    # copy `runs/edited.md` names when a session changed it, or the landing by hand.
    UNRUN_CHANGED = (
        f"{UNRUN.as_posix()} was changed or removed after the script wrote it: restore the version "
        f"the script wrote (the {UNRUN.as_posix()}.<session>.before copy runs/edited.md names), then "
        "rerun; with no copy, ship it by hand"
    )
    # The words an unrun reply's problem holds, its mend's cause marker (`MEND_MARKERS`) and the sign
    # a mend or reask reads to tell it the `unrun` part (`unrun_told()`).
    UNRUN_MARK = "its commands were refused for the machine's room, so its verdict isn't read"


    def unrun_problem(rel: str, why: str) -> str:
        """The problem a reply `runs/unrun` lists is (419 R8): its path, why, and `UNRUN_MARK`."""
        return f"{rel}: {why}: {UNRUN_MARK}"


    ...
    </persisted-output>

### Call 5

Command:
    git diff plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py plugins/factory/skills/build/SKILL.md scripts/board.py scripts/board.html; grep -n "waits\|unspent" tests/test_holding.py | tail -30; grep -n "unrun\|UNRUN" tests/test_modules.py
Exit: 0
Output:
    1342:    assert _waits(capsys, tree)["hold"]["run"] != run
    1359:    run = _waits(capsys, tree)["hold"]["run"]
    1366:    state = _waits(capsys, tree)["released"]
    1377:    start = _waits(capsys, tree)
    1395:def test_the_build_skill_waits_out_a_hold_in_the_open() -> None:
    1409:    # 421: the replies whose sessions couldn't run, shown as unrun on the board.
    1410:    "UNRUN", "UNRUN_FORGED", "UNRUN_CHANGED", "read_unrun", "ever_vouched_in",
    1690:def test_read_unrun_is_the_factorys(text) -> None:
    1691:    """421: the module's reader of `runs/unrun`, which the board's rounds read, is `factory.py`'s,
    1693:    records = _load("factory_records_unrun_pin", RECORDS_PY)
    1694:    factory = _load("factory_unrun_pin_theirs", FACTORY_PY)
    1695:    assert records.read_unrun(text) == factory.read_unrun(text)
    1696:    shared = {"UNRUN", "UNRUN_FORGED", "UNRUN_CHANGED"}
    1712:        json.dumps({"change": "009-other", "record": "runs/unrun", "sha256": "a"}),
    1714:        json.dumps({"change": folder.name, "record": "runs/unrun", "from": "x", "sha256": "a"}),
    1715:        json.dumps({"change": folder.name, "record": "runs/unrun", "sha256": "a"}),
    1719:        theirs = factory.ever_vouched(tmp_path, folder, "runs/unrun")
    1720:        assert records.ever_vouched_in(ledger, folder.name, "runs/unrun") == theirs, n
    1723:    assert not records.ever_vouched_in(ledger, folder.name, "runs/unrun")
    1724:    assert not factory.ever_vouched(tmp_path, folder, "runs/unrun")

### Call 6

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_unrun.py
Exit: 0
Output:
    ...........................                                              [100%]
    27 passed in 5.00s

### Call 7

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_holding.py -k "waits or waiting or spen or release or skill"
Exit: 0
Output:
    ........................                                                 [100%]
    24 passed, 55 deselected in 10.94s

### Call 8

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_modules.py -k "unrun or vouch or records"
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed, 135 deselected in 1.65s

### Call 9

Command:
    grep -n "def _ledger_dir" -A 12 scripts/sdlc.py
Exit: 0
Output:
    4133:def _ledger_dir(root: Path) -> Path | None:
    4134-    """The git common dir, where the factory's records ledger lives; None outside a repo."""
    4135-    return git_common_dir(root)
    4136-
    4137-
    4138-def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    4139-    """Append the factory's records ledger line for `text`, about to be written to the hand
    4140-    gate's `path` in change `folder`, under the ledger's lock, as `factory.py`'s `_vouch()` does
    4141-    (pinned by `tests/test_records_ledger.py`): the factory reads a green hand gate only while the
    4142-    ledger vouches for it. Raises OSError when it can't, so no record is written unvouched."""
    4143-    where = _ledger_dir(root)
    4144-    if where is None:
    4145-        raise OSError("no git common dir to keep the records ledger in")

