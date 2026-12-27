# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 99905acd-7f45-4aba-9940-701210a840a5
Task: build

### Call 1

Command:
    ls .sdlc/work/614-train-patches-faults-together/ && cat .sdlc/work/614-train-patches-faults-together/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    # 614 — A train patches independent faults together, mends an unreadable arbiter reply, and a handback says when to land

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    Three places where landing costs more time, or more of the person's attention, than it needs to:

    - **2026-12-26-37: a train patches one fault at a time.** When the tip gate holds faults from two
      live changes, the train patches the first, amends it, gates the tip again, and only then finds
      and patches the second. In the 585/590/594 train on 2026-12-26, 594's two failures were the same
      test ids that had ejected it from the train before, so they were knowable before the train began;
      running both patch rounds at once and gating once would have saved about 33 minutes. Parallel
      only pays when each fault is proven without a bisect (596's R24, the marshal's `FAULT` ruling with
      its `EVIDENCE:` lines), and the two rounds touch no common path; a conflict at the restack, or a
      red tip still holding either fault's evidence, has to fall back to today's one-at-a-time.
    - **2026-12-26-25: an unreadable arbiter reply stops a train.** A train round whose arbiter writes a
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/614-train-patches-faults-together/intent.md
Exit: 0
Output:
      guards are declared there, never inline); a train patches in place (581), halting on a fourth
      round, a loop or new terms; each commit stands alone on the base branch as the train closes in
      order; `train.py` and `landing.py` are sensitive paths.

    ## Constraints

    - Builds on 596's marshal and its `FAULT` ruling (R24): it can't start before 596 lands.
    - A patch builder still builds on the base plus the changes below it in the train, never above.
    - The parallel path is taken only when the script has checked both conditions; any doubt takes the
      serial path.
    - The handback's facts are read-only and print within the time `stage` takes today.

    ## Open questions

    - ~~Is "touch no common path" checked on the rounds' diffs alone, or also on the files each fault's
      evidence names?~~ Resolved: on the rounds' diffs alone, as both end and before any amend (spec R7).
    - ~~Should the handback's facts also go to the board, or only to `stage`'s output?~~ Resolved: only
      `stage`'s and `patch-verdicts --record`'s output; the board is left alone (spec R13, R14).
    - ~~With three or more faults, does the train run every independent round at once, or cap it at
      two?~~ Resolved: capped at two, `PAIRED_FAULTS` (spec R1).

### Call 3

Command:
    cat .sdlc/work/614-train-patches-faults-together/spec.md; echo ====; cat .sdlc/work/614-train-patches-faults-together/plan.md; ls -R .sdlc/work/614-train-patches-faults-together/runs | head; git status --short; git log --oneline -5
Exit: 0
Output:
    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/614-train-patches-faults-together/
    b8a3eb4e File 2026-12-27-9, 2026-12-27-10
    f3bc440a Close 604-marshal-adds-ready-changes
    21b2abf2 The marshal adds ready changes with no signal to a train under way
    dfa1b839 Close 621-setup-and-github-follow-ups
    9ed84aef Setup reads enough history to advise and offers to fix a refused base, and the GitHub posters resend what they didn't post

### Call 4

Command:
    wc -l plugins/factory/scripts/*.py scripts/run_records.py tests/test_train.py tests/test_patch_round.py tests/test_patch_lifecycle.py tests/test_run_records.py tests/test_factory_loop.py tests/test_autopilot.py; cat .sdlc/work/614-train-patches-faults-together/runs/held.md; echo $SDLC_CPUS
Exit: 0
Output:
        4331 plugins/factory/scripts/landing.py
        1203 plugins/factory/scripts/machine_pool.py
         417 plugins/factory/scripts/parking.py
         983 plugins/factory/scripts/patch_round.py
         740 plugins/factory/scripts/run_state.py
        3793 plugins/factory/scripts/train.py
        4251 scripts/run_records.py
        8856 tests/test_train.py
         982 tests/test_patch_round.py
         368 tests/test_patch_lifecycle.py
         124 tests/test_run_records.py
        3264 tests/test_factory_loop.py
        4414 tests/test_autopilot.py
       54684 total
    HELD: 596, 604, 619, 620
    SINCE: 2026-12-27T01:42:11Z
    APPROVES: build
    RUN: 2204a4a54850b1517bbd1cf850f618294498a08aa21b6b333f0e386b3bbedaeb
    RELEASED: 2026-12-27T03:17:03Z
    1

### Call 5

Command:
    git log --oneline -40 | grep -E "Close (596|604|619|620)"; grep -n "def \|^[A-Z_]* = " plugins/factory/scripts/train.py | head -300
Exit: 0
Stages: 0 0
Output:
    3031:    def stop(reason: str, way_on: str) -> tuple[None, dict]:
    3103:def _clearance_now(main: Path, reading: dict) -> dict:
    3115:def deploy_said(deploy: dict) -> str:
    3136:def _deploy_stop(name: str, nxt: str, out: dict) -> dict | None:
    3164:def _wait_stop(name: str, out: dict) -> dict:
    3180:def _run_end(
    3234:def _met_lock(result: dict) -> bool:
    3244:def _run_retried(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    3266:def _run_loop(main: Path) -> int:
    3274:def _run_steps(main: Path) -> int:
    3288:    def end(stopped: dict | None = None) -> int:
    3392:def _settle_counter(root: Path) -> None:
    3406:def _rebase_settling(
    3430:LAND_RESOLUTION = Path("runs") / "land-resolution"
    3435:REPLAYED = "replayed"
    3439:SYMLINK_MODE = "120000"
    3442:def _conflict_stages(root: Path) -> dict[str, list[str]]:
    3456:def _write_resolution(root: Path, folder: Path, n: int, kept: dict[str, list[str]]) -> None:
    3476:def _replay(root: Path, folder: Path, mine: dict) -> bool:
    3518:def cmd_resolve(root: Path, ident: str, cont: bool, onto: str | None = None) -> int:

### Call 6

Command:
    grep -n "def read_ruling" -A70 scripts/run_records.py
Exit: 0
Output:
    1287-SKIP_WHO_RE = re.compile(r"`?([A-Za-z]+)`?")
    1288-SKIP_SEP_RE = re.compile(r"\s*(?::|—|–|-(?=\s|$))\s*")
    1289-
    1290-
    1291-def skipped_reviews(text: str) -> tuple[list[tuple[str, str]], str | None]:
    1292-    """A builder report's skip lines outside a code fence (569 R1), as `(reviewer, why)` pairs in
    1293-    the report's order, and None; or no pairs and the problem with the first bad line: one with
    1294-    no reason, naming no reviewer `REVIEWERS` holds, or naming one twice. A `none` or `n/a` line
    1295-    is no skip, as `- UNTESTABLE: none` is no requirement. Which skips stand is the factory's
    1296-    (`panel_reading()`), never this reader's."""
    1297-    pairs: list[tuple[str, str]] = []
    1298-    for line in unfenced_lines(text):
    1299-        m = SKIP_REVIEW_RE.match(line)
    1300-        if not m:
    1301-            continue
    1302-        body = m.group(1)
    1303-        if body.lower().rstrip(".") in ("none", "n/a", "na"):
    1304-            continue
    1305-        said = f"`{line.strip()}`"
    1306-        who = SKIP_WHO_RE.match(body)

### Call 7

Command:
    grep -n "def patch_state\|def patch_asks\|def done_patches\|def patch_rounds\|def patch_path\|PATCH_ASK\|PATCH_DONE\b\|PATCH_STOP\b\|def cmd_stage\|def landing_facts\|def measured_seconds\|HISTORY_MIN\|REMOTE_LOCAL\b\|def gate_queue_at\|def cpu_reading\|def _history_rows\|PATCH_TASK_STEP\|def _changed_paths\|def read_step\b" plugins/factory/scripts/*.py scripts/run_records.py | head -60; grep -n "PATCH_LIFECYCLE\|def patch_reading" scripts/run_records.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:7927:def cmd_stage(root: Path, ident: str, stage: str) -> int:
    plugins/factory/scripts/factory.py:8875:PATCH_TASK_STEP = {"patch": "build", "patch-fix": "fix", "patch-review": "review",
    plugins/factory/scripts/factory.py:8884:PATCH_DONE, PATCH_STOP = "DONE", "STOP"
    plugins/factory/scripts/machine_pool.py:36:its block used to `MACHINE_USE` and `MACHINE_HISTORY` (a block under `HISTORY_MIN_WALL` only when
    plugins/factory/scripts/machine_pool.py:337:    block that held `HISTORY_MIN_WALL` or longer (375), or a shorter one its step says `ran` to
    plugins/factory/scripts/machine_pool.py:351:        if where is not None and (wall >= factory.HISTORY_MIN_WALL or (ran and wall > 0)):
    plugins/factory/scripts/machine_pool.py:401:def _history_rows(where: Path) -> list[dict]:
    plugins/factory/scripts/machine_pool.py:440:def gate_queue_at(where: Path, mine: str | None = None) -> list[dict]:
    plugins/factory/scripts/machine_pool.py:864:    percentile by nearest rank; None with fewer than `HISTORY_MIN`. Pure. An agent's command of a
    plugins/factory/scripts/machine_pool.py:878:    if len(found) < factory.HISTORY_MIN:
    plugins/factory/scripts/machine_pool.py:1180:def cpu_reading() -> dict | None:
    plugins/factory/scripts/patch_round.py:835:        done = f"{factory.PATCH_DONE}\nREVIEWED: {reviewed}\n"
    plugins/factory/scripts/patch_round.py:846:        writes = [(factory.patch_path(folder, k, "stop"), f"{factory.PATCH_STOP}\nWHY: {why}\n")]
    plugins/factory/scripts/patch_round.py:881:    step = factory.PATCH_TASK_STEP[task]
    scripts/run_records.py:1162:PATCH_ASK_RE = re.compile(r"^patch-(\d+)\.ask\.md$")
    scripts/run_records.py:1490:    found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
    scripts/run_records.py:1840:    found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]
    scripts/run_records.py:2281:def read_step(text: str) -> dict | None:
    1505:PATCH_LIFECYCLE = {
    1827:def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:

### Call 8

Command:
    sed -n 4430,4545p plugins/factory/scripts/factory.py; sed -n 1470,1560p scripts/run_records.py; sed -n 1820,1880p scripts/run_records.py
Exit: 0
Output:
        read or it holds other than exactly one `BASE-TREE:` line, as `factory.py`'s
        `read_patch_ask()` reads it (pinned)."""
        out: dict = {"answers": [], "directions": [], "kept": []}
        bases = 0
        for line in filter(None, text.splitlines()):
            if m := PATCH_ANSWER_RE.match(line):
                out["answers"].append(m.group(1))
            elif m := PATCH_KEPT_RE.match(line):
                out["kept"].append(f"{m.group(1)} {m.group(2)}")
            elif m := PATCH_DIRECTION_RE.match(line):
                out["directions"].append(m.group(1))
            elif PATCH_BASE_RE.match(line):
                bases += 1
            elif not any(r.match(line) for r in TRAIN_ASK_RES):
                return None
        return out if bases == 1 else None


    # The ask record's lines besides what it builds (`PATCH_UNTRACKED_RE`'s, and a train round's, 581).
    TRAIN_ASK_RES = (PATCH_UNTRACKED_RE, PATCH_OPENED_RE, PATCH_CAUSE_RE, PATCH_GATE_RE, PATCH_TERMS_RE)

### Call 9

Command:
    grep -n "^def \|^@pytest\|^class " tests/test_train.py | sed -n 1,400p | grep -n "fault\|patch\|marshal\|def _\|fixture" | head -150
Exit: 0
Stages: 0 0 0 0
Output:
    289:4905:def _kept_then_fixed(
    290:4943:def test_a_put_back_change_takes_its_patch_into_its_landing_commit(
    291:5005:def test_a_train_lands_a_change_patched_before_its_first_commit_without_stopping(
    292:5044:def _newest_build_record(tree: Path) -> tuple[str, str]:
    293:5056:@pytest.mark.usefixtures("ejecting")
    296:5087:@pytest.mark.usefixtures("ejecting")
    298:5102:def _ran_in_full(bb: Path, readings: list[dict]) -> None:
    300:5111:@pytest.mark.usefixtures("ejecting")
    302:5119:def _rewrite_build(tree: Path, old: str, new: str, vouch: bool = True) -> None:
    303:5131:def _build_failed(tree: Path) -> None:
    305:5147:@pytest.mark.usefixtures("ejecting")
    309:5178:def test_train_run_says_a_build_was_reused(tmp_path, capsys, monkeypatch) -> None:
    310:5194:def _gated(root: Path, capsys, slug: str = "aa", tracked: bool = True) -> Path:
    311:5207:def _rewrite_round(tree: Path, old: str, new: str, vouch: bool = True) -> None:
    312:5219:def _round_tree(tree: Path) -> str:
    313:5225:def _gate_named(root: Path, capsys) -> tuple[list[dict], dict]:
    320:5376:def _round_scoped(tmp_path: Path, rest: str | None) -> Path:
    321:5385:def _gate_field(root: Path, name: str) -> str | None:
    322:5391:def _landed_gate_text(root: Path, name: str) -> str:
    328:5516:@pytest.mark.usefixtures("ejecting")

### Call 10

Command:
    grep -n "^def \|^@pytest" tests/test_train.py | sed -n 400,800p | grep -in "fault\|patch\|marshal\|round\|def _" | head -120
Exit: 0
Stages: 0 0 0 0
Output:
    92:8180:def test_a_repeated_patcher_and_broken_pair_calls_the_marshal(tmp_path, capsys) -> None:
    93:8219:def test_a_second_resolution_calls_the_marshal(tmp_path, capsys) -> None:
    95:8303:def _red_saying(where: Path, cc: dict | None = None) -> tuple[Path, list[Path]]:
    96:8320:def _bisect_gates(readings: list[dict], upto: int) -> list[dict]:
    97:8328:def test_a_quoted_fault_skips_the_bisect(tmp_path, capsys) -> None:
    99:8363:def test_fault_evidence_is_a_whole_line_of_its_length(monkeypatch) -> None:
    100:8402:def test_a_fault_quoting_a_line_not_in_the_red_still_bisects(tmp_path, capsys) -> None:
    101:8420:def test_a_fault_on_a_path_another_live_change_edits_still_bisects(tmp_path, capsys) -> None:
    102:8462:def test_the_same_evidence_red_after_the_round_bisects(tmp_path, capsys) -> None:
    103:8485:def test_a_cancel_during_the_marshal_acts_on_its_ruling_at_the_rerun(tmp_path, capsys, monkeypatch):
    104:8508:def test_autopilots_train_meets_the_marshals_checks(tmp_path, capsys, monkeypatch) -> None:
    105:8549:def _ruling_adding(*idents: str, ruling: str = "RULING: CONTINUE\nWHY: as planned\n") -> str:
    106:8554:def _of_two(tmp_path: Path, capsys, by: str = "person", config: str | None = None) -> tuple:
    107:8567:def _adds(readings: list[dict]) -> list[dict]:
    108:8572:def _landed_line(root: Path, name: str) -> str:
    109:8579:def test_the_marshal_adds_a_change_that_became_ready(tmp_path, capsys, monkeypatch) -> None:
    110:8616:def test_an_addition_outside_the_newly_ready_is_refused(tmp_path, capsys, monkeypatch) -> None:
    115:8730:def test_autopilots_train_takes_no_addition(tmp_path, capsys, monkeypatch) -> None:
    117:8773:def test_an_addition_rides_on_a_fault_call(tmp_path, capsys) -> None:
    119:8826:def test_the_marshal_prompt_lists_the_changes_that_may_join(tmp_path, capsys) -> None:

### Call 11

Command:
    grep -rn "def drive_train" tests/ && grep -n "^from\|^import" tests/test_train.py | head -30
Exit: 0
Stages: 0 0
Output:
    16:import io
    17:import json
    18:import os
    19:import re
    20:import shlex
    21:import shutil
    22:import signal
    23:import subprocess
    24:import sys
    25:import threading
    26:import time
    27:from datetime import UTC, datetime
    28:from pathlib import Path
    30:import in_process
    31:import intents
    32:import pytest
    33:from factory_helpers import _recorded, git_calls, said_calls
    34:from train_driver import asked, drive_train, fake_claude, file_ruling, verdict, verified
    35:from uv_run import uv_script
    3930:import pathlib, sys, time

### Call 12

Command:
    grep -n "def near\|near(" plugins/factory/scripts/autopilot.py | head; grep -n "def landing_due" -A60 plugins/factory/scripts/autopilot.py | head -90
Exit: 0
Stages: 0 0
Output:
    1534-            and factory.landing._accept_state(tree, folder) != "PASS"
    1535-        ):
    1536-            if (factory.landing._accept_last(tree, folder) or {}).get("timed_out"):
    1537-                held[name] = CHECKS_TIMED_OUT
    1538-                continue
    1539-            result = run_step(main, commands("accept", num=name.split("-")[0])[0], tree)
    1540-            results.append(result)
    1541-            if _failed(result) or (result["out"] or {}).get("verdict") not in (None, "PASS"):
    1542-                late = (result["out"] or {}).get("timed_out")
    1543-                held[name] = CHECKS_TIMED_OUT if late else "its acceptance checks didn't pass"
    1544-    left = [n for n in names if n not in held]
    1545-    if not left:
    1546-        return {"held": held, "landed": [], "results": results, "kinds": kinds}
    1547-    ids = [n.split("-")[0] for n in left]
    1548-    check = run_step(main, ["land-check", *ids], main)
    1549-    results.append(check)
    1550-    out = check["out"] or {}
    1551-    for entry in out.get("excluded") or []:
    1552-        held[entry["change"]] = "land-check excludes it: " + "; ".join(entry.get("excluded") or [])
    1553-    batch = []

### Call 13

Command:
    sed -n 1465,1492p plugins/factory/scripts/autopilot.py; sed -n 1740,1760p plugins/factory/scripts/autopilot.py; grep -rn "near\b\|\.near(" tests/test_autopilot.py tests/test_modules.py | head -20
Exit: 0
Stages: 1 0
Output:
        mine = state["changes"][name]
        record_calls(main, state, got.get("calls") or [])
        reading = got.get("reading")
        if reading:
            key = [reading.get("next"), reading.get("round"), reading.get("built"),
                   reading.get("decision")]  # fmt: skip
            if reading.get("next") not in ("decide", "handback", "done", "parked") and key == mine.get(
                "last"
            ):
                got = {**got, "hold": f"verdicts named {reading['next']} twice with nothing changed"}
            mine["last"] = key
            if near({"reading": reading}):
                mine.setdefault("near_since", _stamp())
            mine["reading"] = reading
            # A park's retry and deadline, kept on the change while its reading names one (R15).
            park = got.get("parked") if reading.get("next") == "parked" else None
            if park:
                if park.get("retry") != mine.get("retry"):
                    note(main, state, name, f"parked on {park.get('resource')}, held by "
                         f"{park.get('holder')}: retry {park.get('retry')}, deadline "

### Call 14

Command:
    sed -n 2240,2330p scripts/run_records.py; grep -n "test_modules\|HOMES\|autopilot" tests/test_modules.py | head -30
Exit: 0
Stages: 0 0
Output:
    678:    return [rule for rule in ("tests/test_modules.py", "live view") if rule not in doc]
    1242:             "tests/test_modules.py", "live view")  # fmt: skip
    1298:             "run_records.py", "tests/test_modules.py", "live view")  # fmt: skip
    1430:    assert factory.autopilot.factory.__dict__ is vars(factory)
    1467:        pytest.param(AUTOPILOT_PY, "factory", id="autopilot"),
    2085:    # 245: autopilot's run, as the board's band reads it.
    2087:    "autopilot_state",
    2130:    # 307: autopilot's log of its calls in a change, for the overturned figure.
    2188:    "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot", "held.md",
    2189:    "autopilot.md", "ready-waits.jsonl", "sdlc-factory-trains", "sdlc-factory-supervisor",
    2351:    ("autopilot.py", "_whole"): "autopilot's is a whole number above 0, its bounds' test; the "
    2977:def test_the_bands_figures_are_autopilots(tmp_path) -> None:
    2978:    """245 R13: the board's dollars are autopilot's own: `cost()` summed over the run's folder
    2987:    rows = [(main / records.REPORTS / "autopilot" / run["id"], [0.5, 1.0]),
    2995:    folders = [main / records.REPORTS / "autopilot" / run["id"]] + [
    2999:    assert ours == factory.autopilot.run_usd(main, run) == 3.75
    3002:def test_autopilot_note_line_copy_matches(tmp_path) -> None:
    3004:    autopilot's own `record_calls()` writes, through `note()`, into a change's log."""
    3015:    factory.autopilot.record_calls(main, state, [call])
    3041:    factory README's `## Mechanism`, autopilot's state, its run lock and the run's report folder

### Call 15

Command:
    grep -n "def _record_step\|def record_step\|STEP_FILE\b\|\"runs/step.md\"\|def read_step\|def loop_state" plugins/factory/scripts/factory.py | head; sed -n 420,520p tests/test_modules.py
Exit: 0
Output:
        ),
        pytest.param(
            SDLC_PY,
            PR_READING_PY,
            "pr_reading",
            "sdlc",
            PR_READING_NAMES,
            _beside("pr_reading"),
            id="pr_reading",
        ),
        pytest.param(
            SDLC_PY, UPSTREAM_PY, "upstream", "sdlc", UPSTREAM_NAMES, _beside("upstream"), id="upstream"
        ),
        pytest.param(
            SDLC_PY,
            PULL_REVIEW_PY,
            "pull_review",
            "sdlc",
            PULL_REVIEW_NAMES,
            _beside("pull_review"),

### Call 16

Command:
    sed -n 330,345p tests/test_modules.py; sed -n 600,720p tests/test_modules.py; sed -n 4938,4990p plugins/factory/scripts/factory.py
Exit: 0
Output:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(step_text(out, _utc_now()), encoding="utf-8", newline="\n")
        return before


    def _unrecord_mend(folder: Path, before: str | None) -> None:
        """Put `runs/step.md` back as it was before a mend whose session failed, so no card says
        `mending` while no session runs."""
        path = folder / run_records.STEP
        if before is None:
            path.unlink(missing_ok=True)
        else:
            path.write_text(before, encoding="utf-8", newline="\n")


    def owed_by(out: dict, stopped: str | None) -> str:
        """Whose step a `verdicts` reading names (435 R3): `person` for a decision, a written spec
        awaiting the yes, and a stop whose way isn't `mend` once `runs/stopped.md` records that way
        (`stopped`, the way it holds, or None); `wait` for a park and a run that is done; every
        other step, a `mend` stop and a stop not yet recorded among them, `supervisor`."""

### Call 17

Command:
    sed -n 7927,8040p plugins/factory/scripts/factory.py
Exit: 0
Output:
    @command(
        "urgent",
        "put a change's gates ahead of the other build rounds' in the gate queue: the person's call",
        arg("id"),
        arg("--clear", action="store_true", help="take the mark away"),
    )
    def cli_urgent(root: Path, args) -> int:
        return cmd_urgent(root, args.id, args.clear)


    # `sdlc.py`'s scaffold rule, copied (never imported) and pinned by `tests/test_factory_agent.py`:
    # a file with this many lines opening a `<…>` prompt outside a fence (`FENCE_RE`) is still the
    # template it was scaffolded from. Its exception for `checks.md` isn't copied: only a spec is read.
    PROMPT_RE = re.compile(r"^<[^>]", re.M)
    UNFILLED_THRESHOLD = 2


    def _scaffold(text: str) -> bool:
        """Whether `text` is still a scaffold, as `sdlc.py`'s `is_unfilled()` reads one."""
        prompts, fenced = 0, False

### Call 18

Command:
    grep -n "^def ready" -A45 plugins/factory/scripts/parking.py; sed -n 7405,7420p plugins/factory/scripts/factory.py; sed -n 7465,7480p plugins/factory/scripts/factory.py; sed -n 395,470p plugins/factory/scripts/machine_pool.py; sed -n 1175,1203p plugins/factory/scripts/machine_pool.py
Exit: 0
Output:
        number, and while `NO_CPU_READING` is `1`. Never a subprocess."""
        try:
            if os.environ.get(factory.NO_CPU_READING) == "1":
                return None
            loadavg = getattr(os, "getloadavg", None)
            if loadavg is None:
                return None
            load = float(loadavg()[0])
            if load != load or load in (float("inf"), float("-inf")):
                return None
            stalled = False
            if sys.platform.startswith("linux"):
                try:
                    text = factory.CPU_PSI_FILE.read_text(encoding="utf-8")
                except OSError:
                    text = ""
                stalled = cpu_of(text) is True
            return {"load": load, "stalled": stalled}
        except Exception:  # any failure to read is no reading, never a failed step
            return None

### Call 19

Command:
    sed -n 7495,7530p plugins/factory/scripts/factory.py; grep -n "_history_rows(\|gate_queue_at(" plugins/factory/scripts/*.py | head; grep -n "def worktrees\b\|def worktrees(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    def weighed_text(local_key: str, local: float, remote_key: str, over: float, here: bool) -> str:
        """The `Weighed:` line's text (575 R8), figures to one decimal."""
        way = "here" if here else "remote"
        return f"{local_key} {local:.1f}s here, {remote_key} {over:.1f}s overhead, so {way}"


    def _held_run(
        held: dict, base: str, command: str, cpus: int, extra: dict | None, land: bool,
        row: dict | None = None,
    ) -> dict:  # fmt: skip
    plugins/factory/scripts/factory.py:7302:        rows = machine_pool._history_rows(where) if where is not None else []
    plugins/factory/scripts/factory.py:7685:        rows = machine_pool._history_rows(where) if where is not None else []
    plugins/factory/scripts/machine_pool.py:388:        rows = _history_rows(where)
    plugins/factory/scripts/machine_pool.py:401:def _history_rows(where: Path) -> list[dict]:
    plugins/factory/scripts/machine_pool.py:440:def gate_queue_at(where: Path, mine: str | None = None) -> list[dict]:
    plugins/factory/scripts/machine_pool.py:576:        cores = measured_cores(_history_rows(where), used["step"], level, size)
    plugins/factory/scripts/machine_pool.py:626:            queue = gate_queue_at(where, token)
    plugins/factory/scripts/machine_pool.py:801:    """The cores the tickets `ahead` (the queue before a step, `gate_queue_at()`'s) wait for on
    953:def worktrees(root: Path) -> list[tuple[Path, str]]:

### Call 20

Command:
    grep -n "def _ticket_alive" -A25 plugins/factory/scripts/factory.py; grep -n "def _drop_ticket" -A15 plugins/factory/scripts/machine_pool.py; grep -n "def queue_order" -A20 scripts/run_records.py
Exit: 0
Output:
    3653-    """The tickets in the order a freed slot goes to them, each a copy with `effective`, the level
    3654-    it ranks at: `land` as asked; else `urgent` when its change is marked or it has waited
    3655-    `URGENT_AFTER`; else `normal`. Then the more `dependents`, the earlier `since`, and the token,
    3656-    so two readers always agree. Pure."""
    3657-
    3658-    def effective(t: dict) -> str:
    3659-        if t["level"] == "land":
    3660-            return "land"
    3661-        if t["change"] in urgent or now - t["since"] >= URGENT_AFTER:
    3662-            return "urgent"
    3663-        return "normal"
    3664-
    3665-    ranked = [{**t, "effective": effective(t)} for t in tickets]
    3666-    return sorted(
    3667-        ranked,
    3668-        key=lambda t: (QUEUE_LEVELS.index(t["effective"]), -t["dependents"], t["since"],
    3669-                       t["token"]),
    3670-    )  # fmt: skip
    3671-
    3672-

### Call 21

Command:
    grep -n "cmd_stage\|def _\|^import\|^from\|^factory\|^SCRIPT" tests/test_factory_loop.py | head -60; grep -n "def _slot_dir" -A12 plugins/factory/scripts/factory.py
Exit: 0
Output:
    2488:def _told(root: Path, capsys, words: str) -> None:
    2583:def _amend_run(tmp_path: Path, ledger: str | None = AMEND_LINE, spec: str = MOVE_SPEC) -> Path:
    2593:def _amend(root, capsys) -> tuple[int, dict]:
    2746:def _rewrite(root, capsys) -> tuple[int, dict]:
    2750:def _rewrite_ledger(root: Path, *lines: str) -> None:
    2756:def _tier1(root: Path) -> None:
    2951:def _plain(spec: str) -> str:
    6728:def _slot_dir(root: Path) -> Path | None:
    6729-    """`root`'s git common dir, where the slot locks, the queue and the ledgers live; None outside
    6730-    git. Kept in `_COMMON_DIRS` once read."""
    6731-    key = root.resolve()
    6732-    if key in _COMMON_DIRS:
    6733-        return _COMMON_DIRS[key]
    6734-    common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    6735-    if not common:
    6736-        return None
    6737-    _COMMON_DIRS[key] = Path(common)
    6738-    return _COMMON_DIRS[key]
    6739-
    6740-

### Call 22

Command:
    sed -n 17,60p tests/test_factory_loop.py; sed -n 180,320p tests/test_factory_loop.py
Exit: 0
Output:
        (folder / "decision.md").write_text("DECISION: READY\n\nAll pass.\n", encoding="utf-8")
        out = _verdicts(root, capsys)
        assert (out["next"], out["decision"], out["round"]) == ("handback", "READY", None), out
        assert "stage: build" in (folder / "intent.md").read_text(encoding="utf-8")
        _run(capsys, factory.cmd_stage, root, "008", "test")
        assert _verdicts(root, capsys)["next"] == "done"


    DECIDED = {
        "READY": "DECISION: READY\n\nAll pass.\n",
        "ESCALATE": (
            "DECISION: ESCALATE\n\nWhy.\n\n- ESCALATED: look: the drawer reads oddly\n"
            "  - RISK: low: a phone user squints\n"
        ),
    }


    def _late_build_stop(out: dict, n: int) -> None:
        """The reading of a builder report written after `decision.md` (406 R5)."""
        assert (out["next"], out["way"]) == ("stop", "rerun"), out

### Call 23

Command:
    grep -n "^def _change" -A50 tests/factory_helpers.py | head -70; sed -n 829,1000p tests/test_train.py
Exit: 0
Output:
            "as shown, and again as stacked, "
            "committed, stacked in this "
            "order on t, gated once at the tip"
        )


    # ---------------------------------------------------------------- driving a train as the skill does


    def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
        """Begin a train over `idents`, or over every ready change."""
        names = list(idents) or [r["change"] for r in factory.parking.ready(root)]
        code, out = _run(capsys, factory.train.cmd_train, root, begin=names, by=by)
        assert code == 0 and out["state"] == "begun", out
        return out


    def _keeping(name: str):
        """Stand-ins for a landing round in which change `name`'s behaviour check asks for a change
        and the arbiter keeps it; every other reply passes."""

### Call 24

Command:
    sed -n 36,82p tests/test_train.py; grep -n "^factory\|^sdlc\|^def _load\|^SCRIPT\|^REVIEWED\|^INBOX\|^REGISTER\b\|needs_uv =" tests/test_train.py tests/factory_helpers.py
Exit: 0
Output:
        rather than taking the shell's."""
        monkeypatch.setenv("GIT_EDITOR", "false")


    INBOX = ".sdlc/work/inbox.md"
    REGISTER = "# Inbox\n\n> The register.\n\n## [2026-10-01-1] [idea] Keep drafts\n\nThe first.\n"


    tests/test_train.py:40:def _load(name: str, path: Path):
    tests/test_train.py:47:sdlc = _load("sdlc_for_train", ROOT / "scripts" / "sdlc.py")
    tests/test_train.py:48:factory = _load("factory_train", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    tests/test_train.py:51:REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    tests/test_train.py:79:INBOX = ".sdlc/work/inbox.md"
    tests/test_train.py:80:REGISTER = "# Inbox\n\n> The register.\n\n## [2026-10-01-1] [idea] Keep drafts\n\nThe first.\n"
    tests/test_train.py:826:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    tests/test_train.py:3028:SCRIPT = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    tests/factory_helpers.py:21:def _load(name: str, path: Path):
    tests/factory_helpers.py:28:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    tests/factory_helpers.py:29:sdlc = _load("sdlc_for_factory", ROOT / "scripts" / "sdlc.py")
    tests/factory_helpers.py:367:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")

### Call 25

Command:
    grep -n "^def _defined\|^def _tree\|^FACTORY_PY\|^def test_the_named_code_lives_in_its_module" tests/test_modules.py; grep -n "landing_due\|near_since" tests/test_autopilot.py | head
Exit: 0
Stages: 0 0
Output:
    32:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    556:def _tree(path: Path) -> ast.Module:
    561:def _defined(tree: ast.Module) -> set[str]:
    631:def test_the_named_code_lives_in_its_module(script: Path, module: Path, names: set[str]) -> None:
    2409:def _defined_twice(records: str, scripts: dict[str, str]) -> set[tuple[str, str]]:
    1866:            "near_since": since,
    1874:    assert ap.landing_due(_landing_state(60), 5) == [], "waits for 009"
    1875:    assert ap.landing_due(_landing_state(None), 5) == ["001-r"]
    1876:    assert ap.landing_due(_landing_state(60, ready=2), 2) == ["001-r", "002-r"], "a full batch"
    1882:    assert ap.landing_due(far, 5) == ["001-r"], "a change far from ready isn't waited for"
    1888:    assert ap.landing_due(_landing_state(31 * 60), 5) == ["001-r"]
    1889:    assert ap.landing_due(_landing_state(29 * 60), 5) == []

### Call 26

Command:
    uv run --quiet --group dev pytest -q tests/test_modules.py::test_nearly_ready_is_one_rule_in_factory 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_modules.py:645: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_nearly_ready_is_one_rule_in_factory - Asse...
    1 failed in 0.23s

### Call 27

Command:
    grep -n "_live_tickets(" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/machine_pool.py:419:def _live_tickets(where: Path, mine: str | None = None) -> list[dict]:
    plugins/factory/scripts/machine_pool.py:447:    return records.queue_order(_live_tickets(where, mine), urgent, time.time())

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/machine_pool.py")
    t = p.read_text()
    t = t.replace('''def _live_tickets(where: Path, mine: str | None = None) -> list[dict]:
        """Every live ticket in line, each with its `token`; a dead one is removed, json first
        (309 R9). `mine` is this gate's own, never tried."""''', '''def _live_tickets(where: Path, mine: str | None = None, drop: bool = True) -> list[dict]:
        """Every live ticket in line, each with its `token`; a dead one is removed, json first
        (309 R9), unless `drop` is false, for a reader that writes nothing (614 R15). `mine` is this
        gate's own, never tried."""''')
    t = t.replace('''            _drop_ticket(where, token, None)
                continue''', '''            if drop:
                    _drop_ticket(where, token, None)
                continue''')
    t = t.replace('''def gate_queue_at(where: Path, mine: str | None = None) -> list[dict]:
        """The queue now, in order: every live ticket, the person's urgent marks, the clock."""''', '''def gate_queue_at(where: Path, mine: str | None = None, drop: bool = True) -> list[dict]:
        """The queue now, in order: every live ticket, the person's urgent marks, the clock; a dead
        ticket removed unless `drop` is false (`_live_tickets()`)."""''')
    t = t.replace("return records.queue_order(_live_tickets(where, mine), urgent, time.time())",
     "return records.queue_order(_live_tickets(where, mine, drop), urgent, time.time())")
    p.write_text(t)
    EOF
    git diff --stat; uv run --quiet --group dev pytest -q tests/test_modules.py::test_nearly_ready_is_one_rule_in_factory 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
     plugins/factory/scripts/autopilot.py    | 13 ++-----
     plugins/factory/scripts/factory.py      | 64 ++++++++++++++++++++++++++++++++-
     plugins/factory/scripts/machine_pool.py | 15 ++++----
     tests/test_modules.py                   |  9 +++++
     4 files changed, 83 insertions(+), 18 deletions(-)
    .                                                                        [100%]
    1 passed in 0.16s

### Call 29

Command:
    grep -n "^STEP_RE\|^ROUND_RE\|^LIMIT_RE\|^STEP = \|^MACHINE_HISTORY\|MACHINE_HISTORY =" scripts/run_records.py plugins/factory/scripts/factory.py; grep -n "^INTENT" -A20 tests/factory_helpers.py | head -25; grep -n "def _append_history" -A30 plugins/factory/scripts/machine_pool.py | head -40
Exit: 0
Stages: 0 0
Output:
    387-            return
    388-        rows = _history_rows(where)
    389-        counts: dict[tuple, int] = {}
    390-        kept = []
    391-        for old in reversed(rows):
    392-            key = (old.get("step"), old.get("level"), old.get("size"), old.get("scope"))
    393-            counts[key] = counts.get(key, 0) + 1
    394-            if counts[key] <= factory.HISTORY_ROWS:
    395-                kept.append(old)
    396-        factory._record_write(path, "".join(json.dumps(r) + "\n" for r in reversed(kept)))
    397-    except Exception:  # the history never stops a step
    398-        pass
    399-
    400-
    401-def _history_rows(where: Path) -> list[dict]:
    402-    """`MACHINE_HISTORY`'s rows in `where`, each line a JSON object; a line that won't read is
    403-    skipped, and a file that won't read is no rows."""
    404-    try:
    405-        text = (where / factory.MACHINE_HISTORY).read_text(encoding="utf-8")
    406-    except (OSError, UnicodeDecodeError):

### Call 30

Command:
    grep -n "^TICKET_NAME\|^TICKET_LOCK\|^TICKET_GLOB\|def read_ticket" -A3 scripts/run_records.py | head -30
Exit: 0
Stages: 0 0
Output:
    3491:TICKET_NAME = "sdlc-factory-gate-ticket-{}.json"
    3492:TICKET_LOCK = "sdlc-factory-gate-ticket-{}.lock"
    3493:TICKET_GLOB = "sdlc-factory-gate-ticket-*.json"
    3494-URGENT_FILE = "sdlc-factory-gate-urgent.json"
    3495-URGENT_AFTER = 30 * 60
    3496-QUEUE_LEVELS = ("land", "urgent", "normal")
    --
    3507:def read_ticket(text: str) -> dict | None:
    3508-    """A ticket's fields from its JSON, or None for one that won't read: `change` a string,
    3509-    `level` `land` or `normal`, `dependents` and `pid` whole numbers, `dependents` never below 0,
    3510-    `since` a number of seconds, `kind` one of `TICKET_KINDS` and `weight` a whole number of 1 or

### Call 31

Command:
    sed -n 8,16p tests/test_factory_loop.py && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_loop.py")
    t = p.read_text()
    t = t.replace("import copy\nimport inspect\nimport re\nimport tomllib\n", "import copy\nimport inspect\nimport json\nimport re\nimport subprocess\nimport tomllib\n", 1)
    t = t.replace('assert code == 0 and set(out) == {"change", "stage", "cost"}, out', 'assert code == 0 and set(out) == {"change", "stage", "cost", "landing"}, out')
    p.write_text(t)
    EOF
    uv run --quiet --group dev pytest -q tests/test_factory_loop.py -k "handback" 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    from __future__ import annotations

    import copy
    import inspect
    import re
    import tomllib
    from pathlib import Path

    import pytest
    ....                                                                     [100%]
    4 passed, 242 deselected in 1.87s

### Call 32

Command:
    uv run --quiet --group dev pytest -q tests/test_factory_loop.py::test_handback_prints_what_landing_now_weighs 2>&1 | grep -E "assert|Error|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
            assert code == 0 and set(out) == {"change", "stage", "cost", "landing"}, out
            assert set(landing) == {"others", "gate_seconds", "machine"}, landing
    >       assert set(others) == {"011-ready", "012-near", "014-approving"}, others
    E       AssertionError: {'011-ready': {'change': '011-ready', 'step': 'ready', 'round': None, 'limit': None, ...}, '013-far': {'change': '013-far', 'step': 'review', 'round': 1, 'limit': 3, ...}}
    E       assert {'011-ready', '013-far'} == {'011-ready',...14-approving'}

### Call 33

Command:
    uv run --quiet --group dev pytest -q tests/test_factory_loop.py::test_the_handback_facts_run_nothing_but_git 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: the reading removed nothing
    E       assert False
    E        +  where False = is_file()
    E        +    where is_file = PosixPath('<tmp>/pytest-of-<user>/pytest-1675/test_the_handback_facts_run_no0/base/.git/sdlc-factory-gate-ticket-gone.json').is_file
    1 failed in 0.41s

### Call 34

Command:
    uv run --quiet --group dev pytest -q tests/test_factory_loop.py -k "handback" tests/test_modules.py::test_nearly_ready_is_one_rule_in_factory 2>&1 | tail -2; uv run --quiet --group dev pytest -q tests/test_autopilot.py -k "landing" -p no:randomly 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed, 243 deselected in 9.60s
    ..                                                                       [100%]
    2 passed, 188 deselected in 0.25s

### Call 35

Command:
    uv run --quiet --group dev pytest -q tests/test_autopilot.py -k "landing" 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: waits for 009
    E       assert ['001-r'] == []
    E
    E         Left contains one more item: '001-r'

### Call 36

Command:
    sed -n 1,120p tests/test_patch_round.py; grep -n "^def \|cmd_patch_verdicts" tests/test_patch_round.py | head -80
Exit: 0
Stages: 0 0
Output:
    497:def _to_done(root: Path, capsys, k: int) -> None:
    504:def test_a_kept_line_is_offered_until_a_done_round_names_it(
    531:def test_a_stopped_rounds_changes_outlive_the_round_sent_to_build_them(
    563:def test_every_patch_step_has_a_readme_row() -> None:
    575:def test_a_done_patch_builds_only_what_it_says_it_built(
    597:def _core():
    608:def test_the_decision_stands(tmp_path, capsys, monkeypatch, no_evidence_check) -> None:
    641:def test_a_carried_fix_is_offered_as_a_patch(tmp_path, capsys, no_evidence_check) -> None:
    676:def test_a_train_round_reads_as_the_train_s(tmp_path) -> None:
    728:def test_train_round_reviewers_by_kind(cause, kept, paths, due, joins, want) -> None:
    745:def terms(monkeypatch) -> dict:
    754:def _train_round(root: Path, capsys, cause: str = "review", kept: tuple[str, ...] = ()) -> Path:
    773:def _reviewed(root: Path, capsys, roles: list[str], asks: dict[str, str] | None = None) -> None:
    789:def _arbitrated(root: Path, text: str) -> Path:
    799:def test_a_train_round_s_asks_are_arbitrated(tmp_path, capsys, terms, no_evidence_check) -> None:
    829:def test_a_reply_rewritten_after_its_record_counts_for_nothing(
    856:def test_agent_records_a_train_round_s_mend_and_verdict(
    888:def test_a_patch_that_changes_the_terms_stops(
    954:def test_fixed_lines_read_in_several_shapes(line, want) -> None:
    963:def test_a_second_train_round_asks_the_marshal_first(tmp_path, capsys) -> None:

### Call 37

Command:
    sed -n 479,504p tests/test_patch_round.py; sed -n 740,890p tests/test_patch_round.py
Exit: 0
Output:
        assert (v["next"], v["mend"]) == ("mend", ["code"]), v
        said = iter(["VERDICT: CHANGES\n- CHANGE: src/a.py:1: say why\n",
                     "- DROPPED: code: src/a.py:1: say why\n"])  # fmt: skip
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [next(said)], None, None, None))
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "reviewer-code.sessions").write_text(f"{uuid.uuid4()}\n", encoding="utf-8")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-mend", "code", None)
        assert code == 0, out
        v = _verdicts(root, capsys)
        assert v["next"] == "arbitrate", v
        code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-arbitrate", "arbiter", None)
        assert code == 0, out
        v = _verdicts(root, capsys)
        assert (v["next"], v["kept"]) == ("done", []), v


    @pytest.mark.parametrize("change", ["sensitive", "close", "cases", "ledger", "raised"])
    def test_a_patch_that_changes_the_terms_stops(
        tmp_path, capsys, terms, no_evidence_check, change
    ) -> None:

### Call 38

Command:
    uv run --quiet --group dev pytest -q tests/test_patch_round.py::test_a_patch_rounds_done_prints_what_landing_now_weighs 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'landing'
    1 failed in 1.00s

### Call 39

Command:
    uv run --quiet --group dev pytest -q tests/test_patch_round.py::test_a_patch_rounds_done_prints_what_landing_now_weighs 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 0.87s

### Call 40

Command:
    uv run --quiet --group dev pytest -q tests/test_patch_round.py::test_a_patch_rounds_done_prints_what_landing_now_weighs 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'done', 'why': None, ...}
    E       assert 'landing' not in {'change': '008-reopen-drafts', 'round': 1, 'next': 'done', 'why': None, ...}
    1 failed in 0.92s

### Call 41

Command:
    grep -n '"mend", "arbitrate"\|prompt_part("mend"\|land-mend' plugins/factory/scripts/*.py | head -20; ls plugins/factory/prompts 2>/dev/null || grep -rn "def prompt_part" -A15 plugins/factory/scripts/factory.py | head -25
Exit: 0
Stages: 0
Output:
    arbitrate.md
    autopilot.md
    build.md
    common.md
    decided.md
    fix.md
    land-arbitrate.md
    land-checks.md
    land-review.md
    marshal.md
    mend.md
    orienting.md
    patch-review.md
    patch.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md

### Call 42

Command:
    sed -n 11400,11460p plugins/factory/scripts/factory.py; grep -n "arbitrate" -A6 plugins/factory/prompts/mend.md | head -20; sed -n 9220,9240p plugins/factory/scripts/factory.py
Exit: 0
Output:
        }.items()
    }  # fmt: skip
    # The prompts a session reads itself, never sent to an agent and never parsed into parts: the
    # supervisor's own (485), which the build and land skills name and `instruct --hook` prints whole
    # after a context summary, then the open instructions (508). A file of `PROMPTS_DIR` is one of
    # these or a key of `PROMPT_PARTS`.
    SESSION_PROMPTS = ("orienting",)
    # The files each task's prompt reads beyond `common`: a mend reads a review's opening, a landing's
    # mend the landing review's.
    TASK_PROMPTS = {
        "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),
        "reask": ("reask", "mend", "review", "approve", "arbitrate"),
        "land-reask": ("mend", "land-review", "land-arbitrate"),
        "patch": ("patch",), "patch-fix": ("patch",), "patch-review": ("patch-review",),
        "patch-mend": ("mend", "patch-review"), "patch-arbitrate": ("land-arbitrate",),
        **{t: (t,) for t in ("spec", "build", "fix", "review", "arbitrate", "rework", "approve",
                             "decided", "resolve", "train-resolve", "land-review",
                             "land-arbitrate", "land-checks", "marshal")},
        "wave": ("autopilot",), "intent": ("autopilot",),
    }  # fmt: skip

### Call 43

Command:
    grep -n "patch-mend\|patch_mended\|review_build\|record_review_build" plugins/factory/scripts/factory.py | head -30
Exit: 0
Stages: 0 0
Output:
    8931:PATCH_TASKS = ("patch", "patch-fix", "patch-review", "patch-mend", "patch-arbitrate")
    8938:                   "patch-mend": "mend", "patch-arbitrate": "arbitrate"}  # fmt: skip
    9127:    "land-checks", "reask", "land-reask", "patch", "patch-fix", "patch-review", "patch-mend",
    9146:    "patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework", "patch-mend": "mend",
    9235:    "patch-mend": ("mend", "patch-review"), "patch-arbitrate": ("land-arbitrate",),
    11604:        if task == "patch-mend" and role is None:
    11605:            why = "patch-mend needs --role: one `patch-verdicts` names in `mend`"
    11640:    mending = task in ("mend", "land-mend", REASK, "land-reask", "patch-mend")
    11691:    resumed = resumed or task == "patch-mend"
    11847:            task == "patch-mend" and role != "builder"
    11849:        reading = patch_round.review_build(root, folder) if judging else None
    11906:    if reading and (why := patch_round.record_review_build(root, folder, target, reading)):

### Call 44

Command:
    sed -n 11595,11700p plugins/factory/scripts/factory.py; sed -n 11840,11855p plugins/factory/scripts/factory.py
Exit: 0
Output:
            ids = sessions.read_text(encoding="utf-8").split() if sessions.is_file() else []
            if not ids:
                first = {"builder": "build", "spec-writer": "spec", "approver": "approve",
                         "arbiter": "arbitrate"}.get(role, "review")  # fmt: skip
            # it starts, once a role a round, never a mend (468 R13).
            rerun = task == "review" and _outside_rerun_due(root, folder, target, role, rnd)
            if rerun:
                _append_line(folder / run_records.MENDED, f"{role} {rnd} {OUTSIDE}")
            # A train round's reviewer, mend of one or arbiter reads the build as it stands now (581
            # R6, R8): its reply is recorded for that build, as written.
            judging = task in ("patch-review", "patch-arbitrate") or (
                task == "patch-mend" and role != "builder"
            )
            reading = patch_round.review_build(root, folder) if judging else None
            # A stand-in for `_claude()` may give four values: no stream, so no record (R6).
            code, replies, problem, figures, *streamed = _claude(argv, root)
            # What the audit of the session's commands found (363 R11): a note, never a problem.
            note = AGENT_HOLD.get("note")
        edited = (
            session_edits(root, folder, role, task, session, watched, rows_before) if watched else None

### Call 45

Command:
    grep -n 'patch-{patching}\|f"{role} patch-\|def mend_problems' -A3 plugins/factory/scripts/factory.py | head -40
Exit: 0
Stages: 0 0
Output:
    11279:def mend_problems(
    11280-    root: Path, folder: Path, cfg: dict, state: dict, task: str, target: Path
    11281-) -> list[str]:
    11282-    """The problems a mend or reask of the reply at `target` answers: those of the verdict state
    --
    11937:        rnd = f"patch-{patching}" if patching is not None else rnd
    11938-        kind = f" {REASK}" if task in (REASK, "land-reask") else ""
    11939-        with (folder / run_records.MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
    11940-            f.write(f"{role} {rnd}{kind} {','.join(causes)}\n")

### Call 46

Command:
    sed -n 11279,11300p plugins/factory/scripts/factory.py; sed -n 11900,11945p plugins/factory/scripts/factory.py
Exit: 0
Output:
            why = unrun_reply(calls, reply)
            _note_unrun(root, folder, target, why)
            if why:
                out["unrun"] = why
        # A patch round's fix, counted so its next red gate goes back to the builder at most twice.
        if task == "patch-fix":
            with patch_path(folder, patching, "fixes").open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"fix-{patch_round.patch_fixes(folder, patching) + 1}\n")
        if mending:
            landed = task in LAND_TASKS
            rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
            rnd = f"patch-{patching}" if patching is not None else rnd
            kind = f" {REASK}" if task in (REASK, "land-reask") else ""
            with (folder / run_records.MEND_CAUSES).open("a", encoding="utf-8", newline="\n") as f:
                f.write(f"{role} {rnd}{kind} {','.join(causes)}\n")
            if never_ran:
                with (folder / run_records.NEVER_RAN).open("a", encoding="utf-8", newline="\n") as f:
                    for finding in never_ran:
                        f.write(never_ran_line(root, folder, f"{role} {rnd}{kind}", target, finding))
            with (folder / run_records.MENDED).open("a", encoding="utf-8", newline="\n") as f:

### Call 47

Command:
    grep -n "def read_verified" -A30 plugins/factory/scripts/factory.py | head -45
Exit: 0
Stages: 0 0
Output:
    3140-    asked = asked_changes(reviews)
    3141-    where = where or f"reviews/round-{n}/{run_records.VERIFIED}"
    3142-    # The round's kind is its folder's: a landing round's is `land-<n>`, never a build round's.
    3143-    label = f"land-{n}" if path.parent.name == f"land-{n}" else f"round {n}"
    3144-    kept, dropped, problems = [], [], []
    3145-    for line in path.read_text(encoding="utf-8").splitlines():
    3146-        if m := run_records.KEPT_RE.match(line):
    3147-            role, text, why = m.group(1), m.group(2), None
    3148-        elif m := run_records.DROPPED_RE.match(line):
    3149-            change, sep, why = m.group(2).rpartition(DROP_WHY)
    3150-            role, text, why = m.group(1), (change if sep else m.group(2)).strip(), why.strip()
    3151-        else:
    3152-            continue
    3153-        change, wrong = _resolve(role, text, asked, label)
    3154-        if change is None:
    3155-            problems.append(f"{where} answers {role}: {wrong}")
    3156-            continue
    3157-        if why is None:
    3158-            kept.append({"role": role, "change": change})
    3159-        else:

### Call 48

Command:
    uv run --quiet --group dev pytest -q tests/test_patch_round.py::test_a_train_rounds_unreadable_arbiter_reply_is_mended_once 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'stop', 'why': "reviews/patch-1/verified.md doesn't read: reviews/patch-1/verified.md answers code: src/a.py:1: say why 0 times, not once", ...}
    E           assert ('stop', []) == ('mend', ['arbiter'])
    E
    E             At index 0 diff: 'stop' != 'mend'
    E             Use -v to get more diff

### Call 49

Command:
    uv run --quiet --group dev pytest -q tests/test_patch_round.py::test_a_train_rounds_unreadable_arbiter_reply_is_mended_once 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Stages: 0 0 0
Output:
    1 passed in 1.40s

### Call 50

Command:
    uv run --quiet --group dev pytest -q tests/test_patch_round.py::test_a_train_rounds_unreadable_arbiter_reply_is_mended_once 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E               AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'mend', 'why': None, ...}
    E               assert ('mend', False) == ('stop', True)
    E

### Call 51

Command:
    grep -rn "doesn't read: \|PATCH_STEPS\b" tests/*.py plugins/factory/scripts/factory.py | head; uv run --quiet --group dev pytest -q tests/test_patch_round.py tests/test_patch_lifecycle.py -x 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    tests/test_patch_round.py:592:    """R14: the factory README's patch table has one row for each of `PATCH_STEPS`, and no other."""
    tests/test_patch_round.py:597:    assert rows == list(factory.PATCH_STEPS), rows
    tests/test_train.py:7544:    `patch-verdicts` names is a `PATCH_STEPS` step with a train step of its own; `PATCH_STEPS`
    tests/test_train.py:7554:    assert set(factory.train.ROUND_STEPS) <= set(factory.PATCH_STEPS)
    tests/test_train.py:7555:    assert {"check", "arbitrate"} <= set(factory.PATCH_STEPS)
    plugins/factory/scripts/factory.py:8426:            why = f"{ident_r} is in decisions.md already, in a line tell doesn't read: fix it"
    plugins/factory/scripts/factory.py:8929:# never touched (R16), and no approver runs. Its steps are `patch-verdicts`' (`PATCH_STEPS`), each
    plugins/factory/scripts/factory.py:8934:PATCH_STEPS = ("build", "gate", "check", "fix", "review", "arbitrate", "mend", "done", "stop")
    ............................................................             [100%]
    60 passed in 36.25s

### Call 52

Command:
    sed -n 3518,3600p plugins/factory/scripts/train.py; grep -n "def _git_call" -A12 plugins/factory/scripts/factory.py; grep -n "def worktree_tree" -A25 plugins/factory/scripts/factory.py
Exit: 0
Output:
    8956-    if index is None:
    8957-        return None
    8958-    real = Path(index) if Path(index).is_absolute() else root / index
    8959-    with tempfile.TemporaryDirectory() as tmp:
    8960-        temp = Path(tmp) / "index"
    8961-        steps = [["add", "-A"], ["write-tree"]]
    8962-        if real.is_file():
    8963-            shutil.copyfile(real, temp)
    8964-        else:
    8965-            steps.insert(0, ["read-tree", "HEAD"])
    8966-        done = None
    8967-        for step in steps:
    8968-            _git_forget()
    8969-            try:
    8970-                done = subprocess.run(
    8971-                    ["git", "-C", str(root), *step], capture_output=True, encoding="utf-8",
    8972-                    env=git_env({"GIT_INDEX_FILE": str(temp)}),
    8973-                )  # fmt: skip
    8974-            except OSError:
    8975-                return None

### Call 53

Command:
    sed -n 486,535p plugins/factory/scripts/train.py; sed -n 2040,2148p plugins/factory/scripts/train.py
Exit: 0
Output:
        return factory.emit({"state": "stopped", "reason": reason, "put_back": put_back,
                             "left_proposed": left, "problems": problems})  # fmt: skip


    # ---------------------------------------------------------------- the marshal (596)
    #
    # A read-only agent that rules on the steps a fixed rule can't see across changes: the train's
    # order before anything is stacked (`plan`), another patch round on a change (`round`), a failure
    # whose pair (the change whose train round was amended last, the change it hit) repeats (`loop`),
    # a second resolution of a change's conflicts (`resolution`), and the change a red tip is at fault
    # for, before any bisect (`fault`). Only while two or more changes are live, and only in a state
    # `train --begin` wrote since (`marshal_on()`, R19). Each call is named once as the step
    # `marshal`, run by `agent <NNN> --task marshal` in that change's worktree, and its reply read at
    # the next reading (`_settle_call()`): checked (`marshal_check()`), recorded beside it
    # (`run_records.MARSHAL_CHECKED`), then acted on or fallen back from. A reply the ledger doesn't
    # vouch for stops the train. The script takes every step.


    # Why the train calls the marshal (R6, R8, R24), and the answers each call takes (R11).
    MARSHAL_WHYS = ("plan", "round", "loop", "resolution", "fault")

### Call 54

Command:
    sed -n 1,200p tests/test_patch_lifecycle.py
Exit: 0
Output:
    def _trained(root: Path, folder: Path) -> None:
        """Round 1's ask made a landing train's (581 R5), vouched again."""
        path = factory.patch_path(folder, 1, "ask")
        if path.is_file():
            text = f"OPENED-BY: train {BEGAN}\nCAUSE: review\n" + path.read_text(encoding="utf-8")
            factory._vouch(root, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\n")


    def _round_step(root: Path, folder: Path, run) -> str | None:
        _trained(root, folder)
        state = {"began": BEGAN, "changes": {NAME: {}}, "gates": []}
        out = factory.train._round_step(root, folder, state, factory.load_config(root)[0])
        return out and out["next"]


    def _order(root: Path, folder: Path, run) -> str | None:
        """Why the marshal's `ORDER` of the train's one change is refused (596 R7)."""

### Call 55

Command:
    sed -n 200,368p tests/test_patch_lifecycle.py; grep -n "def wrong_moves" -A40 tests/lifecycles.py | head -60
Exit: 0
Stages: 0 0
Output:
    115-                    if (source, to, command) not in declared:
    116-                        problems.append(
    117-                            f"{command} moves {source} to {to}, which the table doesn't declare"
    118-                        )
    119-    owed = [row for row in table["transitions"] if row[2] != BY_HAND and row not in seen]
    120-    return problems + [f"never seen: {a} to {b} by {by}" for a, b, by in owed]
    121-
    122-
    123-# ---------------------------------------------------------------- the readers
    124-
    125-
    126-def missing_cells(table: dict, readers: dict[str, tuple]) -> list[str]:
    127-    """Each declared state, no record included, a reader has no cell for. `readers` is
    128-    `{"<module>.<function>": (ask, {state: answer})}`."""
    129-    return [
    130-        f"{state} in {name}"
    131-        for name, (_, cells) in readers.items() for state in states(table) if state not in cells
    132-    ]  # fmt: skip
    133-
    134-

### Call 56

Command:
    grep -n '"stopped"\|"running"' scripts/sdlc.py scripts/board.py | head -20; grep -n "def unbuilt_signals" -A30 plugins/factory/scripts/landing.py | grep -n "state\|lands" 
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:9167:        if (unbuilt := rec.get("unbuilt")) and patch.get("state") != "running":
    scripts/sdlc.py:9265:    if patch.get("state") != "running":
    scripts/sdlc.py:9318:        if (entry.get("patch") or {}).get("state") == "running":
    scripts/sdlc.py:17177:            else "stopped, " if rec.get("stopped")
    scripts/sdlc.py:17200:    elif rec.get("stopped"):
    scripts/sdlc.py:17201:        for problem in rec["stopped"]["problems"]:
    scripts/sdlc.py:17258:    running = [d for d in a.get("deploys") or [] if d.get("running")]
    scripts/sdlc.py:17534:    deploys = [d for d in a.get("deploys") or [] if not d.get("running")]
    scripts/sdlc.py:17661:        rec["stopped"] = (
    scripts/sdlc.py:17665:        rec["mending"] = run_records.mending(Path(root, rec["dir"])) if rec["stopped"] else None
    scripts/board.py:455:        return {"running": False, "ended": {"at": end["at"], "reason": end.get("reason")},
    scripts/board.py:457:    return {"running": False, "interrupted": True}
    3:1585-    one never passes itself: a newest patch round in a state `run_records.PATCH_LIFECYCLE` doesn't
    23:1605-    state = factory.patch_state(root, folder)
    24:1606-    if state and state["state"] not in factory.run_records.PATCH_LIFECYCLE["lands"]:
    25:1607-        said = f"patch round {state['round']}"
    26:1608-        if state["state"] == "stopped":
    27:1609-            out.append(f"{said} stopped: {state['why']}: {build} again")
    28:1610-        elif state["state"] == "running":
    31:1613-            out.insert(0, f"{said} is {state['state']}: {build}")

### Call 57

Command:
    sed -n 1140,1200p scripts/run_records.py; grep -n "PATCH_WHY_RE\|PATCH_OPENED_RE\|PATCH_GATE_RE =" scripts/run_records.py | head; sed -n 273,280p plugins/factory/scripts/train.py
Exit: 0
Output:
                    and m.group(1)[0] == fence[0]
                    and len(m.group(1)) >= len(fence)
                    and not m.group(2).strip()
                ):
                    fence = None
            elif m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
    1163:PATCH_WHY_RE = re.compile(r"^WHY: (.+?)\s*$")
    1174:PATCH_OPENED_RE = re.compile(r"^OPENED-BY: train (\S+)\s*$")
    1176:PATCH_GATE_RE = re.compile(r"^GATE: (\S+) attempt (\d+)\s*$")
    1851:        why = next((m.group(1) for x in stop.splitlines() if (m := PATCH_WHY_RE.match(x))), None)
    1878:TRAIN_ASK_RES = (PATCH_UNTRACKED_RE, PATCH_OPENED_RE, PATCH_CAUSE_RE, PATCH_GATE_RE, PATCH_TERMS_RE)
    1886:        if m := PATCH_OPENED_RE.match(line):
    def _stacked(state: dict, name: str) -> bool:
        """Whether `name` sits where the train wants it: stacked, and on what it should stack on."""
        mine = state["changes"][name]
        onto = train_onto(state, name)
        return bool(mine.get("stacked")) and onto is not None and mine.get("on") == onto


    def train_names(root: Path, folder: Path) -> tuple[dict, dict] | None:

### Call 58

Command:
    sed -n 1,40p tests/test_run_records.py; grep -n "^RULING_RE\|^RULING_BODY_RE\|^RULING_CHANGE_RE" -A3 scripts/run_records.py
Exit: 0
Output:
            [
                ("test", "the diff adds no requirement's test"),
                ("ux", "no page changed"),
            ],
            None,
        )
        assert run_records.skipped_reviews("Built it.\n") == ([], None)


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("report", "read"),
    1214:RULING_RE = re.compile(r"^RULING:\s*(.*?)\s*$", re.I)
    1215-RULING_WHY_RE = re.compile(r"^WHY:\s*(.+?)\s*$", re.I)
    1216-RULING_EVIDENCE_RE = re.compile(r"^EVIDENCE:\s*(.+?)\s*$", re.I)
    1217:RULING_BODY_RE = re.compile(r"^(CONTINUE|STOP|PUT BACK|ORDER|FAULT)\b\s*(.*)$", re.I)
    1218:RULING_CHANGE_RE = re.compile(r"^\d+(?:-[a-z0-9][a-z0-9-]*)?$")
    1219-# A change the marshal adds to the train (604 R1), beside whatever its ruling is.
    1220-RULING_ADD_RE = re.compile(r"^ADD:\s*(.*?)\s*$", re.I)
    1221-# What an agent wraps a line in: backticks, bold or italic marks, a list's dash.

### Call 59

Command:
    cat >> tests/test_run_records.py <<'EOF'


    @pytest.mark.portable
    def test_a_fault_names_one_or_two_changes() -> None:
        """614 R1: a `FAULT` reads with one change or more, split by commas or spaces, in backticks or
        bold, in the order it names them, so `marshal_check()` can refuse a third with its reason; a
        `PUT BACK` still takes one alone, and a `FAULT` naming none reads as no ruling."""
        read = run_records.read_ruling
        shapes = {
            "RULING: FAULT 101\nWHY: x\nEVIDENCE: FAIL a\n": ["101"],
            "RULING: FAULT 101, 102-b\nWHY: x\n": ["101", "102-b"],
            "RULING: `FAULT 102 101`\nWHY: x\n": ["102", "101"],
            "**RULING: fault `101-a`, **102**.**\nWHY: x\n": ["101-a", "102"],
            "RULING: FAULT 101, 102, 103\nWHY: x\n": ["101", "102", "103"],
        }
        for text, changes in shapes.items():
            got = read(text)
            assert got is not None and (got["kind"], got["changes"]) == ("FAULT", changes), (text, got)
            assert got["said"] == f"FAULT {', '.join(changes)}", got
        assert read("RULING: FAULT\nWHY: x\n") is None
        assert read("RULING: PUT BACK 101, 102\nWHY: x\n") is None
    EOF
    uv run --quiet --group dev pytest -q tests/test_run_records.py::test_a_fault_names_one_or_two_changes 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: ('RULING: FAULT 101, 102-b
    E             WHY: x
    E             ', None)
    E           assert (None is not None)

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    t = p.read_text()
    old = '''    wants = {"PUT BACK": 1, "FAULT": 1}.get(kind, 0)
        if (kind == "ORDER" and not changes) or (kind != "ORDER" and len(changes) != wants):
            return None'''
    new = '''    # `ORDER` and `FAULT` name one or more (614 R1: how many a `FAULT` may is `marshal_check()`'s).
        wants = {"PUT BACK": 1}.get(kind, 0)
        if kind in ("ORDER", "FAULT"):
            if not changes:
                return None
        elif len(changes) != wants:
            return None'''
    assert old in t
    t = t.replace(old, new)
    t = t.replace('''    shapes agents write read: a line in backticks or bold, indented, a lowercase keyword, a
        trailing period, changes split by commas or spaces. None when no such line names an answer
        with the changes it takes: `PUT BACK` and `FAULT` one, `ORDER` one or more, the others none.''', '''    shapes agents write read: a line in backticks or bold, indented, a lowercase keyword, a
        trailing period, changes split by commas or spaces. None when no such line names an answer
        with the changes it takes: `PUT BACK` one, `ORDER` and `FAULT` one or more (614 R1), the
        others none.''')
    p.write_text(t)
    EOF
    uv run --quiet --group dev pytest -q tests/test_run_records.py::test_a_fault_names_one_or_two_changes "tests/test_train.py::test_a_ruling_reads_in_the_shapes_agents_write" 2>&1 | grep -E "^E|passed|failed" | head -4
Exit: 0
Stages: 0 0 0
Output:
    2 passed in 0.23s

### Call 61

Command:
    sed -n 531,610p plugins/factory/scripts/train.py; grep -n '"train",' -A30 plugins/factory/scripts/factory.py | grep -n "arg(\|def cli_train\|cmd_train" | head -20
Exit: 0
Stages: 0 0 0
Output:
            return _train_patch(main, state, patch)
        if eject:
            return _train_eject(main, state, eject)
        if stop:
            return _train_stop(main, state)
        return _train_reading(main, cfg, state)


    def _train_begin(
        main: Path,
    35:15850-    arg("--begin", nargs="+", metavar="NNN", help="start one over these changes"),
    36:15851-    arg("--by", choices=BY_VALUES, help="who passed the batch's gate"),
    37:15852-    arg("--eject", metavar="NNN", help="put the change at fault back, and go on"),
    38:15853-    arg("--stop", action="store_true", help="put every unlanded change back"),
    39:15854-    arg("--run", action="store_true", help="take every step until done or a stop"),
    40:15855-    arg("--cancel", action="store_true", help="stop a running loop between steps"),
    41:15856-    arg("--patch", metavar="NNN", help="open the patch round the reading names (581)"),
    42:15857-    arg(
    49:15864-def cli_train(root: Path, args) -> int:
    50:15865-    return train.cmd_train(

### Call 62

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/run_records.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old, t.count(old))
        t = t.replace(old, new)
    rep('''PATCH_TERMS_RE = re.compile(r"^TERMS: ([a-z]+): (.+?)\\s*$")
    PATCH_RECORDS = {''', '''PATCH_TERMS_RE = re.compile(r"^TERMS: ([a-z]+): (.+?)\\s*$")
    # One of a pair of train rounds run at once (614 R3): the lower change's ask names the change
    # above it (`ABOVE`), the upper's the change below it (`BELOW`).
    PATCH_PAIRED_RE = re.compile(r"^PAIRED-(ABOVE|BELOW): (\\S+)\\s*$")
    # A paired upper round's done record (614 R6): gated at the tip, never by a round gate of its own.
    PATCH_GATE_TIP = "GATE: tip"
    # A paired upper round the train set aside (614 R8), `build/patch-<k>.aside.md`: its `WHY:`, each
    # path it shared with the lower round, and the worktree's tree as it was set aside.
    PATCH_SHARED_RE = re.compile(r"^SHARED: (.+?)\\s*$")
    PATCH_ASIDE_TREE_RE = re.compile(r"^ASIDE-TREE: ([0-9a-f]{40,64})\\s*$")
    PATCH_RECORDS = {''')
    rep('''    "amended": "build/patch-{k}.amended", "fixes": "build/patch-{k}.fixes",
        "reviews": "reviews/patch-{k}",''', '''    "amended": "build/patch-{k}.amended", "fixes": "build/patch-{k}.fixes",
        "aside": "build/patch-{k}.aside.md", "reviews": "reviews/patch-{k}",''')
    rep('''PATCH_LIFECYCLE = {
        "states": ("running", "done", "stopped"),''', '''PATCH_LIFECYCLE = {
        "states": ("running", "done", "stopped", "aside"),''')
    rep('''        ("running", "done", "patch-verdicts --record"),
            ("running", "stopped", "patch-verdicts --record"),
        ),''', '''        ("running", "done", "patch-verdicts --record"),
            ("running", "stopped", "patch-verdicts --record"),
            # A paired upper round whose paths the lower round's share, run again (614 R8).
            ("running", "aside", "train --aside"),
            ("aside", "running", "train --patch"),
            ("aside", "running", "patch"),
        ),''')
    rep('''    """How a patch round whose records are `name` stands, `{state, why}`: `done` with a vouched
        done record, `stopped` with a vouched stop record (its `WHY:`), else `running`."""
        if _vouched_record(folder, name["done"], ledger) is not None:
            return {"state": "done", "why": None}
        stop = _vouched_record(folder, name["stop"], ledger)
        if stop is not None:
            why = next((m.group(1) for x in stop.splitlines() if (m := PATCH_WHY_RE.match(x))), None)
            return {"state": "stopped", "why": why or "no WHY: line"}
        return {"state": "running", "why": None}''', '''    """How a patch round whose records are `name` stands, `{state, why}`: `done` with a vouched
        done record, `stopped` with a vouched stop record (its `WHY:`), `aside` with a vouched aside
        record (its `WHY:`, 614 R8), else `running`."""
        if _vouched_record(folder, name["done"], ledger) is not None:
            return {"state": "done", "why": None}
        for record, state in (("stop", "stopped"), ("aside", "aside")):
            text = _vouched_record(folder, name[record], ledger)
            if text is not None:
                why = next((m.group(1) for x in text.splitlines() if (m := PATCH_WHY_RE.match(x))), None)
                return {"state": state, "why": why or "no WHY: line"}
        return {"state": "running", "why": None}''')
    rep('''TRAIN_ASK_RES = (PATCH_UNTRACKED_RE, PATCH_OPENED_RE, PATCH_CAUSE_RE, PATCH_GATE_RE, PATCH_TERMS_RE)''',
    '''TRAIN_ASK_RES = (
        PATCH_UNTRACKED_RE, PATCH_OPENED_RE, PATCH_CAUSE_RE, PATCH_GATE_RE, PATCH_TERMS_RE,
        PATCH_PAIRED_RE,
    )  # fmt: skip''')
    p.write_text(t)
    EOF
    sed -n 1880,1900p scripts/run_records.py
Exit: 0
Output:
        out: dict = {"answers": [], "directions": [], "kept": []}
        bases = 0
        for line in filter(None, text.splitlines()):
            if m := PATCH_ANSWER_RE.match(line):
                out["answers"].append(m.group(1))
            elif m := PATCH_KEPT_RE.match(line):
                out["kept"].append(f"{m.group(1)} {m.group(2)}")
            elif m := PATCH_DIRECTION_RE.match(line):
                out["directions"].append(m.group(1))
            elif PATCH_BASE_RE.match(line):
                bases += 1
            elif not any(r.match(line) for r in TRAIN_ASK_RES):
                return None
        return out if bases == 1 else None


    # The ask record's lines besides what it builds (`PATCH_UNTRACKED_RE`'s, and a train round's, 581).
    TRAIN_ASK_RES = (
        PATCH_UNTRACKED_RE, PATCH_OPENED_RE, PATCH_CAUSE_RE, PATCH_GATE_RE, PATCH_TERMS_RE,
        PATCH_PAIRED_RE,

### Call 63

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old, t.count(old))
        t = t.replace(old, new)
    rep('''    """Patch round `k`'s ask record (R10) as `{answers, kept, directions, base, untracked, opened,
        cause, gate, terms}`, `kept` each `{round, role, change}`; a round a landing train opened (581
        R4) has `opened` its `began` (else None), its `cause`, the red `gate` it was opened for
        (`{file, attempt}`) and the `terms` the landing showed, by kind; None when it is missing, a
        line of it won't read, or it holds other than exactly one `BASE-TREE:` line."""''', '''    """Patch round `k`'s ask record (R10) as `{answers, kept, directions, base, untracked, opened,
        cause, gate, terms, paired_above, paired_below}`, `kept` each `{round, role, change}`; a round
        a landing train opened (581 R4) has `opened` its `began` (else None), its `cause`, the red
        `gate` it was opened for (`{file, attempt}`) and the `terms` the landing showed, by kind; one
        of a pair (614 R3) names the change it runs beside, above it or below it (else None). None
        when it is missing, a line of it won't read, or it holds other than exactly one `BASE-TREE:`
        line."""''')
    rep('''    out: dict = {"answers": [], "kept": [], "directions": [], "base": None, "untracked": [],
                     "opened": None, "cause": None, "gate": None, "terms": {}}  # fmt: skip
        for line in filter(None, lines):
            if m := run_records.PATCH_OPENED_RE.match(line):''', '''    out: dict = {"answers": [], "kept": [], "directions": [], "base": None, "untracked": [],
                     "opened": None, "cause": None, "gate": None, "terms": {},
                     "paired_above": None, "paired_below": None}  # fmt: skip
        for line in filter(None, lines):
            if m := run_records.PATCH_PAIRED_RE.match(line):
                out[f"paired_{m.group(1).lower()}"] = m.group(2)
                continue
            if m := run_records.PATCH_OPENED_RE.match(line):''')
    rep('''    """The newest patch round whose ask record the records ledger vouches for, as `{round, state,
        why}`: `done` with a vouched done record, `stopped` with a vouched stop record (its `WHY:`),
        else `running`; None with none. An ask record the ledger doesn't vouch for opens nothing."""
        for k in reversed(patch_rounds(folder)):
            if not vouched(root, folder, patch_path(folder, k, "ask")):
                continue
            if vouched(root, folder, patch_path(folder, k, "done")):
                return {"round": k, "state": "done", "why": None}
            stop = patch_path(folder, k, "stop")
            if vouched(root, folder, stop):
                lines = stop.read_text(encoding="utf-8").splitlines()
                why = next(
                    (m.group(1) for x in lines if (m := run_records.PATCH_WHY_RE.match(x))), None
                )
                return {"round": k, "state": "stopped", "why": why or "no WHY: line"}
            return {"round": k, "state": "running", "why": None}
        return None''', '''    """The newest patch round whose ask record the records ledger vouches for, as `{round, state,
        why}`: `done` with a vouched done record, `stopped` with a vouched stop record (its `WHY:`),
        `aside` with a vouched aside record (its `WHY:`, 614 R8), else `running`; None with none. An
        ask record the ledger doesn't vouch for opens nothing."""
        for k in reversed(patch_rounds(folder)):
            if not vouched(root, folder, patch_path(folder, k, "ask")):
                continue
            if vouched(root, folder, patch_path(folder, k, "done")):
                return {"round": k, "state": "done", "why": None}
            for record, state in (("stop", "stopped"), ("aside", "aside")):
                path = patch_path(folder, k, record)
                if vouched(root, folder, path):
                    lines = path.read_text(encoding="utf-8").splitlines()
                    why = next(
                        (m.group(1) for x in lines if (m := run_records.PATCH_WHY_RE.match(x))), None
                    )
                    return {"round": k, "state": state, "why": why or "no WHY: line"}
            return {"round": k, "state": "running", "why": None}
        return None''')
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old, t.count(old))
        t = t.replace(old, new)
    # _train_verdicts: the upper round of a pair is gated at the tip
    rep('''    out.update(review={"due": due, "why": why, "roles": roles}, missing=missing)
        last = attempts[-1] if attempts else None
        if last and last["verdict"] != "PASS" and patch_fixes(folder, k) < len(attempts):
            if len(attempts) > factory.PATCH_FIXES:
                return stop(f"the gate was red {len(attempts)} times")
            return {**out, "next": "fix"}
        gate_due = last is None or last["verdict"] != "PASS" or last["build"] != built''', '''    out.update(review={"due": due, "why": why, "roles": roles}, missing=missing)
        last = attempts[-1] if attempts else None
        # The upper round of a pair is gated at the tip, never by a round gate of its own (614 R6).
        tip = ask["paired_below"] is not None
        if not tip and last and last["verdict"] != "PASS" and patch_fixes(folder, k) < len(attempts):
            if len(attempts) > factory.PATCH_FIXES:
                return stop(f"the gate was red {len(attempts)} times")
            return {**out, "next": "fix"}
        gate_due = not tip and (last is None or last["verdict"] != "PASS" or last["build"] != built)''')
    rep('''    landing didn't show (`terms_stop()`)."""
        k = out["round"]''', '''    landing didn't show (`terms_stop()`). The upper round of a pair (its ask `PAIRED-BELOW`, 614 R6)
        never names a gate or a fix: it is gated at the tip."""
        k = out["round"]''')
    # done record: GATE: tip
    rep('''            done += "".join(f"KEPT: patch-{k}: {line}\\n" for line in out.get("kept") or [])
                done += f"DONE-TREE: {factory.worktree_tree(root)}\\n"''', '''            done += "".join(f"KEPT: patch-{k}: {line}\\n" for line in out.get("kept") or [])
                done += f"DONE-TREE: {factory.worktree_tree(root)}\\n"
                if (factory.patch_asks(root, folder).get(k) or {}).get("paired_below"):
                    done += f"{factory.run_records.PATCH_GATE_TIP}\\n"  # never round-gated (614 R6)''')
    rep('''    `build/patch-<k>.done.md` saying whether it was reviewed; on `stop`,''', '''    `build/patch-<k>.done.md` saying whether it was reviewed, and for a paired upper round that its
        gate is the tip's (`GATE: tip`, 614 R6); on `stop`,''')
    # done_record reads the gate
    rep('''    """A done round's record (581 R8, R12): `{kept, tree}`, its `KEPT:` lines as `<role>:
        <change>` each and its `DONE-TREE:`, or None when round `k` isn't done."""
        path = factory.patch_path(folder, k, "done")
        if not factory.vouched(root, folder, path):
            return None
        out: dict = {"kept": [], "tree": None}
        for line in path.read_text(encoding="utf-8").splitlines():
            if m := factory.run_records.PATCH_KEPT_RE.match(line):''', '''    """A done round's record (581 R8, R12): `{kept, tree, tip}`, its `KEPT:` lines as `<role>:
        <change>` each, its `DONE-TREE:` and whether it was gated at the tip alone (`GATE: tip`, 614
        R6), or None when round `k` isn't done."""
        path = factory.patch_path(folder, k, "done")
        if not factory.vouched(root, folder, path):
            return None
        out: dict = {"kept": [], "tree": None, "tip": False}
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip() == factory.run_records.PATCH_GATE_TIP:
                out["tip"] = True
            elif m := factory.run_records.PATCH_KEPT_RE.match(line):''')
    # open_train_round: check_only and paired lines
    rep('''def open_train_round(root: Path, folder: Path, began: str, need: dict) -> tuple[dict | None, str]:''',
    '''def open_train_round(
        root: Path, folder: Path, began: str, need: dict, check_only: bool = False
    ) -> tuple[dict | None, str]:''')
    rep('''    (`BASE-TREE:`) and each untracked path outside the folder. Writes nothing else but the step
        the board shows. Refused while its newest round runs, stopped, or is done and not yet amended
        in: the train takes that round's step, or halts on it, first. The round, or None and why."""''', '''    (`BASE-TREE:`) and each untracked path outside the folder; one of a pair (614 R3) names the
        change it runs beside, `PAIRED-ABOVE:` or `PAIRED-BELOW:` (`need`'s `paired_above` or
        `paired_below`). Writes nothing else but the step the board shows, and with `check_only`
        nothing at all. Refused while its newest round runs, stopped, or is done and not yet amended
        in: the train takes that round's step, or halts on it, first; a round set aside has ended. The
        round, or None and why."""''')
    rep('''    k = max(factory.patch_rounds(folder), default=0) + 1
        lines = [f"OPENED-BY: train {began}", f"CAUSE: {need['cause']}"]''', '''    k = max(factory.patch_rounds(folder), default=0) + 1
        if check_only:
            return {"change": folder.name, "round": k, "cause": need["cause"]}, ""
        lines = [f"OPENED-BY: train {began}", f"CAUSE: {need['cause']}"]
        lines += [f"PAIRED-{side.upper()}: {need[f'paired_{side}']}" for side in ("above", "below")
                  if need.get(f"paired_{side}")]  # fmt: skip''')
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 65

Command:
    cat plugins/factory/prompts/patch.md; grep -n '"patch":' plugins/factory/scripts/factory.py | head -5
Exit: 0
Stages: 0 0
Output:
    ## fix

    The gate failed on patch round ${round}: read ${rel}/build/patch-${round}.gate.md, fix what it shows, then report, ending with ## Evidence.

    ## train

    A landing train holding this change found something in it, and the person's yes to the landing covers patch round ${round}, which the train opened on the change as it is stacked: fix what follows, editing only what it needs, and run no git

    ## gate

    The landing gate failed on the stack up to this change: read ${file}, fix what it shows, and name each failure you fixed on a line of its own, `- FIXED: <the failing test or check, as the output names it>`. If nothing in this change causes

    ## decide

    A fix that needs a requirement changed, another impact, or a call only the person can make is not yours to build here: write it in your report as `- DECISION: [blocking] <the question>`, build none of it, and the train stops for the person.
    359:    "patch": {"review_lines": 200},
    8945:PATCH_TASK_STEP = {"patch": "build", "patch-fix": "fix", "patch-review": "review",
    9144:    "land-checks": "approver", "patch": "builder", "patch-fix": "builder",
    9154:    "patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework", "patch-mend": "mend",
    9220:        "land-arbitrate": {"main": "round diff", "patch": "round base paths"},

### Call 66

Command:
    sed -n 9195,9230p plugins/factory/scripts/factory.py
Exit: 0
Output:
                     "no-decision": "", "confirm": "problems", "reason": "", "risk": "problems",
                     "arbitrate": "problems"},
            "reask": {"builder": "rel round"},
            "resolve": {"main": "files", "gone": "gone inbox"},
            "train-resolve": {"main": "count base change files",
                              "change": "name this title pre rel spec", "this": "",
                              "deleted": "path side commit base kept stage moved"},
            "land-review": {"main": "round what diff", "rebased": "base why", "resolved": "round",
                            "replayed": "", "clean": ""},
            "land-arbitrate": {"main": "round diff", "patch": "round base paths"},
            "land-checks": {"main": "approved current changed removed"},
            "marshal": {"plan": "count call change", "ruling": "why change failure call red",
                        "records": "order changes calls failures instructions candidates"},
            "patch": {"main": "round rel", "answers": "answers", "kept": "kept",
                      "direction": "id words", "fix": "round rel", "train": "round rel",
                      "gate": "file", "decide": ""},
            "patch-review": {"main": "round base paths", "train": "round base paths kept"},
            "autopilot": {"wave": "brief", "intent": "brief seed template"},
        }.items()
    }  # fmt: skip

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''                  "gate": "file", "decide": ""},'''
    assert t.count(old) == 1
    t = t.replace(old, '''                  "gate": "file", "decide": "", "paired": "change evidence"},''')
    p.write_text(t)
    p = Path("plugins/factory/prompts/patch.md")
    t = p.read_text()
    old = '''## decide
    '''
    t = t.replace(old, '''## paired

    ${change}, below this change in the train, has its own patch round running beside this one, for its own fault in the same red: these lines of the red are its, so leave them alone, and fix only what this change causes:${evidence}This round is gated at the tip of the train, once both rounds are amended in, never by a round gate of its own.

    ## decide
    ''')
    p.write_text(t)
    EOF
    grep -n "paired" plugins/factory/prompts/patch.md
Exit: 0
Output:
    36:## paired

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old[:80], t.count(old))
        t = t.replace(old, new)

    rep('''RULING_ANSWERS = ("CONTINUE", "PUT BACK", "STOP", "ORDER")
    ''', '''RULING_ANSWERS = ("CONTINUE", "PUT BACK", "STOP", "ORDER")
    # The most changes one `FAULT` may lay a red tip on (614 R1): two, whose rounds run at once.
    PAIRED_FAULTS = 2
    ''')

    rep('''    """Why a `ruling` read from `call`'s reply is never acted on (R7, R11, R24), or None: an answer
        the call doesn't take (the plan `ORDER` or `CONTINUE`, a red tip `FAULT` or `CONTINUE`, any
        other call any but `FAULT`), a `PUT BACK` or `FAULT` naming no live change, a `PUT BACK`,
        `STOP` or `FAULT` with no `WHY:`, an `ORDER` that fails `order_refusal()`, a `FAULT` whose
        evidence `_fault_refusal()` refuses."""
        kind, why = ruling["kind"], call["why"]
        allowed = MARSHAL_ANSWERS.get(why, RULING_ANSWERS)
        if kind not in allowed:
            return f"{kind} isn't an answer at a {why} call, which takes {' or '.join(allowed)}"
        live = train_live(state)
        named = None
        if kind in ("PUT BACK", "FAULT"):
            ident = ruling["changes"][0]
            named = next((n for n in live if factory.names_change(n, ident)), None)
            if named is None:
                return f"{kind} names {ident}, which isn't a live change of the train"
        if kind in ("PUT BACK", "STOP", "FAULT") and not ruling["why"]:
            return f"{kind} gives no WHY:"
        if kind == "ORDER":
            return order_refusal(cfg, state, ruling["changes"])
        if kind == "FAULT":
            return _fault_refusal(state, trees, call, named, ruling["evidence"])
        return None''', '''    """Why a `ruling` read from `call`'s reply is never acted on (R7, R11, R24), or None: an answer
        the call doesn't take (the plan `ORDER` or `CONTINUE`, a red tip `FAULT` or `CONTINUE`, any
        other call any but `FAULT`), a `PUT BACK` or `FAULT` naming no live change, a `FAULT` naming
        more than `PAIRED_FAULTS` changes or one twice (614 R1), a `PUT BACK`, `STOP` or `FAULT` with
        no `WHY:`, an `ORDER` that fails `order_refusal()`, a `FAULT` whose evidence `_fault_proof()`
        refuses. A `FAULT` it passes holds what that proved, `proofs` (614 R2), for `_act()`."""
        kind, why = ruling["kind"], call["why"]
        allowed = MARSHAL_ANSWERS.get(why, RULING_ANSWERS)
        if kind not in allowed:
            return f"{kind} isn't an answer at a {why} call, which takes {' or '.join(allowed)}"
        live = train_live(state)
        named: list[str] = []
        if kind == "FAULT" and len(ruling["changes"]) > PAIRED_FAULTS:
            return (f"FAULT names {len(ruling['changes'])} changes, past the {PAIRED_FAULTS} one "
                    "ruling may lay a red on")  # fmt: skip
        if kind in ("PUT BACK", "FAULT"):
            for ident in ruling["changes"]:
                found = next((n for n in live if factory.names_change(n, ident)), None)
                if found is None:
                    return f"{kind} names {ident}, which isn't a live change of the train"
                if found in named:
                    return f"{kind} names {found} twice"
                named.append(found)
        if kind in ("PUT BACK", "STOP", "FAULT") and not ruling["why"]:
            return f"{kind} gives no WHY:"
        if kind == "ORDER":
            return order_refusal(cfg, state, ruling["changes"])
        if kind == "FAULT":
            proofs, refused = _fault_proof(state, trees, call, named, ruling["evidence"])
            ruling["proofs"] = proofs
            return refused
        return None''')

    rep('''def _order_live(state: dict, names: list[str]) -> None:''', '''def _fault_proof(state: dict, trees: dict[str, Path], call: dict, names: list[str],
                     evidence: list[str]) -> tuple[dict[str, list[str]], str | None]:  # fmt: skip
        """What a `FAULT` on live changes `names` proves (614 R2), each proven change with the
        `EVIDENCE:` lines that prove it, in `names`' order, or why the ruling is refused. One change is
        `_fault_refusal()`'s, as 596 R24 checks it. Of two, each line must pass the same whole-line
        checks (`_whole_lines()`, `EVIDENCE_MIN`, R19), and proves the one change whose own vouched
        reds hold it whole (`_own_reds()`), or that alone edits a path it names (`_names_path()`); a
        line that would prove both proves neither, and a line that proves neither refuses the ruling.
        A change no line proves is left out, `unproven`, by `_act()`."""
        if len(names) == 1:
            why = _fault_refusal(state, trees, call, names[0], evidence)
            return ({} if why else {names[0]: list(evidence)}), why
        if not evidence:
            return {}, "FAULT quotes no EVIDENCE: line from the red output"
        red = call.get("red") or {}
        tail = _whole_lines(_red_tail(state, trees, red)) if red else set()
        edits = {n: _own_paths(state, trees, n) for n in train_live(state)}
        only = {n: edits[n] - set().union(*(p for o, p in edits.items() if o != n)) for n in names}
        own = {n: _whole_lines(_own_reds(trees, n, red)) if red else set() for n in names}
        proofs: dict[str, list[str]] = {}
        for said in evidence:
            line = said.strip()
            if len(line) < EVIDENCE_MIN:
                return {}, (f"EVIDENCE {line!r} is shorter than {EVIDENCE_MIN} characters: quote a "
                            "whole line")  # fmt: skip
            if line not in tail:
                where = _red_said(red) if red else "?"
                return {}, f"EVIDENCE {line!r} isn't a whole line of the red output of {where}"
            hits = [n for n in names if line in own[n] or _names_path(line, only[n])]
            if len(hits) == 2:
                return {}, (f"EVIDENCE {line!r} would prove both {names[0]} and {names[1]}, so it "
                            "proves neither: quote a line only one of them holds")  # fmt: skip
            if not hits:
                return {}, (f"EVIDENCE {line!r} is in no red gate of {names[0]}'s or {names[1]}'s "
                            "own and names no path only one of them edits")  # fmt: skip
            proofs.setdefault(hits[0], []).append(said)
        return {n: proofs[n] for n in names if n in proofs}, None


    def _order_live(state: dict, names: list[str]) -> None:''')

    rep('''    """A checked ruling acted on (R10, R24): `ORDER` re-orders the live changes (the same order is
        `CONTINUE`); `PUT BACK` lays the fault on its change, cause `marshal`, for the reading to eject;
        `STOP` halts the train for the person; `FAULT` names the change the red is laid on."""''', '''    """A checked ruling acted on (R10, R24): `ORDER` re-orders the live changes (the same order is
        `CONTINUE`); `PUT BACK` lays the fault on its change, cause `marshal`, for the reading to eject;
        `STOP` halts the train for the person; `FAULT` names the change the red is laid on, `fault`,
        and with a pair (614 R2) both, `faults`, in the train's order, each one's proving lines in
        `proofs` and a change no line proved in `unproven`."""''')
    rep('''    elif kind == "FAULT":
            call["fault"] = next(
                n for n in train_live(state) if factory.names_change(n, ruling["changes"][0])
            )
            call["evidence"], call["reason"] = ruling["evidence"], ruling["why"]''', '''    elif kind == "FAULT":
            proofs = ruling.get("proofs") or {}
            named = [n for i in ruling["changes"] for n in train_live(state) if factory.names_change(n, i)]
            call["faults"] = [n for n in train_live(state) if n in proofs]
            call["fault"] = call["faults"][0]
            call["proofs"] = {n: proofs[n] for n in call["faults"]}
            call["unproven"] = [n for n in named if n not in proofs]
            call["evidence"], call["reason"] = ruling["evidence"], ruling["why"]''')
    rep('''        *(f"EVIDENCE: {e}" for e in (ruling or {}).get("evidence") or []),
            *(f"ADD: {a['change']}: {a['outcome']}" for a in call.get("adds") or []),''', '''        *(f"EVIDENCE: {e}" for e in (ruling or {}).get("evidence") or []),
            *(f"UNPROVEN: {n}" for n in call.get("unproven") or []),
            *(f"ADD: {a['change']}: {a['outcome']}" for a in call.get("adds") or []),''')
    rep('''    """`run_records.MARSHAL_CHECKED` for `call` (R14): the call (why, on what failure), the
        ruling as read and its outcome, an accepted `FAULT`'s with `bisect skipped` (R24), vouched
        before it is written; why not, or None."""''', '''    """`run_records.MARSHAL_CHECKED` for `call` (R14): the call (why, on what failure), the
        ruling as read and its outcome, an accepted `FAULT`'s with `bisect skipped` (R24) and each
        change it named that no line proved (`UNPROVEN:`, 614 R2), vouched before it is written; why
        not, or None."""''')
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old[:80], t.count(old))
        t = t.replace(old, new)
    rep('''    if marshal_on(state) and m >= 2 and tip_red is not None:
            # 596 R24: before any bisect, the marshal may lay the red on a change, on quoted
            # evidence; once, and never again on a red still holding a line an accepted fault quoted.
            key = f"gate {_red_said(tip_red)}"
            call = _call_for(state, key)
            if _settled(call, "FAULT") and call["fault"] in live:
                fault = call["fault"]
                reason = (f"the gate failed at the tip (exit {tip_red['exit']}), in {tip_red['file']}, "
                          f"and the marshal laid it on {fault}: {call.get('reason')}")  # fmt: skip
                return {"next": "eject", "change": fault, "reason": reason,
                        "prefix": live.index(fault) + 1, "red": tip_red}  # fmt: skip''', '''    if tip_red is not None and (upper := _pair_rerun(state, trees, tip_red, live)):
            # 614 R9: a red tip after a pair still holding its evidence is the upper side's: its
            # round runs again on it, with no marshal call and no bisect.
            reason = (f"the gate failed at the tip (exit {tip_red['exit']}), in {tip_red['file']}, "
                      f"still holding a line of the fault {upper}'s paired round was opened for")
            return {"next": "eject", "change": upper, "reason": reason,
                    "prefix": live.index(upper) + 1, "red": tip_red, "rerun": True}  # fmt: skip
        if marshal_on(state) and m >= 2 and tip_red is not None:
            # 596 R24: before any bisect, the marshal may lay the red on a change, on quoted
            # evidence; once, and never again on a red still holding a line an accepted fault quoted.
            key = f"gate {_red_said(tip_red)}"
            call = _call_for(state, key)
            faults = [n for n in (call or {}).get("faults") or [(call or {}).get("fault")] if n in live]
            if _settled(call, "FAULT") and faults:
                fault = faults[0]
                reason = (f"the gate failed at the tip (exit {tip_red['exit']}), in {tip_red['file']}, "
                          f"and the marshal laid it on {' and '.join(faults)}: "
                          f"{call.get('reason')}")  # fmt: skip
                # With two proven, the lower's round opens with the upper's beside it (614 R3).
                return {"next": "eject", "change": fault, "reason": reason,
                        "prefix": live.index(fault) + 1, "red": tip_red,
                        "with": faults[1] if len(faults) == 2 else None}  # fmt: skip''')
    rep('''    ejects as any red does, its reason naming `bisect_check` (R8)."""
        base = state["base"]''', '''    ejects as any red does, its reason naming `bisect_check` (R8). A settled `FAULT` that proved two
        changes names the lower, `with` the upper (614 R3); a red after a pair that still holds its
        evidence names the upper again, `rerun` (614 R9, `_pair_rerun()`)."""
        base = state["base"]''')

    rep('''def _fault_said(state: dict, trees: dict[str, Path], tip_red: dict) -> bool:''', '''def _paired_call(state: dict) -> dict | None:
        """The newest settled `FAULT` that laid a red on two changes (614 R2), or None."""
        calls = [c for c in _marshal_calls(state) if _settled(c, "FAULT")] if marshal_on(state) else []
        return next((c for c in reversed(calls) if len(c.get("faults") or []) == 2), None)


    def paired_evidence(state: dict, lower: str) -> list[str]:
        """The `EVIDENCE:` lines that proved change `lower`'s fault, for the prompt of the round beside
        its own (614 R6): from the newest `FAULT` that laid the red on it and one above it."""
        call = _paired_call(state)
        return list((call or {}).get("proofs", {}).get(lower) or []) if call else []


    def _pair_rerun(state: dict, trees: dict[str, Path], tip_red: dict, live: list[str]) -> str | None:
        """The upper change of the newest pair (`_paired_call()`) when the tip's red `tip_red` holds any
        `EVIDENCE:` line of that `FAULT`, whole and no shorter than `EVIDENCE_MIN` (R19), and the upper
        change's newest train round is its paired one, amended in (614 R9); else None. Once that
        round's rerun opens it is the newest, so the rerun happens once."""
        call = _paired_call(state)
        if call is None or state.get("by") not in TRAIN_PATCHERS:
            return None
        lower, upper = call["faults"]
        if upper not in live or upper not in trees:
            return None
        tail = _whole_lines(_red_tail(state, trees, tip_red))
        lines = {e.strip() for e in call.get("evidence") or [] if len(e.strip()) >= EVIDENCE_MIN}
        if not lines & tail:
            return None
        tree = trees[upper]
        folder = tree / factory.work_rel(tree) / upper
        rounds = factory.patch_round.train_rounds(tree, folder, state.get("began"))
        k = max(rounds, default=None)
        if k is None or rounds[k].get("paired_below") != lower:
            return None
        return upper if k in factory.patch_round.patch_amended(tree, folder) else None


    def _fault_said(state: dict, trees: dict[str, Path], tip_red: dict) -> bool:''')
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old[:80], t.count(old))
        t = t.replace(old, new)
    rep('''    def patching(name: str, need: dict, failure: str | None = None) -> int:
            """The round the train opens on change `name` for `need` (581 R1, R2), unless its cap or a
            loop halts the train for the person first (R11, R12); then, past those halts, the marshal
            asked first on a loop or a change that already had a round in this train (596 R8 (a),
            (b)), once for `failure`."""
            tree = trees[name]
            folder = tree / factory.work_rel(tree) / name
            if why := _patch_halt(tree, folder, state, need, trees):
                return ejecting(name, why, "patch")
            if _marshal_due(state, failure):
                row = next((r for r in state.get("failures") or [] if r["key"] == failure), None)
                if _loops(state, row):
                    return asking("loop", name, failure)
                if factory.patch_round.train_rounds(tree, folder, state.get("began")):
                    return asking("round", name, failure)
            state["changes"][name]["patching"] = need
            return done("patch", name, cause=need["cause"],
                        **{k: v for k, v in need.items() if k != "cause"})  # fmt: skip''', '''    def patching(name: str, need: dict, failure: str | None = None, upper: str | None = None,
                     rerun: bool = False) -> int:  # fmt: skip
            """The round the train opens on change `name` for `need` (581 R1, R2), unless its cap or a
            loop halts the train for the person first (R11, R12); then, past those halts, the marshal
            asked first on a loop or a change that already had a round in this train (596 R8 (a),
            (b)), once for `failure`, but on a rerun after a pair (614 R9). With `upper`, the change
            above it the same `FAULT` proved, both rounds open at once (614 R3) unless `pair_open()`
            says otherwise, and then `name`'s alone, as ever."""
            tree = trees[name]
            folder = tree / factory.work_rel(tree) / name
            if why := _patch_halt(tree, folder, state, need, trees):
                return ejecting(name, why, "patch")
            if _marshal_due(state, failure) and not rerun:
                row = next((r for r in state.get("failures") or [] if r["key"] == failure), None)
                if _loops(state, row):
                    return asking("loop", name, failure)
                if factory.patch_round.train_rounds(tree, folder, state.get("began")):
                    return asking("round", name, failure)
            if upper and pair_open(state, trees, name, upper, need, failure):
                need = {**need, "with": upper}
            state["changes"][name]["patching"] = need
            return done("patch", name, cause=need["cause"],
                        **{k: v for k, v in need.items() if k != "cause"})  # fmt: skip''')
    rep('''    # What the last reading named a round for is named again or not at all (581 R4).
        for mine in state["changes"].values():
            mine.pop("patching", None)''', '''    # What the last reading named a round for, or set aside, is named again or not at all (581 R4,
        # 614 R8).
        for mine in state["changes"].values():
            mine.pop("patching", None)
            mine.pop("aside", None)''')
    rep('''    if state["by"] in TRAIN_PATCHERS:
            for name in live:
                tree = trees.get(name)
                if tree is None:
                    continue  # step 1 stops on it
                folder = tree / factory.work_rel(tree) / name
                step = _round_step(tree, folder, state, cfg)
                if step is None:
                    continue
                nxt = step.pop("next")''', '''    if state["by"] in TRAIN_PATCHERS:
            for name in live:
                tree = trees.get(name)
                if tree is None:
                    continue  # step 1 stops on it
                folder = tree / factory.work_rel(tree) / name
                step = _round_step(tree, folder, state, cfg)
                if upper := _paired_above(state, trees, name):
                    # A pair's two rounds, read together (614 R5, R7, R8, R11).
                    said = _pair_step(state, cfg, trees, name, upper, step)
                    if said is None:
                        continue
                    name, step = said["change"], said["step"]
                    tree = trees[name]
                    folder = tree / factory.work_rel(tree) / name
                    if step["next"] == "patch-aside":
                        state["changes"][name]["aside"] = step["shared"]
                        return done("patch-aside", name, round=step["round"], shared=step["shared"])
                if step is None:
                    continue
                nxt = step.pop("next")''')
    rep('''            if nxt.startswith("patch-"):
                    factory._record_land(tree, folder, "patch")
                    return done(nxt, name, **step)''', '''            if nxt.startswith("patch-"):
                    factory._record_land(tree, folder, "patch")
                    if beside := step.get("with"):
                        other = Path(beside["worktree"])
                        factory._record_land(other, other / factory.work_rel(other) / beside["change"],
                                             "patch")  # fmt: skip
                    return done(nxt, name, **step)''')
    rep('''        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:
                # Patched in place, behind the landing's yes (581 R1): nothing is put back.
                red = gate["red"]
                return patching(gate["change"], {
                    "cause": "gate", "gate": {"file": red["file"], "attempt": red["attempt"]},
                }, failure)  # fmt: skip''', '''        if gate["next"] == "eject" and state["by"] in TRAIN_PATCHERS:
                # Patched in place, behind the landing's yes (581 R1): nothing is put back. Two proven
                # by one `FAULT` are patched together (614 R3), and a red after them reruns (R9).
                red = gate["red"]
                return patching(gate["change"], {
                    "cause": "gate", "gate": {"file": red["file"], "attempt": red["attempt"]},
                }, failure, gate.get("with"), bool(gate.get("rerun")))  # fmt: skip''')
    p.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 71

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old[:80], t.count(old))
        t = t.replace(old, new)

    # _round_step: an aside round
    rep('''    num = folder.name.split("-")[0]
        if now["state"] == "stopped":
            why = f"{folder.name}'s patch round {k} stopped: {now['why']}; {_rounds_said(rounds)}"
            return {"next": "eject", "reason": f"{why}: /sdlc-factory:build {num}"}''', '''    num = folder.name.split("-")[0]
        if now["state"] == "stopped":
            why = f"{folder.name}'s patch round {k} stopped: {now['why']}; {_rounds_said(rounds)}"
            return {"next": "eject", "reason": f"{why}: /sdlc-factory:build {num}"}
        if now["state"] == "aside":
            # Set aside (614 R8): once the change sits on the lower round amended in, a new round for
            # the same red, never a stop.
            if not state["changes"][folder.name].get("stacked") or not _stacked(state, folder.name):
                return None
            return {"next": "patch", "aside": True,
                    "need": {"cause": "gate", "gate": dict(ask["gate"] or {})}}  # fmt: skip''')
    rep('''    amended in, `eject` with the reason once it stopped (R13's halt), `patch` with the next
        round's need while a done round's arbiter kept lines (R8), and, once, `regate` set on the
        change for an empty round on a red (R10), whose second such round halts the train."""''', '''    amended in, `eject` with the reason once it stopped (R13's halt), `patch` with the next
        round's need while a done round's arbiter kept lines (R8), or, `aside`, for the red a round
        set aside was opened for once the change is stacked again (614 R8), and, once, `regate` set on
        the change for an empty round on a red (R10), whose second such round halts the train."""''')
    # 0b: an aside round's next round
    rep('''            if nxt == "patch":
                    kept = f"kept {name} {step['need']['kept'][0].split(': ', 1)[0]}"''', '''            if nxt == "patch" and step.get("aside"):
                    return patching(name, step["need"], rerun=True)  # no marshal call (614 R8)
                if nxt == "patch":
                    kept = f"kept {name} {step['need']['kept'][0].split(': ', 1)[0]}"''')
    # _patch_halt: never-gated rounds
    rep('''        for k, ask in rounds.items():
                report = factory.patch_path(folder, k, "report")
                if ask["cause"] != "gate" or not report.is_file():
                    continue''', '''        for k, ask in rounds.items():
                report = factory.patch_path(folder, k, "report")
                if ask["cause"] != "gate" or not report.is_file() or _never_gated(tree, folder, k):
                    continue''')
    rep('''    `need` (581 R11, R12), or None: the cap, `TRAIN_PATCHES`, reached; (a) a red laid on it again
        whose output names a failure an earlier round of this train said it fixed (`- FIXED:`); (b) a
        kept line equal to one kept earlier in this train."""''', '''    `need` (581 R11, R12), or None: the cap, `TRAIN_PATCHES`, reached, a round set aside counted
        (614 R8); (a) a red laid on it again whose output names a failure an earlier round of this
        train said it fixed (`- FIXED:`), but a round no gate checked, a paired upper one's (`GATE:
        tip`) or one set aside (614 R9); (b) a kept line equal to one kept earlier in this train."""''')
    rep('''def _train_patch(main: Path, state: dict, ident: str) -> int:''', '''def _never_gated(tree: Path, folder: Path, k: int) -> bool:
        """Whether round `k` of change `folder` ended with no gate of its own: a paired upper round,
        gated at the tip (`GATE: tip`, 614 R6), or one set aside (R8)."""
        if factory.vouched(tree, folder, factory.patch_path(folder, k, "aside")):
            return True
        return bool((factory.patch_round.done_record(tree, folder, k) or {}).get("tip"))


    # The steps of a running round (`ROUND_STEPS`), which a pair takes side by side (614 R5).
    RUNNING_ROUND = ("patch-build", "patch-check", "patch-fix", "patch-arbitrate", "patch-mend")


    def pair_open(state: dict, trees: dict[str, Path], lower: str, upper: str, need: dict,
                  failure: str | None) -> bool:  # fmt: skip
        """Whether change `lower`'s round opens with `upper`'s beside it (614 R3): the train patches,
        `upper` is live with its worktree, its own round would open past its cap and loops
        (`_patch_halt()`), and no marshal `round` or `loop` call (596 R8) would be due for either
        change opened alone: neither had a round in this train, and `failure` repeats no pair. Any
        doubt is the serial path."""
        if state["by"] not in TRAIN_PATCHERS or upper not in train_live(state) or upper not in trees:
            return False
        utree = trees[upper]
        if _patch_halt(utree, utree / factory.work_rel(utree) / upper, state, need, trees):
            return False
        row = next((r for r in state.get("failures") or [] if r["key"] == failure), None)
        if _loops(state, row):
            return False
        for name in (lower, upper):
            tree = trees[name]
            if factory.patch_round.train_rounds(tree, tree / factory.work_rel(tree) / name,
                                                state.get("began")):  # fmt: skip
                return False
        return True


    def _newest_ask(state: dict, trees: dict[str, Path], name: str) -> tuple[int, dict] | None:
        """Change `name`'s newest round of this train and its ask, or None."""
        tree = trees.get(name)
        if tree is None:
            return None
        rounds = factory.patch_round.train_rounds(
            tree, tree / factory.work_rel(tree) / name, state.get("began")
        )
        return (max(rounds), rounds[max(rounds)]) if rounds else None


    def _paired_above(state: dict, trees: dict[str, Path], name: str) -> str | None:
        """The live change whose newest train round runs beside live change `name`'s newest, above
        it (614 R3): each round's ask names the other (`PAIRED-ABOVE:`, `PAIRED-BELOW:`). Worked out
        from the records alone, so a pair ends when either change leaves the train or opens another
        round (R11). Else None."""
        mine = _newest_ask(state, trees, name)
        upper = mine and mine[1].get("paired_above")
        if not upper or upper not in train_live(state):
            return None
        theirs = _newest_ask(state, trees, upper)
        return upper if theirs and theirs[1].get("paired_below") == name else None


    def _shared_paths(state: dict, trees: dict[str, Path], lower: str, upper: str) -> list[str] | None:
        """The paths both rounds of a pair changed, each its diff from its `BASE-TREE` to its
        worktree's tree outside the change folders (`_patch_diff()`, 614 R7); None when git can't say
        for either."""
        found = []
        for name in (lower, upper):
            newest = _newest_ask(state, trees, name)
            _, paths = factory.patch_round._patch_diff(trees[name], newest[1]["base"]) if newest else (
                None, None)  # fmt: skip
            if paths is None:
                return None
            found.append(set(paths))
        return sorted(found[0] & found[1])


    def _pair_step(state: dict, cfg: dict, trees: dict[str, Path], lower: str, upper: str,
                   step: dict | None) -> dict | None:  # fmt: skip
        """What a pair owes the train (614 R5, R7, R8, R11), as `{change, step}`, from the lower
        round's `step` (`_round_step()`) and the upper's: both running, the lower's step with the
        upper's under `with`; one done whose partner runs, the partner's alone; both done, the lower's
        `patch-end` when they share no path, else `patch-aside` on the upper, with the `shared` paths
        (none when git couldn't compare them, a doubt); a stopped round beside a done one, the done
        one's `patch-end` first; once the lower is amended, the upper's. Anything else is each round
        read alone, the lower's first. None when neither owes a step."""
        utree = trees[upper]
        other = _round_step(utree, utree / factory.work_rel(utree) / upper, state, cfg)
        mine, theirs = (step or {}).get("next"), (other or {}).get("next")
        if mine in RUNNING_ROUND and theirs in RUNNING_ROUND:
            beside = {"change": upper, "worktree": str(utree), **other}
            return {"change": lower, "step": {**step, "with": beside}}
        if mine == "patch-end" and theirs in RUNNING_ROUND:
            return {"change": upper, "step": other}
        if mine == "patch-end" and theirs == "patch-end":
            shared = _shared_paths(state, trees, lower, upper)
            if shared is None or shared:
                return {"change": upper, "step": {"next": "patch-aside", "round": other["round"],
                                                  "shared": shared or []}}  # fmt: skip
            return {"change": lower, "step": step}
        if mine == "eject" and theirs == "patch-end":
            return {"change": upper, "step": other}
        if mine in (None, "patch") and other is not None:
            return {"change": upper, "step": other}
        return {"change": lower, "step": step} if step is not None else None


    def _train_aside(main: Path, state: dict, ident: str) -> int:
        """`train --aside <NNN>` (614 R8): set aside the paired upper round the train's last reading
        named (`patch-aside`), whose paths the lower round's share. It writes the vouched record
        `build/patch-<k>.aside.md` (its `WHY:`, each `SHARED:` path and the worktree's tree as it was
        set aside, `ASIDE-TREE:`), then puts each path the round changed outside the change folder
        back as its `BASE-TREE` holds it, removing each it added, and prints the undo. It commits
        nothing; the tree object stays unreferenced, as `worktree_tree()` leaves it. Refused, writing
        nothing, for any other change and under autopilot."""
        if state["by"] not in TRAIN_PATCHERS or factory.autopilot_running(main):
            return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
        name = next((n for n in train_live(state) if factory.names_change(n, ident)), None)
        if name is None:
            return factory.emit({"refusals": [f"{ident} isn't a live change of the train"]}, 1)
        mine = state["changes"][name]
        shared = mine.get("aside")
        if shared is None:
            why = f"the train's reading sets no patch round of {name} aside: run train first"
            return factory.emit({"refusals": [why]}, 1)
        tree = Path(mine["worktree"])
        folder = tree / factory.work_rel(tree) / name
        now = factory.patch_state(tree, folder)
        ask = factory.patch_asks(tree, folder).get(now["round"]) if now else None
        if not now or now["state"] != "running" or not ask or not ask["paired_below"]:
            return factory.emit({"refusals": [f"{name} has no paired round running to set aside"]}, 1)
        k = now["round"]
        held, paths = factory.patch_round._patch_diff(tree, ask["base"])
        if held is None or paths is None:
            return factory.emit({"refusals": ["git couldn't read the round's diff"]}, 1)
        said = ", ".join(shared) if shared else "paths git couldn't compare"
        why = f"set aside: it shares {said} with {ask['paired_below']}'s round, so it runs again on it"
        text = "".join([f"ASIDE\\nWHY: {why}\\n", *(f"SHARED: {s}\\n" for s in shared),
                        f"ASIDE-TREE: {held}\\n"])  # fmt: skip
        record = factory.patch_path(folder, k, "aside")
        try:
            factory._vouch(tree, folder, record, text)
        except OSError as e:
            return factory.emit({"refusals": [f"couldn't vouch for the aside record: {e}"]}, 1)
        record.write_text(text, encoding="utf-8", newline="\\n")
        had = set(factory._git_z(tree, "ls-tree", "-r", "-z", "--name-only", ask["base"], "--", *paths)
                  or []) if paths else set()  # fmt: skip
        kept = set(factory._git_z(tree, "ls-tree", "-r", "-z", "--name-only", held, "--", *paths)
                   or []) if paths else set()  # fmt: skip
        problems = []
        back = [p for p in paths if p in had]
        if back and factory._git_call(tree, ["checkout", ask["base"], "--", *back], "text")[0]:
            problems.append(f"git couldn't put {', '.join(back)} back")
        if untracked := [p for p in back if p in ask["untracked"]]:
            factory._git_call(tree, ["rm", "-q", "--cached", "--", *untracked], "text")
        added = [p for p in paths if p not in had]
        if added:
            factory._git_call(tree, ["rm", "-q", "-f", "--cached", "--ignore-unmatch", "--", *added],
                              "text")  # fmt: skip
            for p in added:
                (tree / p).unlink(missing_ok=True)
        undo = [f"git checkout {held} -- {' '.join(shlex.quote(p) for p in sorted(kept))}"] if kept else []
        undo += [f"rm -f -- {' '.join(shlex.quote(p) for p in sorted(set(back) - kept))}"] if set(
            back) - kept else []  # fmt: skip
        mine["aside"] = None
        write_train(main, state)
        out = {"change": name, "round": k, "state": "aside", "shared": shared, "aside_tree": held,
               "undo": " && ".join(undo) or None, "problems": problems}  # fmt: skip
        return factory.emit(out, 1 if problems else 0)


    def _train_patch(main: Path, state: dict, ident: str) -> int:''')

    # _train_patch pair
    rep('''    tree = Path(mine["worktree"])
        folder = tree / factory.work_rel(tree) / name
        out, why = factory.patch_round.open_train_round(tree, folder, state["began"], need)
        if out is None:
            return factory.emit({"refusals": [why]}, 1)
        mine["patching"] = None
        write_train(main, state)
        return factory.emit(out)''', '''    tree = Path(mine["worktree"])
        folder = tree / factory.work_rel(tree) / name
        upper = need.get("with")
        if upper is None:
            out, why = factory.patch_round.open_train_round(tree, folder, state["began"], need)
            if out is None:
                return factory.emit({"refusals": [why]}, 1)
            mine["patching"] = None
            write_train(main, state)
            return factory.emit(out)
        # A pair (614 R3): both rounds checked before either ask is written, then both written.
        utree = Path(state["changes"][upper]["worktree"])
        plain = {k: v for k, v in need.items() if k != "with"}
        opens = [(tree, folder, {**plain, "paired_above": upper}),
                 (utree, utree / factory.work_rel(utree) / upper, {**plain, "paired_below": name})]
        for where, at, asked in opens:
            found, why = factory.patch_round.open_train_round(
                where, at, state["began"], asked, check_only=True
            )
            if found is None:
                return factory.emit({"refusals": [f"{at.name}: {why}"]}, 1)
        said = []
        for where, at, asked in opens:
            found, why = factory.patch_round.open_train_round(where, at, state["began"], asked)
            if found is None:
                return factory.emit({"refusals": [f"{at.name}: {why}"], "opened": said}, 1)
            said.append(found)
        mine["patching"] = None
        write_train(main, state)
        return factory.emit({**said[0], "with": said[1]})''')
    rep('''    """`train --patch <NNN>` (581 R4): open the round the train's last reading named on a live
        change (`patching`), through `patch_round.open_train_round()`, which refuses while one of its
        rounds is open; refused, writing nothing, for any other change and under autopilot."""''', '''    """`train --patch <NNN>` (581 R4): open the round the train's last reading named on a live
        change (`patching`), through `patch_round.open_train_round()`, which refuses while one of its
        rounds is open; refused, writing nothing, for any other change and under autopilot. A pair's
        (`with`, 614 R3) opens both rounds, or neither when either is refused: each checked first
        (`check_only`), then each ask written with its `PAIRED-ABOVE:` or `PAIRED-BELOW:` line."""''')

    # steps
    rep('''    "arbitrate", "mend", "reask", "patch", "patch-build", "patch-check", "patch-fix",
        "patch-arbitrate", "patch-mend", "patch-end", "close", "wait", "marshal", "stop", "done",
    )  # fmt: skip''', '''    "arbitrate", "mend", "reask", "patch", "patch-build", "patch-check", "patch-fix",
        "patch-arbitrate", "patch-mend", "patch-end", "patch-aside", "close", "wait", "marshal",
        "stop", "done",
    )  # fmt: skip''')
    rep('''    "patch-end": (("patch-verdicts", "{change}", "--record"), ("land", "{change}", "--patched")),''', '''    "patch-end": (("patch-verdicts", "{change}", "--record"), ("land", "{change}", "--patched")),
        # A paired upper round whose paths the lower round's share, set aside to run again (614 R8).
        "patch-aside": (("train", "--aside", "{change}"),),''')
    rep('''    """The groups of commands the reading's step takes, each group started together; or, for a
        step that is the person's (R4), the stop: `next`, `change`, `cause`, `reason`, `way_on`."""
        nxt, name = reading.get("next"), reading.get("change")''', '''    """The groups of commands the reading's step takes, each group started together; or, for a
        step that is the person's (R4), the stop: `next`, `change`, `cause`, `reason`, `way_on`. A
        pair's two steps (`with`, 614 R5) are planned each on its own, in its own worktree, then
        joined group by group, so both changes' commands start together."""
        beside = reading.get("with")
        if isinstance(beside, dict):
            mine, stopped = _run_plan(main, {**reading, "with": None})
            if stopped is not None:
                return None, stopped
            theirs, stopped = _run_plan(main, {**reading, **beside, "with": None})
            if stopped is not None:
                return None, stopped
            joined = [a + b for a, b in zip_longest(mine, theirs, fillvalue=[])]
            return joined, None
        nxt, name = reading.get("next"), reading.get("change")''')
    p.write_text(t)
    EOF
    grep -n "^import\|^from" plugins/factory/scripts/train.py
Exit: 0
Output:
    62:from __future__ import annotations
    64:import hashlib
    65:import json
    66:import os
    67:import re
    68:import shlex
    69:import subprocess
    70:import sys
    71:import tempfile
    72:import time
    73:from collections.abc import Iterator
    74:from contextlib import ExitStack, contextmanager, suppress
    75:from datetime import datetime
    76:from pathlib import Path

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old[:80], t.count(old))
        t = t.replace(old, new)
    rep("from datetime import datetime\n", "from datetime import datetime\nfrom itertools import zip_longest\n")
    rep('''    impacts: list[str] | None = None,
        patch: str | None = None,
    ) -> int:
        """The landing train.''', '''    impacts: list[str] | None = None,
        patch: str | None = None,
        aside: str | None = None,
    ) -> int:
        """The landing train.''')
    rep('''    return _train_command(root, begin, by, eject, stop, run, cancel, impacts, patch)''', '''    return _train_command(root, begin, by, eject, stop, run, cancel, impacts, patch, aside)''')
    rep('''    impacts: list[str] | None = None,
        patch: str | None = None,
    ) -> int:
        trees = factory.worktrees(root)''', '''    impacts: list[str] | None = None,
        patch: str | None = None,
        aside: str | None = None,
    ) -> int:
        trees = factory.worktrees(root)''')
    rep('''    if patch and factory.autopilot_running(main):
            return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
        if (run or not factory.loop_marker(TRAIN_RUN_ENV)) and train_running(main):
            if begin or eject or stop or run or patch:''', '''    if (patch or aside) and factory.autopilot_running(main):
            return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
        if (run or not factory.loop_marker(TRAIN_RUN_ENV)) and train_running(main):
            if begin or eject or stop or run or patch or aside:''')
    rep('''        if eject or stop or patch:
                return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
            return factory.emit({"under_way": False, "next": None})
        if patch:
            return _train_patch(main, state, patch)''', '''        if eject or stop or patch or aside:
                return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)
            return factory.emit({"under_way": False, "next": None})
        if patch:
            return _train_patch(main, state, patch)
        if aside:
            return _train_aside(main, state, aside)''')
    rep('''    `stop` (`train --stop`, with its `reason`) or `done`.''', '''    `stop` (`train --stop`, with its `reason`) or `done`. A patch round's steps (581) are
        `patch` (`train --patch <NNN>`, with `with` the change above when a pair opens, 614 R3), each
        running round's, the upper's of a pair under `with`, and `patch-aside` (`train --aside <NNN>`,
        614 R8).''')
    p.write_text(t)
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''    arg("--patch", metavar="NNN", help="open the patch round the reading names (581)"),'''
    assert t.count(old) == 1
    t = t.replace(old, old + '''
        arg("--aside", metavar="NNN", help="set aside the paired round the reading names (614)"),''')
    p.write_text(t)
    EOF
    sed -n "$(grep -n 'def cli_train' plugins/factory/scripts/factory.py | cut -d: -f1),+12p" plugins/factory/scripts/factory.py
Exit: 0
Output:
    def cli_train(root: Path, args) -> int:
        return train.cmd_train(
            root,
            args.begin,
            args.by,
            args.eject,
            args.stop,
            args.run,
            args.cancel,
            args.impact,
            args.patch,
        )

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''        args.impact,
            args.patch,
        )'''
    assert t.count(old) == 1
    t = t.replace(old, '''        args.impact,
            args.patch,
            args.aside,
        )''')
    p.write_text(t)
    EOF
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("<path-to-clone>/.claude/worktrees/614-train-patches-faults-together/plugins/factory/scripts/patch_round.py")
    t = p.read_text()
    old = '''        if ask["opened"] is not None:
                told.append(factory.prompt_part("patch", "decide"))'''
    assert t.count(old) == 1
    t = t.replace(old, '''        if lower := ask["paired_below"]:
                # The lower change's round runs beside this one, on its own fault (614 R6).
                state = factory.read_train(root)
                lines = factory.train.paired_evidence(state, lower) if state else []
                evidence = "".join(f"\\n{line}" for line in lines) + "\\n"
                told.append(factory.prompt_part("patch", "paired", change=lower, evidence=evidence))
            if ask["opened"] is not None:
                told.append(factory.prompt_part("patch", "decide"))''')
    p.write_text(t)
    EOF
    cd <path-to-clone>/.claude/worktrees/614-train-patches-faults-together && uv run --quiet --group dev ruff format plugins/factory/scripts/ scripts/run_records.py tests/ >/dev/null; uv run --quiet --group dev ruff check plugins/factory/scripts/ scripts/run_records.py tests/test_factory_loop.py tests/test_patch_round.py tests/test_run_records.py tests/test_modules.py 2>&1 | tail -20
Exit: 0
Stages: 1 0
Output:
    7961 |         others.append({"change": r["change"], "step": "ready", "round": step.get("round"),
    7962 |                        "limit": step.get("limit"), "shares": sorted(mine & r["paths"])})  # fmt: skip
         |                                                                                                     ^
    7963 |     listed = {o["change"] for o in others} | {folder.name}
    7964 |     for path, branch in worktrees(root):
         |

    E501 Line too long (103 > 100)
       --> plugins/factory/scripts/patch_round.py:475:101
        |
    473 |     read; `arbitrate` when a review asks for changes, and one mend of its `verified.md` when that
    474 |     won't read (614 R12); then `done`, its arbiter's kept lines in `kept`, or `stop` on a reply
    475 |     still unread after its mend, a finding kept again or a patch undone (`loop_stop()`) or on terms the
        |                                                                                                     ^^^
    476 |     landing didn't show (`terms_stop()`). The upper round of a pair (its ask `PAIRED-BELOW`, 614 R6)
    477 |     never names a gate or a fix: it is gated at the tip."""
        |

    Found 2 errors.
    [This command modified 5 files you've previously read: plugins/factory/scripts/train.py, plugins/factory/scripts/factory.py, plugins/factory/scripts/patch_round.py, scripts/run_records.py, tests/test_factory_loop.py. Call Read before editin

### Call 74

Command:
    git status --short; sed -n 470,480p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
     M plugins/factory/scripts/machine_pool.py
     M plugins/factory/scripts/patch_round.py
     M plugins/factory/scripts/train.py
     M scripts/run_records.py
     M tests/test_factory_loop.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_run_records.py
    ?? .sdlc/work/614-train-patches-faults-together/
        only for the build it read (`reviews/patch-<k>/<role>.build`); `fix` after a red attempt, at
        most `PATCH_FIXES` times; `check` while the gate hasn't passed on the build as it stands or a
        reviewer's reply for it is missing, both started together; one mend of a reply that won't
        read; `arbitrate` when a review asks for changes, and one mend of its `verified.md` when that
        won't read (614 R12); then `done`, its arbiter's kept lines in `kept`, or `stop` on a reply
        still unread after its mend, a finding kept again or a patch undone (`loop_stop()`) or on terms the
        landing didn't show (`terms_stop()`). The upper round of a pair (its ask `PAIRED-BELOW`, 614 R6)
        never names a gate or a fix: it is gated at the tip."""
        k = out["round"]
        now, paths = _patch_diff(root, ask["base"])
        if paths is None or built is None:

### Call 75

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    t = p.read_text()
    old = '''    won't read (614 R12); then `done`, its arbiter's kept lines in `kept`, or `stop` on a reply
        still unread after its mend, a finding kept again or a patch undone (`loop_stop()`) or on terms the
        landing didn't show (`terms_stop()`). The upper round of a pair (its ask `PAIRED-BELOW`, 614 R6)
        never names a gate or a fix: it is gated at the tip."""'''
    new = '''    won't read (614 R12); then `done`, its arbiter's kept lines in `kept`, or `stop` on a reply
        still unread after its mend, a finding kept again or a patch undone (`loop_stop()`) or on
        terms the landing didn't show (`terms_stop()`). The upper round of a pair (its ask
        `PAIRED-BELOW`, 614 R6) never names a gate or a fix: it is gated at the tip."""'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''        others.append({"change": r["change"], "step": "ready", "round": step.get("round"),
                           "limit": step.get("limit"), "shares": sorted(mine & r["paths"])})  # fmt: skip'''
    new = '''        shares = sorted(mine & r["paths"])
            others.append({"change": r["change"], "step": "ready", "round": step.get("round"),
                           "limit": step.get("limit"), "shares": shares})  # fmt: skip'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --quiet --group dev ruff check plugins/factory/scripts/ scripts/ tests/ 2>&1 | tail -3; uv run --quiet --group dev ruff format --check plugins scripts tests | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    296 files already formatted
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, plugins/factory/scripts/patch_round.py. Call Read before editing.]

### Call 76

Command:
    timeout 900 uv run --quiet --group dev pytest -q -x tests/test_patch_round.py tests/test_patch_lifecycle.py tests/test_run_records.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    where = PosixPath('<tmp>/pytest-of-<user>/pytest-1710/test_both_readers_give_each_de4')
    state = 'aside'

        def _at(where: Path, state: str | None) -> tuple[Path, Path]:
            """Change 008 at `stage: test`, READY, with an answer its build doesn't follow and a gate that
            passes, its patch round in `state`: its root and its folder."""
    >       assert state in RECORDS, f"give {state!r} its records in RECORDS"
    E       AssertionError: give 'aside' its records in RECORDS
    E       assert 'aside' in {None: {}, 'running': {'ask': 'ANSWER: D1\nBASE-TREE: {tree}\n'}, 'done': {'ask': 'ANSWER: D1\nBASE-TREE: {tree}\n', 'done': 'DONE\nREVIEWED: no\n'}, 'stopped': {'ask': 'ANSWER: D1\nBASE-TREE: {tree}\n', 'stop': 'S

    tests/test_patch_lifecycle.py:34: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_patch_lifecycle.py::test_both_readers_give_each_declared_state[aside]
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 52 passed in 25.57s

### Call 77

Command:
    sed -n 1600,1620p plugins/factory/scripts/landing.py
Exit: 0
Output:
                       f"land-{kept['round']}: {build} builds them")  # fmt: skip
        if carried and not any(carried["ask"] in ask["directions"] for ask in built):
            out.append(f"a fix asked at an earlier landing is carried, {carried['ask']}: {build} "
                       "builds it")  # fmt: skip
        state = factory.patch_state(root, folder)
        if state and state["state"] not in factory.run_records.PATCH_LIFECYCLE["lands"]:
            said = f"patch round {state['round']}"
            if state["state"] == "stopped":
                out.append(f"{said} stopped: {state['why']}: {build} again")
            elif state["state"] == "running":
                out.insert(0, f"{said} is running: wait for it, or {build} if its session ended")
            else:
                out.insert(0, f"{said} is {state['state']}: {build}")
        return out


    def land_signals(
        folder: Path,
        worktree: Path,
        decision: str,

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py")
    t = p.read_text()
    old = '''        elif state["state"] == "running":
                out.insert(0, f"{said} is running: wait for it, or {build} if its session ended")
            else:'''
    new = '''        elif state["state"] == "running":
                out.insert(0, f"{said} is running: wait for it, or {build} if its session ended")
            elif state["state"] == "aside":
                out.append(f"{said} was {state['why']}: {build} again")  # 614 R8
            else:'''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    grep -n "^from\|^import" tests/test_patch_lifecycle.py | head
Exit: 0
Stages: 0 0
Output:
    6:from __future__ import annotations
    8:import ast
    9:import shutil
    10:from pathlib import Path
    12:import lifecycles
    13:import pytest
    14:from factory_helpers import NAME, _change, _gate_config, _run, factory, sdlc

### Call 79

Command:
    grep -n "def _train_aside" plugins/factory/scripts/train.py
Exit: 0
Output:
    1382:def _train_aside(main: Path, state: dict, ident: str) -> int:

### Call 80

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    t = p.read_text()
    start = t.index("def _train_aside(main: Path, state: dict, ident: str) -> int:")
    end = t.index("def _train_patch(main: Path, state: dict, ident: str) -> int:")
    new = '''def _train_aside(main: Path, state: dict, ident: str) -> int:
        """`train --aside <NNN>` (614 R8): set aside the paired upper round the train's last reading
        named (`patch-aside`), whose paths the lower round's share (`_set_aside()`). It commits
        nothing. Refused, writing nothing, for any other change and under autopilot."""
        if state["by"] not in TRAIN_PATCHERS or factory.autopilot_running(main):
            return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
        name = next((n for n in train_live(state) if factory.names_change(n, ident)), None)
        if name is None:
            return factory.emit({"refusals": [f"{ident} isn't a live change of the train"]}, 1)
        mine = state["changes"][name]
        shared = mine.get("aside")
        if shared is None:
            why = f"the train's reading sets no patch round of {name} aside: run train first"
            return factory.emit({"refusals": [why]}, 1)
        tree = Path(mine["worktree"])
        out, why = _set_aside(tree, tree / factory.work_rel(tree) / name, shared)
        if out is None:
            return factory.emit({"refusals": [why]}, 1)
        mine["aside"] = None
        write_train(main, state)
        return factory.emit(out, 1 if out["problems"] else 0)


    def _set_aside(tree: Path, folder: Path, shared: list[str]) -> tuple[dict | None, str]:
        """Set aside change `folder`'s running paired upper round (614 R8), in its worktree `tree`:
        the vouched record `build/patch-<k>.aside.md` first (its `WHY:`, each `SHARED:` path, and the
        worktree's tree as it was, `ASIDE-TREE:`), then each path the round changed outside the change
        folder put back as its `BASE-TREE` holds it, each it added removed, and the undo said. The tree
        object stays unreferenced, as `worktree_tree()` leaves it. What it did, or None and why."""
        now = factory.patch_state(tree, folder)
        ask = factory.patch_asks(tree, folder).get(now["round"]) if now else None
        if not now or now["state"] != "running" or not ask or not ask["paired_below"]:
            return None, f"{folder.name} has no paired round running to set aside"
        k = now["round"]
        held, paths = factory.patch_round._patch_diff(tree, ask["base"])
        if held is None or paths is None:
            return None, "git couldn't read the round's diff"
        said = ", ".join(shared) if shared else "paths git couldn't compare"
        why = f"set aside: it shares {said} with {ask['paired_below']}'s round, so it runs again on it"
        text = "".join([f"ASIDE\\nWHY: {why}\\n", *(f"SHARED: {s}\\n" for s in shared),
                        f"ASIDE-TREE: {held}\\n"])  # fmt: skip
        record = factory.patch_path(folder, k, "aside")
        try:
            factory._vouch(tree, folder, record, text)
        except OSError as e:
            return None, f"couldn't vouch for the aside record, so wrote nothing: {e}"
        record.write_text(text, encoding="utf-8", newline="\\n")

        def listed(at: str) -> set[str]:
            return set(factory._git_z(tree, "ls-tree", "-r", "-z", "--name-only", at, "--", *paths)
                       or []) if paths else set()  # fmt: skip

        had, kept = listed(ask["base"]), listed(held)
        problems = []
        back = [p for p in paths if p in had]
        if back and factory._git_call(tree, ["checkout", ask["base"], "--", *back], "text")[0]:
            problems.append(f"git couldn't put {', '.join(back)} back")
        if untracked := [p for p in back if p in ask["untracked"]]:
            factory._git_call(tree, ["rm", "-q", "--cached", "--", *untracked], "text")
        added = [p for p in paths if p not in had]
        if added:
            factory._git_call(tree, ["rm", "-q", "-f", "--cached", "--ignore-unmatch", "--", *added],
                              "text")  # fmt: skip
            for p in added:
                (tree / p).unlink(missing_ok=True)
        undo = [f"git checkout {held} -- {' '.join(shlex.quote(p) for p in sorted(kept))}"] * bool(kept)
        if gone := sorted(set(back) - kept):
            undo.append(f"rm -f -- {' '.join(shlex.quote(p) for p in gone)}")
        return {"change": folder.name, "round": k, "state": "aside", "shared": shared,
                "aside_tree": held, "undo": " && ".join(undo) or None, "problems": problems}, ""


    '''
    t = t[:start] + new + t[end:]
    p.write_text(t)
    EOF
    uv run --quiet --group dev ruff format plugins/factory/scripts/train.py >/dev/null; uv run --quiet --group dev ruff check plugins/factory/scripts/train.py | tail -3
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    [This command modified 1 file you've previously read: plugins/factory/scripts/train.py. Call Read before editing.]

### Call 81

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_lifecycle.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old[:80], t.count(old))
        t = t.replace(old, new)
    rep('''    "stopped": {"ask": "ANSWER: D1\\nBASE-TREE: {tree}\\n", "stop": "STOP\\nWHY: red\\n"},
    }''', '''    "stopped": {"ask": "ANSWER: D1\\nBASE-TREE: {tree}\\n", "stop": "STOP\\nWHY: red\\n"},
        "aside": {"ask": "ANSWER: D1\\nBASE-TREE: {tree}\\n", "aside": f"ASIDE\\nWHY: {ASIDE_WHY}\\n"},
    }''')
    rep('''# The records that put patch round 1 in each state, each one the ledger vouches for.''', '''# Why a paired upper round was set aside (614 R8), as its aside record says.
    ASIDE_WHY = "set aside: it shares a.txt with 007-low's round, so it runs again on it"
    # The records that put patch round 1 in each state, each one the ledger vouches for.''')
    rep('''        if command == "train --patch":
                # It opens the round its train's reading names through `open_train_round()`, run here
                # on the change as the command runs it: no train is under way to name one.
                factory.patch_round.open_train_round(root, folder, BEGAN, NEED)
                return [*seen, _state(root, folder)]''', '''        if command == "train --patch":
                # It opens the round its train's reading names through `open_train_round()`, run here
                # on the change as the command runs it: no train is under way to name one.
                factory.patch_round.open_train_round(root, folder, BEGAN, NEED)
                return [*seen, _state(root, folder)]
            if command == "train --aside":
                # And it sets a paired upper round aside through `_set_aside()` (614 R8), the same way.
                _trained(root, folder, "PAIRED-BELOW: 007-low\\n")
                factory.train._set_aside(root, folder, ["a.txt"])
                return [*seen, _state(root, folder)]''')
    rep('''def _trained(root: Path, folder: Path) -> None:
        """Round 1's ask made a landing train's (581 R5), vouched again."""
        path = factory.patch_path(folder, 1, "ask")
        if path.is_file():
            text = f"OPENED-BY: train {BEGAN}\\nCAUSE: review\\n" + path.read_text(encoding="utf-8")''', '''def _trained(root: Path, folder: Path, more: str = "") -> None:
        """Round 1's ask made a landing train's (581 R5), with `more` lines, vouched again."""
        path = factory.patch_path(folder, 1, "ask")
        if path.is_file():
            text = f"OPENED-BY: train {BEGAN}\\nCAUSE: review\\n{more}" + path.read_text(encoding="utf-8")''')
    cells = {
     '''        "stopped": ["patch round 1 stopped: red: /sdlc-factory:build 008 again"],
        }),''': '''        "stopped": ["patch round 1 stopped: red: /sdlc-factory:build 008 again"],
            "aside": [f"patch round 1 was {ASIDE_WHY}: /sdlc-factory:build 008 again"],
        }),''',
     '''        None: (1, False), "running": (1, True), "done": (2, False), "stopped": (2, False),
        }),''': '''        None: (1, False), "running": (1, True), "done": (2, False), "stopped": (2, False),
            "aside": (2, False),
        }),''',
     '''        "stopped": ("stop", True),
        }),''': '''        "stopped": ("stop", True), "aside": ("stop", True),
        }),''',
     '''        None: NO_ROUND, "running": "PASS", "done": NO_ROUND, "stopped": NO_ROUND,
        }),''': '''        None: NO_ROUND, "running": "PASS", "done": NO_ROUND, "stopped": NO_ROUND,
            "aside": NO_ROUND,
        }),''',
     '''        "stopped": "patch-verdicts says 'stop', not 'build'",
        }),''': '''        "stopped": "patch-verdicts says 'stop', not 'build'",
            "aside": "patch-verdicts says 'stop', not 'build'",
        }),''',
     '''        "stopped": ["patch round 1 stopped: red", "build answers D1"],
        }),''': '''        "stopped": ["patch round 1 stopped: red", "build answers D1"],
            "aside": ["build answers D1"],
        }),''',
     '''        None: "ready", "running": "building", "done": "ready", "stopped": "needs-you",
        }),''': '''        None: "ready", "running": "building", "done": "ready", "stopped": "needs-you",
            "aside": "ready",
        }),''',
     '''        "done": None, "stopped": None,
        }),
        "board._patching"''': '''        "done": None, "stopped": None, "aside": None,
        }),
        "board._patching"''',
     '''    "board._patching": (_live, {None: None, "running": "build", "done": None, "stopped": None}),''': '''    "board._patching": (_live, {
            None: None, "running": "build", "done": None, "stopped": None, "aside": None,
        }),''',
     '''        None: None, "running": "patch-build", "done": "patch-end", "stopped": "eject",
        }),''': '''        None: None, "running": "patch-build", "done": "patch-end", "stopped": "eject",
            "aside": None,  # not yet stacked on the lower round amended in (614 R8)
        }),''',
     '''        None: None, "running": "stopped", "done": "done", "stopped": "stopped",
        }),''': '''        None: None, "running": "stopped", "done": "done", "stopped": "stopped",
            "aside": "aside",
        }),''',
     '''    "patch_round.review_build": (_review_build, {
            None: None, "running": 1, "done": None, "stopped": None,
        }),''': '''    "patch_round.review_build": (_review_build, {
            None: None, "running": 1, "done": None, "stopped": None, "aside": None,
        }),''',
     '''        None: 1, "running": None, "done": None, "stopped": None,
        }),''': '''        None: 1, "running": None, "done": None, "stopped": None, "aside": 2,
        }),''',
     '''        None: None, "running": OPEN_ROUND, "done": OPEN_ROUND, "stopped": None,
        }),''': '''        None: None, "running": OPEN_ROUND, "done": OPEN_ROUND, "stopped": None,
            "aside": None,
        }),''',
    }
    for o, n in cells.items():
        rep(o, n)
    p.write_text(t)
    EOF
    uv run --quiet --group dev ruff format tests/test_patch_lifecycle.py >/dev/null; timeout 900 uv run --quiet --group dev pytest -q tests/test_patch_lifecycle.py 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           FileExistsError: [Errno 17] File exists: '<tmp>/pytest-of-<user>/pytest-1712/test_each_command_makes_its_de0/None-train-None/repo'
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1311: FileExistsError
    E       AssertionError: ['train._set_aside reads the state: list it']
    E       assert not ['train._set_aside reads the state: list it']
    tests/test_patch_lifecycle.py:359: AssertionError
    2 failed, 12 passed in 5.62s
    [This command modified 1 file you've previously read: tests/test_patch_lifecycle.py. Call Read before editing.]

### Call 82

Command:
    grep -n 'root, folder = _at(tmp_path / f"{state}-{name}' tests/test_patch_lifecycle.py && python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_lifecycle.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old[:80], t.count(old))
        t = t.replace(old, new)
    rep('''root, folder = _at(tmp_path / f"{state}-{name}-''', '''root, folder = _at(tmp_path / f"{state}-{'-'.join(command.split())}-''')
    rep('''def _review_build(root: Path, folder: Path, run) -> int | None:''', '''def _set_aside(root: Path, folder: Path, run) -> str | None:
        root, folder = _apart(root, folder)
        _trained(root, folder, "PAIRED-BELOW: 007-low\\n")
        out, _ = factory.train._set_aside(root, folder, ["a.txt"])
        return out and out["state"]


    def _review_build(root: Path, folder: Path, run) -> int | None:''')
    rep('''    "patch_round.review_build": (_review_build, {''', '''    # A paired upper round set aside (614 R8): only a running one.
        "train._set_aside": (_set_aside, {
            None: None, "running": "aside", "done": None, "stopped": None, "aside": None,
        }),
        "patch_round.review_build": (_review_build, {''')
    p.write_text(t)
    EOF
    uv run --quiet --group dev ruff format tests/test_patch_lifecycle.py >/dev/null; timeout 900 uv run --quiet --group dev pytest -q tests/test_patch_lifecycle.py 2>&1 | grep -E "^E  |passed|failed|Error" | head -20
Exit: 0
Stages: 0 0 0
Output:
    117:        root, folder = _at(tmp_path / f"{state}-{name}-{way and way.__name__}", state)
    14 passed in 7.98s
    [This command modified 1 file you've previously read: tests/test_patch_lifecycle.py. Call Read before editing.]

### Call 83

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/train_driver.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old[:80], t.count(old))
        t = t.replace(old, new)
    rep('''        elif nxt in ("patch", "patch-build", "patch-check", "patch-fix", "patch-arbitrate",
                         "patch-mend", "patch-end"):  # fmt: skip
                _patch_step(factory, root, capsys, out, builder, patch_review, patch_arbitrate)''', '''        elif nxt in ("patch", "patch-build", "patch-check", "patch-fix", "patch-arbitrate",
                         "patch-mend", "patch-end"):  # fmt: skip
                _patch_step(factory, root, capsys, out, builder, patch_review, patch_arbitrate)
                if isinstance(beside := out.get("with"), dict):
                    # A pair's upper round, its step taken beside the lower's (614 R5).
                    both = {**out, **beside, "with": None}
                    _patch_step(factory, root, capsys, both, builder, patch_review, patch_arbitrate)
            elif nxt == "patch-aside":
                code, done = _run(capsys, factory.train.cmd_train, root, aside=out["change"])
                assert code == 0, done
                out["did"] = done''')
    rep('''    verdict)` for its arbiter (every change dropped by default). `marshal(reading)` is the''', '''    verdict)` for its arbiter (every change dropped by default). A pair's upper round (614) takes
        its step, under the reading's `with`, right after the lower's, and `patch-aside` runs `train
        --aside`. `marshal(reading)` is the''')
    rep('''    elif nxt == "patch-mend":
            for role in out["roles"]:
                reply = (
                    report
                    if role == "builder"
                    else factory.patch_path(folder, k, "reviews") / f"{role}.md"
                )
                reply.write_text(
                    verdict(factory, role)
                    if role != "builder"
                    else "Patched.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n",
                    encoding="utf-8",
                )''', '''    elif nxt == "patch-mend":
            for role in out["roles"]:
                where = factory.patch_path(folder, k, "reviews")
                reply = {"builder": report, "arbiter": where / factory.run_records.VERIFIED}.get(
                    role, where / f"{role}.md"
                )
                if role == "arbiter":
                    # Its answers again (614 R12): every change asked dropped.
                    found = factory.patch_round.patch_verdicts(tree, folder, factory.load_config(tree)[0])
                    reviews = factory.patch_round.patch_reviews(folder, k, found["review"]["roles"])
                    said = [f"- DROPPED: {r}: {c}" for r, v in reviews.items() for c in v["changes"]
                            if v["verdict"] == "CHANGES"]  # fmt: skip
                    text = "\\n".join(said) + "\\n"
                elif role == "builder":
                    text = "Patched.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n"
                else:
                    text = verdict(factory, role)
                reply.write_text(text, encoding="utf-8")''')
    p.write_text(t)
    EOF
    uv run --quiet --group dev ruff format tests/train_driver.py >/dev/null; uv run --quiet --group dev ruff check tests/train_driver.py | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    [This command modified 1 file you've previously read: tests/train_driver.py. Call Read before editing.]

### Call 84

Command:
    sed -n 3848,3882p tests/test_train.py; sed -n 3166,3192p tests/test_train.py
Exit: 0
Output:
        ran: list = []
        monkeypatch.setattr(factory.train, "_run_one", lambda main, argv, cwd: (0, next(readings), ""))

        def group(main: Path, members: list) -> list[dict]:
            ran.append(members)
            answer = {"code": 0, "said": "", "out": None, **(result or {})}
            return [{"argv": argv, **answer} for argv, _ in members]

        monkeypatch.setattr(factory.train, "_run_group", group)
        capsys.readouterr()
        code = factory.train._run_loop(tmp_path)
        return code, json.loads(capsys.readouterr().out), ran


    def _step(nxt: str, **parts) -> dict:
        return {"next": nxt, "change": "002-bb", "worktree": "nowhere", "by": "auto", **parts}


    @pytest.mark.portable
    def test_a_train_stops_at_a_reask_and_never_ejects_for_it(tmp_path, capsys, monkeypatch) -> None:

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    t = p.read_text()
    def rep(old, new, count=1):
        global t
        assert t.count(old) == count, (old[:80], t.count(old))
        t = t.replace(old, new)
    rep('''        roles = v["missing"] if v["next"] == "check" else v["mend"]
            return {"next": ROUND_STEPS[v["next"]], "round": k, "roles": roles,
                    "gate": bool(v.get("gate"))}  # fmt: skip''', '''        roles = v["missing"] if v["next"] == "check" else v["mend"]
            step = {"next": ROUND_STEPS[v["next"]], "round": k, "roles": roles,
                    "gate": bool(v.get("gate"))}  # fmt: skip
            if v["next"] in ("done", "stop"):
                step["ending"] = v["next"]  # which end `patch-end` records, for a pair (614 R11)
            return step''')
    start = t.index("def _pair_step(")
    end = t.index("def _train_aside(")
    new = '''def _ends(step: dict | None, how: str) -> bool:
        """Whether a round's `step` is its `patch-end` recording `how` (`done` or `stop`): a round
        recorded done and not yet amended in names no `ending`, and is done."""
        return bool(step) and step["next"] == "patch-end" and step.get("ending", "done") == how


    def _pair_step(state: dict, cfg: dict, trees: dict[str, Path], lower: str, upper: str,
                   step: dict | None) -> dict | None:  # fmt: skip
        """What a pair owes the train (614 R5, R7, R8, R11), as `{change, step}`, from the lower
        round's `step` (`_round_step()`) and the upper's: both running, the lower's step with the
        upper's under `with`; one done whose partner runs, the partner's alone; both done, the lower's
        `patch-end` when they share no path, else `patch-aside` on the upper, with the `shared` paths
        (none when git couldn't compare them, a doubt); a stopped or stopping round, each read alone,
        the lower's first but that a done one beside it is amended first; once the lower is amended,
        the upper's. None when neither owes a step."""
        utree = trees[upper]
        other = _round_step(utree, utree / factory.work_rel(utree) / upper, state, cfg)
        mine, theirs = (step or {}).get("next"), (other or {}).get("next")

        def stopping(s: dict | None) -> bool:
            return bool(s) and (s["next"] == "eject" or _ends(s, "stop"))

        if mine in RUNNING_ROUND and theirs in RUNNING_ROUND:
            beside = {"change": upper, "worktree": str(utree), **other}
            return {"change": lower, "step": {**step, "with": beside}}
        if stopping(step) and _ends(other, "done"):
            return {"change": upper, "step": other}
        if stopping(step) or stopping(other):
            return {"change": lower, "step": step} if step else {"change": upper, "step": other}
        if _ends(step, "done") and theirs in RUNNING_ROUND:
            return {"change": upper, "step": other}
        if _ends(step, "done") and _ends(other, "done"):
            shared = _shared_paths(state, trees, lower, upper)
            if shared is None or shared:
                return {"change": upper, "step": {"next": "patch-aside", "round": other["round"],
                                                  "shared": shared or []}}  # fmt: skip
            return {"change": lower, "step": step}
        if mine in (None, "patch") and other is not None:
            return {"change": upper, "step": other}
        return {"change": lower, "step": step} if step is not None else None


    '''
    t = t[:start] + new + t[end:]
    p.write_text(t)
    EOF
    uv run --quiet --group dev ruff format plugins/factory/scripts/train.py >/dev/null; uv run --quiet --group dev ruff check plugins/factory/scripts/ | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    [This command modified 1 file you've previously read: plugins/factory/scripts/train.py. Call Read before editing.]

### Call 86

Command:
    cat >> tests/test_train.py <<'EOF'


    # ---------------------------------------------------------------- 614: two faults patched together

    # A check that names each file it refuses on a line of its own.
    SAYS_EACH = (
        'f=0; for x in bad-a.txt bad-b.txt; do if test -f "$x"; then echo "FAIL $x"; f=1; fi; done; '
        "exit $f"
    )
    FAULT_PAIR = (
        "RULING: FAULT 001, 003\nWHY: each adds a file the check refuses\n"
        "EVIDENCE: FAIL bad-a.txt\nEVIDENCE: FAIL bad-b.txt\n"
    )


    def _two_faults(where: Path, check: str = SAYS_EACH, **edits) -> tuple[Path, list[Path]]:
        """Three ready changes: 001-aa adds bad-a.txt and 003-cc bad-b.txt, each a file the check
        refuses on a line of its own; 002-bb touches neither. `edits` replaces a slug's files."""
        root = _repo(where, check)
        files = {
            "aa": {"aa.txt": "aa\n", "bad-a.txt": "bad\n"},
            "bb": {"bb.txt": "bb\n"},
            "cc": {"cc.txt": "cc\n", "bad-b.txt": "bad\n"},
        } | edits
        return root, [_ready(root, slug, files[slug]) for slug in ("aa", "bb", "cc")]


    def _own_fix(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """A builder that removes the one file its own change added, and says it fixed it."""
        own = {"001-aa": "bad-a.txt", "003-cc": "bad-b.txt"}[tree.name]
        (tree / own).unlink(missing_ok=True)
        return f"Removed {own}.\n\n- FIXED: `FAIL {own}`\n\n## Evidence\n\n$ true\nexit: 0\n"


    def _paired_at(root: Path, capsys, marshal=None, **more) -> list[dict]:
        """A person's train over `_two_faults()`, driven to the reading that names `patch`."""
        _begin(root, capsys, "person")
        return drive_train(factory, root, capsys, marshal=marshal or _ruling(fault=FAULT_PAIR),
                           until=lambda r: r["next"] == "patch", **more)  # fmt: skip


    def _ask_lines(tree: Path, k: int = 1) -> list[str]:
        return factory.patch_path(_folder(tree), k, "ask").read_text(encoding="utf-8").splitlines()


    @pytest.mark.portable
    def test_a_two_change_fault_proves_each_change_alone(monkeypatch) -> None:
        """614 R2, R19: each `EVIDENCE:` line of a two-change `FAULT` is given to the one named change
        it proves, by that change's own vouched reds or a path only it edits: both proven, the pair;
        one proven, that change alone, the other `unproven`; a line both would claim proves neither,
        and refuses the ruling; a line in neither refuses it; a short line, or part of a longer one,
        proves nothing."""
        train = factory.train
        tail = ["FAIL bad-a.txt", "FAIL bad-b.txt", "FAIL shared.txt", "FAIL a test both broke"]
        monkeypatch.setattr(train, "_red_tail", lambda *a: tail)
        reds = {"001-aa": ["FAIL a test both broke"], "003-cc": ["FAIL a test both broke"]}
        monkeypatch.setattr(train, "_own_reds", lambda trees, n, red: reds[n])
        monkeypatch.setattr(train, "train_live", lambda state: ["001-aa", "002-bb", "003-cc"])
        edits = {"001-aa": {"bad-a.txt", "shared.txt"}, "002-bb": {"bb.txt"},
                 "003-cc": {"bad-b.txt", "shared.txt"}}  # fmt: skip
        monkeypatch.setattr(train, "_own_paths", lambda state, trees, n: edits[n])
        call = {"red": {"file": "003-cc/build/land-1.gate.md", "attempt": 1}}
        both = ["001-aa", "003-cc"]

        def proof(*lines: str):
            return train._fault_proof({}, {}, call, both, list(lines))

        assert proof("FAIL bad-a.txt", "FAIL bad-b.txt") == (
            {"001-aa": ["FAIL bad-a.txt"], "003-cc": ["FAIL bad-b.txt"]}, None
        )
        assert proof("FAIL bad-b.txt") == ({"003-cc": ["FAIL bad-b.txt"]}, None), "001 unproven"
        for shared in ("FAIL shared.txt", "FAIL a test both broke"):
            proofs, why = proof("FAIL bad-a.txt", shared)
            assert proofs == {} and "proves neither" in why, (shared, why)
        proofs, why = proof("FAIL bad-a.txt", "FAIL bad-b.txt", "FAIL bb.txt..")
        assert proofs == {} and "isn't a whole line of the red output" in why, why
        proofs, why = proof("FAIL bad-a.tx")
        assert proofs == {} and "isn't a whole line" in why, why
        assert "shorter than" in proof("FAIL a")[1]
        state = {"marshal": {"calls": []}}
        ruling = {"kind": "FAULT", "changes": ["001", "003"], "why": "x",
                  "evidence": ["FAIL bad-b.txt"], "proofs": {"003-cc": ["FAIL bad-b.txt"]}}
        acted = {}
        train._act(state, acted, ruling)
        assert (acted["fault"], acted["faults"], acted["unproven"]) == ("003-cc", ["003-cc"],
                                                                       ["001-aa"])  # fmt: skip


    @needs_uv
    def test_a_fault_naming_three_changes_falls_back(tmp_path, capsys) -> None:
        """614 R1: a `FAULT` naming three changes, or one change twice, is refused with its reason in
        the checked record, nothing is laid on any change it names, and the red tip bisects."""
        for name, ruling in {
            "three": "RULING: FAULT 001, 002, 003\nWHY: all\nEVIDENCE: FAIL bad-a.txt\n",
            "twice": "RULING: FAULT 001, 001-aa\nWHY: aa\nEVIDENCE: FAIL bad-a.txt\n",
        }.items():
            where = tmp_path / name
            where.mkdir()
            root, trees = _two_faults(where)
            readings = _paired_at(root, capsys, _ruling(fault=ruling))
            at = next(i for i, r in enumerate(readings) if r.get("why") == "fault")
            said = readings[at + 1]["marshal"][0]
            why = ("FAULT names 3 changes, past the 2 one ruling may lay a red on" if name == "three"
                   else "FAULT names 001-aa twice")  # fmt: skip
            assert said["outcome"] == f"fell back: {why}", said
            assert _bisect_gates(readings, len(readings)), "bisected"
            assert "with" not in readings[-1] or readings[-1]["with"] is None, readings[-1]
            assert f"OUTCOME: fell back: {why}" in _checked(root, trees[2].name, said["call"])


    @needs_uv
    def test_a_proven_pair_opens_both_rounds_at_once(tmp_path, capsys, monkeypatch) -> None:
        """614 R3: a `FAULT` proving 001 and 003 names `patch` on 001 `with` 003, before any bisect;
        `train --patch 001` opens both rounds, each ask vouched with its `PAIRED-` line and the tip's
        red; refused for either, it opens neither."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        readings = _paired_at(root, capsys)
        named = readings[-1]
        assert (named["next"], named["change"], named["with"]) == ("patch", names[0], names[2])
        assert not _bisect_gates(readings, len(readings)), "no bisect"
        real = factory.patch_round.terms_reading
        monkeypatch.setattr(factory.patch_round, "terms_reading", lambda root, folder: (
            (None, "no terms") if folder.name == names[2] else real(root, folder)))  # fmt: skip
        code, out = _run(capsys, factory.train.cmd_train, root, patch=names[0])
        assert code == 1 and out["refusals"] == [f"{names[2]}: no terms"], out
        assert not [p for t in trees for p in _folder(t).glob("build/patch-*")], "neither opened"
        monkeypatch.setattr(factory.patch_round, "terms_reading", real)
        code, out = _run(capsys, factory.train.cmd_train, root, patch=names[0])
        assert code == 0 and (out["change"], out["with"]["change"]) == (names[0], names[2]), out
        low, up = _ask_lines(trees[0]), _ask_lines(trees[2])
        assert f"PAIRED-ABOVE: {names[2]}" in low and f"PAIRED-BELOW: {names[0]}" in up
        assert [x for x in low if x.startswith("GATE:")] == [x for x in up if x.startswith("GATE:")]
        for tree in (trees[0], trees[2]):
            assert factory.vouched(tree, _folder(tree), factory.patch_path(_folder(tree), 1, "ask"))
            assert factory.patch_asks(tree, _folder(tree))[1]["opened"] is not None


    @needs_uv
    @pytest.mark.parametrize("why", ["cap", "loop", "round"])
    def test_a_pair_that_would_halt_takes_the_serial_path(tmp_path, capsys, monkeypatch, why) -> None:
        """614 R3: a pair whose upper round would halt at its cap, whose failure loops, or where a
        marshal `round` call would be due (the upper had a round in this train) opens the lower's
        round alone, as today."""
        root, trees = _two_faults(tmp_path)
        upper = trees[2].name
        train = factory.train
        if why == "cap":
            real = train._patch_halt
            monkeypatch.setattr(train, "_patch_halt", lambda tree, folder, *a: (
                "a fourth round" if folder.name == upper else real(tree, folder, *a)))  # fmt: skip
        elif why == "loop":
            monkeypatch.setattr(train, "_loops", lambda state, row: True)
        else:
            real = factory.patch_round.train_rounds
            earlier = {1: {"cause": "review", "kept": [], "base": "0" * 40, "gate": None,
                           "paired_above": None, "paired_below": None}}  # fmt: skip
            monkeypatch.setattr(factory.patch_round, "train_rounds", lambda root, folder, began: (
                earlier if folder.name == upper else real(root, folder, began)))  # fmt: skip
        named = _paired_at(root, capsys)[-1]
        assert (named["next"], named["change"]) == ("patch", trees[0].name), named
        assert named.get("with") is None, named


    @needs_uv
    def test_a_pair_builds_each_round_on_its_own_stack(tmp_path, capsys) -> None:
        """614 R4: the lower round's `BASE-TREE` is its own stacked commit outside the change folders,
        holding nothing of the upper change; the upper's is the upper's stacked commit, holding the
        lower change as it was before its patch."""
        root, trees = _two_faults(tmp_path)
        _paired_at(root, capsys)
        assert _run(capsys, factory.train.cmd_train, root, patch=trees[0].name)[0] == 0
        state = json.loads(_state_file(root).read_text(encoding="utf-8"))
        for tree in (trees[0], trees[2]):
            base = factory.patch_asks(tree, _folder(tree))[1]["base"]
            stacked = state["changes"][tree.name]["stacked"]
            diff = _git(tree, "diff", "--name-only", base, stacked, "--", ".", ":(exclude).sdlc/work")
            assert diff == "", (tree.name, diff)
        low = factory.patch_asks(trees[0], _folder(trees[0]))[1]["base"]
        up = factory.patch_asks(trees[2], _folder(trees[2]))[1]["base"]
        assert not _git(trees[0], "ls-tree", "--name-only", low, "cc.txt", "bad-b.txt")
        assert _git(trees[2], "ls-tree", "--name-only", up, "bad-a.txt") == "bad-a.txt"


    @pytest.mark.portable
    def test_a_pairs_run_plan_joins_its_groups(tmp_path) -> None:
        """614 R5: a reading naming the lower round's step and the upper's under `with` plans each in
        its own worktree and joins them group by group, so `train --run` starts both together."""
        low, up = tmp_path / "001-aa", tmp_path / "003-cc"
        reading = {"next": "patch-check", "change": "001-aa", "worktree": str(low), "by": "person",
                   "round": 1, "roles": ["test"], "gate": True,
                   "with": {"change": "003-cc", "worktree": str(up), "next": "patch-check",
                            "round": 1, "roles": ["code", "test"], "gate": False}}  # fmt: skip
        groups, stopped = factory.train._run_plan(tmp_path, reading)
        assert stopped is None and len(groups) == 1, groups
        assert groups[0] == [
            (["gate", "001-aa", "--patch"], low),
            (["agent", "001-aa", "--task", "patch-review", "--role", "test"], low),
            (["agent", "003-cc", "--task", "patch-review", "--role", "code"], up),
            (["agent", "003-cc", "--task", "patch-review", "--role", "test"], up),
        ]
        built = {**reading, "next": "patch-build", "with": {**reading["with"], "next": "patch-build"}}
        groups, _ = factory.train._run_plan(tmp_path, built)
        assert groups == [[(["agent", "001-aa", "--task", "patch"], low),
                           (["agent", "003-cc", "--task", "patch"], up)]]  # fmt: skip


    @needs_uv
    def test_the_loop_runs_a_pairs_steps_in_one_group(tmp_path, capsys, monkeypatch) -> None:
        """614 R5: `train --run` over two proven faults starts the two builders' sessions together,
        each in its own worktree, and lands the batch."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        for tree in (trees[0], trees[2]):
            (_folder(tree) / "runs").mkdir(exist_ok=True)
            (_folder(tree) / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        reply = "Removed it.\n\n## Evidence\n\n$ true\nexit: 0\n"
        calls = fake_claude(tmp_path, monkeypatch, {
            "marshal": {"reply": FAULT_PAIR},
            f"{names[0]}:builder": {"run": ["rm", "-f", "bad-a.txt"], "reply": reply, "sleep": 1},
            f"{names[2]}:builder": {"run": ["rm", "-f", "bad-b.txt"], "reply": reply, "sleep": 1},
        })  # fmt: skip
        _begin(root, capsys, "person")
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        assert out["landed"] == names and out["ejected"] == [], out
        builders = [c for c in calls() if c["agent"] == "builder"]
        assert sorted(c["change"] for c in builders) == [names[0], names[2]], builders
        assert max(c["start"] for c in builders) < min(c["end"] for c in builders), "together"


    @needs_uv
    def test_independent_faults_are_patched_together_and_gated_once(tmp_path, capsys) -> None:
        """614 R5, R7: the two rounds take their steps side by side, the upper's under `with`; neither
        is amended until both are done, then the lower's `patch-end`, then the upper's, with no gate
        between; the changes above restack and the tip is gated once, green, and the batch lands."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        readings = _paired_at(root, capsys)
        readings += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
        steps = [(r["next"], r.get("change")) for r in readings]
        builds = [r for r in readings if r["next"] == "patch-build"]
        assert len(builds) == 1 and builds[0]["with"]["change"] == names[2], builds
        ends = [i for i, s in enumerate(steps) if s[0] == "patch-end"]
        assert [steps[i][1] for i in ends] == [names[0], names[2]], steps
        assert ends[1] == ends[0] + 1, "no gate between the two amends"
        first = steps.index(("patch-build", names[0]))
        assert not [s for s in steps[first : ends[0]] if s[0] == "patch-end"], "none amended early"
        gates = [s for s in steps[ends[1] :] if s[0] == "gate"]
        assert gates == [("gate", names[2])], gates
        assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
        for name in (names[0], names[2]):
            assert "Patched (patch-1): " in _git(root, "log", "-1", "--format=%B", _closes(root)[name])
        assert not (root / "bad-a.txt").exists() and not (root / "bad-b.txt").exists()


    @needs_uv
    def test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again(tmp_path, capsys) -> None:
        """614 R8: an upper round that also changed the lower's path is set aside once both are done:
        `patch-aside` on it, `train --aside` writing the vouched aside record and putting its code back
        as its `BASE-TREE` held it; the lower is amended, the upper restacks, and a new round opens on
        it for the same red, gated itself, with no marshal call and no bisect; the set-aside round is
        never amended, and the batch lands."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        seen: dict[int, bool] = {}

        def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
            if tree.name == names[2]:
                seen[k] = (tree / "bad-b.txt").is_file()
                if k == 1:
                    (tree / "bad-a.txt").unlink(missing_ok=True)  # the lower's own path
            return _own_fix(tree, folder, k, reading)

        marshal = _ruling(fault=FAULT_PAIR)
        readings = _paired_at(root, capsys, marshal)
        readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal)
        at = next(i for i, r in enumerate(readings) if r["next"] == "patch-aside")
        aside = readings[at]
        assert (aside["change"], aside["shared"]) == (names[2], ["bad-a.txt"]), aside
        assert aside["did"]["undo"].startswith(f"git checkout {aside['did']['aside_tree']} -- ")
        folder = _folder(trees[2])
        record = factory.patch_path(folder, 1, "aside")
        assert factory.vouched(trees[2], folder, record)
        assert "SHARED: bad-a.txt" in record.read_text(encoding="utf-8").splitlines()
        rest = [(r["next"], r.get("change")) for r in readings[at + 1 :]]
        assert rest[0] == ("patch-end", names[0]), rest
        reopened = next(r for r in readings[at:] if r["next"] == "patch" and r["change"] == names[2])
        assert reopened["gate"] == factory.patch_asks(trees[2], folder)[1]["gate"], reopened
        assert seen == {1: True, 2: True}, "the set-aside round's code was gone before round 2 built"
        checks = [r for r in readings[at:] if r["next"] == "patch-check" and r["change"] == names[2]]
        assert checks and checks[0]["gate"] is True, "the new round gated itself"
        assert [r["why"] for r in marshal.seen].count("fault") == 1, "no second marshal call"
        assert not _bisect_gates(readings, len(readings)), "no bisect"
        assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
        message = _git(root, "log", "-1", "--format=%B", _closes(root)[names[2]])
        assert "Patched (patch-2): " in message and "(patch-1)" not in message, message


    @needs_uv
    def test_a_red_tip_after_a_pair_runs_the_upper_round_again(tmp_path, capsys) -> None:
        """614 R9: a tip still red with a line the pair's `FAULT` quoted, after both rounds are
        amended, opens a round on the upper change for the new red at once: no marshal call, no
        bisect, and no loop halt for the paired round's ungated `- FIXED:` line; the rerun is a
        plain round, and a red after it holding the same line is bisected, never rerun again."""
        root, trees = _two_faults(tmp_path)
        config = root / ".sdlc" / "config.toml"
        config.write_text(config.read_text("utf-8") + 'round_check = "true"\n', encoding="utf-8")
        _git(root, "commit", "-q", "-am", "a narrow round check: only the train's gate sees the red")
        names = [t.name for t in trees]

        def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
            if tree.name == names[2]:
                return _claiming(tree, folder, k, reading).replace("bad.txt", "bad-b.txt")
            return _own_fix(tree, folder, k, reading)

        marshal = _ruling(fault=FAULT_PAIR)
        patches: list[dict] = []

        def third(r: dict) -> bool:
            patches.extend([r] if r["next"] == "patch" else [])
            return len(patches) == 3 or r["next"] in ("eject", "stop")

        readings = _paired_at(root, capsys, marshal)
        patches.append(readings[-1])
        readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal, until=third)
        rerun = patches[1]
        assert (rerun["change"], rerun.get("with")) == (names[2], None), rerun
        at = readings.index(rerun)
        assert (readings[at - 1]["next"], readings[at - 1]["change"]) == ("gate", names[2])
        assert [r["why"] for r in marshal.seen].count("fault") == 1, "no marshal call for the rerun"
        assert not _bisect_gates(readings, at), "no bisect before the rerun"
        assert not [r for r in readings if r["next"] == "eject"], "no loop halt"
        ask = _ask_lines(trees[2], 2)
        assert not [x for x in ask if x.startswith("PAIRED-")], "a plain round"
        assert _bisect_gates(readings[at:], len(readings) - at), "the next red bisects"


    @needs_uv
    def test_a_restack_conflict_after_a_pair_resolves_as_serial(tmp_path, capsys) -> None:
        """614 R10: the lower round's code clashing with the upper change's own (not its round's)
        meets the upper's restack after both amends as a conflict, which `resolve` takes as today,
        and the batch lands."""
        readme = {"README.md": "cc's one\ntwo\nthree\n"}
        root, trees = _two_faults(tmp_path, cc={"cc.txt": "cc\n", "bad-b.txt": "bad\n", **readme})
        names = [t.name for t in trees]

        def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
            if tree.name == names[0]:
                (tree / "README.md").write_text("aa's one\ntwo\nthree\n", encoding="utf-8")
            return _own_fix(tree, folder, k, reading)

        def resolve(tree: Path, files: list[str]) -> None:
            (tree / "README.md").write_text("aa's and cc's one\ntwo\nthree\n", encoding="utf-8")

        readings = _paired_at(root, capsys)
        readings += drive_train(factory, root, capsys, builder=builder, resolve=resolve,
                                marshal=_ruling())  # fmt: skip
        steps = [(r["next"], r.get("change")) for r in readings]
        assert ("patch-aside", names[2]) not in steps, "the rounds shared no path"
        resolving = [r for r in readings if r["next"] == "resolve"]
        assert [(r["change"], r["files"]) for r in resolving] == [(names[2], ["README.md"])]
        assert readings[-1]["next"] == "done" and readings[-1]["landed"] == names, readings[-1]
        assert (root / "README.md").read_text(encoding="utf-8").startswith("aa's and cc's one")


    def _raising(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """The lower's builder raises a decision, so its round stops; the upper fixes its own."""
        if tree.name == "001-aa":
            return "Can't.\n\n- DECISION: [blocking] Keep bad-a.txt?\n\n## Evidence\n\n$ true\nexit: 0\n"
        return _own_fix(tree, folder, k, reading)


    @needs_uv
    @pytest.mark.parametrize("way", ["stop", "eject", "put back", "--stop"])
    def test_a_pair_ends_on_every_way_out(tmp_path, capsys, way) -> None:
        """614 R11: a round that stops leaves the other read alone, a done one amended first and the
        stop halting the train; a change ejected or put back leaves the other's round read alone, gated
        at the tip if it was the upper; `train --stop` records each running round stopped. After any of
        these no reading names a `with` step or holds back a `patch-end`."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        _paired_at(root, capsys)
        readings = drive_train(factory, root, capsys, builder=_raising if way == "stop" else _own_fix,
                               until=lambda r: r["next"] == "patch-check")  # fmt: skip
        assert readings[-1].get("with"), readings[-1]
        if way == "stop":
            after = drive_train(factory, root, capsys, builder=_raising,
                                until=lambda r: r["next"] == "eject")  # fmt: skip
            steps = [(r["next"], r.get("change")) for r in after]
            upper_end = steps.index(("patch-end", names[2]))
            assert steps[-1] == ("eject", names[0]) and upper_end < len(steps) - 1, steps
            assert "decision" in after[-1]["reason"], after[-1]
            assert 1 in factory.patch_round.patch_amended(trees[2], _folder(trees[2]))
        elif way == "--stop":
            code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
            assert code == 0, out
            for tree in (trees[0], trees[2]):
                now = factory.patch_state(tree, _folder(tree))
                assert (now["state"], now["why"]) == ("stopped", factory.train.PUT_BACK_WHY), now
            return
        else:
            gone = names[2] if way == "eject" else names[0]
            state = json.loads(_state_file(root).read_text(encoding="utf-8"))
            cause = "refusal" if way == "eject" else "marshal"
            state["changes"][gone].update(fault=f"{way} in a test", fault_cause=cause)
            _state_file(root).write_text(json.dumps(state), encoding="utf-8")
            assert _run(capsys, factory.train.cmd_train, root, eject=gone)[0] == 0
            after = drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
            assert after[-1]["next"] == "done", after[-1]
            if gone == names[0]:
                kept = factory.patch_asks(trees[2], _folder(trees[2]))[1]
                assert kept["paired_below"] == names[0] and not factory.patch_path(
                    _folder(trees[2]), 1, "gate").exists(), "the upper's gate stays at the tip"  # fmt: skip
        assert not [r for r in after if isinstance(r.get("with"), dict)], "no with after the way out"
    EOF
    uv run --quiet --group dev ruff format tests/test_train.py >/dev/null; uv run --quiet --group dev ruff check tests/test_train.py | tail -5
Exit: 0
Stages: 1 0
Output:
         |                                                                                                     ^^^^
    9279 |     assert not [r for r in after if isinstance(r.get("with"), dict)], "no with after the way out"
         |

    Found 1 error.
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 87

Command:
    sed -n 9268,9280p tests/test_train.py
Exit: 0
Output:
            state = json.loads(_state_file(root).read_text(encoding="utf-8"))
            cause = "refusal" if way == "eject" else "marshal"
            state["changes"][gone].update(fault=f"{way} in a test", fault_cause=cause)
            _state_file(root).write_text(json.dumps(state), encoding="utf-8")
            assert _run(capsys, factory.train.cmd_train, root, eject=gone)[0] == 0
            after = drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
            assert after[-1]["next"] == "done", after[-1]
            if gone == names[0]:
                kept = factory.patch_asks(trees[2], _folder(trees[2]))[1]
                assert kept["paired_below"] == names[0] and not factory.patch_path(
                    _folder(trees[2]), 1, "gate").exists(), "the upper's gate stays at the tip"  # fmt: skip
        assert not [r for r in after if isinstance(r.get("with"), dict)], "no with after the way out"

### Call 88

Command:
    uv run --quiet --group dev ruff check tests/test_train.py | tail -2; timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "two_change_fault or three_changes or proven_pair or pairs_run_plan" 2>&1 | grep -E "^E  |^E   |passed|failed|Error" | head -30
Exit: 0
Stages: 1 0 0
Output:
    All checks passed!
    E           AssertionError: ('FAIL shared.txt', "EVIDENCE 'FAIL shared.txt' is in no red gate of 001-aa's or 003-cc's own and names no path only one of them edits")
    E           assert ({} == {}
    E
    E             Use -v to get more diff and 'proves neither' in "EVIDENCE 'FAIL shared.txt' is in no red gate of 001-aa's or 003-cc's own and names no path only one of them edits")
    tests/test_train.py:8931: AssertionError
    1 failed, 3 passed, 458 deselected in 11.64s

### Call 89

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "two_change_fault or pair_builds or would_halt or independent_faults" 2>&1 | grep -E "^E  |^E   |passed|failed|Error" | head -30
Exit: 0
Stages: 0 0 0
Output:
    6 passed, 456 deselected in 23.00s

### Call 90

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train.py -k "loop_runs_a_pairs or sharing_a_path or red_tip_after_a_pair or restack_conflict_after or every_way_out" 2>&1 | grep -E "^E  |^E   |passed|failed|Error|^FAILED|test_train.py:[0-9]+:" | head -40
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'patch', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-1723/test_a_red_tip_after_a_pair_ru0/host/.claude/worktrees/00
    E       assert ('001-aa', '003-cc') == ('003-cc', None)
    E
    E         At index 0 diff: '001-aa' != '003-cc'
    E         Use -v to get more diff
    tests/test_train.py:9191: AssertionError
    E           AssertionError: {'under_way': True, 'next': 'eject', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-1723/test_a_pair_ends_on_every_way_0/host/.claude/worktree
    E           assert 'decision' in "001-aa's patch round 1 stopped: the gate was red 3 times; 1 patch round in this train (patch-1): /sdlc-factory:build 001"
    tests/test_train.py:9258: AssertionError
    E           assert 1 == 0
    tests/test_train.py:9273: AssertionError
    E               KeyError: 1
    tests/test_train.py:9277: KeyError
    FAILED tests/test_train.py::test_the_loop_runs_a_pairs_steps_in_one_group - A...
    FAILED tests/test_train.py::test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again
    FAILED tests/test_train.py::test_a_red_tip_after_a_pair_runs_the_upper_round_again
    FAILED tests/test_train.py::test_a_pair_ends_on_every_way_out[stop] - Asserti...
    FAILED tests/test_train.py::test_a_pair_ends_on_every_way_out[eject] - assert...
    FAILED tests/test_train.py::test_a_pair_ends_on_every_way_out[put back] - Key...
    6 failed, 2 passed, 454 deselected in 60.71s (0:01:00)

### Call 91

Command:
    sed -n 8960,9300p tests/test_train.py
Exit: 0
Output:
            code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
            assert code == 0, out
            for tree in (trees[0], trees[2]):
                now = factory.patch_state(tree, _folder(tree))
                assert (now["state"], now["why"]) == ("stopped", factory.train.PUT_BACK_WHY), now
            return
        else:
            gone = names[2] if way == "eject" else names[0]
            state = json.loads(_state_file(root).read_text(encoding="utf-8"))
            cause = "refusal" if way == "eject" else "marshal"
            state["changes"][gone].update(fault=f"{way} in a test", fault_cause=cause)
            _state_file(root).write_text(json.dumps(state), encoding="utf-8")
            assert _run(capsys, factory.train.cmd_train, root, eject=gone)[0] == 0
            after = drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
            assert after[-1]["next"] == "done", after[-1]
            if gone == names[0]:
                kept = factory.patch_asks(trees[2], _folder(trees[2]))[1]
                gated = factory.patch_path(_folder(trees[2]), 1, "gate").exists()
                assert kept["paired_below"] == names[0] and not gated, "its gate stays at the tip"
        assert not [r for r in after if isinstance(r.get("with"), dict)], "no with after the way out"

### Call 92

Command:
    grep -n "def _run_plan" -A60 plugins/factory/scripts/train.py | head -90; grep -n "def fake_claude" -A50 tests/*.py | grep -n "start\|end\|sleep" | head
Exit: 0
Stages: 0 0 0
Output:
    3450-            f"{name} needs {' and '.join(firsts)} run before its commit, behind your prompt",
    3451-            ", ".join(f"factory.py {b} {num}" for b in firsts) + f", then {RERUN}",
    3452-        )
    3453-    if nxt == "resolve" and not reading.get("files"):
    3454-        return stop(
    3455-            f"a rebase is under way in {name}'s worktree with no conflicted file",
    3456-            f"run git status in its worktree, then {RERUN}",
    3457-        )
    3458-    if nxt == "eject" and reading.get("cause") not in RUN_EJECTS:
    3459-        # Checks that only ran out of time may pass a second run, which is the person's to choose:
    3460-        # one can be a paid build (529 R12). A passing one is read as any other, and lands it.
    3461-        again = f"factory.py accept {num}, then {RERUN}; or " if reading.get("timed_out") else ""
    3462-        return stop(
    3463-            reading.get("reason") or f"the train names a fault in {name}",
    3464-            f"{again}{RERUN} to leave {num} out and go on, or {PUT_BACK}",
    3465-        )
    2:tests/train_driver.py-406-    """A stand-in `claude` on PATH for the agents `train --run` starts. `plan` maps
    5:tests/train_driver.py-409-    `sleep`, seconds; `run`, a command (an argv) to run before it replies; `block`, a flag file:
    6:tests/train_driver.py-410-    the first call writes it and `<flag>.started`, then waits for good; `once`, the entry used
    10:tests/train_driver.py-414-    each with `agent`, `change`, `start`, `end`, `prompt` and `markers`, the loops' markers

### Call 93

Command:
    sed -n 400,500p tests/train_driver.py
Exit: 0
Output:
        passing one when unset) and doing nothing else; `exit`, a code it exits with, once logged,
        replying nothing (596 R12). Returns a reader of the calls it finished,
        each with `agent`, `change`, `start`, `end`, `prompt` and `markers`, the loops' markers
        (`AUTOPILOT_RUN_ENV`, `TRAIN_RUN_ENV`) its env held, by name (228 R2)."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir(exist_ok=True)
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        (tmp_path / "agents.json").write_text(json.dumps(plan or {}), encoding="utf-8")
        log = tmp_path / "agents.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("TRAIN_AGENTS", str(tmp_path / "agents.json"))
        monkeypatch.setenv("TRAIN_AGENTS_LOG", str(log))

        def calls() -> list[dict]:
            if not log.exists():
                return []
            return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()]

        return calls

### Call 94

Command:
    sed -n 340,400p tests/train_driver.py
Exit: 0
Output:
    if entry.get("run"):
        subprocess.run(entry["run"], cwd=cwd, capture_output=True)
    with open(os.environ["TRAIN_AGENTS_LOG"], "a", encoding="utf-8") as f:
        f.write(json.dumps({"agent": agent, "change": cwd.name, "start": start, "end": time.time(),
                            "prompt": argv[argv.index("-p") + 1], "markers": markers}) + "\\n")
    if entry.get("exit"):
        print("the session failed", file=sys.stderr)
        sys.exit(entry["exit"])
    reply = entry.get("reply")
    if reply is None:
        if agent.startswith("reviewer-"):
            reply = "VERDICT: PASS\\n\\n## Evidence\\n$ true\\nexit: 0\\n"
        elif agent == "arbiter":
            reply = "- DROPPED: nothing: nothing asked\\n"
        else:
            reply = "Done.\\n\\n## Evidence\\n\\n$ true\\nexit: 0\\n"
    print(json.dumps({"type": "system", "subtype": "init", "session_id": "s"}))
    bash_calls(reply, 0)
    print(json.dumps({"type": "assistant",
                      "message": {"role": "assistant", "content": [{"type": "text", "text": reply}]}}))

### Call 95

Command:
    cat > /tmp/dbg614.py <<'EOF'
    import json, sys
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "loop_runs_a_pairs" --showlocals 2>&1 | grep -E "builders =|calls =" | head -5 | cut -c1-3000
Exit: 0
Stages: 1 0 0 0
Output:
            calls = fake_claude(tmp_path, monkeypatch, {
            builders = [c for c in calls() if c["agent"] == "builder"]

### Call 96

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "loop_runs_a_pairs" --showlocals 2>&1 | grep -E "^builders|^calls|^out " | cut -c1-2500
Exit: 0
Stages: 1 0 0
Output:
    builders   = [{'agent': 'builder', 'change': '001-aa', 'start': 1798342774.578787, 'end': 1798342775.5891252, ...}, {'agent': 'builder', 'change': '003-cc', 'start': 1798342775.7127638, 'end': 1798342776.726141, ...}]
    calls      = <function fake_claude.<locals>.calls at 0x10864a200>
    out        = {'landed': ['001-aa', '002-bb', '003-cc'], 'live': [], 'moves': 0, 'register_moves': 0, ...}

### Call 97

Command:
    grep -n "_run_plan(\|def _run_group\|def _run_step\|ThreadPool\|Popen\|def _train_run\|def cmd_train_run\|def _run_once" plugins/factory/scripts/train.py | head -30
Exit: 0
Stages: 0 0
Output:
    3340:def _train_run(main: Path) -> int:
    3372:def _run_group(main: Path, group: list[tuple[list[str], Path]]) -> list[dict]:
    3384:            proc = subprocess.Popen(
    3405:def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    3412:        mine, stopped = _run_plan(main, {**reading, "with": None})
    3415:        theirs, stopped = _run_plan(main, {**reading, **beside, "with": None})
    3666:def _run_steps(main: Path) -> int:
    3729:        groups, stopped = _run_plan(main, reading)

### Call 98

Command:
    sed -n 3666,3800p plugins/factory/scripts/train.py
Exit: 0
Output:
                              f"{out.get('undo')}", file=sys.stderr, flush=True)  # fmt: skip


    def _settle_counter(root: Path) -> None:
        """`.sdlc/last-id` conflicted, as it is whenever two locally numbered changes land one after
        the other: never the builder's, it keeps the higher of the two numbers, as `sdlc.py base` does
        on a fast-forward, so no number is handed out twice."""
        if factory.COUNTER not in factory._conflicted(root):
            return
        sides = [factory._git(root, "show", f":{n}:{factory.COUNTER}") or "" for n in (2, 3)]
        numbers = [int(s) for s in sides if s.strip().isdigit()]
        if not numbers:
            return
        (root / factory.COUNTER).write_text(f"{max(numbers):03d}\n", encoding="utf-8", newline="\n")
        factory.landing._stage(root, factory.COUNTER)


    def _rebase_settling(
        root: Path, onto: str, upstream: str, env: dict
    ) -> tuple[subprocess.CompletedProcess, list[str]]:

### Call 99

Command:
    grep -n "def _loop" -A15 tests/test_train.py | head -20
Exit: 0
Stages: 0 0
Output:
    3032:def _loop(root: Path, capsys) -> tuple[int, dict, str]:
    3033-    """`train --run` in process, its own steps each a subprocess: exit, JSON, progress lines."""
    3034-    capsys.readouterr()
    3035-    code = factory.train.cmd_train(root, run=True)
    3036-    said = capsys.readouterr()
    3037-    return code, json.loads(said.out), said.err
    3038-
    3039-
    3040-def _committed_step(root: Path, name: str) -> dict:
    3041-    """The `runs/land-step.md` a landed change's own commit holds."""
    3042-    own = _closes(root)[name]
    3043-    return factory.run_records.read_land_step(
    3044-        _git(root, "show", f"{own}:.sdlc/work/{name}/{factory.run_records.LAND_STEP.as_posix()}")
    3045-    )
    3046-
    3047-

### Call 100

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "loop_runs_a_pairs" 2>&1 | grep -E "^E " | head -60 | cut -c1-400
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: together
    E       assert 1798342807.4007869 < 1798342807.2611861
    E        +  where 1798342807.4007869 = max(<generator object test_the_loop_runs_a_pairs_steps_in_one_group.<locals>.<genexpr> at 0x10b550860>)
    E        +  and   1798342807.2611861 = min(<generator object test_the_loop_runs_a_pairs_steps_in_one_group.<locals>.<genexpr> at 0x10b552740>)

### Call 101

Command:
    sed -n 3300,3405p plugins/factory/scripts/train.py
Exit: 0
Output:
                    env=_run_env(main), stdin=subprocess.DEVNULL, stdout=out_f, stderr=err_f,
                )  # fmt: skip
                started.append((argv, proc, out_f, err_f))
            for argv, proc, out_f, err_f in started:
                code = proc.wait()
                texts = []
                for f in (out_f, err_f):
                    f.seek(0)
                    texts.append(f.read().decode("utf-8", "replace"))
                try:
                    data = json.loads(texts[0])
                except ValueError:
                    data = None
                results.append({"argv": argv, "code": code, "said": texts[1],
                                "out": data if isinstance(data, dict) else None})  # fmt: skip
        factory._git_forget()
        return results


    def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:

### Call 102

Command:
    grep -n '< min(c\["end"\]\|"together"\|SDLC_CPUS\|session_slots\|_slots' tests/test_train.py | head -20
Exit: 0
Stages: 0 0
Output:
    3869:    assert max(c["start"] for c in reviews) < min(c["end"] for c in reviews), "together"
    6573:    entered `machine_slots()` is still there when the host's check starts."""
    6578:    real_slot, real_check = factory.machine_pool.machine_slots, factory._run_check
    6593:    monkeypatch.setattr(factory.machine_pool, "machine_slots", slot)
    6605:    real_slot, real_check = factory.machine_pool.machine_slots, factory._run_check
    6624:    monkeypatch.setattr(factory.machine_pool, "machine_slots", slot)
    9093:    assert max(c["start"] for c in builders) < min(c["end"] for c in builders), "together"

### Call 103

Command:
    sed -n 3840,3872p tests/test_train.py; grep -n "def cmd_agent" -A5 plugins/factory/scripts/factory.py | head; grep -n "builder.*slot\|slot.*builder\|one_build\|BUILD_LOCK\|build_lock\|session_lock" plugins/factory/scripts/*.py | head -20
Exit: 0
Stages: 1 0
Output:
        resolved = {"README.md": "first's one, and second's\ntwo\nthree\n"}
        plan = {f"{second}:resolver": {"write": resolved}}
        for role in REVIEWED:
            plan[f"{second}:reviewer-{role}"] = {"sleep": 1}
        calls = fake_claude(tmp_path, monkeypatch, plan)
        _begin(root, capsys)
        code, out, _ = _loop(root, capsys)
        assert (code, out.get("done")) == (0, True), out
        reviews = [c for c in calls() if c["change"] == second and c["agent"].startswith("reviewer-")]
        assert len(reviews) == len(REVIEWED), reviews
        assert max(c["start"] for c in reviews) < min(c["end"] for c in reviews), "together"
        assert (root / "README.md").read_text(encoding="utf-8").startswith("first's one, and second's")


    11561:def cmd_agent(
    11562-    root: Path,
    11563-    ident: str,
    11564-    task: str,
    11565-    role: str | None,
    11566-    decided: str | None,

### Call 104

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''@needs_uv
    def test_the_loop_runs_a_pairs_steps_in_one_group(tmp_path, capsys, monkeypatch) -> None:
        """614 R5: `train --run` over two proven faults starts the two builders' sessions together,
        each in its own worktree, and lands the batch."""
        root, trees = _two_faults(tmp_path)
    '''
    new='''@needs_uv
    @pytest.mark.real_processes
    def test_the_loop_runs_a_pairs_steps_in_one_group(tmp_path, capsys, monkeypatch) -> None:
        """614 R5: `train --run` over two proven faults starts the two builders' sessions together,
        each in its own worktree, and lands the batch. Its pool fits both, whatever this machine's
        cores (355)."""
        root, trees = _two_faults(tmp_path)
        (root / ".sdlc" / "factory.toml").write_text("[machine]\\nslots = 24\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "machine.slots = 24")
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "factory.toml" tests/test_train.py | head -5; timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "loop_runs_a_pairs" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    2742:    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 1\n", encoding="utf-8")
    2838:    (root / ".sdlc" / "factory.toml").write_text("[land]\nmoves = 1\n", encoding="utf-8")
    3853:    (root / ".sdlc" / "factory.toml").write_text("[machine]\nslots = 24\n", encoding="utf-8")
    6639:# under its own memo (`memo_call`) and the base's `factory.toml` read once a commit (388 R9, its
    6696:# and the base's `factory.toml` read once a commit (388 R9, its notes.md), and 142 still with 407's
    .                                                                        [100%]
    1 passed, 461 deselected in 26.52s

### Call 105

Command:
    grep -n "^SAYS_EACH\|^FAULT_PAIR\|^def _two_faults\|^def _own_fix\|^def _paired_at\|^def _ask_lines" tests/test_train.py; sed -n "$(grep -n '^SAYS_EACH' tests/test_train.py | cut -d: -f1),+95p" tests/test_train.py
Exit: 0
Output:
        state = {"marshal": {"calls": []}}
        ruling = {
            "kind": "FAULT",
            "changes": ["001", "003"],
            "why": "x",
            "evidence": ["FAIL bad-b.txt"],
            "proofs": {"003-cc": ["FAIL bad-b.txt"]},
        }
        acted = {}
        train._act(state, acted, ruling)
        assert (acted["fault"], acted["faults"], acted["unproven"]) == ("003-cc", ["003-cc"],
                                                                       ["001-aa"])  # fmt: skip


    @needs_uv
    def test_a_fault_naming_three_changes_falls_back(tmp_path, capsys) -> None:
        """614 R1: a `FAULT` naming three changes, or one change twice, is refused with its reason in
        the checked record, nothing is laid on any change it names, and the red tip bisects."""
        for name, ruling in {
            "three": "RULING: FAULT 001, 002, 003\nWHY: all\nEVIDENCE: FAIL bad-a.txt\n",

### Call 106

Command:
    rm -rf /tmp/x614 && timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "sharing_a_path" --basetemp=/tmp/x614 2>&1 | tail -2; find /tmp/x614 -path "*003-cc/build/patch-*" | sort
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_train.py::test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again
    1 failed, 461 deselected in 7.05s
    /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/patch-1.aside.md
    /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/patch-1.ask.md
    /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/patch-1.evidence.md
    /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/patch-1.md
    /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/patch-2.ask.md
    /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/patch-2.evidence.md
    /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/patch-2.fixes
    /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/patch-2.gate.md
    /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/patch-2.md
    /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/patch-2.stop.md

### Call 107

Command:
    cd /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc && cat .sdlc/work/003-cc/build/patch-2.gate.md | head -60; echo ----; cat .sdlc/work/003-cc/build/patch-2.ask.md; echo ---; cat .sdlc/work/003-cc/build/patch-1.aside.md; git status --short; ls
Exit: 0
Output:
    ?? .sdlc/work/003-cc/build/patch-1.ask.md
    ?? .sdlc/work/003-cc/build/patch-1.evidence.md
    ?? .sdlc/work/003-cc/build/patch-1.md
    ?? .sdlc/work/003-cc/build/patch-2.ask.md
    ?? .sdlc/work/003-cc/build/patch-2.evidence.md
    ?? .sdlc/work/003-cc/build/patch-2.fixes
    ?? .sdlc/work/003-cc/build/patch-2.gate.md
    ?? .sdlc/work/003-cc/build/patch-2.md
    ?? .sdlc/work/003-cc/build/patch-2.stop.md
    ?? .sdlc/work/003-cc/reviews/patch-1/
    ?? .sdlc/work/003-cc/reviews/patch-2/
    ?? .sdlc/work/003-cc/runs/machine-use.jsonl
    ?? .sdlc/work/003-cc/runs/marshal-1.checked.md
    ?? .sdlc/work/003-cc/runs/marshal-1.md
    aa.txt
    bad-a.txt
    bb.txt
    cc.txt
    README.md
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/614-train-patches-faults-together

### Call 108

Command:
    cd /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees && for d in 001-aa 002-bb 003-cc; do echo "== $d"; git -C $d log --oneline -5; git -C $d ls-files bad-a.txt bad-b.txt; done; cat 003-cc/.sdlc/work/003-cc/runs/land-step.md 2>/dev/null | head; cat /tmp/x614/test_rounds_sharing_a_path_set0/host/.git/sdlc*/train* 2>/dev/null | head -50; ls /tmp/x614/test_rounds_sharing_a_path_set0/host/.git/
Exit: 0
Output:
    sdlc-factory-gate-15.lock
    sdlc-factory-gate-16.lock
    sdlc-factory-gate-17.lock
    sdlc-factory-gate-2.lock
    sdlc-factory-gate-3.lock
    sdlc-factory-gate-4.lock
    sdlc-factory-gate-5.lock
    sdlc-factory-gate-6.lock
    sdlc-factory-gate-7.lock
    sdlc-factory-gate-8.lock
    sdlc-factory-gate-9.lock
    sdlc-factory-machine-reading.json
    sdlc-factory-records.jsonl
    sdlc-factory-records.lock
    sdlc-factory-train-run.lock
    sdlc-factory-train.json
    sdlc-factory-trains.jsonl
    sdlc.lock
    worktrees
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/614-train-patches-faults-together

### Call 109

Command:
    grep -n "def _round_step" plugins/factory/scripts/train.py; sed -n "$(grep -n 'def _round_step' plugins/factory/scripts/train.py | cut -d: -f1),+75p" plugins/factory/scripts/train.py
Exit: 0
Output:
            )
            return {"next": "eject", "reason": why}
        if empty and not regate:
            mine["regate"] = {"round": k, "after": len(state["gates"])}
        return None


    def _rounds_said(rounds: dict[int, dict]) -> str:
        """The train's rounds on a change, as a halt names them (581 R11)."""
        named = ", ".join(f"patch-{k}" for k in rounds)
        return f"{len(rounds)} patch round{'s' if len(rounds) != 1 else ''} in this train ({named})"


    def _patch_halt(
        tree: Path, folder: Path, state: dict, need: dict, trees: dict[str, Path] | None = None
    ) -> str | None:
        """Why the train halts for the person rather than open another round on change `folder` for
        `need` (581 R11, R12), or None: the cap, `TRAIN_PATCHES`, reached, a round set aside counted
        (614 R8); (a) a red laid on it again whose output names a failure an earlier round of this
        train said it fixed (`- FIXED:`), but a round no gate checked, a paired upper one's (`GATE:

### Call 110

Command:
    grep -n "def _stacked\b\|def _stacked(" -A25 plugins/factory/scripts/train.py | head -40; grep -n "_round_step(" plugins/factory/scripts/train.py
Exit: 0
Output:
    284-    if state is None or folder.name not in train_live(state):
    285-        return None
    286-    return state, state["changes"][folder.name]
    287-
    288-
    289-def _worktree_print(tree: Path, folder: Path) -> str | None:
    290-    """A print of change `folder`'s worktree `tree` as a refusal leaves it (400 R7): sha256 over
    291-    its `HEAD`, its `_status_entries()`, `git diff --binary HEAD` and the contents of each
    292-    untracked file, which that diff leaves out: the change's own folder is untracked until the
    293-    train's `commit` (538). A link is read as where it points, a directory (a nested repo) as its
    294-    path alone. The change's `runs/` is left out of all of them, since every refusal rewrites
    295-    `runs/land-step.md` and a reading writes into other changes' copies. None when git, or an
    296-    untracked file, can't be read."""
    297-    runs = folder.relative_to(tree).as_posix() + "/runs"
    298-    head = factory._git(tree, "rev-parse", "HEAD")
    299-    entries = factory.landing._status_entries(tree)
    979:            step = _round_step(tree, folder, state, cfg)
    1169:def _round_step(tree: Path, folder: Path, state: dict, cfg: dict) -> dict | None:
    1364:    round's `step` (`_round_step()`) and the upper's: both running, the lower's step with the
    1371:    other = _round_step(utree, utree / factory.work_rel(utree) / upper, state, cfg)

### Call 111

Command:
    sed -n 955,1010p plugins/factory/scripts/train.py; grep -n "def train_live" -A8 plugins/factory/scripts/train.py
Exit: 0
Output:
                    if _settled(_call_for(state, kept), "ORDER"):
                        continue  # dropped: re-stacked by the new order, and reviewed again (596 R10)
                    return patching(name, step["need"], kept)
                if nxt.startswith("patch-"):
                    factory._record_land(tree, folder, "patch")
                    if beside := step.get("with"):
                        other = Path(beside["worktree"])
                        factory._record_land(other, other / factory.work_rel(other) / beside["change"],
                                             "patch")  # fmt: skip
                    return done(nxt, name, **step)
        if state["moves"] > cfg["land"]["moves"]:
    259:def train_live(state: dict) -> list[str]:
    260-    """The changes still in the train, in its order: neither ejected nor landed."""
    261-    member_state = factory.run_records.member_state
    262-    return [n for n in state["order"] if member_state(state, n) == "live"]
    263-
    264-
    265-def train_onto(state: dict, name: str) -> str | None:
    266-    """What change `name` stacks on: the stacked commit of the live change before it, or, first
    267-    in the train as it stands, `base_tip` (the base's tip at the start, the last landed change's

### Call 112

Command:
    rm -rf /tmp/x614 && timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "sharing_a_path" --basetemp=/tmp/x614 2>&1 | grep -E "^E |passed|failed" | head -20 | cut -c1-600
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert False
    E        +  where False = <built-in method startswith of str object at 0x1009eaa10>('git checkout 6ff9f27506dd76eaf71194b28bd64b9915ab869a -- ')
    E        +    where <built-in method startswith of str object at 0x1009eaa10> = 'rm -f -- bad-a.txt bad-b.txt'.startswith
    1 failed, 461 deselected in 9.07s

### Call 113

Command:
    sed -n "$(grep -n 'def _set_aside' plugins/factory/scripts/train.py | cut -d: -f1),+60p" plugins/factory/scripts/train.py
Exit: 0
Output:
                (tree / p).unlink(missing_ok=True)
        undo = [f"git checkout {held} -- {' '.join(shlex.quote(p) for p in sorted(kept))}"] * bool(kept)
        if gone := sorted(set(back) - kept):
            undo.append(f"rm -f -- {' '.join(shlex.quote(p) for p in gone)}")
        return {
            "change": folder.name,
            "round": k,
            "state": "aside",
            "shared": shared,
            "aside_tree": held,
            "undo": " && ".join(undo) or None,
            "problems": problems,
        }, ""


    def _train_patch(main: Path, state: dict, ident: str) -> int:
        """`train --patch <NNN>` (581 R4): open the round the train's last reading named on a live
        change (`patching`), through `patch_round.open_train_round()`, which refuses while one of its
        rounds is open; refused, writing nothing, for any other change and under autopilot. A pair's
        (`with`, 614 R3) opens both rounds, or neither when either is refused: each checked first

### Call 114

Command:
    rm -rf /tmp/x614 && timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "sharing_a_path" --basetemp=/tmp/x614 2>&1 | grep -E "^E |passed|failed" | head -20 | cut -c1-900
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert False
    E        +  where False = <function vouched at 0x10d3c6980>(PosixPath('/private/tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc'), PosixPath('/private/tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/00
    E        +    where <function vouched at 0x10d3c6980> = factory.vouched
    1 failed, 461 deselected in 9.69s

### Call 115

Command:
    sed -n "$(grep -n '^def vouched' plugins/factory/scripts/factory.py | cut -d: -f1),+40p" plugins/factory/scripts/factory.py
Exit: 1
Output:
    sed: 1: "5741
    5752,+40p
    ": command expected

### Call 116

Command:
    sed -n 5741,5800p plugins/factory/scripts/factory.py
Exit: 0
Output:
                if where
                else []
            )
        except (OSError, UnicodeDecodeError):
            return False
        for line in lines:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if (
                isinstance(row, dict) and row.get("change") == folder.name
                and row.get("record") == record and "from" not in row
            ):  # fmt: skip
                return True
        return False


    # The roles whose agents can edit the change's worktree, its folder included: those `agent` watches.
    EDITS_ROLES = ("builder", "resolver")

### Call 117

Command:
    ls /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/ 2>&1; ls /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/ 2>&1
Exit: 1
Output:
    ls: /tmp/x614/test_rounds_sharing_a_path_set0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/: No such file or directory

### Call 118

Command:
    grep -n "aside\|did\|until" tests/train_driver.py | head -30
Exit: 0
Stages: 0 0
Output:
    72:    until=None,
    78:    """Run the train as the land skill did, step by step, in process. With `begin`, first begin
    95:    its step, under the reading's `with`, right after the lower's, and `patch-aside` runs `train
    96:    --aside`. `marshal(reading)` is the
    102:    failure. Stops at `done`, at `stop` (after `--stop`), or once `until(reading)` holds. Returns
    103:    every reading, an `eject`'s with what `--eject` printed as `did`."""
    114:        if until is not None and until(out):
    150:            out["did"] = done
    223:        elif nxt == "patch-aside":
    224:            code, done = _run(capsys, factory.train.cmd_train, root, aside=out["change"])
    226:            out["did"] = done
    229:    raise AssertionError(f"the train didn't finish in {limit} steps: {readings[-1]}")
    250:        out["did"] = done
    324:        out["did"] = done

### Call 119

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    readings = _paired_at(root, capsys, marshal)
        readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal)
        at = next(i for i, r in enumerate(readings) if r["next"] == "patch-aside")
        aside = readings[at]
        assert (aside["change"], aside["shared"]) == (names[2], ["bad-a.txt"]), aside
        assert aside["did"]["undo"] == "rm -f -- bad-a.txt bad-b.txt", "it put both deletions back"
        folder = _folder(trees[2])
        record = factory.patch_path(folder, 1, "aside")
        assert factory.vouched(trees[2], folder, record)
        assert "SHARED: bad-a.txt" in record.read_text(encoding="utf-8").splitlines()
        rest'''
    new='''    readings = _paired_at(root, capsys, marshal)
        readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal,
                                until=lambda r: bool(readings) and r["next"] == "patch-end")  # fmt: skip
        at = next(i for i, r in enumerate(readings) if r["next"] == "patch-aside")
        aside = readings[at]
        assert (aside["change"], aside["shared"]) == (names[2], ["bad-a.txt"]), aside
        assert aside["did"]["undo"] == "rm -f -- bad-a.txt bad-b.txt", "it put both deletions back"
        folder = _folder(trees[2])
        record = factory.patch_path(folder, 1, "aside")
        assert factory.vouched(trees[2], folder, record)
        assert "SHARED: bad-a.txt" in record.read_text(encoding="utf-8").splitlines()
        assert (trees[2] / "bad-b.txt").is_file(), "its code was put back"
        readings = readings[:-1] + drive_train(factory, root, capsys, builder=builder, marshal=marshal)
        rest'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n 70,120p tests/train_driver.py
Exit: 0
Output:
        `strict`, every gate must pass, no stack may conflict, a close must merge and a `stop` is a
        failure. Stops at `done`, at `stop` (after `--stop`), or once `until(reading)` holds. Returns
        every reading, an `eject`'s with what `--eject` printed as `did`."""
        if begin is not None and factory.read_train(root) is None:
            code, out = _run(
                capsys, factory.train.cmd_train, root, begin=[t.name for t in begin], by=by
            )
            assert code == 0 and out["state"] == "begun", out
        readings: list[dict] = []
        for _ in range(limit):
            code, out = _run(capsys, factory.train.cmd_train, root)
            readings.append(out)
            nxt = out.get("next")
            if until is not None and until(out):
                return readings
            if nxt in (None, "done"):
                return readings
            if nxt == "stop":
                assert not strict, out
                code, stopped = _run(capsys, factory.train.cmd_train, root, stop=True)

### Call 120

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal,
                                until=lambda r: bool(readings) and r["next"] == "patch-end")  # fmt: skip'''
    new='''    readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal,
                                until=lambda r: r["next"] == "patch-end")  # fmt: skip'''
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    rm -rf /tmp/x614 && timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "sharing_a_path" --basetemp=/tmp/x614 2>&1 | grep -E "^E |passed|failed" | head -20 | cut -c1-900
Exit: 0
Stages: 1 0 0 0
Output:
    E       KeyError: 1
    1 failed, 461 deselected in 10.82s

### Call 121

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "sharing_a_path" 2>&1 | grep -B15 "KeyError: 1" | head -40
Exit: 0
Stages: 1 0 0
Output:
            at = next(i for i, r in enumerate(readings) if r["next"] == "patch-aside")
            aside = readings[at]
            assert (aside["change"], aside["shared"]) == (names[2], ["bad-a.txt"]), aside
            assert aside["did"]["undo"] == "rm -f -- bad-a.txt bad-b.txt", "it put both deletions back"
            folder = _folder(trees[2])
            record = factory.patch_path(folder, 1, "aside")
            assert factory.vouched(trees[2], folder, record)
            assert "SHARED: bad-a.txt" in record.read_text(encoding="utf-8").splitlines()
            assert (trees[2] / "bad-b.txt").is_file(), "its code was put back"
            readings = readings[:-1] + drive_train(factory, root, capsys, builder=builder, marshal=marshal)
            rest = [(r["next"], r.get("change")) for r in readings[at + 1 :]]
            assert rest[0] == ("patch-end", names[0]), rest
            reopened = next(r for r in readings[at:] if r["next"] == "patch" and r["change"] == names[2])
    >       assert reopened["gate"] == factory.patch_asks(trees[2], folder)[1]["gate"], reopened
                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 1

### Call 122

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    assert (trees[2] / "bad-b.txt").is_file(), "its code was put back"
        readings = readings[:-1]'''
    new='''    assert (trees[2] / "bad-b.txt").is_file(), "its code was put back"
        red = factory.patch_asks(trees[2], folder)[1]["gate"]
        readings = readings[:-1]'''
    s=s.replace(old,new)
    s=s.replace('''    assert reopened["gate"] == factory.patch_asks(trees[2], folder)[1]["gate"], reopened''','''    assert reopened["gate"] == red, (reopened, red)''')
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "sharing_a_path" 2>&1 | grep -E "^E |passed|failed" | head -20 | cut -c1-1500
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed, 461 deselected in 10.20s

### Call 123

Command:
    grep -n "^def _claiming" -A12 tests/test_train.py; grep -n "def _pair_rerun" -A45 plugins/factory/scripts/train.py
Exit: 0
Output:
    2897-    accepted in this train (R24): it bisects, with no second `fault` call. A line counts only as a
    2898-    whole line of the output, stripped, and no shorter than `EVIDENCE_MIN` (D3)."""
    2899-    tail = _whole_lines(_red_tail(state, trees, tip_red))
    2900-    return any(
    2901-        len(line.strip()) >= EVIDENCE_MIN and line.strip() in tail
    2902-        for c in _marshal_calls(state) if _settled(c, "FAULT")
    2903-        for line in c.get("evidence") or []
    2904-    )  # fmt: skip
    2905-
    2906-
    2907-# ---------------------------------------------------------------- the marshal's additions
    2908-#
    2909-# An `ADD:` line beside a ruling names a change that became ready while the train ran (604): the
    2910-# script checks it (`addition_refusal()`) and adds it on top, where it lands `by=auto` (`_join()`),
    2911-# or proposes it for the next landing, or refuses it, each outcome recorded beside the call.
    2912-
    2913-
    2914-# Why a train takes no addition at all (604 R7).
    2915-NO_ADDITION_AUTOPILOT = "autopilot's train takes no addition"
    2916-NO_ADDITION_BEFORE = "a train begun before 604 takes no addition"

### Call 124

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    readings = _paired_at(root, capsys, marshal)
        patches.append(readings[-1])
        readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal, until=third)'''
    new='''    readings = _paired_at(root, capsys, marshal)  # its `patch` is read again, the drive's first
        readings += drive_train(factory, root, capsys, builder=builder, marshal=marshal, until=third)'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "red_tip_after_a_pair" 2>&1 | grep -E "^E |passed|failed" | head -20 | cut -c1-1500
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: no loop halt
    E       assert not [{'under_way': True, 'next': 'eject', 'change': '003-cc', 'worktree': '<tmp>/pytest-of-<user>/pytest-1747/test_a_red_tip_after_a_pair_ru0/host/.claude/worktrees/003-cc
    1 failed, 461 deselected in 9.65s

### Call 125

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "red_tip_after_a_pair" --showlocals 2>&1 | grep -E "^readings " | tr '{' '\n' | grep -oE "'next': '[a-z-]+', 'change': '[0-9a-z-]+'|'reason': '[^']*'" | head -60
Exit: 0
Stages: 1 0 0 0 0
Output:
    'next': 'marshal', 'change': '001-aa'

### Call 126

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "red_tip_after_a_pair" --showlocals 2>&1 | grep -E "^readings " | grep -oE "'next': '[a-z-]+', 'change': '[0-9a-z-]+'|'reason': \"[^\"]*\"|'reason': '[^']*'" | head -60
Exit: 0
Stages: 1 0 0 0
Output:
    'next': 'marshal', 'change': '001-aa'

### Call 127

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    assert not [r for r in readings if r["next"] == "eject"], "no loop halt"
        ask = _ask_lines(trees[2], 2)'''
    new='''    ejects = [r.get("reason") for r in readings if r["next"] == "eject"]
        assert not ejects, ([(r["next"], r.get("change")) for r in readings], ejects)
        ask = _ask_lines(trees[2], 2)'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "red_tip_after_a_pair" 2>&1 | grep -E "^E " | head -5 | cut -c1-3000
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: ([('marshal', '001-aa'), ('commit', '001-aa'), ('commit', '002-bb'), ('commit', '003-cc'), ('stack', '001-aa'), ('stac...land-2.gate.md attempt 2: FAIL bad-b.txt, which patch round 2 fixed; 2 patch rounds in this tra
    E       assert not ['loop: the same failure again in 003-cc/build/land-2.gate.md attempt 2: FAIL bad-b.txt, which patch round 2 fixed; 2 patch rounds in this train (patch-1, patch-2)']

### Call 128

Command:
    grep -n "^- \*\*R9\|^R9\|R9\b" .sdlc/work/614-train-patches-faults-together/spec.md | head; awk '/R9/{p=1} p{print} /R10/{exit}' .sdlc/work/614-train-patches-faults-together/spec.md | head -30
Exit: 0
Stages: 0 0
Output:
    84:R9. A red tip after a pair runs the upper round again.
    151:R19. Every new reader of `EVIDENCE:` lines matches whole lines only, with 596's rule (`_whole_lines()`, `EVIDENCE_MIN`), never a substring test. That covers R2's proof of each change and R9's reader of the red tip.
    153:Test: `test_fault_evidence_is_a_whole_line_of_its_length` (extended to a two-change `FAULT` and to R9's reader), which fails if a short line, or part of a longer one, proves a change or opens a rerun.
    182:- The done record says `GATE: tip`, which R9's exemption from the loop rule reads.
    186:- **Red:** before 596's block that asks the marshal and bisects, `_named_gate()` checks R9's condition. It reads the paired `FAULT`'s evidence from the settled call and the red output with `_red_tail()`, and matches them with `_whole_li
    217:- **A train patches in place (581), halting on a fourth round, a loop or new terms.** The cap is still `TRAIN_PATCHES` a change, and a set-aside round counts towards it. The terms are unchanged. **The loop rule narrows in one place, sai
    R9. A red tip after a pair runs the upper round again.
    - This happens when both hold: the tip's red output contains any `EVIDENCE:` line of the `FAULT` that opened the pair, as a whole line no shorter than `EVIDENCE_MIN`; and the upper change's newest train round is the paired one, already amen
    - The reading then opens a new round on the upper change for that red, with no marshal call and no bisect.
    - `_patch_halt()` still applies. A paired round's `- FIXED:` lines were never gated, though, so they don't make this one rerun a loop.
    - A red holding none of those lines takes today's path.
    - The rerun happens once: it is a plain round, and the rules for any round apply to it.

    Test: train's `test_a_red_tip_after_a_pair_runs_the_upper_round_again`, which fails on a bisect, a marshal call or a loop halt at that point, or on a second rerun.

    R10. After a pair, a conflict at the upper change's restack goes to `resolve`, as today. The two rounds share no path, so the conflict can only be between the lower round's code and the upper change's own code, a conflict the serial path me

### Call 129

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
            if tree.name == names[2]:
                return _claiming(tree, folder, k, reading).replace("bad.txt", "bad-b.txt")
            return _own_fix(tree, folder, k, reading)

        marshal = _ruling(fault=FAULT_PAIR)
        patches: list[dict] = []'''
    new='''    def builder(tree: Path, folder: Path, k: int, reading: dict) -> str:
            if tree.name == names[2] and k == 1:
                return _claiming(tree, folder, k, reading).replace("bad.txt", "bad-b.txt")
            if tree.name == names[2]:  # the rerun claims nothing, so a loop can't halt what follows
                return _undoing(tree, folder, k, reading)
            return _own_fix(tree, folder, k, reading)

        marshal = _ruling(fault=FAULT_PAIR)
        patches: list[dict] = []'''
    assert old in s
    s=s.replace(old,new)
    old='''    ejects = [r.get("reason") for r in readings if r["next"] == "eject"]
        assert not ejects, ([(r["next"], r.get("change")) for r in readings], ejects)
    '''
    new='''    assert not [r for r in readings if r["next"] == "eject"], "no loop halt"
    '''
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "red_tip_after_a_pair" 2>&1 | grep -E "^E |passed|failed" | head -8 | cut -c1-2000
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed, 461 deselected in 9.19s

### Call 130

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''        assert "decision" in after[-1]["reason"], after[-1]'''
    new='''        assert after[-1]["reason"].startswith(f"{names[0]}'s patch round 1 stopped: "), after[-1]'''
    assert old in s
    s=s.replace(old,new)
    old='''def _raising(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """The lower's builder raises a decision, so its round stops; the upper fixes its own."""'''
    new='''def _raising(tree: Path, folder: Path, k: int, reading: dict) -> str:
        """The lower's builder fixes nothing and raises a decision, so its round stops; the upper
        fixes its own."""'''
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "every_way_out" 2>&1 | grep -E "^E |passed|failed|test_train.py:[0-9]+: " | head -20 | cut -c1-1500
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: no with after the way out
    E       assert not [{'under_way': True, 'next': 'patch-check', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-1756/test_a_pair_ends_on_every_way_0/host/.claude/worktrees/
    tests/test_train.py:9292: AssertionError
    E           assert 1 == 0
    tests/test_train.py:9285: AssertionError
    E               KeyError: 1
    tests/test_train.py:9289: KeyError
    3 failed, 1 passed, 458 deselected in 24.84s

### Call 131

Command:
    sed -n 9270,9295p tests/test_train.py
Exit: 0
Output:
            code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
            assert code == 0, out
            for tree in (trees[0], trees[2]):
                now = factory.patch_state(tree, _folder(tree))
                assert (now["state"], now["why"]) == ("stopped", factory.train.PUT_BACK_WHY), now
            return
        else:
            gone = names[2] if way == "eject" else names[0]
            state = json.loads(_state_file(root).read_text(encoding="utf-8"))
            cause = "refusal" if way == "eject" else "marshal"
            state["changes"][gone].update(fault=f"{way} in a test", fault_cause=cause)
            _state_file(root).write_text(json.dumps(state), encoding="utf-8")
            assert _run(capsys, factory.train.cmd_train, root, eject=gone)[0] == 0
            after = drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
            assert after[-1]["next"] == "done", after[-1]
            if gone == names[0]:
                kept = factory.patch_asks(trees[2], _folder(trees[2]))[1]
                gated = factory.patch_path(_folder(trees[2]), 1, "gate").exists()
                assert kept["paired_below"] == names[0] and not gated, "its gate stays at the tip"
        assert not [r for r in after if isinstance(r.get("with"), dict)], "no with after the way out"

### Call 132

Command:
    grep -n "def _train_eject" -A40 plugins/factory/scripts/train.py | grep -n "refus\|reading\|named" | head -20
Exit: 0
Stages: 0 0 0
Output:
    9:2331-        return factory.emit({"refusals": [why]}, 1)
    11:2333-        return factory.emit({"refusals": [f"{ident} isn't a live change of the train"]}, 1)
    16:2338-            {"refusals": [f"the train names no fault in {name}: run train first"]}, 1
    18:2340-    # A fault from a state written before the cause was kept reads as a refusal, which pauses.
    19:2341-    cause = (mine.get("fault_cause") if mine.get("fault") else None) or "refusal"
    27:2349-            {**out, "state": "refused", "refusals": [f"couldn't put {name} back: {why}"]}, 1
    33:2355-            # A resolution a review or a refusal stopped on is never replayed (289 R5).

### Call 133

Command:
    sed -n 2320,2400p plugins/factory/scripts/train.py
Exit: 0
Output:
            folder = tree / factory.work_rel(tree) / name
            undo, why = _put_back(tree, folder, mine, state.get("began"))
            if why:
                problems.append(f"couldn't put {name} back: {why}")
                continue
            if problem := _carry_fix(tree, folder, _fix_of(state, name)):
                problems.append(f"{name}: {problem}")
            if mine.get("pre"):
                factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
                if problem := _record_ejection(folder, "stop", state.get("began")):
                    problems.append(f"{name}: {problem}")
                factory.landing._amend_record(tree, folder)
            entry = {"change": name, "undo": undo,
                     "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]}  # fmt: skip
            # A move the put-back couldn't undo, offered to the person only while the work is still
            # uncommitted (422): once a landing commit holds it, a reset to before the move would
            # take the work off the branch, so only the base under it moved, and nothing is offered.
            moved = mine.get("moved") or {}
            undone = _back_to(mine) == moved.get("from")
            committed = _landing_commit(tree, name) is not None

### Call 134

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "every_way_out and eject" 2>&1 | grep -E "^E |where" | head -10 | cut -c1-1500
Exit: 0
Stages: 1 0 0 0
Output:
    E           assert 1 == 0

### Call 135

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''        assert _run(capsys, factory.train.cmd_train, root, eject=gone)[0] == 0
            after = drive_train'''
    new='''        code, out = _run(capsys, factory.train.cmd_train, root, eject=gone)
            assert code == 0, out
            after = drive_train'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "every_way_out and eject" 2>&1 | grep -E "^E " | head -10 | cut -c1-1500
Exit: 0
Stages: 1 0 0 0
Output:
    E           AssertionError: {'change': '003-cc', 'state': 'refused', 'reason': 'eject in a test', 'cause': 'refusal', ...}
    E           assert 1 == 0

### Call 136

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "every_way_out and eject" -vv 2>&1 | grep -oE "'refusals': \[[^]]*\]" | head -3
Exit: 0
Stages: 1 1 0
Output:
    (Bash completed with no output)

### Call 137

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "every_way_out and eject" -vv 2>&1 | grep -iE "couldn't put|refusals" | head -5 | cut -c1-1200
Exit: 0
Stages: 1 1 0 0
Output:
    (Bash completed with no output)

### Call 138

Command:
    sed -i '' 's/        assert code == 0, out\n        after = drive_train/X/' tests/test_train.py; python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    s=s.replace('''        code, out = _run(capsys, factory.train.cmd_train, root, eject=gone)
            assert code == 0, out
    ''','''        code, out = _run(capsys, factory.train.cmd_train, root, eject=gone)
            assert code == 0, out["refusals"]
    ''')
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "every_way_out and eject" 2>&1 | grep -E "^E " | head -5 | cut -c1-1500
Exit: 0
Stages: 1 0 0 0
Output:
    E           AssertionError: ["couldn't put 003-cc back: git reset --keep 132f7f805db0 refused: error: Entry '.sdlc/work/003-cc/runs/land-step.md' not uptodate. Cannot merge.
    E             fatal: Could not reset index file to revision '132f7f805db0c9f9994b712ed2ed1de387feda7d'."]
    E           assert 1 == 0
    [This command modified 1 file you've previously read: tests/test_train.py. Call Read before editing.]

### Call 139

Command:
    ls tests/ | grep -v "\.py$" | head; git status --short | head -30; sed -n "$(grep -n 'def _put_back' plugins/factory/scripts/train.py | cut -d: -f1),+70p" plugins/factory/scripts/train.py
Exit: 0
Output:
        `(round, file)` in order, applied three-way to the pre-train commit worktree `tree` was just
        reset to, and staged with the folder checked out beside it; then amended into that commit by
        `landing.py` (`_amend_message()`), its message the pre-train one with each `Patched
        (patch-<k>): …` paragraph of the stacked commit `kept` put just before its last paragraph,
        its trailers. Each was checked to apply first, in an index of its own. Why not, or None."""
        for k, path in patches:
            done = factory.landing._git_run(tree, ["apply", "--3way", "--index", str(path)])
            if done.returncode:
                return (f"patch round {k}'s diff won't apply: "
                        + (done.stderr or done.stdout).strip()[-300:])  # fmt: skip
        message = factory._git(tree, "log", "-1", "--format=%B") or ""
        if f"\n{factory.run_records.LANDED}: " not in "\n" + message:
            return "HEAD isn't the landing's commit, so the patch rounds have nothing to go into"
        parts = message.strip("\n").split("\n\n")
        said = factory._git(tree, "log", "-1", "--format=%B", kept) or ""
        for part in said.strip("\n").split("\n\n"):
            if part.startswith("Patched (patch-") and part not in parts:
                parts.insert(max(len(parts) - 1, 1), part)
        if why := factory.landing._amend_message(tree, "\n\n".join(parts) + "\n"):
            return f"the patch rounds couldn't be amended into the landing commit: {why}"

### Call 140

Command:
    sed -n "$(grep -n 'def _amend_record' plugins/factory/scripts/landing.py | cut -d: -f1),+40p" plugins/factory/scripts/landing.py
Exit: 0
Output:
            return f"uncommitted outside the change's folder: {', '.join(stray)}"
        said = factory._git(root, "log", "-1", "--format=%B") if dirty or message else ""
        if (dirty or message) and f"\n{factory.run_records.LANDED}: " not in "\n" + (said or ""):
            return "HEAD isn't the landing's commit, so its record has nothing to be amended into"
        if message:
            if dirty:
                _stage(root, rel, *also)
            if _amend_message(root, message, staged=bool(dirty)):
                return "the landing's record couldn't be added to the commit"
        elif dirty:
            _stage(root, rel, *also)
            if factory._git(root, "commit", "-q", "--amend", "--no-edit") is None:
                return "the landing's record couldn't be added to the commit"
        return None


    def _amend_message(root: Path, message: str, staged: bool = True) -> str | None:
        """The landing commit at worktree `root`'s HEAD amended, its message made `message`, with what
        is staged, or, without `staged`, the message alone: the one amend `_amend_record()` and a put
        back's carried train rounds (`train._carry_rounds()`, 581 R15) make. Why git refused, or

### Call 141

Command:
    grep -n "def test.*stop.*round\|def test.*round.*stop\|def test.*put_back\|def test.*puts_back\|def test.*eject.*round\|def test.*round.*eject" tests/test_train.py | head -20
Exit: 0
Stages: 0 0
Output:
    4943:def test_a_put_back_change_takes_its_patch_into_its_landing_commit(
    7276:def test_a_fourth_round_stops_the_train(tmp_path, capsys) -> None:
    7474:def test_a_put_back_keeps_the_train_s_patches(tmp_path, capsys) -> None:
    7516:def test_a_put_back_that_cannot_carry_them_refuses(tmp_path, capsys) -> None:
    8027:def test_a_put_back_lands_the_rest_without_it(tmp_path, capsys, monkeypatch) -> None:

### Call 142

Command:
    sed -n 7474,7560p tests/test_train.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_every_train_step_has_its_commands() -> None:
        """581 R17: a train round's steps (`patch` and each `ROUND_STEPS` names) are in `TRAIN_STEPS`,
        and `RUN_STEPS` pins each one's commands, every one a command of `factory.py`; each next
        `patch-verdicts` names is a `PATCH_STEPS` step with a train step of its own; `PATCH_STEPS`
        has `check` and `arbitrate`, and `run_records.LAND_STEPS` has `patch`."""
        rounds = {"patch", *factory.train.ROUND_STEPS.values()}
        assert rounds == {"patch", "patch-build", "patch-check", "patch-fix", "patch-arbitrate",
                          "patch-mend", "patch-end"}  # fmt: skip
        assert rounds <= set(factory.train.TRAIN_STEPS), rounds - set(factory.train.TRAIN_STEPS)
        for step in factory.train.TRAIN_STEPS:
            for argv in factory.train.RUN_STEPS.get(step, ()):
                assert argv[0] in factory.COMMANDS, (step, argv)
        assert rounds <= set(factory.train.RUN_STEPS), rounds - set(factory.train.RUN_STEPS)
        assert set(factory.train.ROUND_STEPS) <= set(factory.PATCH_STEPS)
        assert {"check", "arbitrate"} <= set(factory.PATCH_STEPS)
        assert "patch" in factory.run_records.LAND_STEPS


    # ---------------------------------------------------------------- the marshal (596)

### Call 143

Command:
    git diff -U0 plugins/factory/scripts/train.py | grep -n "^@@" | head -60; git diff -U0 plugins/factory/scripts/patch_round.py | grep "^@@" | head -30; grep -n "def stop_train_round" plugins/factory/scripts/patch_round.py
Exit: 0
Output:
    523:@@ -3027 +3409,13 @@ def _run_plan(main: Path, reading: dict) -> tuple[list | None, dict | None]:
    @@ -473,3 +473,5 @@ def _train_verdicts(
    @@ -490 +492,3 @@ def _train_verdicts(
    @@ -494 +498 @@ def _train_verdicts(
    @@ -523,0 +528,3 @@ def _train_verdicts(
    @@ -525 +532 @@ def _train_verdicts(
    @@ -620,2 +627,3 @@ def done_record(root: Path, folder: Path, k: int) -> dict | None:
    @@ -625 +633 @@ def done_record(root: Path, folder: Path, k: int) -> dict | None:
    @@ -627 +635,3 @@ def done_record(root: Path, folder: Path, k: int) -> dict | None:
    @@ -766 +776,3 @@ def terms_stop(root: Path, folder: Path, k: int, ask: dict) -> str | None:
    @@ -771,3 +783,6 @@ def open_train_round(root: Path, folder: Path, began: str, need: dict) -> tuple[
    @@ -788,0 +804,2 @@ def open_train_round(root: Path, folder: Path, began: str, need: dict) -> tuple[
    @@ -789,0 +807,2 @@ def open_train_round(root: Path, folder: Path, began: str, need: dict) -> tuple[
    @@ -826 +845,2 @@ def _record_patch_end(root: Path, folder: Path, out: dict) -> str | None:
    @@ -839,0 +860,2 @@ def _record_patch_end(root: Path, folder: Path, out: dict) -> str | None:
    @@ -859 +881,2 @@ def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:
    @@ -870,0 +894,2 @@ def cmd_patch_verdicts(root: Path, ident: str, record: bool) -> int:
    @@ -921,0 +947,6 @@ def _patch_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Pa
    @@ -954,0 +986,6 @@ def _patch_task(root: Path, folder: Path, task: str, role: str) -> tuple[str, Pa
    830:def stop_train_round(root: Path, folder: Path, why: str) -> str | None:

### Call 144

Command:
    awk '/^R11\./{p=1} p{print} /^R12\./{exit}' .sdlc/work/614-train-patches-faults-together/spec.md
Exit: 0
Output:
    R11. A pair ends on every way out:
    - **Either round stops.** Each round is then read alone. The stopped one halts the train, as 581 R13 does. The done one is amended first, by its `patch-end`.
    - **Either change is ejected or put back, or the train is stopped.** The other round is read alone, and its gate stays at the tip. `train --stop` records a running round as stopped, as 581 R15 does.

    After any of these, no reading names a `with` step or holds back a `patch-end`.

    Test: train's `test_a_pair_ends_on_every_way_out`, parametrized over a stop, an ejection, the marshal putting a change back, and `--stop`.

    **A train round mends an unreadable arbiter reply**

    R12. When a train round's `verified.md` won't read (`read_verified()` gives problems), `_train_verdicts()` names `mend` with `mend: ["arbiter"]`, once a round.

### Call 145

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old_start = s.index('@needs_uv\n@pytest.mark.parametrize("way", ["stop", "eject", "put back", "--stop"])')
    old_end = s.index('''    assert not [r for r in after if isinstance(r.get("with"), dict)], "no with after the way out"''')
    old_end = s.index('\n', old_end) + 1
    new = '''@needs_uv
    @pytest.mark.parametrize("way", ["stop", "eject", "put back", "--stop"])
    def test_a_pair_ends_on_every_way_out(tmp_path, capsys, way) -> None:
        """614 R11: a round that stops leaves the other read alone, a done one amended first and the
        stop halting the train; a change ejected or put back leaves the other's round read alone, gated
        at the tip if it was the upper; `train --stop` records each running round stopped. After any of
        these no reading names a `with` step or holds back a `patch-end`. An ejection is taken before
        the builders run: a change whose round left edits is never put back (581 R15)."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        _paired_at(root, capsys)
        at = "patch-build" if way in ("eject", "put back") else "patch-check"
        readings = drive_train(factory, root, capsys, builder=_raising if way == "stop" else _own_fix,
                               until=lambda r: r["next"] == at)  # fmt: skip
        assert readings[-1].get("with"), readings[-1]
        if way == "stop":
            after = drive_train(factory, root, capsys, builder=_raising,
                                until=lambda r: r["next"] == "eject")  # fmt: skip
            steps = [(r["next"], r.get("change")) for r in after]
            upper_end = steps.index(("patch-end", names[2]))
            assert steps[-1] == ("eject", names[0]) and upper_end < len(steps) - 1, steps
            assert after[-1]["reason"].startswith(f"{names[0]}'s patch round 1 stopped: "), after[-1]
            assert 1 in factory.patch_round.patch_amended(trees[2], _folder(trees[2]))
            after = after[upper_end:]
        elif way == "--stop":
            code, out = _run(capsys, factory.train.cmd_train, root, stop=True)
            assert code == 0, out
            for tree in (trees[0], trees[2]):
                now = factory.patch_state(tree, _folder(tree))
                assert (now["state"], now["why"]) == ("stopped", factory.train.PUT_BACK_WHY), now
            return
        else:
            gone = names[2] if way == "eject" else names[0]
            state = json.loads(_state_file(root).read_text(encoding="utf-8"))
            cause = "refusal" if way == "eject" else "marshal"
            state["changes"][gone].update(fault=f"{way} in a test", fault_cause=cause)
            _state_file(root).write_text(json.dumps(state), encoding="utf-8")
            code, out = _run(capsys, factory.train.cmd_train, root, eject=gone)
            assert code == 0, out["refusals"]
            after = []
            if gone == names[0]:
                after = drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling(),
                                    until=lambda r: r["next"] == "patch-end")  # fmt: skip
                assert after[-1]["change"] == names[2], after[-1]
                kept = factory.patch_asks(trees[2], _folder(trees[2]))[1]
                gated = factory.patch_path(_folder(trees[2]), 1, "gate").exists()
                assert kept["paired_below"] == names[0] and not gated, "its gate stays at the tip"
                after = after[:-1]
            after += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
            assert after[-1]["next"] == "done", after[-1]
            assert gone not in after[-1]["landed"], after[-1]
        assert not [r for r in after if isinstance(r.get("with"), dict)], "no with after the way out"
    '''
    s = s[:old_start] + new + s[old_end:]
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "every_way_out" 2>&1 | grep -E "^E |passed|failed|test_train.py:[0-9]+: " | head -20 | cut -c1-1500
Exit: 0
Stages: 0 0 0 0
Output:
    4 passed, 458 deselected in 25.99s

### Call 146

Command:
    timeout 3000 uv run --quiet --group dev pytest -q tests/test_train.py -p no:randomly > /tmp/x614-train.log 2>&1; tail -30 /tmp/x614-train.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bmtqzqghd. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-614-train-patches-faults-together/99905acd-7f45-4aba-9940-701210a840a5/tasks/bmt

### Call 147

Command:
    grep -n "def test_fault_evidence_is_a_whole_line_of_its_length" -A50 tests/test_train.py
Exit: 0
Output:
    8394-    assert refused(part) == (
    8395-        f"EVIDENCE {part!r} isn't a whole line of the red output of "
    8396-        "002-bb/build/land-1.gate.md attempt 1"
    8397-    )
    8398-    assert not said(part)
    8399-
    8400-
    8401-@needs_uv
    8402-def test_a_fault_quoting_a_line_not_in_the_red_still_bisects(tmp_path, capsys) -> None:
    8403-    """596 R24: a `FAULT` whose `EVIDENCE:` line isn't word for word in the red attempt's output
    8404-    is refused, its reason recorded, and the red tip is bisected as today."""
    8405-    root, trees = _red_saying(tmp_path)
    8406-    _begin(root, capsys, "person")
    8407-    marshal = _ruling(fault="RULING: FAULT 002\nWHY: bb\nEVIDENCE: FAIL tests/bb.txt\n")
    8408-    readings = drive_train(factory, root, capsys, builder=_fixing, marshal=marshal,
    8409-                           until=lambda r: r["next"] == "patch")  # fmt: skip
    8410-    at = next(i for i, r in enumerate(readings) if r["next"] == "marshal" and r["why"] == "fault")
    8411-    said = readings[at + 1]["marshal"][0]
    8412-    assert said["outcome"].startswith(
    8413-        "fell back: EVIDENCE 'FAIL tests/bb.txt' isn't a whole line of the red output"

### Call 148

Command:
    grep -n "def _paired_call" -A20 plugins/factory/scripts/train.py; grep -n "def _settled\b\|def _settled(" -A10 plugins/factory/scripts/train.py; grep -n "def _marshal_calls" -A6 plugins/factory/scripts/train.py
Exit: 0
Output:
    2877-    if call is None or state.get("by") not in TRAIN_PATCHERS:
    2878-        return None
    2511:def _settled(call: dict | None, kind: str | None = None) -> bool:
    2512-    """Whether `call` was read and acted on, as `kind` when given."""
    2513-    return bool(call and call.get("outcome") == "acted" and (kind is None or call["kind"] == kind))
    2514-
    2515-
    2516-def marshal_check(main: Path, cfg: dict, state: dict, trees: dict[str, Path], call: dict,
    2517-                  ruling: dict) -> str | None:  # fmt: skip
    2518-    """Why a `ruling` read from `call`'s reply is never acted on (R7, R11, R24), or None: an answer
    2519-    the call doesn't take (the plan `ORDER` or `CONTINUE`, a red tip `FAULT` or `CONTINUE`, any
    2520-    other call any but `FAULT`), a `PUT BACK` or `FAULT` naming no live change, a `FAULT` naming
    2521-    more than `PAIRED_FAULTS` changes or one twice (614 R1), a `PUT BACK`, `STOP` or `FAULT` with
    2446:def _marshal_calls(state: dict) -> list[dict]:
    2447-    return state["marshal"].setdefault("calls", [])
    2448-
    2449-
    2450-def _call_for(state: dict, failure: str | None) -> dict | None:
    2451-    """The call made for `failure`, a failure gets one at most (R8)."""
    2452-    if not failure or not marshal_on(state):

### Call 149

Command:
    grep -n "def marshal_on" -A8 plugins/factory/scripts/train.py; grep -n "^TRAIN_PATCHERS" plugins/factory/scripts/*.py
Exit: 0
Output:
    2441:def marshal_on(state: dict) -> bool:
    2442-    """Whether the train calls the marshal: a state `train --begin` wrote since 596 (R19)."""
    2443-    return isinstance(state.get("marshal"), dict)
    2444-
    2445-
    2446-def _marshal_calls(state: dict) -> list[dict]:
    2447-    return state["marshal"].setdefault("calls", [])
    2448-
    2449-
    plugins/factory/scripts/train.py:1159:TRAIN_PATCHERS = ("person", "auto")

### Call 150

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "whole_line_of_its_length" -p no:cacheprovider 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 461 deselected in 0.70s

### Call 151

Command:
    grep -n "def test_a_train_rounds_unreadable_arbiter_reply_is_mended_once" -A50 tests/test_patch_round.py; grep -n "^def _train_round\|^def _opened_by_train\|open_train_round" tests/test_patch_round.py | head
Exit: 0
Stages: 0 0
Output:
    891-def test_a_reply_rewritten_after_its_record_counts_for_nothing(
    892-    tmp_path, capsys, terms, no_evidence_check
    893-) -> None:
    894-    """581 R6, R8: a train round's reply counts only as the script wrote it. A reviewer's reply
    895-    rewritten after its record (a builder turning `CHANGES` into `PASS`) reads as missing, so the
    896-    reviewer is asked again; an arbiter's `verified.md` the script didn't record, or one rewritten
    897-    after it did, is weighed by the arbiter again."""
    898-    root = _ready(tmp_path)
    899-    folder = _train_round(root, capsys, kept=("land-1: code: name the flag",))
    900-    v = _verdicts(root, capsys)
    901-    _reviewed(root, capsys, v["missing"], {"code": "src/a.py:1: say why"})
    902-    assert _verdicts(root, capsys)["next"] == "arbitrate"
    903-    where = factory.patch_path(folder, 1, "reviews")
    904-    (where / "code.md").write_text("VERDICT: PASS\n", encoding="utf-8")
    905-    v = _verdicts(root, capsys)
    906-    assert (v["next"], v["missing"]) == ("check", ["code"]), v
    907-    _reviewed(root, capsys, ["code"], {"code": "src/a.py:1: say why"})
    782:def _train_round(root: Path, capsys, cause: str = "review", kept: tuple[str, ...] = ()) -> Path:
    783:    """Change 008's first train round opened (`open_train_round()`), built (`src/a.py` written,
    789:    out, why = factory.patch_round.open_train_round(root, folder, BEGAN, need)

### Call 152

Command:
    sed -n 760,856p tests/test_patch_round.py; grep -n "cause.*gate\|\"gate\"" tests/test_patch_round.py | head -20; sed -n "$(grep -n 'def open_train_round' plugins/factory/scripts/patch_round.py | cut -d: -f1),+50p" plugins/factory/scripts/patch_round.py
Exit: 0
Output:
        lines += [f"PAIRED-{side.upper()}: {need[f'paired_{side}']}" for side in ("above", "below")
                  if need.get(f"paired_{side}")]  # fmt: skip
        lines += [f"KEPT: {line}" for line in need.get("kept") or []]
        if red := need.get("gate"):
            lines.append(f"GATE: {red['file']} attempt {red['attempt']}")
        lines += [
            f"TERMS: {kind}: {item}" for kind in factory.TERMS_SAID for item in sorted(terms[kind])
        ]
        lines.append(f"BASE-TREE: {tree}")
        lines += [f"UNTRACKED: {p}" for p in sorted(untracked) if not p.startswith(work)]
        text = "\n".join(lines) + "\n"
        path = factory.patch_path(folder, k, "ask")
        try:
            factory._vouch(root, folder, path, text)
        except OSError as e:
            return None, f"couldn't vouch for the ask record, so wrote nothing: {e}"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")
        factory._record_land(root, folder, "patch")
        rel = path.relative_to(root).as_posix()

### Call 153

Command:
    sed -n 975,1000p plugins/factory/scripts/patch_round.py; sed -n 460,540p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
            # Only the arbiter's reply as the script wrote it, for this build, is weighed (581 R8).
            if not _reply_current(root, folder, where, Path(factory.run_records.VERIFIED).stem, built):
                return {**out, "next": "arbitrate"}
            verified, wrong = factory.read_verified(
                where / factory.run_records.VERIFIED, k, reviews, rel
            )
            if verified is None:
                return {**out, "next": "arbitrate"}
            if wrong and "arbiter" not in mended_:
                # Asked for once more, as a landing round's `mend` asks it (614 R12).
                return {**out, "next": "mend", "mend": ["arbiter"], "problems": wrong}
            if wrong:
                return stop(f"{rel} doesn't read after its mend: {wrong[0]}", wrong)
            kept = verified["kept"]
        out["kept"] = [f"{c['role']}: {c['change']}" for c in kept]
        if why := loop_stop(root, folder, k, ask, out["kept"], now):
            return stop(why)
        if why := terms_stop(root, folder, k, ask):
            return stop(why)
        return {**out, "next": "done"}

### Call 154

Command:
    grep -n "paired" plugins/factory/scripts/patch_round.py | head -20
Exit: 0
Stages: 0 0
Output:
    493:    tip = ask["paired_below"] is not None
    784:    change it runs beside, `PAIRED-ABOVE:` or `PAIRED-BELOW:` (`need`'s `paired_above` or
    785:    `paired_below`). Writes nothing else but the step the board shows, and with `check_only`
    807:    lines += [f"PAIRED-{side.upper()}: {need[f'paired_{side}']}" for side in ("above", "below")
    808:              if need.get(f"paired_{side}")]  # fmt: skip
    845:    `build/patch-<k>.done.md` saying whether it was reviewed, and for a paired upper round that its
    860:            if (factory.patch_asks(root, folder).get(k) or {}).get("paired_below"):
    947:        if lower := ask["paired_below"]:
    950:            lines = factory.train.paired_evidence(state, lower) if state else []
    952:            told.append(factory.prompt_part("patch", "paired", change=lower, evidence=evidence))

### Call 155

Command:
    sed -n 930,960p plugins/factory/scripts/patch_round.py; sed -n 840,870p plugins/factory/scripts/patch_round.py; grep -n "def _report\b\|def _report(" -A12 tests/test_patch_round.py
Exit: 0
Output:
                (factory.patch_path(folder, k, "done"), done),
            ]
        else:
            why = " ".join((out["why"] or "stopped").split())
            writes = [(factory.patch_path(folder, k, "stop"), f"{factory.PATCH_STOP}\nWHY: {why}\n")]
        for path, text in writes:
            try:
    66:def _report(root: Path, k: int, *built: str) -> Path:
    67-    path = factory.patch_path(_folder(root), k, "report")
    68-    path.parent.mkdir(parents=True, exist_ok=True)
    69-    lines = "".join(f"- BUILT: {d}: built\n" for d in built)
    70-    path.write_text(f"Patched.\n{lines}\n## Evidence\n\n$ ./check.sh\n", encoding="utf-8")
    71-    return path
    72-
    73-
    74-@pytest.fixture
    75-def no_evidence_check(monkeypatch):
    76-    """The evidence judge, which reads a session's own stream, stood in for: every reply holds."""
    77-    monkeypatch.setattr(factory.evidence, "evidence_problems", lambda *a, **k: [])
    78-

### Call 156

Command:
    sed -n 1,65p tests/test_patch_round.py; sed -n 370,412p tests/test_patch_round.py
Exit: 0
Output:
        # A third red gate.
        red = _ready(tmp_path / "red", check="false")
        assert _patch(red, capsys)[0] == 0
        _report(red, 1, "D1")
        steps = []
        for _ in range(6):
            out = _verdicts(red, capsys)
            steps.append(out["next"])
            if out["next"] == "gate":
                _run(capsys, factory.cmd_gate, red, "008", False, False, True)
            elif out["next"] == "fix":
                with factory.patch_path(_folder(red), 1, "fixes").open("a") as f:
                    f.write("fix\n")
            else:
                break
        assert steps == ["gate", "fix", "gate", "fix", "gate", "stop"], steps
        assert out["why"] == "the gate was red 3 times"
        assert _verdicts(red, capsys, record=True)["recorded"]
        assert factory.patch_state(red, _folder(red))["why"] == "the gate was red 3 times"

### Call 157

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_patch_round.py -k "paired_below_is_gated" -p no:cacheprovider 2>&1 | grep -E "^E |passed|failed" | head | cut -c1-1500
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed, 48 deselected in 0.62s

### Call 158

Command:
    awk '/^R17\./{p=1} /^R19\./{exit} p{print}' .sdlc/work/614-train-patches-faults-together/spec.md; awk '/^R13\./{p=1} /^R16\./{exit} p{print}' .sdlc/work/614-train-patches-faults-together/spec.md | head -40
Exit: 0
Stages: 0 0
Output:
    - the marshal's agent file and its prompt.

    Check: the `checks.md` section *The docs name the paired rounds*.

    R13. `stage <NNN> test` prints `landing` beside `cost`, with three parts:
    - **`others`:** each other change in an open worktree that is either ready (`parking.ready()`, its step `ready`) or nearly ready (at `stage: build`, its `runs/step.md` meeting `nearly_ready()`). Each comes with its step, round and limit, an
    - **`gate_seconds`:** the measured landing-gate time, `measured_seconds(rows, *REMOTE_LOCAL["land"])`, or null with fewer than `HISTORY_MIN` rows.
    - **`machine`:** `cpu_reading()`'s `load` and `stalled`, each null where the machine gives no reading, and the length of the gate queue (`gate_queue_at()`).

    It decides nothing and words no advice.

    Test: `test_handback_prints_what_landing_now_weighs` (`tests/test_factory_loop.py`), which fails if a ready or nearly ready change, or a shared path, is missing.

    R14. `patch-verdicts <NNN> --record` prints the same `landing` when it records `done` on a round no train opened. A train round's record prints none.

    Test: patch's `test_a_patch_rounds_done_prints_what_landing_now_weighs`.

    R15. Gathering these facts runs no process but `git`, writes nothing beyond what `stage` and `patch-verdicts --record` already write, and reaches no network.

    Test: `test_the_handback_facts_run_nothing_but_git`, which stands in for `subprocess.run` and `subprocess.Popen` and fails on any other program.

### Call 159

Command:
    ls plugins/factory/skills/build/ plugins/factory/skills/land/ plugins/factory/agents/ 2>&1; grep -n "^## \|^### " plugins/factory/skills/build/SKILL.md | head -30
Exit: 0
Stages: 0 0
Output:
    hold.md
    park.md
    patch-round.md
    rerun.md
    seed.md
    SKILL.md
    words.md

    plugins/factory/skills/land/:
    cases.md
    pr.md
    resume.md
    SKILL.md
    steps.md
    85:## Step 0 — The change and the run (mechanical, no confirmation needed)
    138:## Step 1 — Show it
    185:## Step 2 — WAIT for explicit approval
    293:## Step 3 — Run it
    468:## Step 4 — Report it ready to land
    496:## Out of scope

### Call 160

Command:
    sed -n 468,496p plugins/factory/skills/build/SKILL.md; grep -n "stage\|report\|Report\|done" plugins/factory/skills/build/patch-round.md | head -40
Exit: 0
Stages: 0 0
Output:
    Say plainly that nothing is committed, and end with the next step: `/sdlc-factory:land <NNN>`, from
    the main checkout, an ESCALATE included; `/sdlc:ship <NNN>`, from the change's worktree, only for a
    change land refuses. Then go on with the other changes: this stops nothing.

    When the person asks what's ready, read it:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ready
    ```

    Show each change in its order, with its decision, its `cost`'s `usd` and the others it `overlaps`,
    and how to land them: `/sdlc-factory:land`, from the main checkout, takes them as one batch in this
    order; only one it refuses is shipped by hand, `cd <worktree> && claude`, then `/sdlc:ship NNN`.
    Never start either yourself.

    ## Out of scope
    3:Read when `start` gives `patch` (Step 0): a change at `stage: test` whose decision stands. It says
    10:person wants. The decision and the stage stay as they are. A landing train under a person's or an
    45:- `done` or `stop`: record its end, then report it:
    51:Report `NNN-slug: patch round <k> done, ready to land`, with whether a review read it, or the stop's

### Call 161

Command:
    sed -n 40,60p plugins/factory/skills/build/patch-round.md
Exit: 0
Output:
    - `fix`: `agent <NNN> --task patch-fix`, in the background.
    - `review`: each role in `missing`, all together in the background,
      `agent <NNN> --task patch-review --role <role>`. No arbiter runs: a `CHANGES` stops the round, and
      the next patch round is offered them as kept lines.
    - `mend`: each role in `mend`, once a round, `agent <NNN> --task patch-mend --role <role>`.
    - `done` or `stop`: record its end, then report it:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py patch-verdicts <NNN> --record
    ```

    Report `NNN-slug: patch round <k> done, ready to land`, with whether a review read it, or the stop's
    why and `/sdlc-factory:build NNN` as the way on. Autopilot never opens or steps a patch round.

### Call 162

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/build/SKILL.md'
    s=open(p).read()
    old='''- what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and the
      `cost` that `stage <NNN> test` printed, an API-equivalent figure, not a bill.
    '''
    new='''- what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and the
      `cost` that `stage <NNN> test` printed, an API-equivalent figure, not a bill;
    - the `landing` it printed beside the cost, as facts: each other change ready or nearly ready,
      with its step, its round and limit, and the paths it shares with this one; the landing gate's
      measured time; the machine's load, its stalls and the gate queue. Whether to land now or wait
      for the others is the person's call: weigh nothing for them.
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    p='plugins/factory/skills/build/patch-round.md'
    s=open(p).read()
    old='''Report `NNN-slug: patch round <k> done, ready to land`, with whether a review read it, or the stop's
    why and `/sdlc-factory:build NNN` as the way on.'''
    new='''Report `NNN-slug: patch round <k> done, ready to land`, with whether a review read it and the
    `landing` the record printed, as facts, as Step 4 of `SKILL.md` reports them, the call left to the
    person; or the stop's why and `/sdlc-factory:build NNN` as the way on.'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "train patches in place\|patches in place" plugins/factory/README.md AGENTS.md plugins/factory/skills/land/*.md plugins/factory/agents/marshal.md plugins/factory/prompts/marshal.md docs/*.md 2>/dev/null | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:286:  step itself and starts the landing's agents, patches in place a change the gate found at fault
    plugins/factory/README.md:328:  patches in place.** The landing's scripts never edit code: under your yes, or an auto batch's,
    AGENTS.md:175:**A train patches in place** (581), bar autopilot's, halting on a fourth round, a loop or new terms.
    plugins/factory/agents/marshal.md:11:together, which the factory stacks one on another, gates once at the tip, patches in place when
    docs/REFERENCE.md:1860:train patches in place: the landing's scripts never edit code, but under the person's yes, or an

### Call 163

Command:
    sed -n 320,350p plugins/factory/README.md; grep -n "train.py\|patch_round.py" plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
      NNN --patched` amends the done round into its landing commit before anything else in the train
      moves; what is above re-stacks, and the tip is gated again with the whole check. Up to 3
      rounds a change. The train stops for you, `eject` with `cause` `patch`, on a fourth round; on a
      loop (a red showing a failure an earlier round's `- FIXED:` line said it fixed, a finding kept
      again, a round undoing another's lines); or on a round whose build changes the terms the
      landing showed (a sensitive or irreversible path, what a close runs, a skill's case, an open or
      raised decision). Autopilot's train never patches: it ejects a gate's fault and stops on kept
      lines. A change ejected because its landing review kept changes is built again by
      a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
      never clear until a done patch round names them (an `unbuilt` signal). The same holds
      for an answer the build doesn't follow, a fix an earlier landing carried
      (`runs/land-fix-carried`), a running patch round, whose signal says to wait for it, and one that
      stopped. A train that ejects or stops a
      change puts it back at its commit as it was before the train, its landing records back in its
      folder and the code of each round the train patched carried onto it (where that won't apply,
      `--eject` refuses and `--stop` says so, the branch left where it was); a done patch round on it is
      amended into that commit (`Patched (patch-<k>): …`) when
      the next train names `commit` for it, before the train records its pre-train commit, so a later
    1995:code that moves a host's branches, live in `scripts/train.py`, loaded and bound the same way and
    1998:`scripts/patch_round.py`, loaded and bound the same way, its constants and record readers left in

### Call 164

Command:
    cat plugins/factory/agents/marshal.md; echo ======; cat plugins/factory/prompts/marshal.md
Exit: 0
Output:
    ## ruling

    The train calls you (`${why}`) on ${change}, for the failure ${failure} (call ${call}): `round`, before it opens another patch round on the change; `loop`, as the same change's patch has broken the same other change before; `resolution`, be

    ## records

    The train's order, each change's place in it: ${order}.

    Each live change, its own size and paths (since what it stacked on, or its merge base before it stacks, outside the change folders), its overlaps, its dependencies among the live changes and its paths on the base branch's sensitive list:
    ${changes}

    Every earlier call in this train, with its ruling and its outcome: ${calls}.

    Every failure the train recorded, with who broke whom (`after` is the change whose patch round was amended most recently before it): ${failures}.

    The person's open instructions: ${instructions}.

    The changes that became ready since the train began and may join, each its paths since its merge base, its overlaps with the live changes, its dependencies and its sensitive paths:${candidates}

    Read what you need of the change folders and records; edit nothing and run nothing. End your reply with one `RULING:` line, then a `WHY:` line, then any `ADD:` lines.

### Call 165

Command:
    grep -n "patch" plugins/factory/skills/land/steps.md plugins/factory/skills/land/SKILL.md | head -30; sed -n 1990,2002p plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:214:`/sdlc-factory:build <NNN>`'s patch round. Take each change and its impact (`breaking`, `minor`,
    plugins/factory/skills/land/SKILL.md:215:`patch` or `none`) from what they typed, asking as plain text when either is unclear: no second
    plugins/factory/skills/land/SKILL.md:238:`--impact <NNN>=<part>` to `--begin`, `<part>` the one of `breaking`, `minor`, `patch` or `none` you
    plugins/factory/skills/land/SKILL.md:262:**The loop takes each step itself** (`commit`, `stack`, `resolve`, `gate`, `build`, `patch`,
    plugins/factory/skills/land/SKILL.md:282:archived, and its `Patched (patch-<k>):` lines), ejected
    plugins/factory/skills/land/SKILL.md:284:its undo, or the person resumed past it; and what the person does next: for a `patch` or
    plugins/factory/skills/land/SKILL.md:285:`marshal` cause or changes its landing review kept, `/sdlc-factory:build <NNN>`, whose patch round builds them,
    the factory commits) lives in `scripts/landing.py` beside it, which `factory.py` loads by path and
    binds to a live view of its own names; its docstring says where the line between the two falls.
    It is apart so a repo's `[review] sensitive` can name it, as this one's does, without naming the
    whole script: a change to the landing is reviewed in depth, a change elsewhere in `factory.py`
    needn't be. The train (`train`, its state, its tip's gate and its `--run` loop) and `resolve`, the
    code that moves a host's branches, live in `scripts/train.py`, loaded and bound the same way and
    listed in this repo's `[review] sensitive` too; it commits nothing, leaving every commit to
    `landing.py`. The patch round's commands (`patch`, `patch-verdicts`) and their own readers live in
    `scripts/patch_round.py`, loaded and bound the same way, its constants and record readers left in
    `factory.py`, but for its records' names and its lifecycle (`PATCH_LIFECYCLE`), read in
    `run_records.py`. The train's states and each change's in it (`TRAIN_LIFECYCLE`,
    `MEMBER_LIFECYCLE`) and a change's stages (`STAGE_LIFECYCLE`) are declared there too, and
    `docs/PROCESS.md`'s *Lifecycles* draws them. Each docstring is its module's rules: change a rule

### Call 166

Command:
    sed -n 55,80p plugins/factory/skills/land/steps.md; grep -n "aside\|PATCH_LIFECYCLE\|running.*stopped.*done" docs/PROCESS.md | head -20
Exit: 0
Stages: 0 0
Output:
      sensitive` path), as `/sdlc:ship` runs it for a change built by hand; recorded in
      `build/land-<n>.build.md`. Never bisected: a red build stops the train.
    - **`patch`**: as the yes approved, a red bisected to a change, or changes only its
      landing arbiter kept, is patched in place (`train --patch <NNN>`, then `patch-build` to
      `patch-end`, amending it in: `land <NNN> --patched`); the rest re-stack and are gated again.
      Up to 3 rounds a change; a fourth, a loop or changed terms stop the train.
    - **`marshal`**: the marshal's ruling, two or more changes live (`agent <NNN> --task marshal`),
      acted on once checked: reorder, put back (`eject`, `cause` `marshal`, the loop's own) or stop.
    - **`eject`** with `cause` `gate`, in a train of autopilot's alone: the change at fault leaves the
      train (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`;
      the `undo` is kept in the loop's output), with the reason and the gate file amended into its
      commit; the rest re-stack and the new tip is gated again. When the first change is at fault
      twice in a row, the base branch's own check is the likelier fault: the train stops.
    - **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
      each missing reviewer, started together (`agent <NNN> --task land-review --role <role>`), the
      arbiter when one asks for changes (`--task land-arbitrate`), or each role a mend names, once a
      round (`--task land-mend --role <role>`).
    - **`accept`**: the change's acceptance checks again on its commit as stacked (`accept <NNN>`),
      only while the reading clears them, read again from `checks.md` just before the run; a check
    171:### A patch round: `PATCH_LIFECYCLE`

### Call 167

Command:
    sed -n 165,215p docs/PROCESS.md; grep -rn "PATCH_LIFECYCLE\|patch-<k>.stop.md\|\.stop\.md" tests/test_feature_map.py tests/test_patch_lifecycle.py | head
Exit: 0
Stages: 0 0
Output:
    stateDiagram-v2
        state "under way" as under_way
        running
        [*] --> under_way: train --begin
        under_way --> running: train --run
        running --> under_way: train --run, train --cancel
        running --> [*]: train --run
        under_way --> [*]: train --stop, train
    ```

    ### A change in the train: `MEMBER_LIFECYCLE`

    The change's own entry in that file: `live` while the train still has it to land, `proposed` once
    its pull request is open where the base branch lands through pull requests, `landed` once it is on
    the base branch, and `ejected` once it was taken out. A change the marshal adds mid-train
    comes in `live`, and leaves the train again if it is refused before its commit (604). No build
    starts on a live or proposed one.

    tests/test_patch_lifecycle.py:1:"""The patch round's lifecycle (519): `run_records.PATCH_LIFECYCLE` declares its states, what moves
    tests/test_patch_lifecycle.py:19:LIFECYCLE = factory.run_records.PATCH_LIFECYCLE

### Call 168

Command:
    grep -rln "stateDiagram\|mermaid" tests/ | head; grep -rn "def test.*diagram\|def test.*mermaid\|def test.*lifecycle.*doc" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_lifecycles.py
    tests/lifecycles.py
    tests/test_feature_map.py
    tests/test_lifecycles.py:112:def test_the_diagram_draws_every_transition() -> None:

### Call 169

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_lifecycles.py tests/test_feature_map.py -p no:cacheprovider 2>&1 | grep -E "^E |passed|failed" | head -20 | cut -c1-600
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: say what puts it in ['aside'], above PATCH_LIFECYCLE's diagram
    E       assert not ['aside']
    1 failed, 49 passed in 1.78s

### Call 170

Command:
    sed -n 1,140p tests/test_lifecycles.py | grep -n "def \|say what puts\|diagram" | head -30
Exit: 0
Stages: 0 0 0
Output:
    25:def _lamp(state: str | None, command: str, way) -> list[str | None]:
    31:def test_a_table_well_formed_has_no_problem() -> None:
    51:def test_a_malformed_table_is_named(change, said) -> None:
    57:def test_by_hand_is_no_command() -> None:
    64:def test_a_move_not_declared_or_never_seen_is_named() -> None:
    78:def test_a_step_on_the_way_is_checked_too() -> None:
    84:def test_a_missing_or_wrong_cell_is_named() -> None:
    98:def test_an_unlisted_reader_is_named() -> None:
    100:    source = "def one():\n    return lamp()\ndef two():\n    return 1\ndef lamp():\n    pass\n"
    102:    def reads(module: str, fn: ast.AST) -> bool:
    112:def test_the_diagram_draws_every_transition() -> None:
    124:    assert lifecycles.diagram(table) == (
    139:def test_every_table_is_well_formed(name) -> None:

### Call 171

Command:
    grep -n "say what puts it in" -B25 tests/test_feature_map.py | head -50
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 172

Command:
    grep -rn "say what puts it in" tests/ | head; 
Exit: 0
Stages: 0 0
Output:
    tests/test_lifecycles.py:157:    assert not unsaid, f"say what puts it in {unsaid}, above {name}'s diagram"

### Call 173

Command:
    sed -n 136,175p tests/test_lifecycles.py
Exit: 0
Output:
        declares, and only commands `sdlc.py` or `factory.py` registers with the flags it names."""
        scripts = [lifecycles.registered(sdlc), lifecycles.registered(factory)]
        assert lifecycles.malformed(TABLES[name], scripts) == []


    @pytest.mark.parametrize("name", sorted(TABLES))
    def test_every_table_is_drawn_in_the_process_doc(name) -> None:
        """R19: `docs/PROCESS.md`'s *Lifecycles* has each table's diagram, drawn from it, under text
        that says what puts it in each state. To change one, paste the diagram this prints."""
        text = (lifecycles.ROOT / "docs" / "PROCESS.md").read_text(encoding="utf-8")
        section = text.partition("\n## Lifecycles\n")[2].split("\n## ")[0]
        parts = [part for part in section.split("\n### ")[1:] if f"`{name}`" in part.splitlines()[0]]
        wanted = f"```mermaid\n{lifecycles.diagram(TABLES[name])}```\n"
        assert len(parts) == 1, f"give {name} one heading under ## Lifecycles, then:\n\n{wanted}"
        said, _, drawn = parts[0].partition("```mermaid\n")
        unsaid = [state for state in TABLES[name]["states"] if f"`{state}`" not in said]
        assert not unsaid, f"say what puts it in {unsaid}, above {name}'s diagram"
        assert "```mermaid\n" + drawn.partition("```\n")[0] + "```\n" == wanted, (
            f"docs/PROCESS.md's diagram of {name} should be:\n\n{wanted}"
        )

### Call 174

Command:
    uv run --quiet --group dev python -c "
    import sys; sys.path.insert(0,'tests')
    import lifecycles
    from factory_helpers import factory
    print(lifecycles.diagram(factory.run_records.PATCH_LIFECYCLE))
    "
Exit: 0
Output:
    stateDiagram-v2
        running
        done
        stopped
        aside
        state "done, stopped or aside" as any_1
        [*] --> running: patch, train --patch
        any_1 --> running: patch
        done --> running: train --patch
        aside --> running: train --patch
        running --> done: patch-verdicts --record
        running --> stopped: patch-verdicts --record
        running --> aside: train --aside

### Call 175

Command:
    python3 - <<'EOF'
    p='docs/PROCESS.md'
    s=open(p).read()
    old='''`running` once its ask record is written, `done` with a done record and `stopped` with a stop
    record. The person opens one with `patch`; a landing train under a person's or an auto yes opens
    its own with `train --patch`, in place, up to 3 a change, and stops for the person on a fourth
    round, a loop or a patch that changes the terms the landing showed.

    ```mermaid
    stateDiagram-v2
        running
        done
        stopped
        [*] --> running: patch, train --patch
        done --> running: patch, train --patch
        stopped --> running: patch
        running --> done: patch-verdicts --record
        running --> stopped: patch-verdicts --record
    ```
    '''
    new='''`running` once its ask record is written, `done` with a done record and `stopped` with a stop
    record. The person opens one with `patch`; a landing train under a person's or an auto yes opens
    its own with `train --patch`, in place, up to 3 a change, and stops for the person on a fourth
    round, a loop or a patch that changes the terms the landing showed. Where the marshal's `FAULT`
    proved two changes at fault, the train runs both changes' rounds side by side, and the upper
    round is `aside` with an aside record, written by `train --aside` when it changed a path the lower
    round changed too: its code put back, it never lands, and the next round opens for the same red.

    ```mermaid
    stateDiagram-v2
        running
        done
        stopped
        aside
        state "done, stopped or aside" as any_1
        [*] --> running: patch, train --patch
        any_1 --> running: patch
        done --> running: train --patch
        aside --> running: train --patch
        running --> done: patch-verdicts --record
        running --> stopped: patch-verdicts --record
        running --> aside: train --aside
    ```
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_lifecycles.py tests/test_feature_map.py -p no:cacheprovider 2>&1 | grep -E "^E |passed|failed" | head -20 | cut -c1-600
Exit: 0
Stages: 0 0 0 0
Output:
    50 passed in 2.06s

### Call 176

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    old='''  moves; what is above re-stacks, and the tip is gated again with the whole check. Up to 3
      rounds a change.'''
    new='''  moves; what is above re-stacks, and the tip is gated again with the whole check. Where the
      marshal's `FAULT` names two changes, each `EVIDENCE:` line proving one of them alone (a red of
      its own folder, or a path only it edits), the two are **paired rounds**: `train --patch` opens
      both, each builder on its own stacked commit, the upper one told which lines of the red are the
      lower's; they take their steps side by side, neither amended until both are done, the lower's
      gated as any round and the upper's only at the tip, gated once. A tip still red with a line of
      that `FAULT` runs the upper change's round again, once, with no bisect. An upper round that
      changed a path the lower's changed too is set aside (`train --aside`, its code put back) and
      runs again on the lower amended in. A `FAULT` naming three changes or one twice is refused and
      bisects; a pair whose upper round would halt, or need a marshal `round` call, takes the
      serial path; a stop, an ejection or `train --stop` ends the pair, each round read alone. Up to
      3 rounds a change, a set-aside one counted.'''
    assert old in s
    s=s.replace(old,new)
    old='''`landing.py`. The patch round's commands (`patch`, `patch-verdicts`) and their own readers live in'''
    new='''`landing.py`; a two-change `FAULT`'s proof and the paired rounds it opens (`_fault_proof()`,
    `_pair_step()`, `_set_aside()`) are its too. The patch round's commands (`patch`, `patch-verdicts`)
    and their own readers live in'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)

    p='plugins/factory/skills/land/steps.md'
    s=open(p).read()
    old='''  Up to 3 rounds a change; a fourth, a loop or changed terms stop the train.'''
    new='''  Up to 3 rounds a change; a fourth, a loop or changed terms stop the train. A marshal's `FAULT`
      proving two changes pairs their rounds: one `train --patch <NNN>` opens both, the upper's step
      under the reading's `with`, taken beside the lower's; neither is amended until both are done,
      and the tip is gated once. `patch-aside` (`train --aside <NNN>`) sets aside an upper round that
      changed a path the lower's did, to run again once the lower is amended in.'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)

    p='AGENTS.md'
    s=open(p).read()
    old='''**A train patches in place** (581), bar autopilot's, halting on a fourth round, a loop or new terms.'''
    new='''**A train patches in place** (581), bar autopilot's, halting on a fourth round, a loop or new terms;
    a marshal's `FAULT` proving two changes patches both as paired rounds, gated once at the tip (614).'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)

    p='plugins/factory/agents/marshal.md'
    s=open(p).read()
    old='''- `RULING: FAULT <change>`, with `WHY:` and one or more `EVIDENCE:` lines, only when asked who a
      red tip is at fault for: each `EVIDENCE:` line a whole line of the red output, quoted word for
      word, never a part of one nor a line as short as `FAIL` or `Error`, which nearly every red
      holds; and each either seen in a red gate of that change's own folder, or naming a path that
      change edits and no other live change does. An accepted fault takes the step a bisect would
      have found, without the bisect; anything else bisects.'''
    new='''- `RULING: FAULT <change>`, with `WHY:` and one or more `EVIDENCE:` lines, only when asked who a
      red tip is at fault for: each `EVIDENCE:` line a whole line of the red output, quoted word for
      word, never a part of one nor a line as short as `FAIL` or `Error`, which nearly every red
      holds; and each either seen in a red gate of that change's own folder, or naming a path that
      change edits and no other live change does. An accepted fault takes the step a bisect would
      have found, without the bisect; anything else bisects.
    - `RULING: FAULT <change>, <change>`, the same, when the red holds two independent faults: each
      `EVIDENCE:` line proves one of the two alone, by a red of its own folder or a path only it
      edits, and a line both would claim refuses the ruling. Both proven, the train patches the two
      side by side, in paired rounds, and gates the tip once; one proven, that one alone. Three
      changes, or one named twice, is refused and bisects.'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)

    p='plugins/factory/prompts/marshal.md'
    s=open(p).read()
    old='''on a `fault` call only `RULING: FAULT <change>`, with `WHY:` and `EVIDENCE:` lines, each a whole line of the red output below quoted word for word, never a part of one nor a line as short as `FAIL`, or `RULING: CONTINUE` to bisect.'''
    new='''on a `fault` call only `RULING: FAULT <change>`, with `WHY:` and `EVIDENCE:` lines, each a whole line of the red output below quoted word for word, never a part of one nor a line as short as `FAIL`, or `RULING: CONTINUE` to bisect. Where the red holds two independent faults, `RULING: FAULT <change>, <change>` names both, at most two, each `EVIDENCE:` line proving one of them alone: a red of its own folder, or a path only it edits; the two are patched side by side and the tip gated once.'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n 1855,1866p docs/REFERENCE.md; sed -n 282,290p plugins/factory/README.md
Exit: 0
Output:
    on: fix what it names, then `/sdlc-factory:land`, or by hand `/sdlc:ship` before its commit and
    `/sdlc:close` after; a change `train --begin` left out, whose branch is behind, names instead the
    stop's own reason and way on, then `/sdlc-factory:land`. After the landing's yes no session acts on it: `factory.py train --run`,
    started in the background by `/sdlc-factory:land`, takes each step itself and lands the batch. The
    train patches in place: the landing's scripts never edit code, but under the person's yes, or an
    auto batch's, a change the gate found at fault, or whose landing review kept changes, keeps its
    place, and the train opens a patch round on it (`build/patch-<k>.ask.md`, `OPENED-BY: train`): its
    builder patches it, its gate and its reviewers by what it changes run together, and the done round
    is amended into its landing commit before the train moves on; the tip is gated again. Up to 3
    rounds a change; a fourth, a loop (the same failure again, a finding kept again, a round undoing
    another) or a round that changes the terms the landing showed stops the train for the person, an
      way, and the board shows each change's place in it. After
      your yes the skill runs the acceptance checks not already passed on the build as it stands (the
      build's `precheck`), and any cases still unnoted, behind their own prompts, then
      starts `factory.py train --run` in the background and ends its turn: the loop takes every
      step itself and starts the landing's agents, patches in place a change the gate found at fault
      or whose landing review kept changes, as your yes approved, runs each change's acceptance checks
      again as stacked while its `checks.md` is the
      one your yes covered (told the commit below the change's own as `SDLC_BASE`), runs the base
      branch's `[commands] build` once at the tip when a change

### Call 177

Command:
    sed -n 1866,1875p docs/REFERENCE.md
Exit: 0
Output:
    another) or a round that changes the terms the landing showed stops the train for the person, an
    ejection with `cause` `patch`. A put-back keeps the rounds' code. Autopilot's train ejects a
    change the gate found at fault and lands the rest. The loop stops at any other ejection, a train
    stop, checks to run again as stacked (its own run of them ran out of time, or they changed since
    the yes) or a refused push, recording the stop and the way on in the change's
    `runs/land-step.md`. A change put back with kept changes, or
    whose build doesn't follow an answer yet (the card's `Answers not built` row, an `unbuilt` signal at the
    landing, as a running patch round is), goes back to `/sdlc-factory:build NNN`, whose patch round
    builds them on its branch behind the person's yes, its decision standing, and lands after. One loop runs at a time, under a run lock in the git common dir
    (`sdlc-factory-train-run.lock`), and `train --cancel` stops it after the step in flight. While

### Call 178

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old='''ejection with `cause` `patch`. A put-back keeps the rounds' code. Autopilot's train ejects a'''
    new='''ejection with `cause` `patch`. Two changes the marshal's `FAULT` proves at fault in one red are
    patched side by side in paired rounds (`build/patch-<k>.ask.md`'s `PAIRED-ABOVE:` and
    `PAIRED-BELOW:`), the tip gated once after both; an upper round sharing a path with the lower's is
    set aside (`build/patch-<k>.aside.md`) and runs again. A put-back keeps the rounds' code. Autopilot's train ejects a'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    git grep -n "patch-<k>\.\(done\|stop\|ask\|amended\)\.md\|\.stop\.md\b" -- docs plugins/factory/README.md README.md | head -20
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1862:place, and the train opens a patch round on it (`build/patch-<k>.ask.md`, `OPENED-BY: train`): its
    docs/REFERENCE.md:1868:patched side by side in paired rounds (`build/patch-<k>.ask.md`'s `PAIRED-ABOVE:` and
    plugins/factory/README.md:1024:`build/patch-<k>.ask.md`,
    plugins/factory/README.md:1053:| `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for (a person's round), a reply still unread after its mend, an agent's edit of `decisions.md` or `spec.md`, a record th
    plugins/factory/README.md:1479:  build/patch-<k>.ask.md        a patch round's opening, vouched: ANSWER: D<n>, KEPT: <round>:
    plugins/factory/README.md:1486:  build/patch-<k>.done.md       DONE and REVIEWED: yes or no, with build/patch-<k>.snapshot, the
    plugins/factory/README.md:1487:                                round's hashes; or build/patch-<k>.stop.md, STOP and WHY:

### Call 179

Command:
    sed -n 1475,1495p plugins/factory/README.md; sed -n 1040,1060p plugins/factory/README.md
Exit: 0
Output:
    <!-- patch steps -->

    | Step | What moves it on | Bound |
    | --- | --- | --- |
    | `build` | the builder's report, `build/patch-<k>.md` (`agent --task patch`) | `AGENT_TIMEOUT` |
    | `gate` | `gate --patch`'s attempt on the round's build | `GATE_TIMEOUT` plus `SLOT_WAIT` |
    | `check` | a train's round alone: `gate --patch` and each of its reviewers by kind (`agent --task patch-review`), started together, each reply counted for the build its session read and only as `agent` wrote it (`<role>.build` holds both)
    | `fix` | the builder's fix (`agent --task patch-fix`), gated again; a third red gate is a `stop` | `AGENT_TIMEOUT`, twice a round |
    | `review` | every full-depth reviewer's reply (`agent --task patch-review`), when the review is due | `AGENT_TIMEOUT`, the reviewers together |
    | `arbitrate` | a train's round alone: the arbiter's `reviews/patch-<k>/verified.md` (`agent --task patch-arbitrate`), when a reviewer asks for changes, weighed only for the build it read and as `agent` wrote it (`verified.build`) | `AGENT_
    | `mend` | one mend of a reply whose evidence or verdict won't read (`agent --task patch-mend`) | `AGENT_TIMEOUT`, once a role a round |
    | `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot (a train's round, its arbiter's kept lines and `DONE-TREE:` too) | terminal |
    | `stop` | your next `/sdlc-factory:build NNN`: a third red gate, changes a review asked for (a person's round), a reply still unread after its mend, an agent's edit of `decisions.md` or `spec.md`, a record the script didn't write, or, a tr

    <!-- patch steps -->

    ## Decisions that are yours

    An agent that reaches a call that is yours (a trade-off the spec leaves open, a policy, scope)
    raises it instead of guessing: `- DECISION: [blocking] ...` or `- DECISION: [default] ...`, with the

### Call 180

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    reps = [
    ('''  build/patch-<k>.ask.md        a patch round's opening, vouched: ANSWER: D<n>, KEPT: <round>:
                                    <role>: <change>, DIRECTION: R<n>, BASE-TREE: <the tree it
                                    opened on> and UNTRACKED: <path>, a line each
    ''','''  build/patch-<k>.ask.md        a patch round's opening, vouched: ANSWER: D<n>, KEPT: <round>:
                                    <role>: <change>, DIRECTION: R<n>, BASE-TREE: <the tree it
                                    opened on> and UNTRACKED: <path>, a line each; one of a pair,
                                    PAIRED-ABOVE: or PAIRED-BELOW: <the change beside it>
    '''),
    ('''  build/patch-<k>.done.md       DONE and REVIEWED: yes or no, with build/patch-<k>.snapshot, the
                                    round's hashes; or build/patch-<k>.stop.md, STOP and WHY:
    ''','''  build/patch-<k>.done.md       DONE and REVIEWED: yes or no, with build/patch-<k>.snapshot, the
                                    round's hashes, and GATE: tip for a pair's upper round; or
                                    build/patch-<k>.stop.md, STOP and WHY:
      build/patch-<k>.aside.md      a pair's upper round set aside, vouched: ASIDE, WHY:, SHARED:
                                    <path> a line each and ASIDE-TREE: <its tree as set aside>
    '''),
    ('''| `mend` | one mend of a reply whose evidence or verdict won't read (`agent --task patch-mend`) | `AGENT_TIMEOUT`, once a role a round |''',
     '''| `mend` | one mend of a reply whose evidence or verdict won't read, or of a train round's `verified.md` that won't (`agent --task patch-mend`) | `AGENT_TIMEOUT`, once a role a round |'''),
    ('''| `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot (a train's round, its arbiter's kept lines and `DONE-TREE:` too) | terminal |''',
     '''| `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot (a train's round, its arbiter's kept lines and `DONE-TREE:` too, and a pair's upper round `GATE: tip`, never gated but at the tip) | terminal |'''),
    ]
    for a,b in reps:
        assert a in s, a[:60]
        s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_feature_map.py tests/test_skills.py tests/test_defaults.py tests/test_modules.py -p no:cacheprovider -k "not slow" 2>&1 | grep -E "^E |passed|failed" | head -20 | cut -c1-600
Exit: 0
Stages: 1 0 0 0
Output:
    E           AssertionError: sdlc-factory:build's SKILL.md is 31814 bytes, past its 31500
    E           assert 31814 <= 31500
    1 failed, 1011 passed, 1 deselected in 50.67s

### Call 181

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/build/SKILL.md'
    s=open(p).read()
    old='''- the `landing` it printed beside the cost, as facts: each other change ready or nearly ready,
      with its step, its round and limit, and the paths it shares with this one; the landing gate's
      measured time; the machine's load, its stalls and the gate queue. Whether to land now or wait
      for the others is the person's call: weigh nothing for them.
    '''
    new='''- its `landing`, as facts: the others ready or nearly so, with the paths they share; the gate's
      time; the machine's load and gate queue. Landing now or waiting is the person's call.
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    print(len(s.encode()))
    EOF
Exit: 0
Output:
    31648

### Call 182

Command:
    grep -rn "past its" tests/*.py | head -3; grep -n "31500\|SKILL_BUDGET\|BUDGET" tests/test_skills.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_acceptance.py:256:    """458: a check past its limit has its whole process group ended, the grandchild its
    tests/remote_gate.py:43:whose setup step timed out, as `gate.yml`'s playwright install does past its own 4 minutes. The
    tests/test_autopilot.py:2837:    problem = "parked past its deadline: staging db is still held by 219-other after 3 attempts"
    1884:FACTORY_BUDGETS = {"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}
    1892:    for name, ceiling in FACTORY_BUDGETS.items():
    1898:ORIENTING_BUDGET = 6_000
    1899:BUILD_SKILL_BUDGET = 62_500
    1908:    assert orienting <= ORIENTING_BUDGET, f"orienting.md is {orienting} bytes"
    1911:    assert size <= BUILD_SKILL_BUDGET, f"the build skill's files are {size} bytes"

### Call 183

Command:
    sed -n 1870,1915p tests/test_skills.py
Exit: 0
Output:
    # 552 R1, R2: the most bytes `orienting.md`, and the build skill's eight files together, may take.
    ORIENTING_BUDGET = 6_000
    BUILD_SKILL_BUDGET = 62_500


    def test_the_supervisor_s_prose_stays_under_its_budgets() -> None:
        """552 R1, R2: every supervisor session reads `orienting.md`, printed whole after each context
        summary, and the build skill with the side files its run needs, so neither regrows unseen. At
        the fork point `orienting.md` was 12,509 bytes and the build skill's eight files 96,029; the
        cut left 2,521 and 58,167."""
        orienting = (FACTORY / "prompts" / "orienting.md").stat().st_size
        assert orienting <= ORIENTING_BUDGET, f"orienting.md is {orienting} bytes"
        skill = BY_ID["sdlc-factory:build"]
        size = sum(p.stat().st_size for p in [skill, *_side_files(skill)])
        assert size <= BUILD_SKILL_BUDGET, f"the build skill's files are {size} bytes"


    # 552 R4, R6: the build skill's guards, each in the file that holds it, and the opening words of
    # the condition in `SKILL.md` that reads each side file. A cut that needs one of these changed asks

### Call 184

Command:
    sed -n 440,500p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
      time; the machine's load and gate queue. Landing now or waiting is the person's call.

    Say plainly that nothing is committed, and end with the next step: `/sdlc-factory:land <NNN>`, from
    the main checkout, an ESCALATE included; `/sdlc:ship <NNN>`, from the change's worktree, only for a
    change land refuses. Then go on with the other changes: this stops nothing.

    When the person asks what's ready, read it:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ready
    ```

    Show each change in its order, with its decision, its `cost`'s `usd` and the others it `overlaps`,
    and how to land them: `/sdlc-factory:land`, from the main checkout, takes them as one batch in this
    order; only one it refuses is shipped by hand, `cd <worktree> && claude`, then `/sdlc:ship NNN`.
    Never start either yourself.

    ## Out of scope

    - Committing, pushing, merging, shipping, or approving a change: `/sdlc-factory:land`, or

### Call 185

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/build/SKILL.md'
    s=open(p).read()
    reps=[('''- what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and the
      `cost` that `stage <NNN> test` printed, an API-equivalent figure, not a bill;
    - its `landing`, as facts: the others ready or nearly so, with the paths they share; the gate's
      time; the machine's load and gate queue. Landing now or waiting is the person's call.
    ''','''- what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and the
      `cost` that `stage <NNN> test` printed, an API-equivalent figure, not a bill;
    - its `landing`, facts alone: others ready or nearly, paths shared, gate time, load, gate queue.
      Whether to wait is the person's call.
    '''),('''and how to land them: `/sdlc-factory:land`, from the main checkout, takes them as one batch in this
    order; only one it refuses is shipped by hand, `cd <worktree> && claude`, then `/sdlc:ship NNN`.
    Never start either yourself.''','''and how to land them: `/sdlc-factory:land` takes them as one batch in this order, and only one it
    refuses is shipped by hand, as above. Never start either yourself.''')]
    for a,b in reps:
        assert a in s
        s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    print(len(s.encode()))
    EOF
    git diff --stat plugins/factory/skills/build/SKILL.md; git show HEAD:plugins/factory/skills/build/SKILL.md | wc -c
Exit: 0
Stages: 0 0
Output:
    31540
     plugins/factory/skills/build/SKILL.md | 9 +++++----
     1 file changed, 5 insertions(+), 4 deletions(-)
       31464

### Call 186

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/build/SKILL.md'
    s=open(p).read()
    old='''- what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and the
      `cost` that `stage <NNN> test` printed, an API-equivalent figure, not a bill;
    - its `landing`, facts alone: others ready or nearly, paths shared, gate time, load, gate queue.
      Whether to wait is the person's call.
    '''
    new='''- what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and
      what `stage <NNN> test` printed: its `cost`, API-equivalent, not a bill; its `landing` as facts
      (others ready or nearly, shared paths, gate time, load, queue), waiting the person's call.
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    print(len(s.encode()))
    EOF
Exit: 0
Output:
    31510

### Call 187

Command:
    python3 - <<'EOF'
    p='plugins/factory/skills/build/SKILL.md'
    s=open(p).read()
    old='''- what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and
      what `stage <NNN> test` printed: its `cost`, API-equivalent, not a bill; its `landing` as facts
      (others ready or nearly, shared paths, gate time, load, queue), waiting the person's call.
    '''
    new='''- what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and
      `stage <NNN> test`'s `cost`, API-equivalent, not a bill, and `landing`, as facts (others ready
      or nearly, shared paths, gate time, load, queue): waiting is the person's call.
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    print(len(s.encode()))
    EOF
Exit: 0
Output:
    31498

### Call 188

Command:
    uv run --quiet --script <path-to-clone>/scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Stages: 0 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 189

Command:
    python3 - <<'EOF' > /tmp/x614-checks.sh
    import re
    s=open('.sdlc/work/614-train-patches-faults-together/checks.md').read()
    blocks=re.findall(r"```sh\n(.*?)```", s, re.S)
    for i,b in enumerate(blocks):
        print(f"( {b.strip()} ) && echo check-{i}-ok || echo check-{i}-FAIL")
    EOF
    sh /tmp/x614-checks.sh
Exit: 0
Output:
    check-0-ok
    check-1-ok

### Call 190

Command:
    tail -5 /tmp/x614-train.log; grep -E "^FAILED|passed|failed" /tmp/x614-train.log | head -20
Exit: 0
Stages: 1 0
Output:
    ........................................................................ [ 15%]
    ...........................F.................................

### Call 191

Command:
    git grep -n "patch-arbitrate.*patch-mend\|patch-mend.*patch-end\|patch-build.*patch-end" -- docs README.md plugins/factory/README.md plugins/factory/skills AGENTS.md | head; git grep -n "\-\-patch\b.*\-\-eject\|--eject.*--stop.*--cancel\|train --begin.*--run" -- docs/REFERENCE.md plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:1752:lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),

### Call 192

Command:
    git grep -n "patch-end" -- docs README.md plugins/factory/README.md plugins/factory/skills AGENTS.md | head; git grep -n "\`--patch\`\|train --patch" -- plugins/factory/README.md docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/skills/land/steps.md:66:  `patch-end`, amending it in: `land <NNN> --patched`); the rest re-stack and are gated again.
    plugins/factory/README.md:331:  patches it on its stacked commit (`train --patch NNN`, then the round's steps), its gate and
    plugins/factory/README.md:336:  its own folder, or a path only it edits), the two are **paired rounds**: `train --patch` opens
    plugins/factory/README.md:1934:`--eject`, `--stop` and `--patch`, the last opening a train's own patch round; `train --run`, the
    plugins/factory/README.md:2039:train's run lock is refused to a second `--run`, `--begin`, `--eject`, `--stop` and `--patch`

### Call 193

Command:
    sed -n 1930,1938p plugins/factory/README.md; sed -n 2036,2042p plugins/factory/README.md; grep -n "def _train_command" -A40 plugins/factory/scripts/train.py | grep -n "run_lock\|running\|refus" | head
Exit: 0
Stages: 0 0 0
Output:
    signals and its question (`land-check`, whose `sdlc.py preflight` runs a host's `[cases] scope`, offline
    and free by the host's contract, inside `sdlc.py`, never `factory.py`), the train and its next step (`train`, with `--begin`, its
    `--eject`, `--stop` and `--patch`, the last opening a train's own patch round; `train --run`, the
    loop that takes each step, under the run lock, and `--cancel`; the marshal's rulings on it,
    `agent --task marshal`, the loop's step `marshal`), each change's landing (`land`,
    `land --patched`, `resolve --onto`, `land-verdicts`), a patch round (`patch`, `gate --patch`,
    `patch-verdicts`, and `agent`'s `patch`, `patch-fix`, `patch-review`, `patch-arbitrate` and
    after its mend is a `reask` stop, one fresh session of that role a round, the landing's counted
    apart, run only behind your yes (`--task reask` or `--task land-reask`, recorded there too), and
    after it `hand`, shipped by hand. The builder's sub-agents are `Agent(Explore, Plan)` alone. The
    train's run lock is refused to a second `--run`, `--begin`, `--eject`, `--stop` and `--patch`
    while held.
    `Sdlc-Landed: by=auto` is written as a key and value, never a bare word, which the trailers'
    parser drops. Every git call either script makes gets `git_env()`, `host_env()` with the call's
    18:591-    if (patch or aside) and factory.autopilot_running(main):
    19:592-        return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
    20:593-    if (run or not factory.loop_marker(TRAIN_RUN_ENV)) and train_running(main):
    22:595-            return factory.emit({"refusals": [RUN_UNDER_WAY]}, 1)
    23:596-        return factory.emit({"under_way": factory.read_train(main) is not None, "running": True})
    31:604-            return factory.emit({"refusals": ["no train is under way: run train --begin first"]}, 1)

### Call 194

Command:
    sed -n "$(grep -n '^def cmd_train' plugins/factory/scripts/train.py | cut -d: -f1),+70p" plugins/factory/scripts/train.py
Exit: 0
Output:
        patch: str | None = None,
        aside: str | None = None,
    ) -> int:
        trees = factory.worktrees(root)
        main = trees[0][0] if trees else root
        cfg, _ = factory.load_config(main)
        if cancel:
            return _train_cancel(main)
        if (patch or aside) and factory.autopilot_running(main):
            return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
        if (run or not factory.loop_marker(TRAIN_RUN_ENV)) and train_running(main):
            if begin or eject or stop or run or patch or aside:
                return factory.emit({"refusals": [RUN_UNDER_WAY]}, 1)
            return factory.emit({"under_way": factory.read_train(main) is not None, "running": True})
        if run:
            return _train_run(main)
        if begin:
            return _train_begin(main, cfg, begin, by, impacts)
        state = factory.read_train(main)
        if state is None:

### Call 195

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    reps=[('''`--eject`, `--stop` and `--patch`, the last opening a train's own patch round; `train --run`, the''',
    '''`--eject`, `--stop`, `--patch`, opening a train's own patch round, and `--aside`, setting a
    pair's upper round aside; `train --run`, the'''),
    ('''train's run lock is refused to a second `--run`, `--begin`, `--eject`, `--stop` and `--patch`
    while held.''','''train's run lock is refused to a second `--run`, `--begin`, `--eject`, `--stop`, `--patch` and
    `--aside` while held.''')]
    for a,b in reps:
        assert a in s, a
        s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "aside" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    3709:    is `<prefix> <words>`, a drop `<prefix> ~~<the block's text, marks aside>~~`; either then any
    3932:    spaces aside, any other word `other`, and None for none or an empty one."""
    4514:    `aside` with a vouched aside record (its `WHY:`, 614 R8), else `running`; None with none. An
    4521:        for record, state in (("stop", "stopped"), ("aside", "aside")):
    15866:    arg("--aside", metavar="NNN", help="set aside the paired round the reading names (614)"),
    15885:        args.aside,

### Call 196

Command:
    git grep -n "train --patch\|train --eject" -- plugins/factory/skills plugins/factory/scripts/factory.py scripts/sdlc.py | grep -v "^\S*:.*#" | head
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/factory.py:47:    uv run --script factory.py train --eject 009
    plugins/factory/scripts/factory.py:74:task, `train --eject` and `--stop`, and `land-verdicts --record` on a stop) each write the step
    plugins/factory/skills/land/resume.md:67:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --eject <NNN>
    plugins/factory/skills/land/resume.md:106:  `leave <NNN> out`, the `train --eject <NNN>` above; `stop the train`, the `train --stop` above,
    plugins/factory/skills/land/resume.md:116:  (its `left_proposed`), and `train --eject` refuses one.
    plugins/factory/skills/land/steps.md:65:  landing arbiter kept, is patched in place (`train --patch <NNN>`, then `patch-build` to
    plugins/factory/skills/land/steps.md:68:  proving two changes pairs their rounds: one `train --patch <NNN>` opens both, the upper's step
    plugins/factory/skills/land/steps.md:75:  train (`train --eject <NNN>`): its branch goes back to its pre-train commit (`git reset --keep`;

### Call 197

Command:
    for i in $(seq 120); do grep -qE "passed|failed" /tmp/x614-train.log && break; sleep 10; done; tail -c 300 /tmp/x614-train.log
Exit: 0
Output:
    change}'
    E         Use -v to get more diff

    tests/test_train.py:3131: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_loop_runs_only_its_named_commands - Asse...
    1 failed, 460 passed, 1 skipped in 878.26s (0:14:38)

### Call 198

Command:
    grep -B30 "tests/test_train.py:3131: AssertionError" /tmp/x614-train.log | head -45; sed -n 3095,3135p tests/test_train.py
Exit: 0
Output:
            assert step["step"] == "close" and step["train"] == {"k": k, "n": 2}, step
        review = _git(
            root,
            "show",
            f"{_closes(root)[trees[1].name]}:.sdlc/work/{trees[1].name}/reviews/land-1/behaviour.md",
        )
        assert review.startswith("VERDICT: PASS"), review


    @pytest.mark.portable
    def test_the_loop_runs_only_its_named_commands() -> None:
        """147 R3: `RUN_STEPS` names exactly the commands the loop may run; never `cases` or
        `--stop`, `--eject` only as the gate's step, and since 185 `accept` only as stacked and
        cleared (`_run_plan()`), the approver's `land-checks`, and `gate --land --build`."""
        commands = {" ".join(argv) for argvs in factory.train.RUN_STEPS.values() for argv in argvs}
        assert commands == {
            "land {change} --by {by}",
            "resolve {change} --onto {onto}",
            "agent {change} --task train-resolve",
            "resolve {change} --continue",

### Call 199

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "only_its_named_commands" -p no:cacheprovider 2>&1 | tail -1
Exit: 0
Stages: 1 0
Output:
    1 failed, 461 deselected in 4.56s

### Call 200

Command:
    grep -n '"land {change} --patched",' -A3 tests/test_train.py | cat -A | head -8
Exit: 0
Stages: 0 0 0
Output:
    3154:········"land·{change}·--patched",␊
    3155-········#·The·marshal's·ruling·(596·R18),·and·nothing·else·for·its·step.␊
    3156-········"agent·{change}·--task·marshal",␊
    3157-····},·commands␊

### Call 201

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "only_its_named_commands" -p no:cacheprovider 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 461 deselected in 0.61s

### Call 202

Command:
    sed -n "$(grep -n '^RUNNING_ROUND' plugins/factory/scripts/train.py | cut -d: -f1),+150p" plugins/factory/scripts/train.py
Exit: 0
Output:
        """Set aside change `folder`'s running paired upper round (614 R8), in its worktree `tree`:
        the vouched record `build/patch-<k>.aside.md` first (its `WHY:`, each `SHARED:` path, and the
        worktree's tree as it was, `ASIDE-TREE:`), then each path the round changed outside the change
        folder put back as its `BASE-TREE` holds it, each it added removed, and the undo said. The tree
        object stays unreferenced, as `worktree_tree()` leaves it. What it did, or None and why."""
        now = factory.patch_state(tree, folder)
        ask = factory.patch_asks(tree, folder).get(now["round"]) if now else None
        if not now or now["state"] != "running" or not ask or not ask["paired_below"]:
            return None, f"{folder.name} has no paired round running to set aside"
        k = now["round"]
        held, paths = factory.patch_round._patch_diff(tree, ask["base"])
        if held is None or paths is None:
            return None, "git couldn't read the round's diff"
        said = ", ".join(shared) if shared else "paths git couldn't compare"
        why = f"set aside: it shares {said} with {ask['paired_below']}'s round, so it runs again on it"
        text = "".join([f"ASIDE\nWHY: {why}\n", *(f"SHARED: {s}\n" for s in shared),
                        f"ASIDE-TREE: {held}\n"])  # fmt: skip
        record = factory.patch_path(folder, k, "aside")
        try:
            factory._vouch(tree, folder, record, text)

### Call 203

Command:
    sed -n "$(grep -n 'def _fault_proof' plugins/factory/scripts/train.py | cut -d: -f1),+40p" plugins/factory/scripts/train.py; grep -n "^PAIRED_FAULTS" plugins/factory/scripts/train.py
Exit: 0
Output:
            if len(line) < EVIDENCE_MIN:
                return {}, (f"EVIDENCE {line!r} is shorter than {EVIDENCE_MIN} characters: quote a "
                            "whole line")  # fmt: skip
            if line not in tail:
                where = _red_said(red) if red else "?"
                return {}, f"EVIDENCE {line!r} isn't a whole line of the red output of {where}"
            hits = [n for n in names if line in own[n] or _names_path(line, only[n])]
            if len(hits) == 2:
                return {}, (f"EVIDENCE {line!r} would prove both {names[0]} and {names[1]}, so it "
                            "proves neither: quote a line only one of them holds")  # fmt: skip
            if not hits:
                return {}, (f"EVIDENCE {line!r} is in no red gate of {names[0]}'s or {names[1]}'s "
                            "own and names no path only one of them edits")  # fmt: skip
            proofs.setdefault(hits[0], []).append(said)
        return {n: proofs[n] for n in names if n in proofs}, None


    def _order_live(state: dict, names: list[str]) -> None:
        """The live part of the train's order replaced by `names`, every other change where it was."""
    2438:PAIRED_FAULTS = 2

### Call 204

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "three_changes_falls_back" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E           AssertionError: {'call': 1, 'why': 'fault', 'change': '003-cc', 'failure': 'gate 003-cc/build/land-1.gate.md attempt 1', ...}
    E           assert 'acted' == 'fell back: F... lay a red on'
    E
    E             - fell back: FAULT names 3 changes, past the 2 one ruling may lay a red on

### Call 205

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "three_changes_falls_back or two_change_fault_proves" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: None
    E       assert ({'001-aa': ['... both broke']} == {}
    E
    E         Left contains 1 more item:

### Call 206

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "would_halt" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'patch', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-1805/test_a_pair_that_would_halt_ta0/host/.claude/worktrees/00
    E       assert '003-cc' is None
    E        +  where '003-cc' = <built-in method get of dict object at 0x10a57df00>('with')
    E        +    where <built-in method get of dict object at 0x10a57df00> = {'under_way': True, 'next': 'patch', 'change': '001-aa', 'worktree': '<tmp>/pytest-of-<user>/pytest-1805/test_a_

### Call 207

Command:
    sed -n "$(grep -n 'def _train_patch' plugins/factory/scripts/train.py | cut -d: -f1),+55p" plugins/factory/scripts/train.py
Exit: 0
Output:
            )
            if found is None:
                return factory.emit({"refusals": [f"{at.name}: {why}"]}, 1)
        said = []
        for where, at, asked in opens:
            found, why = factory.patch_round.open_train_round(where, at, state["began"], asked)
            if found is None:
                return factory.emit({"refusals": [f"{at.name}: {why}"], "opened": said}, 1)
            said.append(found)
        mine["patching"] = None
        write_train(main, state)
        return factory.emit({**said[0], "with": said[1]})


    def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:
        """As the train turns to change `name`, each committed live change after it records the step
        `wait` (`_record_land()`), naming the live change before it: `stack on` it while it isn't
        stacked, `close after` it once it is. A change mid-rebase, or whose record is a stop, is left
        as it is. For the board alone: the train never reads the record."""
        live = train_live(state)

### Call 208

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "each_round_on_its_own_stack" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
            """Return the relative path to another path identified by the passed
    E               ValueError: '<tmp>/pytest-of-<user>/pytest-1806/test_a_pair_builds_each_round_0/host/.claude/worktrees/003-cc/.sdlc/work/003-cc/build/patch-1.ask.md' is not in the subpat
    1 failed, 461 deselected in 4.40s

### Call 209

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "each_round_on_its_own_stack" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E           AssertionError: ('003-cc', '.sdlc/last-id
    E             bad-b.txt
    E             cc.txt')
    E           assert '.sdlc/last-i...b.txt\ncc.txt' == ''

### Call 210

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "pairs_run_plan_joins or loop_runs_a_pairs" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -8 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: [[(['gate', '001-aa', '--patch'], PosixPath('<tmp>/pytest-of-jafael...folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-1808/test_a_pairs_run_pl
    E       assert (None is None and 2 == 1)
    E        +  where 2 = len([[(['gate', '001-aa', '--patch'], PosixPath('<tmp>/pytest-of-jafael...folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-1808/test_a_pairs_run_
    E       AssertionError: together
    E       assert 1798344282.874911 < 1798344282.545388
    E        +  where 1798344282.874911 = max(<generator object test_the_loop_runs_a_pairs_steps_in_one_group.<locals>.<genexpr> at 0x1084cab50>)
    E        +  and   1798344282.545388 = min(<generator object test_the_loop_runs_a_pairs_steps_in_one_group.<locals>.<genexpr> at 0x1084ca5a0>)
    2 failed, 460 deselected in 27.86s

### Call 211

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_patch_round.py -k "paired_below_is_gated" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'check', 'why': None, ...}
    E       assert ('check', True) == ('check', False)
    E
    E         At index 1 diff: True != False

### Call 212

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "faults_are_patched_together" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-400
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed, 461 deselected in 8.66s

### Call 213

Command:
    grep -n "patch_review\|patch_arbitrate" tests/train_driver.py | head; grep -n "patch_review=" tests/test_train.py | head -3
Exit: 0
Stages: 0 0
Output:
    74:    patch_review=None,
    75:    patch_arbitrate=None,
    92:    returns None), `patch_review(folder, k, role)` for a reviewer at `patch-check` (PASS by
    93:    default), each reply recorded with the build it read, and `patch_arbitrate(folder, k,
    218:            _patch_step(factory, root, capsys, out, builder, patch_review, patch_arbitrate)
    222:                _patch_step(factory, root, capsys, both, builder, patch_review, patch_arbitrate)
    279:        reviews = factory.patch_round.patch_reviews(folder, k, found["review"]["roles"])
    304:                reviews = factory.patch_round.patch_reviews(folder, k, found["review"]["roles"])
    7359:        patch_review=_asking_again, patch_arbitrate=_keeping_all, **ending,
    7992:        patch_review=_asking_more, patch_arbitrate=_keeping_all, marshal=marshal, **more,

### Call 214

Command:
    grep -n "^def _asking_again\|^def _asking_more" -A8 tests/test_train.py; sed -n 255,300p tests/train_driver.py
Exit: 0
Output:
                arbitrate(folder, k, reviews)
            else:
                asked_ = [f"{role}: {c}" for role, r in reviews.items() for c in r["changes"]
                          if r["verdict"] == "CHANGES"]  # fmt: skip
                lines = [f"- DROPPED: {c}" for c in asked_]
                (factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED).write_text(
                    "\n".join(lines) + "\n", encoding="utf-8"
                )
            # As `cmd_agent` records the arbiter's reply, for the build it weighed (581 R8).
            verified = factory.patch_path(folder, k, "reviews") / factory.run_records.VERIFIED
            read = factory.patch_round.review_build(tree, folder)
            assert factory.patch_round.record_review_build(tree, folder, verified, read) is None
        elif nxt == "patch-mend":
            for role in out["roles"]:
                where = factory.patch_path(folder, k, "reviews")
                reply = {"builder": report, "arbiter": where / factory.run_records.VERIFIED}.get(
                    role, where / f"{role}.md"
                )
                if role == "arbiter":
                    # Its answers again (614 R12): every change asked dropped.

### Call 215

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    """614 R5, R7: the two rounds take their steps side by side, the upper's under `with`; neither
        is amended until both are done, then the lower's `patch-end`, then the upper's, with no gate
        between; the changes above restack and the tip is gated once, green, and the batch lands."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]
        readings = _paired_at(root, capsys)
        readings += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling())
        steps = [(r["next"], r.get("change")) for r in readings]
        builds = [r for r in readings if r["next"] == "patch-build"]
        assert len(builds) == 1 and builds[0]["with"]["change"] == names[2], builds
        ends = [i for i, s in enumerate(steps) if s[0] == "patch-end"]
        assert [steps[i][1] for i in ends] == [names[0], names[2]], steps
        assert ends[1] == ends[0] + 1, "no gate between the two amends"
        first = steps.index(("patch-build", names[0]))
        assert not [s for s in steps[first : ends[0]] if s[0] == "patch-end"], "none amended early"
    '''
    new='''    """614 R5, R7: the two rounds take their steps side by side, the upper's under `with`; neither
        is amended until both are done (the lower, done, waits for the upper's arbiter), then the
        lower's `patch-end`, then the upper's, with no gate between; the changes above restack and the
        tip is gated once, green, and the batch lands."""
        root, trees = _two_faults(tmp_path)
        names = [t.name for t in trees]

        def review(folder: Path, k: int, role: str) -> None:
            asks = folder.name == names[2]
            text = verdict(factory, role, "CHANGES", ("cc.txt:1: say why",)) if asks else None
            reply = factory.patch_path(folder, k, "reviews") / f"{role}.md"
            reply.write_text(text or verdict(factory, role), encoding="utf-8")

        readings = _paired_at(root, capsys)
        readings += drive_train(factory, root, capsys, builder=_own_fix, marshal=_ruling(),
                                patch_review=review)  # fmt: skip
        steps = [(r["next"], r.get("change")) for r in readings]
        builds = [r for r in readings if r["next"] == "patch-build"]
        assert len(builds) == 1 and builds[0]["with"]["change"] == names[2], builds
        ends = [i for i, s in enumerate(steps) if s[0] == "patch-end"]
        assert [steps[i][1] for i in ends] == [names[0], names[2]], steps
        assert ends[1] == ends[0] + 1, "no gate between the two amends"
        assert steps.index(("patch-arbitrate", names[2])) < ends[0], ("none amended early", steps)
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "faults_are_patched_together" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-400
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: no gate between the two amends
    E       assert 14 == (12 + 1)
    1 failed, 461 deselected in 8.92s

### Call 216

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "faults_are_patched_together" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-600
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed, 461 deselected in 9.41s

### Call 217

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "sharing_a_path" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       StopIteration
    1 failed, 461 deselected in 5.86s

### Call 218

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''    at = next(i for i, r in enumerate(readings) if r["next"] == "patch-aside")
        aside = readings[at]
        assert (aside["change"], aside["shared"]) == (names[2], ["bad-a.txt"]), aside'''
    new='''    asides = [i for i, r in enumerate(readings) if r["next"] == "patch-aside"]
        assert asides, [(r["next"], r.get("change")) for r in readings]
        at = asides[0]
        aside = readings[at]
        assert (aside["change"], aside["shared"]) == (names[2], ["bad-a.txt"]), aside'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "sharing_a_path" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -3 | cut -c1-200
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: [('marshal', '001-aa'), ('commit', '001-aa'), ('commit', '002-bb'), ('commit', '003-cc'), ('stack', '002-bb'), ('stack', '003-cc'), ...]
    E       assert []
    1 failed, 461 deselected in 10.24s

### Call 219

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "red_tip_after_a_pair or whole_line_of_its_length" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -6 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert (None == '002-bb')
    E        +  where None = <function test_fault_evidence_is_a_whole_line_of_its_length.<locals>.rerun at 0x10c236a20>('FAIL tests/test_bad.py::test_it - assert 1 == 2')
    E       AssertionError: assert ('marshal', '003-cc') == ('gate', '003-cc')
    E
    E         At index 0 diff: 'marshal' != 'gate'
    E         Use -v to get more diff

### Call 220

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "whole_line_of_its_length" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -3 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: assert ('002-bb' is None)
    E        +  where '002-bb' = <function test_fault_evidence_is_a_whole_line_of_its_length.<locals>.rerun at 0x10a0f68e0>('FAIL')
    1 failed, 461 deselected in 0.38s

### Call 221

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "restack_conflict_after_a_pair" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -3 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: the rounds shared no path
    E       assert ('patch-aside', '003-cc') not in [('marshal', '001-aa'), ('commit', '001-aa'), ('commit', '002-bb'), ('commit', '003-cc'), ('stack', '002-bb'), ('stack', '003-cc'), ...]
    1 failed, 461 deselected in 17.36s

### Call 222

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "every_way_out" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-300
Exit: 0
Stages: 1 0 0 0
Output:
    E           ValueError: ('patch-end', '003-cc') is not in list
    1 failed, 3 passed, 458 deselected in 45.51s

### Call 223

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    old='''        steps = [(r["next"], r.get("change")) for r in after]
            upper_end = steps.index(("patch-end", names[2]))'''
    new='''        steps = [(r["next"], r.get("change")) for r in after]
            assert ("patch-end", names[2]) in steps, ("the done round is amended first", steps)
            upper_end = steps.index(("patch-end", names[2]))'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_train.py -k "every_way_out and stop and not --stop" -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -3 | cut -c1-200
Exit: 0
Stages: 1 0 0 0
Output:
    E           AssertionError: ('the done round is amended first', [('patch-check', '001-aa'), ('patch-fix', '001-aa'), ('patch-check', '001-aa'), ('patch-fix', '001-aa'), ('patch-check', '001-aa'), ('pa
    E           assert ('patch-end', '003-cc') in [('patch-check', '001-aa'), ('patch-fix', '001-aa'), ('patch-check', '001-aa'), ('patch-fix', '001-aa'), ('patch-check', '001-aa'), ('patch-end', '001-aa'
    1 failed, 461 deselected in 14.11s

### Call 224

Command:
    git diff -- plugins scripts | grep -nE "^\+.*(False and|& set\(\)|found\[0\] \| found|len\(hits\) == 3|PAIRED_FAULTS = 3|>= 0\}|None if k in|HEAD~1\^\{tree\}|is None and False|mine \+ theirs)" ; echo "no breaks left: $?"
Exit: 0
Output:
    no breaks left: 1

### Call 225

Command:
    timeout 1200 uv run --quiet --group dev pytest -q tests/test_train.py -k "pair or two_change or three_changes or proven_pair or faults_are_patched or sharing_a_path or red_tip_after or restack_conflict_after or every_way_out or whole_line_of_its_length or only_its_named_commands" -p no:cacheprovider 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ....................                                                     [100%]
    20 passed, 442 deselected in 133.74s (0:02:13)

### Call 226

Command:
    timeout 1800 uv run --quiet --group dev pytest -q tests/test_patch_round.py tests/test_patch_lifecycle.py tests/test_run_records.py tests/test_modules.py tests/test_lifecycles.py tests/test_skills.py tests/test_feature_map.py -p no:cacheprovider 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_patch_lifecycle.py::test_every_reader_says_what_its_cell_does[aside]
    1 failed, 992 passed in 131.93s (0:02:11)

### Call 227

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_patch_lifecycle.py -k "reader_says_what_its_cell_does" -p no:cacheprovider 2>&1 | grep -E "^E  " | head -10 | cut -c1-400
Exit: 0
Stages: 1 0 0 0
Output:
    E       KeyError: 'order'

### Call 228

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_patch_lifecycle.py -k "reader_says_what_its_cell_does and aside" -p no:cacheprovider 2>&1 | grep -B25 "KeyError: 'order'" | grep -E "^tests|^plugins|^scripts|\.py:[0-9]+" | head; grep -n "_round_step\|def _state\|\"order\"\|'order'" tests/test_patch_lifecycle.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_patch_lifecycle.py:340:
    tests/lifecycles.py:139: in wrong_cells
    tests/test_patch_lifecycle.py:341: in <lambda>
    tests/test_patch_lifecycle.py:205: in _round_step
    plugins/factory/scripts/train.py:1191: in _round_step
    61:def _state(root: Path, folder: Path) -> str | None:
    202:def _round_step(root: Path, folder: Path, run) -> str | None:
    205:    out = factory.train._round_step(root, folder, state, factory.load_config(root)[0])
    213:        "began": BEGAN, "order": [NAME], "changes": {NAME: {"worktree": str(root)}},
    297:    "train._round_step": (_round_step, {

### Call 229

Command:
    sed -n 196,225p tests/test_patch_lifecycle.py; sed -n 295,310p tests/test_patch_lifecycle.py
Exit: 0
Output:
        return copy, copy / folder.relative_to(root)


    def _stop_train(root: Path, folder: Path, run) -> str | None:
        }),
        # A landing train's own round (581), its ask made the train's.
        "train._round_step": (_round_step, {
            None: None, "running": "patch-build", "done": "patch-end", "stopped": "eject",
            "aside": None,  # not yet stacked on the lower round amended in (614 R8)
        }),
        "patch_round.stop_train_round": (_stop_train, {
            None: None, "running": "stopped", "done": "done", "stopped": "stopped",
            "aside": "aside",
        }),
        # A paired upper round set aside (614 R8): only a running one.
        "train._set_aside": (_set_aside, {
            None: None, "running": "aside", "done": None, "stopped": None, "aside": None,
        }),
        "patch_round.review_build": (_review_build, {
            None: None, "running": 1, "done": None, "stopped": None, "aside": None,

### Call 230

Command:
    grep -n "def member_state" -A15 scripts/run_records.py
Exit: 0
Output:
    1620:def member_state(train: dict | None, name: str) -> str | None:
    1621-    """Change `name`'s state in `train`, as `read_train()` gives it, one of `MEMBER_LIFECYCLE`'s:
    1622-    None with no train, or one that doesn't name it. `proposed` is one whose pull request is open
    1623-    and not yet finished (555 R18): a `proposed` record and no `landed`."""
    1624-    mine = (train or {}).get("changes", {}).get(name)
    1625-    if mine is None:
    1626-        return None
    1627-    if mine.get("landed"):
    1628-        return "landed"
    1629-    return "ejected" if mine.get("ejected") else "proposed" if mine.get("proposed") else "live"
    1630-
    1631-
    1632-# A change's stage (523), its intent's `stage:` line, which is the state: no function gives it. The
    1633-# states are in the order a change goes through them, `spike` aside, which is entered from any open
    1634-# stage and left to any (nothing records which it came from, so the table can't say `back`). `by
    1635-# hand` is a person's, or a skill's, edit of the line. A hand-built change ships from whatever

### Call 231

Command:
    python3 - <<'EOF'
    p='tests/test_patch_lifecycle.py'
    s=open(p).read()
    old='''    state = {"began": BEGAN, "changes": {NAME: {}}, "gates": []}
        out = factory.train._round_step('''
    new='''    state = {"began": BEGAN, "order": [NAME], "changes": {NAME: {}}, "gates": []}
        out = factory.train._round_step('''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_patch_lifecycle.py -p no:cacheprovider 2>&1 | tail -1
Exit: 0
Stages: 1 0
Output:
    1 failed, 13 passed in 14.64s

### Call 232

Command:
    timeout 600 uv run --quiet --group dev pytest -q tests/test_patch_lifecycle.py -p no:cacheprovider 2>&1 | grep -E "^E  |^FAILED" | head -6 | cut -c1-400
Exit: 0
Stages: 1 0 0 0
Output:
    E       KeyError: 'base_tip'
    FAILED tests/test_patch_lifecycle.py::test_every_reader_says_what_its_cell_does[aside]

### Call 233

Command:
    python3 - <<'EOF'
    p='tests/test_patch_lifecycle.py'
    s=open(p).read()
    old='''    state = {"began": BEGAN, "order": [NAME], "changes": {NAME: {}}, "gates": []}'''
    new='''    state = {"began": BEGAN, "order": [NAME], "base_tip": None, "changes": {NAME: {}}, "gates": []}'''
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 600 uv run --quiet --group dev pytest -q tests/test_patch_lifecycle.py -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-300
Exit: 0
Stages: 0 0 0 0
Output:
    14 passed in 8.92s

### Call 234

Command:
    timeout 1200 uv run --quiet --group dev pytest -q tests/test_autopilot.py tests/test_factory_loop.py -k "landing or handback or nearly" -p no:cacheprovider 2>&1 | tail -1; uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    9 passed, 427 deselected in 1.97s
    All checks passed!
    519 files already formatted

### Call 235

Command:
    ls .sdlc/work/614-train-patches-faults-together/; cat .sdlc/work/614-train-patches-faults-together/notes.md 2>/dev/null | head -20
Exit: 0
Stages: 1 0
Output:
    checks.md
    decisions.md
    intent.md
    plan.md
    runs
    spec.md

### Call 236

Command:
    head -30 .sdlc/work/614-train-patches-faults-together/plan.md; git log --oneline -1 -- .sdlc/work/614-train-patches-faults-together/plan.md; git status --short .sdlc/work/614-train-patches-faults-together/
Exit: 0
Output:
    > this — the value is that Claude read the codebase first. Copy the approved plan
    > from ~/.claude/plans/ and trim it to the sections below.

    ## Files to change

    <Path + one line on what happens to it. New files marked `(new)`. List tests and docs as their own
    lines — they are separate edits from the code, and the ones that get forgotten.>

    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    ?? .sdlc/work/614-train-patches-faults-together/

### Call 237

Command:
    git grep -n "train --aside" -- docs plugins/factory/README.md plugins/factory/skills AGENTS.md
Exit: 0
Output:
    docs/PROCESS.md:179:round is `aside` with an aside record, written by `train --aside` when it changed a path the lower
    docs/PROCESS.md:195:    running --> aside: train --aside
    plugins/factory/README.md:341:  changed a path the lower's changed too is set aside (`train --aside`, its code put back) and
    plugins/factory/skills/land/steps.md:70:  and the tip is gated once. `patch-aside` (`train --aside <NNN>`) sets aside an upper round that

### Call 238

Command:
    git grep -n "PAIRED-BELOW\|patch-<k>.aside.md\|GATE: tip" -- docs plugins/factory/README.md
Exit: 0
Output:
    docs/REFERENCE.md:1869:`PAIRED-BELOW:`), the tip gated once after both; an upper round sharing a path with the lower's is
    docs/REFERENCE.md:1870:set aside (`build/patch-<k>.aside.md`) and runs again. A put-back keeps the rounds' code. Autopilot's train ejects a
    plugins/factory/README.md:1052:| `done` | nothing: `patch-verdicts --record` wrote its done record and snapshot (a train's round, its arbiter's kept lines and `DONE-TREE:` too, and a pair's upper round `GATE: tip`, never gated but at the ti
    plugins/factory/README.md:1482:                                PAIRED-ABOVE: or PAIRED-BELOW: <the change beside it>
    plugins/factory/README.md:1488:                                round's hashes, and GATE: tip for a pair's upper round; or
    plugins/factory/README.md:1490:  build/patch-<k>.aside.md      a pair's upper round set aside, vouched: ASIDE, WHY:, SHARED:

### Call 239

Command:
    git grep -n "\-\-patch\` and\|and \`--aside\`\|\`--aside\`" -- plugins/factory/README.md
Exit: 0
Output:
    plugins/factory/README.md:1047:| `check` | a train's round alone: `gate --patch` and each of its reviewers by kind (`agent --task patch-review`), started together, each reply counted for the build its session read and only as `agent` wrote
    plugins/factory/README.md:1934:`--eject`, `--stop`, `--patch`, opening a train's own patch round, and `--aside`, setting a
    plugins/factory/README.md:2040:train's run lock is refused to a second `--run`, `--begin`, `--eject`, `--stop`, `--patch` and
    plugins/factory/README.md:2041:`--aside` while held.

### Call 240

Command:
    git grep -n "FAULT <change>, <change>" -- plugins/factory/agents plugins/factory/prompts
Exit: 0
Output:
    plugins/factory/agents/marshal.md:66:- `RULING: FAULT <change>, <change>`, the same, when the red holds two independent faults: each
    plugins/factory/prompts/marshal.md:14:The train calls you (`${why}`) on ${change}, for the failure ${failure} (call ${call}): `round`, before it opens another patch round on the change; `loop`, as the same change's patch has broken the same

### Call 241

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 614
Exit: 1
Output:
            cfg, _ = factory.load_config(root)
            v = patch_verdicts(root, folder, cfg)
            step = factory.PATCH_TASK_STEP[task]
            # A train round's reviewer runs beside its gate while its reply for the build is missing,
            # whatever the gate has said by the time it starts (581 R6).
            beside = task == "patch-review" and v["train"] and v["next"] in ("check", "fix")
            if (v["next"] != step and not beside) or v["recorded"]:
                return f"patch-verdicts says {v['next']!r}, not {step!r}"
            if task == "patch-review" and role not in v["missing"]:
                return f"patch-verdicts names no review by {role}: {', '.join(v['missing'])}"
            if task == "patch-mend" and role not in v["mend"]:
                return f"patch-verdicts names no mend for {role}: {', '.join(v['mend'])}"
            k = v["round"]
            ask = factory.patch_asks(root, folder)[k]
            rel = folder.relative_to(root).as_posix()
            head = factory.prompt_part("common", "head", rel=rel, root=root) + " "
            report = factory.patch_path(folder, k, "report")
            where = factory.patch_path(folder, k, "reviews")
            if task == "patch":
                ledger = {d["id"]: d for d in f

### Call 242

Command:
    grep -rln "def test_no_reader_of_either_state_is_left_out" tests/; timeout 900 uv run --quiet --group dev pytest -q tests/test_prompts.py -p no:cacheprovider 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    tests/test_train_lifecycle.py
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[marshal-fault]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[patch]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[patch-train]
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - KeyError: ...
    4 failed, 108 passed in 1.67s

### Call 243

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_prompts.py -k "patch and recorded_copy" -p no:cacheprovider 2>&1 | grep -E "^E  " | head -10 | cut -c1-300; sed -n 1,40p tests/test_prompts.py | head -40
Exit: 0
Stages: 0 0
Output:
    import shlex
    import shutil
    from collections.abc import Callable
    from pathlib import Path

    import pytest

    ROOT = Path(__file__).resolve().parents[1]
    UNDER_TEST = os.environ.get("SDLC_FACTORY_UNDER_TEST")
    SCRIPT = Path(UNDER_TEST) if UNDER_TEST else ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    RECORDED = Path(__file__).resolve().parent / "prompts"
    PROMPTS = ROOT / "plugins" / "factory" / "prompts"
    NAME = "008-reopen-drafts"
    # The tests of the files themselves: the script before the move has none to test.
    needs_files = pytest.mark.skipif(bool(UNDER_TEST), reason="a script under test has no prompt files")


    def _load(name: str, path: Path):
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)

### Call 244

Command:
    grep -n "paired\|patch_asks\|\"kept\": \[\]\|\"directions\"" tests/test_prompts.py | head -20
Exit: 0
Stages: 0 0
Output:
    200:    rounds = [{"round": 1, "reviews": REVIEWS, "verified": KEPT if kept else {"kept": []}}]
    209:    rounds = [{"round": 1, "reviews": REVIEWS, "verified": {"kept": []}}]
    494:    "directions": ["R1"], "base": "b" * 40, "untracked": [],
    500:    **PATCH_ASK, "answers": [], "kept": [], "directions": [], "opened": "2026-12-26T01:00:00Z",
    504:    **PATCH_ASK, "answers": [], "directions": [], "opened": "2026-12-26T01:00:00Z",
    519:    c.mp.setattr(factory, "patch_asks", lambda root, folder: {1: ask})

### Call 245

Command:
    sed -n 490,530p tests/test_prompts.py; grep -n "def read_patch_ask" -A40 plugins/factory/scripts/factory.py | grep -n "paired\|return" | head
Exit: 0
Stages: 0 0 0
Output:
                   "missing": ["code"], "mend": [role], "review": None,
                   "recorded": False, "train": False, **said}  # fmt: skip
        c.mp.setattr(factory.patch_round, "patch_verdicts", lambda root, folder, cfg: reading)
        c.mp.setattr(factory, "patch_asks", lambda root, folder: {1: ask})
        c.mp.setattr(
            factory.patch_round, "_patch_diff", lambda root, base: ("c" * 40, ["src/a.py", "src/b.py"])
        )
        c.ledger = [{**LEDGER[0], "text": "Page at 50?", "answer": "100", "decided": True,
                     "open": False}]  # fmt: skip
        c.write("decisions.md", "# Decisions\n\n- [x] R1 (person, patch): name the flag keep_drafts\n")
        return c.task({"round": None}, task, role)


    def _patch_arbitrate(c: Case) -> str:
        """581 R8: a train round's arbiter, told the round's diff and each change a reviewer asked."""
    3:4454-    cause, gate, terms, paired_above, paired_below}`, `kept` each `{round, role, change}`; a round
    12:4463-        return None
    15:4466-                 "paired_above": None, "paired_below": None}  # fmt: skip
    18:4469-            out[f"paired_{m.group(1).lower()}"] = m.group(2)
    40:4491-                return None

### Call 246

Command:
    sed -n 670,700p tests/test_prompts.py; grep -n "def test_every_prompt_part_is_rendered" -A30 tests/test_prompts.py; ls tests/prompts | grep -i "patch\|marshal"
Exit: 0
Stages: 0 0
Output:
    837-        assert not isinstance(factory._prompt_file(name), str), name
    838-
    839-
    840-def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:
    841-    """A copy of the prompts folder with `old` in `name`'s file replaced by `new`, read in place
    842-    of the plugin's own."""
    843-    copy = tmp_path / "prompts"
    844-    shutil.copytree(PROMPTS, copy)
    845-    path = copy / f"{name}.md"
    846-    text = path.read_text(encoding="utf-8")
    marshal-fault.txt
    marshal-plan.txt
    patch-arbitrate.txt
    patch-fix.txt
    patch-mend-builder.txt
    patch-mend-verdict.txt
    patch-review-train.txt
    patch-review.txt
    patch-train.txt
    patch.txt

### Call 247

Command:
    grep -n "read_train\|_red_record\|paired_evidence" tests/test_prompts.py | head
Exit: 0
Stages: 0 0
Output:
    104:        mp.setattr(factory, "read_train", lambda root: None)
    460:    c.mp.setattr(factory, "read_train", lambda root: state)

### Call 248

Command:
    python3 - <<'EOF'
    p='tests/test_prompts.py'
    s=open(p).read()
    old='''    "opened": None, "cause": None, "gate": None, "terms": {},
    }  # fmt: skip
    '''
    new='''    "opened": None, "cause": None, "gate": None, "terms": {},
        "paired_above": None, "paired_below": None,
    }  # fmt: skip
    '''
    assert old in s
    s=s.replace(old,new,1)
    old='''TRAIN_KEPT_ASK = {
        **PATCH_ASK, "answers": [], "directions": [], "opened": "2026-12-26T01:00:00Z",
        "cause": "review",
    }  # fmt: skip
    '''
    new='''TRAIN_KEPT_ASK = {
        **PATCH_ASK, "answers": [], "directions": [], "opened": "2026-12-26T01:00:00Z",
        "cause": "review",
    }  # fmt: skip
    # 614 R6: the upper round of a pair, for the same red, beside the lower change's own round.
    TRAIN_PAIRED_ASK = {**TRAIN_GATE_ASK, "paired_below": "007-keep-tabs"}
    '''
    assert old in s
    s=s.replace(old,new,1)
    old='''def _patch_arbitrate(c: Case) -> str:'''
    new='''def _patch_paired(c: Case) -> str:
        """614 R6: a pair's upper round, told which lines of the red the lower change's own round
        fixes, from the `FAULT` that proved both, and that its gate is the tip's."""
        c.write("build/land-1.gate.md", "GATE: FAIL\\n")
        call = {"outcome": "acted", "kind": "FAULT", "faults": ["007-keep-tabs", NAME],
                "proofs": {"007-keep-tabs": ["FAIL tests/test_tabs.py::test_keep - assert 1 == 2"]}}
        c.mp.setattr(factory, "read_train", lambda root: {"marshal": {"calls": [call]}})
        return _patch(c, "patch", "builder", ask=TRAIN_PAIRED_ASK, train=True)


    def _patch_arbitrate(c: Case) -> str:'''
    assert old in s
    s=s.replace(old,new,1)
    old='''    "patch-train": lambda c: _patch(c, "patch", "builder", ask=TRAIN_GATE_ASK, train=True),
    '''
    new='''    "patch-train": lambda c: _patch(c, "patch", "builder", ask=TRAIN_GATE_ASK, train=True),
        "patch-paired": _patch_paired,
    '''
    assert old in s
    s=s.replace(old,new,1)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --quiet --group dev ruff format tests/test_prompts.py && SDLC_RECORD_PROMPTS=1 timeout 900 uv run --quiet --group dev pytest -q tests/test_prompts.py -p no:cacheprovider 2>&1 | tail -1; git status --short tests/prompts/
Exit: 0
Output:
    1 file reformatted
    90 failed, 23 passed in 2.08s
     M tests/prompts/marshal-fault.txt
    ?? tests/prompts/patch-paired.txt

### Call 249

Command:
    git diff --word-diff tests/prompts/marshal-fault.txt | grep -E "\{\+|\[-" | cut -c1-600; echo ====; cat tests/prompts/patch-paired.txt | cut -c1-1200
Exit: 0
Output:
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. The train calls you (`fault`) on 008-reopen-drafts, for the failure gate 008-reopen-drafts/build/land-1.gate.md attempt 2 (call 2): `round`, before it opens another patch round
    ====
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. A landing train holding this change found something in it, and the person's yes to the landing covers patch round 1, which the train opened on the change as it is stacked: fix w
    FAIL tests/test_tabs.py::test_keep - assert 1 == 2
    This round is gated at the tip of the train, once both rounds are amended in, never by a round gate of its own. A fix that needs a requirement changed, another impact, or a call only the person can make is not yours to build here: write it

    A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.

### Call 250

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_prompts.py -p no:cacheprovider 2>&1 | tail -1; timeout 900 uv run --quiet --group dev pytest -q tests/test_train_lifecycle.py -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -8 | cut -c1-500
Exit: 0
Stages: 1 0 0 0
Output:
    113 passed in 1.16s
    E       AssertionError: ['train._fault_proof reads the state: list it', 'train._paired_above reads the state: list it', 'train._round_step reads the state: list it', 'train._train_aside reads the state: list it', 'train.pair_open reads the
    E       assert not ['train._fault_proof reads the state: list it', 'train._paired_above reads the state: list it', 'train._round_step reads the state: list it', 'train._train_aside reads the state: list it', 'train.pair_open reads the state
    1 failed, 42 passed in 23.74s

### Call 251

Command:
    grep -n "def test_no_reader_of_either_state_is_left_out" -B5 -A30 tests/test_train_lifecycle.py; grep -n "^READERS\|^MEMBER_READERS\|^TRAIN_READERS\|\"train\.[a-z_]*\": " tests/test_train_lifecycle.py | head -60
Exit: 0
Stages: 0 0
Output:
    827:    "train._join_refusal": "whether a change the marshal adds is in the train already, in any "
    829:    "train.addition_refusal": "whether an addition's dependencies are in the train and not "
    831:    "train._train_build": "whether the live changes' tip is built",
    832:    "train._reusable_build": "the earlier build the live changes' tip may stand on",
    833:    "train.reusable_gate": "the round gate the tip may stand on, no live change calling a build",
    834:    "train._read_gates": "copies the live changes' gate records into the train",
    835:    "train._read_builds": "copies the live changes' build records into the train",
    836:    "train.train_onto": "the live change before one, which it stacks on",
    837:    "train._train_waits": "records what each live change after this one waits on",
    838:    "train.train_record": "a change's place and what it stacked on, for its commit",
    839:    "train._run_end": "the loop's exit JSON: who landed, who is live, who was ejected",
    840:    "train._act": "acts on the marshal's checked ruling over the live changes (596)",
    841:    "train._order_live": "puts the marshal's order in the live changes' places",
    842:    "train._change_said": "a live change's line in the marshal's prompt",
    843:    "train._reds_said": "the live changes' earlier reds, for the marshal's fault call",
    844:    "train._marshal_due": "whether two or more live changes let the marshal be called",
    845:    "train.marshal_check": "whether a ruling names a live change, before it is acted on",
    846:    "train.order_refusal": "whether an order names exactly the live changes, in their order",
    847:    "train._fault_refusal": "whether a fault's evidence names a path only that live change edits",
    848:    "train.marshal_prompt": "the train's order and its live changes, for the marshal's prompt",

### Call 252

Command:
    sed -n 790,880p tests/test_train_lifecycle.py
Exit: 0
Output:
    def _reads(module: str, fn: ast.AST) -> bool:
        """Whether a function reads the train's state or a change's in it: it is one of the readers
        `ASKED` names or calls one, takes a card's `loop_idle`, or, in `train.py`, a change's `landed`
        or `ejected`."""
        keys = lifecycles.keys_read(fn)
        own = module == "train" and keys & {"landed", "ejected"}
        return bool({fn.name, *lifecycles.called(fn)} & ASKED or "loop_idle" in keys or own)


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("table", "readers"),
        [(TRAIN, TRAIN_READERS), (MEMBER, MEMBER_READERS)],
        ids=["train", "member"],
    )
    def test_every_reader_has_a_cell_for_every_state(table, readers) -> None:
        """R9: a state declared and left out of a reader is named."""
        gone = lifecycles.missing_cells(table, readers)
        assert not gone, "no cell for " + ", ".join(gone)

### Call 253

Command:
    timeout 900 uv run --quiet --group dev pytest -q tests/test_train_lifecycle.py -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -4 | cut -c1-300; uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    43 passed in 23.39s
    All checks passed!
    521 files already formatted

### Call 254

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 614 2>&1 | grep -E "^FAILED|passed|failed|^SDLC-|^ERROR|All checks|already formatted|validat" | head -40
Exit: 0
Stages: 1 0 0
Output:
    SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 0.5 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there
    SDLC-REMOTE-CHECK: 529.0
    FAILED tests/test_git_reads.py::test_every_command_function_opens_the_memo - AssertionError: a command function that opens no memo: ['factory.cmd_stage']
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: factory.landing_facts reads the state: list it
    2 failed, 3317 passed, 87 skipped in 522.77s (0:08:42)
    FAILED tests/test_land.py::test_the_boundary_set_is_named - AssertionError: {'test_train.py::test_the_loop_runs_a_pairs_steps_in_one_group'}
    FAILED tests/test_land.py::test_a_person_step_is_never_an_acceptance_check - AssertionError: assert {'accept', 'a...'commit', ...} == {'accept', 'a...'commit', ...}
    2 failed, 2151 passed, 26 skipped in 425.31s (0:07:05)
    FAILED tests/test_git_reads.py::test_every_command_function_opens_the_memo - AssertionError: a command function that opens no memo: ['factory.cmd_stage']
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out - AssertionError: factory.landing_facts reads the state: list it
    FAILED tests/test_land.py::test_the_boundary_set_is_named - AssertionError: {'test_train.py::test_the_loop_runs_a_pairs_steps_in_one_group'}
    FAILED tests/test_land.py::test_a_person_step_is_never_an_acceptance_check - AssertionError: assert {'accept', 'a...'commit', ...} == {'accept', 'a...'commit', ...}

### Call 255

Command:
    grep -n "def test_every_command_function_opens_the_memo" -B3 -A30 tests/test_git_reads.py
Exit: 0
Output:
    528-@pytest.mark.portable
    529-def test_a_command_called_directly_asks_each_read_once(tmp_path, capsys, monkeypatch) -> None:
    530-    """388 R2: `cmd_verdicts()` called directly, with no `main()`, from the main checkout on a
    531-    change in its worktree (the checkout `change_root()` finds for it, as `main()` passes),
    532-    asks git each `keep`-class question once for a root; and leaves no memo once it returns."""
    533-    root = _repo(tmp_path)
    534-    tree = _change(root, "001-aa")
    535-    (tree / ".sdlc" / "work" / "001-aa" / "intent.md").write_text(INTENT, "utf-8", newline="\n")
    536-    _git(tree, "commit", "-q", "-am", "intent")
    537-    monkeypatch.chdir(root)
    538-    where = factory.change_root(root, "001")
    539-    assert where.resolve() == tree.resolve()
    540-    calls = git_calls(monkeypatch, children=True)
    541-    assert factory.cmd_verdicts(where, "001", None) == 0, capsys.readouterr()
    542-    assert '"next"' in capsys.readouterr().out
    543-    kept = [c for c in calls if factory._git_class(c[2:]) == "keep"]
    544-    twice = sorted({c for c in kept if kept.count(c) > 1})
    545-    assert kept and twice == [], f"asked again: {twice}"
    546-    assert factory._GIT_MEMO is None, "the memo outlived its command"
    547-

### Call 256

Command:
    grep -n "def _command_functions" -A25 tests/test_git_reads.py; grep -n "^def cmd_stage\|^@memo_call\|memo_call$" plugins/factory/scripts/factory.py | head; grep -n "def cmd_stage" -B3 plugins/factory/scripts/factory.py
Exit: 0
Output:
    522-        assert any(n.startswith(f"factory.{module}.cmd_") for n in found), module
    523-    assert len(found) >= 48, sorted(found)
    524-    bare = sorted(n for n, fn in found.items() if not getattr(fn, "_memo_call", False))
    525-    assert bare == [], f"a command function that opens no memo: {bare}"
    526-
    527-
    2142:@memo_call
    2646:@memo_call
    4217:@memo_call
    4690:@memo_call
    4834:@memo_call
    5132:@memo_call
    5248:@memo_call
    5519:@memo_call
    6427:@memo_call
    6667:@memo_call
    7993-    return {"next": step["step"], "round": step["round"], "limit": step["limit"]} if step else None
    7994-
    7995-
    7996:def cmd_stage(root: Path, ident: str, stage: str) -> int:

### Call 257

Command:
    sed -n 7920,7996p plugins/factory/scripts/factory.py | grep -n "memo_call\|^def \|^@" 
Exit: 0
Stages: 0 0
Output:
    15:@memo_call
    16:def nearly_ready(reading: dict) -> bool:
    26:def landing_facts(root: Path, folder: Path) -> dict:
    68:def _step_of(folder: Path) -> dict | None:
    77:def cmd_stage(root: Path, ident: str, stage: str) -> int:

### Call 258

Command:
    sed -n 7930,7937p plugins/factory/scripts/factory.py; sed -n 7985,7997p plugins/factory/scripts/factory.py; git show HEAD:plugins/factory/scripts/factory.py | grep -n "def cmd_stage" -B3
Exit: 0
Stages: 0 0
Output:
    def nearly_ready(reading: dict) -> bool:
        """A building change nearly ready (614 R16), from a `verdicts` reading or `runs/step.md` as
        `{next, round, limit}`: at `approve`, or reviewed in its last round. Autopilot's


    def _step_of(folder: Path) -> dict | None:
        """Change `folder`'s `runs/step.md` as `{next, round, limit}`, or None without one."""
        try:
            step = run_records.read_step((folder / run_records.STEP).read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError):
            return None
        return {"next": step["step"], "round": step["round"], "limit": step["limit"]} if step else None


    def cmd_stage(root: Path, ident: str, stage: str) -> int:
        """Set change `ident`'s `stage:` line to `stage`, in place, by a move `STAGE_LIFECYCLE`
    7924-
    7925-
    7926-@memo_call
    7927:def cmd_stage(root: Path, ident: str, stage: str) -> int:

### Call 259

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''@memo_call
    def nearly_ready(reading: dict) -> bool:'''
    new='''def nearly_ready(reading: dict) -> bool:'''
    assert s.count(old)==1
    s=s.replace(old,new)
    old='''

    def cmd_stage(root: Path, ident: str, stage: str) -> int:'''
    new='''

    @memo_call
    def cmd_stage(root: Path, ident: str, stage: str) -> int:'''
    assert s.count(old)==1
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "def test_no_function_that_decides_by_a_stage_is_left_out" -A25 tests/test_stage_lifecycle.py | head -40
Exit: 0
Stages: 0 0
Output:
    935-        "def given(stage):\n    return stage\n"
    936-        "def called(folder):\n    return sdlc._stage(folder)\n"
    937-        "def writes(rec):\n    rec['stage'] = 'test'\n"
    938-        'def other(rec):\n    """Its stage."""\n    return rec[\'tier\']\n'
    939-    )
    940-    assert lifecycles.found_in("board", sample, _reads) == {
    941-        "board.key", "board.got", "board.given", "board.called",
    942-    }  # fmt: skip
    943-    named = [name for group in NAMES.values() for name in group.split()]
    944-    lists = (READERS, RUN_IN_EVERY_STAGE, named, PASSES_ON)
    945-    assert sum(map(len, lists)) == len(set().union(*lists)), "a function is in two lists"
    946-    left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), *lists)
    947-    assert not left, "\n".join(left)
    948-
    949-
    950-@pytest.mark.portable
    951-def test_a_function_names_the_stages_its_entry_says() -> None:
    952-    """R17: the stages each function's source names are its entry's, each entry says what it
    953-    makes of every declared stage, and a function that passes the stage on names none. The reading
    954-    is shown on a sample, through a name given the stage and a collection named."""

### Call 260

Command:
    grep -n "^NAMES\|^PASSES_ON\|^RUN_IN_EVERY_STAGE\|^READERS" tests/test_stage_lifecycle.py; sed -n "$(grep -n '^NAMES' tests/test_stage_lifecycle.py | cut -d: -f1),+40p" tests/test_stage_lifecycle.py
Exit: 0
Output:
        ("test shipped", "plan spike design build ship dropped"): (
            "landing._land_step landing._unreviewed_at_test"
        ),
        ("build", "plan spike design test ship shipped dropped"): (
            "autopilot.hand_back factory._record_owed factory.cmd_sweep factory.cmd_tell "
            "factory.fable_refusals run_state.loop_state"
        ),
        ("build test shipped", "plan spike design ship dropped"): "factory.accept_build",
        ("plan", "spike design build test ship shipped dropped"): "factory.cmd_write_spec",
    }
    # The functions that hand the stage on, or take the word for something else, each why.
    PASSES_ON = {
        "sdlc._stage": "reads the `stage:` line, for the rest to ask of",
        "sdlc._by_state": "gives a record with no column yet to `column()`",
        "sdlc._change_lines": "prints it on the change's line in `status`",
        "sdlc._stalled_changes": "puts it in `status --json` beside `stalled_of()`'s answer",
        "sdlc.cmd_preflight": "puts it in the report ship reads",
        "sdlc.print_status": "prints a change under the column `cli_status()` read for it",
        "sdlc.render_issue": "gives it to the issue's template",
        "closing._close_target": "sets the close's `kind`, which `_close_refusals()` asks of",

### Call 261

Command:
    sed -n "$(grep -n '^def landing_facts' plugins/factory/scripts/factory.py | cut -d: -f1),+42p" plugins/factory/scripts/factory.py | grep -n "stage\|build" 
Exit: 0
Output:
    4:    (`parking.ready()`) or nearly ready (at `stage: build`, its `runs/step.md` meeting
    27:        if meta.get("stage") != "build" or not step or not nearly_ready(step):

### Call 262

Command:
    python3 - <<'EOF'
    p='tests/test_stage_lifecycle.py'
    s=open(p).read()
    old='''        "autopilot.hand_back factory._record_owed factory.cmd_sweep factory.cmd_tell "
            "factory.fable_refusals run_state.loop_state"'''
    new='''        "autopilot.hand_back factory._record_owed factory.cmd_sweep factory.cmd_tell "
            "factory.fable_refusals factory.landing_facts run_state.loop_state"'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 900 uv run --quiet --group dev pytest -q tests/test_stage_lifecycle.py tests/test_git_reads.py -p no:cacheprovider 2>&1 | grep -E "^E  |passed|failed" | head -6 | cut -c1-300
Exit: 0
Stages: 0 0 0 0
Output:
    69 passed in 30.92s

### Call 263

Command:
    grep -n "def test_the_boundary_set_is_named" -B3 -A25 tests/test_land.py; grep -n "def test_a_person_step_is_never_an_acceptance_check" -A30 tests/test_land.py
Exit: 0
Output:
    1725-    assert factory.landing._checks_now(folder, tree)[0] == []
    1726-    assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["details"]
    1727-    assert set(factory.train.RUN_STEPS) == {
    1728-        "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
    1729-        "arbitrate", "mend", "close", "wait", "patch", "patch-build", "patch-check", "patch-fix",
    1730-        "patch-arbitrate", "patch-mend", "patch-end", "marshal",
    1731-    }  # fmt: skip
    1732-
    1733-
    1734-@needs_uv
    1735-@pytest.mark.parametrize("check", [None, "true"], ids=["no-check", "check"])
    1736-def test_land_check_words_an_ungated_question(tmp_path, capsys, check) -> None:
    1737-    """217 R7: `land-check` asks the ungated question only when the base branch names no
    1738-    `[commands] check`, read from the base branch, never the checkout."""
    1739-    root = _repo(tmp_path)
    1740-    if check:
    1741-        _config(root, f'[commands]\ncheck = "{check}"\n')
    1742-    tree = _ready(root, "lone", "lone's one")
    1743-    if not check:
    1744-        # The change's own copy names a check: it never stands in for the base branch's.

### Call 264

Command:
    grep -n "^REAL_PROCESS_TESTS" -A25 tests/test_land.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 265

Command:
    grep -rn "REAL_PROCESS_TESTS = \|REAL_PROCESS_TESTS: " tests/ | head -3
Exit: 0
Stages: 0 0
Output:
    tests/in_process.py:26:REAL_PROCESS_TESTS = frozenset(

### Call 266

Command:
    sed -n 1,60p tests/in_process.py
Exit: 0
Output:
            "test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff",
            "test_land.py::test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory",
            "test_land.py::test_resolve_needs_onto_or_continue",
            "test_land.py::test_in_process_sdlc_answers_as_the_script_does",
        }
    )

    # The module-level caches a fresh process starts empty, emptied before each call: `(module,
    # name)`, where the module is `sdlc`, `factory`, or one `sdlc` binds by that attribute (`retro`).
    RESET = (
        ("sdlc", "_TRUNKS"),
        ("sdlc", "_BASE_NAMES"),
        ("sdlc", "_COMMON_DIRS"),
        ("sdlc", "_TRACKERS"),
        ("sdlc", "_BASE_CONFIGS"),
        ("factory", "_COMMON_DIRS"),
        ("factory", "_MAIN_CHECKOUTS"),
        ("factory", "_BASE_FILES"),
        ("retro", "_READERS"),
    )

### Call 267

Command:
    python3 - <<'EOF'
    p='tests/in_process.py'
    s=open(p).read()
    old='''        "test_train.py::test_train_run_starts_a_rounds_reviewers_together",
    '''
    new='''        "test_train.py::test_train_run_starts_a_rounds_reviewers_together",
            "test_train.py::test_the_loop_runs_a_pairs_steps_in_one_group",
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    p='tests/test_land.py'
    s=open(p).read()
    old='''    """250 R10: a step is never a check: not among `checks`, not run by `accept` or the loop, no
        `command`, and the train's steps are the ones they were, with 555's `wait`, 581's patch
        round and 596's `marshal` beside them."""'''
    new='''    """250 R10: a step is never a check: not among `checks`, not run by `accept` or the loop, no
        `command`, and the train's steps are the ones they were, with 555's `wait`, 581's patch
        round, 596's `marshal` and 614's `patch-aside` beside them."""'''
    assert old in s
    s=s.replace(old,new)
    old='''        "patch-arbitrate", "patch-mend", "patch-end", "marshal",
        }  # fmt: skip'''
    new='''        "patch-arbitrate", "patch-mend", "patch-end", "marshal", "patch-aside",
        }  # fmt: skip'''
    assert old in s
    s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    timeout 900 uv run --quiet --group dev pytest -q tests/test_land.py -k "boundary_set_is_named or person_step_is_never" -p no:cacheprovider 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    2 passed, 342 deselected in 1.12s

### Call 268

Command:
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    521 files already formatted

### Call 269

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 614
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/614-train-patches-faults-together/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    614-train-patches-faults-together: the remote gate warns: the gate mirror's Actions budget runs out in about 0.5 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

### Call 270

Command:
    grep -n "^R20\|^~~R20\|R20\." .sdlc/work/614-train-patches-faults-together/spec.md | head -3; cat .sdlc/work/614-train-patches-faults-together/decisions.md | head -20
Exit: 0
Stages: 0 0
Output:
    155:R20. `./check.sh` passes.
    # Decisions

    - [x] R1 (person, revise): drop the two nits other changes already take (R20 and 2026-12-27-4; 2026-12-27-2 from R19). 620-factory-git-stderr-and-spike-hint builds 2026-12-27-4, and 604-marshal-adds-ready-changes takes in and retires 2026-1

