# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5e61df48-a838-4c6f-9dd7-aa0be7d9e3c3
Task: build

### Call 1

Command:
    ls .sdlc/work/265-autopilot-hands-back-held/ && cat .sdlc/work/265-autopilot-hands-back-held/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - In `autopilot.py`, where a change is held (`hold_causes()` returns causes for a change whose
      decision is in), stage it `test` through `factory.py stage`, the command the supervisor uses.
    - At the run's end, stage `test` every held change whose `verdicts` reads `done` and that is still
      at `stage: build`.
    - Tests in the autopilot suite: a held READY change ends at `stage: test`; a held change whose run
      isn't done stays where it is.

    ## Constraints

    - Autopilot still never lands a held change, and `Sdlc-Landed: by=autopilot` never appears on one.
    - `autopilot.py` is a `[review] sensitive` path: the run reviews at full depth.

    ## Open questions

    - Does an ESCALATE that autopilot holds move to `test` too (as a supervisor's would), or only a
      READY?
    ?? .sdlc/work/265-autopilot-hands-back-held/
    69797a0 Close 260-card-stop-one-line
    3e13c7b A board card says in one line what a stop needs, and keeps the raw problems folded
    5e48a3d Close 259-evidence-citable-commands

### Call 2

Command:
    wc -l plugins/factory/scripts/autopilot.py && grep -n "hold\|def \|stage" plugins/factory/scripts/autopilot.py | head -250
Exit: 0
Output:
    1472:            hold(main, state, name, why)
    1483:def starts(main: Path, state: dict, running: dict, items: list[dict]) -> list[tuple[str, object]]:
    1484:    """What may start now (R27): each change the run opened takes its next step, on to `stage:
    1516:def state_copy(state: dict) -> dict:
    1520:def cancelled(main: Path) -> bool:
    1525:def run_loop(main: Path) -> int:
    1582:def end_reason(state: dict) -> str:
    1592:def end_run(main: Path, state: dict) -> int:
    1609:def register_moved(main: Path, state: dict) -> dict | None:
    1625:def summary(main: Path, state: dict) -> dict:
    1651:def plan_lines(plans: list[dict]) -> list[str]:
    1668:def write_summary(main: Path, state: dict) -> Path:
    1738:    text = factory._placeholders("\n".join(lines), main)
    1746:def preview_question(goal: dict, bounds: dict, cfg: dict) -> str:
    1755:        "default (recorded as autopilot's, never yours), holds what touches a guard or a "
    1761:def own_line(main: Path) -> str:
    1770:def preview(main: Path, bounds: dict, goal_arg: str | None = None) -> dict:
    1773:    question and what its preview shows. Writes nothing. A `goal_arg` the doc doesn't hold open
    1836:def begin_refusals(main: Path, bounds: dict, cfg: dict) -> list[str]:
    1861:def cmd_autopilot(

### Call 3

Command:
    sed -n 70,130p plugins/factory/scripts/autopilot.py && sed -n 715,880p plugins/factory/scripts/autopilot.py && sed -n 1340,1610p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    def end_run(main: Path, state: dict) -> int:
        where = factory._slot_dir(main)
        if where:
            (where / AUTOPILOT_CANCEL).unlink(missing_ok=True)
        state["ended"] = {"at": _stamp(), "reason": end_reason(state)}
        if isinstance(state.get("register"), dict):
            state["register"]["end"] = register_ids(main)
        path = write_summary(main, state)
        write_state(main, state)
        return factory.emit({"state": "ended", "reason": state["ended"]["reason"],
                             "summary": path.relative_to(main).as_posix(),
                             **summary(main, state)})  # fmt: skip


    # ---------------------------------------------------------------- the summary (R22)


    def register_moved(main: Path, state: dict) -> dict | None:
        """The register over the run (231 R11): its count at the start and at the end (now, while it

### Call 4

Command:
    sed -n 1224,1310p plugins/factory/scripts/autopilot.py; grep -n "def cmd_stage\|^def stage\|def read_stage\|def _stage" plugins/factory/scripts/factory.py; grep -rn "stage <NNN> test\|stage.*test" plugins/factory/skills/build/SKILL.md | head
Exit: 0
Output:
            held[e["change"]] = f"ejected by the train: {e.get('reason')}"
        stopped = run_out.get("stopped")
        if stopped:
            results.append(run_step(main, list(TRAIN_COMMANDS["stop"]), main))
            for name in batch:
                if name not in landed and name not in held:
                    held[name] = f"the train stopped at {stopped.get('next')}: {stopped.get('reason')}"
        return {"held": held, "landed": landed, "results": results, "kinds": kinds,
                "stacked": len(batch) > 1,
                "cancelled": (stopped or {}).get("next") == "cancel"}  # fmt: skip


    def pushed(main: Path, name: str) -> bool:
    5232:def cmd_stage(root: Path, ident: str, stage: str) -> int:
    plugins/factory/skills/build/SKILL.md:3:description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in t
    plugins/factory/skills/build/SKILL.md:49:`stage: test`, with every review and the decision in its folder, and the supervisor says it is
    plugins/factory/skills/build/SKILL.md:130:**An escalated change can go back to the factory.** At `stage: test` with a `decision.md` that
    plugins/factory/skills/build/SKILL.md:244:> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to <ro
    plugins/factory/skills/build/SKILL.md:531:   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py stage <NNN> test
    plugins/factory/skills/build/SKILL.md:546:what the run cost: the `cost` that `stage <NNN> test` printed, its `usd` total and the split

### Call 5

Command:
    sed -n 520,545p plugins/factory/skills/build/SKILL.md; sed -n 5225,5300p plugins/factory/scripts/factory.py; grep -n "def .*stage" plugins/factory/scripts/factory.py
Exit: 0
Output:
            refusals.append(f"no {SPEC_DRAFT.as_posix()}: run agent --task spec first")
        if meta.get("tier") != "2" or meta.get("stage") != "plan":
            refusals.append(
                f"write-spec is for a Tier 2 change at stage: plan, not tier {meta.get('tier')} at "
                f"stage: {meta.get('stage')}"
            )
        try:
            written = not _scaffold(spec.read_text(encoding="utf-8"))
        except OSError:
            written = True
        if written:
            refusals.append("spec.md is no longer the scaffold: a person's text is never written over")
        if refusals:
            return emit({"change": folder.name, "refusals": refusals}, 1)
        shutil.copyfile(draft, spec)
        return emit({"change": folder.name, "to": spec.relative_to(root).as_posix()})

    5212:def set_stage(text: str, stage: str, today: str) -> tuple[str, list[str]]:
    5232:def cmd_stage(root: Path, ident: str, stage: str) -> int:
    5255:def cli_stage(root: Path, args) -> int:

### Call 6

Command:
    ls tests | grep -i autop; grep -n "def test.*hold\|def test.*finish\|def _fake\|def fake\|^def \|monkeypatch.setattr(.*run_step\|run_all" tests/test_autopilot*.py | head -80
Exit: 0
Output:
    1370:def test_autopilot_runs_no_paid_or_unlisted_command(tmp_path, capsys, monkeypatch) -> None:
    1389:def test_summary_names_every_call_and_no_machine(tmp_path, capsys, monkeypatch) -> None:
    1416:def test_a_spent_budget_starts_nothing_and_lands_nothing_more(
    1435:def test_autopilot_prompt_parts_sent_only_under_the_lock(tmp_path, capsys, monkeypatch) -> None:
    1463:def test_an_agent_session_never_carries_the_loops_markers(tmp_path, capsys, monkeypatch) -> None:
    1494:def test_take_markers_moves_both_markers_out_of_the_env(tmp_path, monkeypatch, given) -> None:
    1518:def test_an_agent_session_gets_the_share(tmp_path, monkeypatch) -> None:
    1541:def test_an_agent_run_reads_the_closes_once(tmp_path, capsys, monkeypatch) -> None:
    1559:def test_a_real_step_passes_by_autopilot_and_an_agents_env_never_does(
    1599:def test_candidates_come_from_the_real_status_json(tmp_path) -> None:
    1638:def test_the_changes_own_code_never_runs_as_a_loops_child(tmp_path, monkeypatch) -> None:
    1693:def test_autopilot_waits_out_a_park_and_holds_past_its_deadline(
    1762:def _whole_host(tmp_path: Path) -> tuple[Path, Path]:
    1785:def _autopilot(root: Path, *args: str) -> subprocess.CompletedProcess:
    1793:def test_fake_claudes_marker_names_are_the_factorys() -> None:
    1803:def test_autopilot_run_lands_a_seed_through_real_subprocesses(tmp_path, monkeypatch) -> None:
    1886:def test_goals_come_from_the_real_status_json(tmp_path) -> None:
    1927:def test_status_json_gives_the_open_outcomes(tmp_path) -> None:
    1965:def test_a_goal_is_read_by_its_form() -> None:
    1987:def test_a_goal_only_narrows_the_candidates() -> None:

### Call 7

Command:
    sed -n 600,780p tests/test_autopilot.py; sed -n 1083,1125p tests/test_autopilot.py; sed -n 1280,1370p tests/test_autopilot.py
Exit: 0
Output:
                "_checks_now",
                lambda folder, tree: ([{"name": "writes", "command": "rm -rf build"}], None),
            )
        _begin(root, capsys)
        code, out = _loop(root, capsys)
        state = ap.read_state(root)
        first, second = sorted(state["changes"])
        assert state["changes"][first]["place"] == "held", state["changes"][first]
        assert why in state["changes"][first]["why"], state["changes"][first]["why"]
        assert state["changes"][second]["place"] == "waiting", "its dependent never builds"
        assert not [a for c, a in steps.log if c == second]
        assert not steps.ran("train", "--run") or first not in (out["landed"] or [])
        tree = root / ".claude" / "worktrees" / first
        record = (tree / ".sdlc" / "work" / first / "runs" / "autopilot.md").read_text("utf-8")
        assert "held: " in record and why in record
        summary = (root / out["summary"]).read_text(encoding="utf-8")
        assert f"- {first}: " in summary.split("## Held")[1]


    def test_autopilot_runs_no_paid_or_unlisted_command(tmp_path, capsys, monkeypatch) -> None:

### Call 8

Command:
    sed -n 1668,1745p plugins/factory/scripts/autopilot.py; grep -n "def cmd_land_check" -A40 plugins/factory/scripts/*.py | grep -n "stage" | head; grep -n "held\|stage" plugins/factory/README.md | grep -i autopilot | head; grep -n "held\|stage: test\|stage test" plugins/factory/skills/autopilot/SKILL.md | head -20
Exit: 0
Output:
        for name in data["landed"]:
            texts = [t for _, t in changes[name].get("signals") or []]
            lines.append(f"- {name}: {'; '.join(texts) or 'no signal'}")
        lines += ["- nothing landed"] if not data["landed"] else []
        lines += ["", "## Fixing a call", "", FIXED_FORWARD, ""]
        path = run_dir(main, state) / "summary.md"
        text = factory._placeholders("\n".join(lines), main)
        path.write_text(text, encoding="utf-8", newline="\n")
        return path


    # ---------------------------------------------------------------- the command


    656:(`AUTOPILOT_STEPS`), a change waiting at `stage: plan` until every change it `depends_on` has its
    62:spent nothing new starts and what is in flight is taken on to `stage: test` and left there
    65:plans, what landed, what is mid-build and where, what is held and why, the seeds it left for you,
    79:under way: show its summary (what landed, what is in flight, what is held, the calls made, each
    157:`landed`, `in_flight`, `held`, `left`, `calls`, `debt`, `risk`, `register`, `usd`, `hours`,
    158:`summary`) and report it: why it ended, the goal, what landed, what is held and why, each seed left

### Call 9

Command:
    grep -n "def cmd_land_check" plugins/factory/scripts/*.py; grep -n "hold\|held" plugins/factory/README.md | head -30
Exit: 0
Output:
    331:  follows prose is read where it stands (`opening()`). A reply without its evidence, or holding
    335:  `agent` files the last of a session's replies that holds its answer, so a background task's
    396:  landing (a signal of its own, so a batch holding one never passes itself) and at ship; one it
    431:placeholder, `${round}`, which the script fills (`$$` is a literal `$`). A wording change is an
    433:host's `.sdlc/`, so every repo's agents read the same text. A file whose parts or placeholders
    474:  runs/parked.md                PARKED: gate, then what is held, by whom, since, the retry, the
    532:quoted output, as a placeholder (the number in `<` and `>`). The approver's step stops the change
    533:when its folder still holds such a line (one written by hand, or filed before this rule), naming the
    604:stacked = 1.5                              # times this when its train held more than one
    627:page that shows only what its data holds needs data holding each state a change could add. Name it
    673:run holds the lock: no check inside the run can tell that one from the loop's child. What bounds a
    685:The goal only narrows what the run takes, never the bounds, the guards or what it holds.
    689:holding `- WAVE: <seed> — tier <n> — <why this order>` and `- WAITS: <seed> — <why>` lines, with
    701:closed; one whose `Issue:` line can't be read is held before any agent runs.
    703:**What it holds**, unlanded, with nothing that depends on it built: a change touching the code
    730:each wave's plan and what waits, what landed, what is mid-build and where, what is held and why,
    759:`/sdlc:retro` counts how often this holds, as `Landing catches: k of n factory-reviewed changes`,
    765:stage allows the step, where `HEAD` was, what verdict each review holds, the arbiter's
    773:through one function (`_run_check()`), the only places it runs a host's command, each holding one of `gate_jobs` slots,
    797:Autopilot's own code (`autopilot`, its state, its loop, its holds and its budgets) lives in

### Call 10

Command:
    sed -n 700,715p plugins/factory/README.md; sed -n 859,900p plugins/factory/scripts/landing.py
Exit: 0
Output:
                folder, worktree, r["decision"], cfg, pre or {}, unreviewed=unreviewed, kinds=kinds
            )
            if pre is None:
                signals = [f"preflight couldn't be read: {said.strip()[-300:]}"]
                kinds = ["unread"]
            entry = {
                "change": r["change"], "worktree": r["worktree"], "decision": r["decision"],
                "impact": read_impact(folder), "signals": signals, "signal_kinds": kinds,
                "overlaps": r["overlaps"],
                "intent": intent_parts(folder), **land_parts(folder, pre or {}, worktree, cfg),
                "build": bool(base) and build_due(worktree, base),
            }  # fmt: skip
            if excluded:
                left_out.append({**entry, "excluded": excluded})
            elif len(batch) >= cfg["land"]["batch"]:
                over.append(r["change"])
            else:
                batch.append(entry)
        clear = bool(batch) and not any(c["signals"] for c in batch)
        trunk = factory._base(root)

### Call 11

Command:
    grep -n "^def ready" -A40 plugins/factory/scripts/factory.py
Exit: 0
Output:
    7002-    order, left = [], sorted(ready, key=lambda r: r["change"])
    7003-    while left:
    7004-        names = [o["change"] for o in left]
    7005-        free = [r for r in left if not _waits(r, names)]
    7006-        pick = free[0] if free else left[0]  # a cycle: by id, and the overlaps say why
    7007-        order.append(pick)
    7008-        left.remove(pick)
    7009-    return order
    7010-
    7011-
    7012-# ---------------------------------------------------------------- landing, through sdlc's own code
    7013-#
    7014-# `/sdlc-factory:land` lands a batch of ready changes as a train: each one shipped and committed,
    7015-# stacked on the one before it, gated once at the tip, and closed, by `sdlc.py`'s own `ship` and
    7016-# `close`, never a copy of them (the train's own rebase stacks; `base` is `fresh`'s, before a run).
    7017-# The two plugins always release as one version, so the `sdlc.py` this runs is the one of
    7018-# its own version, beside it: the clone's, read in place, or the marketplace cache's. It is run,
    7019-# never imported, and only for landing. The batch's one gate passes itself when no change in it
    7020-# carries a risk signal (`land-check`), recorded on each change's commit as `Sdlc-Landed: by=auto`.
    7021-

### Call 12

Command:
    sed -n 1370,1390p tests/test_autopilot.py; grep -n "^def _run\b\|^def _run(" -A8 tests/test_autopilot.py; grep -n "frontmatter" tests/test_autopilot.py | head -3
Exit: 0
Output:
        `accept` before the train; one it refuses holds the change; `cases` and `run-cases` never
        run."""
        root, steps = _one_change(tmp_path, capsys, monkeypatch, list(HAPPY))
        monkeypatch.setattr(
            factory.landing,
            "_checks_now",
            lambda folder, tree: ([{"name": "has it", "command": "grep -q keep README.md"}], None),
        )
        _loop(root, capsys)
        assert _only(root)[1]["place"] == "landed"
        accepts = steps.ran("accept")
        assert len(accepts) == 1 and steps.log.index(accepts[0]) < steps.log.index(
            steps.ran("train", "--begin")[0]
        )
        assert not [a for _, a in steps.log if a[0] in ("cases", "run-cases")]


    def test_summary_names_every_call_and_no_machine(tmp_path, capsys, monkeypatch) -> None:
        """R22: the summary holds the run's time and cost, what landed, every call autopilot made and
    585:    import frontmatter as fm

### Call 13

Command:
    grep -n "_run\b\|def _run" tests/test_autopilot.py | head -3; sed -n 1,36p tests/test_autopilot.py | grep -n "import\|_run"
Exit: 0
Output:
    26:    _run,
    62:        code, out = _run(capsys, ap.cmd_autopilot, root, "run")
    116:            code, out = _run(capsys, call)
    10:from __future__ import annotations
    12:import json
    13:import re
    14:import shlex
    15:import subprocess
    16:from pathlib import Path
    18:import pytest
    19:from factory_helpers import (
    26:    _run,
    31:from train_driver import fake_claude

### Call 14

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "handed_back or not_done_stays or hands_back" 2>&1 | tail -25
Exit: 0
Output:
    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-1603/test_the_run_s_end_hands_back_0')
    capsys = <_pytest.capture.CaptureFixture object at 0x10b68ce30>
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x10b783560>

        def test_the_run_s_end_hands_back_a_held_change_it_missed(tmp_path, capsys, monkeypatch) -> None:
            """265: a held change whose `verdicts` read `done` but which the hold left at `stage: build`
            (its move refused) is moved to `stage: test` as the run ends, and its record says so."""
            root, steps, _ = _held_change(tmp_path, capsys, monkeypatch, list(HAPPY), refuse_test=1)
            name, mine, folder = _only(root)
            assert mine["place"] == "held" and "touches guarded paths" in mine["why"]
    >       assert len([a for _, a in steps.ran("stage") if a[2] == "test"]) == 2
    E       assert 0 == 2
    E        +  where 0 = len([])

    tests/test_autopilot.py:1427: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_a_held_ready_change_is_handed_back_at_stage_test
    FAILED tests/test_autopilot.py::test_the_run_s_end_hands_back_a_held_change_it_missed
    2 failed, 1 passed, 99 deselected in 15.44s

### Call 15

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    old='''def finish(main: Path, name: str, mine: dict, tree: Path, num: str) -> dict:
        """A change whose decision is in: held for any cause `hold_causes()` finds; else its open
        defaults and looks answered as autopilot, and set at `stage: test`, ready to land."""
        folder = tree / factory.work_rel(tree) / name
        causes = hold_causes(main, tree, folder, mine)
        if causes:
            return {"hold": "; ".join(causes)}
    '''
    new='''def finish(main: Path, name: str, mine: dict, tree: Path, num: str) -> dict:
        """A change whose decision is in: held for any cause `hold_causes()` finds, and handed back at
        `stage: test` for the person's landing as the supervisor's own step 3 does (265), whatever
        its decision; else its open defaults and looks answered as autopilot, and set at `stage:
        test`, ready to land."""
        folder = tree / factory.work_rel(tree) / name
        causes = hold_causes(main, tree, folder, mine)
        if causes:
            # The move's result is left out: a refused one is no cause, and `hand_back()` retries it.
            run_all(main, commands("finish", num=num), tree)
            return {"hold": "; ".join(causes)}
    '''
    assert old in s; s=s.replace(old,new)
    old='''def end_run(main: Path, state: dict) -> int:
        where = factory._slot_dir(main)
        if where:
            (where / AUTOPILOT_CANCEL).unlink(missing_ok=True)
    '''
    new='''def hand_back(main: Path, state: dict) -> None:
        """Each held change whose `verdicts` last read `done` and which is still at `stage: build`,
        moved to `stage: test` for the person's landing (265): the hold's own move, retried. It is
        still held: the run never lands it."""
        for name, mine in state["changes"].items():
            if mine["place"] != "held" or (mine.get("reading") or {}).get("next") != "done":
                continue
            tree = Path(mine["worktree"])
            intent = tree / factory.work_rel(tree) / name / "intent.md"
            if not intent.is_file():
                continue
            if factory.frontmatter(intent.read_text(encoding="utf-8")).get("stage") != "build":
                continue
            result = run_step(main, commands("finish", num=name.split("-")[0])[0], tree)
            if why := _failed(result):
                note(main, state, name, f"not handed back at stage: test: {why}")
            else:
                note(main, state, name, "handed back at stage: test, held for your landing")


    def end_run(main: Path, state: dict) -> int:
        where = factory._slot_dir(main)
        if where:
            (where / AUTOPILOT_CANCEL).unlink(missing_ok=True)
        hand_back(main, state)
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "handed_back or not_done_stays or hands_back" 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 99 deselected in 4.16s

### Call 16

Command:
    uv run --group dev pytest -q -n auto tests/test_autopilot.py 2>&1 | tail -4; sed -n 715,730p plugins/factory/README.md
Exit: 0
Output:
    ........................................................................ [ 70%]
    ..............................                                           [100%]
    102 passed in 32.97s
    since neither runs unattended; and a blocking call with no recommendation, or one recommending
    `upgrade to Tier 2`.

    **The budgets** are the script's, never a model's: review debt sums its calls' weights
    (`[autopilot.debt_weights]`), and change risk sums each landed change's signal kinds' weights
    (`[autopilot.risk_weights]`, from `land-check`'s `signal_kinds`), times `pushed` and `stacked`.
    Once either reaches its limit nothing new starts (no wave, no intent, no train) and what is in
    flight is taken on to `stage: test` and left there unlanded; once the dollar cap or the hours are
    spent, no agent session starts at all. `--begin` keeps a digest of every file of the code the
    run runs, wherever the plugin is read from, and the loop ends the run, starting nothing more, once
    one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.
    The run ends then, or when no candidate is left, or on a
    cancel, and writes `.sdlc/reports/autopilot/<started>/summary.md` beside `escalations.md`: how long
    it ran and what it cost, the register's count at the start and the end with what was filed and
    drained (and "The register grew faster than this run drained it" when more was filed), its goal,
    each wave's plan and what waits, what landed, what is mid-build and where, what is held and why,

### Call 17

Command:
    uv run --group dev ruff check plugins/factory/scripts/autopilot.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

### Call 18

Command:
    uv run --group dev pytest -q -n auto tests/test_autopilot.py tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 39%]
    ........................................................................ [ 78%]
    .......................................                                  [100%]
    183 passed in 26.76s

