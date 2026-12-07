# Evidence: reviews/round-5/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ba642336-68d4-4ba6-bb83-b3b7e943ddfb
Task: review

### Call 1

Command:
    git log --oneline main..HEAD && git status --short && ls .sdlc/work/308-ready-wait-cleared .sdlc/work/308-ready-wait-cleared/build .sdlc/work/308-ready-wait-cleared/reviews
Exit: 0
Output:
    round-3.evidence.md
    round-3.files
    round-3.gate.md
    round-3.md
    round-3.restart.md
    round-4.behaviour.evidence.md
    round-4.evidence.md
    round-4.files
    round-4.gate.md
    round-4.md
    round-5.evidence.md
    round-5.files
    round-5.gate.md
    round-5.md

    .sdlc/work/308-ready-wait-cleared/reviews:
    round-1
    round-2
    round-3
    round-4

### Call 2

Command:
    grep -n "_shipped_uncommitted\|def _accept_state\|def accept_build\|def land_parts\|def cmd_precheck\|def cmd_accept\|def _land_readiness\|def cmd_land\b\|def _commit_failed" plugins/factory/scripts/landing.py
Exit: 0
Output:
    508:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    561:            _shipped_uncommitted(where, folder)
    1339:def _accept_state(root: Path, folder: Path, settled: bool = False) -> str | None:
    1349:def cmd_precheck(root: Path, ident: str) -> int:
    1594:def _land_readiness(root: Path, folder: Path, by: str) -> dict:
    1645:def cmd_land(root: Path, ident: str, by: str) -> int:
    1802:def _shipped_uncommitted(root: Path, folder: Path) -> bool:
    1809:def _commit_failed(root: Path, folder: Path) -> bool:

### Call 3

Command:
    grep -n "def test_a_fail_after_a_refused_commit\|refused_commit\|def test_precheck\|def _factory_change\|def _ready\|^def _[a-z_]*(" tests/test_land.py | head -60
Exit: 0
Output:
    3112:def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
    3120:def _stack(root: Path, tree: Path, capsys, by: str = "auto") -> dict:
    3213:def _resolving(tmp_path: Path, capsys, edit: tuple[str, str]) -> tuple[Path, Path]:
    3340:def _landing(tmp_path: Path, capsys, config: str | None = None) -> tuple[Path, Path]:
    3356:def _replies(
    3649:def _move(root: Path, n: int) -> None:
    3656:def _bound(root: Path, moves: int) -> None:
    3663:def _behind_by(root: Path, n: int, start: int = 0) -> None:
    3674:def _behind_entry(root: Path, capsys) -> dict:
    3756:def _pass_behaviour(folder: Path, n: int) -> None:
    3763:def _agents_sections(text: str) -> list[str]:
    3877:def _registered(root: Path) -> Path:
    3887:def _file_idea(root: Path, register: Path, n: int) -> None:
    4042:def _asked(folder: Path, words: str = FIX_WORDS, ident: str = "R1", kind: str = "fix") -> str:
    4053:def _builder_edits(tree: Path, captured: dict):
    4346:def _already_made(root: Path, capsys, slug: str, by: str = "person") -> tuple[Path, Path, dict]:
    4496:def _land_step(folder: Path) -> dict | None:
    4501:def _committed_step(tree: Path, folder: Path, rev: str = "HEAD") -> dict | None:
    4691:def _landed_holding(tmp_path: Path, capsys) -> tuple[Path, Path]:
    4931:def _ci(state: str) -> dict:

### Call 4

Command:
    grep -n "checks_clearance\|land_verdict\|\"accept\"\|'accept'" plugins/factory/scripts/landing.py | head -40; sed -n 20,75p tests/test_land.py; sed -n 1250,1280p tests/test_land.py; grep -n "sys.argv\|def main\|__name__ == " plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    @needs_uv
    def test_a_failed_landing_commit_carries_git_s_error(tmp_path, capsys) -> None:
        """109 R7: a commit git refuses is reported with git's own words, never only its exit."""
        root = _repo(tmp_path)
        tree = _ready(root, "hooked", "hooked's one")
        _hook(root, "hook says no")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and "the commit failed" in out["refusals"][0], out
        assert "hook says no" in out["refusals"][0], out


    @needs_uv
    def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
        """109 R8: a landing that failed after `sdlc.py ship` and before its commit makes the commit
        when it runs again with the same `--by`: one commit, the message the first run would have
    8291:def main_checkout(root: Path) -> Path:
    9835:def main() -> int:
    9851:if __name__ == "__main__":

### Call 5

Command:
    S=$(mktemp -d /tmp/b308.XXXXXX) && echo $S && cat > $S/e2e.py <<'EOF'
    import json, os, subprocess, sys, tempfile
    from pathlib import Path

    wt = Path(sys.argv[1])
    sys.path.insert(0, str(wt / "tests"))
    import test_land as t

    FACTORY = wt / "plugins/factory/scripts/factory.py"


    def cli(cwd, *args):
        done = subprocess.run(
            ["uv", "run", "--quiet", "--script", str(FACTORY), *args],
            cwd=cwd, capture_output=True, encoding="utf-8",
        )
        try:
            out = json.loads(done.stdout)
        except ValueError:
            out = {"raw": done.stdout[-500:], "err": done.stderr[-500:]}
        return done.returncode, out


    def show(root, tree, label):
        code, batch = cli(root, "land-check")
        e = (batch.get("batch") or [{}])[0]
        print(f"  land-check[{label}] exit={code} clear={batch.get('clear')} "
              f"passed={[c['passed'] for c in e.get('checks', [])]} signals={e.get('signals')}")
        if "raw" in batch:
            print(batch)


    def land(tree, label):
        code, out = cli(tree, "land", "001", "--by", "auto")
        last = t._git(tree, "log", "-1", "--format=%B").splitlines()[-1]
        print(f"  land[{label}] exit={code} state={out.get('state')} refusals={out.get('refusals')} HEAD-last={last!r}")


    def start(slug):
        root = t._repo(Path(tempfile.mkdtemp(dir=sys.argv[2])))
        tree, folder = t._at_build(root, slug)
        code, out = cli(tree, "precheck", "001")
        print(f"  precheck exit={code} verdict={out.get('verdict')} ran={out.get('ran')}")
        code, out = cli(tree, "verdicts", "001")
        print(f"  verdicts next={out.get('next')}")
        t._staged(folder, "test")
        show(root, tree, "at test")
        t._hook(root, "hook says no")
        land(tree, "hook refuses")
        t._hook(root, None)
        return root, tree, folder


    print("A: refused commit, rerun")
    root, tree, folder = start("alpha")
    show(root, tree, "after refusal")
    land(tree, "rerun")

    print("B: refused commit, then a failing accept; then a passing one")
    root, tree, folder = start("bravo")
    (folder / "checks.md").write_text(t.CHECKS.replace("true", "false"), encoding="utf-8")
    code, out = cli(tree, "accept", "001")
    print(f"  accept exit={code} verdict={out.get('verdict')}")
    show(root, tree, "after FAIL")
    land(tree, "after FAIL")
    (folder / "checks.md").write_text(t.CHECKS, encoding="utf-8")
    code, out = cli(tree, "accept", "001")
    print(f"  accept exit={code} verdict={out.get('verdict')}")
    show(root, tree, "after PASS")
    land(tree, "after PASS")

    print("C: refused commit, then checks.md edited with no accept")
    root, tree, folder = start("charlie")
    (folder / "checks.md").write_text(t.CHECKS.replace("true", "false"), encoding="utf-8")
    show(root, tree, "edited, not run")
    EOF
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python $S/e2e.py "$PWD" $S
Exit: 0
Output:
      land[hook refuses] exit=1 state=refused refusals=['the commit failed: hook says no'] HEAD-last='init'
      land-check[after refusal] exit=0 clear=True passed=[True] signals=[]
      land[rerun] exit=0 state=committed refusals=[] HEAD-last='Sdlc-Landed: by=auto'
    B: refused commit, then a failing accept; then a passing one
      precheck exit=0 verdict=PASS ran=True
      verdicts next=stop
      land-check[at test] exit=0 clear=True passed=[True] signals=[]
      land[hook refuses] exit=1 state=refused refusals=['the commit failed: hook says no'] HEAD-last='init'
      accept exit=1 verdict=FAIL
      land-check[after FAIL] exit=0 clear=False passed=[False] signals=['acceptance checks to run: 1']
      land[after FAIL] exit=1 state=refused refusals=["the gate is the person's: acceptance checks to run: 1"] HEAD-last='init'
      accept exit=0 verdict=PASS
      land-check[after PASS] exit=0 clear=True passed=[True] signals=[]
      land[after PASS] exit=0 state=committed refusals=[] HEAD-last='Sdlc-Landed: by=auto'
    C: refused commit, then checks.md edited with no accept
      precheck exit=0 verdict=PASS ran=True
      verdicts next=stop
      land-check[at test] exit=0 clear=True passed=[True] signals=[]
      land[hook refuses] exit=1 state=refused refusals=['the commit failed: hook says no'] HEAD-last='init'
      land-check[edited, not run] exit=0 clear=True passed=[True] signals=[]

### Call 6

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev pytest -q -p no:cacheprovider -n 8 tests/test_land.py -k "precheck or checks or refused_commit or unvouched_pass or pass_recorded or auto_landing or commit_failed" tests/test_factory_loop.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...................................                                      [100%]
    35 passed in 39.73s

### Call 7

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev pytest -q -p no:cacheprovider -n 8 tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_archive.py::test_no_split_without_events_or_by_hand tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_train.py::test_train_begin_and_end_are_logged tests/test_autopilot.py::test_autopilot_takes_precheck tests/test_autopilot.py::test_land_batch_skips_a_current_pass tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........                                                                [100%]
    9 passed in 5.47s

### Call 8

Command:
    sed -n 2780,2840p plugins/factory/scripts/landing.py; sed -n 3926,4030p plugins/factory/scripts/landing.py; git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/factory.py    | 101 ++++++++---
     plugins/factory/scripts/landing.py    | 143 +++++++++++++--
     plugins/factory/scripts/run_state.py  |  23 ++-
     plugins/factory/skills/build/SKILL.md |  22 ++-
     plugins/factory/skills/land/SKILL.md  |  14 +-
     scripts/closing.py                    |  44 ++++-
     scripts/factory_records.py            |  64 ++++++-
     scripts/metrics.py                    |  74 +++++++-
     scripts/retro.py                      |  31 +++-
     tests/test_archive.py                 |  66 ++++++-
     tests/test_autopilot.py               |  54 +++++-
     tests/test_factory_depth.py           |  26 ++-
     tests/test_factory_loop.py            |  27 +++
     tests/test_land.py                    | 317 +++++++++++++++++++++++++++++++++-
     tests/test_metrics.py                 |  55 ++++++
     tests/test_modules.py                 |  15 ++
     tests/test_retro.py                   |  34 +++-
     tests/test_skills.py                  |   3 +-
     tests/test_train.py                   |  39 +++++
     24 files changed, 1151 insertions(+), 100 deletions(-)

### Call 9

Command:
    grep -n -A28 "^def accept_build\|^def uncommitted_build\|^def landed_build" plugins/factory/scripts/factory.py; grep -n '"--begin"\|add_argument("--by"\|"train"' plugins/factory/scripts/factory.py
Exit: 0
Output:
    7760-
    7761-def cmd_accept(root: Path, ident: str) -> int:
    7762-    """Run change `ident`'s acceptance checks through `sdlc.py accept`, in its worktree, and add
    7763-    the attempt to `build/land-accept.md`, in the gate file's shape: never reading or running
    7764-    `checks.md` itself. No skill's rule grants it, so the harness asks before a person's run; a
    7765-    landing train's loop runs it unasked only on a change as stacked whose checks
    7766-    `landing.checks_clearance()` clears: the commands the person's yes covered word for word, or
    7767-    changed ones both the read-only list and the approver cleared. Before
    7768-    the landing's commit it records the landing step `checks` (`_record_land()`), for the board;
    7769-    after, `recheck`, its own step after the gate."""
    7770-    folder, refusal = find_change(root, ident)
    7771-    if refusal:
    7772-        return emit({"refusals": [refusal]}, 1)
    227:    "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
    3711:        "train": {"k": int(train.group(1)), "n": int(train.group(2))} if train else None,
    3748:    if train := out.get("train"):
    3784:        out["train"] = {"k": train["order"].index(folder.name) + 1, "n": len(train["order"])}
    9718:        arg("--begin", dest="mode", action="store_const", const="begin"),
    9776:    "train",
    9778:    arg("--begin", nargs="+", metavar="NNN", help="start one over these changes"),

### Call 10

Command:
    cat > /tmp/b308.km2i1I/stale.py <<'EOF'
    import json, sys
    from pathlib import Path

    sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2]]
    src = (Path(sys.argv[2]) / "e2e.py").read_text()
    exec(src.split('print("A:')[0])

    print("C: refused commit, checks.md edited to fail, no accept, then land and train")
    root, tree, folder = start("delta")
    (folder / "checks.md").write_text(t.CHECKS.replace("true", "false"), encoding="utf-8")
    show(root, tree, "edited, not run")
    land(tree, "edited, not run")
    code, out = cli(root, "train", "--begin", "001", "--by", "auto")
    print(f"  train --begin exit={code} {out.get('refusals') or out.get('next')}")
    code, out = cli(root, "train")
    print(f"  train exit={code} next={out.get('next')} change={out.get('change')} {out.get('refusals') or ''}")
    print("  accept verdicts:", [l for l in (folder / "build/land-accept.md").read_text().splitlines() if l.startswith("Verdict")])

    print("D: why verdicts stops on this fixture")
    root = t._repo(Path(tempfile.mkdtemp(dir=sys.argv[2])))
    tree, folder = t._at_build(root, "echo")
    code, out = cli(tree, "verdicts", "001")
    print("  before precheck:", out.get("next"), out.get("problems"))
    EOF
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared && PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/b308.km2i1I/stale.py "$PWD" /tmp/b308.km2i1I
Exit: 0
Output:
    C: refused commit, checks.md edited to fail, no accept, then land and train
      precheck exit=0 verdict=PASS ran=True
      verdicts next=stop
      land-check[at test] exit=0 clear=True passed=[True] signals=[]
      land[hook refuses] exit=1 state=refused refusals=['the commit failed: hook says no'] HEAD-last='init'
      land-check[edited, not run] exit=0 clear=True passed=[True] signals=[]
      land[edited, not run] exit=0 state=committed refusals=[] HEAD-last='Sdlc-Landed: by=auto'
      train --begin exit=0 None
      train exit=0 next=close change=001-delta
      accept verdicts: ['Verdict: PASS']
    D: why verdicts stops on this fixture
      before precheck: stop ['build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it cites can be checked']

### Call 11

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/b308.km2i1I/e2e.py "$PWD" /tmp/b308.km2i1I
Exit: 0
Output:
      land[hook refuses] exit=1 state=refused refusals=['the commit failed: hook says no'] HEAD-last='init'
      land-check[after refusal] exit=0 clear=True passed=[True] signals=[]
      land[rerun] exit=0 state=committed refusals=[] HEAD-last='Sdlc-Landed: by=auto'
    B: refused commit, then a failing accept; then a passing one
      precheck exit=0 verdict=PASS ran=True
      verdicts next=stop
      land-check[at test] exit=0 clear=True passed=[True] signals=[]
      land[hook refuses] exit=1 state=refused refusals=['the commit failed: hook says no'] HEAD-last='init'
      accept exit=1 verdict=FAIL
      land-check[after FAIL] exit=0 clear=False passed=[False] signals=['acceptance checks to run: 1']
      land[after FAIL] exit=1 state=refused refusals=["the gate is the person's: acceptance checks to run: 1"] HEAD-last='init'
      accept exit=0 verdict=PASS
      land-check[after PASS] exit=0 clear=True passed=[True] signals=[]
      land[after PASS] exit=0 state=committed refusals=[] HEAD-last='Sdlc-Landed: by=auto'
    C: refused commit, then checks.md edited with no accept
      precheck exit=0 verdict=PASS ran=True
      verdicts next=stop
      land-check[at test] exit=0 clear=True passed=[True] signals=[]
      land[hook refuses] exit=1 state=refused refusals=['the commit failed: hook says no'] HEAD-last='init'
      land-check[edited, not run] exit=0 clear=True passed=[True] signals=[]

### Call 12

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/b308.km2i1I/stale.py "$PWD" /tmp/b308.km2i1I
Exit: 0
Output:
    C: refused commit, checks.md edited to fail, no accept, then land and train
      precheck exit=0 verdict=PASS ran=True
      verdicts next=stop
      land-check[at test] exit=0 clear=True passed=[True] signals=[]
      land[hook refuses] exit=1 state=refused refusals=['the commit failed: hook says no'] HEAD-last='init'
      land-check[edited, not run] exit=0 clear=True passed=[True] signals=[]
      land[edited, not run] exit=0 state=committed refusals=[] HEAD-last='Sdlc-Landed: by=auto'
      train --begin exit=0 None
      train exit=0 next=close change=001-delta
      accept verdicts: ['Verdict: PASS']
    D: why verdicts stops on this fixture
      before precheck: stop ['build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it cites can be checked']

