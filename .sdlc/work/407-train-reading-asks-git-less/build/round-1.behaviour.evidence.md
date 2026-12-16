# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 809c6cb8-676a-48a6-b912-57d71e1ba4fe
Task: review

### Call 1

Command:
    cd .sdlc/work/407-train-reading-asks-git-less && ls && cat intent.md && ls build; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD | tail -15
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
    dec95022 Close 400-landing-keeps-fix-and-retries-refusal
    8bf976d1 A landing keeps its fix through an ejection, and retries a refusal whose cause is gone
    59eede6b Drop 386-cheap-tests

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/407-train-reading-asks-git-less && cat .sdlc/work/407-train-reading-asks-git-less/spec.md | head -120; cat .sdlc/work/407-train-reading-asks-git-less/checks.md; git status --short | head; git diff --stat main...HEAD | tail
Exit: 0
Output:
    ## Nothing kept

    R6: the diff of the factory's scripts adds no top-level assignment, and no state key that the base files don't already have. Only a later edit to this diff could fail it.

    ```sh
    base=$(git merge-base HEAD main) && ! git diff -U0 "$base" -- plugins/factory/scripts/ | grep -E '^\+[A-Za-z_][A-Za-z0-9_]* *(: [^=]+)?= ' && keys=$(git diff -U0 "$base" -- plugins/factory/scripts/ | grep '^+' | grep -v '^+++' | grep -oE '(
    ```

    ## Test durations

    R7: notes.md gives tests/test_train.py's summed durations, before and after. Only deleting the notes could fail it.

    ```sh
    f=.sdlc/work/407-train-reading-asks-git-less/notes.md && grep -qx '## Test durations' "$f" && test "$(grep -cE '[0-9]+\.[0-9]+s summed' "$f")" -ge 2
    ```
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M tests/test_train.py
    ?? .sdlc/work/407-train-reading-asks-git-less/

### Call 3

Command:
    N=.sdlc/work/407-train-reading-asks-git-less/notes.md; grep -n '^## \|^Rows:\|summed' $N; awk '/^## Reading profile \(before\)/{on=1;next} /^## /{on=0} on && /^\| [0-9]+ \|/' $N | wc -l; git diff --stat; git diff -U0 tests/test_train.py | head -80
Exit: 0
Output:
    +    gone from its worktree, from its own commit and from its `Close` commit's tree."""
    +    root = _repo(tmp_path, check="true")
    +    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    +    folder = _folder(tree)
    +    _carries(tree)
    +    (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
    +    fake_claude(tmp_path, monkeypatch, {f"{tree.name}:builder": {"reply": ALREADY_MADE_REPLY}})
    +    code, out = _run(capsys, factory.landing.cmd_train, root, begin=["1"], by="person")
    +    assert code == 0 and out["fixes"] == [{"change": tree.name, "ask": "R1"}], out
    +    code, out, err = _loop(root, capsys)
    +    assert (code, out.get("done")) == (0, True), (out, err)
    +    assert out["landed"] == [tree.name] and not out["ejected"], out
    +    carried = folder / factory.landing.LAND_FIX_CARRIED
    +    assert not carried.exists(), "gone from the worktree"
    +    rel = carried.relative_to(tree).as_posix()
    +    own = _closes(root)[tree.name]
    +    close = _git(root, "log", "--first-parent", "-1", "--format=%H", "main")
    +    for commit in (own, close):
    +        listed = _git(root, "ls-tree", "-r", "--name-only", commit).splitlines()
    +        assert rel not in listed, f"{rel} in {commit[:12]}'s tree"

### Call 4

Command:
    git diff -U0 plugins/ | grep -E '^\+[A-Za-z_][A-Za-z0-9_]* *(: [^=]+)?= '; grep -n 'test_a_carried_fix_already_made' tests/test_train.py
Exit: 0
Output:
    5111:def test_a_carried_fix_already_made_is_done_with(tmp_path, capsys, monkeypatch) -> None:

### Call 5

Command:
    uv run --group dev pytest -q -n 0 tests/test_train.py -k "git_within_its_bound or starts_few_git or carried_fix_already_made or memo_changes_no_reading" 2>&1 | tail -8
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed, 284 deselected in 52.71s

