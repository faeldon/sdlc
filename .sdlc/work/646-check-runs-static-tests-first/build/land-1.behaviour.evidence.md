# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0d5a57af-fa35-4906-965c-1b9d709677c2
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/646-check-runs-static-tests-first; ls .sdlc/work/646-check-runs-static-tests-first; cat .sdlc/work/646-check-runs-static-tests-first/intent.md; ls .sdlc/work/646-check-runs-static-tests-first/build; git diff 7bbe9b72ca90cafb60a8a7d7becd285e23a19cd6...HEAD --stat
Exit: 0
Output:
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  69 ++
     .../runs/machine-waits.jsonl                       |  17 +
     .../646-check-runs-static-tests-first/runs/owed.md |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   2 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-security.sessions                |   2 +
     .../runs/reviewer-test.sessions                    |   2 +
     .../runs/session-start.jsonl                       |  13 +
     .../646-check-runs-static-tests-first/runs/step.md |   6 +
     AGENTS.md                                          |   1 +
     check.sh                                           |  29 +-
     docs/CONTRIBUTING.md                               |  13 +-
     tests/conftest.py                                  |  46 +-
     tests/static_gate.py                               |  50 ++
     tests/test_round_gate.py                           |  72 +-
     tests/test_static_gate.py                          | 116 +++
     50 files changed, 2254 insertions(+), 27 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/646-check-runs-static-tests-first; git diff 7bbe9b72ca90cafb60a8a7d7becd285e23a19cd6...HEAD -- check.sh tests/conftest.py tests/static_gate.py; cat .sdlc/work/646-check-runs-static-tests-first/build/land-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: hooks (1), skills (9)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/646-check-runs-static-tests-first/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/646-check-runs-static-tests-first; time uv run --quiet --group dev pytest -q -p no:cacheprovider --static 2>&1 | tail -5; echo exit $?; uv run --quiet --group dev pytest -q -p no:cacheprovider --static --rest 2>&1 | tail -3; uv run --quiet --group dev pytest -q tests/test_static_gate.py tests/test_round_gate.py -p no:cacheprovider -n 2 2>&1 | tail -4; git status --short | head
Exit: 0
Stages: 0 0
Output:
    ........                                                                 [100%]
    8 passed, 724 deselected in 1.80s
    uv run --quiet --group dev pytest -q -p no:cacheprovider --static 2>&1  1.36s user 0.47s system 94% cpu 1.941 total
    tail -5  0.00s user 0.00s system 0% cpu 1.941 total
    exit 0


    no tests ran in 0.08s
    tests/test_static_gate.py:80: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_static_gate.py::test_the_set_passes_within_its_budget - Ass...
    1 failed, 78 passed in 12.51s
     M .sdlc/work/646-check-runs-static-tests-first/runs/land-step.md
     M .sdlc/work/646-check-runs-static-tests-first/runs/land-times.jsonl
     M .sdlc/work/646-check-runs-static-tests-first/runs/machine-use.jsonl
     M .sdlc/work/646-check-runs-static-tests-first/runs/reviewer-behaviour.sessions
     M .sdlc/work/646-check-runs-static-tests-first/runs/session-start.jsonl
    ?? .sdlc/work/646-check-runs-static-tests-first/build/land-1.gate.md

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/646-check-runs-static-tests-first; uv run --quiet --group dev pytest -q tests/test_static_gate.py -p no:cacheprovider 2>&1 | tail -4; uv run --quiet --group dev pytest -q -p no:cacheprovider --static --rest 2>&1 | head -8; sed -n 60,85p tests/test_static_gate.py
Exit: 0
Output:
    def test_static_collects_exactly_the_set() -> None:
        """`--static` keeps every id `STATIC` names, and nothing else."""
        run = _pytest("--static", "--collect-only")
        assert run.returncode == 0, run.stdout + run.stderr
        collected = [line for line in run.stdout.splitlines() if "::" in line]
        assert sorted(collected) == sorted(static_gate.STATIC), run.stdout


    def test_the_set_passes_within_its_budget() -> None:
        """The set's run passes, and pytest's own time for it stays under `BUDGET_S`."""
        run = _pytest("--static")
        assert run.returncode == 0, run.stdout + run.stderr
        [took] = re.findall(r"(\d+) passed(?:, \d+ deselected)? in ([\d.]+)s", run.stdout)
        assert int(took[0]) == len(static_gate.STATIC), run.stdout
        assert float(took[1]) < static_gate.BUDGET_S, run.stdout


    @pytest.mark.parametrize("other", ["--round", "--rest", "--failed"])
    def test_static_with_another_selection_is_a_usage_error(other: str) -> None:
        """`--static` picks its own tests: never beside `--round`, `--rest` or `--failed`."""

