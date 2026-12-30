# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bbba4937-a15a-471b-924f-89f8c712f019
Task: build

### Call 1

Command:
    ls .sdlc/work/691-landing-tests-split-by-subject/ && cat .sdlc/work/691-landing-tests-split-by-subject/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    **The proof of the move** is a script of the build's own, run and shown in its report rather than kept
    in the suite: each test of the old files is in exactly one new place, its syntax tree equal once a
    helper's prefix is taken off, its comments and marks equal; the collected tests before and after differ
    only by what this change adds; and, for a changed path in each trigger list, the tests a round runs
    after hold every one it runs before.

    **Nits taken in:** 2026-12-30-70, 2026-12-30-71.

    - **-70:** `land_parts()` gives each assumed default the lines it replaced, followed back through the
      ledger's `superseded_by`, and `_assumed_shown()` adds them: `(replaces D2, raised by the security
      reviewer in round 1)`, in the ledger's own words for who raised it. A line that replaced none reads as
      it does today.
    - **-71:** `GIT_PUSH`'s first argument takes an attribute as well as a name, with a planted case of each.

    **Steps:** take the before figures; move one family, then the other, the suite green after each; update
    the lists; add the two nits, each test first; plant the faults; run the proof, then `./check.sh`.
    ?? .sdlc/work/
    75dc1e74 Close 726-change-pr-and-direct-landing-in-their-own-module
    2fed9a82 A change's pull request and direct landing have a module of their own
    4f682e4c Close 693-defaults-confirmed-not-asked

### Call 2

Command:
    wc -l tests/test_train.py tests/test_land.py tests/factory_helpers.py tests/train_driver.py tests/round_gate.py tests/in_process.py && grep -n "^# \|^# ---\|^#: \|^##" tests/test_train.py | head -80; echo $SDLC_CPUS
Exit: 0
Output:
    6718:# put-back's one `git status` for the edits left outside the ejected change's folder (634). 494
    6719:# once each `sdlc.py` command asks git each question once (671), the bound that exactly.
    6763:# The git calls the steps a driven train of three takes (`land`, `gate --land`, `land --close`)
    6764:# start in this process, at most: measured at 149 with the step memos (326 R6, notes.md), and at
    6765:# 395 with `git_memo` stood out; 146 on the base branch before 388, 142 with every command's memo
    6766:# and the base's `factory.toml` read once a commit (388 R9, its notes.md), and 142 still with 407's
    6767:# cuts to the readings. Measured again at 156 on 2026-12-20 (487), on the base after 484 landed,
    6768:# whose calls had grown to meet the old bound exactly: the bound is that plus 10%, so the next
    6769:# change that adds a git call to a landing step has room.
    6773:# ---------------------------------------------------------------- a kept change at landing (311)
    6835:# ------------------------------------------------- a fix a train stored before 456 (R21)
    6875:# ---------------------------------------------------------------- the host's deploy (448)
    7015:# ---------------------------------------------------------------- 581: the yes covers patch rounds
    7638:# ------------------------------------------- a put-back keeps a stopped round's edits (634)
    7963:# ---------------------------------------------------------------- the marshal (596)
    8979:# ---------------------------------------------------------------- 604: the marshal adds a change
    9309:# ---------------------------------------------------------------- 614: two faults patched together
    9311:# A check that names each file it refuses on a line of its own.
    9906:# ------------------------------------------------- the landing runs once on the yes (632)
    1

### Call 3

Command:
    sed -n 1,100p tests/test_train.py
Exit: 0
Output:
    INBOX = ".sdlc/work/inbox.md"
    REGISTER = "# Inbox\n\n> The register.\n\n## [2026-10-01-1] [idea] Keep drafts\n\nThe first.\n"


    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True
        )
        return out.stdout.strip()


    def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
        capsys.readouterr()
        code = fn(*args, **kwargs)
        return code, json.loads(capsys.readouterr().out)


    # ---------------------------------------------------------------- close's lock (R12–R15)

### Call 4

Command:
    grep -n "^# --" tests/test_land.py; sed -n 1,120p tests/test_land.py
Exit: 0
Output:
        clone = tmp_path / "clone"
        _plugin(clone, "sdlc", "1.7.0")
        (clone / "scripts").mkdir()
        (clone / "scripts" / "sdlc.py").write_text("", encoding="utf-8")
        _plugin(clone / "plugins" / "factory", "sdlc-factory", "1.8.0")
        found, why = factory.sdlc_path(clone / "plugins" / "factory")
        assert found is None and "version 1.7.0" in why and "one version" in why


    # ---------------------------------------------------------------- pinned to its own version (269)


    def test_the_factory_names_the_own_script_variable_as_sdlc_does() -> None:
        """269 R6: the factory's name for the variable that stops `sdlc.py`'s own-script handoff is a
        copy of `sdlc.py`'s, never an import."""
        assert factory.OWN_SCRIPT_ENV == sdlc.OWN_SCRIPT_ENV
        assert factory.OWN_SCRIPT_ENV in factory.UNSET_FOR_SDLC


    @pytest.mark.portable

### Call 5

Command:
    cat tests/round_gate.py; grep -n "test_train\|test_land\b\|test_land\.\|test_land\"" -r tests/*.py pyproject.toml .sdlc/config.toml scripts plugins docs README.md AGENTS.md check.sh .github | grep -v "^tests/test_train.py\|^tests/test_land.py"
Exit: 0
Stages: 0 0
Output:
    tests/test_round_gate.py:586:    for path in ("tests/test_train.py", "tests/test_land.py"):
    tests/test_round_gate.py:604:    assert "plugins/factory/scripts/landing.py" in loads(ROOT / "tests/test_train.py")
    tests/test_round_gate.py:605:    assert "tests/train_driver.py" in loads(ROOT / "tests/test_land.py")
    tests/test_retro.py:10201:    bare, flagged = ran("tests/test_train.py"), ran("--paths", "tests/test_train.py")
    tests/test_retro.py:10202:    assert bare == flagged and bare[-1] == ["tests/test_train.py"], (bare, flagged)
    tests/train_driver.py:5:under a name of its own. `tests/test_train.py` and `tests/test_land.py` both drive trains with it
    scripts/metrics.py:2088:# pinned to it by `tests/test_land.py`.
    .sdlc/config.toml:9:# test_train.py, test_land.py and test_retro.py unless the round touches their code
    tests/test_train_lifecycle.py:5:reader its cell. `test_train.py` holds what a train does; this holds which state each command leaves
    tests/test_train_lifecycle.py:33:from test_train import _three
    tests/test_train_lifecycle.py:338:def test_train_members_reads_as_read_train(tmp_path, monkeypatch, text) -> None:
    tests/test_train_lifecycle.py:351:def test_train_members_never_raises_on_a_garbled_entry() -> None:
    scripts/sdlc.py:14501:# `_nit_section()`), read by `inbox-commit` before it retires a nit; `tests/test_land.py` pins them.
    pyproject.toml:44:  "real_processes: keeps real child processes, which test_train.py, test_land.py, test_factory_seed.py and test_factory_spike.py otherwise run in-process (tests/in_process.py); every marked test is named in REAL_PROCESS_TE
    scripts/run_records.py:1715:# `tests/test_train_lifecycle.py`.
    plugins/factory/scripts/factory.py:13171:# The release impacts, a copy of `sdlc.py`'s `IMPACTS`, pinned by `tests/test_train.py`: what a
    docs/CONTRIBUTING.md:127:`tests/test_train.py`, `tests/test_land.py`, `tests/test_factory_seed.py` and
    docs/CONTRIBUTING.md:148:`tmp_path` tests of `tests/test_train.py`, `tests/test_land.py` and `tests/test_retro.py`. They
    docs/CONTRIBUTING.md:412:| `TRAIN_LIFECYCLE` | the landing train's | `train_state()` | `tests/test_train_lifecycle.py` |
    docs/CONTRIBUTING.md:413:| `MEMBER_LIFECYCLE` | one change's in the train | `member_state()` | `tests/test_train_lifecycle.py` |

### Call 6

Command:
    grep -n "__file__\|__name__\|globals()\|inspect\.\|sys.modules" tests/test_train.py tests/test_land.py; grep -rn "test_train\|test_land" tests/conftest.py tests/remote_gate.py tests/impact*.py check.sh .github 2>/dev/null; grep -n "import\|trains\." tests/test_patch_round.py | head -40; grep -n "_three" tests/test_train_lifecycle.py | head -3
Exit: 0
Stages: 0 0
Output:
    5:from __future__ import annotations
    7:import hashlib
    8:import json
    9:import re
    10:import uuid
    11:from pathlib import Path
    13:import in_process
    14:import pytest
    15:import test_evidence_record as evidence_tests
    16:import test_train as trains
    17:from factory_helpers import (
    685:    import importlib.util
    687:    spec = importlib.util.spec_from_file_location(
    690:    module = importlib.util.module_from_spec(spec)
    1085:@trains.needs_uv
    1091:    in_process.in_process(monkeypatch, trains.factory, trains.sdlc)
    1092:    marshal = trains._ruling(round="RULING: CONTINUE\nWHY: another round\n")
    1093:    root, trees, readings = trains._round_called(
    33:from test_train import _three
    55:    ready = _three(where, n=2)[0]

### Call 7

Command:
    sed -n 1,80p tests/in_process.py; grep -n "REAL_PROCESS_TESTS" -r tests | grep -v "^tests/in_process.py:2[0-9]:"; sed -n 1,30p tests/test_round_gate.py; sed -n 560,640p tests/test_round_gate.py
Exit: 0
Output:
        (tmp_path / "helper_a.py").write_text("from helper_b import x\nfactory.parking\n", "utf-8")
        (tmp_path / "helper_b.py").write_text("sdlc.metrics\n", encoding="utf-8")
        sample = tmp_path / "test_sample.py"
        sample.write_text(
            "import helper_a\n"
            'mod = _load("x", ROOT / "plugins" / "factory" / "scripts" / "factory.py")\n'
            "def test_x():\n"
            "    sdlc.closing.cmd_close\n",
            encoding="utf-8",
        )
        assert loads(sample, ("tests/helper_a.py",), tmp_path) == {
            "tests/helper_a.py",
            "tests/helper_b.py",
            "plugins/factory/scripts/factory.py",
            "scripts/closing.py",
            "plugins/factory/scripts/parking.py",
        }
        assert "scripts/metrics.py" in loads(
            sample, ("tests/helper_a.py", "tests/helper_b.py"), tmp_path
        )

### Call 8

Command:
    sed -n 395,452p tests/test_land.py; sed -n 1,60p tests/factory_helpers.py; grep -n "^def \|^[A-Z_a-z]* = \|^class " tests/factory_helpers.py
Exit: 0
Output:
    337:def _gate(root, capsys) -> tuple[int, dict]:
    341:def _fixed(root: Path, n: int = 1) -> None:
    351:def _step(root: Path) -> Path:
    355:def _fields(root: Path) -> dict:
    362:RECONSIDERED = (
    369:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    379:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    386:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    389:def _commit_on_main(root: Path, name: str, text: str) -> None:
    395:def _files(folder: Path) -> dict[str, bytes]:
    403:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    409:UPGRADE_Q = (
    412:UPGRADE_LINE = (
    418:def _tier1_run(
    433:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    448:PSI = "some avg10={} avg60=0.00 avg300=0.00 total=1\nfull avg10=0.00 avg60=0.00 total=0\n"
    449:MEMINFO = "MemTotal:       {} kB\nMemFree:          1000 kB\nMemAvailable:   {} kB\n"
    450:PRESSURE_SAMPLES = [
    485:ANSWER_LEDGER = (
    490:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:

### Call 9

Command:
    grep -n "test_train\|test_land\|global \|setattr(sys\|trains\b" tests/test_train.py tests/test_land.py | head -30; python3 - <<'EOF'
    import ast
    for f in ["tests/test_train.py","tests/test_land.py"]:
        t=ast.parse(open(f).read())
        for n in t.body:
            if not isinstance(n,(ast.FunctionDef,ast.ClassDef,ast.Assign,ast.AnnAssign,ast.Import,ast.ImportFrom)) and not (isinstance(n,ast.Expr) and isinstance(n.value,ast.Constant)):
                print(f,n.lineno,ast.unparse(n)[:100])
    EOF
Exit: 0
Output:
    tests/test_train.py:2141:def test_train_resolve_runs_no_role_but_the_resolver(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3098:def test_train_run_stops_on_a_hand_written_record(tmp_path, capsys, monkeypatch, record, n) -> None:
    tests/test_train.py:3137:def test_train_run_records_each_step(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3259:def test_train_run_stops_at_a_failed_step(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3291:def test_train_run_retries_a_step_that_met_gits_lock(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3306:def test_train_run_stops_naming_the_lock_once_its_tries_are_spent(
    tests/test_train.py:3349:def test_train_run_never_retries_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3363:def test_train_run_stops_at_an_agents_problem(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3373:def test_train_run_stops_at_a_resolve_with_no_conflict(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3384:def test_train_run_stops_at_the_trains_stop(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3395:def test_train_run_never_runs_a_prompted_command(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3415:def test_train_run_stops_at_a_kept_change_and_resumes(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3702:def test_train_run_stops_at_a_refused_push(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3731:def test_train_run_stops_when_nothing_moves(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3754:def test_train_run_ejects_a_gate_fault_and_lands_the_rest(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3874:def test_train_run_cancels_between_steps(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3905:def test_train_run_starts_a_rounds_reviewers_together(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:4398:def test_train_begin_records_the_findings_its_yes_saw(tmp_path, capsys) -> None:
    tests/test_train.py:4677:def test_land_checks_refuses_outside_a_changed_train_change(tmp_path, capsys, monkeypatch):
    tests/test_train.py:5246:def test_train_run_says_a_build_was_reused(tmp_path, capsys, monkeypatch) -> None:

### Call 10

Command:
    grep -o "trains\.[A-Za-z_]*" tests/test_patch_round.py | sort | uniq -c; grep -rn "import test_\|from test_" tests | grep -v "^tests/test_.*:.*test_evidence_record\b" | head; sed -n 55,70p tests/factory_helpers.py
Exit: 0
Output:
    tests/test_register_github.py:795:    import test_archive as ta
    tests/test_register_github.py:1206:    import test_archive as ta
    tests/test_factory_agent.py:2691:    import test_patch_round as patches
    tests/test_pr_reading.py:16:import test_pull_request as pr
    ## Approach

    Keep it.
    """


    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
        )
        return out.stdout.strip()


    def slug_holding(monkeypatch, *words: str) -> Path:
        """Run the factory as if from a worktree whose slug holds `words` (443): a builder's prompt
        names `factory.FACTORY_SCRIPT` by its path (`check_line()`), so a test asserting one of the

### Call 11

Command:
    mkdir -p /tmp/691 && cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject && git show HEAD:tests/test_train.py > /tmp/691/old_test_train.py && git show HEAD:tests/test_land.py > /tmp/691/old_test_land.py && git show HEAD:tests/factory_helpers.py > /tmp/691/old_factory_helpers.py && uv run --group dev pytest --co -q tests/test_train.py tests/test_land.py tests/test_patch_round.py tests/test_train_lifecycle.py -p no:randomly 2>/dev/null | grep "::" | sed 's#^tests/##' > /tmp/691/before_ids.txt; wc -l /tmp/691/before_ids.txt; uv run --group dev pytest --co -q 2>/dev/null | tail -2
Exit: 0
Stages: 0 0
Output:
         978 /tmp/691/before_ids.txt

    12006 tests collected in 21.00s

### Call 12

Command:
    cd /tmp/691 && cat > train.json <<'EOF'
    {"source": "/tmp/691/old_test_train.py", "dir": "/tmp/691/out", "module": "train_helpers",
     "per_file": ["pytestmark", "_in_process", "_editor_fails"],
     "forced": ["ROOT", "_load", "factory", "sdlc", "REVIEWED", "needs_uv", "_ruling", "_round_called", "_three"],
     "files": {
      "test_close_lock": ["close's lock"],
      "test_train": ["the train's repo", "land stops at its commit", "the question (R16)", "driving a train as", "stacking and closing", "the person's impact", "the base moves under", "a move of the register alone", "waiting its turn", "a resolution leaves it clean", "one driver for a train", "an ejection leaves", "an ejection's row", "one reading asks git once", "each landing step asks git", "a kept change at landing", "a fix a train stored", "the host's deploy"],
      "test_train_gate": ["the gate, once", "commands.build", "a green build reused", "a green round gate reused", "bisected by", "a landing gate and a bisect run remotely", "a train of one"],
      "test_train_loop": ["the loop: train --run", "acceptance checks as stacked", "the landing runs once"],
      "test_train_marshal": ["the marshal (596)", "604: the marshal", "614: two faults"],
      "test_train_patch": ["581: the yes", "a put-back keeps"]
     },
     "docstrings": {"train_helpers": "X", "test_close_lock": "X", "test_train": "X", "test_train_gate": "X", "test_train_loop": "X", "test_train_marshal": "X", "test_train_patch": "X"}
    }
    EOF
    mkdir -p out && python3 split.py train.json > train_summary.json; tail -c 3000 train_summary.json; wc -l out/*.py
Exit: 0
Output:
       "test_the_leak_scan_reads_what_the_landing_pushes",
       "test_the_loop_reports_released_holds",
       "test_train_resolve_runs_no_role_but_the_resolver",
       "test_train_run_says_a_build_was_reused",
       "test_train_run_says_a_gate_was_reused",
       "test_train_run_skips_the_resolver_on_a_replay",
       "test_which_changes_call_for_the_build",
       "test_without_bisect_check_every_prefix_runs_check"
      ]
     }
    }
         759 out/test_close_lock.py
        3000 out/test_train_gate.py
        2004 out/test_train_loop.py
        1965 out/test_train_marshal.py
         976 out/test_train_patch.py
        1559 out/test_train.py
         544 out/train_helpers.py
       10807 total
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 13

Command:
    cd /tmp/691 && awk 'NR>=1341 && NR<=2724 && /^def |^# /{print NR": "$0}' old_test_train.py | cut -c1-120
Exit: 0
Stages: 0 0
Output:
    2325: def test_resolve_continue_refuses_when_status_cant_be_read(tmp_path, capsys, monkeypatch) -> None:
    2340: def _refused_resolution(tmp_path: Path, capsys) -> tuple[Path, Path, Path]:
    2357: def _train_entry(root: Path, name: str) -> dict:
    2362: def test_an_ejected_change_stays_ejected_after_resolve_continue(tmp_path, capsys) -> None:
    2378: def test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry(tmp_path, capsys) -> None:
    2397: def _refusing_commits(root: Path, refuse: bool) -> None:
    2411: def test_a_rerun_commit_that_lands_clears_the_trains_refusal(tmp_path, capsys) -> None:
    2432: def _moving(tmp_path: Path, deletes_second: bool) -> tuple[Path, list[Path]]:
    2454: def _carrying(tree: Path, files: list[str]) -> None:
    2464: def test_a_modify_delete_conflict_reaches_the_resolver_and_lands(
    2500: def test_a_staged_modify_delete_resolution_lands(
    2533: def test_a_path_staged_as_kept_is_no_deletion(tmp_path, capsys) -> None:
    2548: def test_a_moved_file_the_resolution_deleted_is_not_carried(tmp_path, capsys) -> None:
    2570: def test_a_deleted_both_modified_file_is_refused(tmp_path, capsys, staged) -> None:
    2591: def test_a_modify_delete_resolution_outside_the_moved_files_is_refused(tmp_path, capsys) -> None:
    2606: def test_a_staged_path_the_replayed_commit_doesnt_own_is_refused(tmp_path, capsys) -> None:
    2664: def test_resolve_continue_with_no_rebase_under_way_is_refused(tmp_path, capsys) -> None:
    2688: def test_resolve_continue_reads_rebase_head_once(tmp_path, capsys, monkeypatch) -> None:
    2724: # ------------------------------------------------------------- the base moves under the train (R10)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 14

Command:
    cd /tmp/691 && sed -n 1772,1782p old_test_train.py; grep -n "R5\|R6\|R7\|R8\|R17" old_test_train.py | sed -n 1,20p | cut -c1-140
Exit: 0
Stages: 0 0 0
Output:
    482:    inherited hold to the end; R8: neither variable reaches a process it starts."""
    743:    """451 R5: `_handoff()` lets its hold go on the first line that is exactly `RELEASE_LINE` and
    796:    """451 R6: with no line, or a line with another token, the parent's hold stands until the
    813:    """451 R7: an exception leaving `_handoff()`'s wait, an interrupt included, kills the child
    1341:# -------------------------------------------------- the gate, once; a red tip bisected (R5–R8, R17)
    1376:    """R5: a train of three with no red gate, no fix and no move runs the base branch's check
    1379:    R17: each landed change's commit holds `runs/land-train.md` with its place, what it stacked
    1383:    `READING_GIT_BOUND`, under half what they started before the memo. 326 R6: the git calls
    1422:    # R17: each change's place in the train.
    1444:    """R6, R7: a check that fails while change 2's file exists: the tip is red, the prefixes are
    1470:    # R7: nothing of 2 on the base branch; its branch back as it was, with its reason.
    1504:    """R8: a landing review that keeps a change in change 2 ejects change 2 alone; 1 and 3 land."""
    1550:    """R8: change 2's acceptance check passes on its own but fails once stacked on change 1
    1680:    """511 R5: change 2's check compares against `"$SDLC_BASE"`, which as stacked is the train's
    1698:    """511 R5: the same check written with `git merge-base HEAD main` passes before the stack and
    1714:    """R8: change 2's behaviour check gives verdict lines that disagree, none of them first (a
    1888:    """289 R5: a change its landing review ejects has `runs/land-resolution` removed from its
    1906:    """289 R5: `train --stop` keeps the resolution in the change's pre-train commit."""
    1919:    """289 R6, R7: a change the gate ejected lands again over the same conflict: its kept
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 15

Command:
    cd /tmp/691 && python3 - <<'EOF'
    p='split.py'; s=open(p).read()
    s=s.replace('''    text = Path(cfg["source"]).read_text()
    ''','''    text = Path(cfg["source"]).read_text()
        lines = text.splitlines(keepends=True)
        for at, line in sorted(cfg.get("inject", []), reverse=True):
            lines[at - 1 : at - 1] = [line + "\\n", "\\n", "\\n"]
        text = "".join(lines)
    ''')
    s=s.replace('''        if kind == "stmt" and not isinstance(node, (ast.Import, ast.ImportFrom)):''','''        if kind == "stmt" and not isinstance(node, (ast.Import, ast.ImportFrom)) and not (
                isinstance(node, ast.FunctionDef) and node.name.startswith("test_")
            ):''')
    open(p,'w').write(s)
    import json
    c=json.load(open('train.json'))
    c["inject"]=[[1781,"# ---------------------------------------------------------- a stack conflict resolved once (289)"]]
    c["files"]["test_train_resolve"]=["a stack conflict resolved once"]
    c["docstrings"]["test_train_resolve"]="X"
    json.dump(c,open('train.json','w'),indent=1)
    EOF
    rm -rf out && mkdir out && python3 split.py train.json > train_summary.json; python3 -c "
    import json;d=json.load(open('/tmp/691/train_summary.json'));print(len(d['module']), d['module']);
    [print(k, v) for k,v in d['placed'].items() if k!='__module__']" | cut -c1-600; wc -l out/*.py
Exit: 0
Output:
    unused helper ['_of_two']
    25 ['INBOX', 'LIGHT_LISTED', 'LIGHT_PATH', 'REGISTER', 'REVIEWED', 'ROOT', '_adding_more', '_asking_more', '_begin', '_config', '_git', '_keeping', '_keeping_all', '_keeping_once', '_load', '_ready', '_repo', '_reviewed', '_round_called', '
    test_train_marshal ['FAULT_BB', 'FAULT_PAIR', 'SAYS_EACH', '_adds', '_after_round_call', '_ask_lines', '_bisect_gates', '_checked', '_crafted', '_depends', '_landed_line', '_marshal_called', '_of_two', '_own_fix', '_paired_at', '_plan_refus
    test_train_gate ['FORBIDDEN', 'LEAK', 'NARROW', 'NARROW_REMOTE', 'REMOTE_SEEN', 'SEEN', 'TERM', '_as_person', '_bisect_state', '_bisected', '_build_failed', '_build_repo', '_closes', '_commands', '_fresh_before_begin', '_gate_attempts', '_g
    test_train ['COMPARED', 'READING_GIT_BOUND', 'STEP_GIT_BOUND', 'TRAIN_GIT_BOUND', 'WAITING', '_a_landed_change', '_commit', '_counted_readings', '_entry', '_file_an_idea', '_first_parent', '_folder', '_landed_alone', '_move', '_ran', '_read
    test_train_patch ['FIXED_REPORT', 'SAYS_FAIL', '_adding', '_asking_again', '_back_of', '_claiming', '_clashing', '_clashing_halfway', '_fixing', '_fixing_more', '_fixing_then_more', '_named', '_narrow', '_nothing', '_pre_of', '_red_middle',
    test_train_resolve ['RESOLUTION', '_carrying', '_conflicting', '_failed', '_moving', '_no_resolver', '_outside_folder', '_red_while', '_refused_resolution', '_refusing_commits', '_resolving', '_stages', '_train_entry']
    test_train_loop ['APPROVED', 'BLOCKING_CHECK', 'CHECKS_HEAD', 'EJECT_ON_CHECKS', 'FAILED_NOTE', 'KEEPS', 'LOCKED', 'READ_ONLY_PASSES', 'READ_ONLY_REFUSALS', 'SCRIPT', 'STARTED_WITHIN', '_answers', '_asked', '_begun', '_behind_one', '_cases_
    test_close_lock ['_FakeChild', '_Stderr', '_close_env', '_fake_children', '_holding', '_parent', '_plain_repo', '_plugin_copy', '_script_change', '_shipped', '_stub_main', '_taker', '_until', '_waits_on']
    __each__ ['_editor_fails', '_in_process', 'pytestmark']
         792 out/test_close_lock.py
        2072 out/test_train_gate.py
        2050 out/test_train_loop.py
        1948 out/test_train_marshal.py
        1010 out/test_train_patch.py
        1016 out/test_train_resolve.py
        1629 out/test_train.py
         273 out/train_helpers.py
       10790 total
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 16

Command:
    cd /tmp/691 && python3 - <<'EOF'
    p='split.py'; s=open(p).read()
    s=s.replace('''    deps = {i: used(owner[i][1]) & set(defs) for i in set(defs.values())}''','''    deps = {
            i: used(node) & set(defs)
            for i, (kind, node, chunk, sec) in enumerate(owner)
            if kind == "stmt"
        }''')
    open(p,'w').write(s)
    EOF
    rm -rf out && mkdir out && python3 split.py train.json > train_summary.json; python3 -c "
    import json;d=json.load(open('/tmp/691/train_summary.json'));print(len(d['module']), d['module']);
    [print(k, len(v)) for k,v in d['placed'].items() if k!='__module__']" | cut -c1-2600; wc -l out/*.py
Exit: 0
Output:
    58 ['FIXED_REPORT', 'INBOX', 'LIGHT_LISTED', 'LIGHT_PATH', 'REGISTER', 'REVIEWED', 'ROOT', 'SAYS_FAIL', 'SCRIPT', 'STARTED_WITHIN', '_adding', '_adding_more', '_answers', '_asking_more', '_begin', '_claiming', '_closes', '_commit', '_config
    test_train_marshal 24
    test_train_resolve 7
    __each__ 3
    test_train_loop 24
    test_close_lock 12
    test_train_patch 13
    test_train 11
    test_train_gate 37
         759 out/test_close_lock.py
        2091 out/test_train_gate.py
        2004 out/test_train_loop.py
        1965 out/test_train_marshal.py
         976 out/test_train_patch.py
         981 out/test_train_resolve.py
        1559 out/test_train.py
         544 out/train_helpers.py
       10879 total
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 17

Command:
    cd /tmp/691 && sed -n 1,80p out/train_helpers.py; sed -n 1,90p out/test_train_gate.py
Exit: 0
Output:
    def test_this_files_steps_run_in_process() -> None:
        """349 R6: outside the boundary set this file's fixture puts the stand-ins in place, so a
        loop step and an `sdlc.py` call run in this process, and a script process is refused."""
        assert factory._sdlc.__module__ == "in_process" and hasattr(factory._sdlc, "__wrapped__")
        assert factory.train._run_one.__module__ == "in_process"
        assert factory.train._run_group.__module__ == "in_process"
        with pytest.raises(in_process.InProcessRefused, match="sdlc.py"):
            subprocess.run([sys.executable, str(ROOT / "scripts" / "sdlc.py"), "config"])


    @pytest.fixture(autouse=True)
    def _editor_fails(monkeypatch) -> None:
        """334: an editor that fails, so a rebase that lost its own `GIT_EDITOR=true` fails here
        rather than taking the shell's."""
        monkeypatch.setenv("GIT_EDITOR", "false")
    # -------------------------------------------------- the gate, once; a red tip bisected (R5–R8, R17)


    @needs_uv
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 18

Command:
    cd /tmp/691 && grep -n "pytest.fixture" out/*.py | grep -v "autouse=True)" ; grep -c "pytest.fixture" old_test_train.py
Exit: 0
Output:
    out/test_train_gate.py:1762:@pytest.fixture
    out/train_helpers.py:235:@pytest.fixture
    4
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 19

Command:
    cd /tmp/691 && sed -n 230,245p out/train_helpers.py; grep -rln "_plain_repo\b\|\b_repo\b" out/ | head; grep -n "def _repo\|^def _plain" -A3 out/train_helpers.py | head
Exit: 0
Stages: 0 0
Output:
    ) -> tuple[Path, list[Path]]:
        """A host with three ready changes (or the first `n`), each editing a file of its own; with
    out/test_train.py
    out/test_train_marshal.py
    out/test_train_resolve.py
    out/test_train_gate.py
    out/train_helpers.py
    out/test_close_lock.py
    out/test_train_loop.py
    out/test_train_patch.py
    64:def _plain_repo(tmp_path: Path) -> Path:
    65-    """A repo with a register, its changes made by `sdlc.py new` in process: no `uv`."""
    66-    root = tmp_path / "repo"
    67-    root.mkdir()
    --
    102:def _repo(tmp_path: Path, check: str | None = None, light: bool = True) -> Path:
    103-    """A scratch host on `main`; with `check`, its base branch names that `[commands] check`; with
    104-    `light`, as most real runs are, it lists a sensitive path no change here touches, so a run
    105-    reviews at the light depth (`LIGHT_LISTED`); a test that needs the full depth passes
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 20

Command:
    cd /tmp/691 && grep -n "ejecting" out/test_*.py | head; grep -rn "noqa" <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/tests/*.py | head -5; grep -n "fixture" <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/tests/conftest.py | head
Exit: 0
Stages: 0 0
Output:
    out/test_train_gate.py:975:@pytest.mark.usefixtures("ejecting")
    out/test_train_gate.py:1011:@pytest.mark.usefixtures("ejecting")
    out/test_train_gate.py:1380:@pytest.mark.usefixtures("ejecting")
    out/test_train_gate.py:1407:@pytest.mark.usefixtures("ejecting")
    <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/tests/impact_map.py:94:    except Exception:  # noqa: BLE001 - recording never changes what a test does
    <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/tests/impact_map.py:114:    except Exception:  # noqa: BLE001 - recording never changes what a test does
    <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/tests/impact_map.py:474:    except Exception as error:  # noqa: BLE001 - any failure writes nothing
    <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/tests/remote_gate.py:888:    except Exception:  # noqa: BLE001 - the forecast never changes a gate
    <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/tests/remote_gate.py:1052:        except Exception:  # noqa: BLE001 - measuring never changes a gate
    142:    that isn't collected, or a test of the set that takes a fixture, is a usage error."""
    221:    an id the set names isn't collected or a test kept takes a fixture."""
    228:        raise pytest.UsageError(f"--static's tests stay static; each takes a fixture: "
    257:@pytest.fixture(scope="session", autouse=True)
    290:@pytest.fixture(scope="session", autouse=True)
    307:@pytest.fixture(scope="session", autouse=True)
    320:@pytest.fixture(scope="session", autouse=True)
    354:@pytest.fixture(autouse=True)
    362:@pytest.fixture
    377:@pytest.fixture(autouse=True)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 21

Command:
    sed -n '/\[tool.ruff/,/^\[tool.pytest/p' pyproject.toml; sed -n '/\[tool.pytest/,$p' pyproject.toml | head -30
Exit: 0
Stages: 0 0
Output:
    line-length = 100
    target-version = "py311"

    [tool.ruff.lint]
    select = ["E", "F", "I", "UP", "B", "SIM"]

    [tool.pytest.ini_options]
    [tool.pytest.ini_options]
    testpaths = ["tests"]
    # The Windows CI job runs only these: a test that must pass there too is marked, so the job's
    # reach is written down rather than implied.
    markers = [
      "portable: must pass on Windows too; the Windows CI job runs only these",
      "browser: drives a page in Chromium through Playwright; skips when the browser isn't installed, fails then under SDLC_BROWSER=required",
      "real_memory: reads this machine's memory, which every other test stands in for (conftest.py)",
      "real_sessions: runs sweep's `claude agents --json` reading, which every other test stands in for (conftest.py)",
      "real_cpu: reads this machine's CPU, which every other test turns off (conftest.py)",
      "real_processes: keeps real child processes, which test_train.py, test_land.py, test_factory_seed.py and test_factory_spike.py otherwise run in-process (tests/in_process.py); every marked test is named in REAL_PROCESS_TESTS",
      "real_gh: runs gh as a real process, which every other test using the gh fixture or the remote gate's world answers in-process (tests/fake_gh.py)",
    ]

### Call 22

Command:
    cd /tmp/691 && python3 - <<'EOF'
    p='split.py'; s=open(p).read()
    s=s.replace('''        mine = [n for n in module_names if n in used_here]
            imp = f"from {mod} import (\\n" + "".join(f"    {n},\\n" for n in mine) + ")\\n"''','''        fixtures = {
                n for i, q in place.items() if q == "__module__"
                for n in defined(owner[i][1])
                if isinstance(owner[i][1], ast.FunctionDef)
                and any("fixture" in ast.unparse(d) for d in owner[i][1].decorator_list)
            }
            strings = set(re.findall(r'usefixtures\\("(\\w+)"\\)', text))
            mine = [n for n in module_names if n in used_here and n not in fixtures]
            imp = f"from {mod} import (\\n" + "".join(f"    {n},\\n" for n in mine) + ")\\n"
            for n in sorted(fixtures & (strings | used_here)):
                imp += f"from {mod} import {n}  # noqa: F401 - a fixture, found by its name\\n"''')
    open(p,'w').write(s)
    EOF
    rm -rf out && mkdir out && python3 split.py train.json > train_summary.json && grep -n "noqa" out/*.py
Exit: 0
Output:
    out/test_train_gate.py:58:from train_helpers import ejecting  # noqa: F401 - a fixture, found by its name
    out/test_train_gate.py:1474:    patched = lambda r: r.get("next") == "patch"  # noqa: E731
    out/test_train_loop.py:59:from train_helpers import ejecting  # noqa: F401 - a fixture, found by its name
    out/test_train_marshal.py:1083:    at_commit = lambda r: (r["next"], r["change"]) == ("commit", names[2])  # noqa: E731
    out/test_train_patch.py:56:from train_helpers import ejecting  # noqa: F401 - a fixture, found by its name
    out/test_train_resolve.py:50:from train_helpers import ejecting  # noqa: F401 - a fixture, found by its name
    out/test_train.py:61:from train_helpers import ejecting  # noqa: F401 - a fixture, found by its name
    out/test_train.py:1147:    gate = lambda a, k: "gate --land" if (a[2] if len(a) > 2 else k.get("land")) else "gate"  # noqa: E731
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 23

Command:
    cp /tmp/691/out/*.py tests/ && uv run --group dev ruff check --fix --select F401,I001 -q tests/train_helpers.py tests/test_train*.py tests/test_close_lock.py; uv run --group dev ruff format -q tests/train_helpers.py tests/test_train*.py tests/test_close_lock.py; uv run --group dev ruff check tests/ | tail -20; wc -l tests/train_helpers.py tests/test_train*.py tests/test_close_lock.py
Exit: 0
Output:
     40 |     _undoing,
     41 |     ejecting,  # noqa: F401 - a fixture, found by its name
        |     -------- previous definition of `ejecting` here
     42 |     factory,
     43 |     needs_uv,
        |
    help: Remove definition: `ejecting`

    Found 1 error.
         532 tests/train_helpers.py
        2083 tests/test_train_gate.py
         958 tests/test_train_lifecycle.py
        1999 tests/test_train_loop.py
        1951 tests/test_train_marshal.py
         965 tests/test_train_patch.py
         968 tests/test_train_resolve.py
        1551 tests/test_train.py
         752 tests/test_close_lock.py
       11759 total
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 24

Command:
    cd /tmp/691 && python3 - <<'EOF'
    p='split.py'; s=open(p).read()
    s=s.replace('''            imp += f"from {mod} import {n}  # noqa: F401 - a fixture, found by its name\\n"''','''            imp += f"\\n# A fixture of the family's, found by its name.\\n{n} = {mod}.{n}\\n"
            if fixtures & (strings | used_here):
                imp = f"import {mod}\\n" + imp''')
    open(p,'w').write(s)
    EOF
    rm -rf out && mkdir out && python3 split.py train.json > train_summary.json && cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject && cp /tmp/691/out/*.py tests/ && uv run --group dev ruff check --fix --select F401,I001 -q tests/train_helpers.py tests/test_train*.py tests/test_close_lock.py; uv run --group dev ruff format -q tests/train_helpers.py tests/test_train*.py tests/test_close_lock.py; uv run --group dev ruff check tests/ | tail -20; sed -n 1,70p tests/test_train_patch.py
Exit: 0
Output:
    pytestmark = pytest.mark.usefixtures("as_the_person")


    @pytest.fixture(autouse=True)
    def _in_process(request, monkeypatch) -> None:
        """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
        if not request.node.get_closest_marker("real_processes"):
            in_process.in_process(monkeypatch, factory, sdlc)


    @pytest.mark.portable
    def test_this_files_steps_run_in_process() -> None:
        """349 R6: outside the boundary set this file's fixture puts the stand-ins in place, so a
        loop step and an `sdlc.py` call run in this process, and a script process is refused."""
        assert factory._sdlc.__module__ == "in_process" and hasattr(factory._sdlc, "__wrapped__")
        assert factory.train._run_one.__module__ == "in_process"
        assert factory.train._run_group.__module__ == "in_process"
        with pytest.raises(in_process.InProcessRefused, match="sdlc.py"):
            subprocess.run([sys.executable, str(ROOT / "scripts" / "sdlc.py"), "config"])
    [This command modified 2 files you've previously read: ../../../../../../../tmp/691/split.py, tests/test_train.py. Call Read before editing.]

### Call 25

Command:
    grep -n "^import test_train as trains" tests/test_patch_round.py && grep -n "^from test_train import _three" tests/test_train_lifecycle.py
Exit: 0
Output:
    16:import test_train as trains
    33:from test_train import _three

### Call 26

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_patch_round.py'; s=open(p).read()
    s=s.replace("import test_train as trains\n","import train_helpers as trains\n",1); open(p,'w',newline="\n").write(s)
    p='tests/test_train_lifecycle.py'; s=open(p).read()
    s=s.replace("from test_train import _three\n","from train_helpers import _three\n",1); open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check --fix -q tests/test_patch_round.py tests/test_train_lifecycle.py; uv run --group dev ruff format -q tests/test_patch_round.py tests/test_train_lifecycle.py; git diff --stat tests/test_patch_round.py tests/test_train_lifecycle.py; uv run --group dev pytest --co -q tests/test_train*.py tests/test_close_lock.py tests/test_patch_round.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
     tests/test_patch_round.py     | 2 +-
     tests/test_train_lifecycle.py | 2 +-
     2 files changed, 2 insertions(+), 2 deletions(-)
    tests/test_patch_round.py::test_the_built_mend_names_the_missing_answers

    607 tests collected in 0.71s

### Call 27

Command:
    uv run --group dev pytest --co -q tests/test_train*.py tests/test_close_lock.py tests/test_patch_round.py 2>/dev/null | grep "::" | sed 's#^tests/##' > /tmp/691/after_train.txt; grep -E "^(test_train|test_patch_round|test_train_lifecycle)\.py" /tmp/691/before_ids.txt | sed 's/^[^:]*:://' | sort > /tmp/691/b.txt; sed 's/^[^:]*:://' /tmp/691/after_train.txt | sort > /tmp/691/a.txt; wc -l /tmp/691/b.txt /tmp/691/a.txt; diff /tmp/691/b.txt /tmp/691/a.txt
Exit: 0
Output:
         601 /tmp/691/b.txt
         607 /tmp/691/a.txt
        1208 total
    537a538,541
    > test_this_files_steps_run_in_process
    > test_this_files_steps_run_in_process
    > test_this_files_steps_run_in_process
    > test_this_files_steps_run_in_process
    538a543,544
    > test_this_files_steps_run_in_process
    > test_this_files_steps_run_in_process

### Call 28

Command:
    uv run --group dev pytest -q tests/test_close_lock.py tests/test_train.py tests/test_train_gate.py tests/test_train_loop.py tests/test_train_marshal.py tests/test_train_patch.py tests/test_train_resolve.py tests/test_patch_round.py tests/test_train_lifecycle.py > /tmp/691/train_run.log 2>&1
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bw43o6k6e. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-691-landing-tests-split-by-subject/bbba4937-a15a-471b-924f-89f8c712f019/tasks/bw

### Call 29

Command:
    cd /tmp/691 && cat > land.json <<'EOF'
    {"source": "/tmp/691/old_test_land.py", "dir": "/tmp/691/outl", "module": "land_helpers",
     "per_file": ["pytestmark", "_in_process"],
     "forced": ["ROOT", "_load", "factory", "sdlc", "REVIEWED", "needs_uv"],
     "files": {
      "test_land": ["finding its own sdlc", "pinned to its own version", "the steps in-process", "the message", "a batch, end to end", "the landing's step record", "the register never rides", "the filed issue", "landing through a pull request", "how a landing was gated"],
      "test_land_question": ["what the approver shows", "the person's impact", "the agents' nits", "what changed since shown", "the builder's panel", "651: the landing's", "660: a nit"],
      "test_land_checks": ["checks and cases, behind", "checks cleared before ready", "313: a host's own", "the host's landing probe", "the host's deploy", "what a close runs"],
      "test_land_base": ["a patch round done before", "following main", "what no review read", "a fix asked at landing", "escalations that clear", "a kept change at landing"]
     },
     "docstrings": {"land_helpers": "X", "test_land": "X", "test_land_question": "X", "test_land_checks": "X", "test_land_base": "X"}
    }
    EOF
    rm -rf outl && mkdir outl && python3 split.py land.json > land_summary.json; python3 -c "
    import json;d=json.load(open('/tmp/691/land_summary.json'));print(len(d['module']), d['module']);
    [print(k, len(v)) for k,v in d['placed'].items()]"; wc -l outl/*.py; grep -n "^[a-z_]* = land_helpers" outl/*.py
Exit: 0
Output:
    42 ['BUG', 'CHECKS', 'LAND_SKILL', 'NIT_LINE', 'NIT_NOTE', 'OWN', 'PRE', 'REGISTER', 'REVIEWED', 'ROOT', 'SETTLED_LEDGER', 'TERSE', '_config', '_entry', '_folder', '_forge', '_gated', '_git', '_held', '_hook', '_land_step', '_landing', '_lo
    __each__ 2
    test_land_question 31
    test_land 16
    test_land_base 27
    test_land_checks 21
         397 outl/land_helpers.py
        2875 outl/test_land_base.py
        2572 outl/test_land_checks.py
        2297 outl/test_land_question.py
        1579 outl/test_land.py
        9720 total

### Call 30

Command:
    cd /tmp/691 && python3 - <<'EOF'
    import json
    c=json.load(open('land.json'))
    c["files"]["test_land_base"].remove("a kept change at landing")
    c["files"]["test_land"].append("a kept change at landing")
    json.dump(c,open('land.json','w'),indent=1)
    EOF
    rm -rf outl && mkdir outl && python3 split.py land.json > land_summary.json; wc -l outl/*.py
Exit: 0
Output:
         397 outl/land_helpers.py
        2491 outl/test_land_base.py
        2572 outl/test_land_checks.py
        2297 outl/test_land_question.py
        1963 outl/test_land.py
        9720 total
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 31

Command:
    cd /tmp/691 && sed -n 142,200p old_test_land.py
Exit: 0
Output:
        monkeypatch.setattr(sdlc, "main", fake_main)
        monkeypatch.setenv("SDLC_CLOSE_RAN", "1")
        monkeypatch.setenv(factory.OWN_SCRIPT_ENV, "off")
        monkeypatch.setenv("VIRTUAL_ENV", "somewhere")
        for pinned in (True, False):
            with monkeypatch.context() as m:
                m.setattr(subprocess, "run", fake_run)
                assert factory._sdlc.__wrapped__(["config"], tmp_path, pinned=pinned)[0] == 0
            assert factory._sdlc(["config"], tmp_path, pinned=pinned) == (0, {}, "{}\n")
            assert seen["mine"] == seen["real"], pinned
            assert seen["mine"].get(factory.OWN_SCRIPT_ENV) == ("factory" if pinned else None)
            assert seen["argv"] == [str(factory.sdlc_path()[0]), "config"]


    def test_in_process_sdlc_runs_only_the_factorys_own_version(tmp_path, monkeypatch) -> None:
        """349 R2: when `sdlc_path()` refuses, the in-process `_sdlc` answers as the real one does;
        when it names another file than the loaded module, it refuses, naming both."""
        monkeypatch.setattr(factory, "sdlc_path", lambda: (None, "no sdlc 9.9 beside this factory"))
        assert factory._sdlc(["config"], tmp_path) == factory._sdlc.__wrapped__(["config"], tmp_path)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 32

Command:
    cp /tmp/691/outl/*.py tests/ && python3 - <<'EOF'
    import re
    guard = open('/tmp/691/old_test_train.py').read()
    m = re.search(r'\n@pytest.mark.portable\ndef test_this_files_steps_run_in_process.*?config"\]\)\n', guard, re.S)
    g = m.group(0)
    for f in ["test_land_question","test_land_checks","test_land_base"]:
        p=f"tests/{f}.py"; s=open(p).read()
        anchor = "        in_process.in_process(monkeypatch, factory, sdlc)\n"
        assert s.count(anchor)==1
        s=s.replace(anchor, anchor+"\n"+g,1)
        open(p,'w',newline="\n").write(s)
    EOF
    F="tests/land_helpers.py tests/test_land.py tests/test_land_question.py tests/test_land_checks.py tests/test_land_base.py"; uv run --group dev ruff check --fix --select F401,I001 -q $F; uv run --group dev ruff format -q $F; uv run --group dev ruff check tests/ | tail; wc -l $F
Exit: 1
Output:
       |
    help: Remove unused import
       |
    20 | from factory_helpers import _recorded, git_calls, said_calls
       - from in_process import REAL_PROCESS_TESTS, InProcessRefused
    21 | from train_driver import drive_train
       |

    Found 55 errors.
    [*] 55 fixable with `--fix`.
    wc: tests/land_helpers.py tests/test_land.py tests/test_land_question.py tests/test_land_checks.py tests/test_land_base.py: open: No such file or directory

### Call 33

Command:
    F=(tests/land_helpers.py tests/test_land.py tests/test_land_question.py tests/test_land_checks.py tests/test_land_base.py); uv run --group dev ruff check --fix --select F401,I001 -q "${F[@]}"; uv run --group dev ruff format -q "${F[@]}"; uv run --group dev ruff check tests/ | tail; wc -l "${F[@]}"
Exit: 0
Output:
    All checks passed!
         387 tests/land_helpers.py
        1957 tests/test_land.py
        2302 tests/test_land_question.py
        2576 tests/test_land_checks.py
        2495 tests/test_land_base.py
        9717 total

### Call 34

Command:
    uv run --group dev pytest --co -q tests/test_land.py tests/test_land_question.py tests/test_land_checks.py tests/test_land_base.py 2>&1 | grep "::" | sed 's/^[^:]*:://' | sort > /tmp/691/al.txt; grep -E "^test_land\.py" /tmp/691/before_ids.txt | sed 's/^[^:]*:://' | sort > /tmp/691/bl.txt; wc -l /tmp/691/al.txt /tmp/691/bl.txt; diff /tmp/691/bl.txt /tmp/691/al.txt; tail -3 /tmp/691/train_run.log
Exit: 0
Output:
         380 /tmp/691/al.txt
         377 /tmp/691/bl.txt
         757 total
    375a376,378
    > test_this_files_steps_run_in_process
    > test_this_files_steps_run_in_process
    > test_this_files_steps_run_in_process
    ........................................................................ [ 11%]
    ...........................................F............................ [ 23%]
    ...............

### Call 35

Command:
    python3 - <<'EOF'
    import ast,glob,os
    for p in sorted(glob.glob('tests/test_*.py')):
        s=open(p).read()
        if 'real_processes' not in s: continue
        for n in ast.parse(s).body:
            if isinstance(n,ast.FunctionDef) and 'pytest.mark.real_processes' in {ast.unparse(d) for d in n.decorator_list}:
                print(f"{os.path.basename(p)}::{n.name}")
    EOF
Exit: 0
Output:
    test_close_lock.py::test_a_child_that_never_says_so_is_held_until_it_exits
    test_close_lock.py::test_a_parent_that_fails_while_waiting_stops_the_child
    test_factory_seed.py::test_seed_runs_through_the_cli_for_one_id_or_several
    test_factory_seed.py::test_open_seed_writes_the_approved_intent
    test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record
    test_factory_spike.py::test_spike_runs_only_git_and_sdlc
    test_factory_spike.py::test_spike_runs_through_the_cli
    test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff
    test_land.py::test_in_process_sdlc_answers_as_the_script_does
    test_land_base.py::test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory
    test_land_base.py::test_resolve_needs_onto_or_continue
    test_train_loop.py::test_train_run_records_each_step
    test_train_loop.py::test_a_read_after_a_child_is_gits
    test_train_loop.py::test_train_run_cancels_between_steps
    test_train_loop.py::test_train_run_starts_a_rounds_reviewers_together
    test_train_loop.py::test_a_killed_train_run_resumes
    test_train_loop.py::test_a_train_run_killed_at_its_gate_resumes
    test_train_loop.py::test_a_killed_train_run_resumes_on_windows
    test_train_marshal.py::test_the_loop_runs_a_pairs_steps_in_one_group
    test_train_patch.py::test_a_killed_round_resumes_from_its_records

### Call 36

Command:
    python3 - <<'EOF'
    p='tests/in_process.py'; s=open(p).read()
    m={
    "test_train.py::test_train_run_records_each_step":"test_train_loop.py",
    "test_train.py::test_train_run_starts_a_rounds_reviewers_together":"test_train_loop.py",
    "test_train.py::test_the_loop_runs_a_pairs_steps_in_one_group":"test_train_marshal.py",
    "test_train.py::test_train_run_cancels_between_steps":"test_train_loop.py",
    "test_train.py::test_a_killed_train_run_resumes":"test_train_loop.py",
    "test_train.py::test_a_train_run_killed_at_its_gate_resumes":"test_train_loop.py",
    "test_train.py::test_a_killed_train_run_resumes_on_windows":"test_train_loop.py",
    "test_train.py::test_a_killed_round_resumes_from_its_records":"test_train_patch.py",
    "test_train.py::test_a_close_that_hands_off_runs_under_the_parents_hold":"test_close_lock.py",
    "test_train.py::test_the_parent_lets_go_when_the_child_says_so":"test_close_lock.py",
    "test_train.py::test_a_child_that_never_says_so_is_held_until_it_exits":"test_close_lock.py",
    "test_train.py::test_a_parent_that_fails_while_waiting_stops_the_child":"test_close_lock.py",
    "test_train.py::test_a_handed_off_close_frees_the_lock_after_its_close_commit":"test_close_lock.py",
    "test_train.py::test_a_read_after_a_child_is_gits":"test_train_loop.py",
    "test_land.py::test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory":"test_land_base.py",
    "test_land.py::test_resolve_needs_onto_or_continue":"test_land_base.py",
    }
    for old,new in m.items():
        q=f'"{old}"'; assert s.count(q)==1,old
        s=s.replace(q, '"'+new+"::"+old.split("::")[1]+'"')
    s=s.replace("""the two. `tests/test_train.py`, `tests/test_land.py`, `tests/test_factory_seed.py` and
    `tests/test_factory_spike.py` turn it on""","""the two. The train's and the landing's test files (`tests/test_train*.py`, `tests/test_land*.py`
    and `tests/test_close_lock.py`), `tests/test_factory_seed.py` and `tests/test_factory_spike.py`
    turn it on""")
    open(p,'w',newline="\n").write(s)
    EOF
    git diff tests/in_process.py | head -30; grep -n "F\b\|FAILED\|Error" /tmp/691/train_run.log | head
Exit: 0
Stages: 0 0
Output:
    +and `tests/test_close_lock.py`), `tests/test_factory_seed.py` and `tests/test_factory_spike.py`
    +turn it on for every test but the boundary set
     (`REAL_PROCESS_TESTS`, marked `real_processes`), which keeps real child processes and proves the
     boundary the rest stand in for; a few tests elsewhere turn it on for themselves alone, and
     `run_main()` runs a script's `main()` for a test with no `_sdlc()` call to stand in for (670).
    @@ -30,23 +31,23 @@ from pathlib import Path
     # test file naming the marker and this list to each other.
     REAL_PROCESS_TESTS = frozenset(
         {
    -        "test_train.py::test_train_run_records_each_step",
    -        "test_train.py::test_train_run_starts_a_rounds_reviewers_together",
    -        "test_train.py::test_the_loop_runs_a_pairs_steps_in_one_group",
    -        "test_train.py::test_train_run_cancels_between_steps",
    -        "test_train.py::test_a_killed_train_run_resumes",
    -        "test_train.py::test_a_train_run_killed_at_its_gate_resumes",
    -        "test_train.py::test_a_killed_train_run_resumes_on_windows",
    -        "test_train.py::test_a_killed_round_resumes_from_its_records",
    -        "test_train.py::test_a_close_that_hands_off_runs_under_the_parents_hold",
    -        "test_train.py::test_the_parent_lets_go_when_the_child_says_so",
    2:...........................................F............................ [ 23%]

### Call 37

Command:
    grep -ln "test_nothing_local\|nothing_local" tests/test_land*.py tests/land_helpers.py; grep -ln "retro\b\|sdlc.retro" tests/test_land*.py tests/land_helpers.py; grep -n "retro" tests/test_land*.py | head -3
Exit: 0
Stages: 0 0
Output:
    tests/test_land_base.py
    tests/test_land.py
    tests/test_land_checks.py:434:    """308: `precheck`'s attempts, run or held, carry `By: precheck`, so the retrospective's
    tests/test_land_direct_train.py:420:    release and the retrospective read each as landed, `way=direct`."""
    tests/test_land.py:242:    sdlc.retro._READERS[("x",)] = ({}, {})

### Call 38

Command:
    git ls-files 'tests/test_land*' 'tests/test_train*' 'tests/*helpers*'; git status --short
Exit: 0
Output:
    tests/test_land_pr.py
    tests/test_train.py
    tests/test_train_lifecycle.py
     M tests/in_process.py
     M tests/test_land.py
     M tests/test_patch_round.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/
    ?? tests/land_helpers.py
    ?? tests/test_close_lock.py
    ?? tests/test_land_base.py
    ?? tests/test_land_checks.py
    ?? tests/test_land_question.py
    ?? tests/test_train_gate.py
    ?? tests/test_train_loop.py
    ?? tests/test_train_marshal.py
    ?? tests/test_train_patch.py
    ?? tests/test_train_resolve.py
    ?? tests/train_helpers.py

### Call 39

Command:
    python3 - <<'EOF'
    p='tests/in_process.py'; s=open(p).read()
    old="""the two. The train's and the landing's test files (`tests/test_train*.py`, `tests/test_land*.py`
    and `tests/test_close_lock.py`), `tests/test_factory_seed.py` and `tests/test_factory_spike.py`
    turn it on for every test but the boundary set
    (`REAL_PROCESS_TESTS`, marked `real_processes`), which keeps real child processes and proves the
    boundary the rest stand in for;"""
    new="""the two. The train's test files (`tests/test_close_lock.py`, `test_train.py`, `test_train_gate.py`,
    `test_train_loop.py`, `test_train_marshal.py`, `test_train_patch.py` and `test_train_resolve.py`),
    the landing's (`test_land.py`, `test_land_question.py`, `test_land_checks.py` and
    `test_land_base.py`), `test_factory_seed.py` and `test_factory_spike.py` turn it on for every test
    but the boundary set (`REAL_PROCESS_TESTS`, marked `real_processes`), which keeps real child
    processes and proves the boundary the rest stand in for;"""
    assert old in s; s=s.replace(old,new); open(p,'w',newline="\n").write(s)
    EOF
    sed -n 1,16p tests/in_process.py; tail -3 /tmp/691/train_run.log
Exit: 0
Output:
    """The landing's child processes run in the test's own process (349): `factory._sdlc()`'s
    `sdlc.py` call and the train loop's steps (`train._run_one()`, `train._run_group()`), each
    through the same `main()` the child would run, under the argv, working directory and environment
    the child would get, and everything put back after.

    It takes the test file's loaded `factory` and `sdlc` modules as arguments, as `train_driver.py`
    does, and loads no script itself: `factory.py` never imports `sdlc.py`, and only a test bridges
    the two. The train's test files (`tests/test_close_lock.py`, `test_train.py`, `test_train_gate.py`,
    `test_train_loop.py`, `test_train_marshal.py`, `test_train_patch.py` and `test_train_resolve.py`),
    the landing's (`test_land.py`, `test_land_question.py`, `test_land_checks.py` and
    `test_land_base.py`), `test_factory_seed.py` and `test_factory_spike.py` turn it on for every test
    but the boundary set (`REAL_PROCESS_TESTS`, marked `real_processes`), which keeps real child
    processes and proves the boundary the rest stand in for; a few tests elsewhere turn it on for themselves alone, and
    `run_main()` runs a script's `main()` for a test with no `_sdlc()` call to stand in for (670).
    Not a test module: imported by name.
    """
    ........................................................................ [ 11%]
    ...........................................F............................ [ 23%]
    ......................................

### Call 40

Command:
    python3 - <<'EOF'
    p='tests/in_process.py'; s=open(p).read()
    old="""processes and proves the boundary the rest stand in for; a few tests elsewhere turn it on for themselves alone, and
    `run_main()` runs a script's `main()` for a test with no `_sdlc()` call to stand in for (670)."""
    new="""processes and proves the boundary the rest stand in for; a few tests elsewhere turn it on for
    themselves alone, and `run_main()` runs a script's `main()` for a test with no `_sdlc()` call to
    stand in for (670)."""
    assert old in s; s=s.replace(old,new); open(p,'w',newline="\n").write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 41

Command:
    python3 - <<'EOF'
    p='tests/round_gate.py'; s=open(p).read()
    old='''TRIGGERS: dict[str, tuple[str, ...]] = {
        "tests/test_train.py": ("tests/test_train.py", *_LANDING),
        "tests/test_land.py": ("tests/test_land.py", *_LANDING),
    '''
    new='''TRIGGERS: dict[str, tuple[str, ...]] = {
        # 691: close's lock, tested beside the train until then, comes back on close's own code too.
        "tests/test_close_lock.py": (
            "tests/test_close_lock.py",
            "tests/train_helpers.py",
            "scripts/closing.py",
            *_LANDING,
        ),
        **{
            f"tests/{name}.py": (f"tests/{name}.py", "tests/train_helpers.py", *_LANDING)
            for name in (
                "test_train",
                "test_train_gate",
                "test_train_loop",
                "test_train_marshal",
                "test_train_patch",
                "test_train_resolve",
            )
        },
        **{
            f"tests/{name}.py": (f"tests/{name}.py", "tests/land_helpers.py", *_LANDING)
            for name in ("test_land", "test_land_question", "test_land_checks", "test_land_base")
        },
    '''
    assert old in s; s=s.replace(old,new)
    old='    "scripts/closing.py": "close\'s own, tested by the close and push tests",\n'
    new='    "scripts/closing.py": "close\'s own: test_close_lock.py\'s trigger, and the close and push tests\'",\n'
    assert old in s; s=s.replace(old,new)
    s=s.replace('"test_retro.py\'s trigger; test_land.py only empties a cache of it"','"test_retro.py\'s trigger; test_land.py only empties a cache of it"')
    s=s.replace('"tests/test_nothing_local.py": "test_land.py borrows its scan; it runs every round itself"','"tests/test_nothing_local.py": "test_land_base.py borrows its scan; it runs every round itself"')
    open(p,'w',newline="\n").write(s)
    EOF
    grep -n "nothing_local" tests/test_land_base.py | head -3; uv run --group dev ruff format -q tests/round_gate.py; uv run --group dev ruff check -q tests/round_gate.py
Exit: 1
Output:
    2362:    repo's scan (`tests/test_nothing_local.py`'s `forbidden()`) finds nothing in the record."""
    2377:    scan = _load("nothing_local_for_land", ROOT / "tests" / "test_nothing_local.py")
    E501 Line too long (101 > 100)
      --> tests/round_gate.py:73:101
       |
    71 |     "tests/intents.py": "intent text shared by the factory tests",
    72 |     "tests/uv_run.py": "the `uv run --script` helper shared by the suite",
    73 |     "scripts/closing.py": "close's own: test_close_lock.py's trigger, and the close and push tests'",
       |                                                                                                     ^
    74 |     "scripts/run_records.py": "the one reader of a run's records, loaded by both scripts",
    75 |     "scripts/metrics.py": "tested by test_metrics.py",
       |

### Call 42

Command:
    python3 - <<'EOF'
    p='tests/round_gate.py'; s=open(p).read()
    s=s.replace('''"close's own: test_close_lock.py's trigger, and the close and push tests'"''','''"close's own: test_close_lock.py's trigger, tested by the close tests"''')
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check -q tests/round_gate.py && sed -n 20,60p tests/round_gate.py; tail -3 /tmp/691/train_run.log
Exit: 0
Output:
                "test_train",
                "test_train_gate",
                "test_train_loop",
                "test_train_marshal",
                "test_train_patch",
                "test_train_resolve",
            )
        },
        **{
            f"tests/{name}.py": (f"tests/{name}.py", "tests/land_helpers.py", *_LANDING)
            for name in ("test_land", "test_land_question", "test_land_checks", "test_land_base")
        },
        "tests/test_retro.py": (
            "tests/test_retro.py",
            "scripts/retro.py",
            "scripts/register_file.py",
            "scripts/register_github.py",
    ........................................................................ [ 11%]
    ...........................................F............................ [ 23%]
    ...................................................

### Call 43

Command:
    python3 - <<'EOF'
    p='tests/round_gate.py'; s=open(p).read()
    s=s.replace("    # 691: close's lock, tested beside the train until then, comes back on close's own code too.\n","    # Close's lock comes back on close's own code as well as the landing's.\n")
    open(p,'w',newline="\n").write(s)
    EOF
    grep -n "TRIGGERS\|left_out\|round_gate" tests/remote_gate.py tests/conftest.py tests/impact*.py | head; sed -n 30,90p tests/test_round_gate.py
Exit: 0
Output:
        """Outcome 2: only a left-out file's tests that take `tmp_path` go; its other tests, and
        every other file's, stay, in their order."""
        items = [
            _item("tests/test_train.py", "tmp_path", "capsys"),
            _item("tests/test_train.py", "capsys"),
            _item("tests/test_retro.py", "monkeypatch", "tmp_path"),
            _item("tests/test_sdlc.py", "tmp_path"),
            _item("tests/test_land.py", "tmp_path"),
        ]
        kept, dropped = round_gate.deselect(items, "plugins/factory/scripts/landing.py", ROOT)
        assert [i.name for i in kept] == [
            "tests/test_train.py",
            "tests/test_train.py",
            "tests/test_sdlc.py",
            "tests/test_land.py",
        ]
        assert dropped == [items[2]]
        kept, dropped = round_gate.deselect(items, "README.md", ROOT)
        assert dropped == [items[0], items[2], items[4]]
        assert kept == [items[1], items[3]]

### Call 44

Command:
    python3 - <<'EOF'
    p='tests/test_round_gate.py'; s=open(p).read()
    start=s.index("def test_left_out_is_every_file_none_of_whose_triggers_changed")
    end=s.index("def test_left_out_matches_whole_paths_only")
    new='''def test_left_out_is_every_file_none_of_whose_triggers_changed() -> None:
        """Outcome 2: a round touching none of the triggers leaves out every file's tests, and a
        trigger brings back its own file's tests and no other's. 691: the train's files and the
        landing's each come back on their family's helpers and the landing's code, and close's lock
        on close's own code too."""
        trains = [
            "tests/test_close_lock.py",
            "tests/test_train.py",
            "tests/test_train_gate.py",
            "tests/test_train_loop.py",
            "tests/test_train_marshal.py",
            "tests/test_train_patch.py",
            "tests/test_train_resolve.py",
        ]
        lands = [
            "tests/test_land.py",
            "tests/test_land_base.py",
            "tests/test_land_checks.py",
            "tests/test_land_question.py",
        ]
        every = sorted(round_gate.TRIGGERS)
        assert every == sorted([*trains, *lands, "tests/test_retro.py"])
        assert round_gate.left_out("README.md\\ndocs/CONTRIBUTING.md") == every
        assert round_gate.left_out("") == every, "a round that changed nothing"
        landings = sorted([*trains, *lands])
        assert round_gate.left_out("README.md\\nscripts/retro.py") == landings
        assert round_gate.left_out("tests/test_retro.py") == landings
        for shared in (
            "plugins/factory/scripts/landing.py",
            "plugins/factory/scripts/train.py",
            "tests/in_process.py",
            "tests/train_driver.py",
        ):
            assert round_gate.left_out(shared) == ["tests/test_retro.py"], shared
        for path in every:
            assert round_gate.left_out(path) == [p for p in every if p != path], path
        assert round_gate.left_out("scripts/closing.py") == [
            p for p in every if p != "tests/test_close_lock.py"
        ]
        assert round_gate.left_out("tests/train_helpers.py") == sorted([*lands, "tests/test_retro.py"])
        assert round_gate.left_out("tests/land_helpers.py") == sorted([*trains, "tests/test_retro.py"])


    '''
    s=s[:start]+new+s[end:]
    s=s.replace('''    # 500 R11: a round that touches the train brings back the train's and the landing's tests.
        for path in ("tests/test_train.py", "tests/test_land.py"):
            assert "plugins/factory/scripts/train.py" in round_gate.TRIGGERS[path], path''','''    # 500 R11: a round that touches the train brings back the train's and the landing's tests.
        for path in round_gate.TRIGGERS:
            if path != "tests/test_retro.py":
                assert "plugins/factory/scripts/train.py" in round_gate.TRIGGERS[path], path''')
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff format -q tests/test_round_gate.py; uv run --group dev ruff check -q tests/test_round_gate.py; uv run --group dev pytest -q tests/test_round_gate.py -k "left_out or trigger_path or load_of" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    .......                                                                  [100%]
    7 passed, 63 deselected in 1.24s

### Call 45

Command:
    tail -5 /tmp/691/train_run.log
Exit: 0
Output:
    ........................................................................ [ 11%]
    ...........................................F............................ [ 23%]
    ..................................................................

### Call 46

Command:
    grep -n "GIT_PUSH" tests/test_skills.py; grep -n "^GIT_PUSH" -A25 tests/test_skills.py
Exit: 0
Output:
    940-    return [(ROOT / "scripts" / name).read_text(encoding="utf-8") for name in CORE_SOURCES]
    941-
    942-
    943-def _defining(sources: list[str], name: str) -> str:
    944-    return next(text for text in sources if f"\ndef {name}(" in text)
    945-
    946-
    947-# The one forced push's lease (527 R12): the exact commit expected on the change's own branch, or
    948-# `''`, git's word for no branch there yet.
    949-LEASE = "f\"--force-with-lease={ref}:{expected or ''}\""
    950-
    951-
    952-# Who may call `_push_change()`: close's proposal, of a change's own branch, and release's (534), of
    953-# `sdlc-release`, which its finish deletes, or the local release after a closed one (543); and a
    954-# retrospective's or setup's (554), of a branch of its own, which its finish deletes.
    955-LEASED_CALLERS = {
    956-    "_propose", "_propose_release", "_drop_release_branch", "_push_record", "_drop_record_branch",
    957-}  # fmt: skip
    958-
    959-

### Call 47

Command:
    sed -n 959,1000p tests/test_skills.py; grep -n "GIT_PUSH\|planted\|def test_.*push" tests/test_skills.py | head
Exit: 0
Stages: 0 0
Output:
        [
            ("pushes in the core", ("\ndef _push_plan(", '\ndef _other(home):\n    '
                                    '_git(home, "push", "origin", "x")\n\n\ndef _push_plan(')),
            ("without its lease", (LEASE, '"--force"')),
            ("without its lease", (LEASE, 'f"--force-with-lease={ref}"')),
            ("without its lease", (LEASE, '"--force-with-lease"')),
            ("without its lease", (LEASE, LEASE + ', "-f"')),
            ("_push() forces", ('"push", "-q", remote, ref]', '"push", "-q", "--force", remote, ref]')),
            ("is called by", ("\ndef _step_cleanup(c: _Close) -> None:\n",
                              "\ndef _step_cleanup(c: _Close) -> None:\n    _push_change()\n")),
    934:GIT_PUSH = re.compile(r'_git\w*\(\s*\w+,\s*"push"|\["git",[^\]]*"push"')
    966:    found = [len(GIT_PUSH.findall(text)) for text in ("\n".join(sources), plain, leased)]
    969:    call = next((line for line in plain.splitlines() if GIT_PUSH.search(line)), "")
    990:    "said, planted",
    1003:def test_the_push_guard_reaches_closing_py(said, planted) -> None:
    1005:    push planted there, a bare force, a lease that names no commit, `_push()` gaining a force, or
    1009:    assert closing.count(planted[0]) == 1, planted[0]
    1010:    faults = _push_faults([closing.replace(*planted)])
    1014:# A push of its own, planted before a function of a landing module.
    1019:    "name, said, planted",

### Call 48

Command:
    sed -n 996,1050p tests/test_skills.py
Exit: 0
Output:
             ("\ndef _wait_record(r: _RecordPr) -> int:\n",
              "\ndef _wait_record(r: _RecordPr) -> int:\n    sdlc.closing._push_change()\n")),
            ("land_change.py", "pushes in the core",
             ("\ndef _say_next(", THIRD_PUSH + "\ndef _say_next(")),
            ("land_change.py", "is called by",
             ("\ndef _wait(c: sdlc.closing._Close) -> int:\n",
              "\ndef _wait(c: sdlc.closing._Close) -> int:\n    sdlc.closing._push_change()\n")),
        ],
    )  # fmt: skip
    def test_the_push_guard_reaches_the_landing_modules(name, said, planted) -> None:
        """690: the push guard reads `land_release.py` and `land_record.py` too, and (726)
        `land_change.py`, and fails on a third push planted in any, or on another caller there of the
        forced one."""
        assert name in CORE_SOURCES and _push_faults(_core_sources()) == []
        sources = _core_sources()
        at = CORE_SOURCES.index(name)
        assert sources[at].count(planted[0]) == 1, planted[0]
        sources[at] = sources[at].replace(*planted)
        faults = _push_faults(sources)
        assert len(faults) == 1 and said in faults[0], faults

### Call 49

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'; s=open(p).read()
    old='''                                '_git(home, "push", "origin", "x")\\n\\n\\ndef _push_plan(')),
    '''
    new=old+'''        ("pushes in the core", ("\\ndef _push_plan(", '\\ndef _other(c):\\n    '
                                    'sdlc._git(c.main, "push", "origin", "x")\\n\\n\\ndef _push_plan(')),
    '''
    assert old in s; s=s.replace(old,new)
    old='''# A push of its own, planted before a function of a landing module.
    THIRD_PUSH = '\\ndef _other(h):\\n    sdlc._git(h, "push", "o", "x")\\n\\n'
    '''
    new='''# A push of its own, planted before a function of a landing module; and one whose first
    # argument is an attribute, as a step's `c.main` is (2026-12-30-71).
    THIRD_PUSH = '\\ndef _other(h):\\n    sdlc._git(h, "push", "o", "x")\\n\\n'
    ATTRIBUTE_PUSH = '\\ndef _other(c):\\n    sdlc._git(c.main, "push", "o", "x")\\n\\n'
    '''
    assert old in s; s=s.replace(old,new)
    old='''        ("land_change.py", "pushes in the core",
             ("\\ndef _say_next(", THIRD_PUSH + "\\ndef _say_next(")),
    '''
    new=old+'''        ("land_change.py", "pushes in the core",
             ("\\ndef _say_next(", ATTRIBUTE_PUSH + "\\ndef _say_next(")),
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check -q tests/test_skills.py; uv run --group dev pytest -q tests/test_skills.py -k "push_guard" 2>&1 | tail -6
Exit: 0
Stages: 1 0
Output:
    tests/test_skills.py:1054: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_push_guard_reaches_closing_py[pushes in the core-planted1]
    FAILED tests/test_skills.py::test_the_push_guard_reaches_the_landing_modules[land_change.py-pushes in the core-planted5]
    2 failed, 13 passed, 753 deselected in 1.01s

### Call 50

Command:
    python3 - <<'EOF'
    p='tests/test_skills.py'; s=open(p).read()
    old='''GIT_PUSH = re.compile(r'_git\\w*\\(\\s*\\w+,\\s*"push"|\\["git",[^\\]]*"push"')'''
    new='''GIT_PUSH = re.compile(r'_git\\w*\\(\\s*\\w+(?:\\.\\w+)*,\\s*"push"|\\["git",[^\\]]*"push"')'''
    assert old in s; s=s.replace(old,new); open(p,'w',newline="\n").write(s)
    EOF
    grep -n "^GIT_PUSH" tests/test_skills.py; uv run --group dev pytest -q tests/test_skills.py -k "push" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    934:GIT_PUSH = re.compile(r'_git\w*\(\s*\w+(?:\.\w+)*,\s*"push"|\["git",[^\]]*"push"')
    ................                                                         [100%]
    16 passed, 752 deselected in 1.21s

### Call 51

Command:
    grep -n "_assumed_shown\|superseded_by\|def land_parts" plugins/factory/scripts/*.py scripts/run_records.py | head -30; tail -3 /tmp/691/train_run.log
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4194:    if entry["superseded_by"]:
    plugins/factory/scripts/factory.py:4195:        return f"{target} is superseded by {entry['superseded_by']}"
    plugins/factory/scripts/factory.py:4212:    if entry["superseded_by"]:
    plugins/factory/scripts/factory.py:4213:        return f"{target} is already superseded by {entry['superseded_by']}"
    plugins/factory/scripts/factory.py:4314:            | {"decided": False, "open": True, "answer": None, "superseded_by": None}
    plugins/factory/scripts/factory.py:4330:            entry.update(superseded_by=added[-1], open=False)
    plugins/factory/scripts/factory.py:4343:            | {"superseded_by": None, "settled": None, "options": [], "why": None}
    plugins/factory/scripts/factory.py:4394:            | {"superseded_by": None, "settled": None, "options": options, "why": why}
    plugins/factory/scripts/factory.py:4647:        while line and line["superseded_by"] and line["id"] not in seen:
    plugins/factory/scripts/factory.py:4649:            line = ledger.get(line["superseded_by"])
    plugins/factory/scripts/factory.py:4806:    if entry["superseded_by"]:
    plugins/factory/scripts/factory.py:4807:        return f"{target} is superseded by {entry['superseded_by']}"
    plugins/factory/scripts/landing.py:670:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    plugins/factory/scripts/landing.py:883:        if d["settled"] or d["superseded_by"] or not d["current"] or d["kind"] == "finding":
    plugins/factory/scripts/landing.py:929:    (`_assumed_shown()`), each default the approver settled with its reason, under a heading
    plugins/factory/scripts/landing.py:988:        lines += listed("Assumed decisions to confirm", [_assumed_shown(d) for d in c["assumed"]])
    plugins/factory/scripts/landing.py:1182:def _assumed_shown(d: dict) -> str:
    ........................................................................ [ 11%]
    ...........................................F............................ [ 23%]
    ........................................................................ [ 35%]

### Call 52

Command:
    sed -n 860,905p plugins/factory/scripts/landing.py; sed -n 1175,1205p plugins/factory/scripts/landing.py; sed -n 3870,3935p plugins/factory/scripts/factory.py
Exit: 0
Output:
                )
                found.append(
                    {"id": m.group(2), "source": m.group(3), "kind": m.group(4), "text": text.strip()}
                    | {
                        "decided": ticked and not by and not settled,
                        "open": not ticked and current,
                        "answer": answer.strip() or None,
                        "current": current,
                        # Who decided a decided line: `autopilot` for its own answer, else the person.
                        "decided_by": (
                            ("autopilot" if robot else "person")
                            if ticked and not by and not settled
                            else None
                        ),
                    }
                    | {"superseded_by": by, "settled": settled, "options": options, "why": why}
                    | {"version": version, "risk": ledger_risk(lines[i + 1 :])}
                    | ({"overturned": turned} if turned else {})
                )
        return found

### Call 53

Command:
    sed -n 3935,3990p plugins/factory/scripts/factory.py; grep -rn "_assumed_shown\|Assumed decisions to confirm" tests/*.py | head; grep -n "SOURCE_WORDS\|def source_word\|raised by" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
            if m := run_records.RISK_RE.match(line):
                return {"severity": m.group(1).lower(), "breaks": m.group(2)}
        return None


    def sub_text(options: list[dict], why: str | None) -> list[str]:
        """The ledger's lines for a decision's alternatives, under its line: `sub_lines()` reversed."""
        lines = [f"  - OPTION: {o['option']} — {o['notes']}\n" for o in options]
        return lines + ([f"  - WHY: {why}\n"] if why else [])


    def normal_reason(raw: str | None) -> str | None:
    tests/test_land.py:991:    assert shown.index("Assumed decisions to confirm") < shown.index("Settled by the approver")
    tests/test_land_question.py:941:        "  Assumed decisions to confirm:\n"
    623:NIT_REASON = "raised by an agent; not weighed or filed"
    10400:    with an agent's share, no `MACHINE_HELD`, and the Bash tool's timeouts raised by
    10547:# runs `command-timeout`, so a call's own timeout is raised by its wait for a slot. Removed with
    10582:# seconds; the Bash tool's timeouts are raised by as much (`bash_timeouts()`).
    10837:    tool input with `timeout` raised by `COMMAND_WAIT`, capped at `cap` and never lowered, every
    10880:    process's environment) or the tool's defaults, each raised by `COMMAND_WAIT`, so a command

### Call 54

Command:
    grep -n "^LEDGER_RE\|^SUPERSEDED\b\|^SUPERSEDED =" -A4 scripts/run_records.py | head -20; grep -n '"assumed"' plugins/factory/scripts/landing.py | head; sed -n 920,945p tests/test_land_question.py
Exit: 0
Output:
                recover=["deploy/: fix forward"],
                nits=[{"shown": "[nit] Rename x (naming, S, low; a.py)"}],
            ),
            _entry("008-plain", intent={"title": "Plain", "problem": "", "outcome": ""}),
        ])  # fmt: skip
        assert shown == (
            "007-page-drafts — Drafts are paged\n"
            "  Impact: none proposed\n"
            "  Acceptance checks:\n"
            "  - It runs: true\n"
            "  Skills' cases (at most $5): ship-basic\n"
            "  Undone notes:\n"
            "  - Page the list → seed: Page the list\n"
            "  - pre-existing: README.md:2: two → " + bug + "\n"
            "  - Rename the flag → dropped: the flag went away\n"
            "  Assumed decisions to confirm:\n"
            "  - D1: Page at 50? Going with 50.\n"
            "  How to recover:\n"
            "  - deploy/: fix forward\n"
            "  Agents' nits to file:\n"

### Call 55

Command:
    sed -n 740,780p plugins/factory/scripts/landing.py; grep -n "def assumed_defaults\|def _default_of\|def default_of" -A20 plugins/factory/scripts/factory.py | head -40; grep -rn "(security, default)\|reviewer-security\|(code, default)" tests/*.py | head -5
Exit: 0
Stages: 0 0
Output:
            # Each settled call the person overturned, with both calls (693 R15).
            "overturned": [{"id": d["id"], "text": d["text"], "reason": d["overturned"],
                            "answer": d["answer"]} for d in ledger if d.get("overturned")],
            "recover": [recover_item(subject, way) for subject, way in recover],
            "nits": nits,
            # The reviewers the build rounds left out on the builder's word (569 R12), as the run's
            # last reading recorded them: shown alone, never a signal.
            "skipped": skipped_reviewers(folder),
            "left_out": left_out_reviewers(folder),
            "trim": trim,
            "escalations": escalation_lines(root or folder.parents[2], folder, ledger),
            # The approver's notes to see at the landing (465 R1, R3), and each look the person asked
            # to file (R7).
            "shown": decision_shown(folder),
            "filed": look_filings(root or folder.parents[2], ledger),
    tests/test_preflight.py:916:    "- [x] D5 (code, default): Name it drafts? → decided: the assumed default, confirmed when "
    tests/test_preflight.py:918:    "- [ ] D6 (code, default): Drop the badge on a shipped card?\n"
    tests/test_ship_ledger.py:53:    "- [ ] D3 (code, default): Drop the badge on a shipped card?   \n"
    tests/test_ship_ledger.py:116:    old = "- [ ] D3 (code, default): Drop the badge on a shipped card?   "
    tests/test_skills.py:2384:    "reviewer-security": {"Read", "Grep", "Glob", *SHELLS},

### Call 56

Command:
    grep -rhoE "^- \[[ x]\] D[0-9]+ \([^)]*\)" .sdlc/work/*/decisions.md tests/*.py 2>/dev/null | sed 's/D[0-9]*//' | sort | uniq -c | sort -rn | head -20; grep -rhoE '"- \[[ x]\] D[0-9]+ \([^,]*' tests/*.py | sed -E 's/.*\(//' | sort | uniq -c | sort -rn | head
Exit: 0
Stages: 0 0 0 0 0 0
Output:
    (eval):1: no matches found: .sdlc/work/*/decisions.md
     136 builder round 1
      71 code round 1
      21 approver round 1
      15 security round 1
      11 builder
       7 security round 2
       5 approver round 2
       4 test round 1
       4 code
       4 builder round 2

### Call 57

Command:
    grep -n "superseded by\|\"assumed\"\]\|\[\"assumed\"\]" tests/test_land*.py tests/test_*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/test_land_question.py:1949:    assert [d["id"] for d in parts["assumed"]] == ["D1"]
    tests/test_land.py:519:    assert [d["id"] for d in parts["assumed"]] == ["D2"], parts["assumed"]
    tests/test_land.py:534:    assert [d["id"] for d in entry["assumed"]] == ["D1", "D2"], entry["assumed"]
    tests/test_land.py:954:    assert by[full.name]["assumed"] == [
    tests/test_land.py:980:    assert c["assumed"] == [
    tests/test_land.py:1074:    assert c["assumed"] == [
    tests/test_land.py:1078:    ], c["assumed"]  # fmt: skip
    tests/test_archive.py:99:    confirmed = [d["id"] for d in sdlc.run_records.open_ledger(folder)["assumed"]]
    tests/test_board.py:192:    assert three["pending"] == [] and [d["id"] for d in three["assumed"]] == ["D2"]
    tests/test_board.py:202:           "- [x] D2 (builder round 1, default): no badge on a card → superseded by D3\n"
    tests/test_board.py:205:    assert [d["id"] for d in three["assumed"]] == ["D3"] and three["pending"] == []
    tests/test_board.py:3990:    assert card["pending"] == [] and card["assumed"] == [] and card["problems"] == []
    tests/test_board.py:6197:        assert (found["pending"], found["assumed"], found["ledger_lines"]) == ([], [], 0), found
    tests/test_factory_decisions.py:63:    assert (out["pending"], out["assumed"]) == (["D1"], ["D2"])
    tests/test_factory_decisions.py:98:    assert (out["next"], out["assumed"]) == ("approve", ["D1"])
    tests/test_factory_decisions.py:121:    assert out["unmarked"] == [] and out["assumed"] == ["D3", "D4"], out
    tests/test_factory_decisions.py:124:        line + " → superseded by D4" if " D2 " in line else line for line in
    tests/test_factory_decisions.py:145:    assert (out["added"], out["superseded"], out["assumed"]) == (["D1", "D2"], ["D1"], ["D2"])
    tests/test_factory_decisions.py:147:        "- [x] D1 (builder round 1, default): Page at 50. → superseded by D2",
    tests/test_factory_decisions.py:204:    assert (out["next"], out["assumed"], out["pending"]) == ("approve", ["D2"], [])

### Call 58

Command:
    sed -n 1040,1085p tests/test_land.py; sed -n 1930,1955p tests/test_land_question.py; tail -2 /tmp/691/train_run.log
Exit: 0
Output:
        (folder / "decisions.md").write_text(
            SETTLED_LEDGER
            + "- [x] D3 (security round 1, default): Redact it? → decided: keep it\n"
            + "  - OVERTURNED: spec R2\n",
            encoding="utf-8",
        )
        parts = factory.landing.land_parts(folder, {"cases": {}}, tree, factory.load_config(tree)[0])
        assert parts["overturned"] == [
            {"id": "D3", "text": "Redact it?", "reason": "spec R2", "answer": "keep it"}
        ], parts
        assert [d["id"] for d in parts["settled"]] == ["D2"]
        assert [d["id"] for d in parts["assumed"]] == ["D1"]


    @pytest.mark.portable
    def test_every_single_line_land_blocks_writes_is_an_item_of_its_own() -> None:
        """510 R4: `SINGLE_LINE_RE` names every line `land_blocks()` writes with no head above it, so
        each is its own item after a list, never the last item's continuation."""
    ..s..................................................................... [ 47%]
    ........................................................................ [ 59%]

### Call 59

Command:
    grep -n "^from land_helpers import" -A40 tests/test_land_question.py | grep -n "_ready\|_folder\|_repo\|needs_uv" ; python3 - <<'EOF'
    p='tests/test_land_question.py'; s=open(p).read()
    anchor='''    assert [d["id"] for d in parts["settled"]] == ["D2"]
        assert [d["id"] for d in parts["assumed"]] == ["D1"]
    '''
    assert s.count(anchor)==1
    new=anchor+'''

    @needs_uv
    def test_an_assumed_default_names_each_line_it_replaced(tmp_path) -> None:
        """2026-12-30-70: an assumed default that replaced another gives each line it replaced,
        followed back through the chain, with who raised it in the ledger's own words, and the
        question shows them; a default that replaced none reads as before."""
        root = _repo(tmp_path)
        tree = _ready(root, "chain", "chain")
        folder = _folder(tree)
        (folder / "decisions.md").write_text(
            "# Decisions\\n\\n"
            "- [x] D1 (security round 1, default): Redact the token? → superseded by D2\\n"
            "- [x] D2 (code round 2, default): Mask the token? → superseded by D3\\n"
            "- [ ] D3 (builder round 2, default): Hash the token? Going ahead with a hash.\\n"
            "- [ ] D4 (builder round 2, default): Log the draft id? Going ahead without.\\n",
            encoding="utf-8",
        )
        parts = factory.landing.land_parts(folder, {"cases": {}}, tree, factory.load_config(tree)[0])
        by = {d["id"]: d for d in parts["assumed"]}
        assert sorted(by) == ["D3", "D4"], parts["assumed"]
        assert by["D3"]["replaces"] == [
            {"id": "D2", "source": "code round 2"},
            {"id": "D1", "source": "security round 1"},
        ], by["D3"]
        assert "replaces" not in by["D4"], by["D4"]
        assert factory.landing._assumed_shown(by["D3"]) == (
            "D3: Hash the token? Going ahead with a hash. (replaces D2, raised by code round 2; "
            "D1, raised by security round 1)"
        )
        assert factory.landing._assumed_shown(by["D4"]) == "D4: Log the draft id? Going ahead without."
    '''
    s=s.replace(anchor,new); open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check -q tests/test_land_question.py; uv run --group dev ruff format -q tests/test_land_question.py; uv run --group dev pytest -q tests/test_land_question.py -k "names_each_line_it_replaced" 2>&1 | grep -E "Error|assert|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    15:28-    _folder,
    23:36-    _ready,
    24:37-    _repo,
    30:43-    needs_uv,
            assert sorted(by) == ["D3", "D4"], parts["assumed"]
    >       assert by["D3"]["replaces"] == [
    E       KeyError: 'replaces'
    tests/test_land_question.py:1971: KeyError
    1 failed, 87 deselected in 0.54s
    [This command modified 2 files you've previously read: tests/test_land_question.py, ../../../../../../../tmp/691/train_run.log. Call Read before editing.]

### Call 60

Command:
    sed -n 670,700p plugins/factory/scripts/landing.py; grep -n "^def \|^    ledger = " plugins/factory/scripts/landing.py | sed -n '/land_parts/,+3p'
Exit: 0
Stages: 0 0
Output:
        (`overturned`, each `{id, text, reason, answer}`, R15), the `How to recover:` lines its commit
        will carry, and, read from its worktree `root` with `cfg`, the agents' nits to file as `[nit]`
        entries (`nit_findings()`'s `file`, with the line the question shows of each); the reviewers
        its builder's panel skipped, each with its reason (`skipped_reviewers()`, 569 R12), the UI
        reviewers its last round left out (`left_out_reviewers()`, 651 R14), and the
        round whose full-depth behaviour review lets the landing leave its own out after a clean
        rebase and a green gate (`trim`, `trim_round()`, 651 R4, else None): shown, never a risk
        signal; and for an ESCALATE, how each of its reasons was cleared
        (`escalation_lines()`)."""
        proposed, recover = read_proposals(folder)
        notes = note_items(folder)
        undone = []
        for item in (pre.get("undone") or {}).get("items") or []:
            full = notes.get(item["line"], item["text"])
            kind, *said = (
                proposed.get(full)
    670:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    738:    ledger = factory.read_ledger(folder)
    786:def open_findings(ledger: list[dict]) -> list[dict]:
    793:def look_filings(root: Path, ledger: list[dict]) -> list[dict]:

### Call 61

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'; s=open(p).read()
    old='''        "assumed": [{"id": d["id"], "text": d["text"],
                         "default": d["options"][0]["option"] if d["options"] else None,
                         "reason": confirms.get(d["id"])} for d in ledger
                        if d["open"] and d["kind"] == "default" and d["id"] not in unfollowed],'''
    new='''        "assumed": [{"id": d["id"], "text": d["text"],
                         "default": d["options"][0]["option"] if d["options"] else None,
                         "reason": confirms.get(d["id"])} | _replaced(ledger, d["id"]) for d in ledger
                        if d["open"] and d["kind"] == "default" and d["id"] not in unfollowed],'''
    assert old in s; s=s.replace(old,new)
    old='''def open_findings(ledger: list[dict]) -> list[dict]:'''
    new='''def _replaced(ledger: list[dict], ident: str) -> dict:
        """`{"replaces": [...]}`, the lines the default `ident` replaced, each `{id, source}`, the
        one it superseded first and then back through the chain, its `source` the ledger's words for
        who raised it; `{}` when it replaced none."""
        replaced, seen = [], {ident}
        while prev := next(
            (d for d in ledger if d["superseded_by"] == ident and d["id"] not in seen), None
        ):
            replaced.append({"id": prev["id"], "source": prev["source"]})
            seen.add(ident := prev["id"])
        return {"replaces": replaced} if replaced else {}


    def open_findings(ledger: list[dict]) -> list[dict]:'''
    assert old in s; s=s.replace(old,new,1)
    old='''def _assumed_shown(d: dict) -> str:
        """An assumed default as the landing shows it: `D2: <question> — assumed: <default> (the
        approver: <reason>)`, each of the last two only when `land_parts()` has it."""
        line = f"{d['id']}: {d['text']}"
        if d.get("default"):
            line += f" — assumed: {d['default']}"
    '''
    new='''def _assumed_shown(d: dict) -> str:
        """An assumed default as the landing shows it: `D3: <question> — assumed: <default> (replaces
        D2, raised by <who>; D1, raised by <who>) (the approver: <reason>)`, each of the last three
        only when `land_parts()` has it."""
        line = f"{d['id']}: {d['text']}"
        if d.get("default"):
            line += f" — assumed: {d['default']}"
        if d.get("replaces"):
            line += f" (replaces {'; '.join(f'{r["id"]}, raised by {r["source"]}' for r in d['replaces'])})"
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check -q plugins/factory/scripts/landing.py; uv run --group dev ruff format -q --check plugins/factory/scripts/landing.py
Exit: 1
Output:
        --> plugins/factory/scripts/landing.py:1203:101
         |
    1201 |         line += f" — assumed: {d['default']}"
    1202 |     if d.get("replaces"):
    1203 |         line += f" (replaces {'; '.join(f'{r["id"]}, raised by {r["source"]}' for r in d['replaces'])})"
         |                                                                                                     ^^^^
    1204 |     if d.get("reason"):
    1205 |         line += f" (the approver: {d['reason']})"
         |

    unformatted: File would be reformatted
        --> plugins/factory/scripts/landing.py:1203:17
         |
    1202 |     if d.get("replaces"):
         -         line += f" (replaces {'; '.join(f'{r["id"]}, raised by {r["source"]}' for r in d['replaces'])})"
    1203 +         line += (
    1204 +             f" (replaces {'; '.join(f'{r["id"]}, raised by {r["source"]}' for r in d['replaces'])})"
    1205 +         )
    1206 |     if d.get("reason"):
         |

### Call 62

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'; s=open(p).read()
    old='''        line += f" (replaces {'; '.join(f'{r["id"]}, raised by {r["source"]}' for r in d['replaces'])})"
    '''
    new='''        replaced = "; ".join(f"{r['id']}, raised by {r['source']}" for r in d["replaces"])
            line += f" (replaces {replaced})"
    '''
    assert old in s; s=s.replace(old,new); open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check -q plugins/factory/scripts/landing.py && uv run --group dev ruff format -q plugins/factory/scripts/landing.py && git diff plugins/factory/scripts/landing.py | head -60; uv run --group dev pytest -q tests/test_land_question.py -k "names_each_line_it_replaced or overturned_call" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
     def _assumed_shown(d: dict) -> str:
    -    """An assumed default as the landing shows it: `D2: <question> — assumed: <default> (the
    -    approver: <reason>)`, each of the last two only when `land_parts()` has it."""
    +    """An assumed default as the landing shows it: `D3: <question> — assumed: <default> (replaces
    +    D2, raised by <who>; D1, raised by <who>) (the approver: <reason>)`, each of the last three
    +    only when `land_parts()` has it."""
         line = f"{d['id']}: {d['text']}"
         if d.get("default"):
             line += f" — assumed: {d['default']}"
    +    if d.get("replaces"):
    +        replaced = "; ".join(f"{r['id']}, raised by {r['source']}" for r in d["replaces"])
    +        line += f" (replaces {replaced})"
         if d.get("reason"):
             line += f" (the approver: {d['reason']})"
         return line
    ...                                                                      [100%]
    3 passed, 85 deselected in 11.28s
    [This command modified 2 files you've previously read: ../../../../../../../tmp/691/train_run.log, plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 63

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'; s=open(p).read()
    old='''    `- CONFIRM:` reason, each None when it has none, never one the build doesn't follow yet,
        `factory.unfollowed_defaults()`, 693 R7), the defaults'''
    new='''    `- CONFIRM:` reason, each None when it has none, and `replaces`, the lines it replaced and who
        raised each, only when it replaced one, `_replaced()`; never one the build doesn't follow
        yet, `factory.unfollowed_defaults()`, 693 R7), the defaults'''
    assert old in s; s=s.replace(old,new); open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check -q plugins/factory/scripts/landing.py; tail -3 /tmp/691/train_run.log; grep -rn "assumed" plugins/factory/README.md docs/REFERENCE.md | grep -i "landing\|question\|confirm" | head
Exit: 0
Stages: 0 0 0
Output:
    ..s..................................................................... [ 47%]
    ........................................................................ [ 59%]
    ......................................................plugins/factory/README.md:1180:  the change can be READY, and the landing shows each one with what the build assumed and why, its
    docs/REFERENCE.md:2330:the question's dialog preview: each finding's id, rank and disposition, each assumed decision as

### Call 64

Command:
    sed -n 1172,1190p plugins/factory/README.md; sed -n 2326,2336p docs/REFERENCE.md
Exit: 0
Output:
      and the change with it. A default another role raised that the build doesn't follow yet (no
      builder report after it says `- BUILT: D<n>`) is never settled, carried or confirmed: the rework
      prompt names it for the builder, and the landing leaves its change out until you answer it.
      `/sdlc-factory:decide NNN` asks you each open one, one at a time, with the alternatives, and
      lists the settled and carried ones apart, asking none of them: `/sdlc-factory:decide NNN D<n>`
      takes one back to answer now. Overturning a settled call records your answer with the
      approver's reason kept under it (`  - OVERTURNED: <reason>`), and the patch round builds it; a
      settled call the landing showed you is marked `  - SHOWN AT LANDING` once you land it, so the
      retrospective counts how many of the calls you saw you overturned. `/sdlc:ship` shows every
    read-only rules allow it, `nits` and `findings` too.
    `preflight NNN --question` words ship's approval question from what its review decided
    (`--context`, `--nits`, and each issue on `closes:` once as `--closing N` or `--split N`), and
    refuses an issue left out. `preflight NNN --preview` prints what goes under the commit message in
    the question's dialog preview: each finding's id, rank and disposition, each assumed decision as
    confirmed or changed (it takes `--changed` too), every path the diff touches, and the stamp line,
    cut past 40 lines. It writes nothing, and refuses a `findings.md` that won't
    read as `--question` does.

    `.claude/worktrees/` belongs in `.gitignore`, and `.sdlc/work/` must not be in it: `sdlc.py new`
    refuses an ignored `.sdlc/work/`, and `sdlc.py vet` flags it. Nor may any rule ignore part of a

### Call 65

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'; s=open(p).read()
    old='''  the change can be READY, and the landing shows each one with what the build assumed and why, its
      yes confirming them, whatever the change touches or closes.'''
    new='''  the change can be READY, and the landing shows each one with what the build assumed and why,
      and each default it replaced with who raised that one, its yes confirming them, whatever the
      change touches or closes.'''
    assert old in s; s=s.replace(old,new); open(p,'w',newline="\n").write(s)
    EOF
    tail -2 /tmp/691/train_run.log
Exit: 0
Output:
    ........................................................................ [ 59%]
    .........................................................

### Call 66

Command:
    sed -n 2084,2090p scripts/metrics.py; sed -n 14498,14503p scripts/sdlc.py; sed -n 13169,13174p plugins/factory/scripts/factory.py; sed -n 5,12p .sdlc/config.toml; sed -n 120,155p docs/CONTRIBUTING.md; sed -n 275,282p tests/test_factory_agent.py; sed -n 1,10p tests/train_driver.py; sed -n 1,10p tests/test_records_ledger.py
Exit: 0
Output:
    """One driver for a landing train, as the land skill took its steps before `train --run`: each
    reading's step done by the command it names, in process, agents stood in for by files.

    It takes the `factory` module as an argument, since each test file loads `factory.py` by path
    under a name of its own. `tests/test_train.py` and `tests/test_land.py` both drive trains with it
    (147 R15), so a test can stand in a reply by a callback at the step that asks for it; the loop's
    own steps also run in-process there (`tests/in_process.py`, 349), but for the boundary set.

    It also holds the stand-in `claude` the loop's tests put on `PATH` (`fake_claude()`), which
    answers each agent by its name and the change whose worktree it runs in.
    """199: the records ledger, `sdlc-factory-records.jsonl` in the git common dir, where the script
    vouches for each record it writes, so a record an agent wrote in the change's folder is never
    read as a verdict. These tests take the gate's record, the first; `RECORD_GLOBS` in `factory.py`
    names the rest (evidence, answered and directed rounds, parks, edits, `runs/unrecorded`), each
    tested where it is written. Its writers are pinned here to `run_records.py`'s `ledger_line()`,
    the one reader, and `sdlc.py`'s hand gate (read against them by 339).

    The landing's and the train's refusals are tested beside them, in `test_land.py` and
    `test_train.py`; the hand gate's in `test_hand_gate.py`.
    """

### Call 67

Command:
    grep -ln "LANDED_GATES\|GATE_KINDS" tests/test_land*.py tests/test_train*.py; grep -ln "NIT_SECTIONS\|_nit_section" tests/test_land*.py; grep -ln "def test_factory_impacts_match" tests/test_*.py; grep -ln "effort" tests/test_train*.py tests/test_close_lock.py; grep -ln "vouch\|unvouched" tests/test_land*.py tests/test_train*.py tests/test_close_lock.py; grep -ln "drive_train" tests/test_*.py
Exit: 0
Output:
    tests/test_land_question.py
    tests/test_land.py
    tests/test_train_gate.py
    tests/test_train_lifecycle.py
    tests/test_train_marshal.py
    tests/test_train_patch.py
    tests/test_train_resolve.py
    tests/test_train.py
    tests/test_indicators.py
    tests/test_land_direct_train.py
    tests/test_land_pr.py
    tests/test_land_question.py
    tests/test_land.py
    tests/test_train_gate.py
    tests/test_train_lifecycle.py
    tests/test_train_loop.py
    tests/test_train_marshal.py
    tests/test_train_patch.py
    tests/test_train_resolve.py
    tests/test_train.py

### Call 68

Command:
    grep -n "LANDED_GATES\|GATE_KINDS" tests/test_land_question.py | head -3; grep -n "NIT_SECTIONS\|_nit_section" tests/test_land_base.py | head -3; grep -n "effort" tests/test_train_resolve.py | head -2
Exit: 0
Stages: 0 0
Output:
    822:    assert factory.landing.GATE_KINDS == sdlc.metrics.LANDED_GATES
    823:    assert "pr" in factory.landing.GATE_KINDS, "708 R11: a pull request's checks gated it"
    533:    for name in ("NIT_SECTIONS", "TAKEN_RE", "LIST_ITEM_RE"):
    353:    assert argv[argv.index("--effort") + 1] == "medium", "454 R4: the resolver's own effort"

### Call 69

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert old in s, (p, old); s=s.replace(old,new,1); open(p,'w',newline="\n").write(s)
    rep('scripts/metrics.py', "# pinned to it by `tests/test_land.py`.", "# pinned to it by `tests/test_land_question.py`.")
    rep('scripts/sdlc.py', "`_nit_section()`), read by `inbox-commit` before it retires a nit; `tests/test_land.py` pins them.",
        "`_nit_section()`), read by `inbox-commit` before it retires a nit; `tests/test_land_base.py` pins\n# them.")
    rep('tests/test_factory_agent.py', "(The resolver's is pinned in `tests/test_train.py`,", "(The resolver's is pinned in `tests/test_train_resolve.py`,")
    rep('tests/train_driver.py', """under a name of its own. `tests/test_train.py` and `tests/test_land.py` both drive trains with it
    (147 R15),""", """under a name of its own. The train's test files and the landing's both drive trains with it
    (147 R15),""")
    rep('tests/test_records_ledger.py', """The landing's and the train's refusals are tested beside them, in `test_land.py` and
    `test_train.py`; the hand gate's in `test_hand_gate.py`.""", """The landing's and the train's refusals are tested beside them, in the landing's and the train's
    test files (`test_land*.py`, `test_train*.py`); the hand gate's in `test_hand_gate.py`.""")
    rep('.sdlc/config.toml', """# test_train.py, test_land.py and test_retro.py unless the round touches their code""",
        """# the train's and the landing's test files and test_retro.py unless the round touches their code""")
    rep('pyproject.toml', "which test_train.py, test_land.py, test_factory_seed.py and test_factory_spike.py otherwise run in-process",
        "which the train's and the landing's test files, test_factory_seed.py and test_factory_spike.py otherwise run in-process")
    rep('docs/CONTRIBUTING.md', """`tests/test_train.py`, `tests/test_land.py`, `tests/test_factory_seed.py` and
    `tests/test_factory_spike.py` run in-process""", """The train's test files (`tests/test_close_lock.py` and `tests/test_train*.py` but
    `test_train_lifecycle.py`), the landing's (`tests/test_land.py`, `test_land_question.py`,
    `test_land_checks.py` and `test_land_base.py`), `tests/test_factory_seed.py` and
    `tests/test_factory_spike.py` run in-process""")
    rep('docs/CONTRIBUTING.md', """`tmp_path` tests of `tests/test_train.py`, `tests/test_land.py` and `tests/test_retro.py`. They""",
        """`tmp_path` tests of the train's and the landing's test files and `tests/test_retro.py`. They""")
    EOF
    sed -n 1,8p tests/test_train_lifecycle.py; grep -n "test_land\b\|test_land\.py\|test_train\.py" docs/*.md README.md plugins/factory/README.md AGENTS.md .sdlc/*.md 2>/dev/null
Exit: 0
Output:
    """The landing train's lifecycle and each of its changes' (523): `run_records.TRAIN_LIFECYCLE` and
    `MEMBER_LIFECYCLE` declare their states, what moves them, when a second train may begin and when a
    build may start on a change in one, and these hold the code to them with the checks every lifecycle
    shares (`tests/lifecycles.py`). A state added there fails here until it has its fixture and each
    reader its cell. `test_train.py` holds what a train does; this holds which state each command leaves
    and what each reader makes of one."""

    from __future__ import annotations
    docs/CONTRIBUTING.md:128:`test_train_lifecycle.py`), the landing's (`tests/test_land.py`, `test_land_question.py`,
    .sdlc/DIRECTION.md:73:  `factory.py` to 17,046. `tests/test_train.py` is 10,328 lines and 29% of the suite's time.

### Call 70

Command:
    python3 - <<'EOF'
    p='tests/test_train_lifecycle.py'; s=open(p).read()
    old="""reader its cell. `test_train.py` holds what a train does; this holds which state each command leaves
    and what each reader makes of one."""
    new="""reader its cell. `test_train.py` and the train's other test files hold what a train does; this
    holds which state each command leaves and what each reader makes of one."""
    assert old in s; s=s.replace(old,new); open(p,'w',newline="\n").write(s)
    EOF
    sed -n 66,78p .sdlc/DIRECTION.md; tail -2 /tmp/691/train_run.log
Exit: 0
Output:
    - **Review and escapes:** 10 escapes reported, 8 changes at fault, 6 of them Tier 2. Docs raised
      the most important findings in round 1 (24), then test (18). Every important finding judged
      wrong was the same one, a test "on invented shapes" (550, 553, 591).
    - **Cost:** $1,361 in all, $1,101 of it Tier 2; 15% of it waste, $152 of that rework. 15% of
      Tier 2 builds pass their first round (n 62), 64% of Tier 1's (n 79).
    - **Code:** code grew from 70,360 to 88,045 lines and tests from 128,293 to 168,977.
      `scripts/closing.py` grew from 4,374 to 6,333 with the landing ways, `sdlc.py` to 18,402 and
      `factory.py` to 17,046. `tests/test_train.py` is 10,328 lines and 29% of the suite's time.
    - **Tests:** the timed suite read whole: 11,507 tests, 6,593 seconds summed, a median of 0.1.
      Ten tests are slow and ten have drifted from their code.
    - **Prose:** the retro skill is the largest at 11,810 tokens, then ship (8,357) and the factory's
      build (7,969). `AGENTS.md` was edited by 29 changes, 19 of them after 579 cut it to a map.
    - **Nits:** 1 open, a day old.
    ........................................................................ [ 59%]
    ...............................................................

### Call 71

Command:
    mkdir -p /tmp/691/base /tmp/691/plug && cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject && git archive HEAD | tar -x -C /tmp/691/base && cat > /tmp/691/plug/dumpfix.py <<'EOF'
    import json, os
    def pytest_collection_finish(session):
        out = [{"id": i.nodeid, "path": str(i.path), "fixtures": list(getattr(i, "fixturenames", []))} for i in session.items]
        with open(os.environ["DUMPFIX_OUT"], "w") as f:
            json.dump(out, f)
    EOF
    ls /tmp/691/base | head
Exit: 0
Stages: 0 0
Output:
    agents
    AGENTS.md
    check.sh
    defaults
    docs
    evals
    guide
    hooks
    LICENSE
    NOTICE

### Call 72

Command:
    cd /tmp/691 && python3 - <<'EOF'
    p='proof.py'; s=open(p).read()
    s=s.replace('''        if isinstance(node, (ast.Import, ast.ImportFrom)):
                continue''','''        if isinstance(node, (ast.Import, ast.ImportFrom)):
                continue
            if isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
                continue''')
    open(p,'w').write(s)
    EOF
    tail -2 /tmp/691/train_run.log
Exit: 0
Output:
    ........................................................................ [ 71%]
    ..
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 73

Command:
    uv run --group dev python /tmp/691/proof.py 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    test_train.py 297 tests and 189 other statements each in place; new: ['ejecting = train_helpers.ejecting']
    test_train.py defined more than once: ["pytestmark = pytest.mark.usefixtures('as_the_person')"]
    FAIL test_train.py names defined twice ["pytestmark = pytest.mark.usefixtures('as_the_person')"]
    test_land.py 307 tests and 138 other statements each in place; new: []
    test_land.py defined more than once: ["pytestmark = pytest.mark.usefixtures('as_the_person')"]
    FAIL test_land.py names defined twice ["pytestmark = pytest.mark.usefixtures('as_the_person')"]
    Traceback (most recent call last):
      File "/tmp/691/proof.py", line 105, in <module>
        old_items = collect(BASE, [*FAMILIES, *touched])
                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "/tmp/691/proof.py", line 95, in collect
        subprocess.run(
      File "<home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py", line 571, in run
        raise CalledProcessError(retcode, process.args,
    subprocess.CalledProcessError: Command '['<path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/.venv/bin/python', '-m', 'pytest', '--co', '-q', '-p', 'dumpfix', '-p', 'no:cacheprovider', 'tests/test_t

### Call 74

Command:
    cd /tmp/691/base && PYTHONPATH=/tmp/691/plug DUMPFIX_OUT=/tmp/691/x.json <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/.venv/bin/python -m pytest --co -q -p dumpfix -p no:cacheprovider tests/test_train.py 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    tests/test_train.py::test_begin_lists_no_check_for_a_change_kept_to_resolve_or_left_out
    tests/test_train.py::test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing
    tests/test_train.py::test_eject_takes_checks_still_due_as_the_fault[failed]
    tests/test_train.py::test_eject_takes_checks_still_due_as_the_fault[timed_out]
    tests/test_train.py::test_eject_takes_checks_still_due_as_the_fault[none]
    tests/test_train.py::test_eject_takes_checks_still_due_as_the_fault[passed]
    tests/test_train.py::test_a_bring_up_that_pulled_begins_on_the_pulled_tip
    tests/test_train.py::test_an_ejected_brought_up_change_offers_its_bring_up_undo
    tests/test_train.py::test_a_train_whose_every_change_left_on_its_checks_ends_done
    tests/test_train.py::test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up
    tests/test_train.py::test_one_rule_says_whether_a_changes_checks_are_due[True]
    tests/test_train.py::test_one_rule_says_whether_a_changes_checks_are_due[False]
    tests/test_train.py::test_a_printed_reset_quotes_a_tree_holding_a_space

    503 tests collected in 0.09s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 75

Command:
    cd /tmp/691/base && PYTHONPATH=/tmp/691/plug DUMPFIX_OUT=/tmp/691/x.json <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/.venv/bin/python -m pytest --co -q -p dumpfix -p no:cacheprovider tests/test_land.py tests/test_patch_round.py tests/test_train_lifecycle.py tests/test_round_gate.py tests/test_skills.py 2>&1 | grep -v "::" | tail -15
Exit: 0
Stages: 2 0 0
Output:
    ==================================== ERRORS ====================================
    ____________________ ERROR collecting tests/test_skills.py _____________________
    tests/test_skills.py:1983: in <module>
        for line in subprocess.run(
    <home>/.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/subprocess.py:571: in run
        raise CalledProcessError(retcode, process.args,
    E   subprocess.CalledProcessError: Command '['git', '-C', '/private/tmp/691/base', 'ls-files', '--cached', '--others', '--exclude-standard', '*.md']' returned non-zero exit status 128.
    =========================== short test summary info ============================
    ERROR tests/test_skills.py - subprocess.CalledProcessError: Command '['git', ...
    !!!!!!!!!!!!!!!!!!!! Interrupted: 1 error during collection !!!!!!!!!!!!!!!!!!!!
    545 tests collected, 1 error in 0.25s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 76

Command:
    cd /tmp/691 && python3 - <<'EOF'
    p='proof.py'; s=open(p).read()
    s=s.replace('''touched = ["test_patch_round.py", "test_train_lifecycle.py", "test_round_gate.py",
               "test_skills.py"]''','''touched = ["test_patch_round.py", "test_train_lifecycle.py", "test_round_gate.py"]''')
    s=s.replace('''        and not n.startswith("ejecting =")''','''        and not n.startswith(("ejecting =", "pytestmark ="))''')
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject && uv run --group dev python /tmp/691/proof.py 2>&1 | tail -40
Exit: 0
Stages: 1 0
Output:
    scripts/closing.py: 246 kept before, 272 after, 1 lost
    FAIL scripts/closing.py ['tests/test_train.py::test_this_files_steps_run_in_process']
    scripts/register_file.py: 246 kept before, 255 after, 1 lost
    FAIL scripts/register_file.py ['tests/test_train.py::test_this_files_steps_run_in_process']
    scripts/register_github.py: 246 kept before, 255 after, 1 lost
    FAIL scripts/register_github.py ['tests/test_train.py::test_this_files_steps_run_in_process']
    scripts/retro.py: 246 kept before, 255 after, 1 lost
    FAIL scripts/retro.py ['tests/test_train.py::test_this_files_steps_run_in_process']
    tests/in_process.py: 1048 kept before, 1058 after, 1 lost
    FAIL tests/in_process.py ['tests/test_train.py::test_this_files_steps_run_in_process']
    tests/issue_history.py: 246 kept before, 255 after, 1 lost
    FAIL tests/issue_history.py ['tests/test_train.py::test_this_files_steps_run_in_process']
    tests/test_land.py: each of its tests runs when its new file changes
    tests/test_retro.py: 246 kept before, 255 after, 1 lost
    FAIL tests/test_retro.py ['tests/test_train.py::test_this_files_steps_run_in_process']
    tests/test_train.py: each of its tests runs when its new file changes
    tests/train_driver.py: 1048 kept before, 1058 after, 1 lost
    FAIL tests/train_driver.py ['tests/test_train.py::test_this_files_steps_run_in_process']
    scripts/closing.py now runs 17 of the lock's tmp_path tests
    PROOF FAILS

### Call 77

Command:
    cd /tmp/691 && python3 - <<'EOF'
    p='proof.py'; s=open(p).read()
    s=s.replace('''    if key(d) not in ADDED and not key(d).startswith(tuple(ADDED)):
            new_home.setdefault(key(d), set()).add(d["id"])''','''    new_home.setdefault(key(d), set()).add(d["id"])''')
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject && uv run --group dev python /tmp/691/proof.py 2>&1 | tail -22; tail -2 /tmp/691/train_run.log
Exit: 0
Output:
    test_land.py defined more than once: none
    collected: 1048 before, 1058 after
    gone: none
    added: ['test_an_assumed_default_names_each_line_it_replaced'] and more copies of: ['test_this_files_steps_run_in_process']
    plugins/factory/scripts/landing.py: 1048 kept before, 1058 after, 0 lost
    plugins/factory/scripts/train.py: 1048 kept before, 1058 after, 0 lost
    scripts/closing.py: 246 kept before, 272 after, 0 lost
    scripts/register_file.py: 246 kept before, 255 after, 0 lost
    scripts/register_github.py: 246 kept before, 255 after, 0 lost
    scripts/retro.py: 246 kept before, 255 after, 0 lost
    tests/in_process.py: 1048 kept before, 1058 after, 0 lost
    tests/issue_history.py: 246 kept before, 255 after, 0 lost
    tests/test_land.py: each of its tests runs when its new file changes
    tests/test_retro.py: 246 kept before, 255 after, 0 lost
    tests/test_train.py: each of its tests runs when its new file changes
    tests/train_driver.py: 1048 kept before, 1058 after, 0 lost
    scripts/closing.py now runs 17 of the lock's tmp_path tests
    PROOF PASSES
    ........................................................................ [ 71%]
    .....................

### Call 78

Command:
    grep -n "^def test_a_train_of_one_is_gated_at_its_tip" -B2 tests/test_train_gate.py; grep -n '"scripts/closing.py",' tests/round_gate.py; grep -n "return {\"replaces\": replaced} if replaced else {}" plugins/factory/scripts/landing.py; tail -5 tests/test_land_checks.py
Exit: 0
Output:
    1930-@needs_uv
    1931-@pytest.mark.parametrize("moved", [False, True], ids=["still", "rebased"])
    1932:def test_a_train_of_one_is_gated_at_its_tip(tmp_path, capsys, moved) -> None:
    38:        "scripts/closing.py",
    797:    return {"replaces": replaced} if replaced else {}
            f", each change's cleanup ({cleanup}) run from the main checkout as its close's last step"
        )
        assert "stopping at the first deploy that stops" + clause in out["details"], out["details"]
        assert out["details"].replace(clause, "") == plain["details"]
        assert not (tmp_path / "deployed").exists() and not (tmp_path / "cleaned").exists()

### Call 79

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land.py::test_the_boundary_set_is_named" "tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named" "tests/test_round_gate.py::test_left_out_is_every_file_none_of_whose_triggers_changed" "tests/test_land_question.py::test_an_assumed_default_names_each_line_it_replaced" 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'test_train_gate.py::test_a_train_of_one_is_gated_at_its_tip'}
    E       assert {'test_close_..._intent', ...} == frozenset({'t...intent', ...})
    E
    E         Extra items in the left set:
    E         'test_train_gate.py::test_a_train_of_one_is_gated_at_its_tip'
    E         Use -v to get more diff
    E       AssertionError: assert {'tests/test_....py': [], ...} == {'tests/test_....py': [], ...}
    E
    E         Omitting 11 identical items, use -vv to show
    E         Differing items:
    E         {'tests/test_land_checks.py': ['plugins/factory/scripts/autopilot.py']} != {'tests/test_land_checks.py': []}
    E         Use -v to get more diff
    E       AssertionError: assert ['tests/test_...etro.py', ...] == ['tests/test_...rain.py', ...]
    E
    E         At index 0 diff: 'tests/test_close_lock.py' != 'tests/test_land.py'
    E         Left contains one more item: 'tests/test_train_resolve.py'
    E         Use -v to get more diff
    E       KeyError: 'replaces'
    FAILED tests/test_land.py::test_the_boundary_set_is_named - AssertionError: {...
    FAILED tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named

### Call 80

Command:
    uv run --group dev pytest -q "tests/test_land_question.py::test_an_assumed_default_names_each_line_it_replaced" 2>&1 | grep -E "^E  |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'D3: Hash the... with a hash.' == 'D3: Hash the...rity round 1)'
    E
    E         Skipping 33 identical leading characters in diff, use -v to show
    E         - ith a hash. (replaces D2, raised by code round 2; D1, raised by security round 1)
    E         + ith a hash.

### Call 81

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land.py::test_the_boundary_set_is_named" "tests/test_round_gate.py::test_every_load_of_a_left_out_file_is_named" "tests/test_round_gate.py::test_left_out_is_every_file_none_of_whose_triggers_changed" "tests/test_land_question.py::test_an_assumed_default_names_each_line_it_replaced" tests/test_skills.py -k "push or boundary or load_of or left_out_is or replaced" 2>&1 | tail -2; git diff --stat; tail -3 /tmp/691/train_run.log
Exit: 0
Output:
     plugins/factory/README.md          |     5 +-
     plugins/factory/scripts/landing.py |    28 +-
     pyproject.toml                     |     2 +-
     scripts/metrics.py                 |     2 +-
     scripts/sdlc.py                    |     3 +-
     tests/in_process.py                |    45 +-
     tests/round_gate.py                |    28 +-
     tests/test_factory_agent.py        |     2 +-
     tests/test_land.py                 |  8120 +-------------------------
     tests/test_patch_round.py          |     2 +-
     tests/test_records_ledger.py       |     4 +-
     tests/test_round_gate.py           |    49 +-
     tests/test_skills.py               |    10 +-
     tests/test_train.py                | 10760 ++++-------------------------------
     tests/test_train_lifecycle.py      |     6 +-
     tests/train_driver.py              |     2 +-
     18 files changed, 1419 insertions(+), 17657 deletions(-)
    ........................................................................ [ 59%]
    ........................................................................ [ 71%]
    ..........................

### Call 82

Command:
    python3 - <<'EOF'
    SCRATCH_T = """Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does.
    Nothing here runs an agent: a review or a resolution is written as the agent would reply."""
    SCRATCH_L = """Each test builds a bare scratch repo and makes its changes with `sdlc.py new`, as a host does, so
    the landing runs the real ship, base and close, never a copy. Nothing here runs an agent: a
    review or a resolution is written as the agent would reply."""
    docs = {
    "train_helpers": """What the landing train's test files share: `factory.py` and `sdlc.py` loaded by path, once for
    the family, the scratch host and its ready changes, and the stand-in replies a train's agents
    give. A helper one file alone uses lives in that file. Imported by name, never copied.
    """,
    "land_helpers": """What the landing's test files share: `factory.py` and `sdlc.py` loaded by path, once for the
    family, the scratch host and its ready changes, and the replies a landing's agents give. A helper
    one file alone uses lives in that file. Imported by name, never copied.
    """,
    "test_close_lock": f"""139: close holds `_main_lock()` from its merge to its `Close` commit (R12–R15), and a close that
    hands itself to the merged script runs under its parent's hold (451). `scripts/closing.py` is the
    code under test; a round that changes it runs these.

    {SCRATCH_T}
    """,
    "test_train": f"""139: the landing train. A batch is stacked, in `land-check`'s order, each change on the one
    before; the changes are closed in order, each by `sdlc.py close`'s fast-forward, so the base
    branch's first-parent line reads as a one-at-a-time landing. Here: the train's repo, its question,
    stacking and closing, the person's impact, the base moving under it, waiting its turn, the one
    driver, ejections and their records, kept changes, the host's deploy, and how often its readings
    and steps ask git. The gate, the loop, the marshal, patch rounds and conflicts each have a file
    of their own beside this one.

    {SCRATCH_T}
    """,
    "test_train_gate": f"""139: the train is gated once at its tip, and a red tip bisected, the change at fault ejected
    (R5–R8, R17): acceptance checks as stacked, `commands.build` (185), a green build or round gate
    reused (427, 484), a red tip bisected by `bisect_check` (564), the gate and the bisect run remotely
    (572), and a train of one (217).

    {SCRATCH_T}
    """,
    "test_train_resolve": f"""139, 289: a conflict met while stacking is resolved once, by one landing agent: its stages kept,
    its resolution reviewed, recorded and replayed on the next stack, and a resolution outside its
    files, or a rebase left half done, refused.

    {SCRATCH_T}
    """,
    "test_train_loop": f"""147: the loop, `train --run`, takes each step a reading names, stops and resumes, and cancels
    between steps; acceptance checks run as stacked (185); and the landing runs once on the yes (632).

    {SCRATCH_T}
    """,
    "test_train_marshal": f"""596: the marshal, called on a train's repeated faults, rules how it goes on; it adds a change
    that became ready (604), and two faults it proves are patched together, gated once at the tip
    (614).

    {SCRATCH_T}
    """,
    "test_train_patch": f"""581: the landing's yes covers the patch rounds a train opens on a red laid on a change, and a
    put-back keeps a stopped round's edits (634).

    {SCRATCH_T}
    """,
    "test_land": f"""The factory's landing: a batch of ready changes shipped, committed, brought up to date and
    closed through `sdlc.py`'s own commands, which `factory.py` runs from its own version beside it.
    Here: finding that `sdlc`, the steps run in-process (349), the commit message, a batch end to
    end, the step record, the register, a kept change at landing, and how a landing was gated. What
    the question shows, the checks it runs and the base it follows each have a file of their own.

    {SCRATCH_L}
    """,
    "test_land_question": f"""What the landing's question shows the person: what the approver shows (465), the person's impact
    (275), the agents' nits (129), what changed since it was shown (510), the builder's panel (569),
    the landing's own behaviour review (651) and a nit a patch round fixed (660).

    {SCRATCH_L}
    """,
    "test_land_checks": f"""What the landing runs behind its yes: acceptance checks, cleared before ready (308), a host's own
    skills' cases (313), its landing probe (365) and deploy (448), and what a close runs (452).

    {SCRATCH_L}
    """,
    "test_land_base": f"""The landing following the base branch (104): a patch round done before a first landing (480),
    what no review read, a fix asked at landing, and escalations that clear (145).

    {SCRATCH_L}
    """,
    }
    for name, doc in docs.items():
        p=f"tests/{name}.py"; s=open(p).read()
        assert s.startswith('"""X"""\n'), p
        s='"""'+doc.rstrip("\n")+'\n"""\n'+s[len('"""X"""\n'):]
        open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev ruff check -q tests/ && uv run --group dev ruff format --check -q tests/ scripts plugins; awk 'length > 100 {print FILENAME": "FNR}' tests/*helpers.py tests/test_land*.py tests/test_train*.py tests/test_close_lock.py
Exit: 0
Output:
    tests/land_helpers.py: 239
    tests/test_land_checks.py: 1106
    tests/test_land_checks.py: 1189
    tests/test_land_pr.py: 501
    tests/test_land_question.py: 461
    tests/test_land_question.py: 1929
    tests/test_land.py: 456
    tests/test_land.py: 1609
    tests/test_train_gate.py: 90
    tests/test_train.py: 1153
    tests/test_close_lock.py: 1
    [This command modified 5 files you've previously read: tests/test_land_checks.py, tests/test_train.py, tests/test_train_gate.py, tests/test_land.py, tests/test_land_question.py. Call Read before editing.]

### Call 83

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'; s=open(p).read()
    old="""end, the step record, the register, a kept change at landing, and how a landing was gated. What
    the question shows, the checks it runs and the base it follows each have a file of their own."""
    new="""end, the step record, the register, a kept change at landing, how a landing was gated, a landing
    through a pull request and the issue it files. What the question shows, the checks it runs and
    the base it follows each have a file of their own."""
    assert old in s; s=s.replace(old,new); open(p,'w',newline="\n").write(s)
    EOF
    sed -n 1,40p tests/test_land.py; tail -3 /tmp/691/train_run.log
Exit: 0
Output:
    from factory_helpers import _recorded, git_calls
    from in_process import REAL_PROCESS_TESTS, InProcessRefused
    from land_helpers import (
        BUG,
        CHECKS,
        OWN,
        PRE,
        REGISTER,
        REVIEWED,
        ROOT,
        SETTLED_LEDGER,
        TERSE,
        _config,
        _folder,
        _forge,
        _gated,
        _git,
    ........................................................................ [ 59%]
    ........................................................................ [ 71%]
    .............................

### Call 84

Command:
    python3 - <<'EOF'
    import ast
    def defs(p):
        t=ast.parse(open(p).read()); out={}
        for n in t.body:
            names = [n.name] if hasattr(n,'name') else [x.id for tg in getattr(n,'targets',[]) for x in ast.walk(tg) if isinstance(x,ast.Name)]
            for nm in names: out[nm]=ast.dump(n)
        return out
    import glob
    tr={}; la={}
    for p in ["tests/train_helpers.py"]+glob.glob("tests/test_train*.py")+["tests/test_close_lock.py"]:
        if 'lifecycle' in p: continue
        for k,v in defs(p).items(): tr.setdefault(k,v)
    for p in ["tests/land_helpers.py","tests/test_land.py","tests/test_land_question.py","tests/test_land_checks.py","tests/test_land_base.py"]:
        for k,v in defs(p).items(): la.setdefault(k,v)
    fh=defs("tests/factory_helpers.py")
    both=sorted(k for k in tr if k in la and not k.startswith("test_"))
    print("shared names:",len(both))
    for k in both:
        print(k, "same" if tr[k]==la[k] else "differ", "| in factory_helpers:", ("same" if fh.get(k)==tr[k] else "differs") if k in fh else "-")
    EOF
Exit: 0
Output:
    _carrying differ | in factory_helpers: -
    _committed_step differ | in factory_helpers: -
    _config differ | in factory_helpers: -
    _entry differ | in factory_helpers: -
    _folder same | in factory_helpers: -
    _gated differ | in factory_helpers: -
    _git same | in factory_helpers: differs
    _in_process same | in factory_helpers: -
    _landed_line differ | in factory_helpers: -
    _load same | in factory_helpers: same
    _move differ | in factory_helpers: -
    _named differ | in factory_helpers: -
    _ready differ | in factory_helpers: -
    _repo differ | in factory_helpers: -
    _resolving differ | in factory_helpers: -
    _run differ | in factory_helpers: differs
    factory differ | in factory_helpers: differs
    needs_uv same | in factory_helpers: same
    pytestmark same | in factory_helpers: -
    sdlc differ | in factory_helpers: differs

### Call 85

Command:
    grep -n "^def _folder" -A6 tests/train_helpers.py; grep -n "^needs_uv\|^ROOT\|^def _load" tests/train_helpers.py tests/land_helpers.py
Exit: 0
Output:
    188:def _folder(tree: Path) -> Path:
    189-    return tree / ".sdlc" / "work" / tree.name
    190-
    191-
    192-def _move(root: Path, n: int) -> None:
    193-    """The base branch moves on, touching nothing a change does."""
    194-    (root / f"elsewhere-{n}.txt").write_text("moved on\n", encoding="utf-8")
    tests/train_helpers.py:19:ROOT = Path(__file__).resolve().parents[1]
    tests/train_helpers.py:22:def _load(name: str, path: Path):
    tests/train_helpers.py:88:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    tests/land_helpers.py:18:ROOT = Path(__file__).resolve().parents[1]
    tests/land_helpers.py:21:def _load(name: str, path: Path):
    tests/land_helpers.py:35:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")

### Call 86

Command:
    grep -n "^from factory_helpers import" tests/test_patch_round.py tests/train_helpers.py tests/land_helpers.py; sed -n 17,40p tests/test_patch_round.py; grep -n "^def _head" -B3 tests/factory_helpers.py | head
Exit: 0
Stages: 0 0
Output:
        _on_main,
        _run,
        factory,
    )

    # A patch round is the person's (R10): this suite may run inside a builder's own session.
    pytestmark = pytest.mark.usefixtures("as_the_person")
    ROOT = Path(__file__).resolve().parents[1]
    CHANGED = "- [x] D1 (code round 1, default): Page at 50? → decided: 100\n"
    LEDGER = "# Decisions\n\n" + CHANGED
    WORDS = "- [x] R1 (person, patch): name the flag keep_drafts\n"


    def _ready(tmp_path: Path, ledger: str = LEDGER, check: str = "true", extra: str = "") -> Path:
        """Change 008 at `stage: test`, READY, its ledger `ledger`, a gate on the base branch."""
        root = _change(tmp_path, 2, "test")
    259-    return _run(capsys, factory.cmd_verdicts, root, "008", head, True)
    260-
    261-
    262:def _head(root: Path) -> str:

### Call 87

Command:
    python3 - <<'EOF'
    import ast, glob
    MOVE = {"ROOT", "_load", "needs_uv", "_folder"}
    def remove_defs(p, names):
        s = open(p).read(); lines = s.splitlines(keepends=True)
        t = ast.parse(s)
        spans = []
        for n in t.body:
            nm = getattr(n, "name", None) or (n.targets[0].id if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name) else None)
            if nm in names:
                spans.append((n.lineno - 1, n.end_lineno))
        for a, b in sorted(spans, reverse=True):
            del lines[a:b]
        open(p, "w", newline="\n").write("".join(lines))

    def regroup(p, fam):
        s = open(p).read(); t = ast.parse(s); lines = s.splitlines(keepends=True)
        moved = set(); fh_node = None; fam_node = None
        for n in t.body:
            if isinstance(n, ast.ImportFrom) and n.module == fam: fam_node = n
            if isinstance(n, ast.ImportFrom) and n.module == "factory_helpers": fh_node = n
        if not fam_node: return
        keep = [a.name for a in fam_node.names if a.name not in MOVE]
        moved = [a.name for a in fam_node.names if a.name in MOVE]
        if not moved: return
        fh = [a.name for a in fh_node.names] if fh_node else []
        edits = []
        edits.append((fam_node.lineno - 1, fam_node.end_lineno, f"from {fam} import ({', '.join(keep)},)\n" if keep else ""))
        if fh_node:
            edits.append((fh_node.lineno - 1, fh_node.end_lineno, f"from factory_helpers import ({', '.join(fh + moved)},)\n"))
        else:
            edits.append((fam_node.lineno - 1, fam_node.lineno - 1, f"from factory_helpers import ({', '.join(moved)},)\n"))
        for a, b, text in sorted(edits, reverse=True):
            lines[a:b] = [text]
        open(p, "w", newline="\n").write("".join(lines))

    for fam, files in (("train_helpers", ["tests/test_close_lock.py"] + [f for f in glob.glob("tests/test_train*.py") if "lifecycle" not in f]),
                       ("land_helpers", ["tests/test_land.py", "tests/test_land_question.py", "tests/test_land_checks.py", "tests/test_land_base.py"])):
        for f in files: regroup(f, fam)
        remove_defs(f"tests/{fam}.py", MOVE)
        p = f"tests/{fam}.py"; s = open(p).read()
        s = s.replace("from factory_helpers import _recorded", "from factory_helpers import ROOT, _folder, _load, _recorded", 1)
        open(p, "w", newline="\n").write(s)
    p = "tests/factory_helpers.py"; s = open(p).read()
    anchor = "def slug_holding(monkeypatch, *words: str) -> Path:"
    s = s.replace(anchor, "def _folder(tree: Path) -> Path:\n    return tree / \".sdlc\" / \"work\" / tree.name\n\n\n" + anchor, 1)
    open(p, "w", newline="\n").write(s)
    p = "tests/test_patch_round.py"; s = open(p).read()
    s = s.replace("@trains.needs_uv\n", "@needs_uv\n", 1)
    s = s.replace("    factory,\n)\n", "    factory,\n    needs_uv,\n)\n", 1)
    open(p, "w", newline="\n").write(s)
    EOF
    uv run --group dev ruff check --fix --select F401,I001 -q tests/; uv run --group dev ruff format -q tests/; uv run --group dev ruff check tests/ | tail -20
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    [This command modified 6 files you've previously read: tests/test_land_checks.py, ../../../../../../../tmp/691/train_run.log, tests/test_train.py, tests/test_train_gate.py, tests/test_land.py and 1 more. Call Read before editing.]

### Call 88

Command:
    git status --short; head -30 tests/train_helpers.py | tail -14; uv run --group dev python /tmp/691/proof.py 2>&1 | tail -22
Exit: 0
Stages: 1 0
Output:
    FAIL test_land.py _folder not found with an equal tree []
    test_land.py 307 tests and 138 other statements each in place; new: []
    test_land.py defined more than once: none
    collected: 1048 before, 1058 after
    gone: none
    added: ['test_an_assumed_default_names_each_line_it_replaced'] and more copies of: ['test_this_files_steps_run_in_process']
    plugins/factory/scripts/landing.py: 1048 kept before, 1058 after, 0 lost
    plugins/factory/scripts/train.py: 1048 kept before, 1058 after, 0 lost
    scripts/closing.py: 246 kept before, 272 after, 0 lost
    scripts/register_file.py: 246 kept before, 255 after, 0 lost
    scripts/register_github.py: 246 kept before, 255 after, 0 lost
    scripts/retro.py: 246 kept before, 255 after, 0 lost
    tests/in_process.py: 1048 kept before, 1058 after, 0 lost
    tests/issue_history.py: 246 kept before, 255 after, 0 lost
    tests/test_land.py: each of its tests runs when its new file changes
    tests/test_retro.py: 246 kept before, 255 after, 0 lost
    tests/test_train.py: each of its tests runs when its new file changes
    tests/train_driver.py: 1048 kept before, 1058 after, 0 lost
    scripts/closing.py now runs 17 of the lock's tmp_path tests
    PROOF FAILS

### Call 89

Command:
    grep -E "^(FAILED|ERROR)|passed|failed" /tmp/691/train_run.log | tail -20
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit
    ERROR tests/test_train_lifecycle.py::test_the_trains_state_is_read_from_its_file_and_its_lock[None]
    ERROR tests/test_train_lifecycle.py::test_the_trains_state_is_read_from_its_file_and_its_lock[under way]
    ERROR tests/test_train_lifecycle.py::test_the_trains_state_is_read_from_its_file_and_its_lock[running]
    ERROR tests/test_train_lifecycle.py::test_a_changes_state_is_read_from_the_trains_file[None]
    ERROR tests/test_train_lifecycle.py::test_a_changes_state_is_read_from_the_trains_file[live]
    ERROR tests/test_train_lifecycle.py::test_a_changes_state_is_read_from_the_trains_file[proposed]
    ERROR tests/test_train_lifecycle.py::test_a_changes_state_is_read_from_the_trains_file[landed]
    ERROR tests/test_train_lifecycle.py::test_a_changes_state_is_read_from_the_trains_file[ejected]
    ERROR tests/test_train_lifecycle.py::test_each_command_makes_the_trains_declared_moves_and_no_other
    ERROR tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
    ERROR tests/test_train_lifecycle.py::test_a_train_begins_only_in_the_states_the_table_lets_it
    1 failed, 594 passed, 1 skipped, 11 errors in 1257.30s (0:20:57)

### Call 90

Command:
    grep -n "_ ERROR at setup of test_the_trains_state_is_read_from_its_file_and_its_lock.None. _" -A40 /tmp/691/train_run.log | grep -E "^[0-9]+-E |Error" | head -10; grep -n "test_a_put_back_change_takes_its_patch_into_its_landing_commit ___" -A80 /tmp/691/train_run.log | grep -E "^[0-9]+-E " | head -20
Exit: 0
Stages: 0 0 0
Output:
    23-E       AssertionError: assert 1 == 0
    24-E        +  where 1 = <function cmd_train at 0x109c72160>(PosixPath('<tmp>/pytest-of-<user>/pytest-6179/trains0/begun'), begin=['001', '002'], by='auto')
    25-E        +    where <function cmd_train at 0x109c72160> = <module 'factory_train' from '<path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/plugins/factory/scripts/train.py'>.cmd_train
    26-E        +      where <module 'factory_train' from '<path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/plugins/factory/scripts/train.py'> = factory.train
    28-tests/test_train_lifecycle.py:57: AssertionError
    270-E       AssertionError: {'refusals': ["train --begin --by person lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]}

### Call 91

Command:
    echo "SESSION=${SDLC_FACTORY_AGENT_SESSION:-unset}"; cd /tmp/691/base && <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/.venv/bin/python -m pytest -q -p no:cacheprovider "tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit" "tests/test_train_lifecycle.py::test_a_train_begins_only_in_the_states_the_table_lets_it" 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    SESSION=1
    FAILED tests/test_train.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit
    ERROR tests/test_train_lifecycle.py::test_a_train_begins_only_in_the_states_the_table_lets_it
    1 failed, 1 error in 2.50s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject

### Call 92

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -p no:cacheprovider "tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit" tests/test_train_lifecycle.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ............................................                             [100%]
    44 passed in 23.44s

### Call 93

Command:
    cd /tmp/691 && python3 - <<'EOF'
    p='proof.py'; s=open(p).read()
    s=s.replace('''    after = {}
        for f in news:''','''    after = {}
        for f in [*news, "factory_helpers.py"]:''')
    s=s.replace('''    twice = sorted(
            n for n, ps in after.items()''','''    twice = sorted(
            n for n, ps in ((n, [p for p in ps if p[0] != "factory_helpers.py"]) for n, ps in after.items())''')
    s=s.replace('''    extra = sorted(n for n in after if n not in old_names and n not in ADDED)''','''    extra = sorted(
            n for n, ps in after.items()
            if n not in old_names and n not in ADDED and any(p[0] != "factory_helpers.py" for p in ps)
        )''')
    open(p,'w').write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject && uv run --group dev python /tmp/691/proof.py 2>&1 | head -8
Exit: 0
Stages: 0 0
Output:
    test_train.py 297 tests and 189 other statements each in place; new: ['ejecting = train_helpers.ejecting']
    test_train.py defined more than once: none
    test_land.py 307 tests and 138 other statements each in place; new: []
    test_land.py defined more than once: none
    collected: 1048 before, 1058 after
    gone: none
    added: ['test_an_assumed_default_names_each_line_it_replaced'] and more copies of: ['test_this_files_steps_run_in_process']
    plugins/factory/scripts/landing.py: 1048 kept before, 1058 after, 0 lost

### Call 94

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_land_question.py tests/test_land_checks.py tests/test_land_base.py tests/test_patch_round.py tests/test_round_gate.py tests/test_close_lock.py > /tmp/691/land_run.log 2>&1
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bj1icqlve. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-691-landing-tests-split-by-subject/bbba4937-a15a-471b-924f-89f8c712f019/tasks/bj

### Call 95

Command:
    grep -n "^def read_only_command\|^def simple_commands" plugins/factory/scripts/*.py | head; uv run --group dev python -c "
    import importlib.util
    s=importlib.util.spec_from_file_location('f','plugins/factory/scripts/factory.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
    cmd='''wc -l tests/train_helpers.py tests/land_helpers.py tests/test_close_lock.py tests/test_train.py tests/test_train_gate.py tests/test_train_loop.py tests/test_train_marshal.py tests/test_train_patch.py tests/test_train_resolve.py tests/test_land.py tests/test_land_question.py tests/test_land_checks.py tests/test_land_base.py | awk '\$2 != \"total\" && \$1 > 2600 { bad = 1 } END { exit bad }' '''
    print(m.read_only_command(cmd))
    "
Exit: 1
Output:
    plugins/factory/scripts/landing.py:2629:def read_only_command(text: str, checkout: Path) -> str | None:
    Traceback (most recent call last):
      File "<string>", line 5, in <module>
    AttributeError: module 'f' has no attribute 'read_only_command'

### Call 96

Command:
    cat > /tmp/691/ro.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    s=importlib.util.spec_from_file_location('f','plugins/factory/scripts/factory.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
    print(repr(m.landing.read_only_command(Path(sys.argv[1]).read_text(), Path.cwd())))
    EOF
    cat > /tmp/691/cmd1.sh <<'EOF'
    wc -l tests/train_helpers.py tests/land_helpers.py tests/test_close_lock.py tests/test_train.py tests/test_train_gate.py tests/test_train_loop.py tests/test_train_marshal.py tests/test_train_patch.py tests/test_train_resolve.py tests/test_land.py tests/test_land_question.py tests/test_land_checks.py tests/test_land_base.py | awk '$2 != "total" && $1 > 2600 { bad = 1 } END { exit bad }'
    EOF
    uv run --group dev python /tmp/691/ro.py /tmp/691/cmd1.sh
Exit: 0
Output:
    "`awk` isn't a read-only program the list names"

### Call 97

Command:
    : > /tmp/691/cmd2.sh; for f in train_helpers land_helpers test_close_lock test_train test_train_gate test_train_loop test_train_marshal test_train_patch test_train_resolve test_land test_land_question test_land_checks test_land_base; do echo "sed -n '2601,\$p' tests/$f.py | grep -c '' | grep -qx 0" >> /tmp/691/cmd2.sh; done; head -2 /tmp/691/cmd2.sh; uv run --group dev python /tmp/691/ro.py /tmp/691/cmd2.sh; (set -e; . /tmp/691/cmd2.sh) && echo PASS
Exit: 0
Output:
    sed -n '2601,$p' tests/train_helpers.py | grep -c '' | grep -qx 0
    sed -n '2601,$p' tests/land_helpers.py | grep -c '' | grep -qx 0
    "`sed` isn't a read-only program the list names"
    PASS

### Call 98

Command:
    sed -n 2629,2660p plugins/factory/scripts/landing.py; grep -n "^READ_ONLY_PROGRAMS\|READ_ONLY_PROGRAMS =" -A12 plugins/factory/scripts/*.py | head -20
Exit: 0
Stages: 0 0
Output:
                return f"`{part.strip()}` can't be read: {e}"
            if not words:
                return "an empty command between separators"
            program = words[0]
            if program not in READ_ONLY_PROGRAMS:
                return f"`{program}` isn't a read-only program the list names"
            if program == "git" and (len(words) < 2 or words[1] not in READ_ONLY_GIT):
    plugins/factory/scripts/landing.py:2542:READ_ONLY_PROGRAMS = frozenset({"grep", "ugrep", "cat", "head", "tail", "wc", "test", "[", "true",
    plugins/factory/scripts/landing.py-2543-                                "false", "git"})  # fmt: skip
    plugins/factory/scripts/landing.py-2544-READ_ONLY_GIT = frozenset({"log", "show", "diff"})
    plugins/factory/scripts/landing.py-2545-READ_ONLY_GIT_REFUSED = ("--output", "--ext-diff", "--textconv")
    plugins/factory/scripts/landing.py-2546-# grep's flags that follow a symlink while recursing (GNU `-R`, BSD `-S` and `-O`, ugrep `-R` and
    plugins/factory/scripts/landing.py-2547-# `-S`), which the path rule can't see: a link inside the checkout read through to a file outside.
    plugins/factory/scripts/landing.py-2548-GREP_FOLLOWS = frozenset("RSO")
    plugins/factory/scripts/landing.py-2549-# The greps the flag rules below bind: `ugrep` named as itself is one, its `-O` read as ugrep's
    plugins/factory/scripts/landing.py-2550-# extension filter (`UGREP_EXTENSION`), not BSD's follow, since its command word proves the binary
    plugins/factory/scripts/landing.py-2551-# with nothing run (320). `ug` is not on the list: it loads a `.ugrep` config, which may run a
    plugins/factory/scripts/landing.py-2552-# program. Any other grep, ugrep under the name `grep` included, keeps every flag refused.
    plugins/factory/scripts/landing.py-2553-GREPS = frozenset({"grep", "ugrep"})
    plugins/factory/scripts/landing.py-2554-UGREP_EXTENSION = frozenset("O")

### Call 99

Command:
    : > /tmp/691/cmd3.sh; for f in train_helpers land_helpers test_close_lock test_train test_train_gate test_train_loop test_train_marshal test_train_patch test_train_resolve test_land test_land_question test_land_checks test_land_base; do echo "tail -n +2601 tests/$f.py | grep -c '' | grep -qx 0" >> /tmp/691/cmd3.sh; done; uv run --group dev python /tmp/691/ro.py /tmp/691/cmd3.sh; (set -e; . /tmp/691/cmd3.sh) && echo PASS
Exit: 0
Output:
    'an empty command between separators'
    PASS

### Call 100

Command:
    printf '%s' "$(cat /tmp/691/cmd3.sh)" > /tmp/691/cmd4.sh; uv run --group dev python /tmp/691/ro.py /tmp/691/cmd4.sh; head -1 /tmp/691/cmd3.sh > /tmp/691/cmd5.sh; uv run --group dev python /tmp/691/ro.py /tmp/691/cmd5.sh
Exit: 0
Output:
    None
    'an empty command between separators'

### Call 101

Command:
    awk '/^```sh/{f=1;next} /^```/{f=0} f' .sdlc/work/691-landing-tests-split-by-subject/checks.md > /tmp/691/check_block.sh; printf '%s' "$(cat /tmp/691/check_block.sh)" > /tmp/691/cb.sh; uv run --group dev python /tmp/691/ro.py /tmp/691/cb.sh; sh -ec ". /tmp/691/check_block.sh" >/dev/null && echo "PASS here"; (cd /tmp/691/base && sh -ec ". /tmp/691/check_block.sh" >/dev/null 2>&1) || echo "FAILS on the base"; git status --short | grep -v "^??" | wc -l
Exit: 0
Output:
    None
    PASS here
    FAILS on the base
          19

### Call 102

Command:
    wc -l tests/train_helpers.py tests/land_helpers.py tests/test_close_lock.py tests/test_train.py tests/test_train_gate.py tests/test_train_loop.py tests/test_train_marshal.py tests/test_train_patch.py tests/test_train_resolve.py tests/test_land.py tests/test_land_question.py tests/test_land_checks.py tests/test_land_base.py; tail -2 /tmp/691/land_run.log
Exit: 0
Output:
         516 tests/train_helpers.py
         370 tests/land_helpers.py
         760 tests/test_close_lock.py
        1566 tests/test_train.py
        2096 tests/test_train_gate.py
        2009 tests/test_train_loop.py
        1959 tests/test_train_marshal.py
         975 tests/test_train_patch.py
         979 tests/test_train_resolve.py
        1970 tests/test_land.py
        2342 tests/test_land_question.py
        2584 tests/test_land_checks.py
        2505 tests/test_land_base.py
       20631 total
    ........................................................................ [ 13%]
    ..................................................

### Call 103

Command:
    git grep -n "test_train\b\|test_train\.py\|test_land\.py\|test_land\b" -- ':!tests/test_train*.py' ':!tests/test_land*.py' ':!tests/test_close_lock.py' | grep -v "^tests/test_retro.py\|^tests/test_indicators.py\|def test_train_\|test_train_lifecycle\|test_land_pr\|test_land_direct" ; python3 - <<'EOF'
    p='<path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/.sdlc/work/691-landing-tests-split-by-subject/notes.md'
    s=open(p).read(); s=s.replace("(about 2,570 lines)","(2,584 lines)"); open(p,'w',newline="\n").write(s)
    EOF
Exit: 0
Output:
    plugins/factory/scripts/factory.py:13171:# The release impacts, a copy of `sdlc.py`'s `IMPACTS`, pinned by `tests/test_train.py`: what a
    tests/fixtures/evidence-560-behaviour.evidence.md:33:     tests/test_train.py                     |   2 +
    tests/in_process.py:8:the two. The train's test files (`tests/test_close_lock.py`, `test_train.py`, `test_train_gate.py`,
    tests/in_process.py:10:the landing's (`test_land.py`, `test_land_question.py`, `test_land_checks.py` and
    tests/in_process.py:50:        "test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff",
    tests/in_process.py:53:        "test_land.py::test_in_process_sdlc_answers_as_the_script_does",
    tests/round_gate.py:44:            "test_train",
    tests/round_gate.py:54:        for name in ("test_land", "test_land_question", "test_land_checks", "test_land_base")
    tests/round_gate.py:76:    "scripts/retro.py": "test_retro.py's trigger; test_land.py only empties a cache of it",
    tests/test_records_ledger.py:9:test files (`test_land*.py`, `test_train*.py`); the hand gate's in `test_hand_gate.py`.
    tests/test_round_gate.py:40:        "tests/test_train.py",
    tests/test_round_gate.py:48:        "tests/test_land.py",
    tests/test_round_gate.py:86:        _item("tests/test_train.py", "tmp_path", "capsys"),
    tests/test_round_gate.py:87:        _item("tests/test_train.py", "capsys"),
    tests/test_round_gate.py:90:        _item("tests/test_land.py", "tmp_path"),
    tests/test_round_gate.py:94:        "tests/test_train.py",
    tests/test_round_gate.py:95:        "tests/test_train.py",
    tests/test_round_gate.py:97:        "tests/test_land.py",
    tests/test_round_gate.py:617:    assert "plugins/factory/scripts/landing.py" in loads(ROOT / "tests/test_train.py")
    tests/test_round_gate.py:618:    assert "tests/train_driver.py" in loads(ROOT / "tests/test_land.py")

### Call 104

Command:
    sleep 1; tail -2 /tmp/691/land_run.log
Exit: 0
Output:
    ........................................................................ [ 54%]
    ................................................................

### Call 105

Command:
    git diff scripts/ pyproject.toml .sdlc/config.toml docs/ tests/factory_helpers.py tests/test_patch_round.py | head -120
Exit: 0
Stages: 0 0
Output:
    +import train_helpers as trains
     from factory_helpers import (
         NAME,
         RECONSIDERED,
    @@ -25,6 +25,7 @@ from factory_helpers import (
         _on_main,
         _run,
         factory,
    +    needs_uv,
     )

     # A patch round is the person's (R10): this suite may run inside a builder's own session.
    @@ -1082,7 +1083,7 @@ def test_fixed_lines_read_in_several_shapes(line, want) -> None:
         assert factory.patch_round.fixed_lines(f"Fixed.\n{line}\n") == want


    -@trains.needs_uv
    +@needs_uv
     def test_a_second_train_round_asks_the_marshal_first(tmp_path, capsys, monkeypatch) -> None:
         """596 R8 (a): a change whose train round kept a line asks the marshal (`round`) before each

### Call 106

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert old in s, (p, old); s=s.replace(old,new,1); open(p,'w',newline="\n").write(s)
    rep('tests/round_gate.py', """# Each file whose `tmp_path` tests a round leaves out, and the paths that bring them back: the
    # file itself and the code its slow tests cover.""", """# Each file whose `tmp_path` tests a round leaves out, and the paths that bring them back: the
    # file itself, the helper module its family shares, and the code its slow tests cover.""")
    rep('docs/CONTRIBUTING.md', """(`SDLC_CHANGED`) hold one of its triggers, the file itself and the code its slow tests cover:""",
    """(`SDLC_CHANGED`) hold one of its triggers, the file itself, its family's helper module
    (`tests/train_helpers.py`, `tests/land_helpers.py`) and the code its slow tests cover:""")
    EOF
    sed -n 145,160p docs/CONTRIBUTING.md
Exit: 0
Output:
    A factory build round in this repo gates on `./check.sh --round --remote`, its `[commands]
    round_remote`, which runs `./check.sh --round` off this machine (565, *The round gate off this
    machine* below), and, when that couldn't run, on `./check.sh --round` here, its `[commands]
    round_check` (567). `./check.sh --round` (445) is the same steps, with pytest told `--round`, under
    which `tests/conftest.py` leaves out the
    `tmp_path` tests of the train's and the landing's test files and `tests/test_retro.py`. They
    build scratch repos and run real trains and retrospectives, about 800 tests and 160 s of a 400 s
    gate, for code most rounds never touch. A file's tests come back when the round's changed paths
    (`SDLC_CHANGED`) hold one of its triggers, the file itself, its family's helper module
    (`tests/train_helpers.py`, `tests/land_helpers.py`) and the code its slow tests cover:
    `TRIGGERS` in `tests/round_gate.py`, the one list. With no `SDLC_CHANGED` nothing is left out, and
    `./check.sh` run plainly (CI, ship, the hand gate, `factory.py check`, which first tries the remote
    round gate, and the landing's gate when its remote couldn't run) leaves nothing out, so a fault
    only those tests find is found at the landing, never missed. This repo sets no `[commands]
    land_rest`, so no landing stands on a round's gate. A direct landing runs the whole suite,
    `./check.sh --remote`, its `[commands] land_remote` (572), off this machine, and `./check.sh` here

### Call 107

Command:
    for i in $(seq 120); do grep -qE "passed|failed|error" /tmp/691/land_run.log && break; sleep 10; done; tail -3 /tmp/691/land_run.log
Exit: 0
Output:
    ........................................................................ [ 96%]
    ....................                                                     [100%]
    524 passed in 319.34s (0:05:19)

### Call 108

Command:
    uv run --group dev python /tmp/691/proof.py 2>&1 | tail -22 && uv run --group dev ruff check -q . && uv run --group dev ruff format --check -q . && echo RUFF-CLEAN
Exit: 0
Output:
    test_land.py 307 tests and 138 other statements each in place; new: []
    test_land.py defined more than once: none
    collected: 1048 before, 1058 after
    gone: none
    added: ['test_an_assumed_default_names_each_line_it_replaced'] and more copies of: ['test_this_files_steps_run_in_process']
    plugins/factory/scripts/landing.py: 1048 kept before, 1058 after, 0 lost
    plugins/factory/scripts/train.py: 1048 kept before, 1058 after, 0 lost
    scripts/closing.py: 246 kept before, 272 after, 0 lost
    scripts/register_file.py: 246 kept before, 255 after, 0 lost
    scripts/register_github.py: 246 kept before, 255 after, 0 lost
    scripts/retro.py: 246 kept before, 255 after, 0 lost
    tests/in_process.py: 1048 kept before, 1058 after, 0 lost
    tests/issue_history.py: 246 kept before, 255 after, 0 lost
    tests/test_land.py: each of its tests runs when its new file changes
    tests/test_retro.py: 246 kept before, 255 after, 0 lost
    tests/test_train.py: each of its tests runs when its new file changes
    tests/train_driver.py: 1048 kept before, 1058 after, 0 lost
    scripts/closing.py now runs 17 of the lock's tmp_path tests
    PROOF PASSES
    RUFF-CLEAN

### Call 109

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 691 > /tmp/691/check.log 2>&1; echo "exit $?"; tail -30 /tmp/691/check.log
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 110

Command:
    grep -nE "passed|failed|remote|Remote|ran on|From:|green|red" /tmp/691/check.log | head -20; head -15 /tmp/691/check.log
Exit: 0
Output:
    8:Remote gate passed: run 52798155028
    41:Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    58:✔ Validation passed
    90:Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    103:✔ Validation passed
    691-landing-tests-split-by-subject: weighed check 662.7s here, round_remote 58.7s overhead, so remote
    691-landing-tests-split-by-subject: waiting for cores (2.0 of 18 reserved, load 33.3; this step needs 0.0)
    ........                                                                 [100%]
    8 passed, 783 deselected in 2.29s
    Pushed the scratch commit to the gate mirror (20261230T170327Z-06386ef4)
    Remote gate run 52798155028 dispatched
    SDLC-REMOTE-CHECK: 532.0
    Remote gate passed: run 52798155028
    Validating marketplace manifest: <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/.claude-plugin/marketplace.json

    Provides:

      ❯ hooks: SessionStart startup command "uv run --quiet --script \"${CLAUDE_PLUGIN_ROOT}\"/scripts/sdlc.py update --hook"
      ❯ skills: sdlc:bug
      ❯ skills: sdlc:close

