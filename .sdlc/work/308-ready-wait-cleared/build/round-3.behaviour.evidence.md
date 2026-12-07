# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f164484d-2131-453e-a153-6cf7f32fc965
Task: review

### Call 1

Command:
    ls .sdlc/work/308-ready-wait-cleared .sdlc/work/308-ready-wait-cleared/build .sdlc/work/308-ready-wait-cleared/reviews/* && git log --oneline -8 && git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared/.sdlc/work/308-ready-wait-cleared && cat build/round-3.gate.md build/round-3.restart.md build/round-3.md decision-1.md reviews/round-2/behaviour.md; ls runs; cat conflicts.md notes.md; ls checks.md
Exit: 1
Output:
    spec-questions.md
    spec-writer.sessions
    step.md
    # Conflicts

    ## 2026-12-08 onto main 82a2237c

    - AGENTS.md
    - docs/REFERENCE.md
    - plugins/factory/README.md
    - plugins/factory/skills/build/SKILL.md
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

    - [ ] pre-existing: [context] docs/REFERENCE.md:1581: it calls every counted attempt in `build/land-accept.md` "a stop for the person". The train loop also records an attempt there when it runs `accept` itself on a stacked change (`RUN_STEP
    ls: checks.md: No such file or directory

### Call 3

Command:
    git diff plugins/factory/scripts/landing.py plugins/factory/skills/land/SKILL.md plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
     your own. Its fullest form, each clause there only when some change in the batch has what it
     names:

    -> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as shown,
    +> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when ev

     `<moves>` is `config`'s `land.moves`.

    @@ -167,8 +168,9 @@ with `--by person`.
     **First, what the yes approved running**, each command named here and never in a rule this skill
     holds, so the harness asks before each run, for each change in the batch in order:

    -- for a change with `checks`, its acceptance checks, through `sdlc.py accept`, the attempt
    -  recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
    +- for a change with `checks` not `passed` (a change whose checks passed before the yes needs no
    +  run here: the train runs them again as stacked), its acceptance checks, through `sdlc.py
    +  accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
       `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`
     - for a change with skills' cases in scope whose `cases` still isn't `noted` (Step 1 runs them;
       this catches one that didn't), `sdlc.py run-cases <NNN>` under its own cap, which writes the

### Call 4

Command:
    ls /tmp/behaviour308r2.nvAfpC/ 2>/dev/null; cat /tmp/behaviour308r2.nvAfpC/e2e.py 2>/dev/null; cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared && grep -n "^def \|^    def " tests/test_land.py | head -80; grep -n "precheck\|D3\|signal" tests/test_land.py tests/test_autopilot.py tests/test_train.py | head -80
Exit: 0
Output:
    tests/test_land.py:2362:def test_a_failed_case_is_a_signal_not_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land.py:2363:    """156 R13, R14, R15: a failed, environment or skipped case is a signal, with its graders and
    tests/test_land.py:2374:    signals, excluded = factory.landing.land_signals(folder, tree, "READY", cfg)
    tests/test_land.py:2377:            in signals), signals  # fmt: skip
    tests/test_land.py:2378:    assert "skills' cases hit the environment: ship-risky" in signals
    tests/test_land.py:2401:    signals, _ = factory.landing.land_signals(skipped, other, "READY", cfg)
    tests/test_land.py:2402:    assert "skills' cases skipped: declined at landing" in signals
    tests/test_land.py:2409:    signals, _ = factory.landing.land_signals(skipped, other, "READY", cfg)
    tests/test_land.py:2410:    assert "skills' cases failed: ship-basic, trace in .sdlc/reports/gone" in signals, signals
    tests/test_land.py:2924:    assert "nits to file: 1" in entry["signals"]
    tests/test_land.py:2955:    """129 R9: a nit to file is a signal, saying how many fell past the cap: the batch isn't clear,
    tests/test_land.py:2964:    assert batch["batch"][0]["signals"] == ["nits to file: 5, 2 past the cap of 5"]
    tests/test_land.py:3624:def test_a_far_behind_change_signals_behind(tmp_path, capsys) -> None:
    tests/test_land.py:3625:    """289 R1: a change 19 commits behind the base (bound 20) has no `behind` signal; at 25 it
    tests/test_land.py:3627:    and `land-check`'s `signal_kinds` names it."""
    tests/test_land.py:3632:    assert "behind" not in entry["signal_kinds"], entry["signals"]
    tests/test_land.py:3635:    assert entry["change"] == tree.name and "behind" in entry["signal_kinds"], entry
    tests/test_land.py:3636:    said = entry["signals"][entry["signal_kinds"].index("behind")]
    tests/test_land.py:3909:def test_a_hand_edit_after_the_approver_is_a_signal_and_recorded(tmp_path, capsys) -> None:
    tests/test_land.py:3911:    was changed after its review. It is a signal, so `auto` is refused. The person's landing says

### Call 5

Command:
    grep -n "def checks_clearance" -A60 plugins/factory/scripts/landing.py; grep -n "checks_clearance\|checks_digest\|\"checks\"\|\[.checks.\]" plugins/factory/scripts/landing.py; grep -n "def _train_begin" -A110 plugins/factory/scripts/landing.py | head -150
Exit: 0
Output:
    2641-            return {}, (f"--fix gives {at['change']} two fixes: {stored[at['change']]['ask']}, "
    2642-                        f"{ask}: ask for both in one line of its decisions.md")  # fmt: skip
    2643-        tree = Path(at["worktree"])
    2644-        if read_fix_words(tree / factory.work_rel(tree) / at["change"], ask) is None:
    2645-            return {}, (f"{ask} isn't a `- [x] {ask} (person, fix): …` line in {at['change']}'s "
    2646-                        "decisions.md")  # fmt: skip
    2647-        stored[at["change"]] = {"ask": ask, "round": None, "done": False}
    2648-    return stored, None
    2649-
    2650-
    2651-def _persons_impacts(
    2652-    picked: list[dict], by: str | None, impacts: list[str]
    2653-) -> tuple[dict[str, str], str | None]:
    2654-    """The impacts the person gave at the landing (275 R3), each `<NNN>=<part>`, by change: only
    2655-    on `--by person`, each change in the batch, each part one of `IMPACTS`, one part a change.
    2656-    One equal to the approver's (`read_impact()`) is no change, and left out. Or why not."""
    2657-    if impacts and by != "person":
    2658-        return {}, ("train --begin --impact needs --by person: an impact is given in the person's "
    2659-                    "yes")  # fmt: skip
    2660-    given: dict[str, str] = {}

### Call 6

Command:
    sed -n 176,225p tests/test_land.py; sed -n 1930,1965p tests/test_land.py; sed -n 2108,2160p tests/test_land.py; grep -n "train.*--run\|_run_loop\|def _drive\|def _train" tests/test_train.py | head -30
Exit: 0
Output:
    2234:    commit is never copied into the train's state: `train --run` stops, naming it, and closes
    2334:    """`train --run` over a train that names `reading` once and `done` after, its steps' commands
    2350:    code = factory.landing._run_loop(tmp_path)
    2418:    code = factory.landing._run_loop(tmp_path)
    2435:    code = factory.landing._run_loop(tmp_path)
    2462:    code = factory.landing._run_loop(tmp_path)
    2475:    code = factory.landing._run_loop(tmp_path)
    2563:    # 147 R5, R16: the person's `train --eject <two>` keeps the cause, then `train --run` lands
    2651:    """147 R5: a check that fails whenever change two's file exists: one `train --run` ends
    2691:            assert code == 1 and "train --run is under way" in out["refusals"][0], (kwargs, out)
    2715:    assert code == 1 and "no train --run is under way" in out["refusals"][0], out
    2808:    through `train --run`."""
    3000:    """147 R8: a loop killed while a stand-in reviewer blocks leaves state a second `train --run`
    3002:    147 R1: that `train --run`, its agents stood in for by a fake `claude`, ends `done` with three
    3015:        [sys.executable, str(SCRIPT), "train", "--run"],
    3056:    """A `train --run` started with `popen`, killed by `kill(proc)` while the host's check blocks
    3066:        [sys.executable, str(SCRIPT), "train", "--run"],
    3116:    """171 R17 (idea 2026-11-18-67): `train --run` in a process group of its own, killed with its
    3871:    change's new file is untracked, and fails once `land` commits it. `train --run` ejects the
    3903:    """217 R3: a one-change `train --run` on a base whose check passes ends `done` with one gate,

### Call 7

Command:
    mktemp -d /tmp/behaviour308r3.XXXXXX
Exit: 0
Output:
    /tmp/behaviour308r3.Mfa1uQ

### Call 8

Command:
    cat > /tmp/behaviour308r3.Mfa1uQ/e2e.py <<'EOF'
    import json, subprocess, sys, tempfile
    from pathlib import Path
    wt = Path(sys.argv[1]); sys.path.insert(0, str(wt / "tests"))
    import test_land as t
    F = ["uv", "run", "--quiet", "--script", str(wt / "plugins/factory/scripts/factory.py")]
    def cli(cwd, *a):
        r = subprocess.run([*F, *a], cwd=cwd, capture_output=True, encoding="utf-8", timeout=240)
        print(f"--- {' '.join(a)} -> exit {r.returncode}")
        try:
            return json.loads(r.stdout)
        except ValueError:
            print(r.stdout[-2500:], r.stderr[-1500:]); return {}
    def pick(d, *k): print({x: d.get(x) for x in k})
    def check(root):
        out = cli(root, "land-check")
        print("clear:", out.get("clear"), "| refusals:", out.get("refusals"))
        for c in out.get("batch", []): pick(c, "change", "checks", "signals", "excluded")
        q = out.get("question") or ""
        i = q.find("its acceptance"); print("question clause:", q[i:i+75] if i >= 0 else None)
        return out
    for label in ("pass", "fail", "held", "edited", "forged"):
        print("=====", label)
        root = t._repo(Path(tempfile.mkdtemp(dir=sys.argv[2])))
        cmd = {"pass": "grep -q two README.md", "fail": "grep -q absentword README.md"}.get(label, "grep -q two README.md")
        if label in ("held", "forged"): cmd = "python3 -c pass"
        tree, folder = t._at_build(root, label, t.CHECKS.replace("true", cmd))
        pick(cli(tree, "verdicts", "001"), "next", "step", "problem")
        pick(cli(tree, "precheck", "001"), "ran", "verdict", "held", "refusals")
        pick(cli(tree, "verdicts", "001"), "next", "step", "problem")
        cli(tree, "stage", "001", "test")
        rec = folder / "build" / "land-accept.md"
        if label == "edited":
            p = folder / "checks.md"; p.write_text(p.read_text().replace("grep -q two", "grep -q three"))
        if label == "forged":
            txt = rec.read_text().replace("HELD", "PASS"); rec.write_text(txt)
        check(root)
        if label != "pass":
            pick(cli(root, "train", "--begin", "001", "--by", "auto"), "state", "refusals")
            pick(cli(tree, "land", "001", "--by", "auto"), "state", "refusals")
            cli(root, "train", "--stop")
            continue
        pick(cli(root, "train", "--begin", "001", "--by", "auto"), "state", "refusals")
        out = cli(root, "train", "--run")
        print(json.dumps(out)[:1500])
        git = lambda *a: subprocess.run(["git", *a], cwd=root, capture_output=True, encoding="utf-8").stdout
        print(git("log", "--format=%s%n%b", "-4"))
        print("--- accept record as landed")
        print(git("show", "HEAD~1:.sdlc/work/001-pass/build/land-accept.md"))
        print("--- ready-waits:", git("show", "HEAD~1:.sdlc/work/001-pass/runs/ready-waits.jsonl"))
        log = root / ".git" / "sdlc-factory-trains.jsonl"
        print("--- train log:", log.read_text() if log.is_file() else "none")
    EOF
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared && PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r3.Mfa1uQ/e2e.py "$PWD" /tmp/behaviour308r3.Mfa1uQ
Exit: 0
Output:
    --- land 001 --by auto -> exit 1
    {'state': 'refused', 'refusals': ["the gate is the person's: acceptance checks to run: 1"]}
    --- train --stop -> exit 0
    ===== forged
    --- verdicts 001 -> exit 0
    {'next': 'stop', 'step': None, 'problem': None}
    --- precheck 001 -> exit 0
    {'ran': False, 'verdict': None, 'held': "It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names", 'refusals': None}
    --- verdicts 001 -> exit 0
    {'next': 'stop', 'step': None, 'problem': None}
    --- stage 001 test -> exit 0
    --- land-check -> exit 0
    clear: False | refusals: None
    {'change': '001-forged', 'checks': [{'name': 'It runs', 'command': 'python3 -c pass', 'passed': False}], 'signals': ['acceptance checks to run: 1'], 'excluded': None}
    question clause: its acceptance checks run as shown, and again as stacked, committed, stacke
    --- train --begin 001 --by auto -> exit 0
    {'state': 'begun', 'refusals': None}
    --- land 001 --by auto -> exit 1
    {'state': 'refused', 'refusals': ["the gate is the person's: acceptance checks to run: 1"]}
    --- train --stop -> exit 0

### Call 9

Command:
    sed -n 2770,2830p plugins/factory/scripts/landing.py; sed -n 1615,1635p plugins/factory/scripts/landing.py; grep -n "def prechecked" -B2 -A30 plugins/factory/scripts/run_state.py; grep -n "prechecked\|handback\|\"precheck\"" plugins/factory/scripts/run_state.py; sed -n '/def test_verdicts_names_precheck_before_handback/,+45p' tests/test_factory_loop.py
Exit: 0
Output:
    def test_a_reply_without_a_verdict_stops_the_run(tmp_path, capsys) -> None:
        root = _change(tmp_path)
        _round(root, 1)
        _review(root, 1, "code", "Looks fine to me!")
        out = _verdicts(root, capsys)
        assert out["next"] == "stop" and "round-1/code.md" in out["problems"][0]
        (root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "code.md").write_text(
            "VERDICT: PASS\n"
        )
        (root / ".sdlc" / "work" / NAME / "decision.md").write_text("Ship it\n")
        out = _verdicts(root, capsys)
        assert out["next"] == "stop" and "decision.md" in out["problems"][0]


    def test_work_on_an_answer_after_a_passing_round_is_reviewed(tmp_path, capsys) -> None:
        """A reviewer's decision in an otherwise passing round: the person answers, the builder acts
        on it, and that work is a new round to review, never straight to the approver."""
        root = _change(tmp_path)
        _round(root, 1)

### Call 10

Command:
    cat > /tmp/behaviour308r3.Mfa1uQ/forge.py <<'EOF'
    import json, subprocess, sys, tempfile
    from pathlib import Path
    wt = Path(sys.argv[1]); sys.path.insert(0, str(wt / "tests"))
    import test_land as t
    F = ["uv", "run", "--quiet", "--script", str(wt / "plugins/factory/scripts/factory.py")]
    def cli(cwd, *a):
        r = subprocess.run([*F, *a], cwd=cwd, capture_output=True, encoding="utf-8", timeout=240)
        print(f"--- {' '.join(a)} -> exit {r.returncode}")
        try:
            return json.loads(r.stdout)
        except ValueError:
            print(r.stdout[-2000:], r.stderr[-1500:]); return {}
    root = t._repo(Path(tempfile.mkdtemp(dir=sys.argv[2])))
    tree, folder = t._at_build(root, "forged", t.CHECKS.replace("true", "python3 -c pass"))
    out = cli(tree, "verdicts", "001")
    print({k: out.get(k) for k in ("next", "problems", "decision")})
    cli(tree, "precheck", "001")
    cli(tree, "stage", "001", "test")
    rec = folder / "build" / "land-accept.md"
    build = t.factory.accept_build(tree, folder)
    rec.write_text(f"ACCEPT: PASS\n\n## Attempt 1\n\nVerdict: PASS\nBuild: {build}\n\n- It runs: exit 0, passed\n", encoding="utf-8")
    out = cli(root, "land-check")
    print("clear:", out.get("clear"))
    for c in out.get("batch", []): print({k: c.get(k) for k in ("checks", "signals", "excluded")})
    print("refusals:", out.get("refusals"), "| other:", {k: v for k, v in out.items() if k not in ("batch", "question", "shown")})
    out = cli(root, "train", "--begin", "001", "--by", "auto")
    print(out)
    if out.get("state") == "begun":
        print(cli(tree, "land", "001", "--by", "auto"))
        cli(root, "train", "--stop")
    EOF
    cd <path-to-clone>/.claude/worktrees/308-ready-wait-cleared && PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r3.Mfa1uQ/forge.py "$PWD" /tmp/behaviour308r3.Mfa1uQ
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    --- verdicts 001 -> exit 0
    {'next': 'stop', 'problems': ['build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it cites can be checked'], 'decision': 'READY'}
    --- precheck 001 -> exit 0
    --- stage 001 test -> exit 0
    --- land-check -> exit 0
    clear: True
    {'checks': [{'name': 'It runs', 'command': 'python3 -c pass', 'passed': True}], 'signals': [], 'excluded': None}
    refusals: None | other: {'excluded': [], 'over_limit': [], 'clear': True, 'auto': True, 'limit': 5, 'warnings': []}
    --- train --begin 001 --by auto -> exit 0
    {'state': 'begun', 'order': ['001-forged'], 'by': 'auto', 'base': 'main', 'tip': 'c0960c7d38e1a3df6cec8e815b49d1587ca4c935'}
    --- land 001 --by auto -> exit 1
    {'change': '001-forged', 'state': 'refused', 'refusals': ["build/land-accept.md isn't a record the script wrote: remove it and run its gate or checks again"], 'filed_nits': []}
    --- train --stop -> exit 0

### Call 11

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -n 4 "tests/test_land.py::test_checks_passed_on_the_build_as_it_stands_are_no_signal" "tests/test_land.py::test_land_question_says_checks_passed" "tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today" "tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test" tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_autopilot.py::test_autopilot_takes_precheck tests/test_autopilot.py::test_land_batch_skips_a_current_pass tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback tests/test_skills.py::test_build_question_names_the_precheck tests/test_train.py::test_train_begin_and_end_are_logged tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_archive.py::test_no_split_without_events_or_by_hand tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait
Exit: 5
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...


    no tests ran in 1.53s

### Call 12

Command:
    git grep -nE "^(<<<<<<<|>>>>>>>) " -- AGENTS.md docs plugins scripts tests
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    grep -n "def test_.*precheck\|def test_.*current_pass\|def test_.*ready_wait\|def test_.*split\|def test_every_signal\|def test_train_begin\|def test_ready_causes" tests/test_*.py
Exit: 0
Output:
    tests/test_metrics.py:258:def test_a_turn_longer_than_its_stage_is_split_across_the_segments(tmp_path: Path) -> None:
    tests/test_metrics.py:1907:def test_without_a_landing_ready_waits_until_close() -> None:
    tests/test_metrics.py:1962:def test_ready_split_parts_sum_to_ready_wait() -> None:
    tests/test_metrics.py:1986:def test_lead_trailer_writes_the_split_after_ready_wait() -> None:
    tests/test_land.py:1963:def test_precheck_runs_read_only_checks_and_marks_no_landing(tmp_path, capsys) -> None:
    tests/test_land.py:1986:def test_precheck_holds_a_check_off_the_list(tmp_path, capsys) -> None:
    tests/test_land.py:2008:def test_precheck_holds_every_check_not_just_the_first(tmp_path, capsys) -> None:
    tests/test_land.py:2023:def test_precheck_holds_checks_it_cant_read(tmp_path, capsys) -> None:
    tests/test_land.py:2041:def test_precheck_refuses_outside_stage_build(tmp_path, capsys) -> None:
    tests/test_land.py:2073:def test_a_precheck_attempt_is_no_accept_stop(tmp_path, capsys, checks) -> None:
    tests/test_land.py:2158:def test_a_failed_held_or_stale_precheck_lands_as_today(tmp_path, capsys, how) -> None:
    tests/test_register_lands.py:275:def test_a_held_split_seed_records_its_issue(tmp_path) -> None:
    tests/test_train.py:575:def test_train_begin_stores_the_persons_impact(tmp_path, capsys) -> None:
    tests/test_train.py:597:def test_train_begin_refuses_an_impact_not_by_person(tmp_path, capsys, monkeypatch, by) -> None:
    tests/test_train.py:619:def test_train_begin_refuses_an_impact_outside_the_batch_or_the_values(
    tests/test_train.py:681:def test_train_begin_and_end_are_logged(tmp_path, capsys) -> None:
    tests/test_train.py:2938:def test_train_begin_refuses_a_bad_fix(tmp_path, capsys, by, fixes, says) -> None:
    tests/test_retro.py:566:def test_escape_rate_is_split_by_the_introducing_change_s_way(tmp_path: Path) -> None:
    tests/test_retro.py:2564:def test_review_sources_split_ship_from_the_agents(tmp_path: Path) -> None:
    tests/test_retro.py:2836:def test_ready_causes_share_only_changes_with_the_split() -> None:

### Call 14

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_checks_passed_on_the_build_as_it_stands_are_no_signal tests/test_land.py::test_land_question_says_checks_passed tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_autopilot.py::test_autopilot_takes_precheck tests/test_autopilot.py::test_land_batch_skips_a_current_pass tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback tests/test_factory_depth.py::test_build_question_names_the_precheck tests/test_train.py::test_train_begin_and_end_are_logged tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_archive.py::test_no_split_without_events_or_by_hand tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait tests/test_modules.py::test_the_ready_wait_records_names_stay_pinned
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ....................                                                     [100%]
    20 passed in 12.64s

### Call 15

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/

## Run 2

Session: c0b1edbd-6ad8-4d20-a430-cec6ec370925
Task: mend

### Call 1

Command:
    ls -la /tmp/behaviour308r3.Mfa1uQ; ls .sdlc/work/308-ready-wait-cleared .sdlc/work/308-ready-wait-cleared/reviews .sdlc/work/308-ready-wait-cleared/reviews/* .sdlc/work/308-ready-wait-cleared/build; git status --short; git log --oneline -8
Exit: 0
Output:
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/
    82a2237c Close 304-docs-followups
    51413e80 Rewrap the remaining long lines, complete CONTRIBUTING's own-script list, and name the landing in the agents' prompts
    7e2a4625 Close 298-landing-hardening
    de576a95 The landing reads a wrapped recovery line, vouches the records it trusts, and closes five small gaps
    4e8fa754 Close 306-status-seed-groups
    3ea01c94 Status names build only for a seed no draft holds, and a theme's group takes its bugs and nits
    e9ff2b25 Close 299-module-tidy-up
    01bdb9bd The factory's modules are all under the Windows rules and the heat indicator, and the park's copies read their source

### Call 2

Command:
    ls .sdlc/work/308-ready-wait-cleared/checks.md .sdlc/work/308-ready-wait-cleared/runs
Exit: 1
Output:
    ls: .sdlc/work/308-ready-wait-cleared/checks.md: No such file or directory
    .sdlc/work/308-ready-wait-cleared/runs:
    approver.sessions
    arbiter.sessions
    builder.sessions
    costs.jsonl
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    stopped.md

### Call 3

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r3.Mfa1uQ/e2e.py "$PWD" /tmp/behaviour308r3.Mfa1uQ
Exit: 0
Output:
    --- land 001 --by auto -> exit 1
    {'state': 'refused', 'refusals': ["the gate is the person's: acceptance checks to run: 1"]}
    --- train --stop -> exit 0
    ===== forged
    --- verdicts 001 -> exit 0
    {'next': 'stop', 'step': None, 'problem': None}
    --- precheck 001 -> exit 0
    {'ran': False, 'verdict': None, 'held': "It runs: `python3 -c pass` isn't read-only: `python3` isn't a read-only program the list names", 'refusals': None}
    --- verdicts 001 -> exit 0
    {'next': 'stop', 'step': None, 'problem': None}
    --- stage 001 test -> exit 0
    --- land-check -> exit 0
    clear: False | refusals: None
    {'change': '001-forged', 'checks': [{'name': 'It runs', 'command': 'python3 -c pass', 'passed': False}], 'signals': ['acceptance checks to run: 1'], 'excluded': None}
    question clause: its acceptance checks run as shown, and again as stacked, committed, stacke
    --- train --begin 001 --by auto -> exit 0
    {'state': 'begun', 'refusals': None}
    --- land 001 --by auto -> exit 1
    {'state': 'refused', 'refusals': ["the gate is the person's: acceptance checks to run: 1"]}
    --- train --stop -> exit 0

### Call 4

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev python /tmp/behaviour308r3.Mfa1uQ/forge.py "$PWD" /tmp/behaviour308r3.Mfa1uQ
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    --- verdicts 001 -> exit 0
    {'next': 'stop', 'problems': ['build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it cites can be checked'], 'decision': 'READY'}
    --- precheck 001 -> exit 0
    --- stage 001 test -> exit 0
    --- land-check -> exit 0
    clear: True
    {'checks': [{'name': 'It runs', 'command': 'python3 -c pass', 'passed': True}], 'signals': [], 'excluded': None}
    refusals: None | other: {'excluded': [], 'over_limit': [], 'clear': True, 'auto': True, 'limit': 5, 'warnings': []}
    --- train --begin 001 --by auto -> exit 0
    {'state': 'begun', 'order': ['001-forged'], 'by': 'auto', 'base': 'main', 'tip': '5506d4676db5c14297edb600097af63727f307b8'}
    --- land 001 --by auto -> exit 1
    {'change': '001-forged', 'state': 'refused', 'refusals': ["build/land-accept.md isn't a record the script wrote: remove it and run its gate or checks again"], 'filed_nits': []}
    --- train --stop -> exit 0

### Call 5

Command:
    PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_checks_passed_on_the_build_as_it_stands_are_no_signal tests/test_land.py::test_land_question_says_checks_passed tests/test_land.py::test_a_failed_held_or_stale_precheck_lands_as_today tests/test_land.py::test_a_pass_recorded_at_build_is_current_at_test tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_autopilot.py::test_autopilot_takes_precheck tests/test_autopilot.py::test_land_batch_skips_a_current_pass tests/test_factory_loop.py::test_verdicts_names_precheck_before_handback tests/test_factory_depth.py::test_build_question_names_the_precheck tests/test_train.py::test_train_begin_and_end_are_logged tests/test_archive.py::test_close_splits_a_factory_changes_ready_wait tests/test_archive.py::test_no_split_without_events_or_by_hand tests/test_retro.py::test_ready_causes_share_only_changes_with_the_split tests/test_metrics.py::test_lead_trailer_writes_the_split_after_ready_wait tests/test_metrics.py::test_ready_split_parts_sum_to_ready_wait tests/test_modules.py::test_the_ready_wait_records_names_stay_pinned
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ....................                                                     [100%]
    20 passed in 12.08s

### Call 6

Command:
    grep -n -i -E "accept|stacked|pre-?existing" .sdlc/work/308-ready-wait-cleared/notes.md; grep -n -E "def checks_clearance|def _run_loop|\"accept\"|'accept'|land.checks|def _land_readiness|def land_parts|def _accept_state" plugins/factory/scripts/landing.py
Exit: 0
Output:
    8:- [ ] pre-existing: [context] docs/REFERENCE.md:1581: it calls every counted attempt in `build/land-accept.md` "a stop for the person". The train loop also records an attempt there when it runs `accept` itself on a stacked change (`RUN_ST
    508:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    1280:def checks_clearance(tree: Path, folder: Path, mine: dict) -> dict:
    1293:    out = {"clear": False, "step": "accept", "why": "", "sha": sha, "approved": approved,
    1315:    record = read_checks_record(factory.land_checks_path(folder, factory.land_round(folder) or 1))
    1328:def _accept_state(root: Path, folder: Path, settled: bool = False) -> str | None:
    1583:def _land_readiness(root: Path, folder: Path, by: str) -> dict:
    1628:            out["before"].append("accept")
    1666:        if "accept" in ready_["before"]:
    2797:        if verdict["next"] == "accept":
    3115:    "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    3131:    "accept": (("accept", "{change}"),),
    3132:    "checks": (("agent", "{change}", "--task", "land-checks"),),
    3154:RUN_STOPS = ("accept", "stop", "reask")
    3278:    if nxt == "accept":
    3373:    if result["code"] and result["argv"][0] not in ("gate", "accept"):
    3399:def _run_loop(main: Path) -> int:
    3453:                failed = result["code"] and result["argv"][0] not in ("gate", "accept")
    3984:           "resolved": resolved, "fixed": fixed, "gate": gate, "accept": accept,
    4004:        out["next"] = "accept"

### Call 7

Command:
    git status --short
Exit: 0
Output:
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/run_state.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_depth.py
     M tests/test_factory_loop.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/308-ready-wait-cleared/

