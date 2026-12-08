# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9789159d-02d6-43ea-83b7-0fb4539399d2
Task: review

### Call 1

Command:
    ls -R .sdlc/work/323-checks-rerun-docs && git status --short && git log --oneline -5
Exit: 0
Output:
    .sdlc/work/323-checks-rerun-docs/runs:
    builder.sessions
    costs.jsonl
    held.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
     M .sdlc/setup.json
     M docs/FEATURES.md
     M guide/process.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/land/SKILL.md
    ?? .sdlc/work/323-checks-rerun-docs/
    8caafd01 Close 315-encoding-on-windows
    9fdcb8b0 Text read on Windows names its encoding, in the tests' helpers and factory_records.py's readers
    845dd160 Close 324-test-gaps-gate-popen
    0404297f Pin `gate --land`'s refusal of an unvouched record, and scan `Popen` calls for Windows
    c098e006 Close 321-fast-round-gate

### Call 2

Command:
    git diff
Exit: 0
Output:
    +    caller); and `[commands] build` the same way for `gate --land --build`, once at a landing
    +    train's tip, and `[commands] round_check` for a build round's `gate` (321). The host's other
    +    commands are `open-seed`'s worktree setup, `_run_setup()`, and `shots()`'s `[ui] serve` and
    +    `[ui] shoot`. Its environment is `child_env(jobs)`, with `extra` over it: a round check's
    +    `ROUND_ENV`, given by `gate` alone. Raises what `subprocess.run` raises."""
         if capture:
             return subprocess.run(
                 _sh(command), cwd=root, capture_output=True, encoding="utf-8", errors="replace",
    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index 09180cf0..1a72b827 100644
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
    grep -n "def land_question" -A110 plugins/factory/scripts/landing.py; grep -n "_run_check\|def shots\|def _run_setup\|runs a host\|host's command\|_sh(" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:14:included, the one place the factory runs `claude`), `gate` and `check` (`_run_check()`, the one
    plugins/factory/scripts/landing.py:15:function that runs a host's check and build; the host's other commands are `open-seed`'s worktree
    plugins/factory/scripts/landing.py:32:command. Of those, two run a host's command: `accept` (a change's own checks, as stacked, only
    plugins/factory/scripts/landing.py:3401:    # autopilot`; the host's commands those children run never see either (216 R2).
    plugins/factory/scripts/factory.py:618:def _sh(command: str) -> list[str]:
    plugins/factory/scripts/factory.py:620:    on every platform, as `sdlc.py` runs a host's commands: `/bin/sh`, and on Windows the `sh` on
    plugins/factory/scripts/factory.py:627:        raise OSError("no sh on PATH: install Git for Windows, whose sh runs a host's commands")
    plugins/factory/scripts/factory.py:5654:    `_run_check()` sets, for a round check (321 R5)."""
    plugins/factory/scripts/factory.py:5662:def _run_check(
    plugins/factory/scripts/factory.py:5666:    `jobs` in `SDLC_CPUS`: the one function that runs a host's check and build, for `gate`
    plugins/factory/scripts/factory.py:5675:            _sh(command), cwd=root, capture_output=True, encoding="utf-8", errors="replace",
    plugins/factory/scripts/factory.py:5680:        _sh(command), cwd=root, stdin=subprocess.DEVNULL, timeout=GATE_TIMEOUT,
    plugins/factory/scripts/factory.py:5751:                done = _run_check(root, command, catch, cfg["gate_jobs"])
    plugins/factory/scripts/factory.py:5842:                done = _run_check(root, command, True, cfg["gate_jobs"], extra)
    plugins/factory/scripts/factory.py:9857:def _run_setup(main: Path, command: str, tree: Path) -> dict:
    plugins/factory/scripts/factory.py:9860:    command, after build's yes alone, kept apart from `_run_check()`, whose slots, CPU share and
    plugins/factory/scripts/factory.py:9866:            _sh(filled), cwd=main, capture_output=True, encoding="utf-8", errors="replace",
    plugins/factory/scripts/factory.py:10228:                _sh(record["serve"]), cwd=root, stdin=subprocess.DEVNULL, stdout=sink,
    plugins/factory/scripts/factory.py:10248:def shots(root: Path, folder: Path, label: str, ui: dict, role: str) -> tuple[list[Path], dict]:
    plugins/factory/scripts/factory.py:10281:                        _sh(command), cwd=root, capture_output=True, encoding="utf-8",

### Call 4

Command:
    grep -n "accept" plugins/factory/skills/land/SKILL.md; grep -n "def cmd_accept\|def cmd_precheck\|def accepted\|\"accept\"\|def _run_loop\|def checks_clearance\|def cmd_land(\|def acceptance_passed\|passed_for\|def prechecked" plugins/factory/scripts/landing.py
Exit: 0
Output:
    357:  a `commit` whose `before` names `accept` or `cases`: run `factory.py accept <NNN>` (or `cases
    373:excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
    388:  `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of
    1378:def checks_clearance(tree: Path, folder: Path, mine: dict) -> dict:
    1391:    out = {"clear": False, "step": "accept", "why": "", "sha": sha, "approved": approved,
    1436:def cmd_precheck(root: Path, ident: str) -> int:
    1730:        out["before"].append("accept")
    1736:def cmd_land(root: Path, ident: str, by: str) -> int:
    1768:        if "accept" in ready_["before"]:
    1808:        if "accept" in ready_["before"]:
    2987:        if verdict["next"] == "accept":
    3305:    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    3321:    "accept": (("accept", "{change}"),),
    3344:RUN_STOPS = ("accept", "stop", "reask")
    3468:    if nxt == "accept":
    3567:    if result["code"] and result["argv"][0] not in ("gate", "accept"):
    3593:def _run_loop(main: Path) -> int:
    3654:                failed = result["code"] and result["argv"][0] not in ("gate", "accept")
    4179:           "resolved": resolved, "fixed": fixed, "gate": gate, "accept": accept,
    4199:        out["next"] = "accept"

### Call 5

Command:
    sed -n 1370,1480p plugins/factory/scripts/landing.py; sed -n 1700,1830p plugins/factory/scripts/landing.py; sed -n 2970,3000p plugins/factory/scripts/landing.py; sed -n 4140,4205p plugins/factory/scripts/landing.py
Exit: 0
Output:
            out["next"], out["reask"] = "reask", spent
        elif replied:
            num = folder.name.split("-", 1)[0]
            out["next"] = "stop"
            problems.append(
                f"the reply still won't read after its mend and a fresh session in landing round {n}: "
                f"ship it by hand with /sdlc:ship {num}"
            )
        elif problems:
            out["next"] = "stop"
        elif gate and gate["current"] is None:
            out["next"] = "gate"
        elif accept is None:
            out["next"] = "accept"
        elif missing:
            out["next"] = "review"
        elif asks and verified is None:
            out["next"] = "arbitrate"
        elif verified and verified["kept"]:
            num, kept = folder.name.split("-", 1)[0], len(verified["kept"])

### Call 6

Command:
    grep -n "land_round\b\|def land_round\|land_round_path\|\.restart\|def _train_gate\|def train_gate\|\"accept\"\|register_only\|accept_build" plugins/factory/scripts/landing.py | head -60; grep -n "def accept_build" -A25 plugins/factory/scripts/factory.py
Exit: 0
Output:
    8560-    folder, so a rerun matches the `PASS` it shipped on, and an edit since doesn't (308 R12)."""
    8561-    meta = frontmatter((folder / "intent.md").read_text(encoding="utf-8"))
    8562-    stage = meta.get("stage")
    8563-    uncommitted = stage == "shipped" and _commit_failed(root, folder)
    8564-    if stage not in ("build", "test") and not uncommitted:
    8565-        return landed_build(root)
    8566-    base = _base(root)
    8567-    digest = hashlib.sha256()
    8568-    for p, h in sorted((_tree_hashes(root, base) if base else {}).items()):
    8569-        digest.update(f"{h}  {p}\n".encode())
    8570-    checks = folder / "checks.md"
    8571-    digest.update(checks.read_bytes() if checks.is_file() else b"")
    8572-    return digest.hexdigest()[:16]
    8573-
    8574-
    8575-def _accept_by() -> str | None:
    8576-    """The `By:` line for an attempt `cmd_accept()` records: `TRAIN_BY` for a `train --run`
    8577-    child, `AUTOPILOT_BY` for an `autopilot --run` child (each told by its loop's marker,
    8578-    `loop_marker()`), else None, a person's run."""
    8579-    if loop_marker(landing.TRAIN_RUN_ENV):

### Call 7

Command:
    sed -n 3855,3920p plugins/factory/scripts/landing.py; sed -n 2935,2975p plugins/factory/scripts/landing.py; sed -n 3460,3480p plugins/factory/scripts/landing.py
Exit: 0
Output:
            roles = (reading.get("verdict") or {}).get("reask") or []
            asks = ", ".join(f"factory.py agent {num} --task land-reask --role {r}" for r in roles)
            return stop(
                f"{name}'s landing reply from {', '.join(roles)} still won't read after its mend: "
                "asking afresh is a fresh session of each, a paid run, behind your prompt",
                f"{asks}, then {RERUN}; or {RERUN} to leave {num} out",
            )
        if nxt == "accept":
            # Read again from `checks.md` as it is now, just before the run (R9): a file edited since
            # the reading is never run on the reading's word.
            said, now = reading.get("checks") or {}, _clearance_now(main, reading)
            if not (said.get("clear") and now["clear"]):
                why = now["why"] if said.get("clear") else said.get("why") or now["why"]
                return stop(
                    f"{why}: {name}'s acceptance checks run again on it as stacked, behind your prompt",
                    f"factory.py accept {num}, then {RERUN}",
                )
        if nxt == "commit" and reading.get("before"):
            firsts = reading["before"]
            return stop(

### Call 8

Command:
    grep -n "^def test.*precheck\|^def test.*never_moved\|^def test.*train_of_one\|^def test.*passed_before\|^def test.*prechecked\|^def test.*land_question\|^def test.*question" plugins/factory/tests/*.py tests/*.py 2>/dev/null | head -40
Exit: 0
Output:
    (eval):1: no matches found: plugins/factory/tests/*.py

### Call 9

Command:
    grep -rnE "^def test_.*(precheck|never_moved|train_of_one|passed_before|prechecked|stacked|land_question)" tests | head -40
Exit: 0
Output:
    tests/test_factory_depth.py:375:def test_build_question_names_the_precheck(tmp_path, capsys) -> None:
    tests/test_train.py:424:def test_the_question_says_the_batch_is_stacked_and_gated_once() -> None:
    tests/test_train.py:893:def test_failing_acceptance_checks_as_stacked_eject_only_that_change(tmp_path, capsys) -> None:
    tests/test_train.py:3473:def test_unchanged_checks_run_as_stacked_without_a_stop(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3507:def test_checks_failing_as_stacked_pause_as_a_review_ejection(tmp_path, capsys, monkeypatch):
    tests/test_train.py:3802:def test_a_train_of_one_runs_the_build_before_it_lands(tmp_path, capsys, monkeypatch) -> None:
    tests/test_train.py:3875:def test_a_train_of_one_is_gated_at_its_tip(tmp_path, capsys, moved) -> None:
    tests/test_train.py:3896:def test_a_train_of_one_whose_commit_fails_the_check_is_ejected(
    tests/test_train.py:3931:def test_a_green_train_of_one_records_its_tip_gate(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land.py:807:def test_the_land_question_names_register_moves() -> None:
    tests/test_land.py:1967:def test_precheck_runs_read_only_checks_and_marks_no_landing(tmp_path, capsys) -> None:
    tests/test_land.py:1990:def test_precheck_holds_a_check_off_the_list(tmp_path, capsys) -> None:
    tests/test_land.py:2012:def test_precheck_holds_every_check_not_just_the_first(tmp_path, capsys) -> None:
    tests/test_land.py:2027:def test_precheck_holds_checks_it_cant_read(tmp_path, capsys) -> None:
    tests/test_land.py:2045:def test_precheck_refuses_outside_stage_build(tmp_path, capsys) -> None:
    tests/test_land.py:2077:def test_a_precheck_attempt_is_no_accept_stop(tmp_path, capsys, checks) -> None:
    tests/test_land.py:2145:def test_land_question_says_checks_passed(tmp_path, capsys) -> None:
    tests/test_land.py:2322:def test_a_failed_held_or_stale_precheck_lands_as_today(tmp_path, capsys, how) -> None:
    tests/test_land.py:3096:def test_land_question_names_the_nits() -> None:
    tests/test_factory_loop.py:257:def test_verdicts_names_precheck_before_handback(tmp_path, capsys) -> None:

### Call 10

Command:
    sed -n 2120,2230p tests/test_land.py; sed -n 3870,3960p tests/test_train.py
Exit: 0
Output:
        assert (out["gates"], out["ungated"]) == (1, None), out
        assert f"train: gate {tree.name}" in err, err
        own = _closes(root)[tree.name]
        rel = f".sdlc/work/{tree.name}"
        assert _git(root, "show", f"{own}:{rel}/build/land-1.gate.md").startswith("GATE: PASS")
        record = _git(root, "show", f"{own}:{rel}/runs/land-train.md").splitlines()
        assert any(ln.startswith("TIP GATE: PASS ") for ln in record), record


    @needs_uv
    def test_a_landing_with_no_check_says_it_ran_no_gate(tmp_path, capsys, monkeypatch) -> None:
        """217 R6: on a base branch with no `[commands] check`, a one-change landing ends `done` with
        no gate, and `ungated` says so and why; a reading says the same while it runs."""
        root = _repo(tmp_path)
        tree = _ready(root, "aa", {"aa.txt": "aa\n"})
        fake_claude(tmp_path, monkeypatch)
        _begin(root, capsys)
        code, reading = _run(capsys, factory.landing.cmd_train, root)
        why = "main's .sdlc/config.toml names no [commands] check"
        assert reading["ungated"] == why, reading

### Call 11

Command:
    mktemp -d
Exit: 0
Output:
    <tmp>/tmp.tbdh5uedjc

### Call 12

Command:
    grep -n -A14 "^def land_round\|^def _fresh_round" plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py
    cat > <tmp>/tmp.tbdh5uedjc/q.py <<'EOF'
    import importlib.util, re, sys
    from pathlib import Path

    root = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("factory", root / "plugins/factory/scripts/factory.py")
    factory = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = factory
    spec.loader.exec_module(factory)

    skill = (root / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
    copy = re.search(r"^> `(Land <n> changes.*)`$", skill, re.M).group(1)


    def entry(name, bug):
        return {"change": name, "checks": [{"name": "x", "command": "true", "passed": False}],
                "person": ["p"], "build": True, "nits": ["n"], "recover": "r", "assumed": ["a"],
                "undone": [{"bug": "b"}] if bug else [{}],
                "cases": {"cap_usd": 1, "failed": ["f"], "inconclusive": ["i"], "skipped": []}}


    for bug in (False, True):
        asked = factory.landing.land_question([entry("NNN-slug", bug), entry("NNN-slug", bug)], "<base>", 99)
        norm = (asked.replace("Land 2 changes", "Land <n> changes")
                .replace("$2.00)", "$<total>)").replace("$2)", "$<total>)")
                .replace("up to 99 times", "up to <moves> times"))
        shown = copy.replace(
            " (or passed as shown, and run again as stacked, when every change with checks has them passed)", "")
        import difflib
        a, b = shown.split(", "), norm.split(", ")
        print("bug note:", bug, "equal:", shown == norm)
        print("\n".join(difflib.unified_diff(a, b, "skill", "script", lineterm="", n=0)))
    EOF
Exit: 0
Output:
    plugins/factory/scripts/factory.py-8777-    """One more move of the base branch, the tip it saw, a line of `runs/land-moves`; or why not:
    plugins/factory/scripts/factory.py-8778-    the base branch's `[land] moves` already followed."""
    plugins/factory/scripts/factory.py-8779-    path = folder / LAND_MOVES
    plugins/factory/scripts/factory.py-8780-    seen = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    plugins/factory/scripts/factory.py-8781-    base = _base(root) or "the base branch"
    plugins/factory/scripts/landing.py:1580:def _fresh_round(folder: Path, mine: dict) -> None:
    plugins/factory/scripts/landing.py-1581-    """Open a landing round for a train's change already in place, when its newest round is an
    plugins/factory/scripts/landing.py-1582-    earlier train's (`rounds_before`, from `train --begin`): a change brought up to date by hand
    plugins/factory/scripts/landing.py-1583-    after an ejection would otherwise be judged by that landing's replies. A stack that moves a
    plugins/factory/scripts/landing.py-1584-    change opens its round itself."""
    plugins/factory/scripts/landing.py-1585-    if (n := factory.land_round(folder)) and n == mine.get("rounds_before"):
    plugins/factory/scripts/landing.py-1586-        (folder / "reviews" / f"land-{n + 1}").mkdir(parents=True, exist_ok=True)
    plugins/factory/scripts/landing.py-1587-
    plugins/factory/scripts/landing.py-1588-
    plugins/factory/scripts/landing.py-1589-def filed_nit(text: str, change: str, nit: dict) -> bool:
    plugins/factory/scripts/landing.py-1590-    """Whether the register `text` already holds `nit` for `change`: a `[nit]` entry whose
    plugins/factory/scripts/landing.py-1591-    `Raised by:` names the change and whose body holds the nit's text. Never by title alone."""
    plugins/factory/scripts/landing.py-1592-    entry, fenced = None, False
    plugins/factory/scripts/landing.py-1593-    for line in [*text.splitlines(), "## end"]:
    plugins/factory/scripts/landing.py-1594-        if factory.FENCE_RE.match(line):

### Call 13

Command:
    uv run --group dev python <tmp>/tmp.tbdh5uedjc/q.py "$PWD"
Exit: 0
Output:
    bug note: False equal: False
    --- skill
    +++ script
    @@ -2,2 +2,2 @@
    -<NNN-slug
    -NNN-slug>
    +NNN-slug
    +NNN-slug
    bug note: True equal: False
    --- skill
    +++ script
    @@ -2,2 +2,2 @@
    -<NNN-slug
    -NNN-slug>
    +NNN-slug
    +NNN-slug
    @@ -13 +13,2 @@
    -its undone notes carried or dropped and its assumed decisions confirmed as shown
    +its undone notes carried
    +filed as bugs or dropped and its assumed decisions confirmed as shown

### Call 14

Command:
    grep -rn "carried or dropped\|filed as bugs\|unread scope's unknown" tests plugins/factory/skills/land plugins/factory/README.md docs/REFERENCE.md
Exit: 0
Output:
    tests/test_land.py:784:    assert "its undone notes carried or dropped as shown," in notes and "assumed" not in notes
    tests/test_land.py:3027:    assert "filed as bugs" in batch["question"]
    tests/test_land.py:3113:        "its undone notes carried or dropped as shown, its agents' nits filed as shown, " in notes
    tests/test_land.py:3275:    for clause in ("its acceptance checks run as shown", "undone notes carried or dropped",
    tests/test_land.py:5158:    assert "(at most $2, not counting an unread scope's unknown cap)" in batch["question"]
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills'
    plugins/factory/skills/land/SKILL.md:146:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as

### Call 15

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

### Call 16

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_feature_map.py tests/test_defaults.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 51%]
    ...................................................................      [100%]
    139 passed in 44.53s

### Call 17

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py::test_land_question_says_checks_passed
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 3.92s

