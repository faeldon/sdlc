# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 25b9a353-bbfe-460c-9946-3e0548fc3f63
Task: rework

### Call 1

Command:
    grep -n 'elif args\[:1\] == \["api"\]\|"login": \[{"out"\|contents = \[c for c in _gh_calls\|"contents": \[{"code": 1, "err": said}\]' tests/test_remote_gate.py
Exit: 0
Output:
    57:elif args[:1] == ["api"]:
    254:        "login": [{"out": f"{LOGIN}\n"}],
    433:    contents = [c for c in _gh_calls(world) if c[0] == "api" and c[1] != "user"]
    709:        ({"contents": [{"code": 1, "err": said}]}, 75),

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_remote_gate.py"); s = p.read_text()
    def rep(old, new, count=1):
        global s
        assert s.count(old) == count, old
        s = s.replace(old, new)
    rep('''elif args[:1] == ["api"]:
    ''', '''elif args[:1] == ["api"] and "/contents/" not in args[1]:
        key = "private"
    elif args[:1] == ["api"]:
    ''')
    rep('''        "login": [{"out": f"{LOGIN}\\n"}],
    ''', '''        "login": [{"out": f"{LOGIN}\\n"}],
            "private": <redacted> "true\\n"}],
    ''')
    rep('''    contents = [c for c in _gh_calls(world) if c[0] == "api" and c[1] != "user"]''',
        '''    contents = [c for c in _gh_calls(world) if c[0] == "api" and "/contents/" in c[1]]''')
    rep('''        ({"contents": [{"code": 1, "err": said}]}, 75),
    ''', '''        ({"contents": [{"code": 1, "err": said}]}, 75),
            ({"private": <redacted> 1, "err": said}]}, 75),
    ''')
    anchor = '''# R4
    '''
    new = '''@pytest.mark.parametrize(
        "answer",
        [{"out": "false\\n"}, {"out": "\\n"}, {"code": 1, "err": "gh: Not Found (HTTP 404)\\n"}],
        ids=["public", "unknown", "unreadable"],
    )
    def test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed(
        world, capsys, fake_time, answer
    ) -> None:
        """Round 1 (security): the scratch commit carries the change's uncommitted folder, so a mirror
        GitHub doesn't say is private (a public one, an answer that isn't `true`, one that can't be
        read) gets nothing: `run` exits 75 saying so, with no ref pushed and nothing dispatched."""
        _plan(world, private=<redacted>
        code, out = _gate(world, capsys)
        assert code == 75 and "not a private repo" in out, out
        assert _pushes(world.hook_log) == [] and _pushes(world.origin_log) == []
        asked = [c for c in _gh_calls(world) if c[:2] == ["api", f"repos/{MIRROR}"]]
        assert asked and asked[0][2:] == ["--jq", ".private"], _gh_calls(world)
        assert not [c for c in _gh_calls(world) if c[:2] == ["workflow", "run"]]
        assert MIRROR not in out


    # R4
    '''
    rep(anchor, new)
    p.write_text(s, newline="\n")
    EOF
    uv run --quiet --group dev pytest -q -p no:cacheprovider -n 1 tests/test_remote_gate.py 2>&1 | tail -6
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_remote_gate.py::test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed[public]
    FAILED tests/test_remote_gate.py::test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed[unknown]
    FAILED tests/test_remote_gate.py::test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed[unreadable]
    FAILED tests/test_remote_gate.py::test_output_never_names_the_mirror - Assert...
    4 failed, 32 passed in 27.96s

### Call 3

Command:
    grep -n "self.redact = redactor(mirror)" -A3 tests/remote_gate.py
Exit: 0
Output:
    329:        self.redact = redactor(mirror)
    330-        who = self.gh("api", "user", "--jq", ".login")
    331-        login = who.stdout.strip()
    332-        if who.returncode or not LOGIN_SHAPE.match(login):

### Call 4

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider -n 1 tests/test_remote_gate.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....................................                                     [100%]
    36 passed in 58.26s

### Call 5

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider "tests/test_remote_gate.py::test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed[public]"
Exit: 1
Output:
        )
        def test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed(
            world, capsys, fake_time, answer
        ) -> None:
            """Round 1 (security): the scratch commit carries the change's uncommitted folder, so a mirror
            GitHub doesn't say is private (a public one, an answer that isn't `true`, one that can't be
            read) gets nothing: `run` exits 75 saying so, with no ref pushed and nothing dispatched."""
            _plan(world, private=<redacted>
            code, out = _gate(world, capsys)
    >       assert code == 75 and "not a private repo" in out, out
    E       AssertionError: Pushed the scratch commit to the gate mirror (20261225T052259Z-733d6d43)
    E         Remote gate run 4242 dispatched
    E         Remote gate passed: run 4242
    E
    E       assert (0 == 75)

    tests/test_remote_gate.py:354: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_remote_gate.py::test_a_mirror_that_isnt_private_falls_back_before_anything_is_pushed[public]
    1 failed in 1.17s

### Call 6

Command:
    grep -n "pushes it to the mirror\|cancels a run still going and deletes the ref. Anything" tests/remote_gate.py; grep -n "no mirror set, \`gh\` not signed in\|3. \*\*Name the mirror:\*\*" -A3 docs/CONTRIBUTING.md
Exit: 0
Output:
    11:add -A`, `write-tree`, `commit-tree`: no branch, index or `HEAD` moves), pushes it to the mirror
    14:cancels a run still going and deletes the ref. Anything short of a run that reached its gate steps
    178:- **The remote couldn't run** (no mirror set, `gh` not signed in, the push refused twice, the
    179-  dispatch refused, the mirror's `gate.yml` not this tree's, a run that never reached its gate
    180-  steps, as when the minutes run out, or 15 minutes spent): it says why and the local `--round`
    181-  gate runs, so a fault of the remote's never reads as a red build.
    --
    197:3. **Name the mirror:** `git config gate.mirror <owner>/<name>`, with `gh auth login` done for an
    198-   account that can push to it. Unset it (`git config --unset gate.mirror`) and the round gate
    199-   runs here.
    200-

### Call 7

Command:
    sed -n 9,13p tests/remote_gate.py
Exit: 0
Output:
    `run` builds a throwaway commit of the worktree as it stands (a temp index outside the tree, `git
    add -A`, `write-tree`, `commit-tree`: no branch, index or `HEAD` moves), pushes it to the mirror
    the clone's `git config gate.mirror` names, under `refs/gates/<login>/` alone, dispatches
    `.github/workflows/gate.yml` on the mirror's `main`, polls the run, prints what a red run found,

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/remote_gate.py"); s = p.read_text()
    old = '''add -A`, `write-tree`, `commit-tree`: no branch, index or `HEAD` moves), pushes it to the mirror
    the clone's `git config gate.mirror` names, under `refs/gates/<login>/` alone, dispatches'''
    new = '''add -A`, `write-tree`, `commit-tree`: no branch, index or `HEAD` moves), pushes it to the mirror
    the clone's `git config gate.mirror` names, only once GitHub says that repo is private, since the
    commit carries the change's uncommitted folder, under `refs/gates/<login>/` alone, dispatches'''
    assert old in s; p.write_text(s.replace(old, new), newline="\n")
    p = Path("docs/CONTRIBUTING.md"); s = p.read_text()
    old = '''- **The remote couldn't run** (no mirror set, `gh` not signed in, the push refused twice, the'''
    new = '''- **The remote couldn't run** (no mirror set, a mirror GitHub doesn't say is private, `gh` not
      signed in, the push refused twice, the'''
    assert old in s; s = s.replace(old, new)
    old = '''3. **Name the mirror:** `git config gate.mirror <owner>/<name>`, with `gh auth login` done for an
       account that can push to it. Unset it (`git config --unset gate.mirror`) and the round gate
       runs here.
    '''
    new = '''3. **Name the mirror:** `git config gate.mirror <owner>/<name>`, with `gh auth login` done for an
       account that can push to it. The mirror must be a private repo: the scratch commit carries the
       change's uncommitted folder, run records included, and the gate asks GitHub first
       (`gh api repos/<owner>/<name> --jq .private`) and refuses, falling back, a mirror that isn't
       private or that it can't read. Unset it (`git config --unset gate.mirror`) and the round gate
       runs here.
    '''
    assert old in s; s = s.replace(old, new)
    p.write_text(s, newline="\n")
    EOF
    uv run --quiet --group dev ruff format tests/remote_gate.py tests/test_remote_gate.py
Exit: 0
Output:
    2 files left unchanged
    [This command modified 1 file you've previously read: tests/remote_gate.py. Call Read before editing.]

### Call 9

Command:
    uv run --quiet --group dev pytest -q -p no:cacheprovider -n 1 tests/test_remote_gate.py tests/test_nothing_local.py tests/test_windows.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 18%]
    ........................................................................ [ 37%]
    ........................................................................ [ 55%]
    ........................................................................ [ 74%]
    ........................................................................ [ 93%]
    ..........................                                               [100%]
    386 passed in 40.86s

### Call 10

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . && SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 565 >/dev/null
Exit: 0
Output:
    All checks passed!
    477 files already formatted

### Call 11

Command:
    git grep -n "private" -- docs/CONTRIBUTING.md .sdlc/SDLC.md .sdlc/config.toml
Exit: 0
Output:
    .sdlc/SDLC.md:72:with its lint, format check and pytest run on GitHub Actions on the private mirror the clone's
    .sdlc/config.toml:10:# (tests/round_gate.py), run on GitHub Actions on the private gate mirror the clone's
    docs/CONTRIBUTING.md:167:the tree and `git commit-tree`, so no branch, index or `HEAD` moves), pushes it to the private
    docs/CONTRIBUTING.md:178:- **The remote couldn't run** (no mirror set, a mirror GitHub doesn't say is private, `gh` not
    docs/CONTRIBUTING.md:199:   account that can push to it. The mirror must be a private repo: the scratch commit carries the
    docs/CONTRIBUTING.md:201:   (`gh api repos/<owner>/<name> --jq .private`) and refuses, falling back, a mirror that isn't
    docs/CONTRIBUTING.md:202:   private or that it can't read. Unset it (`git config --unset gate.mirror`) and the round gate

