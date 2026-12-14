# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3a4d36c2-3a68-4872-a923-ff2eef67d575
Task: review

### Call 1

Command:
    ls .sdlc/work/375-checks-count-and-quiet-history .sdlc/work/375-checks-count-and-quiet-history/build .sdlc/work/375-checks-count-and-quiet-history/reviews; git log --oneline -5; git status --short; git diff --stat $(git merge-base HEAD main) ; echo $SDLC_CPUS
Exit: 0
Output:
    3cbb8aa1 Close 374-machine-holds-by-default
    fff6b36f Hold machine slots per command by default, and close the gaps the trial would have found
    f74603be File 2026-12-14-25
    5ac910c2 File 2026-12-14-24
    4b8ad63d Close 372-record-the-machine
     M plugins/factory/README.md
     M plugins/factory/agents/approver.md
     M plugins/factory/agents/reviewer-code.md
     M plugins/factory/scripts/factory.py
     M tests/test_machine.py
     M tests/test_skills.py
    ?? .sdlc/work/375-checks-count-and-quiet-history/
     plugins/factory/README.md               |  4 ++-
     plugins/factory/agents/approver.md      |  9 ++++---
     plugins/factory/agents/reviewer-code.md | 10 ++++---
     plugins/factory/scripts/factory.py      |  8 ++++--
     tests/test_machine.py                   | 48 ++++++++++++++++++++++++++++++++-
     tests/test_skills.py                    |  5 +++-
     6 files changed, 73 insertions(+), 11 deletions(-)
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/375-checks-count-and-quiet-history/.sdlc/work/375-checks-count-and-quiet-history; cat intent.md checks.md decisions.md plan.md build/round-1.gate.md build/round-1.md; ls runs
Exit: 0
Output:
    - DECISION: [default] Set the history floor `HISTORY_MIN_WALL` at 2.0 seconds? Going ahead with 2.0 unless told otherwise.
      - OPTION: 2.0 s — well above a command that never starts (milliseconds, or under a second for `uv` to start up), and under the shortest real step (a quick `check`, several seconds)
      - OPTION: 1.0 s — keeps more short real steps, but a slow failed start can still get past it
      - OPTION: 5.0 s — safest against failed starts, but may drop real quick checks from the history
      - WHY: the history rows store only cores, not wall time, so I had nothing measured to set it from; 2 s sits between the two cases the intent describes

    ## Evidence

    $ uv run --group dev pytest -q tests/test_machine.py -k "under_the_floor or instant_blocks or cannot_be_written or adds_to_the_machine_history or trim_keeps or measured_cores" && uv run --group dev pytest -q tests/test_skills.py tests/test_
    $ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_skills.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_machine.py tests/test_skills.py
    $ tr -s '[:space:]' ' ' < plugins/factory/agents/reviewer-code.md | grep -qF "unless only a revert could fail it and the change's \`checks.md\` holds the check that proves it: then it is covered, and you never ask for a suite test for it" &
    $ test "$(tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -oF 'a requirement with neither a test that would fail without it nor a `checks.md` check that proves it (only a revert could fail it)' | wc -l | tr -d ' ')" = 2 &&
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/375-checks-count-and-quiet-history; git diff
Exit: 0
Output:
    --- a/tests/test_skills.py
    +++ b/tests/test_skills.py
    @@ -1787,6 +1787,7 @@ def test_the_agents_that_wait_never_sleep() -> None:
     NEVER_RUNS_CHECKS = {
         "reviewer-behaviour": "**Never run them yourself**",
         "reviewer-test": "**Never run a check yourself**",
    +    "reviewer-code": "**never run a `checks.md` section yourself**",
         "arbiter": "but never a `checks.md` section's commands",
         "resolver": "**Never run a `checks.md` section**",
     }
    @@ -2116,7 +2117,9 @@ def test_the_approver_raises_a_look_only_for_what_no_one_approved() -> None:
         assert "no ledger line and no ESCALATE on that ground alone" in flat
         assert (
             "A Critical or High finding still open, a disagreement, a departure from the spec, a "
    -        "requirement with no test, a destructive operation and a secret stay looks" in flat
    +        "requirement with neither a test that would fail without it nor a `checks.md` check that "
    +        "proves it (only a revert could fail it), a destructive operation and a secret stay looks"
    +        in flat
         )
         assert "`- ESCALATED: look: <what to look at> — <why>`" in flat

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/375-checks-count-and-quiet-history; grep -n "def _use_start\|def _use_end\|_use_start()\|_use_end(\|def machine_slots\|def machine_of\|def measured_cores\|def _history\|HISTORY_MIN_WALL\|wall > 0\|\[\"wall\"\]" plugins/factory/scripts/factory.py; grep -rn "no test\|without it\|no code" plugins/factory/agents plugins/factory/skills plugins/factory/README.md docs guide skills agents | head -40; grep -n "SDLC_CPUS\|git_common\|MACHINE_HISTORY =" plugins/factory/scripts/factory.py | head -12; cat ~/.claude/settings.json >/dev/null; wc -l .git 2>/dev/null
Exit: 0
Output:
    docs/REFERENCE.md:778:handed out twice. A heading without its
    docs/REFERENCE.md:1680:without it, with that change, the code and how many `later` (null with no base branch). A test
    docs/REFERENCE.md:1972:Override the template in `.sdlc/templates/`: an override without its `## Scorecard`, `## Spend` or
    docs/REFERENCE.md:2156:other than those two, gets none, and a `Close` commit without it is unknown, never `self`; a
    docs/REFERENCE.md:2257:close still lands. A `Close` commit without it was closed before it was recorded: unrecorded,
    guide/review.md:23:- **tests-fail**: every requirement has a test that would fail without its code. Ship: the
    guide/review.md:65:requirement with code but no test that would fail without it is one too, unless only a revert
    5822:# The machine's share each step is given (237, 355 R11), by `child_env()`: `SDLC_CPUS`, the
    5825:# read it (`pytest -n "${SDLC_CPUS:-auto}"`) or ignore it; an agent is asked to keep within it.
    5828:SDLC_CPUS = "SDLC_CPUS"
    5872:MACHINE_HISTORY = "sdlc-factory-machine-history.jsonl"
    6065:    `SDLC_CPUS` set to it over any value already set (237 R3, 355 R11), and without, `SDLC_CPUS`
    6078:        env[SDLC_CPUS] = str(cpus)
    6086:    gate's share, in `SDLC_CPUS`: the one function that runs a host's check and build, for `gate`
    7765:    through `_agent_shell()`, its environment `child_env()` with `SDLC_CPUS` its share and
    9158:    so this version answers it too; `cpus`, a step's share of the machine, is set as `SDLC_CPUS`
    9170:        env[SDLC_CPUS] = str(cpus)
    9473:    """An accept's share of the machine, for its acceptance checks' `SDLC_CPUS` (355 R11)."""
    9482:    `SDLC_CPUS`, and add the attempt on `build` to `build/land-accept.md`, vouched: what
           1 .git

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/375-checks-count-and-quiet-history; sed -n 58,75p guide/review.md; sed -n 40,135p plugins/factory/agents/approver.md; sed -n 50,75p plugins/factory/agents/arbiter.md; sed -n 5268,5300p plugins/factory/scripts/factory.py; sed -n 5585,5610p plugins/factory/scripts/factory.py; sed -n 5730,5750p plugins/factory/scripts/factory.py; sed -n 5893,5915p plugins/factory/scripts/factory.py
Exit: 0
Output:
        percentile by nearest rank; None with fewer than `HISTORY_MIN`. Pure."""
        found = []
        for row in rows:
            if isinstance(row, dict) and row.get("step") == step and row.get("level") == level:
                cores = _row_cores(row)
                if cores is not None:
                    found.append(cores)
        found = found[-HISTORY_ROWS:]
        if len(found) < HISTORY_MIN:
            return None
        ranked = sorted(found)
        rank = -(-HISTORY_PERCENTILE * len(ranked) // 100)  # the ceiling, so nearest rank
        return ranked[max(1, rank) - 1]


    def fit_weight(cores: float, slots: int, fixed: int) -> int:
        """The slots a step measured at `cores` takes from a pool of `slots` (366 R2): its cores'
        share of the pool, rounded up, never below 1 and never above `fixed`, `step_weight()`'s, so
        `slot_range()`'s room for a check inside an agent still holds."""
        share = -(-cores * slots // usable_cores())

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/375-checks-count-and-quiet-history; SDLC_CPUS=1 uv run --group dev pytest -q tests/test_machine.py -k "under_the_floor or instant_blocks or cannot_be_written or adds_to_the_machine_history or trim_keeps or measured_cores"
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 328 deselected in 27.40s

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/375-checks-count-and-quiet-history; grep -n "checks.md\|notes.md" plugins/factory/agents/arbiter.md plugins/factory/agents/reviewer-test.md plugins/factory/agents/reviewer-code.md; sed -n 55,70p plugins/factory/agents/reviewer-test.md; grep -rn "machine-history" docs plugins/factory/README.md; grep -n "def command_slots\|def command_run\|def cmd_command_run\|machine_slots(" plugins/factory/scripts/factory.py; grep -n "^def _common\|^def _repo\|^def _history\b\|^def _history(\|^def _seed\|^def _use_rows" -A8 tests/test_machine.py
Exit: 0
Output:
    --
    2694:def _history(root: Path) -> list[dict]:
    2695-    path = _common(root) / factory.MACHINE_HISTORY
    2696-    if not path.is_file():
    2697-        return []
    2698-    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines()]
    2699-
    2700-
    2701-@pytest.mark.parametrize("recorded", [True, False])
    2702-def test_a_measured_block_adds_to_the_machine_history(tmp_path, monkeypatch, recorded) -> None:
    --
    2817:def _seed(root: Path, step: str, level: str, cores: float, n: int = 6) -> None:
    2818-    """Give `(step, level)` `n` runs of `cores` each in the machine's history."""
    2819-    path = _common(root) / factory.MACHINE_HISTORY
    2820-    with path.open("a", encoding="utf-8", newline="\n") as f:
    2821-        f.writelines(json.dumps(r) + "\n" for r in _hist(step, level, [cores] * n))
    2822-
    2823-
    2824-def _readings(monkeypatch, *values) -> list:
    2825-    """Stand `cpu_reading()` in with `values` in turn, the last kept; a load, None, an exception

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/375-checks-count-and-quiet-history; S=$(mktemp -d); cat > "$S/e2e.py" <<'EOF'
    import importlib.util, subprocess, sys, time, json
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", sys.argv[1]); f = importlib.util.module_from_spec(spec); sys.modules["factory"] = f; spec.loader.exec_module(f)
    root = Path(sys.argv[2]) / "repo"; root.mkdir()
    subprocess.run(["git", "init", "-q", "-b", "main", str(root)], check=True)
    rec = root / "change"; (rec / "runs").mkdir(parents=True)
    hist = root / ".git" / f.MACHINE_HISTORY
    def run(sec):
        with f.machine_slots(root, f.machine_of(4), "008-x", "gate", record=rec):
            if sec: subprocess.run([sys.executable, "-c", f"import time\nt=time.time()\nwhile time.time()-t<{sec}: pass"], check=True)
        n = len(hist.read_text().splitlines()) if hist.exists() else 0
        use = (rec / f.MACHINE_USE).read_text().splitlines()
        print(f"block {sec}s: history rows={n} use rows={len(use)} last wall={json.loads(use[-1])['wall']}")
    run(0); run(0); run(3)
    for _ in range(5): run(3)
    print("measured", f.measured_cores([json.loads(l) for l in hist.read_text().splitlines()], "gate", "normal"))
    for _ in range(20): run(0)
    print("measured", f.measured_cores([json.loads(l) for l in hist.read_text().splitlines()], "gate", "normal"))
    EOF
    echo "$S"
Exit: 0
Output:
    <tmp>/tmp.PTT5JZLO4i

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/375-checks-count-and-quiet-history; S=<tmp>/tmp.PTT5JZLO4i; PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "$S/e2e.py" plugins/factory/scripts/factory.py "$S"
Exit: 0
Output:
    block 0s: history rows=6 use rows=10 last wall=0.0
    block 0s: history rows=6 use rows=11 last wall=0.0
    block 0s: history rows=6 use rows=12 last wall=0.0
    block 0s: history rows=6 use rows=13 last wall=0.0
    block 0s: history rows=6 use rows=14 last wall=0.0
    block 0s: history rows=6 use rows=15 last wall=0.0
    block 0s: history rows=6 use rows=16 last wall=0.0
    block 0s: history rows=6 use rows=17 last wall=0.0
    block 0s: history rows=6 use rows=18 last wall=0.0
    block 0s: history rows=6 use rows=19 last wall=0.0
    block 0s: history rows=6 use rows=20 last wall=0.0
    block 0s: history rows=6 use rows=21 last wall=0.0
    block 0s: history rows=6 use rows=22 last wall=0.0
    block 0s: history rows=6 use rows=23 last wall=0.0
    block 0s: history rows=6 use rows=24 last wall=0.0
    block 0s: history rows=6 use rows=25 last wall=0.0
    block 0s: history rows=6 use rows=26 last wall=0.0
    block 0s: history rows=6 use rows=27 last wall=0.0
    block 0s: history rows=6 use rows=28 last wall=0.0
    measured 0.999

### Call 10

Command:
    SDLC_CPUS=1 uv run --group dev pytest -q tests/test_machine.py -k "under_the_floor or instant_blocks or cannot_be_written or adds_to_the_machine_history or trim_keeps or measured_cores"
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 328 deselected in 0.48s

### Call 11

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>/tmp.PTT5JZLO4i/e2e.py plugins/factory/scripts/factory.py "$(mktemp -d)"
Exit: 0
Output:
    block 0s: history rows=6 use rows=10 last wall=0.0
    block 0s: history rows=6 use rows=11 last wall=0.0
    block 0s: history rows=6 use rows=12 last wall=0.0
    block 0s: history rows=6 use rows=13 last wall=0.0
    block 0s: history rows=6 use rows=14 last wall=0.0
    block 0s: history rows=6 use rows=15 last wall=0.0
    block 0s: history rows=6 use rows=16 last wall=0.0
    block 0s: history rows=6 use rows=17 last wall=0.0
    block 0s: history rows=6 use rows=18 last wall=0.0
    block 0s: history rows=6 use rows=19 last wall=0.0
    block 0s: history rows=6 use rows=20 last wall=0.0
    block 0s: history rows=6 use rows=21 last wall=0.0
    block 0s: history rows=6 use rows=22 last wall=0.0
    block 0s: history rows=6 use rows=23 last wall=0.0
    block 0s: history rows=6 use rows=24 last wall=0.0
    block 0s: history rows=6 use rows=25 last wall=0.0
    block 0s: history rows=6 use rows=26 last wall=0.0
    block 0s: history rows=6 use rows=27 last wall=0.0
    block 0s: history rows=6 use rows=28 last wall=0.0
    measured 0.999

