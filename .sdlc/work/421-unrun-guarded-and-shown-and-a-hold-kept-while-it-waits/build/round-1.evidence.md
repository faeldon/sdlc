# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2e64a1d9-3fe0-4474-bda3-8a9444a36313
Task: build

### Call 1

Command:
    ls .sdlc/work/421-*/ && cat .sdlc/work/421-*/intent.md .sdlc/work/421-*/spec.md && cat .sdlc/work/421-*/plan.md; ls .sdlc/work/421-*/*; git log --oneline -3; git status --short
Exit: 75
Output:
    421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 2

Command:
    ls .sdlc/work/421-*/
Exit: 0
Output:
    intent.md
    runs

### Call 3

Command:
    ls -la .sdlc/work/421-*/runs; git log --oneline -3; git status --short
Exit: 0
Output:
    total 24
    drwxr-xr-x@ 5 jafaeldon  staff  160 Dec 17 17:44 .
    drwxr-xr-x@ 4 jafaeldon  staff  128 Dec 17 17:37 ..
    -rw-r--r--@ 1 jafaeldon  staff   37 Dec 17 17:37 builder.sessions
    -rw-r--r--@ 1 jafaeldon  staff  236 Dec 17 17:44 machine-use.jsonl
    -rw-r--r--@ 1 jafaeldon  staff  295 Dec 17 17:44 machine-waits.jsonl
    e2058c41 Close 419-a-reviewer-that-could-not-run-is-asked-again
    55c53086 A reviewer that couldn't run is asked again, never a dead stop
    80d5ce87 Close 410-say-one-thing-about-each-small-reading
    ?? .sdlc/work/421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits/

### Call 4

Command:
    cd plugins/factory/scripts && grep -n "unrecorded\|UNRUN\|unrun\|WATCHED" factory.py landing.py holding.py | head -80
Exit: 0
Output:
    factory.py:8578:    """Whether a reply's first line that isn't blank opens `UNRUN:` (419 R13)."""
    factory.py:8580:    return bool(UNRUN_RE.match(first))
    factory.py:8589:def unrun_reply(calls: list[dict] | None, reply: str) -> str | None:
    factory.py:8593:    refused for room (`_refused_for_room()`), or when one was and the reply opens `UNRUN:`
    factory.py:8594:    (`unrun_said()`). A call the harness refused before it ran (`evidence._refused()`) never
    factory.py:8595:    started; no stream (None), no call, or a 75 without the line is never unrun. Pure."""
    factory.py:8600:    if not refused or (len(refused) < len(started) and not unrun_said(reply)):
    factory.py:9109:    (UNRUN_MARK, "unrun"), ("holds no VERDICT", "verdict-lines"),
    factory.py:9290:        if unrun_told(state["problems"], f"reviews/land-{n}/{role}.md") or verdict_unread(reply):
    factory.py:9430:    `WATCHED` file is a `problem` naming it, its reply filed, with the vouched `runs/edited.md`
    factory.py:9493:        and target.relative_to(folder).as_posix() in unrun_replies(root, folder)[0]
    factory.py:9680:    # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).
    factory.py:9686:    # `runs/unrun` dropped, and added only when this run's session couldn't (419 R7).
    factory.py:9688:        why = unrun_reply(calls, reply)
    factory.py:9689:        _note_unrun(root, folder, target, why)
    factory.py:9691:            out["unrun"] = why
    landing.py:4796:    unrun, forged = factory.unrun_replies(root, folder)
    landing.py:4804:        if rel in unrun:
    landing.py:4806:            problem = factory.unrun_problem(rel, unrun[rel])
    landing.py:4844:    # A note of unrun replies the script didn't write is a stop, never read as none (419 R9).

### Call 5

Command:
    grep -n "unrecorded\|RECORD_GLOBS" landing.py evidence.py holding.py factory.py ../../../scripts/*.py ../../../tests/*.py | grep -v "^factory.py:96\|^factory.py:46" | head -50
Exit: 0
Output:
    ../../../scripts/retro.py:999:        return (1, version == "unrecorded", ())
    ../../../scripts/retro.py:2041:    `model=`, and counts as unrecorded for the rest."""
    ../../../scripts/retro.py:2059:        "recorded": recorded, "unrecorded": len(changes) - recorded,
    ../../../scripts/retro.py:2403:    left = (agents or {}).get("unrecorded") or 0
    ../../../scripts/retro.py:2559:        total = side["recorded"] + side["unrecorded"]
    ../../../scripts/retro.py:2560:        return f"{side['unrecorded']} of {total} changes {where} recorded none"
    ../../../scripts/retro.py:3003:    recorded = any(v != "unrecorded" for vs in versions.values() for v in vs)
    ../../../scripts/retro.py:4668:def _unrecorded(m: dict | None) -> str | None:
    ../../../scripts/retro.py:4699:        why = _unrecorded(m)
    ../../../scripts/retro.py:4732:    closed before they were counted: `unrecorded`, in no group. `changes` holds each change's
    ../../../scripts/retro.py:4736:    unrecorded = 0
    ../../../scripts/retro.py:4742:                unrecorded += 1
    ../../../scripts/retro.py:4768:        "unrecorded": unrecorded,
    ../../../tests/test_evidence_record.py:440:    assert "build/*.evidence.md" in factory.RECORD_GLOBS
    ../../../tests/test_evidence_record.py:446:    `runs/unrecorded` and `evidence_problems()` names it, even beside an earlier run's record. A
    ../../../tests/test_evidence_record.py:451:    unrecorded = folder / factory.evidence.UNRECORDED
    ../../../tests/test_evidence_record.py:464:    assert "build/round-1.md: no evidence record: the ledger is locked" in unrecorded.read_text(
    ../../../tests/test_evidence_record.py:479:    assert "round-1.md" not in unrecorded.read_text(encoding="utf-8")
    ../../../tests/test_evidence_record.py:490:def test_an_unrecorded_note_with_a_line_deleted_is_a_stop(tmp_path, capsys, monkeypatch) -> None:
    ../../../tests/test_evidence_record.py:491:    """298 R4 (2026-12-05-5): `runs/unrecorded` is vouched in the records ledger; a note the

### Call 6

Command:
    grep -n "def .*ledger\|def .*vouch\|rmtree\|unlink(" factory.py landing.py holding.py | head -40; cat ../../../.gitignore | head -30; grep -rn "runs/" ../../../.gitignore ../../../.sdlc/.gitignore 2>/dev/null
Exit: 2
Output:
    factory.py:11137:            shutil.rmtree(folder)
    factory.py:11843:        draft.unlink()
    factory.py:11857:    shutil.rmtree(folder)
    factory.py:11950:        shutil.rmtree(copy)
    landing.py:715:def escalation_lines(root: Path, folder: Path, ledger: list[dict] | None = None) -> list[str]:
    landing.py:952:        shutil.rmtree(ws)
    landing.py:2703:            carried.unlink(missing_ok=True)
    landing.py:2705:            carried.unlink(missing_ok=True)
    landing.py:2975:        path.unlink(missing_ok=True)
    landing.py:3203:            marker.unlink()  # the resolution it names went with the stacked commit
    landing.py:3888:            (folder / LAND_RESOLUTION).unlink(missing_ok=True)
    landing.py:4268:        cancel.unlink(missing_ok=True)  # one no loop read: the loop it was for is gone
    landing.py:4279:            cancel.unlink(missing_ok=True)
    .venv/
    __pycache__/
    .pytest_cache/
    .ruff_cache/
    .claude/worktrees/
    .sdlc/terms.local
    .sdlc/hosts.local

### Call 7

Command:
    sed -n '3988,3996p;4192,4212p;9378,9388p' factory.py
Exit: 75
Output:
    421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits: the machine's slots stayed short for 301.1s, so the command didn't run

### Call 8

Command:
    grep -n "def \|unrun\|vouch\|LEDGER" ../../../scripts/factory_records.py | head -120
Exit: 0
Output:
    1729:def _login() -> str | None:
    1738:def placeholders(text: str, root: Path, main: Path) -> str:
    1766:def _marked(text: str, path: Path, mark: str) -> str:
    1780:def _through_links(text: str, main: Path) -> str:
    1794:    def mark(m: re.Match) -> str:
    1810:def _terms(home: Path) -> list[str]:
    1865:def read_ticket(text: str) -> dict | None:
    1897:def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
    1910:def gate_turns(slots: int, gate_jobs: int) -> range:
    1916:def slot_range(kind: str, slots: int, gate_jobs: int) -> range:
    1923:def slot_pick(
    1941:def take_plan(
    1960:def read_urgent(text: str) -> set[str]:
    1970:def queue_order(tickets: list[dict], urgent: set[str], now: float) -> list[dict]:
    1974:    def effective(t: dict) -> str:
    2013:def _whole(value: object) -> bool:
    2017:def read_hold(text: str) -> dict | None:
    2054:def read_reading(text: str) -> dict | None:
    2067:def _seconds_of(value: object) -> float:
    2073:def machine_waits(text: str) -> list[dict]:

### Call 9

Command:
    cd ../../.. && grep -n "card_reading\|vouched_in\|RECORDS_LEDGER\|records_ledger" scripts/*.py | grep -v "^scripts/factory_records.py:16[4-9]" ; grep -n "verdict\"\]\|\[\"verdict\"\]\|get(\"verdict\")\|reviews\"\]" scripts/board.py scripts/sdlc.py | head -30
Exit: 0
Output:
    scripts/factory_records.py:28:`status` and `needs_of()` read, and `card_reading()`, a board card's. Merging them would change a
    scripts/factory_records.py:742:def card_reading(folder: Path, problems: list[str]) -> dict:
    scripts/sdlc.py:4141:    (pinned by `tests/test_records_ledger.py`): the factory reads a green hand gate only while the
    scripts/sdlc.py:4158:            ledger = where / factory_records.RECORDS_LEDGER
    scripts/sdlc.py:4169:    (`factory_records.vouched_in()`)."""
    scripts/sdlc.py:4176:    return where is not None and factory_records.vouched_in(
    scripts/sdlc.py:4177:        where / factory_records.RECORDS_LEDGER, folder.name, rel, text
    scripts/board.py:1045:    if gate and gate["current"] and gate["verdict"] == "FAIL":
    scripts/sdlc.py:4327:    return filled[-1] if filled and attempt.get("verdict") == "FAIL" else None
    scripts/sdlc.py:4350:        "verdict": last["verdict"] if last else None,
    scripts/sdlc.py:4357:        "fails": sum(a["verdict"] == "FAIL" for a in attempts),
    scripts/sdlc.py:4360:    if not last or not last["verdict"]:
    scripts/sdlc.py:6575:            data["reviews"] = reviews
    scripts/sdlc.py:6902:        green = bool(gate.get("current")) and gate.get("verdict") == "PASS"
    scripts/sdlc.py:7017:    red = gate.get("current") and gate.get("verdict") == "FAIL"
    scripts/sdlc.py:7018:    green = gate.get("current") and gate.get("verdict") == "PASS"
    scripts/sdlc.py:9316:                r["verdict"] in ("closed", "shipped", "dropped", "vanished") for r in rows
    scripts/sdlc.py:9876:            out[n] = {"verdict": str(fields.get("verdict")), "ref": ref, "why": whys.get(n, "")}
    scripts/sdlc.py:9945:        ref, verdict = v["ref"], v["verdict"]
    scripts/sdlc.py:12404:        undone += "  · gate green" if gate["verdict"] == "PASS" else "  · gate red"

### Call 10

Command:
    sed -n '455,480p' scripts/board.py; grep -n "verdict\|\.reviews\|changes" scripts/board.py | sed -n '1,60p'
Exit: 0
Output:
    166:        "changes": changes, "autopilot": autopilot_band(home, now),
    173:def _mark_machine_waits(changes: list[dict], queue: list[dict]) -> None:
    178:        for card in changes:
    186:def _mark_waits(changes: list[dict]) -> None:
    189:    alive = [c["change"] for c in changes if c["stage"] != "dropped"]
    190:    for card in changes:
    197:    """The register as `status` ranks it (287): one `next_up()` call on the open changes `status`
    213:def _mark_loops(home: Path, changes: list[dict]) -> None:
    219:    train = [c for c in changes if c.get("in_train")]
    318:    bounds, changes = state["bounds"], state["changes"]
    322:    for mine in changes.values():
    327:    places = [m["place"] for m in changes.values()]
    337:            "opened": len(changes),
    341:                          for m in changes.values()),
    394:    """`https://github.com/<owner>/<repo>/issues/` when changes take their GitHub issue's number,
    485:        # by the base branch's `[park] deadline` as `verdicts` cuts it (229), a need.
    586:    """The stop `factory.py verdicts --record` left in `runs/stopped.md`, as `status` reads it:
    799:    over the closed factory changes `history_samples()` reads, where `MIN_CHANGES` or more give a
    1045:    if gate and gate["current"] and gate["verdict"] == "FAIL":
    1146:    """The `route()` a request is answered with: this module's, until a script beside it changes

### Call 11

Command:
    ls scripts/ scripts/board* 2>/dev/null; grep -rln "\.verdict\b\|reviews\[" scripts/ | head; grep -rn "\.verdict\b" scripts/ --include=*.js --include=*.html | head -20
Exit: 0
Output:
    scripts/board.py

    scripts/:
    board.html
    board.py
    ci_reading.py
    closing.py
    factory_records.py
    guard.py
    indicators.py
    metrics.py
    retro.py
    sdlc.py
    trackers
    updates.py
    upstream.py
    scripts/factory_records.py
    scripts/board.html
    scripts/retro.py
    (eval):1: no matches found: --include=*.js

### Call 12

Command:
    grep -n "verdict\|PASS\|unrun" scripts/board.html | head -40
Exit: 0
Output:
    120:.chip.PASS { background: var(--pass-bg); color: var(--pass); }
    463:    const text = v.verdict === "CHANGES" ? `${role} ${v.changes}` : role;
    464:    chips.push(h("span", { class: `chip ${v.verdict}`, title: `${role}: ${v.verdict}` }, text));
    566:    c.checks ? (c.accept ? `acceptance: ${c.checks}, ${c.accept === "PASS" ? "passed" : "failed"}` : `acceptance: ${c.checks}`) : null,
    602:      c.gate && c.gate.current ? h("span", { class: c.gate.verdict === "PASS" ? "badge gate-green" : "badge gate-red" },
    603:        c.gate.verdict === "PASS" ? "gate green" : "gate red") : null,

### Call 13

Command:
    grep -n "\"rounds\"\]\|get(\"rounds\")\|\[\"reviews\"\]" scripts/sdlc.py scripts/board.py | head; sed -n '112,126p' scripts/board.html; grep -n "RELEASED\|spend_hold\|still waits on" plugins/factory/scripts/*.py | head -40
Exit: 0
Output:
    .chip.missing { color: var(--muted); }
    .progress { margin-top: 6px; display: grid; gap: 4px; }
    .track { display: flex; gap: 3px; align-items: center; flex-wrap: wrap; }
    .track .r { color: var(--muted); font-size: 11px; margin-right: 2px; }
    .step {
    plugins/factory/scripts/autopilot.py:1369:    and what it still waits on."""
    plugins/factory/scripts/factory.py:2163:RELEASED_RE = re.compile(r"^RELEASED: (\S+)\s*$")
    plugins/factory/scripts/factory.py:2224:    is spent first (`spend_hold()`, 303 D5), its stamp `released.voided`: whatever the person
    plugins/factory/scripts/factory.py:2232:            released["voided"] = holding.spend_hold(root, folder)
    plugins/factory/scripts/holding.py:20:`hold --release` spends an approving hold on the one run it approved, adding `RELEASED:`, vouched
    plugins/factory/scripts/holding.py:194:                       ("run", factory.RUN_RE), ("released", factory.RELEASED_RE)):  # fmt: skip
    plugins/factory/scripts/holding.py:210:        factory.RELEASED_RE.match(x) for x in lines
    plugins/factory/scripts/holding.py:565:    `RELEASED:`), every id it waits on reads `closed`, no change the yes didn't see waits (`start`
    plugins/factory/scripts/holding.py:590:        why.append(f"still waits on {factory._listed(waiting)}")
    plugins/factory/scripts/holding.py:639:def spend_hold(root: Path, folder: Path) -> str:
    plugins/factory/scripts/holding.py:640:    """Spend the approving hold in `folder`: `RELEASED: <UTC stamp>` added to `runs/held.md`,
    plugins/factory/scripts/holding.py:646:    text = (text if text.endswith("\n") else text + "\n") + f"RELEASED: {stamp}\n"
    plugins/factory/scripts/holding.py:655:    `RELEASED: <UTC stamp>`, vouched before it is written, only when `release_state()` says it
    plugins/factory/scripts/holding.py:668:        stamp = spend_hold(root, folder)
    plugins/factory/scripts/holding.py:739:    hold whose `release_state()` says it starts, adding `RELEASED:`, vouched, and refuses

### Call 14

Command:
    grep -rn "writes nothing" plugins/factory/skills/build/ plugins/factory/README.md | head; grep -rn "RELEASED\|voided" plugins/factory/skills/build/*.md | head
Exit: 0
Output:
    plugins/factory/README.md:61:which writes nothing and returns once none of those changes is open. `start` then gives
    plugins/factory/README.md:142:  through `factory.py ask`, which writes nothing, and starts no agent.
    plugins/factory/skills/build/SKILL.md:145:writes nothing.
    plugins/factory/skills/build/SKILL.md:527:It reads what the hold waits on every half minute and writes nothing. It returns once none is
    plugins/factory/skills/build/SKILL.md:196:`hold <NNN> --release` adds `RELEASED:` to `runs/held.md`, so one yes starts one run, and
    plugins/factory/skills/build/SKILL.md:204:and ask `start`'s question. `start` has spent the earlier yes (`released.voided`, its stamp), so

### Call 15

Command:
    grep -rln "voided" tests/ | head; grep -rn "def test.*voided\|def test.*spen" tests/*.py | head; grep -n "def test.*unrun\|def test.*UNRUN" tests/*.py | head -40
Exit: 0
Output:
    tests/test_holding.py
    tests/test_autopilot.py:1811:def test_a_spent_budget_starts_nothing_and_lands_nothing_more(
    tests/test_factory_agent.py:1499:def test_a_spent_mend_names_reask_not_rerun(tmp_path, capsys, case) -> None:
    tests/test_factory_agent.py:1510:def test_a_spent_reask_names_hand(tmp_path, capsys, case) -> None:
    tests/test_factory_agent.py:1540:def test_a_spent_mend_beside_another_cause_stays_rerun(tmp_path, capsys) -> None:
    tests/test_factory_seed.py:504:def test_seed_question_names_tier_serving_origin_issue_and_spend() -> None:
    tests/test_factory_seed.py:838:def test_seed_spend_is_counted_in_the_change(tmp_path, capsys, monkeypatch) -> None:
    tests/test_indicators.py:274:def test_spend_names_a_change_twice_its_tier_median() -> None:
    tests/test_indicators.py:310:def test_spend_ranks_the_tools() -> None:
    tests/test_machine.py:3758:def test_an_unrun_mend_past_its_wait_spends_nothing(
    tests/test_holding.py:1039:def test_a_release_is_spent_once(tmp_path, capsys) -> None:
    tests/test_land.py:4259:def test_a_landing_unrun_pass_is_mended_not_counted(tmp_path, capsys, monkeypatch) -> None:
    tests/test_machine.py:3731:def test_an_unrun_mend_holds_its_session_whole(tmp_path, capsys, monkeypatch, slots_on) -> None:
    tests/test_machine.py:3758:def test_an_unrun_mend_past_its_wait_spends_nothing(
    tests/test_unrun.py:89:def test_unrun_reply_reads_the_stream(results, reply, unrun) -> None:
    tests/test_unrun.py:97:def test_unrun_reply_says_how_many_were_refused_and_needs_a_stream() -> None:
    tests/test_unrun.py:136:def test_holds_takes_an_unrun_reply() -> None:
    tests/test_unrun.py:182:def test_an_unrun_pass_is_never_counted(tmp_path, capsys, monkeypatch) -> None:
    tests/test_unrun.py:216:def test_an_unvouched_unrun_note_is_a_stop(tmp_path, capsys, monkeypatch) -> None:
    tests/test_unrun.py:241:def test_an_unrun_line_without_a_refusal_is_no_verdict(tmp_path, capsys, monkeypatch) -> None:

### Call 16

Command:
    grep -n "voided" tests/test_holding.py | head; grep -n "^def \|^@pytest" tests/test_holding.py | head -80
Exit: 0
Output:
    1061:def test_a_stop_that_asks_spends_the_yes(tmp_path, capsys, monkeypatch) -> None:
    1088:def _pauses(monkeypatch, then=None, most: int = 3) -> list[float]:
    1105:def _wait_on(capsys, tree: Path) -> tuple[int, dict]:
    1109:def test_hold_wait_returns_when_the_last_wait_closes(tmp_path, capsys, monkeypatch) -> None:
    1130:def test_hold_wait_returns_when_the_folder_goes(tmp_path, capsys, monkeypatch) -> None:
    1143:def test_hold_wait_returns_when_the_change_moves_on(tmp_path, capsys, monkeypatch) -> None:
    1158:def test_hold_wait_returns_at_its_bound_still_waiting(tmp_path, capsys, monkeypatch) -> None:
    1175:def _flat(rel: str) -> str:
    1179:@pytest.mark.portable
    1180:def test_the_build_skill_starts_a_released_hold_without_asking() -> None:
    1190:@pytest.mark.portable
    1191:def test_the_land_skill_reports_released_holds() -> None:
    1199:@pytest.mark.portable
    1200:def test_the_docs_name_the_approving_hold() -> None:
    1217:def test_seen_names_only_what_the_train_absorbs(tmp_path, capsys) -> None:
    1240:def test_a_mixed_wait_releases_once_the_holding_change_closes(tmp_path, capsys) -> None:
    1287:def test_the_run_fields_are_the_run_start_names(tmp_path, capsys) -> None:
    1318:def test_a_round_check_on_the_base_is_the_same_run_from_start_to_release(tmp_path, capsys) -> None:
    1343:def test_a_hold_past_where_it_stands_never_releases(tmp_path, capsys) -> None:
    1365:@pytest.mark.portable

### Call 17

Command:
    grep -n "voided\|start did before" plugins/factory/README.md
Exit: 0
Output:
    68:question (`released.voided`), so its answer is the one that counts, and a cause that clears later
    828:                                or start did before a stop's question;

### Call 18

Command:
    grep -n "newest_round\|unwrapped\|def test" tests/test_modules.py | head -60
Exit: 0
Output:
    1505:def test_factory_records_is_pure_and_loaded_once() -> None:
    1547:def test_the_board_and_close_read_records_through_sdlc() -> None:
    1562:def test_the_record_readers_live_in_factory_records() -> None:
    1577:def test_no_factory_record_is_named_outside_its_reader() -> None:
    1621:def test_no_seed_folder_is_named_outside_its_reader() -> None:
    1659:def test_the_seed_reader_is_a_pinned_copy(tmp_path) -> None:
    1703:def test_every_shared_name_is_the_factorys() -> None:
    1723:def test_the_park_records_names_stay_pinned() -> None:
    1738:def test_the_hold_records_names_stay_pinned() -> None:
    1752:def test_the_machine_records_names_stay_pinned(tmp_path) -> None:
    1786:def test_the_ready_wait_records_names_stay_pinned() -> None:
    1818:def test_sub_lines_is_the_factorys(lines) -> None:
    1826:def test_reconsider_section_is_the_factorys(text) -> None:
    1870:def test_a_park_s_control_characters_reach_no_reader() -> None:
    1883:def test_both_park_readers_read_a_record_alike(text) -> None:
    1890:def test_park_records_read_back_what_the_factory_writes() -> None:
    1901:def test_both_park_caps_cut_a_record_alike(minutes) -> None:
    1918:def test_both_gate_readers_read_the_command_and_tail_alike(tmp_path, text) -> None:
    1933:def test_land_ask_re_reads_the_factorys_path(tmp_path) -> None:
    1944:def test_spec_sessions_is_the_spec_writers_file() -> None:

### Call 19

Command:
    grep -n "rounds\b\|\.rounds\|\"rounds\"" scripts/board.py scripts/board.html | head -20; grep -n "def _ledger_dir" -A8 scripts/sdlc.py; sed -n '9378,9390p' plugins/factory/scripts/factory.py
Exit: 0
Output:
    4135-    return git_common_dir(root)
    4136-
    4137-
    4138-def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
    4139-    """Append the factory's records ledger line for `text`, about to be written to the hand
    4140-    gate's `path` in change `folder`, under the ledger's lock, as `factory.py`'s `_vouch()` does
    4141-    (pinned by `tests/test_records_ledger.py`): the factory reads a green hand gate only while the
        """Write a spec-writer's reply as `runs/spec-draft.md` and `runs/spec-questions.md`, each over
        the last draft's, and say where: `questions` is None, and its old file gone, when the reply
        has no separator, so a revision never shows the questions of the draft before it."""
        preamble, draft, questions = split_draft(reply)
        path = folder / SPEC_QUESTIONS
        for text, to in ((draft, folder / SPEC_DRAFT), (questions, path)):
            if text is None:
                to.unlink(missing_ok=True)
            else:
                end = "" if text.endswith("\n") else "\n"
                to.write_text(text + end, encoding="utf-8", newline="\n")
        shown = path.relative_to(root).as_posix() if questions is not None else None
        return {"questions": shown, "preamble": preamble, "preview": _spec_preview(root, folder)}

### Call 20

Command:
    grep -rn "runs/unrecorded\|session_edits(" tests/*.py | head -20
Exit: 0
Output:
    tests/test_factory_edits.py:124:    problem = factory.session_edits(root, folder, "builder", "fix", "s-2", before)
    tests/test_factory_edits.py:142:    """298 R6: `runs/unrecorded` is watched: a builder session that deletes the line the script
    tests/test_factory_edits.py:156:    assert code == 1 and "runs/unrecorded" in out["problem"], out
    tests/test_factory_edits.py:160:    assert "EDITED: runs/unrecorded" in (folder / factory.EDITED).read_text(encoding="utf-8")
    tests/test_factory_edits.py:176:    assert factory.session_edits(root, folder, "builder", "land-fix", "s-1", before)
    tests/test_factory_edits.py:196:    assert factory.session_edits(root, folder, "builder", "fix", "s-1", before)
    tests/test_factory_edits.py:264:    problem = factory.session_edits(root, folder, "builder", "build", "s-1", before)
    tests/test_factory_edits.py:281:    problem = factory.session_edits(root, folder, "builder", "build", "s-1", before)
    tests/test_factory_edits.py:295:    assert factory.session_edits(root, folder, "builder", "build", "s-1", before) is None
    tests/test_factory_edits.py:298:    problem = factory.session_edits(root, folder, "builder", "build", "s-2", before)
    tests/test_factory_edits.py:341:    assert factory.session_edits(root, folder, "builder", "build", "s-1", before, rows) is None
    tests/test_factory_edits.py:343:    assert factory.session_edits(root, folder, "builder", "build", "s-2", before, rows) is None
    tests/test_evidence_record.py:446:    `runs/unrecorded` and `evidence_problems()` names it, even beside an earlier run's record. A
    tests/test_evidence_record.py:491:    """298 R4 (2026-12-05-5): `runs/unrecorded` is vouched in the records ledger; a note the
    tests/test_evidence_record.py:507:    assert len(found) == 1 and "runs/unrecorded isn't a record the script wrote" in found[0], found
    tests/test_evidence_record.py:508:    assert "runs/unrecorded" in factory.RECORD_GLOBS
    tests/test_evidence_record.py:509:    assert "runs/unrecorded" in factory.landing.forged_records(root, folder)
    tests/test_modules.py:588:    rules = ("## Evidence", "$ <command>", "<redacted>", "pipefail", "`! `", "runs/unrecorded",
    tests/test_land.py:6384:    400 R12: nor does an edit to `spec.md` alone, which no builder may make (`session_edits()`)."""
    tests/test_records_ledger.py:4:names the rest (evidence, answered and directed rounds, parks, edits, `runs/unrecorded`), each

### Call 21

Command:
    grep -rn "card_reading" tests/ | head; grep -n "^def \|^FULL\|^NAME\|factory_records" tests/factory_helpers.py | head -40
Exit: 0
Output:
    190:def _main_moves(root: Path, *names: str) -> None:
    203:def _verdicts(root, capsys, head=None) -> dict:
    210:def _record(root, capsys, head: str) -> tuple[int, dict]:
    214:def _head(root: Path) -> str:
    224:def _touch(root: Path, path: str) -> None:
    229:def _report(root: Path, n: int, text: str) -> None:
    239:def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    254:def _on_main(root: Path, factory_toml: str) -> None:
    267:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    279:def _gate(root, capsys) -> tuple[int, dict]:
    283:def _fixed(root: Path, n: int = 1) -> None:
    293:def _step(root: Path) -> Path:
    297:def _fields(root: Path) -> dict:
    311:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    321:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    331:def _commit_on_main(root: Path, name: str, text: str) -> None:
    337:def _files(folder: Path) -> dict[str, bytes]:
    360:def _tier1_run(
    375:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    432:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:

### Call 22

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_unrun.py tests/test_holding.py::test_a_hold_still_waiting_keeps_its_yes tests/test_modules.py::test_read_unrun_is_the_factorys -k "421 or unrun_note or forged or board_shows or still_waiting_keeps or read_unrun" 2>&1 | tail -25
Exit: 0
Output:
            and both name the note by the same path and its forged words alike."""
            records = _load("factory_records_unrun_pin", RECORDS_PY)
            factory = _load("factory_unrun_pin_theirs", FACTORY_PY)
    >       assert records.read_unrun(text) == factory.read_unrun(text)
                   ^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_records_unrun_pin' has no attribute 'read_unrun'. Did you mean: 'read_urgent'?

    tests/test_modules.py:1695: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_unrun.py::test_a_builder_that_deletes_or_edits_the_unrun_note_is_stopped[delete]
    FAILED tests/test_unrun.py::test_a_builder_that_deletes_or_edits_the_unrun_note_is_stopped[edit]
    FAILED tests/test_unrun.py::test_an_unvouched_unrun_note_is_a_forged_record_at_landing
    FAILED tests/test_unrun.py::test_a_vouched_unrun_note_gone_is_forged - assert...
    FAILED tests/test_unrun.py::test_the_board_shows_an_unrun_reply_as_unrun - Ty...
    FAILED tests/test_holding.py::test_a_hold_still_waiting_keeps_its_yes - Asser...
    FAILED tests/test_modules.py::test_read_unrun_is_the_factorys[] - AttributeEr...
    FAILED tests/test_modules.py::test_read_unrun_is_the_factorys[reviews/round-1/code.md: 2 of 2 commands refused for room\n]
    FAILED tests/test_modules.py::test_read_unrun_is_the_factorys[reviews/round-1/code.md: 1 of 2\nreviews/land-2/test.md: 3 of 3: and more\n\nno separator\n]
    FAILED tests/test_modules.py::test_read_unrun_is_the_factorys[reviews/round-1/code.md: old\nreviews/round-1/code.md: new\r\n]
    10 failed, 1 passed, 18 deselected in 3.34s

### Call 23

Command:
    grep -rn "still waits" plugins/factory/scripts/*.py scripts/*.py | grep -v "^plugins/factory/scripts/factory.py:22[12]" ; grep -n "^VERIFIED\|^HELD\b\|^HELD =\|^RELEASED_RE\|^from\|^import" scripts/factory_records.py
Exit: 75
Output:
    421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits: the machine's slots stayed short for 301.2s, so the command didn't run

### Call 24

Command:
    grep -rn "still waits" plugins/factory/scripts/*.py scripts/*.py; grep -n "^VERIFIED\|^HELD =\|^RELEASED_RE\|^from\|^import" scripts/factory_records.py
Exit: 0
Output:
    plugins/factory/scripts/holding.py:27:for a hold whose only reason is that it still waits on its changes, the hold's own condition,
    plugins/factory/scripts/autopilot.py:1369:    and what it still waits on."""
    scripts/board.py:922:    a decision that still waits named before it), a ship by hand under way (at its question, the
    plugins/factory/scripts/factory.py:2221:STILL_WAITS = "still waits on "
    plugins/factory/scripts/factory.py:2237:    reason is that it still waits on its changes (`only_waiting()`) is left unspent, so
    scripts/closing.py:113:# or process still waits. A close handed off (`_handoff()`) tells its child the parent holds it,
    41:from __future__ import annotations
    43:import getpass
    44:import hashlib
    45:import json
    46:import re
    47:import tempfile
    48:import time
    49:from collections import Counter
    50:from datetime import UTC, datetime, timedelta
    51:from fractions import Fraction
    52:from pathlib import Path
    119:VERIFIED = "verified.md"
    177:HELD = Path("runs") / "held.md"
    181:RELEASED_RE = re.compile(r"^RELEASED: (\S+)\s*$")

### Call 25

Command:
    uv run --group dev pytest -q tests/test_unrun.py tests/test_holding.py::test_a_hold_still_waiting_keeps_its_yes tests/test_modules.py::test_read_unrun_is_the_factorys
Exit: 1
Output:
            _build_report(root, 1)
            assert factory.unrun_replies(root, root / FOLDER) == ({}, None)
            _review_all(root, capsys, monkeypatch, PASS, REFUSED)
            note = _unrun_note(root)
            note.unlink()
            assert factory.unrun_replies(root, root / FOLDER) == ({}, factory.UNRUN_FORGED)
            out = _verdicts(root, capsys)
            assert out["next"] == "stop" and factory.UNRUN_FORGED in out["problems"], out
            target = root / FOLDER / "reviews" / "round-1" / "code.md"
            factory._note_unrun(root, root / FOLDER, target, None)
            assert not note.exists(), "nothing to note, nothing written"
            factory._note_unrun(root, root / FOLDER, target, "1 of 1 commands refused for room")
    >       assert factory.unrun_replies(root, root / FOLDER)[1] == factory.UNRUN_FORGED
    E       assert None == "runs/unrun isn't a record the script wrote: remove it, then rerun"
    E        +  where "runs/unrun isn't a record the script wrote: remove it, then rerun" = factory.UNRUN_FORGED

    tests/test_unrun.py:332: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_unrun.py::test_a_vouched_unrun_note_gone_is_forged - assert...
    1 failed, 28 passed in 39.28s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_unrun.py tests/test_holding.py tests/test_modules.py tests/test_factory_edits.py tests/test_evidence_record.py
Exit: 75
Output:
    421-unrun-guarded-and-shown-and-a-hold-kept-while-it-waits: the machine's slots stayed short for 301s, so the command didn't run

### Call 27

Command:
    uv run --group dev pytest -q tests/test_unrun.py tests/test_holding.py tests/test_modules.py tests/test_factory_edits.py tests/test_evidence_record.py
Exit: 1
Output:
            then `tell`, which must take it."""
            path = _folder(root) / "runs" / "tell.md"
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(words, encoding="utf-8", newline="\n")
            code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    >       assert code == 0, out
    E       AssertionError: {'refusals': ["tell is the person's write, never an agent's: SDLC_FACTORY_AGENT_SESSION is set"]}
    E       assert 1 == 0

    tests/test_factory_edits.py:216: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_factory_records_reads_file_or_empty_through_one_helper
    FAILED tests/test_factory_edits.py::test_a_persons_write_row_vouches_no_record
    FAILED tests/test_factory_edits.py::test_a_direction_told_mid_session_is_no_agent_edit
    FAILED tests/test_factory_edits.py::test_an_agent_edit_before_a_told_direction_still_stops
    FAILED tests/test_factory_edits.py::test_an_agent_edit_after_a_told_direction_still_stops
    FAILED tests/test_factory_edits.py::test_two_told_lines_in_one_session_chain
    FAILED tests/test_factory_edits.py::test_a_builder_that_removes_a_direction_told_mid_session_stops
    FAILED tests/test_factory_edits.py::test_a_direction_left_in_place_or_told_before_stops_nothing
    8 failed, 337 passed in 78.79s (0:01:18)

### Call 28

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_unrun.py tests/test_holding.py tests/test_modules.py tests/test_factory_edits.py tests/test_evidence_record.py
Exit: 0
Output:
    ........................................................................ [ 20%]
    ........................................................................ [ 41%]
    ........................................................................ [ 62%]
    ........................................................................ [ 83%]
    .........................................................                [100%]
    345 passed in 77.88s (0:01:17)

### Call 29

Command:
    grep -n "^## \|^### " plugins/factory/skills/build/SKILL.md | head -20
Exit: 0
Output:
    85:## Step 0 — The change and the run (mechanical, no confirmation needed)
    234:## Step 1 — Show it
    307:## A seed — opened and built behind the one question
    419:## Step 2 — WAIT for explicit approval
    496:## Step 3 — Run it
    913:### Words for a running change
    936:## Step 4 — Report it ready to land
    972:## Out of scope

### Call 30

Command:
    grep -n "runs/unrun\|runs/unrecorded" plugins/factory/README.md docs/*.md AGENTS.md | head
Exit: 0
Output:
    plugins/factory/README.md:402:  build: `agent` notes its reply in `runs/unrun`, `verdicts` never counts it, and its mend (then
    plugins/factory/README.md:836:  runs/unrecorded               <reply>: <why> for each reply whose session's evidence record
    plugins/factory/README.md:840:  runs/unrun                    <reply>: <k> of <n> commands refused for room for each reviewer
    plugins/factory/README.md:845:  runs/edited.md                EDITED: decisions.md, spec.md or runs/unrecorded, then BY: the
    AGENTS.md:429:session changed `decisions.md`, `spec.md` or `runs/unrecorded`, a stop (`session_edits()`), the
    AGENTS.md:430:vouched `runs/unrecorded`, a reply whose evidence record couldn't be written
    AGENTS.md:431:(`evidence_problems()`), the vouched `runs/unrun`, a reviewer reply whose session's commands were

### Call 31

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_board.py tests/test_records_ledger.py tests/test_land.py tests/test_machine.py tests/test_skills.py tests/test_feature_map.py tests/test_status.py
Exit: 5
Output:
    bringing up nodes...
    bringing up nodes...


    no tests ran in 0.20s

### Call 32

Command:
    ls tests/ | grep -i "status\|board\|feature\|skills\|records_ledger\|^test_land.py\|machine"
Exit: 0
Output:
    test_board_browser.py
    test_board.py
    test_feature_map.py
    test_land.py
    test_machine.py
    test_records_ledger.py
    test_skills.py

### Call 33

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_board.py tests/test_records_ledger.py tests/test_land.py tests/test_machine.py tests/test_skills.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [ 29%]
    ........................................................................ [ 33%]
    ........................................................................ [ 37%]
    ........................................................................ [ 41%]
    ........................................................................ [ 45%]
    ........................................................................ [ 49%]
    ........................................................................ [ 53%]
    ........................................................................ [ 58%]
    ........................................................................ [ 62%]
    ........................................................................ [ 66%]
    ........................................................................ [ 70%]
    ........................................................................ [ 74%]
    ........................................................................ [ 78%]
    ........................................................................ [ 82%]
    ........................................................................ [ 87%]
    ........................................................................ [ 91%]
    ........................................................................ [ 95%]
    ........................................................................ [ 99%]
    .......                                                                  [100%]
    1667 passed, 68 skipped in 411.54s (0:06:51)

### Call 34

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py scripts/factory_records.py scripts/board.py tests/test_unrun.py tests/test_holding.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py scripts/factory_records.py scripts/board.py tests/test_unrun.py tests/test_holding.py tests/test_modules.py
Exit: 1
Output:
    E501 Line too long (101 > 100)
        --> plugins/factory/scripts/factory.py:4611:101
         |
    4609 | # wrote, and of the lists a landing reads as one, `build/land-<k>.untracked`, `runs/unrecorded`
    4610 | # and `runs/unrun` (`_vouch()`, 298 R3, R4, 421), in the git common dir beside the train's state
    4611 | # and the gate slots, outside every worktree, so an agent editing the change's folder can't vouch for
         |                                                                                                     ^
    4612 | # a record it wrote itself. A record is read as a verdict only while `vouched()`. Lines are never
    4613 | # rewritten: a `train --eject`'s `reset --keep` back to an older version still reads. `sdlc.py
         |

    Found 1 error.

### Call 35

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py scripts/factory_records.py scripts/board.py tests/test_unrun.py tests/test_holding.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py scripts/factory_records.py scripts/board.py tests/test_unrun.py tests/test_holding.py tests/test_modules.py
Exit: 1
Output:
    E501 Line too long (101 > 100)
        --> plugins/factory/scripts/factory.py:4612:101
         |
    4610 | # and `runs/unrun` (`_vouch()`, 298 R3, R4, 421), in the git common dir beside the train's state
    4611 | # and the gate slots, outside every worktree, so an agent editing the change's folder can't vouch
    4612 | # for a record it wrote itself. A record is read as a verdict only while `vouched()`. Lines are never
         |                                                                                                     ^
    4613 | # rewritten: a `train --eject`'s `reset --keep` back to an older version still reads. `sdlc.py
    4614 | # gate` appends the hand gate's line through core's copies (`factory_records.ledger_line()`),
         |

    Found 1 error.

### Call 36

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py scripts/factory_records.py scripts/board.py tests/test_unrun.py tests/test_holding.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py scripts/factory_records.py scripts/board.py tests/test_unrun.py tests/test_holding.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    7 files already formatted

### Call 37

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_unrun.py tests/test_holding.py tests/test_modules.py tests/test_factory_edits.py tests/test_evidence_record.py
Exit: 0
Output:
    ........................................................................ [ 20%]
    ........................................................................ [ 41%]
    ........................................................................ [ 62%]
    ........................................................................ [ 83%]
    .........................................................                [100%]
    345 passed in 85.92s (0:01:25)

