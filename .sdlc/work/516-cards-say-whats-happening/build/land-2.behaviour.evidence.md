# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 84035399-a7a8-4069-9d2e-7eecd0d91c60
Task: land-review

### Call 1

Command:
    ls .sdlc/work/516-cards-say-whats-happening .sdlc/work/516-cards-say-whats-happening/build .sdlc/work/516-cards-say-whats-happening/reviews/* ; git log --oneline bb1d85b2c6cde83bdd6f26366e223088db4f6121..HEAD; git diff --stat bb1d85b2c6cde83bdd6f26366e223088db4f6121...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
     plugins/factory/README.md                          |    8 +-
     plugins/factory/prompts/orienting.md               |    9 +-
     plugins/factory/scripts/factory.py                 |   17 +-
     plugins/factory/scripts/train.py                   |    7 +-
     scripts/board.html                                 |   69 +-
     scripts/board.py                                   |   74 +-
     scripts/closing.py                                 |   51 +-
     scripts/run_records.py                             |   86 +-
     scripts/sdlc.py                                    |   52 +-
     skills/close/SKILL.md                              |   17 +-
     tests/test_adoption.py                             |    1 +
     tests/test_autopilot.py                            |   24 +
     tests/test_board.py                                |  285 ++
     tests/test_config_resolution.py                    |   32 +
     tests/test_deploy.py                               |  171 +-
     tests/test_modules.py                              |   45 +
     tests/test_status.py                               |   21 +
     tests/test_train.py                                |   47 +
     92 files changed, 7091 insertions(+), 119 deletions(-)
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/.sdlc/work/516-cards-say-whats-happening && cat checks.md decisions.md build/land-2.md reviews/land-1/behaviour.md; ls build/*gate*; head -30 build/patch-1.gate.md
Exit: 0
Output:
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 235.3
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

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

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/516-cards-say-whats-happening && ls -la /tmp/beh516/ 2>&1; git status --short | head; git rev-parse HEAD; ls .sdlc/work/516-cards-say-whats-happening/build/ | grep gate; grep -n "def \(repo\|host\)\b\|^def \(run\|sh\|git\)\b" tests/test_deploy.py | head -20
Exit: 0
Output:
    total 8
    drwxr-xr-x@   4 jafaeldon  wheel    128 Dec 22 05:57 .
    drwxrwxrwt  431 root       wheel  13792 Dec 22 06:34 ..
    -rw-r--r--@   1 jafaeldon  wheel   2873 Dec 22 05:57 e2e.py
    drwx------@   4 jafaeldon  wheel    128 Dec 22 05:57 tmpu1y43ez8
     M .sdlc/work/516-cards-say-whats-happening/build/land-accept.md
     M .sdlc/work/516-cards-say-whats-happening/runs/costs.jsonl
     M .sdlc/work/516-cards-say-whats-happening/runs/land-step.md
     M .sdlc/work/516-cards-say-whats-happening/runs/land-times.jsonl
     M .sdlc/work/516-cards-say-whats-happening/runs/machine-use.jsonl
     M .sdlc/work/516-cards-say-whats-happening/runs/machine-waits.jsonl
     M .sdlc/work/516-cards-say-whats-happening/runs/reviewer-behaviour.sessions
     M .sdlc/work/516-cards-say-whats-happening/runs/reviewer-code.sessions
     M .sdlc/work/516-cards-say-whats-happening/runs/reviewer-docs.sessions
     M .sdlc/work/516-cards-say-whats-happening/runs/reviewer-security.sessions
    0081dac73d78274311ad44503fa2dad970256751
    patch-1.gate.md
    round-1.gate.md

### Call 4

Command:
    git diff bb1d85b2c6cde83bdd6f26366e223088db4f6121...HEAD -- scripts plugins skills | head -400; grep -n "^def \|^class " tests/test_deploy.py | head -30
Exit: 0
Output:
    118:def test_runs_once_from_main_after_the_push_and_before_the_cleanup(
    146:def test_a_change_cannot_turn_on_its_own_deploy(tmp_path, capsys, monkeypatch) -> None:
    158:def _stopped(code: int | None, line: str, stdout=(), stderr=()) -> dict:
    181:def test_the_marker_is_only_a_line(code, stdout, stderr, want) -> None:
    191:def test_the_tail_is_kept_and_bounded() -> None:
    214:def test_a_handover_exit_is_waiting(tmp_path, monkeypatch, command, handover, state) -> None:
    235:def _waiting(stdout: str, stderr: str = "", code: int = 77) -> dict:
    240:def test_only_a_waiting_deploy_reads_its_command() -> None:
    289:def test_the_record_holds_only_deploying_or_stopped(
    317:def _handover(tmp_path: Path) -> tuple[str, Path]:
    326:def test_a_waiting_deploy_lands_and_holds_the_next_close(tmp_path, capsys, monkeypatch) -> None:
    374:def test_a_change_cannot_turn_on_its_own_handover(tmp_path, capsys, monkeypatch) -> None:
    393:def test_a_hung_deploy_and_what_it_started_are_ended(tmp_path, capsys, monkeypatch) -> None:
    417:def _alive(pid: int) -> bool:
    431:def test_the_deploy_starts_in_a_group_of_its_own(tmp_path, monkeypatch, name) -> None:
    483:def test_a_refused_push_never_runs_the_deploy(tmp_path, capsys, monkeypatch) -> None:
    505:def test_a_deploy_that_cannot_start_is_stopped_with_why(tmp_path, capsys, monkeypatch, how) -> None:
    546:def _owe(root: Path, change: str, entry: dict | None) -> None:
    551:def _lock_file(root: Path, branch: str) -> Path:
    555:def _held(root: Path, branch: str):

### Call 5

Command:
    uv run --group dev python /tmp/beh516/e2e.py "$PWD"
Exit: 0
Output:
    ■ Ready: 0

    ■ Landing: 1
        002  two                          → /sdlc:close 002  (behind main by 2: rebase and ship again)

    ■ Unreleased: 1
        set release.version_files in .sdlc/config.toml to release them
        001  one                          ?

    ■ Setup: no record of the plugin version that set this repo up (now 2.1.0)  /sdlc:setup

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing

    deploy.log: ['ran']
    person command ran: []

### Call 6

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_deploy.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_status.py tests/test_config_resolution.py tests/test_modules.py -k "deploy or patch or waiting or handover or handed or precedence or run_records or defines or nothing_gets"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ................................................................ss...... [ 35%]
    .s...s.s.....sss..s.......sssssssss..s.................................. [ 70%]
    ...........................................................              [100%]
    184 passed, 19 skipped in 80.65s (0:01:20)

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py drift; uv run --quiet --script scripts/sdlc.py config | grep -n land_deploy
Exit: 0
Output:
          "guide": "<path-to-clone>/.claude/worktrees/516-cards-say-whats-happening/guide/review.md"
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
              "## Bets",
              "## Horizon"
            ]
          }
        }
      }
    }
    21:    "land_deploy": null,
    22:    "land_deploy_handover": []

### Call 8

Command:
    grep -c land_deploy_handover docs/REFERENCE.md AGENTS.md plugins/factory/README.md skills/close/SKILL.md; for p in 'land_deploy_handover = [77]' '- `waiting`: it exited with a code' '`deploy · waiting on you`'; do tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF -- "$p"; done; tr -s '[:space:]' ' ' < AGENTS.md | grep -cF '`waiting` on an exit'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF '`waiting` on you'; tr -s '[:space:]' ' ' < skills/close/SKILL.md | grep -cF '`deploy.state` `waiting`'; grep -n "a deploy that stopped\|a deploy waiting on the person\|waiting on the person\|^[12]\. \|^\*\*To finish" plugins/factory/prompts/orienting.md
Exit: 0
Output:
    docs/REFERENCE.md:3
    AGENTS.md:1
    plugins/factory/README.md:1
    skills/close/SKILL.md:1
    1
    1
    1
    1
    1
    1
    57:1. The pipeline is broken: a red base branch, a `vet --strict` problem, a deploy that stopped, a
    59:2. A running change waits on the person: a blocking decision, a stop the supervisor can't mend, or
    61:   waits on their word too; and a deploy waiting on the person, one whose exit the base's
    64:**To finish**
    125:- The host's deploy and cleanup: each close runs the deploy once, and a deploy that stopped or

