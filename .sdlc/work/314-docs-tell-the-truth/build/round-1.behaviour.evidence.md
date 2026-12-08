# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e7b89894-a579-484a-87e5-243adad89115
Task: review

### Call 1

Command:
    ls .sdlc/work/314-docs-tell-the-truth .sdlc/work/314-docs-tell-the-truth/build; git status --short; git log --oneline -5
Exit: 0
Output:
    .sdlc/work/314-docs-tell-the-truth/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
     M .sdlc/config.toml
     M .sdlc/setup.json
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/scripts/landing.py
     M skills/ship/factory.md
     M templates/checks.md
    ?? .sdlc/work/314-docs-tell-the-truth/
    c7f40854 File 2026-12-08-12
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready
    c4dd1542 Close 309-gate-slot-queue
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest

### Call 2

Command:
    git diff
Exit: 0
Output:
    +attempt with its exit.
     Step 1's gate and acceptance checks still run for themselves.

     ## Step 3
    diff --git a/templates/checks.md b/templates/checks.md
    index 45259ee3..33b121ab 100644
    --- a/templates/checks.md
    +++ b/templates/checks.md
    @@ -1,8 +1,9 @@
     # Checks

     > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    -> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    -> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    +> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
    +> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
    +> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
     > found it. `sdlc.py` reads each section's name and that block, nothing else.

     ## <What the check proves, as its name>

### Call 3

Command:
    grep -rnE "_sh\(|\bPopen\(|child_env\(|\"sh\", \"-c\"|def _run_check|def _run_setup|def shots|def cmd_shots|worktree_setup" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:9112:    return _base_command(main, base, "worktree_setup") if base else None
    plugins/factory/scripts/factory.py:9176:    and a repo whose `.sdlc/work/` is ignored. A `commands.worktree_setup` is named, never run.
    plugins/factory/scripts/factory.py:9266:        worktree_setup=_base_setup(main), depends_on=group_depends(ids, seeds),
    plugins/factory/scripts/factory.py:9507:    (`ids`) and the base branch's `commands.worktree_setup`. Its one write is `shown`, in the seed
    plugins/factory/scripts/factory.py:9580:    setup = out["worktree_setup"] = _base_setup(main)
    plugins/factory/scripts/factory.py:9650:    `entry.md` holds and the base branch's `commands.worktree_setup` included."""
    plugins/factory/scripts/factory.py:9660:            f"commands.worktree_setup changed since start showed it: run start {seed} again"
    plugins/factory/scripts/factory.py:9677:# How long `open-seed` waits on a host's `commands.worktree_setup` before reporting it timed out.
    plugins/factory/scripts/factory.py:9681:def _run_setup(main: Path, command: str, tree: Path) -> dict:
    plugins/factory/scripts/factory.py:9682:    """Run the base branch's `commands.worktree_setup` once, from the main checkout, `{worktree}`
    plugins/factory/scripts/factory.py:9690:            _sh(filled), cwd=main, capture_output=True, encoding="utf-8", errors="replace",
    plugins/factory/scripts/factory.py:9691:            stdin=subprocess.DEVNULL, timeout=SETUP_TIMEOUT, env=child_env(),
    plugins/factory/scripts/factory.py:9747:    running no `new`, while a draft, the group or the base branch's `commands.worktree_setup`
    plugins/factory/scripts/factory.py:10051:            proc = subprocess.Popen(
    plugins/factory/scripts/factory.py:10052:                _sh(record["serve"]), cwd=root, stdin=subprocess.DEVNULL, stdout=sink,
    plugins/factory/scripts/factory.py:10053:                stderr=subprocess.STDOUT, env=child_env(), **group,
    plugins/factory/scripts/factory.py:10072:def shots(root: Path, folder: Path, label: str, ui: dict, role: str) -> tuple[list[Path], dict]:
    plugins/factory/scripts/factory.py:10105:                        _sh(command), cwd=root, capture_output=True, encoding="utf-8",
    plugins/factory/scripts/factory.py:10107:                        env=child_env(),
    plugins/factory/scripts/factory.py:10130:def cmd_shots(root: Path, ident: str, n: int, role: str) -> int:

### Call 4

Command:
    grep -nE "def unrecorded|def evidence_problems|unrecorded|evidence_problems|def verdicts|def cmd_verdicts" plugins/factory/scripts/factory.py plugins/factory/scripts/evidence.py; grep -nE "FILES" -A12 .sdlc/function-heat.py | head -30; grep -nE "FILES|SCRIPTS" .sdlc/comment-health.py | head
Exit: 0
Output:
    35-    "scripts/closing.py",
    36-    "plugins/factory/scripts/factory.py",
    37-    "plugins/factory/scripts/landing.py",
    38-    "plugins/factory/scripts/evidence.py",
    39-    "plugins/factory/scripts/parking.py",
    40-    "plugins/factory/scripts/run_state.py",
    41-    "plugins/factory/scripts/autopilot.py",
    42-]
    43-# Each file's top, cut so every file's rows at their widest stay under the retrospective's
    44-# `EVIDENCE_LIMIT` (pinned by `tests/test_function_heat.py`).
    45-TOP = 12
    --
    175:    files = argv or FILES
    176-    print(rows(heat(root, base, files)))
    177-    return 0
    178-
    179-
    180-if __name__ == "__main__":
    181-    sys.exit(main(sys.argv[1:]))
    291:    print(rows(measured, hot(root, base, HEAT.FILES)))

### Call 5

Command:
    grep -nE "subprocess\.(run|Popen|check_output|call)" plugins/factory/scripts/*.py; grep -rn "evidence_problems(" plugins/factory/scripts
Exit: 0
Output:
    plugins/factory/scripts/factory.py:6897:        done = subprocess.run(
    plugins/factory/scripts/factory.py:8168:        done = subprocess.run(
    plugins/factory/scripts/factory.py:8643:        done = subprocess.run(
    plugins/factory/scripts/factory.py:8683:        done = subprocess.run(
    plugins/factory/scripts/factory.py:9689:        done = subprocess.run(
    plugins/factory/scripts/factory.py:9895:def _stop(proc: subprocess.Popen) -> None:
    plugins/factory/scripts/factory.py:9899:        subprocess.run(
    plugins/factory/scripts/factory.py:9995:def _up(proc: subprocess.Popen, host: str, port: int, timeout: float) -> tuple[str | None, bool]:
    plugins/factory/scripts/factory.py:10020:) -> tuple[subprocess.Popen | None, int | None]:
    plugins/factory/scripts/factory.py:10051:            proc = subprocess.Popen(
    plugins/factory/scripts/factory.py:10104:                    done = subprocess.run(
    plugins/factory/scripts/run_state.py:234:        mendable["builder"] = factory.evidence.evidence_problems(root, folder, report, "builder")
    plugins/factory/scripts/run_state.py:239:                found = factory.evidence.evidence_problems(root, folder, reply, role)
    plugins/factory/scripts/evidence.py:21:The judgement (`evidence_problems()`, the one judge). Each citation is checked against the
    plugins/factory/scripts/evidence.py:88:# (`$ <command>`), checked against the session's own record of it (`evidence_problems()`, 244),
    plugins/factory/scripts/evidence.py:644:# The words each evidence problem is said in (`evidence_problems()`), which `mend_causes()` reads
    plugins/factory/scripts/evidence.py:676:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    plugins/factory/scripts/landing.py:2246:    `evidence_problems()`; empty when the builder says, with its evidence, that the fix was already
    plugins/factory/scripts/landing.py:2258:    if problems := factory.evidence.evidence_problems(root, folder, path, "builder"):
    plugins/factory/scripts/landing.py:3982:            found = factory.evidence.evidence_problems(root, folder, file, role)

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/314-docs-tell-the-truth/guide/review.md"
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

### Call 7

Command:
    uv run --group dev pytest -q -n 4 tests/test_defaults.py tests/test_skills.py tests/test_modules.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 19%]
    ........................................................................ [ 28%]
    ........................................................................ [ 38%]
    ........................................................................ [ 47%]
    ........................................................................ [ 57%]
    ........................................................................ [ 66%]
    ........................................................................ [ 76%]
    ........................................................................ [ 85%]
    ........................................................................ [ 95%]
    ...................................                                      [100%]
    755 passed in 58.23s

### Call 8

Command:
    grep -nE "def record_path|evidence\.md|def evidence_record|TAIL|tail" plugins/factory/scripts/evidence.py | head -30; grep -nE "evidence_problems|run_state\.|def " plugins/factory/scripts/run_state.py | sed -n 1,40p
Exit: 0
Output:
    45:def _untouched(root: Path, change: str, changed: list[str]) -> bool:
    53:def settled(rounds: list[dict], before: int) -> list[str]:
    69:def decision_preamble(folder: Path) -> bool:
    75:def uncarried_text(ident: str, why: str) -> str:
    80:def uncarried(
    114:def unreasoned(folder: Path, ledger: list[dict], decision: str | None) -> list[str]:
    129:def prechecked(root: Path, folder: Path) -> bool:
    144:def loop_state(
    234:        mendable["builder"] = factory.evidence.evidence_problems(root, folder, report, "builder")
    239:                found = factory.evidence.evidence_problems(root, folder, reply, role)
    279:    def key(role: str) -> tuple[str, int]:
    383:def _docs_at(docs: dict | None, n: int | None) -> dict | None:
    388:def _reanswered(root: Path, folder: Path, ledger: list[dict], built: int) -> list[dict]:
    410:def _moves(folder: Path, ledger: list[dict]) -> tuple[dict | None, list[str]]:
    431:def park_problem(park: dict) -> str:
    439:def _park_state(
    465:def early_stop(folder: Path, rounds: list[dict], first: int) -> tuple[list[str], list[str]]:
    492:def cheap_nits(r: dict) -> list[tuple[str, str]]:
    503:def read_gate(folder: Path, n: int) -> dict | None:
    509:def _gate_state(root: Path, folder: Path, built: int) -> tuple[dict | None, str | None]:

### Call 9

Command:
    ls .sdlc/work/314-docs-tell-the-truth/runs; grep -rn "templates/checks.md\|checks.md" tests/test_defaults.py | head
Exit: 0
Output:
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    step.md
    tests/test_defaults.py:296:    assert f"````markdown\n{_text('templates/checks.md')}````" in builder

### Call 10

Command:
    for f in 'autopilot.py 667' 'autopilot.py 1336' 'landing.py 1786' 'landing.py 1804' 'landing.py 1851' 'landing.py 2052' 'landing.py 2428' 'landing.py 2509' 'factory.py 8168' 'factory.py 8643' 'factory.py 8683'; do set -- ${=f}; echo "== $1:$2"; sed -n "$2,$(($2+3))p" plugins/factory/scripts/$1; done
Exit: 0
Output:
    == landing.py:2509
        done = subprocess.run(
            ["git", "-C", str(tree), "reset", "-q", "--keep", mine["pre"]],
            capture_output=True, encoding="utf-8",
        )  # fmt: skip
    == factory.py:8168
            done = subprocess.run(
                [*argv, str(path), *args], cwd=cwd, capture_output=True, encoding="utf-8",
                errors="replace", stdin=subprocess.DEVNULL, env=env, timeout=SDLC_TIMEOUT,
            )  # fmt: skip
    == factory.py:8643
            done = subprocess.run(
                ["git", "-C", str(root), "diff", "--name-only", "--diff-filter=U", "-z"],
                capture_output=True, encoding="utf-8", check=True,
            )  # fmt: skip
    == factory.py:8683
            done = subprocess.run(
                ["git", "-C", str(root), "ls-files", "--stage", "-z"],
                capture_output=True, encoding="utf-8", check=True,
            )  # fmt: skip

### Call 11

Command:
    grep -rnE "only places?\b|one place|host('s)? commands?" plugins/factory/scripts/factory.py plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/scripts/factory.py:207:    one place a parser is built."""
    plugins/factory/scripts/factory.py:542:    on every platform, as `sdlc.py` runs a host's commands: `/bin/sh`, and on Windows the `sh` on
    plugins/factory/scripts/factory.py:549:        raise OSError("no sh on PATH: install Git for Windows, whose sh runs a host's commands")
    plugins/factory/scripts/factory.py:3023:    None: the one place the ` @ <version>` form is parsed (274)."""
    plugins/factory/scripts/factory.py:3354:    and say which blocking ones are still waiting for the person. The ledger is the one place a
    plugins/factory/scripts/factory.py:5512:    """The environment for every host command and agent session the factory starts (293): the
    plugins/factory/scripts/factory.py:5515:    they are set here, so no host command or agent, nor anything it runs, is ever one of a loop's
    plugins/factory/scripts/factory.py:5528:    `jobs` in `SDLC_CPUS`: the one place this script runs a host's command, for `gate` (`capture`,
    plugins/factory/scripts/factory.py:5942:    host command, no git write, no stage moved. Refused, writing nothing (R7), under a live
    plugins/factory/scripts/factory.py:9990:    (`_only_time_wait()`). One that binds means the server failed on its own. The one place a
    plugins/factory/README.md:943:through one function (`_run_check()`), the only places it runs a host's command (but for
    plugins/factory/README.md:953:(`agent`, the one place it runs `claude`); an approved spec draft copied into `spec.md` byte for
    plugins/factory/README.md:990:Every host command and agent session the factory starts (the check and the build, the worktree
    plugins/factory/README.md:995:The landing's own code (`land`, `land-check`, `train`, `resolve` and `land-verdicts`, the one place

### Call 12

Command:
    grep -rnE "Every host command|four scripts|output and$|ship. reruns" docs/REFERENCE.md .sdlc/config.toml skills templates defaults guide plugins/factory/agents
Exit: 0
Output:
    guide/process.md:292:  while the outcome holds; `/sdlc:ship` reruns it before it commits. One that can't run, such as

### Call 13

Command:
    grep -n "only" plugins/factory/scripts/landing.py | head -20; git status --short
Exit: 0
Output:
    873:    """What a change's note says its skills' cases did that only the person accepts: cases that
    898:    only when some change in the batch has one, and the cases' total ceiling, the cap per change
    955:        f"landing, up to {moves} times (a move that touches only the register rebased as each "
    971:    moved = _z_listing(worktree, "diff", "--name-only", "--no-renames", "-z", fork,
    983:    the gate passes itself. Read-only."""
    1107:# The programs a changed acceptance check may run unattended (185 R5), each read-only as called:
    1108:# `git` only with `READ_ONLY_GIT`'s subcommands as its very next word, never with an option that
    1181:def read_only_command(text: str, checkout: Path) -> str | None:
    1182:    """Why the shell command `text`, a changed acceptance check, isn't on the read-only list
    1190:    path that resolves outside `checkout`. That last rule sees only the paths the words name: a
     M .sdlc/config.toml
     M .sdlc/setup.json
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/scripts/landing.py
     M skills/ship/factory.md
     M templates/checks.md
    ?? .sdlc/work/314-docs-tell-the-truth/

