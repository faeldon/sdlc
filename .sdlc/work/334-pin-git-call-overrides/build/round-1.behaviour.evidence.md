# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1a805ec9-cd44-4975-bb15-07321419a115
Task: review

### Call 1

Command:
    ls -R .sdlc/work/334-pin-git-call-overrides; git log --oneline -5; git status --short; git merge-base main HEAD
Exit: 0
Output:
    round-1.gate.md
    round-1.md

    .sdlc/work/334-pin-git-call-overrides/runs:
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    0646c0dc File 2026-12-11-4
    fe3548bb Release 1.14.1
    d6a9a742 Close 333-git-hooks-without-plugin-env
    15121a8f A host's git hooks run in the person's environment, not the plugin's own
    77c8a0fd Close 332-host-commands-without-plugin-env
     M tests/test_modules.py
     M tests/test_resolve.py
     M tests/test_train.py
    ?? .sdlc/work/334-pin-git-call-overrides/
    0646c0dc7647194e5220e5d24402bc2a2cf867a3

### Call 2

Command:
    git diff; cat .sdlc/work/334-pin-git-call-overrides/plan.md .sdlc/work/334-pin-git-call-overrides/notes.md .sdlc/work/334-pin-git-call-overrides/build/round-1.md; ls .sdlc/work/334-pin-git-call-overrides/checks.md .sdlc/work/334-pin-git-call-overrides/decisions.md
Exit: 1
Output:
    The full table is in `notes.md`. I didn't cite those mutation runs below because they were chained with `;`.

    **Two places only the static test covers:**
    - **The landing close step's `rebase --onto`:** with no conflict, git never opens an editor, so `GIT_EDITOR=false` can't show the loss.
    - **The `.sdlc/last-id` path of sdlc's `cmd_resolve`:** `test_resolve.py` never takes that path.

    **Plan:** I wrote a short `plan.md` because the change touches three files. The one change from the Approach is that step 2 was dropped, since the static test already follows values passed through a variable.

    Nothing is left for later in `notes.md`.

    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q tests/test_modules.py::test_each_override_is_passed_where_it_is_set tests/test_modules.py::test_each_git_call_keeps_its_overrides
    $ uv run --group dev ruff format --check tests/test_modules.py tests/test_resolve.py tests/test_train.py && uv run --group dev ruff check tests/test_modules.py tests/test_resolve.py tests/test_train.py
    $ uv run --group dev pytest -q -n 4 tests/test_resolve.py tests/test_train.py
    $ uv run --group dev pytest -q tests/test_modules.py tests/test_suite_shape.py tests/test_nothing_local.py
    ls: .sdlc/work/334-pin-git-call-overrides/checks.md: No such file or directory
    ls: .sdlc/work/334-pin-git-call-overrides/decisions.md: No such file or directory

### Call 3

Command:
    git diff tests/test_resolve.py tests/test_train.py; git diff tests/test_modules.py | tail -50; cat .sdlc/work/334-pin-git-call-overrides/plan.md
Exit: 0
Output:
    1. The static table: every call that passes overrides (`env=` on `subprocess.run` given
       `git_env(<value>)`, `env=` on `_git_run`, the overrides argument of `_git_env`, `_go_on` and
       `_rebase_settling`, and `git_env()`'s own argument), function by function, read from the AST
       and compared exactly to `GIT_PASSED`. A name passed must be either a forwarder's parameter, or a
       local bound once to the dict `GIT_OVERRIDES` pins for that function and read only where it is
       passed (so `env.clear()` or a second `env = {}` fails). Covers every site the intent names,
       variables passed through included, so no behavioural `subprocess.run` patch was needed (step 2
       of the Approach).
    2. The editor: `GIT_EDITOR=false` in the two files that drive a real `rebase --continue`.

    ## Tests

    - `test_each_override_is_passed_where_it_is_set`: each site of the Outcome's first bullet.
    - `tests/test_resolve.py`, `tests/test_train.py` under the failing editor: the Outcome's second
      bullet.

    ## Rollback

    `git revert` undoes it all: nothing written outside the repo.

### Call 4

Command:
    grep -n "git_env\|GIT_EDITOR\|_go_on\|_rebase_settling\|_git_run\|_git_env" scripts/sdlc.py scripts/closing.py scripts/updates.py plugins/factory/scripts/landing.py; echo "shell GIT_EDITOR=$GIT_EDITOR"
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1885:    shell, in `factory.git_env()`'s environment with `env`'s values over it (333). A command
    plugins/factory/scripts/landing.py:1893:            ["git", "-C", str(root), *args], capture_output=True, env=factory.git_env(env)
    plugins/factory/scripts/landing.py:1897:        env=factory.git_env(env),
    plugins/factory/scripts/landing.py:1916:        done = _git_run(root, ["commit", "-q", "-F", "-"], input=message)
    plugins/factory/scripts/landing.py:2182:            done = _git_run(
    plugins/factory/scripts/landing.py:2184:                env={"GIT_EDITOR": "true"},
    plugins/factory/scripts/landing.py:2376:    done = _git_run(
    plugins/factory/scripts/landing.py:2397:    done = _git_run(
    plugins/factory/scripts/landing.py:2683:    done = _git_run(tree, ["reset", "-q", "--keep", mine["pre"]])
    plugins/factory/scripts/landing.py:3725:def _rebase_settling(
    plugins/factory/scripts/landing.py:3732:    done = _git_run(root, ["rebase", "-q", "--onto", onto, upstream], env=env)
    plugins/factory/scripts/landing.py:3738:        done = _git_run(root, ["rebase", "--continue"], env=env)
    plugins/factory/scripts/landing.py:3806:    shown = _git_run(root, ["show", f"{pre}:{rel}"], binary=True)
    plugins/factory/scripts/landing.py:3826:        got = _git_run(root, ["cat-file", "blob", sha], binary=True)
    plugins/factory/scripts/landing.py:3846:    `stacked` or `conflict`. Either way `.sdlc/last-id` settles itself (`_rebase_settling()`).
    plugins/factory/scripts/landing.py:3876:    env = {"GIT_EDITOR": "true"}
    plugins/factory/scripts/landing.py:3892:        done, files = _rebase_settling(root, tip, upstream, env)
    plugins/factory/scripts/landing.py:3924:        done, files = _rebase_settling(root, onto, mine["on"], env)
    plugins/factory/scripts/landing.py:4082:    done = _git_run(root, ["rebase", "--continue"], env=env)
    shell GIT_EDITOR=true

### Call 5

Command:
    mktemp -d /tmp/beh334.XXXXXX
Exit: 0
Output:
    /tmp/beh334.oDDyjV

### Call 6

Command:
    git diff --stat main -- . ':!.sdlc'
Exit: 0
Output:
     tests/test_modules.py | 98 +++++++++++++++++++++++++++++++++++++++++++++++++++
     tests/test_resolve.py |  8 +++++
     tests/test_train.py   |  8 +++++
     3 files changed, 114 insertions(+)

### Call 7

Command:
    mkdir /tmp/beh334.oDDyjV/repo && rsync -a --exclude .venv --exclude .git --exclude __pycache__ --exclude .claude/worktrees ./ /tmp/beh334.oDDyjV/repo/ && git -C /tmp/beh334.oDDyjV/repo init -q && git -C /tmp/beh334.oDDyjV/repo add -A && cat > /tmp/beh334.oDDyjV/mutate.py <<'EOF'
    import os, re, subprocess, sys
    from pathlib import Path

    repo = Path(__file__).parent / "repo"
    S, C, U = "scripts/sdlc.py", "scripts/closing.py", "scripts/updates.py"
    L = "plugins/factory/scripts/landing.py"
    PROMPT = 'git_env({"GIT_TERMINAL_PROMPT": "0"})'
    # name: (file, old, new, which occurrence (0-based))
    M = {
        "onto": (L, '["rebase", "-q", "--onto", onto, upstream], env=env)', '["rebase", "-q", "--onto", onto, upstream])', 0),
        "settle-continue": (L, 'done = _git_run(root, ["rebase", "--continue"], env=env)', 'done = _git_run(root, ["rebase", "--continue"])', 0),
        "resolve-continue": (L, 'done = _git_run(root, ["rebase", "--continue"], env=env)', 'done = _git_run(root, ["rebase", "--continue"], env={})', 1),
        "to-settling-1": (L, "_rebase_settling(root, tip, upstream, env)", "_rebase_settling(root, tip, upstream, {})", 0),
        "to-settling-2": (L, '_rebase_settling(root, onto, mine["on"], env)', '_rebase_settling(root, onto, mine["on"], {})', 0),
        "landing-bind-empty": (L, 'env = {"GIT_EDITOR": "true"}', "env = {}", 0),
        "close-step": (L, 'env={"GIT_EDITOR": "true"},', "env={},", 0),
        "go-on-caller-1": (S, "done = _go_on(tree, env)", "done = _go_on(tree, {})", 0),
        "go-on-caller-2": (S, "done = _go_on(tree, env)", "done = _go_on(tree, {})", 1),
        "core-bind-empty": (S, 'env = {"GIT_EDITOR": "true"}', "env = {}", 0),
        "go-on-inner": (S, "env=git_env(over))", "env=git_env())", 0),
        "notes-fetch": (S, "env=" + PROMPT, "env=git_env()", 0),
        "updates": (U, "env=sdlc." + PROMPT, "env=sdlc.git_env()", 0),
        "push": (C, "env=sdlc." + PROMPT, "env=sdlc.git_env()", 0),
        "tree-no-lfs": (S, '"GIT_LFS_SKIP_SMUDGE"', '"UNUSED"', 0),
        "tree-no-index": (S, '"GIT_INDEX_FILE"', '"UNUSED"', 0),
    }
    tests = ["tests/test_modules.py::test_each_override_is_passed_where_it_is_set"]
    green = []
    for name, (rel, old, new, nth) in M.items():
        path = repo / rel
        text = path.read_text()
        at = [m.start() for m in re.finditer(re.escape(old), text)]
        if len(at) <= nth:
            print(name, "NOT APPLIED", len(at)); green.append(name); continue
        i = at[nth]
        path.write_text(text[:i] + new + text[i + len(old):])
        try:
            done = subprocess.run(["uv", "run", "--group", "dev", "pytest", "-q", "-p", "no:cacheprovider", *tests],
                                  cwd=repo, capture_output=True, text=True, timeout=120)
        finally:
            path.write_text(text)
        print(name, "red" if done.returncode == 1 else f"exit {done.returncode}")
        if done.returncode != 1:
            green.append(name)
    print("not caught:", green)
    sys.exit(1 if green else 0)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    uv run --no-project python /tmp/beh334.oDDyjV/mutate.py
Exit: 0
Output:
    onto red
    settle-continue red
    resolve-continue red
    to-settling-1 red
    to-settling-2 red
    landing-bind-empty red
    close-step red
    go-on-caller-1 red
    go-on-caller-2 red
    core-bind-empty red
    go-on-inner red
    notes-fetch red
    updates red
    push red
    tree-no-lfs red
    tree-no-index red
    not caught: []

### Call 9

Command:
    grep -ln -e '"--continue"' -e 'rebase --continue' -e 'resolve --continue' tests/*.py
Exit: 0
Output:
    tests/test_factory_agent.py
    tests/test_resolve.py
    tests/test_land.py
    tests/test_skills.py
    tests/test_train.py
    tests/test_ship_marker.py

### Call 10

Command:
    cat > /tmp/beh334.oDDyjV/editor.py <<'EOF'
    import re, subprocess, sys
    from pathlib import Path

    repo = Path(__file__).parent / "repo"
    L = "plugins/factory/scripts/landing.py"
    CONT = 'done = _git_run(root, ["rebase", "--continue"], env=env)'
    M = {
        "settle-continue": (L, CONT, CONT.replace(", env=env", ""), 0, "tests/test_train.py"),
        "resolve-continue": (L, CONT, CONT.replace("env=env", "env={}"), 1, "tests/test_train.py"),
        "go-on-inner": ("scripts/sdlc.py", "env=git_env(over))", "env=git_env())", 0, "tests/test_resolve.py"),
    }
    bad = []
    for name, (rel, old, new, nth, test) in M.items():
        path = repo / rel
        text = path.read_text()
        i = [m.start() for m in re.finditer(re.escape(old), text)][nth]
        path.write_text(text[:i] + new + text[i + len(old):])
        try:
            done = subprocess.run(["uv", "run", "--group", "dev", "pytest", "-q", "-n", "4", "-p", "no:cacheprovider", test],
                                  cwd=repo, capture_output=True, text=True, timeout=500)
        finally:
            path.write_text(text)
        print(name, test, "exit", done.returncode, done.stdout.strip().splitlines()[-1])
        if done.returncode != 1:
            bad.append(name)
    print("not caught:", bad)
    sys.exit(1 if bad else 0)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --no-project python /tmp/beh334.oDDyjV/editor.py
Exit: 0
Output:
    settle-continue tests/test_train.py exit 1 48 failed, 215 passed, 1 skipped in 331.40s (0:05:31)
    resolve-continue tests/test_train.py exit 1 31 failed, 232 passed, 1 skipped in 205.25s (0:03:25)
    go-on-inner tests/test_resolve.py exit 1 2 failed, 1 passed in 2.97s
    not caught: []

### Call 12

Command:
    grep -n -e '"--continue"' -e 'rebase --continue' -e 'resolve --continue' -e 'GIT_EDITOR' tests/test_land.py tests/test_ship_marker.py tests/test_factory_agent.py
Exit: 0
Output:
    tests/test_ship_marker.py:97:    (["resolve", "001", "--continue"], "rebase"),
    tests/test_factory_agent.py:470:    landing's rebase is stopped: `resolve --continue` stages it, or git refuses to continue."""
    tests/test_land.py:3360:    deleted it, and the builder's resolution kept it. `resolve --continue` deletes every entry the
    tests/test_land.py:3410:    assert code == 1 and "--onto" in out["refusals"][0] and "--continue" in out["refusals"][0]
    tests/test_land.py:3412:    for args in (["resolve", "001"], ["resolve", "001", "--onto", "main", "--continue"]):
    tests/test_land.py:4366:    """298 R8: outside a train, `resolve --continue`'s conflict-marker refusal still names
    tests/test_land.py:5533:    editor = {"GIT_EDITOR": "true"}
    tests/test_land.py:5534:    factory.landing._git_run(tmp_path, ["rebase", "--continue"], env=editor)
    tests/test_land.py:5537:    assert seen[0][1]["GIT_EDITOR"] == "true"

### Call 13

Command:
    cd /tmp/beh334.oDDyjV/repo && git status --short | grep -v '^A ' ; uv run --group dev pytest -q -n 4 -p no:cacheprovider tests/test_resolve.py tests/test_train.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 26%]
    ........................................................................ [ 53%]
    ........................................................................ [ 80%]
    ..............................................s....                      [100%]
    266 passed, 1 skipped in 460.84s (0:07:40)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/334-pin-git-call-overrides

### Call 14

Command:
    uv run --group dev pytest -q tests/test_modules.py::test_each_override_is_passed_where_it_is_set tests/test_modules.py::test_each_git_call_keeps_its_overrides
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.82s

