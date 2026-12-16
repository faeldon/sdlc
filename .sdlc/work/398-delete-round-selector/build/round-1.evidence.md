# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 41e1ed27-f9d0-4d09-b7ba-fa80587cb298
Task: build

### Call 1

Command:
    ls .sdlc/work/398-delete-round-selector && cat .sdlc/work/398-delete-round-selector/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    and why it stays, `set -euo pipefail`, the `cd` to its own folder and `exec ./check.sh`: no test
    of `SDLC_CHANGED` or `SDLC_FORK`, no ruff of its own, no selector call. In `.sdlc/config.toml`,
    remove the `round_check` line with its two comment lines and the two `sensitive` entries, and
    reword and rewrap the `[review]` comment, whose second line names "the round check and its
    selector". In `.sdlc/SDLC.md`, rewrite the two sentences under *The gate and the slow gate* that
    describe `./round-check.sh` and the selector's picks, keeping the block this repo's own answer
    under the guide's heading. In `tests/test_windows.py`, take the two scripts out of the list. Move
    the assertion that `check.sh` is on this repo's `[review] sensitive` into
    `tests/test_factory_depth.py`, beside its test of this repo's own list.

    Run `./check.sh` for the whole suite; the trial deletion on 2026-12-16 broke only the seven
    `tests/test_windows.py` tests that open the two deleted scripts. Take the before figures for
    `notes.md` from the table above, and the after figure from a `factory.py check` run on the
    finished build.

    Nits taken in: 2026-12-14-26.
    ?? .sdlc/work/398-delete-round-selector/
    16990311 File 2026-12-16-7
    a719552c Close 396-spawn-git-in-tests
    ad90d766 Start git by posix_spawn in the test harness on macOS

### Call 2

Command:
    cat round-check.sh && ls -l round-check.sh && cat .sdlc/config.toml && grep -n "round" .sdlc/SDLC.md tests/test_windows.py tests/test_factory_depth.py && sed -n '$(( $(wc -l < tests/test_round_tests.py) - 40 )),$p' tests/test_round_tests.py | head -0; tail -40 tests/test_round_tests.py; ls .sdlc/work/398-delete-round-selector/runs
Exit: 0
Output:
        assert code == 0 and log == [
            "uv run --quiet --script .sdlc/round-tests.py",
            "uv run --quiet --group dev pytest -q -n 2 --dist worksteal "
            "tests/test_a.py tests/test_b.py",
            "claude plugin validate --strict .",
            "claude plugin validate --strict plugins/factory",
        ], log


    # ---------------------------------------------------------------- this repo's config (R9)


    def test_this_repo_sets_and_guards_its_round_check() -> None:
        """R9: the config names the round check, and both its files are reviewed as sensitive."""
        config = tomllib.loads((ROOT / ".sdlc" / "config.toml").read_text(encoding="utf-8"))
        assert config["commands"]["round_check"] == "./round-check.sh"
        sensitive = config["review"]["sensitive"]
        assert {"check.sh", "round-check.sh", ".sdlc/round-tests.py"} <= set(sensitive)
    builder.sessions
    machine-use.jsonl

### Call 3

Command:
    sed -n 55,85p .sdlc/SDLC.md && sed -n 30,60p tests/test_windows.py && grep -n "sensitive\|this repo\|^def test\|^import\|^from\|^ROOT\|^REPO" tests/test_factory_depth.py | head -40 && grep -rn "round-tests\|round-corpus\|test_round_tests" --exclude-dir=.git . | grep -v "^./.sdlc/retros\|^./.sdlc/work/398-delete-round-selector" | grep -v "^./tests/test_round_tests.py\|^./.sdlc/round-" | head -30
Exit: 0
Output:
    tests/test_round_tests.py:1056:    picked = set(rounds.select_names(ROOT, {name})) - {"tests/test_round_tests.py"}
    tests/test_round_tests.py:1364:    picked = set(picked) - {"tests/test_round_tests.py"}
    tests/test_round_tests.py:1429:CORPUS_SCRIPT = ROOT / ".sdlc" / "round-corpus.py"
    tests/test_round_tests.py:1537:  *round-tests.py*) printf '%s\\n' tests/test_a.py tests/test_b.py ;;
    tests/test_round_tests.py:1596:        "uv run --quiet --script .sdlc/round-tests.py",
    tests/test_round_tests.py:1603:    code, log = _run(here, {**env, "SDLC_CHANGED": "README.md", "FAIL_ON": "round-tests",
    tests/test_round_tests.py:1605:    assert code == 5 and log == ["uv run --quiet --script .sdlc/round-tests.py"], log
    tests/test_round_tests.py:1625:        "uv run --quiet --script .sdlc/round-tests.py",
    tests/test_round_tests.py:1641:    assert {"check.sh", "round-check.sh", ".sdlc/round-tests.py"} <= set(sensitive)
    tests/test_windows.py:47:    REPO / ".sdlc" / "round-tests.py",
    tests/test_windows.py:48:    REPO / ".sdlc" / "round-corpus.py",
    tests/fixtures/evidence-327-behaviour.md:3:- CHANGE: .sdlc/round-tests.py:316: rule (e) misses `tests/test_autopilot.py`, which starts `factory.py` as a process (`[factory.sys.executable, str(factory.FACTORY_SCRIPT), "autopilot", *args]` at
    tests/fixtures/evidence-327-behaviour.md:14:**Tests.** `tests/test_round_tests.py` passes, 30 tests. For the suite, I relied on the gate record `build/round-1.gate.md`: PASS, `./round-check.sh`, round scope. I didn't run the gate or the who
    tests/fixtures/evidence-327-behaviour.md:22:s=importlib.util.spec_from_file_location("r", ".sdlc/round-tests.py"); r=importlib.util.module_from_spec(s); s.loader.exec_module(r)
    tests/fixtures/evidence-327-behaviour.md:33:$ cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && SDLC_CHANGED=plugins/factory/scripts/factory.py SDLC_FORK=HEAD python3 .sdlc/round-tests.py
    tests/fixtures/evidence-327-behaviour.md:35:$ cd <path-to-clone>/.claude/worktrees/327-round-selector-runs-script && uv run --quiet --group dev pytest -q tests/test_round_tests.py
    tests/fixtures/evidence-327-behaviour.evidence.md:33:     M .sdlc/round-tests.py
    tests/fixtures/evidence-327-behaviour.evidence.md:34:     M tests/test_round_tests.py
    tests/fixtures/evidence-327-behaviour.evidence.md:59:    ceefe844ebc2f959e33e1c5b0ba9f9c8ac5d01ecb213bec30f30dc396ca5d775  .sdlc/round-tests.py
    tests/fixtures/evidence-327-behaviour.evidence.md:60:    391302ac9334ad476b77b5ce9b83e7b08c8dcc8ae3b470a8323216e43c0c1d1d  tests/test_round_tests.py

### Call 4

Command:
    grep -rln "round-check\|round_tests\|round-corpus" --exclude-dir=.git --exclude-dir=retros . | grep -v "work/398-delete-round-selector"; cat check.sh; sed -n 88,123p tests/test_factory_depth.py
Exit: 0
Output:
            "plugins/factory/scripts/landing.py",
            "plugins/factory/scripts/autopilot.py",
        ]
        scripts = ["scripts/sdlc.py", "plugins/factory/scripts/factory.py"]
        for path in (*modules, *scripts):
            assert (ROOT / path).exists(), path
        for n, path in enumerate(modules):
            root = _change(tmp_path / f"module-{n}", config=config)
            _touch(root, path)
            _build_report(root, 1)
            out = _verdicts(root, capsys)
            assert out["depth"] == "full" and path in out["sensitive"], (path, out)
        for n, path in enumerate(scripts):
            root = _change(tmp_path / f"script-{n}", config=config)
            _touch(root, path)
            _build_report(root, 1)
            out = _verdicts(root, capsys)
            assert out["depth"] == "light" and not out["sensitive"], (path, out)
        risky = sdlc.risk_paths([*modules, *scripts], sensitive)
        assert risky == modules, risky

### Call 5

Command:
    rm .sdlc/round-tests.py .sdlc/round-corpus.py .sdlc/round-corpus.json tests/test_round_tests.py && git status --short
Exit: 0
Output:
     D .sdlc/round-corpus.json
     D .sdlc/round-corpus.py
     D .sdlc/round-tests.py
     D tests/test_round_tests.py
    ?? .sdlc/work/398-delete-round-selector/

### Call 6

Command:
    cp .sdlc/config.toml /tmp/398-config.bak && grep -v '^  "check.sh",$' /tmp/398-config.bak > .sdlc/config.toml && uv run --group dev pytest -q tests/test_factory_depth.py::test_the_gate_itself_is_reviewed_in_depth 2>&1 | tail -3; cp /tmp/398-config.bak .sdlc/config.toml && git diff --stat .sdlc/config.toml
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_the_gate_itself_is_reviewed_in_depth
    1 failed in 3.81s
     .sdlc/config.toml | 9 ++-------
     1 file changed, 2 insertions(+), 7 deletions(-)

### Call 7

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py tests/test_windows.py tests/test_defaults.py
Exit: 0
Output:
    ........................................................................ [ 15%]
    ........................................................................ [ 31%]
    ........................................................................ [ 47%]
    ........................................................................ [ 63%]
    ........................................................................ [ 79%]
    ........................................................................ [ 94%]
    .......................                                                  [100%]
    455 passed in 29.47s

### Call 8

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/398-delete-round-selector/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py accept 398 --help 2>&1 | head -5
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

### Call 10

Command:
    uv run --quiet --script scripts/sdlc.py accept 398
Exit: 0
Output:
          "command": "! grep -q 'round-tests.py\\|round-corpus.py' tests/test_windows.py",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The process doc says a build round's gate is check.sh",
          "command": "! grep -q 'round-check\\|round-tests' .sdlc/SDLC.md && tr -s '[:space:]' ' ' < .sdlc/SDLC.md | grep -qF \"A factory build round's gate is \\`./check.sh\\` too\"",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 11

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 398
Exit: 1
Output:
            """R7: a per-command session's Bash timeouts are the host's own (or the tool's defaults) plus
            `COMMAND_WAIT`, so a command that waits for its slot never has less time to run than it had."""
            root = _pool(tmp_path, monkeypatch)
            for name, value in host.items():
                monkeypatch.setenv(name, value)
            calls = _real_session(monkeypatch)
            with factory.agent_hold(root, factory.load_config(root)[0]["machine"], NAME):
                factory._claude(["claude", "-p", "x"], root)
            env = calls[0]["env"]
    >       assert (env["BASH_DEFAULT_TIMEOUT_MS"], env["BASH_MAX_TIMEOUT_MS"]) == told
    E       AssertionError: assert ('420000', '1200000') == ('420000', '900000')
    E
    E         At index 1 diff: '1200000' != '900000'
    E         Use -v to get more diff

    tests/test_machine.py:2425: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host0-told0]
    FAILED tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait[host2-told2]
    2 failed, 6292 passed, 62 skipped in 460.22s (0:07:40)

### Call 12

Command:
    env | grep BASH_.*TIMEOUT; cd <path-to-clone>/.claude/worktrees/398-delete-round-selector && git diff --stat HEAD -- tests/test_machine.py plugins/
Exit: 0
Output:
    (eval):1: no matches found: BASH_.*TIMEOUT

### Call 13

Command:
    printenv | grep -i timeout
Exit: 0
Output:
    BASH_DEFAULT_TIMEOUT_MS=420000
    BASH_MAX_TIMEOUT_MS=900000

### Call 14

Command:
    env -u BASH_DEFAULT_TIMEOUT_MS -u BASH_MAX_TIMEOUT_MS uv run --group dev pytest -q tests/test_machine.py::test_a_sessions_bash_timeouts_make_room_for_the_wait
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 0.49s

### Call 15

Command:
    git status --short && git ls-files -s round-check.sh && ls -l round-check.sh
Exit: 0
Output:
     M .sdlc/SDLC.md
     M .sdlc/config.toml
     D .sdlc/round-corpus.json
     D .sdlc/round-corpus.py
     D .sdlc/round-tests.py
     M round-check.sh
     M tests/test_factory_depth.py
     D tests/test_round_tests.py
     M tests/test_windows.py
    ?? .sdlc/work/398-delete-round-selector/
    100755 e2ca57723843b931d9861d73fcd7c4a10ce70903 0	round-check.sh
    -rwxr-xr-x@ 1 jafaeldon  staff  365 Dec 16 11:06 round-check.sh

