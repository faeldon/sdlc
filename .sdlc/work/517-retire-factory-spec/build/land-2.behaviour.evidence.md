# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fd4cfc12-4af9-4fcd-a52f-1937254c8697
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/517-retire-factory-spec; ls -R .sdlc/work/517-retire-factory-spec; git diff --stat 36e715d5ffe6876c76b7b2fd26dc9746f9faba42...HEAD; git log --oneline 36e715d5ffe6876c76b7b2fd26dc9746f9faba42..HEAD; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
     plugins/factory/skills/spec/SKILL.md               |  157 -
     scripts/board.py                                   |    4 +-
     scripts/metrics.py                                 |    2 +
     scripts/run_records.py                             |    2 +-
     tests/prompts/direct.txt                           |    2 +-
     tests/test_autopilot.py                            |   31 +
     tests/test_board.py                                |    8 +-
     tests/test_factory_agent.py                        |    8 +-
     tests/test_factory_decisions.py                    |    3 -
     tests/test_factory_depth.py                        |   21 +-
     tests/test_factory_docs.py                         |   43 +-
     tests/test_factory_loop.py                         |  311 +-
     tests/test_factory_seed.py                         |   29 +-
     tests/test_factory_sweep.py                        |    7 +-
     tests/test_feature_map.py                          |   12 +-
     tests/test_skills.py                               |   44 +-
     tests/test_surface.py                              |   14 +-
     74 files changed, 6212 insertions(+), 382 deletions(-)
    111888db Retire `sdlc-factory:spec`, and let a factory build change or drop a requirement on the person's answer
    cpus=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/517-retire-factory-spec; git diff 36e715d5ffe6876c76b7b2fd26dc9746f9faba42...HEAD -- plugins/factory/scripts plugins/factory/skills/build scripts
Exit: 0
Output:
         reading = (read[-1]["out"] or {}) if len(read) == 2 else {}
         if not reading.get("next"):
    @@ -901,9 +901,9 @@ def build_step(main: Path, name: str, mine: dict, tree: Path, num: str) -> dict:
                 main, commands("mend", num=num, roles=reading.get("mend")), tree, together=True
             )
             return out
    -    if nxt in ("stop", "upgrade", "spec", "move", "amend"):
    +    if nxt in ("stop", "upgrade", "spec", "move", "amend", "rewrite"):
             why = {"upgrade": factory.AUTOPILOT_UPGRADES, "move": factory.AUTOPILOT_MOVES,
    -               "amend": factory.AUTOPILOT_AMENDS,
    +               "amend": factory.AUTOPILOT_AMENDS, "rewrite": factory.AUTOPILOT_REWRITES,
                    "spec": "an upgraded change's spec is the person's"}.get(nxt)  # fmt: skip
             return {
                 **out,
    diff --git a/plugins/factory/scripts/factory.py b/plugins/factory/scripts/factory.py
    index 857d70d1..577f6282 100644
    --- a/plugins/factory/scripts/factory.py
    +++ b/plugins/factory/scripts/factory.py
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/517-retire-factory-spec; grep -n "def test_.*rewrite\|def test_.*builder_s\|^def rewrite_repo\|def _rewrit\|def amend_\|def _amend" tests/test_factory_loop.py tests/test_autopilot.py tests/test_factory_docs.py tests/test_factory_sweep.py
Exit: 0
Output:
    tests/test_factory_loop.py:1327:def test_carry_rewrites_only_the_agents_findings(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:1926:def test_move_never_trips_the_builder_s_next_session(tmp_path, capsys, monkeypatch) -> None:
    tests/test_factory_loop.py:2552:def _amend_run(tmp_path: Path, ledger: str | None = AMEND_LINE, spec: str = MOVE_SPEC) -> Path:
    tests/test_factory_loop.py:2562:def _amend(root, capsys) -> tuple[int, dict]:
    tests/test_factory_loop.py:2715:def _rewrite(root, capsys) -> tuple[int, dict]:
    tests/test_factory_loop.py:2719:def _rewrite_ledger(root: Path, *lines: str) -> None:
    tests/test_factory_loop.py:2752:def test_only_the_persons_answer_rewrites_the_spec(tmp_path, ledger, found) -> None:
    tests/test_factory_loop.py:2762:def test_a_decided_rewrite_names_the_rewrite_step(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2799:def test_rewrite_changes_one_requirement_and_nothing_else(tmp_path, capsys, before, after) -> None:
    tests/test_factory_loop.py:2817:def test_rewrite_drops_one_requirement_and_keeps_its_number(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2841:def test_rewrite_rerun_writes_nothing(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2867:def test_rewrite_refuses_and_writes_nothing(tmp_path, capsys) -> None:
    tests/test_factory_loop.py:2898:def test_a_rewrite_the_spec_cannot_place_stops(tmp_path, capsys, spec, ledger, why) -> None:
    tests/test_factory_loop.py:2964:def test_decided_waits_for_the_rewrite(tmp_path, capsys, claude) -> None:
    tests/test_factory_loop.py:2981:def test_rewrite_never_trips_the_builder_s_next_session(tmp_path, capsys, monkeypatch) -> None:
    tests/test_autopilot.py:1972:def test_autopilot_never_rewrites_a_requirement(tmp_path, capsys, monkeypatch, option) -> None:
    tests/test_factory_docs.py:528:def test_the_build_skill_names_the_rewrite_step() -> None:

### Call 4

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py start --help
Exit: 0
Output:
    usage: factory.py start [-h] --for {build} [--model {fable}] id

    positional arguments:
      id

    options:
      -h, --help       show this help message and exit
      --for {build}
      --model {fable}  show the run with its builder on Fable (454)

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/517-retire-factory-spec; S="$(mktemp -d)"; cat > "$S/e2e.py" <<'EOF'
    import os, subprocess, sys
    from pathlib import Path
    wt, out = Path(sys.argv[1]), Path(sys.argv[2])
    sys.path.insert(0, str(wt / "tests"))
    import test_factory_loop as t
    for name, ledger in (("change", t.CHANGE_LINE), ("drop", t.DROP_LINE),
                         ("auto", t.CHANGE_LINE.replace("→ decided:", "→ decided by autopilot:"))):
        root = t._amend_run(out / name, ledger)
        spec = root / ".sdlc" / "work" / t.NAME / "spec.md"
        before = spec.read_text(encoding="utf-8")
        for cmd in (["verdicts", "008"], ["rewrite", "008"], ["rewrite", "008"]):
            r = subprocess.run(["uv", "run", "--quiet", "--script", str(wt / "plugins/factory/scripts/factory.py"), *cmd],
                               cwd=root, capture_output=True, text=True, encoding="utf-8")
            text = r.stdout
            if cmd[0] == "verdicts":
                import json
                d = json.loads(text)
                text = json.dumps({k: d.get(k) for k in ("next", "rewriting", "problems")})
            print(name, cmd[0], "exit", r.returncode, text.strip(), r.stderr[-800:])
        import difflib
        print("".join(difflib.unified_diff(before.splitlines(True), spec.read_text(encoding="utf-8").splitlines(True), n=1)))
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "$S/e2e.py" "$PWD" "$S"; git status --short | head
Exit: 0
Output:
    auto rewrite exit 1 {
      "change": "008-reopen-drafts",
      "refusals": [
        "verdicts says 'review', not 'rewrite': D1 was decided by autopilot, and changing or dropping a requirement is the person's"
      ]
    }
    auto rewrite exit 1 {
      "change": "008-reopen-drafts",
      "refusals": [
        "verdicts says 'review', not 'rewrite': D1 was decided by autopilot, and changing or dropping a requirement is the person's"
      ]
    }

     M .sdlc/work/517-retire-factory-spec/build/land-accept.md
     M .sdlc/work/517-retire-factory-spec/runs/land-step.md
     M .sdlc/work/517-retire-factory-spec/runs/land-times.jsonl
     M .sdlc/work/517-retire-factory-spec/runs/machine-use.jsonl
     M .sdlc/work/517-retire-factory-spec/runs/reviewer-behaviour.sessions
     M .sdlc/work/517-retire-factory-spec/runs/session-start.jsonl
    ?? .sdlc/work/517-retire-factory-spec/build/land-2.gate.md

### Call 6

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_loop.py tests/test_factory_sweep.py tests/test_factory_park.py tests/test_autopilot.py tests/test_factory_docs.py -k "rewrite or rewrites or decided_waits or builder_s_next or untestable or amend or a_move or move_takes or direction or readme"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 97%]
    ..                                                                       [100%]
    74 passed in 15.73s

### Call 7

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_board.py tests/test_metrics.py tests/test_skills.py tests/test_feature_map.py tests/test_surface.py tests/test_factory_seed.py tests/test_factory_depth.py tests/test_factory_agent.py -k "spec or retired or tell_and_amend or skills_were_found or own_runs or preview or every_rule or command"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....ss..ss......ssssssss..ssssssssssssss.s............................. [ 25%]
    ........................................................................ [ 50%]
    ........................................................................ [ 75%]
    ........................................................................ [100%]
    261 passed, 27 skipped in 32.72s

### Call 8

Command:
    grep -rnE 'sdlc-factory:spec([^-a-z]|$)' --include='*.md' --include='*.py' --include='*.json' --include='*.txt' . --exclude-dir=.sdlc --exclude-dir=.venv --exclude-dir=.claude
Exit: 0
Output:
    tests/test_metrics.py:912:        entries.append(cmd(2, "sdlc-factory:spec"))
    tests/test_metrics.py:2960:        step("mark-spec", "design", "sdlc-factory:spec"),
    tests/test_surface.py:480:    assert set(sdlc.metrics.SKILL_STAGE) - folders <= {"sdlc-factory:spec"}
    tests/test_feature_map.py:208:    r"sdlc-factory:spec(?![\w-])",
    tests/test_feature_map.py:347:        "run /sdlc-factory:spec 001",
    scripts/metrics.py:322:# `sdlc-factory:spec` here, in `SKILL_STAGE`, `GATES` and `SPEC_SKILLS` is a retired skill (517):
    scripts/metrics.py:326:    "design": ("sdlc:spec", "sdlc-factory:spec"),
    scripts/metrics.py:337:    "sdlc-factory:spec": "design",
    scripts/metrics.py:361:    "sdlc-factory:spec": "last",
    scripts/metrics.py:1596:SPEC_SKILLS = ("sdlc:spec", "sdlc-factory:spec")

### Call 9

Command:
    git diff 36e715d5ffe6876c76b7b2fd26dc9746f9faba42...HEAD -- AGENTS.md plugins/factory/README.md docs plugins/factory/agents plugins/factory/prompts
Exit: 0
Output:
    --- a/plugins/factory/agents/spec-writer.md
    +++ b/plugins/factory/agents/spec-writer.md
    @@ -1,6 +1,6 @@
     ---
     name: spec-writer
    -description: Drafts a Tier 2 change's spec.md from its intent, inside the repo's invariants, with numbered checkable requirements. Run as its own session by /sdlc-factory:spec or /sdlc-factory:build's supervisor, each of which shows the dr
    +description: Drafts a Tier 2 change's spec.md from its intent, inside the repo's invariants, with numbered checkable requirements. Run as its own session by /sdlc-factory:build's supervisor, on a change or a seed, which shows the draft to
     model: opus
     tools: Read, Grep, Glob
     ---
    diff --git a/plugins/factory/prompts/common.md b/plugins/factory/prompts/common.md
    index c2659604..3a3e191b 100644
    --- a/plugins/factory/prompts/common.md
    +++ b/plugins/factory/prompts/common.md
    @@ -35,4 +35,4 @@ The person approved these versions in decisions.md: ${versions}. Build from each

     ## direction

    -The person directed this change in decisions.md (${ids}), each the person's word, given by them or worded by the supervisor and approved by them as shown:${words}A direction with a `- CLARIFIED FROM:` line under it in decisions.md is the a
    +The person directed this change in decisions.md (${ids}), each the person's word, given by them or worded by the supervisor and approved by them as shown:${words}A direction with a `- CLARIFIED FROM:` line under it in decisions.md is the a

### Call 10

Command:
    ls -t "$TMPDIR"/tmp.*/e2e.py | head -3; ls -d /tmp/sdlc517-behaviour-r2 2>/dev/null; echo done
Exit: 0
Output:
    <tmp>//tmp.Db01HJoPpX/e2e.py
    <tmp>//tmp.IE8nuA6HCD/e2e.py
    done

### Call 11

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python <tmp>//tmp.Db01HJoPpX/e2e.py "$PWD" <tmp>//tmp.Db01HJoPpX/second
Exit: 0
Output:
    @@ -11,4 +11,3 @@

    -R2. The drafts list reads well on a phone,
    -  judged by eye at 375 pixels wide.
    +R2. ~~The drafts list reads well on a phone, judged by eye at 375 pixels wide.~~ (dropped by D1)
     R3. A draft older than 30 days is gone, and `test_old_drafts` fails if one stays.

    auto verdicts exit 0 {"next": "review", "rewriting": null, "problems": []}
    auto rewrite exit 1 {
      "change": "008-reopen-drafts",
      "refusals": [
        "verdicts says 'review', not 'rewrite': D1 was decided by autopilot, and changing or dropping a requirement is the person's"
      ]
    }
    auto rewrite exit 1 {
      "change": "008-reopen-drafts",
      "refusals": [
        "verdicts says 'review', not 'rewrite': D1 was decided by autopilot, and changing or dropping a requirement is the person's"
      ]
    }

