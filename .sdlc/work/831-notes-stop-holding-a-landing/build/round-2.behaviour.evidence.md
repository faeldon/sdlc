# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f9a7ccf2-47fc-432a-8ffb-2b081da0160a
Task: review

### Call 1

Command:
    ls .sdlc/work/831-notes-stop-holding-a-landing .sdlc/work/831-notes-stop-holding-a-landing/build; cat .sdlc/work/831-notes-stop-holding-a-landing/build/round-2.gate.md | head -30; grep -n "_train_notes\|unseen_notes\|def _land_step" plugins/factory/scripts/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: f3d95ccf53066925270df0fd4bec00b64a7d2522
    Changed: 4407ab5b0cd3b3138928d8ca0d2fe67fdf7c2ce8cd0c9e6528f1c90be24b357a
    Build: b47b5272b8b361b3
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 494.8s, ended 2027-01-01T17:51:01Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
    plugins/factory/scripts/landing.py:3610:def _land_step(root: Path, ident: str, by: str) -> int:
    plugins/factory/scripts/train.py:1345:        out["notes"] = unseen_notes(state)
    plugins/factory/scripts/train.py:4208:def unseen_notes(state: dict) -> list[dict]:
    plugins/factory/scripts/train.py:4240:    each landing no person's yes covered (`unseen_notes()`, 831 R8), `gates_reused`, each round
    plugins/factory/scripts/train.py:4265:            "notes": unseen_notes(state),

### Call 2

Command:
    sed -n 3600,3780p plugins/factory/scripts/landing.py; grep -n "_train_notes" plugins/factory/scripts/*.py
Exit: 0
Output:
        worktree it would stop the train at its next step and at close anyway, and a file a person
        added by hand is staged first, when it counts as a tracked edit the landing's yes was shown
        (`land_unreviewed()`). With the reading unread (None), no round's path counts as made. With
        such files, no snapshot and no round's path, why too. Each why comes with its plain line for
        the board. A path the base branch ignores (`_base_ignored()`) is neither: `--leave` keeps it
        out and in the worktree, since it can never land (405). Read from `git status`, so a rerun
        after a failed commit finds the build's files already staged."""
        entries = _status_entries(root)
        if entries is None:
            return [], "git status failed in the change's worktree", STATUS_FAILED
        every = untracked_outside(entries, root, folder)
        ignored = _base_ignored(root, every)
        found = [p for p in every if p not in ignored]
        leave = [f"--leave={p}" for p in every if p in ignored]
        if not found:
            return leave, None, None
        built = factory.read_snapshot(folder, factory.build_round(folder))
        made = set().union(*owners["owned"].values(), owners["after"]) if owners else set()
        if built is None and not made:
            why = (

### Call 3

Command:
    git diff 0ac45beebe717e899eea696a9f7d4bf0cbc33283 --stat | tail -30; grep -n "notes" plugins/factory/scripts/train.py | head -60
Exit: 0
Stages: 0 0
Output:
     tests/test_train.py                    |  73 ++++++++++++++++++-
     tests/test_train_lifecycle.py          |   1 +
     tests/test_train_marshal.py            |  11 ++-
     18 files changed, 438 insertions(+), 129 deletions(-)
    1345:        out["notes"] = unseen_notes(state)
    1550:            # Its notes as its landing commit carries them, made in this train or before it, past
    1552:            mine["notes"] = commit_notes(tree, head)
    4194:def commit_notes(tree: Path, commit: str) -> dict:
    4195:    """The approver's notes landing commit `commit` carries, as `landing.land_message()` wrote them
    4208:def unseen_notes(state: dict) -> list[dict]:
    4209:    """The approver's notes of each landed change no person's yes covered (831 R8): its entry's
    4212:    met that commit (`commit_notes()`), in the train's order; a change with no notes is
    4217:        notes = mine.get("notes") or {}
    4220:        if notes.get("shown") or notes.get("unchecked"):
    4221:            found.append({"change": name, "shown": notes.get("shown") or [],
    4222:                          "unchecked": notes.get("unchecked") or []})  # fmt: skip
    4239:    `deploys`, each close's deploy as it reported it (448 R13), `notes`, the approver's notes of
    4240:    each landing no person's yes covered (`unseen_notes()`, 831 R8), `gates_reused`, each round
    4265:            "notes": unseen_notes(state),
    4270:        summary["notes"] = reading.get("notes") or []

### Call 4

Command:
    sed -n 1535,1560p plugins/factory/scripts/train.py; sed -n 4190,4230p plugins/factory/scripts/train.py; export SDLC_CPUS=2; uv run --group dev pytest -q -n 2 tests/test_train.py tests/test_land_question.py tests/test_train_lifecycle.py -k "note" 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
            mine = state["changes"][name]
            notes = mine.get("notes") or {}
            if not mine.get("landed") or (mine.get("by") or state["by"]) == "person":
                continue
            if notes.get("shown") or notes.get("unchecked"):
                found.append({"change": name, "shown": notes.get("shown") or [],
                              "unchecked": notes.get("unchecked") or []})  # fmt: skip
        return found


    def _run_end(
        main: Path, reading: dict, undos: list[dict], stopped: dict | None = None,
        released: list[dict] | None = None, deploys: list[dict] | None = None,
        gates_reused: list[dict] | None = None, marshal: list[dict] | None = None,
        released_problems: list[str] | None = None, fixes_unknown: list[dict] | None = None,
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 8.80s

