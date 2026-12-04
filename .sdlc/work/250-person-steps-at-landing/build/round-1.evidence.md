# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3f136995-ddfd-44c7-908d-e20edee9bd29
Task: build

### Call 1

Command:
    ls .sdlc/work/250-person-steps-at-landing && cat .sdlc/work/250-person-steps-at-landing/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **A copy of the steps in the change's folder** (`person.md`, or a section beside `checks.md`). That would be a second record to keep in step with the reports, and a file beside `checks.md` invites an agent or `accept` to run it. The repor
    - **Steps written into `checks.md`.** `accept` and the train loop run every check there. A step is a person's, so it would be run unattended or fail the landing.
    - **A fourth (fifth) answer, "couldn't do a step".** The WAIT allows at most four answers, and `leave one out` already does this.
    - **Refusing (mending) a `- PERSON:` line that names no requirement or no who.** Tier 1 changes have no `R<n>`, and whether a sentence names a "who" is a judgment the script can't make. Only an empty answer is filtered, as `UNTESTABLE` does
    - **Reading only the newest builder report.** A rework report doesn't repeat what round 1 named, so a step would vanish. Reading every round of the run, deduplicated, keeps it.
    - **Holding the change in `hold_causes()`.** That would hold it before `stage: test`, so it never reaches the landing's dialog. Holding it in `land_batch()` beside `cases` keeps it ready for the person's landing.
    - **Telling the approver nothing.** It might then ESCALATE on a requirement it can't see tested, which is the failure the intent describes.

    ## Verification

    - `./check.sh` passes: ruff, the format check, the whole suite (the new tests R1–R12 included, and the unchanged `UNTESTABLE` tests), and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_factory_loop.py tests/test_land.py tests/test_prompts.py tests/test_autopilot.py -n auto` passes.
    - The person's: on a scratch host, build one Tier 1 change whose builder report carries a `- PERSON:` line, and run `/sdlc-factory:land`. The dialog should not approve itself, the preview should list `Person's steps:` under the change, and
    - The person's: this change touches the running plugin's own code, so autopilot holds it. Land it by hand after reading the diff.

    ?? .sdlc/work/250-person-steps-at-landing/
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17
    496f0eb Close 246-own-files-and-readable-escalations
    2cadb44 Ship stages only the change's own files, and an escalation always shows its reasons

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/250-person-steps-at-landing/plugins/factory && grep -n "UNTESTABLE_RE\|def early_lines\|def _rounds_at_depth\|def read_restarts\|def read_upgrade\|def build_round\|PROMPT_PARTS\|untestable" scripts/factory.py | head -80; echo ---; grep -n "untestable\|def early_stop\|def loop_state\|exhausted\|stuck" scripts/run_state.py | head -60
Exit: 0
Output:
    6099:        if untestable:
    6100:            prompt += " " + prompt_part("approve", "untestable", untestable="; ".join(untestable))
    6101:        if stuck or untestable:
    ---
    136:def loop_state(
    155:    exhausted = bool(last and last["complete"] and changes and kept)
    156:    exhausted = exhausted and last["round"] - first + 1 >= run["rounds"]
    157:    stuck, untestable = early_stop(folder, rounds, first)
    158:    exhausted = exhausted or bool(stuck or untestable)
    159:    decision, problem = factory.read_decision(folder, exhausted)
    166:    out.update(exhausted=False, stuck=stuck, untestable=untestable)
    301:    elif kept and not stuck and not untestable and last["round"] - first + 1 < run["rounds"]:
    304:        out["next"], out["round"], out["exhausted"] = "approve", last["round"], exhausted
    373:def early_stop(folder: Path, rounds: list[dict], first: int) -> tuple[list[str], list[str]]:
    375:    `stuck`, each `role: change` its arbiter kept that it kept in the round before too, when that
    377:    `untestable`, its builder report's `- UNTESTABLE:` lines. Each only once the round is complete
    388:    stuck = [f"{k['role']}: {k['change']}" for k in kept if (k["role"], k["change"]) in before]
    391:    untestable = [m.group(1) for m in map(factory.UNTESTABLE_RE.match, lines) if m]
    396:    untestable = [u for u in untestable if (u.split(":", 1)[0].split() or [""])[0] not in moved]
    397:    return stuck, untestable

### Call 3

Command:
    sed -n 130,175p scripts/run_state.py; echo ----; sed -n 290,310p scripts/run_state.py; sed -n 370,400p scripts/run_state.py; echo ----; sed -n 1630,1700p scripts/factory.py; echo ---; sed -n 290,302p scripts/factory.py
Exit: 0
Output:
            elif ch == "\\":
                escaped = True
            elif ch == "`" or command[i : i + 2] in ("$(", "<(", ">("):
                return True
            elif ch == "'" and not quote:
                quote = "'"
    ---
    PASS_TAG_RE = re.compile(r"^\[([a-z]+)\]\s*(.*)$")
    ROLE_PASS = {"security": "contract", "docs": "context"}
    # The arbiter's answer to each `CHANGE:` of a round, in `reviews/round-<N>/verified.md`: kept for
    # the builder, or dropped with why (after the last ` — `).
    VERIFIED = "verified.md"
    KEPT_RE = re.compile(r"^\s*- KEPT:\s*([a-z]+):\s*(.+?)\s*$")
    # A builder report's requirement no test the repo can run could show, `<requirement>: <why>`: once
    # its round is reviewed and verified, the run goes to the approver, never to another rework. An
    # empty answer (`none`, `n/a`, any case, a period or not) is no requirement, so it never matches.
    UNTESTABLE_RE = re.compile(r"^\s*- UNTESTABLE:\s*(?!\s*(?i:none|n/?a)\.?\s*$)(.+?)\s*$")
    DROPPED_RE = re.compile(r"^\s*- DROPPED:\s*([a-z]+):\s*(.+?)\s*$")
    DROP_WHY = " — "
    # An answer may open with its change's id, `C<n>`, as the arbitrate prompt numbers them

### Call 4

Command:
    sed -n 2300,2330p scripts/factory.py; sed -n 2410,2450p scripts/factory.py; echo ----; sed -n 5385,5420p scripts/factory.py; echo ---; sed -n 6085,6110p scripts/factory.py; cat prompts/approve.md
Exit: 0
Output:
    ## next-step

    Under `${reconsider}`, name the next step you'd take: a requirement to rewrite, a model to try, or an approach to change.

    ## exhausted

    The rounds ran out with changes still kept: say whether the approach should be reconsidered.

    ## undone

    For each unticked `- [ ]` item in notes.md, propose its disposition at landing: `- UNDONE: <the item's text, exactly> → seed: <a short title>` or `→ dropped: <why>`; an item starting `pre-existing:` may instead be filed as a bug, `→ bug: <s

    ## irreversible

    The diff touches irreversible paths ([review] irreversible on ${base}): ${touched}. A revert won't undo what they reach: for each, or each group, one `- RECOVER: <path or glob>: <the way back>` line, its command or `fix forward:` and what t

    ## autopilot

    This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in ${policy}, AGENTS.md or the invariant tests), say so on its own line, `-

### Call 5

Command:
    grep -n "SIGNAL_KINDS\|def land_parts\|def land_signals\|def land_question\|def land_shown\|def cmd_land_check\|def _checks_now" scripts/*.py; grep -n "cases" scripts/autopilot.py | head -30
Exit: 0
Output:
    scripts/autopilot.py:194:    kinds = {*factory.landing.SIGNAL_KINDS, *RISK_FACTORS}
    scripts/autopilot.py:195:    base_risk = {**{k: RISK_OTHER for k in factory.landing.SIGNAL_KINDS}, **RISK_WEIGHTS}
    scripts/landing.py:457:def land_parts(folder: Path, pre: dict, root: Path | None = None, cfg: dict | None = None) -> dict:
    scripts/landing.py:563:def land_shown(batch: list[dict]) -> str:
    scripts/landing.py:648:SIGNAL_KINDS = (
    scripts/landing.py:655:def land_signals(
    scripts/landing.py:673:    `kinds`, when given, gets each signal's kind (`SIGNAL_KINDS`) added, one for each string, in
    scripts/landing.py:782:def land_question(
    scripts/landing.py:844:def cmd_land_check(root: Path, idents: list[str]) -> int:
    scripts/landing.py:1104:def _checks_now(folder: Path, tree: Path) -> tuple[list[dict], str | None]:
    827:    `read_only_command()` refuses. Skills' cases, and what `land-check`
    1190:    `land-check` (a change it excludes, or one with skills' cases in scope, held), then `train
    1216:        if any(k == "cases" for k, _ in pairs):
    1217:            held[entry["change"]] = "skills' cases are in its scope: they never run unattended"

### Call 6

Command:
    sed -n 457,860p scripts/landing.py
Exit: 0
Output:
        )


    def cmd_land_check(root: Path, idents: list[str]) -> int:
        """The batch: the ready changes in `ready`'s order (or those named), at most `land.batch`, each
        with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
        whether it calls for the base branch's build (`build`, `build_due()`) and why any is left
        out, the question to ask (`land_question()`), the text the dialog shows beside it
        (`land_shown()`), and `clear`: true when no change in it has a signal, so
        the gate passes itself. Read-only."""
        cfg, warnings = factory.load_config(root)
        picked = [
            r
            for r in factory.ready(root)
            if not idents or any(factory.names_change(r["change"], i) for i in idents)
        ]
        batch, left_out, over = [], [], []
        for r in picked:
            worktree = Path(r["worktree"])
            folder = worktree / factory.work_rel(worktree) / r["change"]

### Call 7

Command:
    sed -n 860,960p scripts/landing.py; echo ----; sed -n 1185,1240p scripts/autopilot.py
Exit: 0
Output:
            return {"held": held, "landed": [], "results": results, "kinds": kinds}
        begin = run_step(main, ["train", "--begin", *[n.split("-")[0] for n in batch], "--by",
                                "autopilot"], main)  # fmt: skip
        results.append(begin)
        if why := _failed(begin):
            return {"held": {**held, **dict.fromkeys(batch, f"train --begin: {why}")},
                    "landed": [], "results": results, "kinds": kinds}  # fmt: skip
        ran = run_step(main, list(TRAIN_COMMANDS["run"]), main)
        results.append(ran)
        run_out = ran["out"] or {}
        landed = list(run_out.get("landed") or [])
        for e in run_out.get("ejected") or []:
            held[e["change"]] = f"ejected by the train: {e.get('reason')}"
        stopped = run_out.get("stopped")
        if stopped:
            results.append(run_step(main, list(TRAIN_COMMANDS["stop"]), main))
            for name in batch:
                if name not in landed and name not in held:
                    held[name] = f"the train stopped at {stopped.get('next')}: {stopped.get('reason')}"
        return {"held": held, "landed": landed, "results": results, "kinds": kinds,

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/250-person-steps-at-landing && grep -n "def test_an_untestable_requirement_escalates_after_its_round\|def test_an_empty_untestable_answer_is_no_requirement\|def test_an_untestable_line_for_a_moved" tests/test_factory_loop.py; grep -n "def test_every_signal_has_a_kind\|cases.*held\|def test.*cases.*hold\|def test_autopilot.*land" tests/test_autopilot.py | head; grep -n "approve" tests/test_prompts.py | head -40; ls tests/prompts | grep approve
Exit: 0
Output:
    347:    "approve-defaults-bare": lambda c: _approve_defaults(c, bare=True),
    348:    "approve-defaults-sensitive": lambda c: _approve_defaults(
    351:    "approve-defaults-closes": _approve_defaults_closes,
    352:    "approve-irreversible": _approve_irreversible,
    355:    "mend-approver": lambda c: _mend(c, "approver"),
    375:    # 216 R20: under autopilot alone, the spec-writer, builder and approver are asked for the
    380:    "approve-autopilot": lambda c: _autopilot(
    381:        c, "approve", _reviewed(2, next="approve"), "approver"
    approve-autopilot.txt
    approve-defaults-bare.txt
    approve-defaults-closes.txt
    approve-defaults-sensitive.txt
    approve-defaults.txt
    approve-exhausted.txt
    approve-irreversible.txt
    approve-stuck.txt
    approve-untestable.txt
    approve-upgraded.txt
    approve.txt
    mend-approver.txt

### Call 9

Command:
    sed -n 1200,1300p tests/test_factory_loop.py; sed -n 1715,1760p tests/test_factory_loop.py; grep -n "regenerat\|RECORD\|update.*golden\|SDLC_RECORD" tests/test_prompts.py | head
Exit: 0
Output:
        """246 R12: an ESCALATE whose only reason sits where no reader looks is a stop, `NO_REASON`,
        the approver's to mend once a round; with that mend spent, the way is `rerun`, never
        `done`."""
        root = _change(tmp_path)
        folder = _approved_once(
            root, "DECISION: ESCALATE\n\nThe page reads oddly.\n\n> - ESCALATED: look: at 390px\n"
        )
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
        assert factory.NO_REASON in out["problems"], out["problems"]
        (folder / factory.MENDED).parent.mkdir(parents=True, exist_ok=True)
        (folder / factory.MENDED).write_text("approver 1\n", encoding="utf-8")
        out = _verdicts(root, capsys)
    6:(`SDLC_RECORD_PROMPTS=1`), and the golden test runs against any copy of the script named by
    29:RECORDED = Path(__file__).resolve().parent / "prompts"
    406:    path = RECORDED / f"{name}.txt"
    407:    if os.environ.get("SDLC_RECORD_PROMPTS"):
    415:    assert sorted(p.stem for p in RECORDED.glob("*.txt")) == sorted(CASES)
    611:        assert told == (RECORDED / f"{name}.txt").read_text(encoding="utf-8")
    623:    assert told == (RECORDED / "build.txt").read_text(encoding="utf-8")

### Call 10

Command:
    grep -n "^def _change\|^def _build_report\|^def _round\|^def _verified\|^def _verdicts\|^def _move_run\|^def _review\b\|^def _review(" tests/test_factory_loop.py; grep -n "^def \|^from\|^import" tests/test_land.py | head -80
Exit: 0
Output:
    1304:def test_the_landings_resolutions_are_the_ones_sdlc_reads(tmp_path) -> None:
    1324:def _gated(tmp_path: Path) -> Path:
    1334:def _verdict(role: str, verdict: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    1341:def test_a_landing_resolution_counts_until_its_review_passes(tmp_path, capsys) -> None:
    1387:def test_a_resolution_the_build_reviewed_is_no_signal_and_one_after_it_is(tmp_path, capsys) -> None:
    1424:def test_an_auto_landing_never_closes_over_a_resolution_no_review_passed(tmp_path, capsys) -> None:
    1451:def test_factory_accept_records_sdlc_accepts_verdict(tmp_path, capsys) -> None:
    1486:def _ledger_rows(tree: Path) -> list[dict]:
    1494:def test_accept_vouches_for_its_record_and_refuses_one_it_didnt_write(tmp_path, capsys) -> None:
    1519:def test_a_record_forged_while_accept_ran_is_never_appended_to(tmp_path, capsys) -> None:
    1543:def _forge(path: Path, head: str, build: str) -> None:
    1554:def test_land_refuses_a_hand_written_record(tmp_path, capsys, record) -> None:
    1578:def test_factory_cases_writes_the_note_ship_reads_or_stops(tmp_path, capsys, monkeypatch) -> None:
    1631:def test_factory_cases_skip_writes_why_and_runs_nothing(tmp_path, capsys, monkeypatch) -> None:
    1651:def _a_failed_run(root: Path, name: str = "cases-2026-11-18-1") -> str:
    1667:def test_a_failed_case_is_a_signal_not_a_refusal(tmp_path, capsys, monkeypatch) -> None:
    1719:def test_accept_and_cases_record_their_landing_step(tmp_path, capsys, monkeypatch) -> None:
    1750:def test_land_refuses_a_change_whose_checks_or_cases_havent_run(
    1792:def test_a_landing_carries_drops_and_confirms_once(tmp_path, capsys) -> None:
    1860:def test_a_carried_note_keeps_its_continuation_lines(tmp_path, capsys) -> None:

### Call 11

Command:
    sed -n 141,186p tests/test_land.py; sed -n 405,550p tests/test_land.py; sed -n 577,606p tests/test_land.py; sed -n 681,762p tests/test_land.py
Exit: 0
Output:
            [_entry("001-a", assumed=[{"id": "D1", "text": "t"}])], "main"
        )
        assert "its assumed decisions confirmed as shown," in decided and "undone" not in decided
        assert "recover" not in decided
        # 217 R7: on a base with no check, the question says the tip isn't gated, and why.
        ungated = factory.landing.land_question([_entry("001-a")], "main", gated=False)
        assert ungated == (
            "Land 1 change in this order, 001-a, each shipped with its approver's impact, "
            "committed, stacked in this order on main, not gated, since main names no [commands] "
            "check (a conflict resolved by one landing agent and reviewed again), brought up to date "
            "as often as main moves while landing, up to 3 times, and closed in order, pushed as "
            "git.push says? (yes / yes, with a fix / leave one out / no)"
        )
        assert factory.landing.land_question([_entry("001-a")], "main", gated=True) == (
            factory.landing.land_question([_entry("001-a")], "main")
        ), "gated by default"


    @needs_uv
    @pytest.mark.parametrize("check", [None, "true"], ids=["no-check", "check"])

### Call 12

Command:
    sed -n 240,330p tests/test_autopilot.py; grep -n "land_batch" tests/test_autopilot.py | head
Exit: 0
Output:
        """R26: each landed change's kinds at their weights, each kind once, `impact` at 3 only for a
        major, times `pushed` when pushed and `stacked` when stacked; a change not landed adds none."""
        signals = [["sensitive", "touches sensitive paths: a"], ["cases", "c1"], ["cases", "c2"],
                   ["impact", "decision.md proposes no `- IMPACT:`"]]  # fmt: skip
        changes = {
            "008-a": {"place": "landed", "signals": signals},
            "009-b": {"place": "landed", "signals": signals, "pushed": True},
            "010-c": {"place": "landed", "signals": signals, "stacked": True},
            "011-d": {"place": "landed", "signals": [["impact", "impact: major"]], "pushed": True,
                      "stacked": True},
            "012-e": {"place": "ready", "signals": signals},
        }  # fmt: skip
        risk = ap.change_risk({"config": _config(), "changes": changes})
        one = 3 + 1 + 1  # sensitive, cases once, impact not major
        assert risk["by_change"] == {"008-a": one, "009-b": one * 2, "010-c": one * 1.5,
                                     "011-d": 3 * 2 * 1.5}  # fmt: skip
        assert risk["spent"] == one + one * 2 + one * 1.5 + 9 and risk["limit"] == 30


    508:    assert state["config"]["land_batch"] == 5, "land.batch fixed at --begin"

### Call 13

Command:
    grep -rn "they never run unattended\|land_batch(" tests/*.py | head; grep -n "UNTESTABLE\|untestable" plugins/factory/agents/builder.md plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md plugins/factory/README.md | head -40
Exit: 0
Output:
    plugins/factory/agents/builder.md:190:service the repo can't start) gets one line, `- UNTESTABLE: R<n>: <why>`. Once its round is
    plugins/factory/agents/builder.md:193:When every requirement has its test, write no such line; `- UNTESTABLE: none` is read as none.
    plugins/factory/agents/builder.md:199:`- UNTESTABLE:` line for it. On the person's `move` answer the script moves the requirement to the
    plugins/factory/agents/builder.md:200:spec's Verification, and you are resumed with the answer; on `keep`, write the `- UNTESTABLE:`
    plugins/factory/agents/builder.md:202:`- UNTESTABLE: R<n>: <why>` line above.
    plugins/factory/skills/build/SKILL.md:482:     `untestable`, the approver is told which, and asked whether the approach should be
    plugins/factory/README.md:256:  report says a requirement can't be tested (`- UNTESTABLE: R<n>: <why>`, `untestable`; `none` or
    plugins/factory/README.md:260:  afresh. A Tier 2 requirement the builder finds untestable in the round it was started for
    plugins/factory/README.md:264:  `move R<n> to Verification` and second `keep R<n>`, and writes no `- UNTESTABLE:` line for it.
    plugins/factory/README.md:269:  with your answer. `keep R<n>`, a later round's untestable requirement, and a Tier 1's still go
    plugins/factory/README.md:270:  to the approver and escalate as above; a `- UNTESTABLE:` line for a requirement already moved
    plugins/factory/README.md:481:                                stopped early, its - STUCK: and - UNTESTABLE: lines; removed by
    plugins/factory/README.md:485:                                - STUCK: and - UNTESTABLE: lines when the run stopped early;

### Call 14

Command:
    grep -n "^def _\|^NAME\|^from\|^import\|^factory" tests/test_factory_loop.py | head -50
Exit: 0
Output:
    8:from __future__ import annotations
    10:import copy
    11:import inspect
    12:import re
    13:from pathlib import Path
    15:import pytest
    16:from factory_helpers import (
    288:def _stopped(root: Path) -> Path:
    754:def _two_rounds(root: Path) -> Path:
    818:def _nits(root: Path, n: int, role: str, *nits: str) -> None:
    824:def _reworked(root: Path, *nits: str) -> Path:
    834:def _rows(folder: Path) -> list[tuple]:
    877:def _carried_rounds(root: Path) -> list[dict]:
    903:def _nit_rows(rounds: list[dict]) -> list[tuple]:
    1192:def _kept_again(root: Path, rounds: int = 2, change: str = "src/a.py:1: rename a") -> Path:
    1573:def _move_run(tmp_path: Path, ledger: str | None = MOVE_LINE, spec: str = MOVE_SPEC) -> Path:
    1584:def _move(root, capsys) -> tuple[int, dict]:
    1739:def _approved_once(root: Path, decision: str) -> Path:

### Call 15

Command:
    sed -n 16,40p tests/test_factory_loop.py; grep -n "^def _change\|^def _build_report\|^def _round\b\|^def _round(\|^def _verified\|^def _verdicts\|^def _review(" -A14 tests/factory_helpers.py | head -120
Exit: 0
Output:
    129-
    130-
    131-def _main_moves(root: Path, *names: str) -> None:
    132-    """A commit on `main` for each name, adding that file, then back on the change's branch."""
    --
    144:def _verdicts(root, capsys, head=None) -> dict:
    145-    return _run(capsys, factory.cmd_verdicts, root, "008", head)[1]
    146-
    147-
    148-# ---------------------------------------------------------------- the stop record (085)
    149-
    150-
    151-def _record(root, capsys, head: str) -> tuple[int, dict]:
    152-    return _run(capsys, factory.cmd_verdicts, root, "008", head, True)
    153-
    154-
    155-def _head(root: Path) -> str:
    156-    return _git(root, "rev-parse", "--short", "HEAD")
    157-
    158-

### Call 16

Command:
    uv run --group dev pytest -q tests/test_factory_loop.py -k "person" 2>&1 | tail -15
Exit: 0
Output:
            """250 R4: `verdicts` prints the run's steps as `person`; a step alone exhausts nothing."""
            root = _change(tmp_path)
            _build_report(root, 1, "- PERSON: R4: run the paid eval suite, the maintainer\n")
            _round(root, 1)
            out = _verdicts(root, capsys)
    >       assert out["person"] == ["R4: run the paid eval suite, the maintainer"], out
                   ^^^^^^^^^^^^^
    E       KeyError: 'person'

    tests/test_factory_loop.py:1788: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_an_empty_person_answer_is_no_step - A...
    FAILED tests/test_factory_loop.py::test_person_steps_read_the_run_s_builder_reports
    FAILED tests/test_factory_loop.py::test_verdicts_lists_person_steps - KeyErro...
    3 failed, 10 passed, 105 deselected in 2.20s

### Call 17

Command:
    cd <path-to-clone>/.claude/worktrees/250-person-steps-at-landing/plugins/factory/scripts && python3 - <<'EOF'
    from pathlib import Path
    p = Path("factory.py"); t = p.read_text()
    old = 'UNTESTABLE_RE = re.compile(r"^\\s*- UNTESTABLE:\\s*(?!\\s*(?i:none|n/?a)\\.?\\s*$)(.+?)\\s*$")\n'
    assert old in t
    new = old + '''# A builder report's step for a person at the landing, `<what, who runs it>` (250): it sends the
    # run nowhere, and the landing shows it for the person to run or confirm (`person_steps()`). An
    # empty answer is no step, as for `UNTESTABLE_RE`.
    PERSON_RE = re.compile(r"^\\s*- PERSON:\\s*(?!\\s*(?i:none|n/?a)\\.?\\s*$)(.+?)\\s*$")
    '''
    t = t.replace(old, new)
    old2 = '''def build_round(folder: Path) -> int:
        """The newest builder report's round, `build/round-<N>.md`; 0 before the first."""
        names = [p.stem[6:] for p in (folder / "build").glob("round-*.md")]
        return max((int(n) for n in names if n.isdigit()), default=0)
    '''
    assert old2 in t
    new2 = old2 + '''

    def person_steps(folder: Path) -> list[str]:
        """The person's steps the current run's builder reports name (`PERSON_RE`), each once by its
        whitespace collapsed, in round then line order: from `build/round-<N>.md` alone, N from the
        run's first round (the newer of the newest restart's and the upgrade's, as
        `_rounds_at_depth()` reads them) to the newest; an earlier run's were sent back with its code,
        and a gate's or a landing's record is no builder report (250 R2)."""
        restarts, upgrade = read_restarts(folder)[0], read_upgrade(folder)[0]
        first = max([1] + [r["round"] for r in restarts[-1:]] + ([upgrade["round"]] if upgrade else []))
        steps: list[str] = []
        for n in range(first, build_round(folder) + 1):
            path = folder / "build" / f"round-{n}.md"
            lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
            for m in filter(None, map(PERSON_RE.match, lines)):
                step = " ".join(m.group(1).split())
                if step not in steps:
                    steps.append(step)
        return steps
    '''
    t = t.replace(old2, new2)
    p.write_text(t)
    q = Path("run_state.py"); s = q.read_text()
    old3 = '    out.update(exhausted=False, stuck=stuck, untestable=untestable)\n'
    assert old3 in s
    s = s.replace(old3, old3 + '    out["person"] = factory.person_steps(folder)\n')
    q.write_text(s)
    EOF
    cd ../../.. && uv run --group dev pytest -q tests/test_factory_loop.py -k "person or untestable" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ................                                                         [100%]
    16 passed, 102 deselected in 3.76s

### Call 18

Command:
    grep -rn '"untestable"' tests/*.py | grep -v "out\[\"untestable\"\]" | head; grep -n "untestable" plugins/factory/scripts/factory.py | sed -n 1,40p | grep -n "3412\|docstring" ; sed -n 3405,3420p plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_factory_loop.py:1472:    assert (got["stuck"], got["untestable"]) == (["code: src/a.py:1: rename a"], [])
    tests/test_factory_loop.py:1474:    root = _change(tmp_path / "untestable")
    tests/test_factory_loop.py:1480:    assert (got["stuck"], got["untestable"]) == ([], [line])
    tests/test_factory_loop.py:1484:    assert out["next"] == "approve" and _fields(root)["stuck"] == [] == _fields(root)["untestable"]
            took = datetime.strptime(now, fmt) - datetime.strptime(old["since"], fmt)
            row = {"step": old["step"], "round": old["round"],
                   "seconds": max(0.0, took.total_seconds()), "since": old["since"]}  # fmt: skip
            with (folder / LAND_TIMES).open("a", encoding="utf-8", newline="\n") as f:
                f.write(json.dumps(row) + "\n")
        path.write_text(land_step_text(out, since, after, problems), encoding="utf-8", newline="\n")


    # A stopped run's record (`STOPPED_RE` reads its line): here, above `verdicts`, whose help names it.
    STOPPED = Path("runs") / "stopped.md"


    def cmd_verdicts(
        root: Path, ident: str, head: str | None, record: bool = False, now: datetime | None = None
    ) -> int:
        """The review rounds and the decision so far, and the step the loop takes next:

### Call 19

Command:
    sed -n 3420,3450p plugins/factory/scripts/factory.py
Exit: 0
Output:
          gate is green or the base branch names none (`gate` null, `gate_why`).
        - `arbitrate`: run the arbiter on `round`'s changes, before any rework.
        - `rework`: resume the builder with `round`'s kept changes; its report is
          `build/round-<round+1>.md`. Never when the round stopped the run early (`early_stop()`):
          `stuck`, the changes its arbiter kept two rounds running, or `untestable`, the requirements
          its builder report says no test can show.
        - `approve`: carry what's unresolved to notes.md and run the approver; `exhausted` when the
          rounds ran out with changes kept or the run stopped early, and the approver must escalate.
        - `decide`: a blocking decision in `decisions.md` is waiting for the person (`pending`).
        - `upgrade`: the person answered `upgrading`, a blocking decision, `upgrade to Tier 2`, on a
          Tier 1 change: run `upgrade`. A record left with the tier still 1 names it again, to finish.
        - `spec`: an upgraded change (`upgraded`) owes its spec before round `round` builds: draft it
          and ask for it, `written` true once `spec.md` is no longer its scaffold. At `stage: build`,
          `build` at that round, the builder resumed.
        - `done`: the decision is in.
        - `stop`: a problem, or `HEAD` moved: an agent committed, which none may.

        What has been built and what has been reviewed are compared by round: a builder report newer
        than the last complete review round is always reviewed, whether it came from a rework or from
        an answer the person gave, so no build reaches the approver unreviewed.

### Call 20

Command:
    sed -n 190,215p tests/test_prompts.py; sed -n 395,420p tests/test_prompts.py; grep -n "def _reviewed" -A20 tests/test_prompts.py
Exit: 0
Output:
    157-    """A state at round `rnd`, every round before it reviewed by every reviewer in `REVIEWS`."""
    158-    rounds = [{"round": r, "reviews": REVIEWS, "verified": KEPT} for r in range(1, rnd + 1)]
    159-    return _state(round=rnd, rounds=rounds, **over)
    160-
    161-
    162-def _spec_revise(c: Case) -> str:
    163-    c.write(
    164-        "decisions.md", "# Decisions\n\n- [x] R1 (person, revise): drop R3, it's out of scope\n"
    165-    )
    166-    return c.task(_state(next="spec"), "spec", "spec-writer", revise="R1")
    167-
    168-
    169-def _restart(c: Case, reconsider: bool, words: bool) -> str:
    170-    tail = (
    171-        "\n## Reconsider the approach\n\nTry a queue.\n\n## Notes\n\nOld.\n" if reconsider else ""
    172-    )
    173-    c.write("decision-1.md", f"DECISION: ESCALATE\n- LOOK: the queue\n{tail}")
    174-    c.write("decisions.md", "# Decisions\n\n- [x] R2 (person, restart): keep the old table\n")
    175-    restart = {"round": 3, "archive": "decision-1.md", "words": "R2" if words else None}
    176-    return c.task(_state(round=3, restart=restart), "build", "builder")

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_prompts.py"); t = p.read_text()
    old = '    "approve-untestable": lambda c: _approve(c, untestable=["R4: judged by eye"]),\n'
    assert old in t
    t = t.replace(old, old + '    "approve-person": lambda c: _approve(\n        c, person=["R4: run the paid eval suite, the maintainer", "upload the logo, the person"]\n    ),\n')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -5
Exit: 0
Output:
    tests/test_prompts.py:418: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[approve-person]
    FAILED tests/test_prompts.py::test_every_recorded_copy_is_a_case - AssertionE...
    2 failed, 73 passed in 1.61s

### Call 22

Command:
    cd <path-to-clone>/.claude/worktrees/250-person-steps-at-landing/plugins/factory && python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/factory.py"); t = p.read_text()
    old = '"untestable": "untestable", "next-step": "reconsider", "exhausted": "",'
    assert old in t
    t = t.replace(old, '"untestable": "untestable", "person": "person", "next-step": "reconsider",\n                    "exhausted": "",')
    old2 = '''        elif state["exhausted"]:
                prompt += " " + prompt_part("approve", "exhausted")
    '''
    assert old2 in t
    t = t.replace(old2, old2 + '''        if person := state.get("person") or []:
                prompt += " " + prompt_part("approve", "person", person="; ".join(person))
    ''')
    p.write_text(t)
    a = Path("prompts/approve.md"); s = a.read_text()
    old3 = "## next-step\n"
    s = s.replace(old3, """## person

    The builder names these as steps for a person at the landing, never an agent's: ${person}. Judge the rest of the change as if each is done there; if one stands in for a test the repo could run, ESCALATE and say so.

    """ + old3)
    a.write_text(s)
    EOF
    sed -n 5418,5430p scripts/factory.py
Exit: 0
Output:
        for name, parts in {
            "common": {"head": "rel root", "check": "script ident", "land-diff": "fork base",
                       "weigh": "ids", "weigh-no-confirm": "ids why", "weigh-bare": "ids"},
            "spec": {"draft": "", "upgraded": "round decision question answer before",
                     "revise": "words", "recheck": "", "autopilot": "policy"},
            "build": {"first": "", "restart": "before rel archive round", "restart-words": "words",
                      "upgraded": "decision answer round rel", "autopilot": "policy"},
            "fix": {"main": "round rel"},
            "review": {"main": "round", "upgraded": "decision", "reworked": "reworked kept settled",
                       "raise-again": "", "handed": "handed", "earlier": "before nits"},
            "arbitrate": {"main": "round", "counts": "untouched repeats settled"},
            "rework": {"main": "round rel verified", "handed": ""},
            "approve": {"main": "", "upgraded": "round decision", "stuck": "round before stuck",

### Call 23

Command:
    cd <path-to-clone>/.claude/worktrees/250-person-steps-at-landing && SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q "tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[approve-person]" 2>&1 | tail -1; git status --short tests/prompts; cat tests/prompts/approve-person.txt | head -c 1500; echo; uv run --group dev pytest -q tests/test_prompts.py 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.11s
    ?? tests/prompts/approve-person.txt
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Decide. The builder names these as steps for a person at the landing, never an agent's: R4: run the paid eval suite, the maintainer; upload the logo, the person. Judge the rest
    75 passed in 1.59s

### Call 24

Command:
    grep -n "^RUN_STEPS" -A6 plugins/factory/scripts/*.py; sed -n 889,907p tests/test_land.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py-2695-    "gate": (("gate", "{change}", "--land"),),
    def test_a_risky_change_is_never_landed_by_auto_whatever_the_skill_says(tmp_path, capsys) -> None:
        """The gate's rule is the script's: `land --by auto` on a change with a risk signal (here the
        approver escalated) is refused before anything is written, and the person's yes lands it."""
        root = _repo(tmp_path)
        tree = _ready(root, "risky", "risky's one")
        folder = tree / ".sdlc" / "work" / tree.name
        (folder / "decision.md").write_text(
            "DECISION: ESCALATE\n\nA call for the person.\n\n- IMPACT: minor — a test change\n",
            encoding="utf-8",
        )
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and "the approver escalated" in out["refusals"][0]
        assert _git(tree, "log", "-1", "--format=%s") == "init", "nothing committed"
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert "Sdlc-Landed: by=person" in _git(tree, "log", "-1", "--format=%B")


    @needs_uv

### Call 25

Command:
    sed -n 2680,2710p plugins/factory/scripts/landing.py
Exit: 0
Output:
    RUN_STEPS = {
        "commit": (("land", "{change}", "--by", "{by}"),),
        "stack": (("resolve", "{change}", "--onto", "{onto}"),),
        "resolve": (
            ("agent", "{change}", "--task", "train-resolve"), ("resolve", "{change}", "--continue"),
        ),
        "gate": (("gate", "{change}", "--land"),),
        "build": (("gate", "{change}", "--land", "--build"),),
        "eject": (("train", "--eject", "{change}"),),
        "accept": (("accept", "{change}"),),
        "checks": (("agent", "{change}", "--task", "land-checks"),),
        "review": (("agent", "{change}", "--task", "land-review", "--role", "{role}"),),
        "arbitrate": (("agent", "{change}", "--task", "land-arbitrate"),),
        "mend": (("agent", "{change}", "--task", "land-mend", "--role", "{role}"),),
        "fix": (
            ("land-fix", "{change}", "--ask", "{ask}"), ("agent", "{change}", "--task", "land-fix"),
            ("land-fix", "{change}", "--commit"),
        ),
        "close": (("land", "{change}", "--close"),),
    }  # fmt: skip

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py"); t = p.read_text()
    anchor = "@needs_uv\n@pytest.mark.parametrize(\"check\", [None, \"true\"], ids=[\"no-check\", \"check\"])"
    assert t.count(anchor) == 1
    new = '''STEP = "R4: run the paid eval suite and check it passes, the maintainer"


    def _stepped(root: Path, slug: str) -> Path:
        """A ready change whose round-1 builder report names a person's step (250)."""
        tree = _ready(root, slug, f"{slug}'s one")
        (_folder(tree) / "build" / "round-1.md").write_text(
            f"Built.\\n\\n- PERSON: {STEP}\\n", encoding="utf-8"
        )
        return tree


    @needs_uv
    def test_land_check_carries_person_steps(tmp_path, capsys) -> None:
        """250 R7: each batch entry carries its person's steps, read from its builder reports, and
        an entry with none an empty list; the dialog lists them right after its checks (R9)."""
        root = _repo(tmp_path)
        stepped, plain = _stepped(root, "stepped"), _ready(root, "plain", "plain's one")
        (_folder(stepped) / "checks.md").write_text(CHECKS, encoding="utf-8")
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        by = {c["change"]: c for c in batch["batch"]}
        assert by[stepped.name]["person"] == [STEP] and by[plain.name]["person"] == []
        assert f"  Acceptance checks:\\n  - It runs: true\\n  Person's steps:\\n  - {STEP}" in batch["shown"]
        assert batch["shown"].count("Person's steps") == 1, batch["shown"]


    @needs_uv
    def test_a_person_step_keeps_the_batch_from_clearing(tmp_path, capsys) -> None:
        """250 R8: a person's step is a signal of its own kind, so the batch is never clear and `land
        --by auto` refuses it; the person's yes lands it."""
        root = _repo(tmp_path)
        tree = _stepped(root, "stepped")
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        entry = batch["batch"][0]
        assert entry["signal_kinds"] == ["person"], entry["signals"]
        assert entry["signals"] == ["person's steps to run or confirm: 1"]
        assert batch["clear"] is False
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and "person's steps to run or confirm" in out["refusals"][0], out
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out


    def test_the_landing_question_names_person_steps() -> None:
        """250 R9: the clause for person's steps comes right after the checks', only when a change
        has one; the four answers stay."""
        check = {"name": "x", "command": "true"}
        asked = factory.landing.land_question(
            [_entry("001-a", checks=[check], person=[STEP]), _entry("002-b")], "main"
        )
        assert (
            "its acceptance checks run as shown, and again as stacked, its person's steps run or "
            "confirmed by you as shown, committed"
        ) in asked, asked
        alone = factory.landing.land_question([_entry("001-a", person=[STEP])], "main")
        assert "impact, its person's steps run or confirmed by you as shown, committed" in alone
        for q in (asked, alone):
            assert q.endswith("(yes / yes, with a fix / leave one out / no)")
        for none in ([_entry("001-a")], [_entry("001-a", person=[])]):
            assert "person's steps" not in factory.landing.land_question(none, "main")


    @needs_uv
    def test_a_person_step_is_never_an_acceptance_check(tmp_path, capsys) -> None:
        """250 R10: a step is never a check: not among `checks`, not run by `accept` or the loop, no
        `command`, and the train's steps are the ones they were."""
        root = _repo(tmp_path)
        tree = _stepped(root, "stepped")
        folder = _folder(tree)
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        entry = batch["batch"][0]
        assert entry["checks"] == [] and entry["person"] == [STEP]
        assert not any("acceptance checks" in s for s in entry["signals"]), entry["signals"]
        assert factory.landing._checks_now(folder, tree)[0] == []
        assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["question"]
        assert set(factory.landing.RUN_STEPS) == {
            "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
            "arbitrate", "mend", "fix", "close",
        }  # fmt: skip


    '''
    t = t.replace(anchor, new + anchor)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_land.py -k "person" 2>&1 | tail -6
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_land_check_carries_person_steps - KeyError: '...
    FAILED tests/test_land.py::test_a_person_step_keeps_the_batch_from_clearing
    FAILED tests/test_land.py::test_the_landing_question_names_person_steps - Ass...
    FAILED tests/test_land.py::test_a_person_step_is_never_an_acceptance_check - ...
    4 failed, 3 passed, 106 deselected in 8.70s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_land.py -k "person_step_keeps or never_an_acceptance" 2>&1 | grep -E "^E " | head
Exit: 0
Output:
    E       AssertionError: []
    E       assert [] == ['person']
    E
    E         Right contains one more item: 'person'
    E         Use -v to get more diff
    E       KeyError: 'person'

### Call 28

Command:
    cd <path-to-clone>/.claude/worktrees/250-person-steps-at-landing/plugins/factory/scripts && python3 - <<'EOF'
    from pathlib import Path
    p = Path("landing.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    # land_parts
    rep('''                   for c in (pre.get("checks") or {}).get("checks") or []],
            "cases":''', '''                   for c in (pre.get("checks") or {}).get("checks") or []],
            "person": factory.person_steps(folder),
            "cases":''')
    rep('''    """What the batch's yes approves for change `folder`, each part empty when it has none: its
        acceptance checks, its skills' cases''', '''    """What the batch's yes approves for change `folder`, each part empty when it has none: its
        acceptance checks, its person's steps (`factory.person_steps()`, never a check), its skills'
        cases''')
    # SIGNAL_KINDS
    rep('''"settled", "resolved", "fixed", "unreviewed", "auto_off", "undone", "checks", "cases", "nits",
        "unread",''', '''"settled", "resolved", "fixed", "unreviewed", "auto_off", "undone", "checks", "person",
        "cases", "nits", "unread",''')
    # land_signals
    rep('''        add("checks", f"acceptance checks to run: {n}")
    ''', '''        add("checks", f"acceptance checks to run: {n}")
        if n := len(parts["person"]):
            add("person", f"person's steps to run or confirm: {n}")
    ''')
    # land_shown
    rep('''        lines += listed("Acceptance checks", [f"{k['name']}: {k['command']}" for k in c["checks"]])
    ''', '''        lines += listed("Acceptance checks", [f"{k['name']}: {k['command']}" for k in c["checks"]])
            lines += listed("Person's steps", c.get("person") or [])
    ''')
    rep('''    has: its checks, its cases and their cap,''', '''    has: its checks, its person's steps, its cases and their cap,''')
    # land_question
    rep('''        parts.append("its acceptance checks run as shown, and again as stacked")
    ''', '''        parts.append("its acceptance checks run as shown, and again as stacked")
        if any(c.get("person") for c in batch):
            parts.append("its person's steps run or confirmed by you as shown")
    ''')
    rep('''    """The batch's question, worded here so the skill never words its own: a clause for the checks
        (run as shown, and again as stacked), the cases,''', '''    """The batch's question, worded here so the skill never words its own: a clause for the checks
        (run as shown, and again as stacked), the person's steps (run or confirmed by the person),
        the cases,''')
    p.write_text(t)
    EOF
    cd ../../.. && uv run --group dev pytest -q tests/test_land.py -k "person or question or shows or signal" 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................                                                 [100%]
    24 passed, 89 deselected in 30.03s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k every_signal 2>&1 | grep -E "^E " | head -3; grep -n "^def run_step\|^def _failed\|^def commands" -A12 plugins/factory/scripts/autopilot.py | head -60; grep -n "^def _change\|^def _config\|^ap =\|^def _state" -A8 tests/test_autopilot.py | head -50
Exit: 0
Output:
    694-def run_all(main: Path, argvs: list[list[str]], cwd: Path, together: bool = False) -> list[dict]:
    34:ap = factory.autopilot
    35-
    36-
    37-def _common(root: Path) -> Path:
    38-    return Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    39-
    40-
    41-@pytest.fixture
    42-def no_env(monkeypatch):
    --
    227:def _config(**over) -> dict:
    228-    cfg = dict(ap.CONFIG)
    229-    cfg["debt_weights"] = dict(ap.DEBT_WEIGHTS)
    230-    base = {k: ap.RISK_OTHER for k in factory.landing.SIGNAL_KINDS}
    231-    cfg["risk_weights"] = {**base, **ap.RISK_WEIGHTS, **ap.RISK_FACTORS}
    232-    cfg["guards"] = []
    233-    return {**cfg, **over}
    234-
    235-

### Call 30

Command:
    grep -n "^def work_rel" -A8 plugins/factory/scripts/factory.py; grep -n "^TRAIN_COMMANDS" -A5 plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    967:def work_rel(root: Path) -> str:
    968-    """The change folder, relative to the checkout: `.sdlc/work`, as `sdlc.py`'s `work_rel()` says,
    969-    kept here because this script never imports that one."""
    970-    return ".sdlc/work"
    971-
    972-
    973-def max_runs(cfg: dict) -> int:
    974-    """The most agent runs one build can take, at the full depth: the builder, the approver, and
    975-    each round's reviewers, arbiter, builder resume and the builder's fixes of a red gate. An
    111:TRAIN_COMMANDS = {
    112-    "check": ("land-check", "{ids}"),
    113-    "begin": ("train", "--begin", "{ids}", "--by", "autopilot"),
    114-    "run": ("train", "--run"),
    115-    "stop": ("train", "--stop"),
    116-    "cancel": ("train", "--cancel"),

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py"); t = p.read_text()
    old = '    parts = {"undone": [], "nits": ["2026-11-01-1"], "cases": cases}\n'
    assert old in t
    t = t.replace(old, '    parts = {"undone": [], "nits": ["2026-11-01-1"], "cases": cases, "person": ["R4: run it, me"]}\n')
    old2 = "def test_change_risk_weighs_pushed_and_stacked() -> None:\n"
    assert old2 in t
    new = '''def test_autopilot_holds_a_change_with_a_person_step(tmp_path, monkeypatch) -> None:
        """250 R11: a change whose `land-check` signals include a person's step is held for the
        person, never begun or landed; the rest of the batch lands."""
        stepped, plain = "008-stepped", "009-plain"
        state = {"changes": {n: {"worktree": str(tmp_path)} for n in (stepped, plain)}}
        monkeypatch.setattr(factory.landing, "_checks_now", lambda folder, tree: ([], None))
        batch = [
            {"change": stepped, "signal_kinds": ["person"],
             "signals": ["person's steps to run or confirm: 1"]},
            {"change": plain, "signal_kinds": [], "signals": []},
        ]  # fmt: skip
        outs = {"land-check": {"batch": batch}, "train": {"landed": [plain]}}
        calls: list[list[str]] = []

        def step(main, argv, cwd):
            calls.append(list(argv))
            return {"argv": list(argv), "code": 0, "out": outs.get(argv[0], {}), "said": ""}

        monkeypatch.setattr(ap, "run_step", step)
        got = ap.land_batch(tmp_path, state, [stepped, plain])
        assert got["held"] == {
            stepped: "a person's step is in it: only the person runs or confirms it"
        }, got["held"]
        begun = next(c for c in calls if c[:2] == ["train", "--begin"])
        assert "008" not in begun and "009" in begun, begun
        assert got["landed"] == [plain]


    '''
    t = t.replace(old2, new + old2)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "every_signal or person_step" 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: {}
    E       assert {} == {'008-stepped... confirms it"}
    E
    E         Right contains 1 more item:
    E         {'008-stepped': "a person's step is in it: only the person runs or confirms it"}
    E         Use -v to get more diff
    1 failed, 1 passed, 92 deselected in 0.27s

### Call 32

Command:
    cd <path-to-clone>/.claude/worktrees/250-person-steps-at-landing/plugins/factory/scripts && python3 - <<'EOF'
    from pathlib import Path
    p = Path("autopilot.py"); t = p.read_text()
    old = '''            held[entry["change"]] = "skills' cases are in its scope: they never run unattended"
    '''
    assert t.count(old) == 1
    t = t.replace(old, old + '''        elif any(k == "person" for k, _ in pairs):
                held[entry["change"]] = "a person's step is in it: only the person runs or confirms it"
    ''')
    old2 = '''    `land-check` (a change it excludes, or one with skills' cases in scope, held), then `train'''
    assert old2 in t
    t = t.replace(old2, '''    `land-check` (a change it excludes, or one with skills' cases in scope or a person's step,
        held), then `train''')
    p.write_text(t)
    EOF
    cd ../../.. && sed -n 1186,1194p plugins/factory/scripts/autopilot.py && uv run --group dev pytest -q tests/test_autopilot.py -k "every_signal or person_step or risk" 2>&1 | tail -1
Exit: 0
Output:
    def land_batch(main: Path, state: dict, names: list[str]) -> dict:
        """Land `names` as a train by autopilot: each one's read-only checks run first (`accept`), then
        `land-check` (a change it excludes, or one with skills' cases in scope or a person's step,
        held), then `train
        --begin --by autopilot` and `train --run`; a train stop the loop can't take is ended with
        `train --stop`, which puts every change not landed back, and those are held."""
        held, results, kinds = {}, [], {}
    3 passed, 91 deselected in 0.32s

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_loop.py"); t = p.read_text()
    old = "# ---------------------------------------------------------------- an escalation it can read (246)\n"
    assert old in t
    new = '''def test_the_person_line_is_documented() -> None:
        """250 R12: the builder's prompt, the factory README and the land skill name the line."""
        plugin = ROOT / "plugins" / "factory"
        builder = (plugin / "agents" / "builder.md").read_text(encoding="utf-8")
        assert "- PERSON:" in builder and "- UNTESTABLE:" in builder
        assert "- PERSON:" in (plugin / "README.md").read_text(encoding="utf-8")
        land = (plugin / "skills" / "land" / "SKILL.md").read_text(encoding="utf-8")
        assert "`person`" in land and "Person's steps" in land
        build = (plugin / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")
        assert "person's steps" in build


    '''
    t = t.replace(old, new + old)
    p.write_text(t)
    EOF
    grep -n "^ROOT" tests/factory_helpers.py; uv run --group dev pytest -q tests/test_factory_loop.py -k documented 2>&1 | grep -E "^E |passed|failed" | head -3
Exit: 0
Output:
    16:ROOT = Path(__file__).resolve().parents[1]
    E       assert ('- PERSON:' in "---\nname: builder\ndescription: Plans and implements one change in its own worktree, from its approved spec (or a Ti...no `$ ` line: say so in the report above, with the hook's message. A report without\nthi
    1 failed, 118 deselected in 0.13s

### Call 34

Command:
    cd <path-to-clone>/.claude/worktrees/250-person-steps-at-landing/plugins/factory && sed -n 180,210p agents/builder.md; echo ----; sed -n 470,492p skills/build/SKILL.md; echo ----; sed -n 250,275p README.md; echo ----; grep -n "checks\b\|\`checks\`\|signal\|Acceptance checks" skills/land/SKILL.md | head -40
Exit: 0
Output:
    87:decision, its impact, the changes it overlaps (where a rebase may conflict), and each signal.
    103:its rerun too), one the sandbox spoiled, or a skipped run is no stop here but a signal the question
    107:run twice, each run being paid. Then run `land-check <NNN…>` again over the batch, so its signals,
    114:asking`, and go to Step 3 with `--by auto`. A signal is anything the plugin's rules don't let it
    118:made while landing, acceptance checks, skills' cases in scope (and any that failed, hit the
    133:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its skills' cases run as shown (at most $<total>), its build check run once at t
    158:- for a change with `checks`, its acceptance checks, through `sdlc.py accept`, the attempt
    167:checks itself while its `checks.md` is the file this yes covered (`train --begin` records its
    168:hash and each check); a `checks.md` changed since runs unattended only when every added or edited
    201:  a change whose checks haven't passed on it as it stands or whose cases haven't run. On `--by
    237:  gate or checks again. The ledger protects against an agent's Edit and Write tools, which work
    248:- **`accept`**: the change's acceptance checks again on its commit as stacked (`accept <NNN>`),
    249:  only while the reading clears them, read again from `checks.md` just before the run; a check
    251:- **`checks`**: a `checks.md` changed since the yes whose every added or edited command passes the
    253:  land-checks`), its reply filed in `.sdlc/work/NNN-slug/build/land-<n>.checks.md` under the hash
    262:  A fix made while landing stays a signal for the change, so a later landing never passes it by
    272:mend, acceptance checks failing as stacked; `refusal`: a landing command's own), a train `stop`
    274:gone, a red build at the tip), `accept` when its acceptance checks aren't cleared (`checks.md` changed since
    309:- `accept` (checks not cleared: show the person the stop's reason, which names each command), or
    334:  checks the yes covered or both the list and the approver cleared.

### Call 35

Command:
    sed -n 60,125p skills/land/SKILL.md
Exit: 0
Output:
    <NNN> --skip "declined at landing"`. A change already `noted` is shown as it stands: the cases never
    run twice, each run being paid. Then run `land-check <NNN…>` again over the batch, so its signals,
    `shown` and question carry each result: under a change's cases, each that failed with its graders
    and where its traces are, each that hit the environment, and a skip with why; and the question,
    `its failed or skipped skills' cases approved as shown`, whose yes approves them as `/sdlc:ship`'s
    `wrong` answers one.

    **With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    asking`, and go to Step 3 with `--by auto`. A signal is anything the plugin's rules don't let it
    decide alone: a sensitive or irreversible path, `impact: major` or none proposed, an ESCALATE, a
    decision still open or assumed, an issue someone filed (`closes:`), a resolved conflict no
    reviewer has seen, a path changed since the last review round's snapshot (or no snapshot), a fix
    made while landing, acceptance checks, skills' cases in scope (and any that failed, hit the
    environment or were skipped), undone notes, nits to file (and how many fell past the cap of 5), or
    `land.auto` off. A
    change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
    unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
    passed its landing round; one `sdlc.py resolve` recorded in `conflicts.md`, once the newest
    complete build round's reviewers read its files as they now stand. The script decides both;
    report them as it words them.

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/land/SKILL.md"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)
    rep("""acceptance check's `name` and `command`), `cases` (the""", """acceptance check's `name` and `command`), `person` (each person's step its builder reports
    name, `- PERSON:`, for the person to run or confirm, never a check and never run by the loop),
    `cases` (the""")
    rep("""(each change by its title, then its acceptance checks, cases, undone""", """(each change by its title, then its acceptance checks, `Person's steps`, cases, undone""")
    rep("""the skills'
    cases in scope and their cap""", """each person's step, as written,
    which the person runs or confirms before answering (a step they couldn't do is `leave one out`);
    the skills' cases in scope and their cap""")
    rep("""made while landing, acceptance checks, skills' cases in scope""", """made while landing, acceptance checks, a person's step (`person`, which autopilot never lands),
    skills' cases in scope""")
    rep("""its acceptance checks run as shown, and again as stacked, its skills' cases run as shown (at most $<total>)""", """its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as shown, its skills' cases run as shown (at most $<total>)""")
    p.write_text(t)

    p = Path("skills/build/SKILL.md"); t = p.read_text()
    rep("""     reconsidered; only an ESCALATE with a `## Reconsider the approach` section passes the next
         call.
    """, """     reconsidered; only an ESCALATE with a `## Reconsider the approach` section passes the next
         call. When `verdicts` lists `person`, the person's steps the builder named (`- PERSON:`),
         the approver is told of them, to judge the rest as if each is done at the landing; they stop
         nothing, and the landing shows them to the person.
    """)
    p.write_text(t)

    p = Path("README.md"); t = p.read_text()
    rep("""  to the approver and escalate as above; a `- UNTESTABLE:` line for a requirement already moved
      stops nothing.
    """, """  to the approver and escalate as above; a `- UNTESTABLE:` line for a requirement already moved
      stops nothing.
    - **A step only a person can take waits for the landing.** An upload, a value typed in by hand, an
      approval on a canvas or a paid eval is the builder's `- PERSON: <what, who runs it>` line, not
      `- UNTESTABLE:`, in any round, `none` or `n/a` naming none. It stops nothing: a round with kept
      changes and rounds left reworks, `verdicts` lists the run's steps as `person` (its builder
      reports since its restart or upgrade, each once), and the approver is told of them. `land-check`
      shows each change's steps as `person`, under `Person's steps` right after its acceptance checks,
      and the question adds `its person's steps run or confirmed by you as shown`: you run or confirm
      each before answering, and `leave one out` covers one you couldn't. A step is a signal, so the
      batch never passes itself over it, autopilot holds the change for you, and no agent, `accept` or
      the train loop ever runs one. A Tier 2's first-round `move`/`keep` question still comes first.
    """)
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 37

Command:
    cd <path-to-clone>/.claude/worktrees/250-person-steps-at-landing && uv run --group dev pytest -q tests/test_factory_loop.py tests/test_skills.py tests/test_prompts.py -k "documented or person or skill or prompt" 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 96%]
    ....................                                                     [100%]
    596 passed, 102 deselected in 3.85s

### Call 38

Command:
    grep -rn "auto_off" --include=*.md --include=*.py --include=*.toml . | grep -v "^./tests/\|landing.py" | grep -v "\.sdlc/work\|\.sdlc/reports" | head
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md

### Call 39

Command:
    git grep -n "auto_off" -- ':!tests' ':!plugins/factory/scripts/landing.py' ':!.sdlc/work' | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 40

Command:
    git grep -n "cases in scope.*held\|skills' cases.*hold\|holds.*skills' cases\|cases.*never run unattended" -- ':!.sdlc/work' | head
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:1217:            held[entry["change"]] = "skills' cases are in its scope: they never run unattended"

### Call 41

Command:
    git grep -n -i "cases" -- plugins/factory/skills/autopilot plugins/factory/README.md | grep -i "hold\|held" | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 42

Command:
    uv run --group dev ruff format plugins/factory/scripts tests && uv run --group dev ruff check plugins/factory/scripts tests && git status --short
Exit: 1
Output:
    1189 |     """Land `names` as a train by autopilot: each one's read-only checks run first (`accept`), then
    1190 |     `land-check` (a change it excludes, or one with skills' cases in scope or a person's step,
    1191 |     held), then `train --begin --by autopilot` and `train --run`; a train stop the loop can't take is ended with
         |                                                                                                     ^^^^^^^^^^^^
    1192 |     `train --stop`, which puts every change not landed back, and those are held."""
    1193 |     held, results, kinds = {}, [], {}
         |

    E501 Line too long (117 > 100)
       --> plugins/factory/scripts/landing.py:568:101
        |
    566 |     """What the batch's question calls `as shown`, for the dialog to show beside its yes: each
    567 |     change by its name and intent's title, then each part `land_parts()` gives it, only those it
    568 |     has: its checks, its person's steps, its cases and their cap, each undone note with its disposition, each assumed
        |                                                                                                     ^^^^^^^^^^^^^^^^^
    569 |     decision with what the build assumed and the approver's reason (`_assumed_shown()`), each
    570 |     default the approver settled with its reason, its `How to recover:` lines, the agents' nits
        |

    Found 2 errors.

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/autopilot.py"); t = p.read_text()
    old = """    held), then `train --begin --by autopilot` and `train --run`; a train stop the loop can't take is ended with
        `train --stop`, which puts every change not landed back, and those are held.\"\"\""""
    assert old in t
    t = t.replace(old, """    held), then `train --begin --by autopilot` and `train --run`; a train stop the loop can't
        take is ended with `train --stop`, which puts every change not landed back, and those are
        held.\"\"\"""")
    p.write_text(t)
    p = Path("plugins/factory/scripts/landing.py"); t = p.read_text()
    old = """    has: its checks, its person's steps, its cases and their cap, each undone note with its disposition, each assumed
        decision with what the build assumed and the approver's reason (`_assumed_shown()`), each
    """
    assert old in t
    t = t.replace(old, """    has: its checks, its person's steps, its cases and their cap, each undone note with its
        disposition, each assumed decision with what the build assumed and the approver's reason
        (`_assumed_shown()`), each
    """)
    p.write_text(t)
    EOF
    uv run --group dev ruff format plugins/factory/scripts tests && uv run --group dev ruff check plugins/factory/scripts tests && git diff --stat
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    123 files left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
     plugins/factory/README.md             | 10 +++++
     plugins/factory/agents/builder.md     | 10 +++++
     plugins/factory/prompts/approve.md    |  4 ++
     plugins/factory/scripts/autopilot.py  |  9 ++--
     plugins/factory/scripts/factory.py    | 31 ++++++++++++-
     plugins/factory/scripts/landing.py    | 21 ++++++---
     plugins/factory/scripts/run_state.py  |  1 +
     plugins/factory/skills/build/SKILL.md |  4 +-
     plugins/factory/skills/land/SKILL.md  | 16 ++++---
     tests/test_autopilot.py               | 30 ++++++++++++-
     tests/test_factory_loop.py            | 83 +++++++++++++++++++++++++++++++++++
     tests/test_land.py                    | 83 +++++++++++++++++++++++++++++++++++
     tests/test_prompts.py                 |  3 ++
     13 files changed, 286 insertions(+), 19 deletions(-)
    [This command modified 2 files you've previously read: plugins/factory/scripts/autopilot.py, plugins/factory/scripts/landing.py. Call Read before editing.]

### Call 44

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 250
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/250-person-steps-at-landing/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file may

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

