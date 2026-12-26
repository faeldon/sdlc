# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cf72c044-1ac8-4605-85ee-402afda12f5a
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/599-hold-waits-through-a-landing/.sdlc/work/599-hold-waits-through-a-landing && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150 && cat build/round-1.gate.md | head -30 && cat checks.md decisions.md 2>/dev/null
Exit: 1
Output:
    worktree branch out and asserts `waits`. The factory README's hold paragraph says a change being
    landed still holds its waiters.
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 579c66325416c268f909fa2e975a5bb075da117e
    Changed: db013f5de5681d1db659b517caf4c1a74fb75405f696de4cfa3eb96f9e90c466
    Build: 1bd02a6ad3ca4ed1
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 403.5s, ended 2026-12-26T05:19:50Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    git diff $(git merge-base HEAD main)..HEAD --stat | tail -8; git diff $(git merge-base HEAD main)..HEAD -- plugins/factory/scripts/holding.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    git status --short | head; git log --oneline -3; cat .sdlc/work/599-hold-waits-through-a-landing/build/round-1.files | head -20
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/holding.py
     M tests/test_holding.py
     M tests/test_modules.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/599-hold-waits-through-a-landing/
    3166bee0 File 2026-12-26-28, 2026-12-26-29
    96132dc0 Close 588-robustness-nits
    5aa5019a Pay down the robustness nits
    587ebb2f301cf152666720ce2df50ad43a9f093890f23a7d92f32d837e862318  plugins/factory/README.md
    e1fd4df342b5ec6f5d8248ee8d63d4a6932f83fdef6fec241b33a4ed46bd9e25  plugins/factory/scripts/holding.py
    189eb4325aa8f8de5495b83c60046241471124d3b917ddf9dd1ed254c3750a1c  tests/test_holding.py
    0d9099512778e39bda2facb3bbf0271d54486205dedf2e3519932d491e6f59cc  tests/test_modules.py
    d9adddd3a5c54a492f61cfc6f75532631b75a9fc32bb90382a3703666fde9861  tests/test_train_lifecycle.py

### Call 4

Command:
    git diff plugins/factory/scripts/holding.py plugins/factory/README.md
Exit: 0
Output:
    -    `dropped`; `self`; `unknown`, naming no open or closed change. Matched by `names_change()`."""
    +    """Each id as `(id, state, change)`: `waits` on an open change (a worktree's, mid-rebase
    +    included, not dropped) with no `Close` commit on the base branch's first-parent line, or on
    +    one the train under way still holds (`_being_landed()`), whatever its worktree shows (599);
    +    `closed` once it has one; `dropped`; `self`; `unknown`, naming no open or closed change.
    +    Matched by `names_change()`."""
         trees = _change_trees(root)
         closed = list(factory.closes(root, base)[0])
    +    landing = _being_landed(root)
         out = []
         for ident in ids:
             if me and factory.names_change(me, ident):
                 out.append((ident, "self", me))
             elif name := next((n for n in closed if factory.names_change(n, ident)), None):
                 out.append((ident, "closed", name))
    +        elif name := next((n for n in landing if factory.names_change(n, ident)), None):
    +            out.append((ident, "waits", name))
             elif live := [n for n, t in trees.items() if factory.names_change(n, ident)
                           and t["stage"] != "dropped"]:  # fmt: skip
                 out.append((ident, "waits", live[0]))

### Call 5

Command:
    grep -n "def current_branch\|def _all_checkouts\|def read_train" -A14 plugins/factory/scripts/factory.py | head -80; git diff tests/test_holding.py | head -120
Exit: 0
Output:
    +    """599: a change live in the train under way reads `waits` whatever its worktree shows (here
    +    detached, no rebase under way); once the train ejects it, it reads as its worktree does."""
    +    root, tree, folder, _ = _approved(tmp_path, capsys, "290")
    +    other = root / ".claude" / "worktrees" / "290-open-two"
    +    _git(other, "checkout", "-q", "--detach")
    +    member = {"worktree": str(other), "landed": None, "ejected": None}
    +    state = {"base": "main", "order": ["290-open-two"], "changes": {"290-open-two": member}}
    +    factory.train.write_train(root, state)
    +    said = factory.holding.dep_states(root, "main", ["290"], folder.name)
    +    assert said == [("290", "waits", "290-open-two")], said
    +    _only_waits(capsys, tree, folder, "290")
    +    member["ejected"] = "it refused"
    +    factory.train.write_train(root, state)
    +    said = factory.holding.dep_states(root, "main", ["290"], folder.name)
    +    assert said == [("290", "unknown", None)], said
    +
    +
     def test_a_stop_that_asks_spends_the_yes(tmp_path, capsys, monkeypatch) -> None:
         """303 D5: a `start` whose approving hold stops, so the skill asks its question, spends the
         yes (`RELEASED:`, vouched, named as `released.voided`): once the cause clears, the next

### Call 6

Command:
    uv run --group dev pytest tests/test_holding.py -q -k "mid_rebase or no_branch_out" -p no:cacheprovider 2>&1 | tail -8; git stash list >/dev/null; cp plugins/factory/scripts/holding.py /tmp/h599.py; git show HEAD:plugins/factory/scripts/holding.py > plugins/factory/scripts/holding.py; uv run --group dev pytest tests/test_holding.py -q -k "mid_rebase or no_branch_out" -p no:cacheprovider 2>&1 | tail -5; cp /tmp/h599.py plugins/factory/scripts/holding.py; git diff --stat plugins/factory/scripts/holding.py
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 83 deselected in 0.65s
    tests/test_holding.py:1196: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_holding.py::test_a_dependency_mid_rebase_still_waits - Asse...
    FAILED tests/test_holding.py::test_a_train_member_with_no_branch_out_still_waits
    2 failed, 83 deselected in 0.59s
     plugins/factory/scripts/holding.py | 34 ++++++++++++++++++++++++++++------
     1 file changed, 28 insertions(+), 6 deletions(-)

