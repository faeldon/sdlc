# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6dd31436-0aff-48e5-bec1-30ad078efe16
Task: review

### Call 1

Command:
    ls .sdlc/work/333-git-hooks-without-plugin-env .sdlc/work/333-git-hooks-without-plugin-env/build .sdlc/work/333-git-hooks-without-plugin-env/reviews/* && git log --oneline -8 && git status --short
Exit: 0
Output:
    82e18623 File 2026-12-11-1
    53731549 Release 1.14.0
    9842970c Close 330-agents-shell-on-windows
    0744e9d0 Factory agents get a shell on Windows when PowerShell is the primary shell
    ff6a2f40 File 2026-12-10-11
    6e8755e7 Close 327-round-selector-runs-script
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/closing.py
     M scripts/retro.py
     M scripts/sdlc.py
     M scripts/updates.py
     M tests/test_adoption.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_windows.py
    ?? .sdlc/work/333-git-hooks-without-plugin-env/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/333-git-hooks-without-plugin-env/.sdlc/work/333-git-hooks-without-plugin-env && cat intent.md spec.md; cat build/round-2.gate.md; cat build/round-2.md
Exit: 0
Output:
      - the notes fetch losing `GIT_TERMINAL_PROMPT`;
      - the update check's `ls-remote` losing it;
      - `_base_tree()` losing `GIT_LFS_SKIP_SMUDGE`;
      - `_go_on()` passing `git_env()` instead of `git_env(over)`.

      The test reads the code, not the environment, so a shell that already has `GIT_EDITOR=true` set can't hide a lost one. Each mutation is checked against both static tests, `test_each_git_call_keeps_its_overrides` and `test_every_git_call_g
    - **Nit, `docs/REFERENCE.md`:** in *The environment a host's command gets*, one sentence now says every git command gets the same environment, so a hook git fires finds the person's `python`.
    - **`plan.md`:** now lists the new test under R4 and the REFERENCE.md edit under the files changed.

    Nothing was added to `notes.md`, and I raised no decisions.

    - UNTESTABLE: none

    ## Evidence

    $ python3 /tmp/333-mut.py
    $ git diff --stat
    $ uv run --group dev ruff check .
    $ uv run --group dev ruff format --check .
    $ uv run --group dev pytest -q tests/test_modules.py::test_each_git_call_keeps_its_overrides tests/test_modules.py::test_every_git_call_gets_git_env tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_nothing_local.p

### Call 3

Command:
    cat .sdlc/work/333-git-hooks-without-plugin-env/reviews/round-1/behaviour.md .sdlc/work/333-git-hooks-without-plugin-env/reviews/round-1/verified.md; ls .sdlc/work/333-git-hooks-without-plugin-env/checks.md .sdlc/work/333-git-hooks-without-plugin-env/decisions.md; git diff --stat
Exit: 0
Output:
      - A search of `tests/` finds `GIT_TERMINAL_PROMPT` asserted only for the push, in `tests/test_push.py:370`, and finds no mention of `GIT_LFS_SKIP_SMUDGE`.
      - This shell has `GIT_EDITOR=true`. R4's claim that a lost `GIT_EDITOR` would fail the existing resolve and train tests therefore doesn't hold in a session like this one.
    - **What I ran:** `git status`, `git diff`, searches, and reads of the change folder, the test review and the start of the gate record (`PASS`, `./round-check.sh`, `Scope: round`).
    - **Not run:** I ran no tests and no mutation. Both answers come from reading the code and tests.
    ls: .sdlc/work/333-git-hooks-without-plugin-env/checks.md: No such file or directory
    ls: .sdlc/work/333-git-hooks-without-plugin-env/decisions.md: No such file or directory
     AGENTS.md                            |   4 +-
     docs/REFERENCE.md                    |   4 +-
     plugins/factory/scripts/autopilot.py |   2 +-
     plugins/factory/scripts/factory.py   |  25 ++++--
     plugins/factory/scripts/landing.py   |  17 ++--
     scripts/closing.py                   |  11 +--
     scripts/retro.py                     |   7 +-
     scripts/sdlc.py                      |  53 ++++++++----
     scripts/updates.py                   |   2 +-
     tests/test_adoption.py               |  48 +++++++++++
     tests/test_land.py                   |  35 ++++++++
     tests/test_modules.py                | 156 ++++++++++++++++++++++++++++++++++-
     tests/test_windows.py                |  27 ++++++
     13 files changed, 345 insertions(+), 46 deletions(-)

### Call 4

Command:
    git diff -- tests/test_modules.py docs/REFERENCE.md
Exit: 0
Output:
    +                    ):
    +                        overrides.setdefault(key, []).append(ast.unparse(node))
    +                    if not isinstance(node, ast.Call):
    +                        continue
    +                    func = node.func
    +                    name = getattr(func, "id", None) or getattr(func, "attr", None)
    +                    if name == "git_env" and (node.args or node.keywords):
    +                        given.setdefault(key, []).append(ast.unparse(node))
    +                    if name in GIT_FORWARDERS and fn.name not in GIT_FORWARDERS:
    +                        forwards = True
    +                if forwards and "os.environ" in ast.unparse(fn):
    +                    environ.append(f"{path.name} in {fn.name}")
    +    assert overrides == GIT_OVERRIDES, overrides
    +    assert given == GIT_ENV_GIVEN, given
    +    assert not environ, f"these read os.environ beside a git call's overrides: {environ}"
    +
    +
     def test_one_env_builder() -> None:
         """293 R8: `child_env()` is the one builder of a host command's or agent's environment:
         `factory.py` defines it, and neither it nor a bound module defines `share_env` or

### Call 5

Command:
    cd <path-to-clone> 2>/dev/null; cd <path-to-clone>/.claude/worktrees/333-git-hooks-without-plugin-env && uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_each_git_call_keeps_its_overrides tests/test_modules.py::test_every_git_call_gets_git_env tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_adoption.py::test_a_git_hook_finds_the_persons_python
Exit: 1
Output:
    (eval):1: parse error near `>'

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/333-git-hooks-without-plugin-env && uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py::test_each_git_call_keeps_its_overrides tests/test_modules.py::test_every_git_call_gets_git_env tests/test_modules.py::test_the_docs_point_to_the_parking_module tests/test_adoption.py::test_a_git_hook_finds_the_persons_python
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 2.99s

### Call 7

Command:
    S=$(mktemp -d) && mkdir "$S/copy" && cp -R AGENTS.md docs scripts plugins tests pyproject.toml uv.lock "$S/copy/" && cat > "$S/mut.py" <<'EOF'
    import pathlib, re, subprocess, sys

    root = pathlib.Path(sys.argv[1])
    SPREAD = ('{"GIT_EDITOR": "true"}', '{**os.environ, "GIT_EDITOR": "true"}')
    PROMPT = '{"GIT_TERMINAL_PROMPT": "0"}'


    def sites(rel, old):
        text = (root / rel).read_text()
        return [m.start() for m in re.finditer(re.escape(old), text)]


    cases = []
    for rel in ("scripts/sdlc.py", "plugins/factory/scripts/landing.py"):
        cases += [(rel, SPREAD[0], SPREAD[1], i) for i in sites(rel, SPREAD[0])]
    for rel in ("scripts/sdlc.py", "scripts/updates.py", "scripts/closing.py"):
        cases += [(rel, PROMPT, "{}", i) for i in sites(rel, PROMPT)]
    cases += [("scripts/sdlc.py", s, new, sites("scripts/sdlc.py", s)[0]) for s, new in (
        (', "GIT_LFS_SKIP_SMUDGE": "1"', ""), ("git_env(over)", "git_env()"))]
    for rel, old, new, at in cases:
        path = root / rel
        text = path.read_text()
        path.write_text(text[:at] + new + text[at + len(old):])
        run = subprocess.run(["uv", "run", "--group", "dev", "pytest", "-q", "-p", "no:cacheprovider",
            "tests/test_modules.py::test_each_git_call_keeps_its_overrides",
            "tests/test_modules.py::test_every_git_call_gets_git_env"], cwd=root, capture_output=True, text=True)
        path.write_text(text)
        line = text[:at].count("\n") + 1
        print(rel, line, old, "->", new, "exit", run.returncode, run.stdout.strip().splitlines()[-1])
    EOF
    python3 "$S/mut.py" "$S/copy"; echo "$S"; grep -n 'GIT_EDITOR\|_rebase_settling\|_git_run(' plugins/factory/scripts/landing.py
Exit: 0
Output:
    scripts/sdlc.py 4555 , "GIT_LFS_SKIP_SMUDGE": "1" ->  exit 1 1 failed, 1 passed in 1.12s
    scripts/sdlc.py 6023 git_env(over) -> git_env() exit 1 1 failed, 1 passed in 1.08s
    <tmp>/tmp.8WRBmIqkhg
    1875:def _git_run(
    1916:        done = _git_run(root, ["commit", "-q", "-F", "-"], input=message)
    2182:            done = _git_run(
    2184:                env={"GIT_EDITOR": "true"},
    2376:    done = _git_run(
    2397:    done = _git_run(
    2683:    done = _git_run(tree, ["reset", "-q", "--keep", mine["pre"]])
    3725:def _rebase_settling(
    3732:    done = _git_run(root, ["rebase", "-q", "--onto", onto, upstream], env=env)
    3738:        done = _git_run(root, ["rebase", "--continue"], env=env)
    3806:    shown = _git_run(root, ["show", f"{pre}:{rel}"], binary=True)
    3826:        got = _git_run(root, ["cat-file", "blob", sha], binary=True)
    3846:    `stacked` or `conflict`. Either way `.sdlc/last-id` settles itself (`_rebase_settling()`).
    3876:    env = {"GIT_EDITOR": "true"}
    3892:        done, files = _rebase_settling(root, tip, upstream, env)
    3924:        done, files = _rebase_settling(root, onto, mine["on"], env)
    4082:    done = _git_run(root, ["rebase", "--continue"], env=env)

### Call 8

Command:
    python3 <tmp>/tmp.8WRBmIqkhg/mut.py <tmp>/tmp.8WRBmIqkhg/copy
Exit: 0
Output:
    scripts/sdlc.py 6077 {"GIT_EDITOR": "true"} -> {**os.environ, "GIT_EDITOR": "true"} exit 1 1 failed, 1 passed in 1.10s
    plugins/factory/scripts/landing.py 2184 {"GIT_EDITOR": "true"} -> {**os.environ, "GIT_EDITOR": "true"} exit 1 1 failed, 1 passed in 1.10s
    plugins/factory/scripts/landing.py 3876 {"GIT_EDITOR": "true"} -> {**os.environ, "GIT_EDITOR": "true"} exit 1 1 failed, 1 passed in 1.13s
    scripts/sdlc.py 8011 {"GIT_TERMINAL_PROMPT": "0"} -> {} exit 1 1 failed, 1 passed in 1.10s
    scripts/updates.py 64 {"GIT_TERMINAL_PROMPT": "0"} -> {} exit 1 1 failed, 1 passed in 1.02s
    scripts/closing.py 1415 {"GIT_TERMINAL_PROMPT": "0"} -> {} exit 1 1 failed, 1 passed in 1.08s
    scripts/sdlc.py 4555 , "GIT_LFS_SKIP_SMUDGE": "1" ->  exit 1 1 failed, 1 passed in 1.09s
    scripts/sdlc.py 6023 git_env(over) -> git_env() exit 1 1 failed, 1 passed in 1.11s

