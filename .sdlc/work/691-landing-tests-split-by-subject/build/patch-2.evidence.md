# Evidence: build/patch-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bbba4937-a15a-471b-924f-89f8c712f019
Task: patch

### Call 1

Command:
    grep -nE "FAILED|ERROR|Error|failed|passed" .sdlc/work/691-landing-tests-split-by-subject/build/land-1.gate.md | head -30; wc -l .sdlc/work/691-landing-tests-split-by-subject/build/land-1.gate.md
Exit: 0
Output:
    35:    E           AssertionError: {'change': '002-bb', 'round': 1, 'next': 'review', 'why': None, ...}
    41:    tests/test_train_gate.py:768: AssertionError
    43:    FAILED tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive] - AssertionError: {'change': '002-bb', 'round': 1, 'next': 'review', 'why': None, ...}
    48:    1 failed, 3967 passed, 88 skipped in 714.50s (0:11:54)
    63:    remote-gate-time 0.310 tests/test_failed_gate.py
    96:    FAILED tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive] - AssertionError: {'change': '002-bb', 'round': 1, 'next': 'review', 'why': None, ...}
          97 .sdlc/work/691-landing-tests-split-by-subject/build/land-1.gate.md

### Call 2

Command:
    sed -n 1,60p .sdlc/work/691-landing-tests-split-by-subject/build/land-1.gate.md
Exit: 0
Output:
        tests/test_train_gate.py:768: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive] - AssertionError: {'change': '002-bb', 'round': 1, 'next': 'review', 'why': None, ...}
        assert ('review' == 'done'

          - done
          + review)
        1 failed, 3967 passed, 88 skipped in 714.50s (0:11:54)
        remote-gate-time 8.775 tests/test_acceptance.py
        remote-gate-time 4.570 tests/test_base_ci.py
        remote-gate-time 89.070 tests/test_board.py
        remote-gate-time 5.919 tests/test_cleanup.py
        remote-gate-time 13.784 tests/test_close_lock.py
        remote-gate-time 3.267 tests/test_config_resolution.py
        remote-gate-time 1.664 tests/test_defaults.py
        remote-gate-time 0.055 tests/test_evidence.py
        remote-gate-time 13.127 tests/test_factory_depth.py
        remote-gate-time 1.462 tests/test_factory_edits.py
        remote-gate-time 1.305 tests/test_factory_eval.py
        remote-gate-time 14.459 tests/test_factory_park.py

### Call 3

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q "tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full" 2>&1 | grep -E "^E  |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'change': '002-bb', 'round': 1, 'next': 'review', 'why': None, ...}
    E           assert ('review' == 'done'
    E
    E             - done
    E             + review)
    1 failed, 3 passed in 14.71s

### Call 4

Command:
    sed -n 720,770p tests/test_train_gate.py; env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q "tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full[sensitive]" -vv 2>&1 | grep -E "^E   " | head -5 | cut -c1-1500
Exit: 0
Stages: 1 0 0 0
Output:
            (tree / fixed).write_text(text, encoding="utf-8", newline="\n")
            report = factory.patch_path(_folder(tree), 1, "report")
            report.write_text("Patched.\n\n## Evidence\n\n$ true\n", encoding="utf-8")
            code, out = _run(capsys, factory.cmd_gate, tree, num, False, False, True)
            assert code == 0, out
            code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)
            if out["next"] == "review":  # due on a sensitive path: every reviewer passes
                where = factory.patch_path(_folder(tree), 1, "reviews")
                where.mkdir(parents=True, exist_ok=True)
                for role in out["missing"]:
                    (where / f"{role}.md").write_text(verdict(factory, role), encoding="utf-8")
                code, out = _run(capsys, factory.patch_round.cmd_patch_verdicts, tree, num, True)
            assert out["next"] == "done" and out["recorded"], out
        finally:
            factory.evidence.evidence_problems = real
    E           AssertionError: {'change': '002-bb', 'round': 1, 'next': 'review', 'why': None, ...}
    E           assert ('review' == 'done'
    E
    E             - done
    E             + review)

### Call 5

Command:
    cd /tmp/691/base && env -u SDLC_FACTORY_AGENT_SESSION <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject/.venv/bin/python -m pytest -q -p no:cacheprovider "tests/test_train.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full" 2>&1 | tail -2; cd <path-to-clone>/.claude/worktrees/691-landing-tests-split-by-subject && git log --oneline -5 && git status --short | head
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed in 13.92s
    33207b26 The train's and the landing's tests are in files by subject, each under 2,600 lines
    f8bda9bc An entry a change holds is filed once, under a free id, however the change lands
    9698041e Close 695-a-feature-change-leaves-agents-md-alone
    09eec382 A feature change doesn't have to edit AGENTS.md
    2286602c Close 733-a-landing-trusts-only-what-a-patch-round-did
     M .sdlc/work/691-landing-tests-split-by-subject/runs/costs.jsonl
     M .sdlc/work/691-landing-tests-split-by-subject/runs/land-step.md
     M .sdlc/work/691-landing-tests-split-by-subject/runs/land-times.jsonl
     M .sdlc/work/691-landing-tests-split-by-subject/runs/machine-use.jsonl
     M .sdlc/work/691-landing-tests-split-by-subject/runs/marshal.sessions
     M .sdlc/work/691-landing-tests-split-by-subject/runs/session-start.jsonl
    ?? .sdlc/work/691-landing-tests-split-by-subject/build/land-1.gate.md
    ?? .sdlc/work/691-landing-tests-split-by-subject/build/patch-2.ask.md
    ?? .sdlc/work/691-landing-tests-split-by-subject/runs/marshal-2.checked.md
    ?? .sdlc/work/691-landing-tests-split-by-subject/runs/marshal-2.md

### Call 6

Command:
    grep -n "def cmd_patch_verdicts" -A60 plugins/factory/scripts/patch_round.py | grep -n "missing\|vouch\|review" | head -30
Exit: 0
Stages: 0 0 0
Output:
    24:999-    (`patch-fix`, added to its report), a reviewer of the run's full depth reading the round's diff
    25:1000-    against its `BASE-TREE` (`patch-review`), and one mend of a reply (`patch-mend`)."""
    29:1004-    # A train round's reviewer runs beside its gate while its reply for the build is missing,
    31:1006-    beside = task == "patch-review" and v["train"] and v["next"] in ("check", "fix")
    34:1009-    if task == "patch-review" and role not in v["missing"]:
    35:1010-        return f"patch-verdicts names no review by {role}: {', '.join(v['missing'])}"
    43:1018-    where = factory.patch_path(folder, k, "reviews")

### Call 7

Command:
    grep -n '"missing"' plugins/factory/scripts/patch_round.py | head; grep -rn "patch_path(_folder(tree), 1, \"reviews\")\|_patched(" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    468:                 "problems": [], "missing": [], "mend": [], "review": None,
    539:            return {**out, "next": "review", "missing": missing}
    1009:    if task == "patch-review" and role not in v["missing"]:
    tests/test_board.py:126:    _patched(root, three)  # its answer built (456)
    tests/test_board.py:1696:    _patched(root, folder)
    tests/test_board.py:1705:def _patched(root: Path, folder: Path, k: int = 1, report: str = BUILT_ALL) -> None:
    tests/test_board.py:6953:    _patched(repo, folder)
    tests/test_board.py:8136:    _patched(repo, folder, report="Patched.\n- BUILT: D1: paged at 100\n")
    tests/test_land.py:1656:def test_auto_never_lands_a_change_being_patched(tmp_path, capsys) -> None:
    tests/test_stage_lifecycle.py:627:def _patched(fn: Callable) -> Callable:
    tests/test_stage_lifecycle.py:713:    "sdlc.patching_step": (_patched(sdlc.patching_step), PATCHED),
    tests/test_stage_lifecycle.py:743:    "board._patching": (_patched(board._patching), PATCHED),
    tests/test_train_gate.py:741:def _patched(tree: Path, capsys, fixed: str, text: str = "said more\n") -> None:

### Call 8

Command:
    sed -n 505,545p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
        hit = sensitive_hit(root, paths)
        if none := no_review_why(ask, paths, bool(hit)):
            out["review"] = {"due": False, "why": none, "roles": []}
            return {**out, "next": "done"}
        due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now), hit)
        raised = raised_roles(ask, factory.read_ledger(folder)) or list(cfg["reviewers"])
        roles = with_security(raised, cfg["reviewers"], bool(hit)) if due else []
        out["review"] = {"due": due, "why": why, "roles": roles}
        if due:
            where = factory.patch_path(folder, k, "reviews")
            # A reply counts only for the build it read, as in a train's round (733).
            missing = [r for r in roles if not _reply_current(root, folder, where, r, built)]
            if missing:
                return {**out, "next": "review", "missing": missing}
            unread, problems = [], []
            for role in roles:
                reply = where / f"{role}.md"
                said = []
                if factory.verdict_unread(reply):
                    said = [f"{reply.relative_to(folder).as_posix()}: no verdict reads"]

### Call 9

Command:
    grep -n "def _reply_current" -A22 plugins/factory/scripts/patch_round.py; grep -rn "733" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    662-    except (OSError, UnicodeDecodeError):
    663-        return False
    664-    lines = mark.read_text(encoding="utf-8").splitlines()
    665-    return lines == [built, factory._record_digest(said)]
    666-
    667-
    668-def review_build(root: Path, folder: Path) -> tuple[int, str] | None:
    669-    """The running patch round and the build its reviewer reads as its session starts (581 R6),
    670-    `patch_build_id()`, a person's round as a train's (733); None with none running."""
    671-    state = factory.patch_state(root, folder)
    672-    if not state or state["state"] != "running":
    673-        return None
    674-    ask = factory.patch_asks(root, folder).get(state["round"])
    tests/test_patch_lifecycle.py:94:    before the train opens the next (581 R9): its record vouched and in `HEAD` (733)."""
    tests/test_land.py:1976:    `end`, its records as `_record_patch_end()` leaves them (733)."""
    tests/test_land.py:1995:    """733: an untracked file there as a patch round opened, which neither the build nor an
    tests/test_land.py:2017:    """733: a file an earlier patch round wrote, done or stopped, is still the rounds' own though
    tests/test_land.py:2035:    """733: a put-back change's done patch round whose amend git refuses, by a refusing hook or
    tests/test_patch_round.py:468:    """733: in a person's patch round each reviewer's reply counts for the build it read, as a
    tests/test_patch_round.py:492:    `cmd_agent` writes and records a reply (`record_review_build()`, 733)."""

### Call 10

Command:
    sed -n 460,520p tests/test_patch_round.py; grep -n "def record_review_build" -A15 plugins/factory/scripts/*.py | head -25
Exit: 0
Stages: 0 0
Output:
        code, out = _start(root, capsys)
        assert out["patch"]["kept"] == ["patch-1: code: a.py:1: say more"], out["patch"]
        assert out["patch"]["round"] == 2
        assert _patch(root, capsys)[0] == 0
    plugins/factory/scripts/patch_round.py:681:def record_review_build(root: Path, folder: Path, reply: Path, read: tuple[int, str]) -> str | None:
    plugins/factory/scripts/patch_round.py-682-    """A patch round's `reply` (a reviewer's `<role>.md`, a mend of it, or a train round's arbiter's
    plugins/factory/scripts/patch_round.py-683-    `verified.md`), just written by `cmd_agent`: the build its session read as it started
    plugins/factory/scripts/patch_round.py-684-    (`review_build()`, 581 R6) and the reply's hash as written, in `<name>.build` beside it,
    plugins/factory/scripts/patch_round.py-685-    vouched before it is written, so the reply counts only for that build and only as the script
    plugins/factory/scripts/patch_round.py-686-    wrote it (`_reply_current()`). Why it couldn't, or None."""
    plugins/factory/scripts/patch_round.py-687-    _, built = read
    plugins/factory/scripts/patch_round.py-688-    path = reply.with_suffix(".build")
    plugins/factory/scripts/patch_round.py-689-    try:
    plugins/factory/scripts/patch_round.py-690-        said = reply.read_text(encoding="utf-8")
    plugins/factory/scripts/patch_round.py-691-    except (OSError, UnicodeDecodeError) as e:
    plugins/factory/scripts/patch_round.py-692-        return f"couldn't read {reply.relative_to(folder).as_posix()}: {e}"
    plugins/factory/scripts/patch_round.py-693-    text = f"{built}\n{factory._record_digest(said)}\n"
    plugins/factory/scripts/patch_round.py-694-    try:
    plugins/factory/scripts/patch_round.py-695-        factory._vouch(root, folder, path, text)
    plugins/factory/scripts/patch_round.py-696-    except OSError as e:

### Call 11

Command:
    uv run --group dev ruff format -q tests/test_train_gate.py && uv run --group dev ruff check -q tests/test_train_gate.py && env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q "tests/test_train_gate.py::test_a_fix_the_green_build_cant_cover_runs_it_in_full" 2>&1 | tail -1; grep -n "_patched(" tests/test_train*.py | head; wc -l tests/test_train_gate.py
Exit: 0
Output:
    4 passed in 14.86s
    tests/test_train_gate.py:741:def _patched(tree: Path, capsys, fixed: str, text: str = "said more\n") -> None:
    tests/test_train_gate.py:807:    _patched(bb, capsys, fixed)
    tests/test_train_gate.py:841:    _patched(bb, capsys, "bb.txt")
        2103 tests/test_train_gate.py
    [This command modified 1 file you've previously read: tests/test_train_gate.py. Call Read before editing.]

### Call 12

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 691 > /tmp/691/check2.log 2>&1; echo "exit $?"; grep -nE "passed|failed|FAILED|Remote gate" /tmp/691/check2.log | head
Exit: 0
Stages: 0 0
Output:
    exit 0
    3:8 passed, 783 deselected in 1.53s
    5:Remote gate run 52808108763 dispatched
    7:Remote gate passed: run 52808108763
    57:✔ Validation passed
    102:✔ Validation passed

