# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d3f0beb1-57cd-427b-97a6-8bcf08cb2ae6
Task: build

### Call 1

Command:
    ls .sdlc/work/445-round-gates-skip-the-slow-scratch-repo-tests && cat .sdlc/work/445-round-gates-skip-the-slow-scratch-repo-tests/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      `round_check` names? The Approach prefers the flag, so there is one list of steps. The builder
      settles it.

    ## Approach

    Add a round mode to `check.sh`, for example `./check.sh --round`. It runs the same steps but
    passes pytest `-p <plugin>`, a small plugin under `tests/`. That plugin holds the trigger map:
    each test file to skip, and the paths that bring its tests back. In `pytest_collection_modifyitems`,
    it deselects the `tmp_path` tests of each file none of whose triggers is in `SDLC_CHANGED`, the
    way the measurement's `optb_skip.py` did. Set `round_check = "./check.sh --round"`. Test the
    selection by running the hook on collected items with `SDLC_CHANGED` set and unset, and pin the
    trigger map's paths to files that exist. Widen `PROMPT_NAMES` in `tests/test_prompt_paths.py` to
    `seen` and `sent` only in the files where they hold a prompt, by a per-file allowance or by
    reading what the name is assigned from. Update `docs/CONTRIBUTING.md`'s *The gate*.

    Nits taken in: 2026-12-18-13.
    ?? .sdlc/work/445-round-gates-skip-the-slow-scratch-repo-tests/
    549dc34f File 2026-12-18-15
    24bd114d File 2026-12-18-14
    51ad3f6d Close 443-sweep-prompt-assertions-and-two-nits

### Call 2

Command:
    cat check.sh; cat .sdlc/config.toml; ls tests | head -100; cat tests/conftest.py 2>/dev/null | head -80; ls .sdlc/work/445-round-gates-skip-the-slow-scratch-repo-tests/runs
Exit: 0
Output:
            and _FORKS.isdisjoint(kwargs)
        ):
            env = kwargs.get("env")
            path = (os.environ if env is None else env).get("PATH")
            git = _find_git(path) if isinstance(path, str) else None
            if git:
                kwargs = {**kwargs, "executable": git, "close_fds": False}
        _REAL_INIT(self, args, *rest, **kwargs)


    _spawn_git.__wrapped__ = _REAL_INIT


    def _install(platform: str, environ) -> None:
        """Wrap `Popen.__init__` on macOS unless `SDLC_TESTS_FORK_GIT=1`, once however often the
        module is imported; anywhere else it stays the interpreter's own."""
        if platform != "darwin" or environ.get("SDLC_TESTS_FORK_GIT") == "1":
    builder.sessions
    machine-use.jsonl
    machine-waits.jsonl

### Call 3

Command:
    sed -n 80,400p tests/conftest.py; cat tests/test_prompt_paths.py
Exit: 0
Output:
            for path in sorted(TESTS.glob("test_*.py"))
            for line, word, right in _guards(path)
            if "unpathed(" not in right
        ]
        assert exposed == []


    def test_the_guard_finds_an_exposed_assertion(tmp_path) -> None:
        """The scan above can fail: it finds a bare word, and a module constant, guarded on a prompt
        read whole, and passes one read through `unpathed()` or holding a space."""
        sample = tmp_path / "test_sample.py"
        sample.write_text(
            'NIT = "2026-12-10-1"\n'
            "def test_x(prompt):\n"
            '    assert "later" not in prompt and NIT not in prompt.split("x", 1)[1]\n'
            '    assert "later" not in unpathed(prompt) and "two things" not in prompt\n',
            encoding="utf-8",
        )
        found = [(word, "unpathed(" in right) for _, word, right in _guards(sample)]
        assert found == [("later", False), ("2026-12-10-1", False), ("later", True)]

### Call 4

Command:
    grep -n "SDLC_CHANGED\|SDLC_FORK\|round_check" plugins/factory/scripts/factory.py | head -40; grep -n "round_check\|SDLC_CHANGED" docs/REFERENCE.md docs/CONTRIBUTING.md plugins/factory/README.md | head -30
Exit: 0
Output:
    2021:# the base branch's `[commands] check` (and `round_check`, when set) and `[review] sensitive`,
    2027:    start: dict, check: str | None, sensitive: list[str], round_check: str | None = None
    2031:    `round_check` when the base branch sets one (321), so a digest from before the key still
    2034:    if round_check is not None:
    2035:        row["round_check"] = round_check
    2414:                             _base_command(root, base, "round_check"))  # fmt: skip
    6875:    train's tip, and `[commands] round_check` for a build round's `gate` (321). The host's other
    7023:        # A build round runs the base branch's `round_check` when it names one (321 R2).
    7144:    first line `BUILD:`; never in a build round. A build round runs `[commands] round_check` in
    12355:                         _base_command(main, base, "round_check"))  # fmt: skip
    docs/REFERENCE.md:31:round_check = "make quick"                  # the factory's build-round gate, in check's place
    docs/REFERENCE.md:340:`round_check` in a build round, `factory.py check`, a landing's `[commands] build`), the
    docs/REFERENCE.md:451:is it correct, pass or fail. `commands.round_check`, when you set it beside `check`, is the factory
    docs/REFERENCE.md:453:round's changed paths in `SDLC_CHANGED` (one a line) and the merge base in `SDLC_FORK`, falling
    docs/REFERENCE.md:1954:and nearest-rank `p85`, and `round_check` the same over the round attempts that ran
    docs/REFERENCE.md:1955:`commands.round_check` (their `Scope: round` line); an attempt from before `Waited:` counts in
    docs/REFERENCE.md:1970:`round_check`, over the landed
    docs/REFERENCE.md:2393:build round, `round_check` when set) from the base branch's `.sdlc/config.toml` on each build
    plugins/factory/README.md:304:  records each attempt in `build/round-<N>.gate.md`. With `[commands] round_check` set beside
    plugins/factory/README.md:306:  changed paths (`SDLC_CHANGED`) and merge base (`SDLC_FORK`), its attempt marked `Scope: round`;

### Call 5

Command:
    sed -n 405,425p plugins/factory/scripts/factory.py; sed -n 1600,1660p plugins/factory/scripts/factory.py; sed -n 445,460p docs/REFERENCE.md; grep -n "The gate" docs/CONTRIBUTING.md
Exit: 0
Output:
        round whose build left the docs, makes the run full before any reviewer has read it. Writes
      under a pillar's `##` adds a question on that pillar's figures, and any other `##` adds one on
      the Tradeoffs figures. A title asked twice is a problem, and the second is dropped. Off while
      absent; setup never copies or drifts it.
    - A missing doc is reported, never silently replaced (except the review).

    **Three commands, three questions.** `commands.check` is the gate `/sdlc:ship` runs on this diff:
    is it correct, pass or fail. `commands.round_check`, when you set it beside `check`, is the factory
    build round's gate in `check`'s place: a narrower check of what the round changed, run with the
    round's changed paths in `SDLC_CHANGED` (one a line) and the merge base in `SDLC_FORK`, falling
    back to `check` when a path holds a newline, the list passes 16 KB, or there is no merge base. It
    is read from the base branch alone, and the landing's gate, ship, the hand gate and
    `factory.py check` still run `check`, so nothing lands less checked. `commands.build` is the slow
    gate, run when a changed path matches `build_when`. A factory landing reuses its own earlier green
    build when a landing fix is all that changed since and touches no `build_when` or `[review]
    sensitive` path, on the same base with the same changes; `check` always runs. `commands.scan` looks for drift across the
    whole repo: `/sdlc:health` runs it,
    76:## The gate
    137:The gate never runs a model, so it can't see a skill that writes before its WAIT or words a
    234:**The gate is offline and deterministic.** A gate that needs the network gets skipped, and a

### Call 6

Command:
    sed -n 76,140p docs/CONTRIBUTING.md
Exit: 0
Output:
    fails.

    The tests marked `browser` drive the board's page in Chromium through Playwright, which is in the
    `dev` group and nowhere else: no plugin script declares or imports it, so it never reaches a host.
    Install the browser once with `uv run --group dev playwright install --only-shell chromium`.
    Without it those tests skip, with the reason in `pytest -rs`, and `./check.sh` stays green; CI's
    Linux job installs it, so they always run there.

    Off the machine, `.github/workflows/check.yml` runs the same gate on Linux, all but `claude plugin
    validate`, and on Windows the tests marked `portable` (`uv run --group dev pytest -q -m portable`
    here). It runs on every branch push, which close, release and `/sdlc:publish` make, not on the tag
    pushed after, or by hand on a branch you pushed:
    `gh workflow run check.yml --ref <branch>`.

    ## The skills' cases

    The gate never runs a model, so it can't see a skill that writes before its WAIT or words a
    question by hand. `evals/` holds a `claude plugin eval` suite for that: each case builds a fixture
    repo and checks, from the run's trace, that its skill wrote nothing before asking and ended at its
    own question. Every run is a paid model call, so nothing runs it unasked:

### Call 7

Command:
    for f in test_train test_land test_retro; do echo "== $f"; grep -nE "^(import|from) |load|Path\(__file__|scripts/|\.py\"" tests/$f.py | grep -vE "^\s*#" | head -40; done; grep -n "pytest\|pythonpath\|rootdir\|testpaths\|markers" pyproject.toml
Exit: 0
Output:
    261:    out = json.loads(capsys.readouterr().out)
    292:    _close(root, "001-reopen-drafts", tier=2, impact="minor", files=("src/a.py", "src/b.py"))
    304:    _close(root, "001-reopen-drafts", files=("src/a.py", "src/b.py"), later=("src/c.py",))
    313:    _close(root, "001-reopen-drafts", files=("src/b.py",), before=("src/a.py",), based=True)
    320:    _close(root, "001-reopen-drafts", files=("src/b.py",), before=("src/a.py",))
    337:    _close(root, "001-reopen-drafts", files=("src/other.py",))
    339:    (root / "src" / "share.py").write_text("share\n", encoding="utf-8")
    348:    assert share["files"] == 2, "its intent and share.py, never 001's other.py"
    354:    _close(root, "001-reopen-drafts", files=("src/drafts.py",), later=("src/other.py",))
    355:    _close(root, "002-keep-one-draft", closed="2026-10-04", rewrite=("src/other.py",))
    360:         "files": ["src/other.py"], "lines": 1}
    368:    _close(root, "001-reopen-drafts", files=("src/drafts.py",))
    369:    _close(root, "002-keep-one-draft", closed="2026-10-04", rewrite=("src/drafts.py",))
    3:# repo's own tests an environment: `uv run --group dev pytest`.
    12:# pytest-xdist, which runs the suite across the cores (`-n auto --dist worksteal`, from 3.2), and
    16:  "pytest>=8",
    17:  "pytest-xdist>=3.2",
    34:[tool.pytest.ini_options]
    35:testpaths = ["tests"]
    38:markers = [

### Call 8

Command:
    for f in in_process train_driver factory_helpers intents uv_run; do echo "== $f"; grep -nE "^(import|from) |ROOT /|\.py\"" tests/$f.py | head -30; done; grep -n "landing\|retro.py" tests/test_train.py tests/test_land.py | head; 
Exit: 0
Output:
    == intents
    5:from __future__ import annotations
    7:import re
    8:from pathlib import Path
    == uv_run
    5:from __future__ import annotations
    7:import re
    8:import subprocess
    9:from pathlib import Path
    11:import pytest
    tests/test_train.py:1:"""139: the landing train. A batch is stacked, in `land-check`'s order, each change on the one
    tests/test_train.py:3:resolved once by one landing agent; the changes closed in order, each by `sdlc.py close`'s
    tests/test_train.py:4:fast-forward, so the base branch's first-parent line reads as a one-at-a-time landing. And close
    tests/test_train.py:64:    assert factory.landing._run_one.__module__ == "in_process"
    tests/test_train.py:65:    assert factory.landing._run_group.__module__ == "in_process"
    tests/test_train.py:433:    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    tests/test_train.py:438:    assert not list((_folder(tree) / "reviews").glob("land-*")), "no landing round opened"
    tests/test_train.py:440:    code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    tests/test_train.py:456:    tip, a red tip bisected and the change at fault left out, conflicts resolved by one landing
    tests/test_train.py:458:    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main", 4)

### Call 9

Command:
    sed -n 30,60p pyproject.toml; ls .sdlc/reports 2>/dev/null | head; find / -name "optb_skip.py" -not -path "*/node_modules/*" 2>/dev/null | head -3
Exit: 0
Output:
    [tool.ruff.lint]
    select = ["E", "F", "I", "UP", "B", "SIM"]

    [tool.pytest.ini_options]
    testpaths = ["tests"]
    # The Windows CI job runs only these: a test that must pass there too is marked, so the job's
    # reach is written down rather than implied.
    markers = [
      "portable: must pass on Windows too; the Windows CI job runs only these",
      "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed",
      "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",
      "real_cpu: reads this machine's CPU, which every other test turns off (conftest.py)",
      "real_processes: keeps the landing's real child processes, which test_train.py and test_land.py otherwise run in-process (tests/in_process.py)",
    ]
    Command did not complete within its 420s timeout and was moved to the background (ID: bhxwp7wuy). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-445-round-gates-skip-the-slow-sc

### Call 10

Command:
    pkill -f 'find / -name optb_skip.py'; echo done
Exit: 75
Output:
    445-round-gates-skip-the-slow-scratch-repo-tests: the machine's slots stayed short for 301s, so the command didn't run

### Call 11

Command:
    pkill -f 'optb_skip.py'; echo done
Exit: 0
Output:
    done

### Call 12

Command:
    grep -n "def _changed_with_fork" -A30 plugins/factory/scripts/factory.py | head -45; grep -nE "not in (seen|sent)\b|not in [a-z_.]*\b(seen|sent)\b" tests/test_*.py | head -60
Exit: 0
Output:
    1609-    round's changed paths and fork in `ROUND_ENV`, as `(command, "round", None, env)`; else
    1610-    `check`, as `(check, "full", why, None)`, `why` None when no `round_check` is set, and saying
    1611-    which rule sent it back when a path holds a newline, the list is over `CHANGED_MAX` bytes or
    1612-    there is no merge base."""
    1613-    fast = _base_command(root, base, "round_check")
    1614-    if fast is None:
    1615-        return check, "full", None, None
    1616-    fork, paths = _changed_with_fork(root, base)
    1617-    joined = "\n".join(paths)
    1618-    if fork is None:
    1619-        why = "no merge base with the base branch"
    1620-    elif any("\n" in p for p in paths):
    tests/test_autopilot.py:1846:    assert "- CONTRACT:" not in sent[-1] and "This run is autopilot's" not in sent[-1]
    tests/test_autopilot.py:1972:    assert seen["PATH"] == person and "VIRTUAL_ENV" not in seen, seen
    tests/test_autopilot.py:1997:    assert factory.landing.TRAIN_RUN_ENV not in seen[-1]
    tests/test_factory_agent.py:1747:    assert WORDS not in seen[-1] and "directed" not in out
    tests/test_factory_park.py:440:    assert "SDLC-BUSY-RESOURCE" in seen.out and "busy:" not in seen.err
    tests/test_machine.py:1687:    assert "sdlc-factory-gate-hold-" not in seen.read_text(encoding="utf-8")
    tests/test_push.py:372:    assert "--force" not in seen["args"]
    tests/test_train.py:294:    assert sdlc.closing.LOCK_HELD_ENV not in seen[-1], "not held: nothing to pass"

### Call 13

Command:
    mkdir -p /tmp/b445 && cat > /tmp/b445/scan.py <<'EOF'
    import sys
    sys.path.insert(0, "tests")
    import test_prompt_paths as t
    t.PROMPT_NAMES = t.PROMPT_NAMES | {"seen", "sent"}
    for p in sorted(t.TESTS.glob("test_*.py")):
        for line, word, right in t._guards(p):
            if "unpathed(" not in right:
                print(p.name, line, word, right)
    EOF
    uv run --quiet --group dev python /tmp/b445/scan.py
Exit: 0
Output:
    test_machine.py 1687 sdlc-factory-gate-hold- seen.read_text(encoding='utf-8')
    test_push.py 372 --force seen['args']

### Call 14

Command:
    grep -nE "unpathed\((seen|sent)" tests/*.py | head; grep -nE "^\s*(seen|sent)(: [^=]+)? = |(seen|sent)\.(append|extend)\(|nonlocal (seen|sent)" tests/test_*.py | awk -F: '{print $1}' | sort | uniq -c; sed -n 1725,1747p tests/test_factory_agent.py; sed -n 1825,1846p tests/test_autopilot.py; sed -n 1675,1687p tests/test_machine.py; sed -n 355,372p tests/test_push.py
Exit: 0
Output:
        assert factory.cmd_command_run(root, NAME, "normal", folder, hook, log) == 4
        assert "sdlc-factory-gate-hold-" not in seen.read_text(encoding="utf-8")
        root = _repo(tmp_path)
        _git(root, "commit", "-q", "--allow-empty", "-m", "Close the gap in the docs")
        assert "Unpushed" not in _status(root, capsys, monkeypatch)


    def test_a_push_never_waits_on_a_prompt(tmp_path, monkeypatch) -> None:
        """Close and release push by default on GitHub hosts: a remote wanting a password fails at
        once and is reported, never asks a session that can't answer."""
        seen: dict = {}

        def run(args, **kwargs):
            seen.update(kwargs, args=args)
            return subprocess.CompletedProcess(args, 128, "", "could not read Username")

        monkeypatch.setattr(sdlc.subprocess, "run", run)
        assert sdlc.closing._push(tmp_path, "origin", "refs/heads/main") == "could not read Username"
        assert seen["stdin"] is subprocess.DEVNULL and seen["env"]["GIT_TERMINAL_PROMPT"] == "0"
        assert "--force" not in seen["args"]

### Call 15

Command:
    grep -nE "^\s*(seen|sent)(: [^=]+)? = |(seen|sent)\.(append|extend|update)\(" tests/test_autopilot.py tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_seed.py tests/test_prompts.py tests/test_unrun.py tests/test_land.py tests/test_train.py tests/test_factory_gate.py tests/test_evidence_record.py tests/test_factory_park.py; grep -n "def _prompts" -A12 tests/*.py
Exit: 0
Output:
    tests/test_train.py:4973:            seen.append(json.loads(text))
    tests/test_factory_gate.py:186:    seen = tmp_path / "seen"
    tests/test_factory_gate.py:1246:    seen = tmp_path / "cpus"
    tests/test_evidence_record.py:210:    seen: list[list[str]] = []
    tests/test_evidence_record.py:213:        seen.append(argv)
    tests/test_factory_park.py:432:    seen = capfd.readouterr()
    tests/test_factory_park.py:439:    seen = capfd.readouterr()
    tests/test_factory_agent.py:1711:def _prompts(monkeypatch, reply: str = "Built it.\n") -> list[str]:
    tests/test_factory_agent.py-1712-    """A stand-in builder session that keeps each prompt it is sent."""
    tests/test_factory_agent.py-1713-    seen: list[str] = []
    tests/test_factory_agent.py-1714-
    tests/test_factory_agent.py-1715-    def session(argv, cwd):
    tests/test_factory_agent.py-1716-        seen.append(argv[argv.index("-p") + 1])
    tests/test_factory_agent.py-1717-        return 0, [reply + EVIDENCE], None, None, said_calls(reply + EVIDENCE)
    tests/test_factory_agent.py-1718-
    tests/test_factory_agent.py-1719-    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_agent.py-1720-    return seen
    tests/test_factory_agent.py-1721-
    tests/test_factory_agent.py-1722-
    tests/test_factory_agent.py-1723-def _kept(root: Path, n: int) -> None:

### Call 16

Command:
    grep -n "def _session" -A14 tests/test_factory_loop.py tests/test_unrun.py
Exit: 0
Output:
    tests/test_factory_loop.py-2370-        return 0, [reply + EVIDENCE], None, None, said_calls(reply + EVIDENCE)
    tests/test_factory_loop.py-2371-
    tests/test_factory_loop.py-2372-    monkeypatch.setattr(factory, "_claude", session)
    tests/test_factory_loop.py-2373-    return seen
    tests/test_factory_loop.py-2374-
    tests/test_unrun.py:159:def _session(monkeypatch, reply: str, *results: tuple[str, str, bool | None]) -> list[list[str]]:
    tests/test_unrun.py-160-    """A stand-in `_claude()` replying `reply`, its stream's calls `results`: each argv."""
    tests/test_unrun.py-161-    seen: list[list[str]] = []
    tests/test_unrun.py-162-    calls = _calls(*results)
    tests/test_unrun.py-163-
    tests/test_unrun.py-164-    def run(argv, cwd):
    tests/test_unrun.py-165-        seen.append(argv)
    tests/test_unrun.py-166-        return 0, [reply], None, None, calls
    tests/test_unrun.py-167-
    tests/test_unrun.py-168-    monkeypatch.setattr(factory, "_claude", run)
    tests/test_unrun.py-169-    return seen
    tests/test_unrun.py-170-
    tests/test_unrun.py-171-
    tests/test_unrun.py-172-def _unrun_note(root):
    tests/test_unrun.py-173-    return root / FOLDER / factory.UNRUN

### Call 17

Command:
    cat templates/plan.md
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_round_gate.py")
    s = p.read_text()
    s = s.replace('''def loads(path: Path) -> set[str]:
        """The repo's Python files `path` imports or loads, by its repo path: each test helper it
        imports from `tests/`, and every one of those helpers' own, each `.py` it names by a `/`
        chain from the repo root, and each module of a loaded script it reaches as `sdlc.<module>` or
        `factory.<module>`."""''', '''def loads(path: Path, follow: tuple[str, ...] = ()) -> set[str]:
        """The repo's Python files `path` imports or loads, by its repo path: each test helper it
        imports from `tests/`, each `.py` it names by a `/` chain from the repo root, and each module
        of a loaded script it reaches as `sdlc.<module>` or `factory.<module>`; and the same of each
        helper in `follow`, the file's triggers. A helper it never follows is shared code, and what
        that helper loads is shared with it."""''')
    s = s.replace('''                    found.add(helper.relative_to(ROOT).as_posix())
                        todo.append(helper)''', '''                    rel = helper.relative_to(ROOT).as_posix()
                        found.add(rel)
                        if rel in follow:
                            todo.append(helper)''')
    s = s.replace('''            p for p in loads(ROOT / path) if p not in triggers and p not in round_gate.UNTRIGGERED''', '''            p
                for p in loads(ROOT / path, triggers)
                if p not in triggers and p not in round_gate.UNTRIGGERED''')
    s = s.replace('''    assert "scripts/retro.py" in loads(ROOT / "tests/test_retro.py")
        assert "plugins/factory/scripts/landing.py" in loads(ROOT / "tests/test_train.py")
        assert "tests/train_driver.py" in loads(ROOT / "tests/test_land.py")''', '''    assert "scripts/retro.py" in loads(ROOT / "tests/test_retro.py")
        assert "plugins/factory/scripts/landing.py" in loads(ROOT / "tests/test_train.py")
        assert "tests/train_driver.py" in loads(ROOT / "tests/test_land.py")''')
    s = s.replace('''    """The scan above finds each kind of load: a helper imported from `tests/` (and what it
        imports), a script named by its path, and a script's module reached by attribute."""''', '''    """The scan above finds each kind of load: a helper imported from `tests/` (and what a
        followed one imports, never an unfollowed one's), a script named by its path, and a script's
        module reached by attribute."""''')
    s = s.replace('''    assert loads(sample) == {''', '''    assert loads(sample, ("tests/train_driver.py",)) == {''')
    p.write_text(s)
    EOF
    grep -n "follow" tests/test_round_gate.py
Exit: 0
Output:
    152:def loads(path: Path, follow: tuple[str, ...] = ()) -> set[str]:
    156:    helper in `follow`, the file's triggers. A helper it never follows is shared code, and what
    177:                    if rel in follow:
    213:    followed one imports, never an unfollowed one's), a script named by its path, and a script's

### Call 19

Command:
    uv run --quiet --group dev pytest -q tests/test_round_gate.py -x
Exit: 2
Output:
    ==================================== ERRORS ====================================
    __________________ ERROR collecting tests/test_round_gate.py ___________________
    ImportError while importing test module '<path-to-clone>/.claude/worktrees/445-round-gates-skip-the-slow-scratch-repo-tests/tests/test_round_gate.py'.
    Hint: make sure your test modules/packages have valid Python names.
    Traceback:
    ../../../../../.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/importlib/__init__.py:90: in import_module
        return _bootstrap._gcd_import(name[level:], package, level)
               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    tests/test_round_gate.py:15: in <module>
        import round_gate
    E   ModuleNotFoundError: No module named 'round_gate'
    =========================== short test summary info ============================
    ERROR tests/test_round_gate.py
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    1 error in 0.08s

### Call 20

Command:
    uv run --quiet --group dev pytest -q tests/test_round_gate.py
Exit: 1
Output:
                "tests/train_driver.py",
                "tests/factory_helpers.py",
                "plugins/factory/scripts/factory.py",
                "scripts/closing.py",
                "plugins/factory/scripts/parking.py",
            }
    E       AssertionError: assert {'plugins/fac...pers.py', ...} == {'plugins/fac...in_driver.py'}
    E
    E         Extra items in the left set:
    E         'plugins/factory/scripts/landing.py'
    E         'plugins/factory/scripts/evidence.py'
    E         Use -v to get more diff

    tests/test_round_gate.py:225: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_round_gate.py::test_a_round_collects_a_files_tests_only_when_its_trigger_changed
    FAILED tests/test_round_gate.py::test_check_refuses_an_unknown_argument - Ass...
    FAILED tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named
    FAILED tests/test_round_gate.py::test_the_load_scan_can_fail - AssertionError...
    4 failed, 5 passed in 38.59s

### Call 21

Command:
    cat > /tmp/b445/loads.py <<'EOF'
    import sys
    sys.path.insert(0, "tests")
    import test_round_gate as t, round_gate as r
    for f, trig in r.TRIGGERS.items():
        print(f, sorted(p for p in t.loads(t.ROOT / f, trig) if p not in trig and p not in r.UNTRIGGERED))
    EOF
    uv run --quiet --group dev python /tmp/b445/loads.py
Exit: 0
Output:
    tests/test_train.py ['plugins/factory/scripts/evidence.py', 'plugins/factory/scripts/parking.py', 'scripts/closing.py', 'scripts/factory_records.py']
    tests/test_land.py ['plugins/factory/scripts/evidence.py', 'plugins/factory/scripts/holding.py', 'plugins/factory/scripts/parking.py', 'scripts/closing.py', 'scripts/factory_records.py', 'scripts/metrics.py', 'scripts/retro.py', 'tests/test
    tests/test_retro.py ['scripts/closing.py', 'scripts/factory_records.py', 'scripts/metrics.py']

### Call 22

Command:
    grep -n "retro\b\|retro\.\|nothing_local" tests/test_land.py | head; grep -n "evidence\.\|holding\.\|parking\.\|metrics\." tests/train_driver.py tests/in_process.py | head
Exit: 0
Output:
    246:    sdlc.retro._READERS[("x",)] = ({}, {})
    255:    assert sdlc._TRUNKS.get(Path("/nowhere")) is None and ("x",) not in sdlc.retro._READERS
    5883:    repo's scan (`tests/test_nothing_local.py`'s `forbidden()`) finds nothing in the record."""
    5898:    scan = _load("nothing_local_for_land", ROOT / "tests" / "test_nothing_local.py")
    tests/train_driver.py:43:        "\n## Evidence\n$ true\nexit: 0\n" if role in factory.evidence.RUNS_THE_CHANGE else ""

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_round_gate.py")
    s = p.read_text()
    old_local = s[s.index("def _local("):s.index("def _paths_named(")]
    s = s.replace(old_local, '''def _local(name: str, tests: Path) -> Path | None:
        """The test helper module `name` imports, when it is one of `tests`."""
        found = tests / f"{name}.py"
        return found if found.is_file() else None


    ''')
    s = s.replace('''def loads(path: Path, follow: tuple[str, ...] = ()) -> set[str]:''', '''def loads(path: Path, follow: tuple[str, ...] = (), tests: Path = TESTS) -> set[str]:''')
    s = s.replace('''                helper = _local(name)
                    if helper:
                        rel = helper.relative_to(ROOT).as_posix()''', '''                helper = _local(name, tests)
                    if helper:
                        rel = f"tests/{helper.name}"''')
    start = s.index("def test_the_load_scan_can_fail")
    s = s[:start] + '''def test_the_load_scan_can_fail(tmp_path) -> None:
        """The scan above finds each kind of load: a helper imported from `tests/` (and what a
        followed one imports, never an unfollowed one's), a script named by its path, and a script's
        module reached by attribute."""
        (tmp_path / "helper_a.py").write_text("from helper_b import x\\nfactory.parking\\n", "utf-8")
        (tmp_path / "helper_b.py").write_text("sdlc.metrics\\n", encoding="utf-8")
        sample = tmp_path / "test_sample.py"
        sample.write_text(
            "import helper_a\\n"
            'mod = _load("x", ROOT / "plugins" / "factory" / "scripts" / "factory.py")\\n'
            "def test_x():\\n"
            "    sdlc.closing.cmd_close\\n",
            encoding="utf-8",
        )
        assert loads(sample, ("tests/helper_a.py",), tmp_path) == {
            "tests/helper_a.py",
            "tests/helper_b.py",
            "plugins/factory/scripts/factory.py",
            "scripts/closing.py",
            "plugins/factory/scripts/parking.py",
        }
        assert "scripts/metrics.py" in loads(sample, ("tests/helper_a.py", "tests/helper_b.py"), tmp_path)
    '''
    p.write_text(s)
    EOF
    tail -30 tests/test_round_gate.py | head -8
Exit: 0
Output:
            for path, triggers in round_gate.TRIGGERS.items()
        }
        assert unnamed == {path: [] for path in round_gate.TRIGGERS}
        assert "scripts/retro.py" in loads(ROOT / "tests/test_retro.py")
        assert "plugins/factory/scripts/landing.py" in loads(ROOT / "tests/test_train.py")
        assert "tests/train_driver.py" in loads(ROOT / "tests/test_land.py")

### Call 24

Command:
    uv run --quiet --group dev pytest -q tests/test_round_gate.py
Exit: 0
Output:
    .........                                                                [100%]
    9 passed in 29.02s

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_round_gate.py")
    s = p.read_text()
    old = '''    for left in every - narrowed:
            assert left.split("::")[1].split("[")[0] in takes or "tmp_path" not in takes, left
        assert not any(t.split("::")[1].split("[")[0] in takes for t in narrowed)
    '''
    new = '''    named = {t: t.split("::")[1].split("[")[0] for t in every}
        assert {t for t in every if named[t] in takes} <= every - narrowed, "each tmp_path test goes"
        assert not [t for t in narrowed if named[t] in takes], "and no kept test takes tmp_path"
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --quiet --group dev pytest -q tests/test_round_gate.py --durations=5
Exit: 0
Output:
    .........                                                                [100%]
    ============================= slowest 5 durations ==============================
    1.04s call     tests/test_round_gate.py::test_a_round_collects_a_files_tests_only_when_its_trigger_changed
    0.66s call     tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named
    0.01s call     tests/test_round_gate.py::test_check_refuses_an_unknown_argument

    (2 durations < 0.005s hidden.  Use -vv to show these durations.)
    9 passed in 39.31s

### Call 26

Command:
    SDLC_CHANGED=README.md uv run --quiet --group dev pytest --co -q --round -p no:cacheprovider | tail -1
Exit: 0
Output:
    6140/6949 tests collected (809 deselected) in 8.20s

### Call 27

Command:
    /bin/bash -c 'set -euo pipefail; round=(); echo "[$BASH_VERSION]" a ${round[@]+"${round[@]}"} b; round=(--round); echo a ${round[@]+"${round[@]}"} b'
Exit: 0
Output:
    [3.2.57(1)-release] a b
    a --round b

### Call 28

Command:
    uv run --quiet --group dev pytest -q tests/test_prompt_paths.py::test_the_guard_finds_an_exposed_assertion
Exit: 1
Output:
                encoding="utf-8",
            )
            found = [(word, "unpathed(" in right) for _, word, right in _guards(sample)]
    >       assert found == [
                ("later", False),
                ("2026-12-10-1", False),
                ("later", True),
                ("sooner", False),
                ("soon", False),
                ("soon", True),
            ]
    E       AssertionError: assert [('later', Fa...later', True)] == [('later', Fa...'soon', True)]
    E
    E         Right contains 3 more items, first extra item: ('sooner', False)
    E         Use -v to get more diff

    tests/test_prompt_paths.py:118: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompt_paths.py::test_the_guard_finds_an_exposed_assertion
    1 failed in 0.08s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompt_paths.py")
    s = p.read_text()
    old_names = '''# The names a test gives an agent's prompt.
    PROMPT_NAMES = {"prompt", "prompts", "told"}
    '''
    new_names = '''# The names a test gives an agent's prompt.
    PROMPT_NAMES = {"prompt", "prompts", "told"}
    # The names that hold prompts only where a test fills them with one (`_held()`): elsewhere they
    # hold a path, a call's arguments or an environment (nit 2026-12-18-13).
    HOLDER_NAMES = {"seen", "sent"}
    '''
    assert old_names in s
    s = s.replace(old_names, new_names)
    old = s[s.index("def _guards("):s.index("def test_no_prompt_assertion_guards")]
    new = '''def _held(node: ast.AST) -> set[str]:
        """The `HOLDER_NAMES` that `node`, nested functions included, fills with an agent's prompt:
        appends the value after `-p` to (`seen.append(argv[argv.index("-p") + 1])`)."""
        return {
            n.func.value.id
            for n in ast.walk(node)
            if isinstance(n, ast.Call)
            and isinstance(n.func, ast.Attribute)
            and n.func.attr == "append"
            and isinstance(n.func.value, ast.Name)
            and n.func.value.id in HOLDER_NAMES
            and any(isinstance(c, ast.Constant) and c.value == "-p" for a in n.args for c in ast.walk(a))
        }


    def _givers(tree: ast.Module) -> set[str]:
        """The module's helpers that fill a holder with prompts and return it (`_prompts()`)."""
        return {
            n.name
            for n in tree.body
            if isinstance(n, ast.FunctionDef)
            and any(
                isinstance(r, ast.Return) and isinstance(r.value, ast.Name) and r.value.id in _held(n)
                for r in ast.walk(n)
            )
        }


    def _prompt_names(node: ast.AST, givers: set[str]) -> set[str]:
        """The names holding a prompt in the top-level statement `node`: `PROMPT_NAMES`, the holders
        it fills itself, and those it takes from a call to one of `givers`."""
        taken = set()
        for n in ast.walk(node):
            targets = n.targets if isinstance(n, ast.Assign) else [n.target] if isinstance(n, ast.AnnAssign) else []
            value = getattr(n, "value", None)
            if isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id in givers:
                taken |= {t.id for t in targets if isinstance(t, ast.Name) and t.id in HOLDER_NAMES}
        return PROMPT_NAMES | _held(node) | taken


    def _guards(path: Path) -> list[tuple[int, str, str]]:
        """Each `<word> not in <prompt>` in `path` whose word a slug could hold: its line, its word
        and the prompt's expression. A word is a string literal or a module constant naming one; a
        prompt is any name `_prompt_names()` gives for the top-level statement it is in."""
        tree = ast.parse(path.read_text(encoding="utf-8"))
        consts = {
            t.id: n.value.value
            for n in tree.body
            if isinstance(n, ast.Assign) and isinstance(n.value, ast.Constant)
            for t in n.targets
            if isinstance(t, ast.Name) and isinstance(n.value.value, str)
        }
        givers = _givers(tree)
        found = []
        for top in tree.body:
            prompts = _prompt_names(top, givers)
            for node in ast.walk(top):
                if not isinstance(node, ast.Compare):
                    continue
                left = node.left
                for op, right in zip(node.ops, node.comparators, strict=True):
                    if isinstance(op, ast.NotIn):
                        word = (
                            left.value
                            if isinstance(left, ast.Constant)
                            else consts.get(left.id)
                            if isinstance(left, ast.Name)
                            else None
                        )
                        names = {n.id for n in ast.walk(right) if isinstance(n, ast.Name)}
                        if isinstance(word, str) and SLUG_WORD.fullmatch(word) and names & prompts:
                            found.append((node.lineno, word, ast.unparse(right)))
                    left = right
        return found


    '''
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --quiet --group dev ruff format tests/test_prompt_paths.py tests/test_round_gate.py tests/round_gate.py tests/conftest.py && uv run --quiet --group dev pytest -q tests/test_prompt_paths.py
Exit: 0
Output:
    2 files reformatted, 2 files left unchanged
    ...                                                                      [100%]
    3 passed in 2.33s
    [This command modified 2 files you've previously read: tests/test_round_gate.py, tests/test_prompt_paths.py. Call Read before editing.]

### Call 30

Command:
    sh -c 'grep -qx '"'"'round_check = "./check.sh --round"'"'"' .sdlc/config.toml' && sh -c 'test "$(grep -c '"'"'pytest -q'"'"' check.sh)" = 1 && grep -q '"'"'pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round\[@\]+"${round\[@\]}"}$'"'"' check.sh' && echo both-pass
Exit: 0
Output:
    both-pass

### Call 31

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    412 files already formatted

### Call 32

Command:
    SDLC_CHANGED=README.md uv run --quiet --group dev pytest -q -n 2 --dist worksteal --round tests/test_retro.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 64%]
    .......................................                                  [100%]
    111 passed in 0.64s

### Call 33

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 445
Exit: 1
Output:
    E         uv run --quiet --group dev ruff format --check .
    E         # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate. The
    E         # tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many workers as
    E         # the share of the machine a gate gives in `SDLC_CPUS`, else one per core, with `worksteal`, so a
    E         # worker that runs out takes queued tests from a busy one. The summary's `skipped` count is
    E         # expected: the pairs of board states that can't overlap, and the `browser` tests on a machine
    E         # without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason.
    E         uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" --dist worksteal ${round[@]+"${round[@]}"}
    E         # The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    E         # optional factory is a plugin of its own.
    E         claude plugin validate --strict .
    E         claude plugin validate --strict plugins/factory
    E
    E       assert False
    E        +  where False = any(<generator object test_check_sh_takes_the_share.<locals>.<genexpr> at 0x111636f60>)

    tests/test_hand_gate.py:1273: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_hand_gate.py::test_check_sh_takes_the_share - AssertionErro...
    1 failed, 6872 passed, 76 skipped in 447.24s (0:07:27)

### Call 34

Command:
    uv run --quiet --group dev pytest -q tests/test_hand_gate.py::test_check_sh_takes_the_share tests/test_round_gate.py tests/test_prompt_paths.py
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 4.22s

### Call 35

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    413 files already formatted

### Call 36

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M .sdlc/config.toml
     M check.sh
     M docs/CONTRIBUTING.md
     M tests/conftest.py
     M tests/test_hand_gate.py
     M tests/test_prompt_paths.py
    ?? .sdlc/work/445-round-gates-skip-the-slow-scratch-repo-tests/
    ?? tests/round_gate.py
    ?? tests/test_round_gate.py
    549dc34f File 2026-12-18-15

## Run 2

Session: d3f0beb1-57cd-427b-97a6-8bcf08cb2ae6
Task: mend
Replaced: 34d54bd3c28a00fb

### Call 1

Command:
    git diff --stat; grep -n "def test_\|def loads\|def _local" tests/test_round_gate.py
Exit: 0
Output:
     .sdlc/config.toml          |   4 ++
     check.sh                   |  14 ++++-
     docs/CONTRIBUTING.md       |  14 +++++
     tests/conftest.py          |  24 +++++++++
     tests/test_hand_gate.py    |   8 ++-
     tests/test_prompt_paths.py | 129 +++++++++++++++++++++++++++++++++++++--------
     6 files changed, 169 insertions(+), 24 deletions(-)
    28:def test_left_out_with_no_changed_paths_given_is_nothing() -> None:
    33:def test_left_out_is_every_file_none_of_whose_triggers_changed() -> None:
    64:def test_left_out_matches_whole_paths_only() -> None:
    70:def test_deselect_drops_only_the_tmp_path_tests_of_a_left_out_file() -> None:
    109:def test_a_round_collects_a_files_tests_only_when_its_trigger_changed() -> None:
    129:def test_check_refuses_an_unknown_argument() -> None:
    139:def test_every_trigger_path_exists() -> None:
    149:def _local(name: str, tests: Path) -> Path | None:
    165:def loads(path: Path, follow: tuple[str, ...] = (), tests: Path = TESTS) -> set[str]:
    208:def test_every_load_of_a_left_out_file_is_named() -> None:
    226:def test_the_load_scan_can_fail(tmp_path) -> None:
    236:        "def test_x():\n"

### Call 2

Command:
    SDLC_CHANGED=README.md uv run --quiet --group dev pytest --co -q --round -p no:cacheprovider
Exit: 0
Output:
    tests/test_acceptance.py::test_checks_lists_and_runs_nothing
    tests/test_acceptance.py::test_checks_is_allowed_and_accept_never_is
    tests/test_acceptance.py::test_accept_passes_and_fails_by_exit_code
    tests/test_acceptance.py::test_accept_times_out
    tests/test_acceptance.py::test_accept_fails_a_check_that_dirties_the_tree
    tests/test_acceptance.py::test_accept_leaves_work_already_uncommitted_alone
    tests/test_acceptance.py::test_accept_runs_from_the_checkout_root
    tests/test_acceptance.py::test_accept_with_no_file_passes
    tests/test_acceptance.py::test_accept_refuses_a_bad_file
    tests/test_acceptance.py::test_accept_judges_each_check_on_its_own_changes
    tests/test_acceptance.py::test_a_timed_out_checks_output_is_text
    tests/test_acceptance.py::test_a_check_reading_stdin_gets_nothing_and_never_waits
    tests/test_adoption.py::test_a_change_closing_an_issue_lands_with_its_closes_line
    tests/test_adoption.py::test_a_repo_moved_off_the_old_folder_numbers_on_from_its_history
    tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[main]
    tests/test_adoption.py::test_a_bare_repo_runs_a_change_from_new_to_close[master]
    tests/test_adoption.py::test_a_bare_repo_files_a_bug_and_closes_the_change_that_fixes_it
    tests/test_adoption.py::test_a_bare_repo_releases_and_publishes_what_it_closed[main]
    ...
    </persisted-output>

### Call 3

Command:
    tail -1 <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-445-round-gates-skip-the-slow-scratch-repo-tests/d3f0beb1-57cd-427b-97a6-8bcf08cb2ae6/tool-results/bt75tseig.txt
Exit: 0
Output:
    6140/6949 tests collected (809 deselected) in 1.55s

