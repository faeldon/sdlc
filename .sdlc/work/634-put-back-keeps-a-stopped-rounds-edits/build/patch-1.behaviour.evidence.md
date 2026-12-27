# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9c7d0fe2-9c4d-4ed4-ac33-93f697834c86
Task: patch-review

### Call 1

Command:
    W=.sdlc/work/634-put-back-keeps-a-stopped-rounds-edits && cat $W/build/patch-1.md | head -60; ls $W $W/build; git diff 5b6eb73d1f09f031bfa1766727790be78b78d717 --stat; git diff 5b6eb73d1f09f031bfa1766727790be78b78d717 -- plugins tests | head -300
Exit: 0
Stages: 0 0
Output:
    +    readings = drive_train(
    +        factory, root, capsys, builder=_renaming_halfway, until=lambda r: r["next"] == "eject"
    +    )
    +    assert readings[-1]["change"] == bb.name, readings[-1]
    +    pre = _pre_of(root, bb.name)
    +    code, out = _run(capsys, factory.train.cmd_train, root, eject=bb.name)
    +    assert (code, out["state"]) == (0, "ejected"), out
    +    kept = out["undo"].split()[-1]
    +    assert "bb.txt" in _git(bb, "ls-tree", "--name-only", kept).splitlines(), "never committed"
    +    assert _git(bb, "show", "HEAD:bb.txt") == _git(bb, "show", f"{pre}:bb.txt")
    +    assert not (bb / "bb.txt").exists(), "the rename's deletion kept in the worktree"
    +    assert (bb / "moved.txt").read_text(encoding="utf-8") == "bb\n"
    +    status = sorted(_git(bb, "status", "--porcelain", "--untracked-files=all").splitlines())
    +    assert [s.strip() for s in status] == ["?? moved.txt", "D bb.txt"], status
    +    assert out["edits"]["paths"] == ["bb.txt", "moved.txt"], out
    +
    +
     def _fixing_then_more(tree: Path, folder: Path, k: int, reading: dict) -> str:
         """Round 1 adds a line to the change's own file and leaves what the gate refuses."""
         (tree / "bb.txt").write_text("bb\nfixed\n", encoding="utf-8")

### Call 2

Command:
    W=.sdlc/work/634-put-back-keeps-a-stopped-rounds-edits && cat $W/build/patch-1.gate.md | head -20; cat $W/checks.md; cat $W/decision.md | head -40; SDLC_CPUS=1 uv run --group dev pytest -q -n 1 tests/test_train.py -k "renamed_path or put_back or left_edits" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
      - RISK: low: a stray delete outside the worktree in an odd symlink case, or a traceback where a refusal is expected.

    **What the person should see at the landing**
    - SHOWN: `TRAIN_GIT_BOUND` goes from 546 to 547 for the one added `git status` in the put-back — the budget bump is deliberate.
    - SHOWN: the left edits are held in an unreferenced tree, so `git gc` can prune it after about two weeks. It is needed only if a put-back dies between its clear and its re-apply.

    **For the person at ship**
    - Look first at `train._put_back()` in plugins/factory/scripts/train.py: the order is check, record `put_back_from`, amend, clear, reset, carry, re-apply.
    - Then look at `landing._amend_record(leave=…)`.
    - The change touches no published interface the person hasn't approved. It adds an `edits` field to `train --eject` and `--stop` output, which the spec's R8 names.

    - IMPACT: patch — a train now keeps a stopped round's edits uncommitted where it used to refuse the put-back. No config, command or format changed.

    - UNDONE: R6's refusal names `train --eject <NNN>` as the way on, and `--stop` reports the same words (as the spec asks), though a stopped train has no change left to eject: after a `--stop` the way on is to keep or discard the edits and re
    - UNDONE: A left path whose staged content differs from its worktree content is carried as the worktree has it (`worktree_tree()` reads the worktree); the staged version is left only as an unreferenced blob. Only a put-back whose git step r
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 55.73s

### Call 3

Command:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF "the refusal names each path for you to keep or discard"; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF "A running or stopped round's edits, and anything else uncommitted outside the change's folder, come back uncommitted on that commit, never committed"; grep -cF 'a change whose round left edits is never put back' tests/test_train.py; grep -rn "_status_entries(" plugins | grep -v "def "
Exit: 0
Stages: 0 0
Output:
    1
    1
    0
    plugins/factory/scripts/landing.py:3183:    entries = _status_entries(root)
    plugins/factory/scripts/landing.py:3304:    """The paths `entries` (`_status_entries()`) name as uncommitted in worktree `root`, but an
    plugins/factory/scripts/landing.py:3329:    entries = _status_entries(root, olds=bool(leave))
    plugins/factory/scripts/landing.py:3460:        entries = _status_entries(root)
    plugins/factory/scripts/landing.py:4077:    """Every untracked path in `_status_entries()`'s `entries` for checkout `root` outside folder
    plugins/factory/scripts/train.py:146:    `_status_entries()` listing `--continue` reads (298 R12):
    plugins/factory/scripts/train.py:184:    `entries` (`_status_entries()`, read once by `--continue`), named as the file with a
    plugins/factory/scripts/train.py:293:    its `HEAD`, its `_status_entries()`, `git diff --binary HEAD` and the contents of each
    plugins/factory/scripts/train.py:301:    entries = factory.landing._status_entries(tree)
    plugins/factory/scripts/train.py:496:    entries = factory.landing._status_entries(tree, olds=True)
    plugins/factory/scripts/train.py:4138:    worktree's `_status_entries()`, each read once, before anything is staged), then, in a train
    plugins/factory/scripts/train.py:4256:    entries = factory.landing._status_entries(root)
    plugins/factory/scripts/factory.py:6227:    entries = landing._status_entries(root)

