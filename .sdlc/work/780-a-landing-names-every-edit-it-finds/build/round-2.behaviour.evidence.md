# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f647f3a8-663e-4e5e-bec6-d1347d7d80dc
Task: review

### Call 1

Command:
    git log --oneline -5 && sed -n 3760,3860p plugins/factory/scripts/landing.py && cat .sdlc/work/780-a-landing-names-every-edit-it-finds/checks.md && cat .sdlc/work/780-a-landing-names-every-edit-it-finds/build/round-2.gate.md | head -30
Exit: 1
Stages: 1
Output:
            return "git status couldn't be read"
        dirty = [p for p in _counted_dirty(root, folder, entries) if p not in leave]
        rel = folder.relative_to(root).as_posix() + "/"
        stray = [p for p in dirty if not p.startswith(rel) and p not in also]
        if stray:
            return f"uncommitted outside the change's folder: {', '.join(stray)}"
        said = factory._git(root, "log", "-1", "--format=%B") if dirty or message else ""
        if (dirty or message) and f"\n{factory.run_records.LANDED}: " not in "\n" + (said or ""):
            return "HEAD isn't the landing's commit, so its record has nothing to be amended into"
        staged = [p for xy, p in entries if p in leave and xy[0] not in " ?"]
        unstage = ["--literal-pathspecs", "restore", "--staged", "--", *staged]
        if dirty and staged and _git_run(root, unstage).returncode:
            return f"git couldn't unstage {', '.join(staged)}, which the amend must leave out"
        if message:
            if dirty:
                _stage(root, rel, *also)
            if _amend_message(root, message, staged=bool(dirty)):
                return "the landing's record couldn't be added to the commit"
        elif dirty:
    (eval):1: no matches found: .sdlc/work/780-a-landing-names-every-edit-it-finds/checks.md

### Call 2

Command:
    ls .sdlc/work/*/ | head -20; git status --short | head; grep -n "git rm\|\"rm\"" tests/test_land_base.py | head; grep -n "^def test.*\(unmade\|patch.*delet\|rm\)" tests/test_land_base.py
Exit: 0
Output:
    build
    decisions.md
    intent.md
    notes.md
    reviews
    runs
     M plugins/factory/README.md
     D plugins/factory/prompts/resolve.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/build/patch-round.md
     M plugins/factory/skills/land/SKILL.md
     M plugins/factory/skills/land/pr.md
     D tests/prompts/resolve-inbox.txt
    2201:    folder with `git rm` made that deletion: nothing is named unmade, and the change lands on the
    2213:    _git(tree, "rm", "-q", "--", "old.txt")
    525:def test_the_nits_taken_in_line_is_read_in_its_forms(tmp_path) -> None:
    2199:def test_a_patch_round_s_own_deletion_is_no_unmade_edit(tmp_path, capsys) -> None:

### Call 3

Command:
    ls .sdlc/work/*/checks.md; uv run --group dev pytest tests/test_land_base.py -q -k "unmade or own_deletion or patch_round_s or named_edit" -n 2 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    (eval):1: no matches found: .sdlc/work/*/checks.md
    bringing up nodes...
    bringing up nodes...

    .                                                                        [100%]
    1 passed in 2.05s

### Call 4

Command:
    sed -n 2195,2260p tests/test_land_base.py; ls .sdlc/work/*/build/ ; head -20 .sdlc/work/*/build/round-2.gate.md
Exit: 0
Output:
    round-2.gate.md
    round-2.md
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round --remote
    Scope: round
    Worktree: 971430e45e8ae3696579c522e8be9da286671ff0
    Changed: 480f090db9fff411649a6eb4f15d545dff1fcef34a7e746574e0358c9d798d6a
    Build: d5d3b6dc51ca1364
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 468.9s, ended 2026-12-31T03:00:06Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

