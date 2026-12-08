# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 454ed387-70b4-4df6-9c5f-1b3b55e69439
Task: review

### Call 1

Command:
    ls -R .sdlc/work/323-checks-rerun-docs && git log --oneline -8 && git status --short
Exit: 0
Output:
    costs.jsonl
    held.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    8caafd01 Close 315-encoding-on-windows
    9fdcb8b0 Text read on Windows names its encoding, in the tests' helpers and factory_records.py's readers
    845dd160 Close 324-test-gaps-gate-popen
    0404297f Pin `gate --land`'s refusal of an unvouched record, and scan `Popen` calls for Windows
    c098e006 Close 321-fast-round-gate
    7a7fcc71 A build round's gate runs only what the round's diff can affect
    fd74631f Close 316-accept-stops-counted-right
    e7ff3ab0 Only a landing's accept that stopped the person counts as a stop, and a rerun after a refused commit runs unpassed checks
     M .sdlc/setup.json
     M docs/FEATURES.md
     M guide/process.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/land/SKILL.md
    ?? .sdlc/work/323-checks-rerun-docs/

### Call 2

Command:
    git diff
Exit: 0
Output:
    +    caller); and `[commands] build` the same way for `gate --land --build`, once at a landing
    +    train's tip, and `[commands] round_check` for a build round's `gate` (321). The host's other
    +    commands are `open-seed`'s worktree setup, `_run_setup()`, and `shots()`'s `[ui] serve` and
    +    `[ui] shoot`. A check's environment is `child_env(jobs)`, with `extra` over it: a round check's
    +    `ROUND_ENV`, given by `gate` alone. Raises what `subprocess.run` raises."""
         if capture:
             return subprocess.run(
                 _sh(command), cwd=root, capture_output=True, encoding="utf-8", errors="replace",
    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index 09180cf0..cf9aab6d 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -143,7 +143,7 @@ Only when the batch isn't clear. Ask `land-check`'s `question` literally, as pri
     your own. Its fullest form, each clause there only when some change in the batch has what it
     names:

    -> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when ev
    +> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when ev

     `<moves>` is `config`'s `land.moves`.

### Call 3

Command:
    grep -n "def land_question" -A110 plugins/factory/scripts/landing.py; grep -n "def land_question\|def _land_readiness\|def land_round\|def cmd_accept\|def _train_accept\|\"accept\"\|'accept'\|def accepted\|def prechecked" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:227:    "agent", "sdlc-path", "land-check", "land", "resolve", "train", "land-verdicts", "accept",
    plugins/factory/scripts/factory.py:8586:def cmd_accept(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:8612:    "accept",
    plugins/factory/scripts/factory.py:8627:    code, found, said = _sdlc(["accept", folder.name], root)
    plugins/factory/scripts/factory.py:8767:def land_round(folder: Path) -> int:
    plugins/factory/scripts/landing.py:962:def land_question(
    plugins/factory/scripts/landing.py:1391:    out = {"clear": False, "step": "accept", "why": "", "sha": sha, "approved": approved,
    plugins/factory/scripts/landing.py:1681:def _land_readiness(root: Path, folder: Path, by: str) -> dict:
    plugins/factory/scripts/landing.py:1730:        out["before"].append("accept")
    plugins/factory/scripts/landing.py:1768:        if "accept" in ready_["before"]:
    plugins/factory/scripts/landing.py:1808:        if "accept" in ready_["before"]:
    plugins/factory/scripts/landing.py:2987:        if verdict["next"] == "accept":
    plugins/factory/scripts/landing.py:3305:    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    plugins/factory/scripts/landing.py:3321:    "accept": (("accept", "{change}"),),
    plugins/factory/scripts/landing.py:3344:RUN_STOPS = ("accept", "stop", "reask")
    plugins/factory/scripts/landing.py:3468:    if nxt == "accept":
    plugins/factory/scripts/landing.py:3567:    if result["code"] and result["argv"][0] not in ("gate", "accept"):
    plugins/factory/scripts/landing.py:3654:                failed = result["code"] and result["argv"][0] not in ("gate", "accept")
    plugins/factory/scripts/landing.py:4179:           "resolved": resolved, "fixed": fixed, "gate": gate, "accept": accept,
    plugins/factory/scripts/landing.py:4199:        out["next"] = "accept"

### Call 4

Command:
    sed -n 1681,1740p plugins/factory/scripts/landing.py; echo ----; sed -n 4100,4215p plugins/factory/scripts/landing.py; echo ----; sed -n 2960,3000p plugins/factory/scripts/landing.py; echo ----; sed -n 8767,8800p plugins/factory/scripts/factory.py; grep -n "_sh(\|def _run_setup\|def shots\|def _shoot\|def _serve" plugins/factory/scripts/*.py
Exit: 0
Output:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(f"{s}\n" for s in [*seen, tip]), encoding="utf-8", newline="\n")
        return None


    def _moved(folder: Path) -> dict:
        moves = len((folder / LAND_MOVES).read_text(encoding="utf-8").splitlines())
        return {"change": folder.name, "state": "moved", "moves": moves}


    def read_train(root: Path) -> dict | None:
    plugins/factory/scripts/factory.py:618:def _sh(command: str) -> list[str]:
    plugins/factory/scripts/factory.py:5675:            _sh(command), cwd=root, capture_output=True, encoding="utf-8", errors="replace",
    plugins/factory/scripts/factory.py:5680:        _sh(command), cwd=root, stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
    plugins/factory/scripts/factory.py:9857:def _run_setup(main: Path, command: str, tree: Path) -> dict:
    plugins/factory/scripts/factory.py:9866:            _sh(filled), cwd=main, capture_output=True, encoding="utf-8", errors="replace",
    plugins/factory/scripts/factory.py:10194:def _serve(
    plugins/factory/scripts/factory.py:10228:                _sh(record["serve"]), cwd=root, stdin=subprocess.DEVNULL, stdout=sink,
    plugins/factory/scripts/factory.py:10248:def shots(root: Path, folder: Path, label: str, ui: dict, role: str) -> tuple[list[Path], dict]:
    plugins/factory/scripts/factory.py:10281:                        _sh(command), cwd=root, capture_output=True, encoding="utf-8",

### Call 5

Command:
    S=$(mktemp -d) && echo $S && grep -n "importlib\|spec_from_file" tests/test_land.py | head; grep -n "^def test.*\(land_question\|stacked\|checks\|accept\|precheck\)" tests/test_land*.py tests/test_train*.py | head -60
Exit: 0
Output:
    tests/test_land.py:2192:def test_an_auto_landing_with_passed_checks_commits_on_rerun(tmp_path, capsys) -> None:
    tests/test_land.py:2213:def test_a_fail_after_a_refused_commit_leaves_the_checks_unpassed(tmp_path, capsys) -> None:
    tests/test_land.py:2233:def test_an_edit_after_a_refused_commit_leaves_the_checks_unpassed(tmp_path, capsys) -> None:
    tests/test_land.py:2256:def test_a_persons_rerun_after_a_refused_commit_asks_for_accept(tmp_path, capsys) -> None:
    tests/test_land.py:2322:def test_a_failed_held_or_stale_precheck_lands_as_today(tmp_path, capsys, how) -> None:
    tests/test_land.py:2353:def test_accept_vouches_for_its_record_and_refuses_one_it_didnt_write(tmp_path, capsys) -> None:
    tests/test_land.py:2378:def test_a_record_forged_while_accept_ran_is_never_appended_to(tmp_path, capsys) -> None:
    tests/test_land.py:2579:def test_accept_and_cases_record_their_landing_step(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land.py:2610:def test_land_refuses_a_change_whose_checks_or_cases_havent_run(
    tests/test_land.py:3096:def test_land_question_names_the_nits() -> None:
    tests/test_land.py:3189:def test_a_rebased_change_runs_its_checks_again_before_its_review(tmp_path, capsys) -> None:
    tests/test_land.py:3245:def test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone(
    tests/test_train.py:424:def test_the_question_says_the_batch_is_stacked_and_gated_once() -> None:
    tests/test_train.py:893:def test_failing_acceptance_checks_as_stacked_eject_only_that_change(tmp_path, capsys) -> None:
    tests/test_train.py:3452:def test_begin_records_each_changes_approved_checks(tmp_path, capsys) -> None:
    tests/test_train.py:3473:def test_unchanged_checks_run_as_stacked_without_a_stop(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3507:def test_checks_failing_as_stacked_pause_as_a_review_ejection(tmp_path, capsys, monkeypatch):
    tests/test_train.py:3626:def test_the_loop_rechecks_before_it_runs_accept(tmp_path, capsys) -> None:
    tests/test_train.py:3656:def test_changed_read_only_checks_go_to_the_approver(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3690:def test_land_checks_refuses_outside_a_changed_train_change(tmp_path, capsys, monkeypatch):

### Call 6

Command:
    S=<tmp>/tmp.2AQuBVBdR4; cat > $S/q.py <<'EOF'
    import difflib, importlib.util, pathlib, sys

    root = pathlib.Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("factory", root / "plugins/factory/scripts/factory.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = mod
    spec.loader.exec_module(mod)
    c = {
        "change": "<NNN-slug, NNN-slug>",
        "cases": {"cap_usd": 1, "failed": 1, "inconclusive": 1, "skipped": 1},
        "checks": [{"passed": False}],
        "person": [1],
        "build": True,
        "undone": [{"bug": 1}],
        "assumed": [1],
        "nits": [1],
        "recover": "x",
    }
    q = mod.landing.land_question([c], "<base>", None)
    skill = (root / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
    s = next(l for l in skill.splitlines() if l.startswith("> `Land "))[3:-1]
    a, b = q.split(), s.split()
    for op in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op[0] != "equal":
            print(op[0], "script:", " ".join(a[op[1]:op[2]]), "| skill:", " ".join(b[op[3]:op[4]]))
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 7

Command:
    uv run --group dev python <tmp>/tmp.2AQuBVBdR4/q.py "$PWD"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    replace script: 1 change | skill: <n> changes
    insert script:  | skill: stacked (or passed as shown, and run again as
    insert script:  | skill: when every change with checks has them passed),
    replace script: $1), | skill: $<total>),
    replace script: 3 | skill: <moves>

### Call 8

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/323-checks-rerun-docs/guide/review.md"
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
    uv run --group dev pytest -q -p no:cacheprovider tests/test_feature_map.py tests/test_defaults.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 51%]
    ...................................................................      [100%]
    139 passed in 69.53s (0:01:09)

### Call 10

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_land_question_says_checks_passed tests/test_land.py::test_a_rebased_change_runs_its_checks_again_before_its_review tests/test_train.py::test_unchanged_checks_run_as_stacked_without_a_stop
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 38.43s

