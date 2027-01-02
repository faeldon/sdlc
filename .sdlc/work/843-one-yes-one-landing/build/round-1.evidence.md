# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3ce65f9b-c51c-4f7b-a02d-4d5ccde14085
Task: build

### Call 1

Command:
    ls .sdlc/work/843-one-yes-one-landing/ && cat .sdlc/work/843-one-yes-one-landing/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    idea: [2027-01-02-4, 2027-01-02-3, 2027-01-02-5]
    depends_on:
    serves: [O2, O6]
    origin: self
    ---

    # 843 — A landing yes starts one landing, autopilot's summary lists the approver's notes, and a refused file keeps its fix

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    Three gaps the reviews of earlier landing changes left for later, each in what a landing tells or
    takes from its person.

    - **One yes can start more than one landing (2027-01-02-4).** `train --begin --by person` takes any
      change the last recorded landing question asked about, however old that question is, and even when
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/843-one-yes-one-landing/decisions.md; ls -R .sdlc/work/843-one-yes-one-landing/runs | head; cd plugins/factory/scripts && wc -l train.py landing.py autopilot.py factory.py && grep -n "def asked_refusal\|def way_refusal\|def _train_begin\|def uncovered\|def _bring_up_behind\|def write_train\|def commit_notes\|USED_SAID\|LAND_SHOWN" train.py landing.py autopilot.py factory.py
Exit: 0
Output:
    train.py:1068:    `autopilot`, whatever `LAND_SHOWN` holds (an agent's session is `agent_refusal()`'s, read
    train.py:1070:    `land-check --asking` recorded (`LAND_SHOWN`) offered it for. pr-check's offer is read again
    train.py:1086:def uncovered(record: dict | None, idents: list[str]) -> list[str]:
    train.py:1093:def asked_refusal(main: Path, idents: list[str]) -> str | None:
    train.py:1096:    batch `LAND_SHOWN` records, and a record that is missing or won't read covers none. Read
    train.py:1183:def _bring_up_behind(
    train.py:4217:def commit_notes(tree: Path, commit: str) -> dict:
    landing.py:1036:LAND_SHOWN = "sdlc-factory-land-shown.json"
    landing.py:1037:LAND_SHOWN_TEXT = "sdlc-factory-land-shown.md"
    landing.py:1072:    """The landing's record of what it last showed (`LAND_SHOWN`), or None with none; one that
    landing.py:1078:    path = where / LAND_SHOWN if where else None
    landing.py:1084:        return None, f"{LAND_SHOWN} couldn't be read, so nothing is named as changed: {e}"
    landing.py:1103:            f"{LAND_SHOWN} isn't a record of what the landing showed: nothing is named as changed"
    landing.py:1157:    `LAND_SHOWN_TEXT`, then `LAND_SHOWN`, each written atomically in the git common dir, each
    landing.py:1186:        factory._write_atomic(where / LAND_SHOWN_TEXT, text)
    landing.py:1187:        factory._write_atomic(where / LAND_SHOWN, json.dumps(new, indent=2, ensure_ascii=False))
    landing.py:1189:        return None, f"what the landing showed couldn't be recorded ({LAND_SHOWN}): {e}"
    landing.py:1190:    return shown_path(root, where / LAND_SHOWN_TEXT), None
    landing.py:2594:    files in the git common dir, `LAND_SHOWN` and `LAND_SHOWN_TEXT` (`write_shown()`), for a
    landing.py:3131:    """A reading's signal kinds (a `LAND_SHOWN` entry's `kinds`, or `--signals`' words), distinct

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/843-one-yes-one-landing && grep -n "asked_about\|def \|LAND_SHOWN" tests/train_driver.py | head -80; grep -n "835\|asked_about\|didn't ask" tests/test_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    66:    (where / factory.landing.LAND_SHOWN).write_text(json.dumps(shown), encoding="utf-8")
    69:def folder_of(tree: Path) -> Path:
    73:def verdict(factory, role: str, says: str = "PASS", changes: tuple[str, ...] = ()) -> str:
    83:def verified(factory, folder: Path, n: int, kept=(), dropped=()) -> None:
    91:def asked(found: dict) -> list[str]:
    99:def drive_train(
    280:def file_ruling(factory, root: Path, folder: Path, reply: str, text: str) -> Path:
    291:def _patch_step(factory, root, capsys, out, builder, review, arbitrate) -> None:
    386:def bash_calls(reply, tag):
    472:def meet(folder: Path, count: int) -> dict:
    479:def fake_claude(tmp_path: Path, monkeypatch, plan: dict | None = None):
    503:    def calls() -> list[dict]:
    34:from train_driver import asked_about, drive_train, fake_claude
    412:    asked_about(factory, root, names)
    459:    asked_about(factory, root, [t.name for t in trees[:2]])
    518:    cover the change is `test_begin_by_person_refuses_a_change_its_question_didnt_cover`'s (835)."""
    554:    """835: `--begin --by person` refuses when a change named isn't in the last landing
    573:    """835: a person's train may begin with part of the batch its question asked about (`leave
    1605:    earlier person's `signals=` is rewritten too (835), amended only when the text changes."""
    1632:    assert _git(root, "reflog", "--format=%gs", "HEAD") == moves, "835: a rerun commits nothing"

### Call 4

Command:
    sed -n 1,70p tests/train_driver.py && sed -n 380,620p tests/test_train.py
Exit: 0
Output:
        changes = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
        got = [(changes[n]["signals"], changes[n]["signals_unread"]) for n in names]
        assert got == [
            (["finding", "checks"], None),
            ([], None),
            (None, factory.landing.SIGNALS_NOT_PASSED),
        ], got
        factory.train.write_train(root, None)
        code, out = _run(
            capsys, factory.train.cmd_train, root, begin=names, by="autopilot",
            signals=["001=finding,smell", "002=", "003"],
        )  # fmt: skip
        assert (code, out["state"]) == (0, "begun"), out
        changes = json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"]
        got = [(changes[n]["signals"], changes[n]["signals_unread"]) for n in names]
        assert got == [
            (None, factory.landing.SIGNALS_UNKNOWN_KIND),
            (None, factory.landing.SIGNALS_NOT_PASSED),
            (None, factory.landing.SIGNALS_NOT_PASSED),
        ], got

### Call 5

Command:
    sed -n 1,120p tests/test_train.py; grep -n "^def _three\|^def _state_file\|^def _ready\|^def _git\b" tests/*.py
Exit: 0
Output:
    tests/test_retro_hosts.py:65:def _git(root: Path, *args: str, when: str | None = None) -> str:
    tests/test_retro.py:64:def _git(root: Path, *args: str, when: str | None = None) -> str:
    tests/test_risk.py:42:def _git(root: Path, *args: str) -> str:
    tests/test_sdlc.py:738:def _git(root: Path, *args: str) -> str:
    tests/test_setup_lifecycle.py:50:def _git(root: Path, *args: str) -> str:
    tests/test_ship_ledger.py:64:def _git(root: Path, *args: str) -> str:
    tests/test_ship_marker.py:56:def _git(root: Path, *args: str) -> str:
    tests/test_ship_rounds.py:76:def _git(root: Path, *args: str) -> str:
    tests/test_status.py:48:def _git(root: Path, *args: str) -> str:
    tests/test_suite_cost.py:53:def _git(root: Path, *args: str) -> str:
    tests/test_suite_cost.py:152:def _git():
    tests/test_surface.py:53:def _git(root: Path, *args: str) -> str:
    tests/test_trial.py:107:def _ready(tmp_path: Path, base: str | None = ON, config: str | None = None) -> Path:
    tests/test_update.py:53:def _git(root: Path, *args: str) -> str:
    tests/test_upstream.py:31:def _git(root: Path, *args: str) -> str:
    tests/test_windows.py:89:def _git(root: Path, *args: str) -> str:
    tests/test_work_folder.py:34:def _git(root: Path, *args: str) -> str:
    tests/train_helpers.py:97:def _ready(
    tests/train_helpers.py:207:def _three(
    tests/train_helpers.py:222:def _state_file(root: Path) -> Path:

### Call 6

Command:
    sed -n 90,300p tests/train_helpers.py
Exit: 0
Output:
    def _red_while(flag: Path) -> str:
        """A check red at a tip holding the second change's resolution while `flag` exists: a gate
        fault in the second change alone, which bisection finds."""
        return f"test ! -f {flag} || ! grep -q second README.md"


    def _no_resolver(tree: Path, files: list[str]) -> None:
        raise AssertionError(f"the resolver ran on a replayed resolution: {files}")


    def _failed(root: Path, name: str) -> str | None:
        return json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]["failed"]


    def _train_entry(root: Path, name: str) -> dict:
        return json.loads(_state_file(root).read_text(encoding="utf-8"))["changes"][name]


    def _file_an_idea(root: Path, capsys, n: int) -> None:

### Call 7

Command:
    sed -n 95,140p tests/train_driver.py; grep -n "drive_train(" tests/test_train.py | head -5; grep -n "def _train_stop" -A30 plugins/factory/scripts/train.py | head -50
Exit: 0
Stages: 0 0
Output:
    3006-        if not tree.is_dir():
    3007-            problems.append(f"{name}'s worktree is gone")
    3008-            continue
    3009-        folder = tree / factory.work_rel(tree) / name
    3010-        undo, why, edits = _put_back(
    3011-            tree, folder, mine, "stop", state.get("began"), lambda: write_train(main, state)
    3012-        )
    3013-        if why:
    3014-            problems.append(f"couldn't put {name} back: {why}")
    3015-            continue
    3016-        if problem := _carry_fix(tree, folder, _fix_of(state, name)):
    3017-            problems.append(f"{name}: {problem}")
    3018-        if mine.get("pre"):
    3019-            factory._record_land(tree, folder, "stop", [f"the train stopped: {reason}"])
    3020-            if problem := _record_ejection(folder, "stop", state.get("began")):
    3021-                problems.append(f"{name}: {problem}")
    3022-            if problem := _amend_left(tree, folder, edits):
    3023-                problems.append(f"{name}: {problem}")
    3024-        entry = {"change": name, "undo": undo, "edits": edits,
    3025-                 "head": (factory._git(tree, "rev-parse", "HEAD") or "")[:12]}  # fmt: skip

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/843-one-yes-one-landing/plugins/factory/scripts && sed -n 250,275p train.py; grep -n "^def cmd_train" -A30 train.py | head -45; grep -n "def _write_atomic" -A15 factory.py; grep -n "_member_entry(" train.py
Exit: 0
Output:
    791-    <NNN> --onto <onto>`), `resolve` (the stack conflicts in `files`: `agent --task
    7657:def _write_atomic(path: Path, text: str) -> None:
    7658-    """Write `text` to `path` through a temp file in its directory and `os.replace()`, so a reader
    7659-    never meets it half written."""
    7660-    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=".sdlc-factory-tmp-")
    7661-    os.close(fd)
    7662-    try:
    7663-        Path(tmp).write_text(text, encoding="utf-8", newline="\n")
    7664-        os.replace(tmp, path)
    7665-    except BaseException:
    7666-        Path(tmp).unlink(missing_ok=True)
    7667-        raise
    7668-
    7669-
    7670-def _record_write(path: Path, text: str, append: bool = False) -> None:
    7671-    """Write one of the machine's records: replaced atomically, or with `append` added to the end
    7672-    of `path`, its folder made first. Raises what the write raises; every caller drops `OSError`.
    936:        changes[r["change"]] = _member_entry(r, saw, settled)
    1122:def _member_entry(r: dict, findings: list[str], settled: list[str] | tuple = ()) -> dict:
    3664:    entry = _member_entry(r, [])

### Call 9

Command:
    cd <path-to-clone>/.claude/worktrees/843-one-yes-one-landing && sed -n 3630,3680p plugins/factory/scripts/train.py; grep -rn "def test.*join\|def test.*adds" tests/test_marshal*.py tests/test_train*.py | head
Exit: 0
Stages: 1 0
Output:
        the person saw, `by: auto` and the call that added it (`joined`), at the end of the order."""
        name = r["change"]
        entry = _member_entry(r, [])
        state["changes"][name] = {**entry, "by": "auto", "joined": {"call": call["k"],
                                                                     "on": call["change"]}}  # fmt: skip
        state["order"].append(name)
        state["next"] = [n for n in state.get("next") or [] if n["change"] != name]


    def _propose_next(state: dict, name: str, why: str) -> None:
        """Change `name` proposed for the next landing, `why` its reason (R12): the newest wins."""
        state["next"] = [*(n for n in state.get("next") or [] if n["change"] != name),
                         {"change": name, "why": why}]  # fmt: skip


    def _unjoin(state: dict, name: str, why: str) -> None:
        """A joined change refused before its commit leaves the train (R10): out of the order and the
        changes, nothing of it committed or moved, and proposed for the next landing with `why`."""
        state["order"].remove(name)
    (eval):1: no matches found: tests/test_marshal*.py

### Call 10

Command:
    grep -rln "_take_adds\|ADD: " tests/ | head; grep -rn "_take_adds(" tests/ | head -3; grep -n "def addition_refusal" -A25 plugins/factory/scripts/train.py | head -40
Exit: 0
Stages: 0 0
Output:
    3603-    ejected, or closed on the base branch (R5); the train's live, proposed and landed changes past
    3604-    `[land] batch` with it (R6); then any exclusion or signal of `land-check`'s own per-change
    3605-    reading, its probe left to `land --by auto` (R3)."""
    3606-    if why := _no_additions(state):
    3607-        return None, ("refused", why)
    3608-    if isinstance(ident, dict):
    3609-        return None, ("refused", f"ADD: {ident['unread']} names no change")
    3610-    r, why = _join_refusal(state, ready, lines, ident)
    3611-    if why:
    3612-        return None, ("refused", why)
    3613-    name, base = r["change"], state["base"]
    3614-    member_state = factory.run_records.member_state
    3615-    kept = [n for n in state["order"] if member_state(state, n) != "ejected"]
    3616-    closed = list(factory.closes(main, base)[0]) if r["depends_on"] else []
    3617-    for dep in r["depends_on"]:
    3618-        if not any(factory.names_change(n, dep) for n in kept + closed):
    3619-            why = f"{name} depends on {dep}, which is neither in this train nor closed on {base}"
    3620-            return r, ("refused", why)
    3621-    limit = cfg["land"].get("batch", factory.DEFAULTS["land"]["batch"])
    3622-    if len(kept) >= limit:

### Call 11

Command:
    grep -n "^def test\|joined" tests/test_train_marshal.py | head -60
Exit: 0
Stages: 0 0
Output:
    1139:def test_addition_refusal_answers_each_kind_of_addition(tmp_path, capsys) -> None:
    1170:def test_a_stop_takes_no_addition(tmp_path, capsys) -> None:
    1200:def test_an_addition_rides_on_a_fault_call(tmp_path, capsys) -> None:
    1220:        {"change": made[0].name, "outcome": "joined"}
    1227:    assert _landed_line(root, made[0].name).startswith("Sdlc-Landed: by=auto joined=mid-train")
    1231:def test_a_joined_change_refused_at_its_commit_leaves_the_train(tmp_path, capsys) -> None:
    1232:    """604 R10: a change that joined clear, then touched a sensitive path before its commit, is
    1242:    assert _adds(readings) == [{"change": names[2], "outcome": "joined"}]
    1255:def test_the_marshal_prompt_lists_the_changes_that_may_join(tmp_path, capsys) -> None:
    1332:def test_a_two_change_fault_proves_each_change_alone(monkeypatch) -> None:
    1382:def test_marshal_check_refuses_a_fault_past_the_pair(monkeypatch) -> None:
    1411:def test_a_proven_pair_opens_both_rounds_at_once(tmp_path, capsys, monkeypatch) -> None:
    1440:def test_a_pair_that_would_halt_takes_the_serial_path(tmp_path, capsys, monkeypatch, why) -> None:
    1465:def test_a_pair_builds_each_round_on_its_own_stack(tmp_path, capsys) -> None:
    1485:def test_a_pairs_run_plan_joins_its_groups(tmp_path) -> None:
    1509:def test_a_pairs_build_group_starts_both_builders_together(tmp_path, capsys, monkeypatch) -> None:
    1544:def test_independent_faults_are_patched_together_and_gated_once(tmp_path, capsys) -> None:
    1570:def test_rounds_sharing_a_path_set_the_upper_aside_and_run_it_again(tmp_path, capsys) -> None:
    1649:def test_train_aside_is_refused_unless_the_reading_named_it(tmp_path, capsys, monkeypatch) -> None:
    1679:def test_setting_aside_reads_each_path_literally(tmp_path, capsys) -> None:

### Call 12

Command:
    sed -n 985,1062p tests/test_train_marshal.py; sed -n 1139,1170p tests/test_train_marshal.py
Exit: 0
Output:
            ready = factory.parking.ready(root)
            r, said = factory.train.addition_refusal(root, cfg, state, ready, [], "003")
            return (r and (r["change"], r["depends_on"])), said

        joins = (names[2], ["001"])
        assert answer("001") == (joins, None)
        autopilot = {**state, "by": "autopilot"}
        assert answer("001", autopilot) == (None, ("refused", factory.train.NO_ADDITION_AUTOPILOT))
        before = {k: v for k, v in state.items() if k != "ready_at_begin"}
        assert answer("001", before) == (None, ("refused", factory.train.NO_ADDITION_BEFORE))
        why = f"{names[2]} depends on 004, which is neither in this train nor closed on main"
        assert answer("004") == ((names[2], ["004"]), ("refused", why))
        two = {**cfg, "land": {**cfg["land"], "batch": 2}}
        assert answer("001", cfg=two) == (joins, ("refused", "past [land] batch = 2"))
        off = {**cfg, "land": {**cfg["land"], "auto": False}}
        assert answer("001", cfg=off) == (joins, ("next", "land.auto is off on the base branch"))


    @needs_uv
    def test_a_stop_takes_no_addition(tmp_path, capsys) -> None:

### Call 13

Command:
    sed -n 1,80p tests/test_land_direct_train.py; grep -n "^def test\|way_refusal\|direct.*True" tests/test_land_direct_train.py | head -40
Exit: 0
Stages: 0 0
Output:
    400:def test_the_count_is_after_the_batch_limit(tmp_path, fake, remote, capsys) -> None:
    410:def test_the_direct_terms_name_the_push_and_no_pull_request(tmp_path, fake, remote, capsys) -> None:
    432:def test_the_shown_record_says_whether_direct_was_offered(tmp_path, fake, remote, capsys) -> None:
    438:    assert said is None and record["direct"] is True, record
    450:def test_a_one_change_question_records_the_offer_too(tmp_path, fake, remote, capsys, check) -> None:
    457:    assert said is None and record.get("direct") is True, record
    476:def test_way_direct_refuses_at_begin(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
    506:def test_no_train_begins_by_a_person_or_a_batch_in_an_agent_s_session(
    526:def test_only_a_direct_train_records_its_way(tmp_path, fake, remote, capsys) -> None:
    562:def test_a_direct_train_lands_each_change_with_no_pull_request(
    617:def test_a_direct_train_stops_rather_than_proposing(
    657:def test_a_change_the_marshal_adds_to_a_direct_train_is_proposed(
    702:def test_a_direct_close_stopped_after_its_push_is_finished_on_rerun(
    726:def test_a_lost_race_stops_the_direct_train_cleanly(
    763:def test_stop_and_eject_leave_a_change_handed_to_close(
    783:def test_a_direct_close_the_train_never_heard_finish_is_recorded_landed(
    856:def test_a_direct_train_finishes_a_close_stopped_past_its_push(
    891:def test_a_finish_that_fails_again_files_and_posts_nothing_twice(
    937:def test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh(
    956:def test_a_mark_whose_check_won_t_read_is_kept(tmp_path, fake, remote, capsys, monkeypatch) -> None:

### Call 14

Command:
    sed -n 460,565p tests/test_land_direct_train.py
Exit: 0
Output:
        """`_asked()`, then the train begun on `yes, land directly`."""
        root = _asked(tmp_path, capsys, config)
        code, out = _begin(root, capsys)
        assert code == 0, out
        return root


    def _closes(calls: list[list[str]]) -> list[list[str]]:
        """Every `sdlc.py close` the factory ran but `--check`."""
        return [c for c in calls if c[0] == "close" and "--check" not in c]


    def _body(repo, sha: str) -> str:
        return lp._git(repo, "show", "-s", "--format=%B", sha)


    def test_a_direct_train_lands_each_change_with_no_pull_request(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R8: each change closes through `close <NNN> --way direct --approved <key>`, `--check`'s

### Call 15

Command:
    grep -n "^def test\|^def _" tests/test_land_question.py | head -60; grep -n "read_shown\|write_shown" tests/test_land_question.py | head -20
Exit: 0
Stages: 0 0
Output:
    1156:def _landed_impact(tree: Path) -> str:
    1162:def test_a_batch_landed_with_a_changed_impact_stamps_it(tmp_path, capsys) -> None:
    1173:def test_a_batch_landed_without_a_change_keeps_the_approvers(tmp_path, capsys) -> None:
    1193:def test_a_changed_impact_is_recorded_on_sdlc_landed(tmp_path, capsys) -> None:
    1211:def test_a_persons_impact_lands_a_change_with_none_proposed(tmp_path, capsys) -> None:
    1231:def test_an_impact_major_left_in_flight_lands_as_breaking(tmp_path, capsys) -> None:
    1260:def test_a_changed_impact_never_clears_a_batch(tmp_path, capsys) -> None:
    1282:def test_the_land_skill_passes_a_changed_impact_by_value() -> None:
    1303:def test_no_doc_names_yes_with_a_fix() -> None:
    1315:def test_a_risky_change_is_never_landed_by_auto_whatever_the_skill_says(tmp_path, capsys) -> None:
    1334:def test_land_close_reads_a_modified_first_path_in_the_folder_as_the_folders(
    1356:def test_a_close_refused_for_an_unreachable_github_stops_the_landing(tmp_path, capsys, gh) -> None:
    1382:def test_a_hand_shipped_change_is_not_committed_again(tmp_path, capsys) -> None:
    1409:def test_a_failed_landing_commit_carries_git_s_error(tmp_path, capsys) -> None:
    1420:def test_a_landing_whose_commit_failed_commits_on_rerun(tmp_path, capsys) -> None:
    1456:def test_a_rerun_after_a_failed_commit_keeps_the_persons_impact(tmp_path, capsys) -> None:
    1487:def test_land_check_shows_the_nits_it_would_file(tmp_path, capsys) -> None:
    1505:def test_land_question_names_the_nits() -> None:
    1859:        found, said = factory.landing.read_shown(root)
    1960:        assert factory.landing.read_shown(root)[0] is not None, extra

### Call 16

Command:
    sed -n 1780,1990p tests/test_land_question.py
Exit: 0
Output:
    @needs_uv
    @pytest.mark.usefixtures("as_the_person")
    def test_land_check_names_a_line_gained_between_two_questions(tmp_path, capsys) -> None:
        """510 R4: asked twice, with a note the approver shows added between, the second names that
        note under its part's head and nothing else."""
        root = _repo(tmp_path)
        tree = _signalled(root, "gained")
        record, _ = _shown_files(root)
        code, out = _asked(capsys, root)
        assert code == 0 and out["changed"] is None, out
        asked = json.loads(record.read_text(encoding="utf-8"))["changes"][tree.name]["asked"]
        _note(tree, "the copy on the drafts page reads flat")
        code, out = _asked(capsys, root)
        assert code == 0, out
        assert out["changed"] == "\n".join([
            factory.landing.SHOWN_CHANGED,
            f"- {tree.name} (shown {asked}): 1 added, 0 gone",
            "  + Approver's notes: the copy on the drafts page reads flat",
        ]), out["changed"]  # fmt: skip
        code, out = _asked(capsys, root)

### Call 17

Command:
    sed -n 1990,2010p tests/test_land_question.py; grep -n "^def _shown_files" -A8 tests/test_land_question.py
Exit: 0
Output:
        a, b, c = (_signalled(root, slug) for slug in ("aa", "bb", "cc"))
        record, _ = _shown_files(root)
        _asked(capsys, root, [a.name[:3], b.name[:3]])
        shown = json.loads(record.read_text(encoding="utf-8"))["changes"]
        code, out = _asked(capsys, root, [a.name[:3], c.name[:3]])
        assert code == 0, out
        assert out["changed"] == "\n".join([
            factory.landing.SHOWN_CHANGED,
            f"- {a.name} (shown {shown[a.name]['asked']}): unchanged",
            f"- {c.name}: new to the batch, shown for the first time",
            f"- {b.name}: left the batch",
    1775:def _shown_files(root: Path) -> tuple[Path, Path]:
    1776-    """The landing's record of what it last showed, and the text file its preview names (510)."""
    1777-    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    1778-    return common / factory.landing.LAND_SHOWN, common / factory.landing.LAND_SHOWN_TEXT
    1779-
    1780-
    1781-def _signalled(root: Path, slug: str) -> Path:
    1782-    """A ready change whose `impact: breaking` is a signal, so its batch is never clear."""
    1783-    return _ready(root, slug, f"{slug}'s one", impact="breaking")

### Call 18

Command:
    grep -n "^from\|^import\|^    _run\|_run,\|read_train" tests/test_land_question.py | head -30
Exit: 0
Stages: 0 0
Output:
    10:from __future__ import annotations
    12:import json
    13:import re
    14:import subprocess
    15:import sys
    16:from pathlib import Path
    18:import in_process
    19:import pytest
    20:from factory_helpers import (
    26:from land_helpers import (
    49:    _run,
    55:from train_driver import asked_about, drive_train
    355:    assert factory.read_train(root)["changes"][tree.name]["settled"] == ["D1"]
    1248:    train = factory.read_train(root)
    2007:    began = factory.read_train(root)["began"]
    2482:        state = factory.read_train(root)

### Call 19

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    s=s.replace('''    elif case in ("cases unseen", "undo fails"):
            monkeypatch.setattr(factory.landing, "cases_unseen", lambda *a: "its cases went unseen")''','''    elif case == "cases unseen":
            monkeypatch.setattr(factory.landing, "cases_unseen", lambda *a: "its cases went unseen")''')
    s=s.replace('''    elif case == "bring-up":
            monkeypatch.setattr(''','''    elif case in ("bring-up", "undo fails"):
            monkeypatch.setattr(''')
    open(p,'w').write(s)
    EOF
    grep -n '"undo fails"' tests/test_train.py
Exit: 0
Output:
    697:        "cases unseen", "checks unshown", "bring-up", "undo fails",
    740:    elif case in ("bring-up", "undo fails"):
    747:    if case == "undo fails":
    755:    if case == "undo fails":

### Call 20

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; timeout 600 uv run --group dev pytest -q -x -n ${SDLC_CPUS:-4} tests/test_train.py -k "answer or used or mark" tests/test_land_direct_train.py::test_way_direct_refuses_an_answer_already_used tests/test_land_question.py::test_a_marked_record_still_says_what_changed tests/test_land_question.py::test_asking_again_writes_an_unused_record 2>&1 | tail -15
Exit: 0
Stages: 2 0
Output:
    SDLC_CPUS=1
            names = [t.name for t in trees]
            _shown_record(root, _batch_of(*names))
            code, out = _run(capsys, factory.train.cmd_train, root, begin=names[:2], by="person")
            assert (code, out["state"]) == (0, "begun"), out
            began = factory.read_train(root)["began"]
    >       assert _record_json(root)["train_began"] == began
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'train_began'

    tests/test_train.py:623: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_a_persons_answer_begins_one_train[landed] - ...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!! xdist.dsession.Interrupted: stopping after 1 failures !!!!!!!!!!!!!
    1 failed, 26 passed in 55.84s

### Call 21

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "answer or used or mark" tests/test_land_direct_train.py::test_way_direct_refuses_an_answer_already_used tests/test_land_question.py::test_a_marked_record_still_says_what_changed tests/test_land_question.py::test_asking_again_writes_an_unused_record 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | cut -c1-200
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_train.py::test_any_mark_reads_as_used[3-True] - AttributeEr...
    FAILED tests/test_train.py::test_any_mark_reads_as_used[mark8-True] - Attribu...
    FAILED tests/test_train.py::test_any_mark_reads_as_used[mark9-True] - Attribu...
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[under way]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[not ready]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[impact]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[pr-check]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[direct unoffered]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[cases unseen]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[checks unshown]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[bring-up]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[undo fails]
    FAILED tests/test_train.py::test_a_begin_that_cant_mark_its_answer_refuses[write fails]
    FAILED tests/test_train.py::test_a_begin_that_cant_mark_its_answer_refuses[gone]
    FAILED tests/test_train.py::test_a_begin_that_cant_mark_its_answer_refuses[rewritten]
    FAILED tests/test_train.py::test_a_used_answer_holds_no_train_up - AttributeE...
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_an_answer_already_used
    FAILED tests/test_land_question.py::test_a_marked_record_still_says_what_changed
    FAILED tests/test_land_question.py::test_asking_again_writes_an_unused_record
    30 failed, 79 passed, 5 deselected in 93.22s (0:01:33)

### Call 22

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old_way='''    record = factory.landing.read_shown(main)[0] or {}
        if record.get("direct") is not True or uncovered(record, idents):'''
    new_way='''    record = factory.landing.read_shown(main)[0] or {}
        if factory.landing.shown_used(record):
            return used_refusal(record, idents)
        if record.get("direct") is not True or uncovered(record, idents):'''
    assert old_way in s
    s=s.replace(old_way,new_way)
    old_doc='''    `land-check --asking` recorded (`LAND_SHOWN`) offered it for. pr-check's offer is read again
        after the pull."""'''
    new_doc='''    `land-check --asking` recorded (`LAND_SHOWN`) offered it for, and only while no train has
        begun on it (`used_refusal()`, 843 R2). pr-check's offer is read again after the pull."""'''
    assert old_doc in s
    s=s.replace(old_doc,new_doc)
    old_ask='''    out`)."""
        record = factory.landing.read_shown(main)[0]
        if not (missing := uncovered(record, idents)):'''
    new_ask='''    out`). A record a train already began on covers none (`used_refusal()`, 843 R1, R3)."""
        record = factory.landing.read_shown(main)[0]
        if factory.landing.shown_used(record):
            return used_refusal(record, idents)
        if not (missing := uncovered(record, idents)):'''
    assert old_ask in s
    s=s.replace(old_ask,new_ask)
    old_pull='''def _begin_pull(main: Path) -> dict:'''
    new_pull='''def used_refusal(record: dict, idents: list[str]) -> str:
        """Why a person's begin may not use the landing question `record` again (843 R1–R3): a train
        began on its answer (`landing.shown_used()`), so it covers no change, every one of `idents`
        named, and the train that used it while its mark is text."""
        began = record.get("train_began")
        by = f"the train begun {began}" if isinstance(began, str) and began else "a train"
        return (f"train --begin --by person lands once on its question's answer, and the answer to "
                f"the last landing question was already used by {by}: nothing moved for "
                f"{', '.join(idents)}. Ask again (/sdlc-factory:land)")  # fmt: skip


    # Why a begin that left every change out couldn't take its mark back (843 R6), after the why.
    UNMARK_FAILED = (
        "the landing question's answer now reads as used, though no train began on it: ask again "
        "(/sdlc-factory:land)"
    )


    def _begin_pull(main: Path) -> dict:'''
    s=s.replace(old_pull,new_pull,1)
    old_move='''    moving = [r for r in picked if r["change"] not in unseen]
        # Each far-behind change's undo is in the state before its branch moves (422).
        brought, refused, kept, theirs = _bring_up_behind(main, cfg, state, moving, base)'''
    new_move='''    moving = [r for r in picked if r["change"] not in unseen]
        # The person's answer is used once a train begins on it (843 R5): after every refusal, and
        # before the state is first written, so nothing that can refuse comes between the two.
        marked = by == "person" and bool(moving) and shown is not None
        if marked and (why := factory.landing.mark_shown(main, shown["asked"], state["began"])):
            said = f"{why}: nothing moved, and the answer is still yours to use. Ask again or rerun " \\
                   "(/sdlc-factory:land)"
            return factory.emit({"refusals": [said], **({"pull": pulls} if pulls else {})}, 1)
        # Each far-behind change's undo is in the state before its branch moves (422).
        brought, refused, kept, theirs = _bring_up_behind(main, cfg, state, moving, base)'''
    assert old_move in s
    s=s.replace(old_move,new_move)
    old_left='''        refusals = [f"{n}: {why}: {ways.get(n) or _bring_up_way(n)}" for n, why in left.items()]
            return factory.emit'''
    new_left='''        refusals = [f"{n}: {why}: {ways.get(n) or _bring_up_way(n)}" for n, why in left.items()]
            if marked and (why := factory.landing.mark_shown(main, shown["asked"], None)):
                refusals.append(f"{why}: {UNMARK_FAILED}")
            return factory.emit'''
    assert old_left in s
    s=s.replace(old_left,new_left)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 23

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''        said = f"{why}: nothing moved, and the answer is still yours to use. Ask again or rerun " \\
                   "(/sdlc-factory:land)"
    '''
    new='''        said = (f"{why}: nothing moved, and the answer stays unused: begin again, or ask again "
                    "(/sdlc-factory:land)")  # fmt: skip
    '''
    assert old in s
    s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "shown = factory.landing.read_shown(main)\[0\]" plugins/factory/scripts/train.py
Exit: 0
Output:
    925:    shown = factory.landing.read_shown(main)[0]

### Call 24

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    s=s.replace('''    marked = by == "person" and bool(moving) and shown is not None
        if marked and (why := factory.landing.mark_shown(main, shown["asked"], state["began"])):''','''    marked, asked = by == "person" and bool(moving), (shown or {}).get("asked")
        if marked and (why := factory.landing.mark_shown(main, asked, state["began"])):''')
    s=s.replace('''        if marked and (why := factory.landing.mark_shown(main, shown["asked"], None)):''','''        if marked and (why := factory.landing.mark_shown(main, asked, None)):''')
    open(p,'w').write(s)
    EOF
    sed -i '' 's/def mark_shown(root: Path, asked: str, began: str | None)/def mark_shown(root: Path, asked: str | None, began: str | None)/' plugins/factory/scripts/landing.py 2>/dev/null; grep -n "def mark_shown" plugins/factory/scripts/landing.py
Exit: 0
Output:
    1116:def mark_shown(root: Path, asked: str | None, began: str | None) -> str | None:
    [This command modified 2 files you've previously read: plugins/factory/scripts/landing.py, plugins/factory/scripts/train.py. Call Read before editing.]

### Call 25

Command:
    ls plugins/factory/scripts/ | grep -v "\.py$" | head; git status --short
Exit: 0
Output:
    __pycache__
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M tests/test_land_direct_train.py
     M tests/test_land_question.py
     M tests/test_train.py
    ?? .sdlc/work/

### Call 26

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "answer or used or mark" tests/test_land_direct_train.py::test_way_direct_refuses_an_answer_already_used tests/test_land_direct_train.py::test_only_a_direct_train_records_its_way tests/test_land_question.py::test_a_marked_record_still_says_what_changed tests/test_land_question.py::test_asking_again_writes_an_unused_record 2>&1 | grep -E "^(FAILED|ERROR|E  )|passed|failed" | cut -c1-300 | head -40
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: ('direct unoffered', {'refusals': ["train --begin --by person lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]})
    E       assert (1, None) == (0, 'begun')
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff
    E       AssertionError: ('cases unseen', {'refusals': ["train --begin --by person lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]})
    E       assert (1, None) == (0, 'begun')
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff
    E       AssertionError: ('checks unshown', {'refusals': ["train --begin --by person lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]})
    E       assert (1, None) == (0, 'begun')
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff
    E       AssertionError: ('bring-up', {'refusals': ["train --begin --by person lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"]})
    E       assert (1, None) == (0, 'begun')
    E
    E         At index 0 diff: 1 != 0
    E         Use -v to get more diff

### Call 27

Command:
    python3 - <<'EOF'
    p='tests/test_train.py'
    s=open(p).read()
    a=s.index('def test_a_begin_refused_before_its_train_leaves_the_answer(')
    b=s.index('def test_a_begin_that_cant_mark_its_answer_refuses(')
    seg=s[a:b]
    seg=seg.replace('''    tmp_path, capsys, monkeypatch, case
    ) -> None:''','''    tmp_path, capsys, case
    ) -> None:''',1)
    seg=seg.replace('''    begin = {"begin": names[:2], "by": "person"}
    ''','''    begin = {"begin": names[:2], "by": "person"}
        # The stand-ins for this begin alone, undone before the second.
        monkeypatch = pytest.MonkeyPatch()
    ''',1)
    seg=seg.replace('''        _unpulled(monkeypatch)''','''        _unpulled(monkeypatch)''')
    seg=seg.replace('''    code, out = _run(capsys, factory.train.cmd_train, root, **begin)
        assert code == 1 and out["refusals"], out
    ''','''    try:
            code, out = _run(capsys, factory.train.cmd_train, root, **begin)
        finally:
            monkeypatch.undo()
        assert code == 1 and out["refusals"], out
    ''')
    seg=seg.replace('''    assert "train_began" not in _record_json(root), (case, _record_json(root))
        monkeypatch.undo()
    ''','''    assert "train_began" not in _record_json(root), (case, _record_json(root))
    ''')
    s=s[:a]+seg+s[b:]
    open(p,'w').write(s)
    EOF
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "answer or used or mark" tests/test_land_direct_train.py::test_way_direct_refuses_an_answer_already_used tests/test_land_direct_train.py::test_only_a_direct_train_records_its_way tests/test_land_question.py::test_a_marked_record_still_says_what_changed tests/test_land_question.py::test_asking_again_writes_an_unused_record 2>&1 | grep -E "^(FAILED|ERROR|E  )|passed|failed" | cut -c1-400 | head -40
Exit: 0
Stages: 0 0 0 0
Output:
    109 passed, 6 deselected in 184.52s (0:03:04)

### Call 28

Command:
    timeout 600 uv run --group dev pytest -q -p no:randomly "tests/test_train.py::test_a_persons_answer_begins_one_train" tests/test_train.py::test_a_used_record_covers_no_change 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-250 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: not ready to land: 001-aa
    E       assert ('the answer to the last landing question was already used' in 'not ready to land: 001-aa')
    E       AssertionError: {'state': 'begun', 'order': ['002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert 0 == 1
    E       AssertionError: {'state': 'begun', 'order': ['003-cc'], 'by': 'person', 'base': 'main', ...}
    E       assert 0 == 1
    E       AssertionError: train --begin --by person lands only what its question asked about, and the last landing question didn't ask about 002: nothing moved. Ask again (/sdlc-factory:land)
    E       assert ('the answer to the last landing question was already used' in "train --begin --by person lands only what its question asked about, and the last landing question didn't ask about 002: nothing moved. Ask again (/sdlc-factory:l
    FAILED tests/test_train.py::test_a_persons_answer_begins_one_train[landed] - ...
    FAILED tests/test_train.py::test_a_persons_answer_begins_one_train[put back]
    FAILED tests/test_train.py::test_a_persons_answer_begins_one_train[left out]
    FAILED tests/test_train.py::test_a_used_record_covers_no_change - AssertionEr...
    4 failed in 10.11s

### Call 29

Command:
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_land_direct_train.py::test_way_direct_refuses_an_answer_already_used 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-250 | head -20
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed in 4.01s

### Call 30

Command:
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_land_direct_train.py::test_way_direct_refuses_an_answer_already_used 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-300 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'refusals': ["--way direct follows a landing question that offered `yes, land directly` for each change named, and the one recorded didn't: ask again (/sdlc-factory:land)"]}
    E       assert ['--way direc...actory:land)'] == ['train --beg...actory:land)']
    E
    E         At index 0 diff: "--way direct follows a landing question that offered `yes, land directly` for each change named, and the one recorded didn't: ask again (/sdlc-factory:land)" != "train --begin --by person lands once on its questi
    E         Use -v to get more diff
    FAILED tests/test_land_direct_train.py::test_way_direct_refuses_an_answer_already_used
    1 failed in 1.33s

### Call 31

Command:
    timeout 600 uv run --group dev pytest -q -p no:randomly "tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-250 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: ('bring-up', {'asked': '2027-01-01T10:00:00Z', 'batch': ['001-aa', '002-bb', '009-gone'], 'changes': {'001-aa': {'aske...2-bb']}, '009-gone': {'asked': '2027-01-01T10:00:00Z', 'lines': ['009-gone']}}, 'train_began':
    E       assert 'train_began' not in {'asked': '2027-01-01T10:00:00Z', 'batch': ['001-aa', '002-bb', '009-gone'], 'changes': {'001-aa': {'asked': '2027-01-...02-bb']}, '009-gone': {'asked': '2027-01-01T10:00:00Z', 'lines': ['009-gone']}}, 't
    E        +  where {'asked': '2027-01-01T10:00:00Z', 'batch': ['001-aa', '002-bb', '009-gone'], 'changes': {'001-aa': {'asked': '2027-01-...02-bb']}, '009-gone': {'asked': '2027-01-01T10:00:00Z', 'lines': ['009-gone']}}, 'train_began': '2027
    E           AssertionError: 001-aa: couldn't be brought up: bring it up to date with /sdlc:ship 001 from its worktree or sdlc.py resolve; then /sdlc-factory:land 001 002-bb: couldn't be brought up: bring it up to date with /sdlc:ship 002 fr
    E           assert ('now reads as used' in "001-aa: couldn't be brought up: bring it up to date with /sdlc:ship 001 from its worktree or sdlc.py resolve; then /s... brought up: bring it up to date with /sdlc:ship 002 from its worktree or sd
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[bring-up]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[undo fails]
    2 failed, 7 passed in 3.76s

### Call 32

Command:
    timeout 600 uv run --group dev pytest -q -p no:randomly "tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-160 | grep -v "^E  " | head -20
Exit: 0
Stages: 1 0 0 0 0
Output:
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[not ready]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[impact]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[pr-check]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[direct unoffered]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[cases unseen]
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[checks unshown]
    6 failed, 3 passed in 3.88s

### Call 33

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    brk='''    if by == "person":
            _r = factory.landing.read_shown(main)[0]
            factory.landing.mark_shown(main, _r["asked"], "EARLY")
    '''
    assert brk in s
    s=s.replace(brk,'')
    s=s.replace('''    state, records = factory.read_train(main), factory.run_records
    ''','''    if by == "person":
            _r = factory.landing.read_shown(main)[0]
            factory.landing.mark_shown(main, _r["asked"], "EARLY")
        state, records = factory.read_train(main), factory.run_records
    ''',1)
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:randomly "tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[under way]" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200 | head
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: ('under way', {'asked': '2027-01-01T10:00:00Z', 'batch': ['001-aa', '002-bb', '009-gone'], 'changes': {'001-aa': {'ask..., 'lines': ['002-bb']}, '009-gone': {'asked': '2027-01-
    E       assert 'train_began' not in {'asked': '2027-01-01T10:00:00Z', 'batch': ['001-aa', '002-bb', '009-gone'], 'changes': {'001-aa': {'asked': '2027-01-...', 'lines': ['002-bb']}, '009-gone': {'aske
    E        +  where {'asked': '2027-01-01T10:00:00Z', 'batch': ['001-aa', '002-bb', '009-gone'], 'changes': {'001-aa': {'asked': '2027-01-...', 'lines': ['002-bb']}, '009-gone': {'asked': '2027-01-01T10
    FAILED tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer[under way]
    1 failed in 10.69s

### Call 34

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    brk='''    if by == "person":
            _r = factory.landing.read_shown(main)[0]
            factory.landing.mark_shown(main, _r["asked"], "EARLY")
    '''
    assert brk in s
    s=s.replace(brk,'')
    open(p,'w').write(s)
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/scripts/landing.py |  37 +++++-
     plugins/factory/scripts/train.py   |  37 +++++-
     tests/test_land_direct_train.py    |  30 +++++
     tests/test_land_question.py        |  47 +++++++
     tests/test_train.py                | 262 +++++++++++++++++++++++++++++++++++++
     tests/train_driver.py              |   5 +-
     6 files changed, 410 insertions(+), 8 deletions(-)

### Call 35

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    s=s.replace('''    if record["asked"] != asked:
            return (f"a newer''','''    if False:
            return (f"a newer''')
    s=s.replace('''    except OSError as e:
            return f"the landing question's record ({LAND_SHOWN}) couldn't be marked: {e}"''','''    except OSError as e:
            return None''')
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:randomly "tests/test_train.py::test_a_begin_that_cant_mark_its_answer_refuses" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200 | head
Exit: 0
Stages: 1 0 0 0
Output:
            and moves no branch, the record left as the failed mark found it."""
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert 0 == 1
            and moves no branch, the record left as the failed mark found it."""
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert 0 == 1
    FAILED tests/test_train.py::test_a_begin_that_cant_mark_its_answer_refuses[write fails]
    FAILED tests/test_train.py::test_a_begin_that_cant_mark_its_answer_refuses[rewritten]
    2 failed, 1 passed in 2.27s

### Call 36

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    s=s.replace('''    if False:
            return (f"a newer''','''    if record["asked"] != asked:
            return (f"a newer''')
    s=s.replace('''    except OSError as e:
            return None''','''    except OSError as e:
            return f"the landing question's record ({LAND_SHOWN}) couldn't be marked: {e}"''')
    open(p,'w').write(s)
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    old='''    if marked and (why := factory.landing.mark_shown(main, asked, state["began"])):'''
    assert old in s
    s=s.replace(old,'''    if marked and (why := factory.landing.mark_shown(main, asked, state["began"])) and False:''')
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:randomly "tests/test_train.py::test_a_begin_that_cant_mark_its_answer_refuses[gone]" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
            and moves no branch, the record left as the failed mark found it."""
    E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    E       assert 0 == 1
    FAILED tests/test_train.py::test_a_begin_that_cant_mark_its_answer_refuses[gone]

### Call 37

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    s=s.replace('''state["began"])) and False:''','''state["began"])):''')
    old='''    marked, asked = by == "person" and bool(moving), (shown or {}).get("asked")'''
    assert old in s
    s=s.replace(old,'''    marked, asked = by in ("person", "auto") and bool(moving), (shown or {}).get("asked")''')
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:randomly "tests/test_train.py::test_a_used_answer_holds_no_train_up" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200 | head -6
Exit: 0
Stages: 1 0 0 0
Output:
    E       assert b'{\n  "asked...02:16:38Z"\n}' == b'{\n  "asked...02:16:30Z"\n}'
    E
    E         At index 345 diff: b'8' != b'0'
    E         Use -v to get more diff
    FAILED tests/test_train.py::test_a_used_answer_holds_no_train_up - assert b'{...
    1 failed in 8.39s

### Call 38

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/train.py'
    s=open(p).read()
    s=s.replace('''    marked, asked = by in ("person", "auto") and bool(moving)''','''    marked, asked = by == "person" and bool(moving)''')
    open(p,'w').write(s)
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    return record is not None and record.get("train_began") is not None'''
    assert old in s
    s=s.replace(old,'''    return record is not None and bool(record.get("train_began"))''')
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:randomly "tests/test_train.py::test_any_mark_reads_as_used" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200 | grep -v "^E " | head -8
Exit: 0
Stages: 1 0 0 0 0
Output:
    FAILED tests/test_train.py::test_any_mark_reads_as_used[-True] - AssertionErr...
    FAILED tests/test_train.py::test_any_mark_reads_as_used[False-True] - Asserti...
    FAILED tests/test_train.py::test_any_mark_reads_as_used[0-True] - AssertionEr...
    FAILED tests/test_train.py::test_any_mark_reads_as_used[mark8-True] - Asserti...
    4 failed, 6 passed in 3.65s

### Call 39

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    s=s.replace('''    return record is not None and bool(record.get("train_began"))''','''    return record is not None and record.get("train_began") is not None''')
    old='''    new = {"asked": now, "batch": names, "changes": {**kept, **asked}}'''
    assert old in s
    s=s.replace(old,'''    new = {"asked": now, "batch": names, "changes": {**kept, **asked}, **{k: v for k, v in (record or {}).items() if k == "train_began"}}''')
    old2='''    if not shaped:
            return None, (
                f"{LAND_SHOWN} isn't'''
    assert old2 in s
    s=s.replace(old2,'''    if not shaped or "train_began" in record:
            return None, (
                f"{LAND_SHOWN} isn't''')
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_land_question.py::test_a_marked_record_still_says_what_changed tests/test_land_question.py::test_asking_again_writes_an_unused_record 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200 | head -8
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: None
    E       assert (None is not None)
    E       AssertionError: assert False
    E        +  where False = <function shown_used at 0x107b4f4c0>(None)
    E        +    where <function shown_used at 0x107b4f4c0> = <module 'factory_landing' from '<path-to-clone>/.claude/worktrees/843-one-yes-one-landing/plugins/factory/scripts/lan
    E        +      where <module 'factory_landing' from '<path-to-clone>/.claude/worktrees/843-one-yes-one-landing/plugins/factory/scripts/landing.py'> = factory.landing
    FAILED tests/test_land_question.py::test_a_marked_record_still_says_what_changed
    FAILED tests/test_land_question.py::test_asking_again_writes_an_unused_record

### Call 40

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    s=s.replace('''    if not shaped or "train_began" in record:''','''    if not shaped:''')
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_land_question.py::test_asking_again_writes_an_unused_record 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'asked': '2027-01-02T02:17:05Z', 'batch': ['001-again'], 'changes': {'001-again': {'asked': '2027-01-02T02:17:05Z', '...h behaviour review passed round 1)'], 'checks_sha': Non
    E       assert ('train_began' not in {'asked': '2027-01-02T02:17:05Z', 'batch': ['001-again'], 'changes': {'001-again': {'asked': '2027-01-02T02:17:05Z', '...h behaviour review passed round 1)'], 'che
    FAILED tests/test_land_question.py::test_asking_again_writes_an_unused_record
    1 failed in 1.37s

### Call 41

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    s=s.replace('''    new = {"asked": now, "batch": names, "changes": {**kept, **asked}, **{k: v for k, v in (record or {}).items() if k == "train_began"}}''','''    new = {"asked": now, "batch": names, "changes": {**kept, **asked}}''')
    open(p,'w').write(s)
    EOF
    git diff plugins/factory/scripts/ | grep -nE "EARLY|False and|and False|if False" ; timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "answer or used or mark" tests/test_land_direct_train.py::test_way_direct_refuses_an_answer_already_used tests/test_land_direct_train.py::test_only_a_direct_train_records_its_way tests/test_land_question.py::test_a_marked_record_still_says_what_changed tests/test_land_question.py::test_asking_again_writes_an_unused_record 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .....................................                                    [100%]
    109 passed, 6 deselected in 170.20s (0:02:50)

### Call 42

Command:
    cd <path-to-clone>/.claude/worktrees/843-one-yes-one-landing/plugins/factory/scripts && grep -n "def write_summary" autopilot.py && sed -n "$(grep -n 'def write_summary' autopilot.py | cut -d: -f1),+95p" autopilot.py; sed -n 4210,4260p train.py; grep -n "UNCHECKED_HEAD\|SHOWN_HEAD\|NOTES_HEADS" landing.py | head
Exit: 0
Output:
                "way_on": way_on, "waiting": True}  # fmt: skip


    def commit_notes(tree: Path, commit: str) -> dict:
        """The approver's notes landing commit `commit` carries, as `landing.land_message()` wrote them
        (831 R8): `{shown, unchecked}`, each its paragraph's items in order, [] for a paragraph it
        hasn't. Read from the message, so a `decision.md` changed since, or an amend, never differs
        from what the commit says; a message git won't give reads as none."""
        message = factory._git(tree, "log", "-1", "--format=%B", commit) or ""
        found: dict[str, list[str]] = {"shown": [], "unchecked": []}
        for paragraph in message.split("\n\n"):
            head, *items = paragraph.strip().splitlines() or [""]
            if key := factory.landing.NOTES_HEADS.get(head):
                found[key] = [i.removeprefix("- ") for i in items]
        return found

    3174:UNCHECKED_HEAD = "Approver's notes on what went unchecked:"
    3175:SHOWN_HEAD = "Approver's notes:"
    3176:NOTES_HEADS = {UNCHECKED_HEAD: "unchecked", SHOWN_HEAD: "shown"}
    3258:                        (UNCHECKED_HEAD, unchecked), (SHOWN_HEAD, shown),

### Call 43

Command:
    cd <path-to-clone>/.claude/worktrees/843-one-yes-one-landing && grep -n "^def closes" -A30 plugins/factory/scripts/factory.py | head -40; grep -n "write_summary\|def _placeholders" tests/test_autopilot.py plugins/factory/scripts/factory.py | head -20
Exit: 0
Stages: 0 0
Output:
    14674-        for line in body.splitlines():
    14675-            if m := TRAILER_RE.match(line.strip()):
    14676-                if m.group(1) == "Base":
    14677-                    rec["base"] = m.group(2).strip() or None
    14678-                else:
    14679-                    bug, fields = _words(m.group(2))
    14680-                    if bug:
    14681-                        fixed.append({"id": bug, **fields})
    14682-        by_name.setdefault(name, rec)
    14683-    return by_name, fixed
    14684-
    14685-
    14686-@memo_call
    14687-def cmd_escapes(root: Path, limit: int) -> int:
    14688-    """The bugs that escaped a review and the change each came in with, newest reported first: the
    14689-    fixed ones from `Sdlc-Fixes`, the open ones from the register. Each with the diff to replay:
    tests/test_autopilot.py:3733:        text = ap.write_summary(root, state).read_text(encoding="utf-8")
    tests/test_autopilot.py:3773:    text = ap.write_summary(root, state).read_text(encoding="utf-8")
    tests/test_autopilot.py:3783:    text = ap.write_summary(root, state).read_text(encoding="utf-8")
    plugins/factory/scripts/factory.py:7386:def _placeholders(text: str, root: Path) -> str:

### Call 44

Command:
    sed -n 3690,3800p tests/test_autopilot.py; sed -n 7386,7405p plugins/factory/scripts/factory.py; grep -n "def train_ran\|def train_wait\|def landed_meanwhile" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        that order, so a checkout under the home directory reads `<path-to-clone>/…`, never
        `<home>/…`, and a home under the temp directory `<home>/…`. Each path is matched as given and
        resolved (macOS prints `/private/var` for `/var`), and in its POSIX form too, only as a whole
        path: never inside a longer one, so `/tmp` leaves `/var/tmp` and `/tmpfoo` as they are. Then
        the login name, where no letter or digit borders it inside a path a mark begins, is
        `USER_MARK`, and never in prose, where a short name can be an ordinary word. Last, each shape
        the repo's scan refuses, its local terms included, is its placeholder (`_defused()`). Git
        names the main checkout resolved, so right after it, before `root`, each other absolute path
        that resolves under it, through a symlink, is marked too (`_through_links()`, 305)."""
        checkouts = _all_checkouts(root)
        main = checkouts[0] if checkouts else root
        text = run_records._through_links(run_records._marked(text, main, run_records.CLONE_MARK), main)
        text = run_records._marked(text, root, run_records.CLONE_MARK)
        for path, mark in (
            (Path.home(), run_records.HOME_MARK),
            (Path(tempfile.gettempdir()), run_records.TMP_MARK),
        ):
    1768:def train_ran(
    1817:def train_wait(main: Path, state: dict) -> dict:
    2030:def landed_meanwhile(main: Path, state: dict) -> None:

### Call 45

Command:
    sed -n 1768,1870p plugins/factory/scripts/autopilot.py; sed -n 2030,2075p plugins/factory/scripts/autopilot.py; grep -n "\"landed\"" plugins/factory/scripts/autopilot.py | head -20
Exit: 0
Stages: 0 0
Output:
            # other train begins meanwhile (555 R20); never once a budget is spent (729).
    136:PLACES = ("waiting", "spec", "start", "building", "ready", "proposed", "landed", "held")
    1658:        return {"held": held, "landed": [], "results": results, "kinds": kinds}
    1661:        return {"held": held, "landed": [], "results": results, "kinds": kinds}
    1667:                "landed": [], "results": results, "kinds": kinds}  # fmt: skip
    1682:        return {"held": held, "landed": [], "results": results, "kinds": kinds}
    1717:        return {"held": held, "landed": [], "results": results, "kinds": {}}
    1728:        return {"held": held, "landed": [], "results": results, "kinds": kinds}
    1781:    landed = list(run_out.get("landed") or [])
    1807:    got = {"held": held, "landed": landed, "results": results, "kinds": kinds,
    2004:    for name in got["landed"]:
    2026:    mine.update(place="landed", signals=signals, pr=None, stacked=stacked,
    2064:    gone = ("landed", "held", "proposed")  # a proposal waits on GitHub, never on a build slot
    2298:        if mine.get("place") not in ("landed", "held") and factory.busy_live(main, name)
    2446:        "landed": by_place["landed"],
    2449:                      if m["place"] not in ("landed", "held", "proposed")},  # fmt: skip
    2508:    for name in data["landed"]:
    2513:    lines += ["- nothing"] if not data["landed"] else []
    2554:    for name in data["landed"]:
    2557:    lines += ["- nothing landed"] if not data["landed"] else []

### Call 46

Command:
    sed -n 1985,2030p plugins/factory/scripts/autopilot.py; grep -n "landed_meanwhile\|train_wait(\|train_ran(" tests/test_autopilot.py | head -20
Exit: 0
Stages: 0 0
Output:
                stacked = mine.get("stacked") if mine.get("place") == "proposed" else got.get("stacked")
                mine.update(place="proposed", signals=got["kinds"].get(name) or [], pr=pr or None,
                            stacked=bool(stacked))  # fmt: skip
        state["train_read"] = _stamp() if got.get("proposed") else None
        if got.get("cancelled") and not budget:
            state["cancel"] = True
        if got.get("deploy_stop") and not state.get("deploy_stop"):
            state["deploy_stop"] = got["deploy_stop"]


    def landed(main: Path, name: str, mine: dict, signals: list, stacked: bool) -> None:
        """Change `name` placed `landed`, its cost the higher of the figure kept and its own
        commit's (729)."""
        usd = round(max(change_usd(mine, name), landed_usd(main, name)), 4)
        mine.update(place="landed", signals=signals, pr=None, stacked=stacked,
                    pushed=pushed(main, name), usd=usd)  # fmt: skip


    def landed_meanwhile(main: Path, state: dict) -> None:
    4840:    got = ap.train_ran(tmp_path, [a, b])

### Call 47

Command:
    sed -n 4800,4960p tests/test_autopilot.py; grep -n "^def _repo\|^def _common\|^def _config\|^def _close\|Close " tests/test_autopilot.py | head -20
Exit: 0
Stages: 0 0
Output:
        code, out = _loop(root, capsys)
        assert code == 0, out
        assert "009-theirs" in out["reason"] and "/sdlc-factory:land" in out["reason"], out
        assert paused and not steps.ran("train") and not steps.ran("land-check"), steps.log
        name, mine, _ = _only(root)
        assert mine["place"] == "ready", mine


    def test_a_change_landed_during_a_crash_counts_as_landed(tmp_path, monkeypatch) -> None:
        """729: a `ready` change whose `Close` commit is on the base branch is placed `landed` before
        any landing, and no train begins for it."""
        root = _repo(tmp_path)
        a = "001-aa"
    50:def _common(root: Path) -> Path:
    244:def _config(**over) -> dict:
    1492:def _repo(tmp_path: Path, toml: str = ENABLED) -> Path:
    1595:                _git(self.main, "commit", "-q", "--allow-empty", "-m", f"Close {name}")
    3152:    assert f"Close {name}" in line, line
    4458:            _git(root, "commit", "-q", "--allow-empty", "-m", f"Close {name}")
    4713:    _git(root, "commit", "-qm", f"Close {name}")

### Call 48

Command:
    sed -n 4960,4990p tests/test_autopilot.py; sed -n 1492,1510p tests/test_autopilot.py; sed -n 3225,3265p plugins/factory/scripts/landing.py
Exit: 0
Output:
        recover = [f"- {recover_item(subject, way)}" for subject, way in read_proposals(folder)[1]]
        retired = [f"- {n}: taken in by {folder.name}" for n in nits]
        # The approver's notes (831 R7), from `decision.md`, so a rerun's is the same.
        unchecked = [f"- {s}" for s in decision_unchecked(folder)]
        shown = [f"- {s}" for s in decision_shown(folder)]
        # The agents' findings the person's yes ticked (479 R9), from the ledger, so a rerun's is the
        # same; one answered in decide is the person's own reading, already in the ledger.
        seen = [f"- {d['id']} ({d['source']}): {d['text']}" for d in factory.read_ledger(folder)
                if d["kind"] == "finding" and d["decided_by"] == "person"
                and d["answer"] == SEEN_AT_LANDING]  # fmt: skip
        for head, lines in (("Retired nits:", retired), ("Carried forward:", carried),
                            ("Dropped:", dropped), ("How to recover:", recover),
                            (UNCHECKED_HEAD, unchecked), (SHOWN_HEAD, shown),
                            ("Findings seen:", seen)):  # fmt: skip
            if lines:
                paragraphs.append("\n".join([head, *lines]))
        landed = f"{factory.run_records.LANDED}: by={by}"
        if joined:
            landed += " joined=mid-train"
        if persons:

### Call 49

Command:
    grep -n "def _landed_on_main" -A22 tests/test_autopilot.py; grep -n "^def summary" -A40 plugins/factory/scripts/autopilot.py | grep -n "landed\|by_place\|def \|changes" | head
Exit: 0
Stages: 0 0 0
Output:
    4718-    lands is read again from its own commit's `runs/costs.jsonl`, the higher figure kept; with
    4719-    both folders gone, two $15 changes reach a $20 cap, and the summary counts them."""
    4720-    root = _repo(tmp_path)
    4721-    gone = tmp_path / "gone"
    4722-    a, b = "001-aa", "002-bb"
    4723-    trees = {n: gone / n for n in (a, b)}
    4724-    for name, tree in trees.items():
    4725-        _costs(tree / ".sdlc" / "work" / name, 12.0)
    4726-    state = {"id": "20261230T010000Z", "started": ap._stamp(),
    4727-             "bounds": {"usd": 20.0, "hours": 4.0}, "calls": [],
    1:2434:def summary(main: Path, state: dict) -> dict:
    5:2438-    landed change's signals, and how the register moved."""
    6:2439-    changes = state.get("changes") or {}
    7:2440-    by_place = {p: [n for n, m in changes.items() if m["place"] == p] for p in PLACES}
    13:2446-        "landed": by_place["landed"],
    14:2447-        "proposed": {n: changes[n].get("pr") or {} for n in by_place["proposed"]},
    15:2448-        "in_flight": {n: m["place"] for n, m in changes.items()
    16:2449-                      if m["place"] not in ("landed", "held", "proposed")},  # fmt: skip
    17:2450-        "held": {n: m.get("why") for n, m in changes.items() if m["place"] == "held"},
    31:2464-def plan_lines(plans: list[dict]) -> list[str]:

### Call 50

Command:
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "notes_are_unread or landed_change_s_notes" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-250 | head
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: ['- 001-aa: its commit a320e40', '- 002-bb: its commit f3ad824', '- 003-cc: its commit 5c50a53']
    E       assert ['- 001-aa: i...mmit 5c50a53'] == ['- 001-aa: i...e>/logs', ...]
    E
    E         At index 1 diff: '- 002-bb: its commit f3ad824' != "  - Approver's notes on what went unchecked:"
    E         Right contains 10 more items, first extra item: "  - Approver's notes:"
    E         Use -v to get more diff
    E       AssertionError: ['- 001-aa: its commit 4807c02', '- 002-bb: its commit unknown']
    E       assert ['- 001-aa: i...mmit unknown'] == ['- 001-aa: i...notes unread']
    E
    E         At index 1 diff: '- 002-bb: its commit unknown' != "- 002-bb: its commit unknown; its approver's notes unread"

### Call 51

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "summary" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-250 | head
Exit: 0
Stages: 0 0 0 0
Output:
    5 passed, 237 deselected in 0.78s

### Call 52

Command:
    p=plugins/factory/scripts/autopilot.py; cp $p /tmp/843-autopilot.py.bak && python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    s=s.replace('''        for head, key in ((factory.landing.UNCHECKED_HEAD, "unchecked"),
                              (factory.landing.SHOWN_HEAD, "shown")):  # fmt: skip''','''        for head, key in ((factory.landing.SHOWN_HEAD, "shown"),
                              (factory.landing.UNCHECKED_HEAD, "unchecked")):  # fmt: skip''')
    s=s.replace('''        unread = "" if rec else NOTES_UNREAD''','''        unread = ""''')
    open(p,'w').write(s)
    EOF
    timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "notes_are_unread or landed_change_s_notes" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200 | head -12
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: ['- 001-aa: its commit bd2e82b', "  - Approver's notes:", '    - it reads flat', '    - the log sits in <path-to-clone>/logs', "  - Approver's notes on what went unchecked:", '
    E       assert ['- 001-aa: i...checked', ...] == ['- 001-aa: i...e>/logs', ...]
    E
    E         At index 1 diff: "  - Approver's notes:" != "  - Approver's notes on what went unchecked:"
    E         Use -v to get more diff
    E       AssertionError: ['- 001-aa: its commit 394c1c8', '- 002-bb: its commit unknown']
    E       assert ['- 001-aa: i...mmit unknown'] == ['- 001-aa: i...notes unread']
    E
    E         At index 1 diff: '- 002-bb: its commit unknown' != "- 002-bb: its commit unknown; its approver's notes unread"
    E         Use -v to get more diff
    FAILED tests/test_autopilot.py::test_the_summary_lists_each_landed_change_s_notes
    FAILED tests/test_autopilot.py::test_the_summary_says_when_a_change_s_notes_are_unread

### Call 53

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    s=s.replace('''        for head, key in ((factory.landing.SHOWN_HEAD, "shown"),
                              (factory.landing.UNCHECKED_HEAD, "unchecked")):  # fmt: skip''','''        for head, key in ((factory.landing.UNCHECKED_HEAD, "unchecked"),
                              (factory.landing.SHOWN_HEAD, "shown")):  # fmt: skip''')
    s=s.replace('''        unread = ""
    ''','''        unread = "" if rec else NOTES_UNREAD
    ''')
    s=s.replace('''    text = factory._placeholders("\\n".join(lines), main)''','''    text = "\\n".join(lines)''')
    open(p,'w').write(s)
    EOF
    diff /tmp/843-autopilot.py.bak plugins/factory/scripts/autopilot.py; rm /tmp/843-autopilot.py.bak; timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "landed_change_s_notes" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200 | head -6
Exit: 0
Stages: 1 0 0 0
Output:
    2572c2572
    <     text = factory._placeholders("\n".join(lines), main)
    ---
    >     text = "\n".join(lines)
    E       AssertionError: ['- 001-aa: its commit 8af624f', "  - Approver's notes on what went unchecked:", '    - the drafts page went unchecked...rs/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-jafael
    E       assert ['- 001-aa: i...in/logs', ...] == ['- 001-aa: i...e>/logs', ...]
    E
    E         At index 5 diff: '    - the log sits in <tmp>/pytest-of-<user>/pytest-9539/test_the_summary_lists_each_la0/main/logs' != '    - the log
    E         Use -v to get more diff
    FAILED tests/test_autopilot.py::test_the_summary_lists_each_landed_change_s_notes

### Call 54

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/autopilot.py'
    s=open(p).read()
    s=s.replace('''    text = "\\n".join(lines)''','''    text = factory._placeholders("\\n".join(lines), main)''')
    open(p,'w').write(s)
    EOF
    git diff plugins/factory/scripts/autopilot.py | head -50; timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "summary" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    +    base = factory._base(main) if data["landed"] else None
    +    closed = factory.closes(main, base)[0] if base else {}
         for name in data["landed"]:
    -        base = factory._base(main)
    -        rec = factory.closes(main, base)[0].get(name) if base else None
    +        rec = closed.get(name)
    +        unread = "" if rec else NOTES_UNREAD
             lines.append(f"- {name}: its commit {rec['commit'][:7] if rec else 'unknown'}"
    -                     f"{', pushed' if changes[name].get('pushed') else ''}")  # fmt: skip
    +                     f"{', pushed' if changes[name].get('pushed') else ''}{unread}")  # fmt: skip
    +        # The approver's notes its commit carries (843 R10), the unchecked first.
    +        notes = factory.train.commit_notes(main, rec["commit"]) if rec else {}
    +        for head, key in ((factory.landing.UNCHECKED_HEAD, "unchecked"),
    +                          (factory.landing.SHOWN_HEAD, "shown")):  # fmt: skip
    +            if notes.get(key):
    +                lines += [f"  - {head}", *(f"    - {n}" for n in notes[key])]
         lines += ["- nothing"] if not data["landed"] else []
         if data["proposed"]:
             # The train is left under way, each change waiting on GitHub (555 R20).
    5 passed, 237 deselected in 0.79s

### Call 55

Command:
    cd <path-to-clone>/.claude/worktrees/843-one-yes-one-landing/plugins/factory/scripts && grep -n "def _ship_args\|BEFORE_SAID\|BEFORE_WAY\|UNSNAPPED\|def unmade_said\|def round_owners" landing.py factory.py | head -30
Exit: 0
Stages: 0 0
Output:
    landing.py:97:UNSNAPPED = (
    landing.py:3808:def _ship_args(
    landing.py:3843:        return [], why, UNSNAPPED
    landing.py:3848:        return [], why, UNSNAPPED
    landing.py:3966:BEFORE_SAID = "there before patch round {k} opened, and changed by it"
    landing.py:3967:BEFORE_WAY = (
    landing.py:3980:def unmade_said(
    landing.py:4005:        f"{BEFORE_SAID.format(k=k)}: {', '.join(named)}: {BEFORE_WAY}{then}"

### Call 56

Command:
    sed -n 90,110p landing.py; sed -n 3800,3870p landing.py; sed -n 3955,4012p landing.py
Exit: 0
Output:
        after, before = read.get("after", {}), read.get("before", {})
        by_round: dict[tuple[int, str], list[str]] = {}
        opened: dict[int, list[str]] = {}
        for p in paths:
            if p in after:
                by_round.setdefault(after[p], []).append(p)
            elif p in before:
                opened.setdefault(before[p], []).append(p)
        said = [
            f"{AFTER_SAID.format(k=k)}: {', '.join(named)}: put each back as that round left it, "
            f"in tree {tree}{then}"
            for (k, tree), named in sorted(by_round.items())
        ]
        said += [
            f"{BEFORE_SAID.format(k=k)}: {', '.join(named)}: {BEFORE_WAY}{then}"
            for k, named in sorted(opened.items())
        ]
        if rest := [p for p in paths if p not in after and p not in before]:
            said.append(f"{UNMADE_SAID}: {', '.join(rest)}: remove each{then}")
        return said

### Call 57

Command:
    cd <path-to-clone>/.claude/worktrees/843-one-yes-one-landing && grep -n "def test_a_file_there_before_a_round_opened_is_none_of_its" tests/test_land_base.py && sed -n "$(grep -n 'def test_a_file_there_before_a_round_opened_is_none_of_its' tests/test_land_base.py | cut -d: -f1),+75p" tests/test_land_base.py
Exit: 0
Output:
    def test_a_file_there_before_a_round_removed_inside_the_next_is_refused_again(
        tmp_path, capsys
    ) -> None:
        """828: the words' way out holds only before the next round opens. A round that opens with the
        file still there records it as there before it (`UNTRACKED:`), so removing it inside that
        round and writing it back leaves it none of the round's: refused again in the same words,
        still by round 1, the round that changed it, nothing staged."""
        root = _repo(tmp_path)
        tree, folder = _landed(root, "late", capsys)
        (tree / "scratch.txt").write_text("mine\n", encoding="utf-8", newline="\n")
        _kind_round(tree, 1, "done", {"scratch.txt": "mine, by the round\n"})
        _open_round(tree, 2)
        assert "UNTRACKED: scratch.txt" in factory.patch_path(folder, 2, "ask").read_text("utf-8")
        (tree / "scratch.txt").unlink()
        (tree / "scratch.txt").write_text("mine, by the round\n", encoding="utf-8", newline="\n")
        _end_round(tree, 2, reviewed=False)
        _refused_as_it_was(tree, capsys, _before(1, "scratch.txt")[1])


    @needs_uv

### Call 58

Command:
    grep -n "^def _both\|^def _refusal\|^def _kind_round\|^def _landed\|^def _signals\|^def _refused_as_it_was" -A22 tests/test_land_base.py | head -150
Exit: 0
Stages: 0 0
Output:
    2877-    789; a person's `stop`, with its `STOP-TREE:` or, `stop-treeless`, as one recorded from 752 to
    2878-    788, its snapshot alone; a train's `train-stop`; or a paired upper round set `aside`, its files
    2879-    then put back by hand as it left them."""
    2880-    folder = _folder(tree)
    2881-    extra = TRAIN_ASK if kind in ("train-stop", "aside") else ""
    2882-    _open_round(tree, k, extra + ("PAIRED-BELOW: 009-low\n" if kind == "aside" else ""))
    2883-    for name, said in writes.items():
    2884-        (tree / name).write_text(said, encoding="utf-8", newline="\n")
    2885-    if kind == "aside":
    2886-        out, why = factory.train._set_aside(tree, folder, sorted(writes))
    2887-        assert out is not None, why
    2888-        assert not any((tree / name).exists() for name in writes), "the set-aside took them out"
    2889-        for name, said in writes.items():
    2890-            (tree / name).write_text(said, encoding="utf-8", newline="\n")
    2891-    elif kind == "train-stop":
    2892-        assert factory.patch_round.stop_train_round(tree, folder, "put back") is None
    2893-    else:
    2894-        _end_round(tree, k, "stop" if kind.startswith("stop") else "done", reviewed=False)
    2895-    if kind == "done-treeless":
    2896-        _treeless(tree, k)

### Call 59

Command:
    grep -n "^STRAY\|^UNSNAPPED\|STRAY =" -A3 tests/test_land_base.py tests/test_land.py tests/land_helpers.py | head; grep -n "def test_a_stray_there_as_a_patch_round_opened_is_refused\|def test_a_file_added_after_a_round_ended_unfinished_is_refused" tests/test_land.py
Exit: 0
Output:
    tests/test_land_base.py:2850:STRAY = "untracked outside the change's folder, not in the build's snapshot: {}"
    tests/test_land_base.py-2851-
    tests/test_land_base.py-2852-
    tests/test_land_base.py-2853-def _both(tmp_path: Path, capsys, slug: str) -> dict[str, tuple[Path, Path]]:
    2099:def test_a_stray_there_as_a_patch_round_opened_is_refused(tmp_path, capsys, when) -> None:
    2141:def test_a_file_added_after_a_round_ended_unfinished_is_refused(tmp_path, capsys, first) -> None:

### Call 60

Command:
    sed -n 2060,2200p tests/test_land.py
Exit: 0
Output:
        """752: a stopped round's snapshot is written and vouched, yet the round reads as stopped,
        never in `done_patches()`."""
        root = _repo(tmp_path)
        tree = _ready(root, "stopped", "stopped's one")
        folder = _folder(tree)
        _round(tree, 1, {"made.txt": "made\n"}, end=first)
        snap = factory.patch_path(folder, 1, "snapshot")
        assert factory.vouched(tree, folder, snap), snap
        assert "made.txt" in (factory.read_snapshot_file(snap) or {})
        assert factory.patch_state(tree, folder)["state"] == "stopped"
        assert factory.done_patches(tree, folder) == set()


    def test_a_stop_with_no_base_branch_is_recorded_alone(tmp_path, monkeypatch) -> None:
        """752: with no base branch to snapshot against, a stop is still recorded, with no snapshot,
        so the landing refuses what the round wrote rather than guesses."""
        root = _repo(tmp_path)
        tree = _ready(root, "baseless", "baseless' one")
        folder = _folder(tree)
        monkeypatch.setattr(factory, "_base", lambda root: None)

### Call 61

Command:
    grep -n "_ship_args(" plugins/factory/scripts/*.py; grep -n "UNSNAPPED\|\"plain\"" tests/test_land.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:3700:        flags, why, plain = _ship_args(root, folder, owners)
    plugins/factory/scripts/landing.py:3755:        flags, why, plain = _ship_args(root, folder, owners)
    plugins/factory/scripts/landing.py:3808:def _ship_args(
    plugins/factory/scripts/landing.py:5141:    (`_ship_args()`, `_amend_record()`, `round_edits.unmade_edits()`) passes the change's own
    plugins/factory/scripts/round_edits.py:5:outside the change folders, for every reader: the landing's first commit (`_ship_args()`,
    plugins/factory/scripts/round_edits.py:238:    landing takes in once its question has named it (`landing._ship_args()`, 828). [] for a build
    plugins/factory/scripts/round_edits.py:239:    still uncommitted (`stage: test`, or a commit that failed), whose edits `_ship_args()` reads,
    984:    plain = _ready(root, "plain", "plain's one")
    1035:    plain = _ready(root, "plain", "plain's one")
    1266:        capsys, factory.landing._close_stopped, tmp_path, folder, "raw close words", "plain"
    1269:    assert _land_step(folder)["problems"] == ["plain", "raw close words"]

### Call 62

Command:
    sed -n 3690,3765p plugins/factory/scripts/landing.py; grep -n "def _land_refused" -A25 plugins/factory/scripts/landing.py | head -35; grep -rn "UNSNAPPED" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    158-    locked = bool(GIT_LOCK_RE.search(why))
    159-    plain = LOCK_PLAIN if locked else plain
    160-    factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
    161-    if not locked:
    162-        factory.train._train_fail(root, folder, plain or why)
    163-    return factory.emit({**out, "state": "refused", "refusals": [why]}, 1)
    164-
    165-
    166-def forged_records(root: Path, folder: Path) -> list[str]:
    167-    """The records in change `folder` (`factory.RECORD_GLOBS`) the script didn't write
    168-    (`factory.vouched()`), as paths from the folder, sorted: what `land` refuses (199)."""
    169-    found = {p for pattern in factory.RECORD_GLOBS for p in folder.glob(pattern) if p.is_file()}
    170-    return sorted(
    171-        p.relative_to(folder).as_posix() for p in found if not factory.vouched(root, folder, p)
    172-    )
    173-
    174-
    175-def _land_gate_state(root: Path, folder: Path, n: int, settled: bool = False) -> dict | None:
    176-    """The gate on landing round `n`'s rebased change, as `_gate_state` reads a build's: None when
    tests/test_land_base.py:2767:        assert factory.landing.UNSNAPPED not in said, "no advice to remove the round's own file"

### Call 63

Command:
    grep -n "changed since its last review" plugins/factory/scripts/landing.py | head -5; grep -n "unreviewed=" plugins/factory/scripts/landing.py | head -5; sed -n 2750,2775p tests/test_land_base.py
Exit: 0
Output:
            entry = out["batch"][0]
            kinds = dict(zip(entry["signals"], entry["signal_kinds"], strict=True))
            assert kinds.get(factory.landing.ROUNDS_UNREAD) == "unreviewed", kinds
        head = _git(tree, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert code == 1 and out["refusals"], out
        assert _git(tree, "rev-parse", "HEAD") == head
        if where == "test":
            unread = "git couldn't read its worktree's status or a patch round's records"
            assert out["refusals"] == [unread], out
            said = "".join(p.read_text(encoding="utf-8") for p in folder.rglob("*.md"))
            assert factory.landing.UNSNAPPED not in said, "no advice to remove the round's own file"
            assert (tree / "kept.txt").is_file()


    def _owned_apart(root: Path, tree: Path, case: str) -> None:
        """Change `tree` (landed, `_landed()`) left with the edit `case` names, its rounds owning it
        not: an edit after a round to a file it never changed (R3), one to a path it changed (R4),
        or a stopped round's edit a later round took in (R6)."""
        _open_round(tree, 1)

### Call 64

Command:
    python3 - <<'EOF'
    p='tests/test_land_base.py'
    s=open(p).read()
    old='''    landing, in 733's words at a first landing and 780's on a put-back, nothing staged. 828: one
        the round changed is refused on a put-back in words that keep the round's edit, never
        `remove each`."""'''
    new='''    landing, in 733's words at a first landing and 780's on a put-back, nothing staged. 828: one
        the round changed is refused on a put-back in words that keep the round's edit, never
        `remove each`. 843 R14: at a first landing, one the round changed is refused naming the round,
        told to stage it to land it with the round's edit, or move it out to leave it out."""'''
    assert old in s; s=s.replace(old,new)
    old='''        refusal = _before(1, "scratch.txt")[1] if changes and where == "back" else None
    '''
    new='''        refusal = _before(1, "scratch.txt")[1] if changes and where == "back" else None
            refusal = _first_before(1, "scratch.txt") if changes and where == "test" else refusal
    '''
    assert old in s; s=s.replace(old,new)
    old='''@needs_uv
    def test_following_the_words_for_a_file_there_before_a_round_lands_it(tmp_path, capsys) -> None:'''
    new='''def _first_before(k: int, paths: str) -> str:
        """The first landing's refusal naming `paths`, there before patch round `k` opened and changed
        by it (843 R14)."""
        said = f"{factory.landing.BEFORE_SAID.format(k=k)}: {paths}"
        return f"{said}: {factory.landing.FIRST_BEFORE_WAY}, then rerun the landing"


    @needs_uv
    @pytest.mark.parametrize("way", ["stage", "move"])
    def test_following_the_first_landing_s_words_keeps_the_round_s_edit(tmp_path, capsys, way) -> None:
        """843 R15: at a first landing, a file there before round 1 opened that the round changed is
        refused in R14's words; followed, each way keeps the round's edit. Staged with `git add`, the
        next `land --by person` commits it as the round left it, the landing's signal naming it
        changed since its last review and its `Sdlc-Landed` line `unreviewed=1`; moved out of the
        worktree, the change lands without it, and the moved copy holds the round's edit."""
        root = _repo(tmp_path)
        tree = _ready(root, "first", "first's one")
        (tree / "scratch.txt").write_text("mine\\n", encoding="utf-8", newline="\\n")
        _kind_round(tree, 1, "done", {"scratch.txt": "mine, by the round\\n"})
        _refused_as_it_was(tree, capsys, _first_before(1, "scratch.txt"))
        moved = tmp_path / "scratch.txt"
        if way == "stage":
            _git(tree, "add", "--", "scratch.txt")
            signals, _ = _signals(root, capsys)
            assert "changed since its last review: scratch.txt" in signals, signals
        else:
            (tree / "scratch.txt").rename(moved)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        body = _git(tree, "log", "-1", "--format=%B", "HEAD")
        landed = next(ln for ln in body.splitlines() if ln.startswith("Sdlc-Landed:"))
        if way == "stage":
            assert _git(tree, "show", "HEAD:scratch.txt") == "mine, by the round"
            assert "unreviewed=1" in landed.split(), landed
        else:
            assert "scratch.txt" not in _git(tree, "ls-tree", "-r", "--name-only", "HEAD").split()
            assert moved.read_text(encoding="utf-8") == "mine, by the round\\n"


    @needs_uv
    def test_following_the_words_for_a_file_there_before_a_round_lands_it(tmp_path, capsys) -> None:'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)

    p='tests/test_land.py'
    s=open(p).read()
    old='''@needs_uv
    @pytest.mark.parametrize("first", ["done", "stop", "train-stop", "aside"])
    def test_a_file_an_earlier_patch_round_wrote_lands('''
    new='''def _before_round(tree: Path, *strays: str) -> Path:
        """Change `tree` with `scratch.txt` untracked before patch round 1 opened, which the round
        then changed, and each of `strays` untracked and none of the round's: its folder."""
        (tree / "scratch.txt").write_text("mine\\n", encoding="utf-8")
        for name in strays:
            (tree / name).write_text("stray\\n", encoding="utf-8")
        _round(tree, 1, {"scratch.txt": "mine, by the round\\n"})
        return _folder(tree)


    @needs_uv
    @pytest.mark.parametrize("snapshot", [True, False])
    def test_a_first_landing_names_a_file_a_patch_round_changed(tmp_path, capsys, snapshot) -> None:
        """843 R14: at a first landing, a file there before patch round 1 opened that the round
        changed is refused naming the round and the path, with the way that keeps the round's edit
        (`FIRST_BEFORE_WAY`), with or without a snapshot of the build round; the board's plain line
        gives the same way, and neither says `remove`. The landing stages nothing and leaves `stage:
        test`."""
        root = _repo(tmp_path)
        tree = _ready(root, "firsts", "firsts' one")
        folder = _before_round(tree)
        if not snapshot:
            factory.snapshot_path(folder, factory.build_round(folder)).unlink()
        owners = factory.round_edits.round_owners(tree, folder)
        assert owners["before"] == {"scratch.txt": 1}, owners
        flags, why, plain = factory.landing._ship_args(tree, folder, owners)
        said = factory.landing.BEFORE_SAID.format(k=1)
        assert why == f"{said}: scratch.txt: {factory.landing.FIRST_BEFORE_WAY}, then rerun the landing"
        assert plain == factory.landing.FIRST_BEFORE_PLAIN and flags == [], plain
        assert factory.landing.FIRST_BEFORE_WAY in plain, plain
        assert "remove" not in why and "remove" not in plain, (why, plain)
        index = _git(tree, "ls-files", "-s")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"], out["refusals"]) == (1, "refused", [why]), out
        assert _git(tree, "ls-files", "-s") == index, "nothing staged"
        assert "stage: test" in (folder / "intent.md").read_text(encoding="utf-8")


    @needs_uv
    @pytest.mark.parametrize("snapshot", [True, False])
    def test_a_first_landing_words_a_round_s_file_and_a_stray_apart(
        tmp_path, capsys, snapshot
    ) -> None:
        """843 R16: a round's file beside an ordinary stray is one refusal naming each in its own
        words, the stray's today's and first; the plain line gives the round's file R14's way and
        `remove each, or stage it with git add` only for the others."""
        root = _repo(tmp_path)
        tree = _ready(root, "mixed", "mixed' one")
        folder = _before_round(tree, "stray.txt")
        if not snapshot:
            factory.snapshot_path(folder, factory.build_round(folder)).unlink()
        owners = factory.round_edits.round_owners(tree, folder)
        flags, why, plain = factory.landing._ship_args(tree, folder, owners)
        rest = (
            "untracked outside the change's folder, not in the build's snapshot: stray.txt"
            if snapshot
            else "untracked outside the change's folder, with no snapshot of build round 1 to say "
            "whether the build wrote them: stray.txt"
        )
        mine = (f"{factory.landing.BEFORE_SAID.format(k=1)}: scratch.txt: "
                f"{factory.landing.FIRST_BEFORE_WAY}, then rerun the landing")  # fmt: skip
        assert why == f"{rest}; {mine}", why
        assert plain == f"{factory.landing.FIRST_BEFORE_PLAIN}; {factory.landing.OTHERS_UNSNAPPED}"
        first, others = plain.split("; ", 1)
        assert "remove" not in first and "remove each, or stage it with git add" in others, plain
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["refusals"]) == (1, [why]), out


    @needs_uv
    @pytest.mark.parametrize("first", ["done", "stop", "train-stop", "aside"])
    def test_a_file_an_earlier_patch_round_wrote_lands('''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "snapshot_path\|build_round" tests/test_land.py | head -3
Exit: 0
Stages: 0 0
Output:
    2141:        factory.snapshot_path(folder, factory.build_round(folder)).unlink()
    2169:        factory.snapshot_path(folder, factory.build_round(folder)).unlink()

### Call 65

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "first_landing" tests/test_land_base.py -k "first_landing or there_before_a_round_opened_is_none" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-250 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E       AttributeError: module 'factory_landing' has no attribute 'FIRST_BEFORE_WAY'
    E       AttributeError: module 'factory_landing' has no attribute 'FIRST_BEFORE_WAY'
    E       AttributeError: module 'factory_landing' has no attribute 'FIRST_BEFORE_WAY'
    E       AttributeError: module 'factory_landing' has no attribute 'FIRST_BEFORE_WAY'
    E       AttributeError: module 'factory_landing' has no attribute 'FIRST_BEFORE_WAY'
    E       AttributeError: module 'factory_landing' has no attribute 'FIRST_BEFORE_WAY'
    E       AttributeError: module 'factory_landing' has no attribute 'FIRST_BEFORE_WAY'
    FAILED tests/test_land.py::test_a_first_landing_names_a_file_a_patch_round_changed[True]
    FAILED tests/test_land.py::test_a_first_landing_names_a_file_a_patch_round_changed[False]
    FAILED tests/test_land.py::test_a_first_landing_words_a_round_s_file_and_a_stray_apart[True]
    FAILED tests/test_land.py::test_a_first_landing_words_a_round_s_file_and_a_stray_apart[False]
    FAILED tests/test_land_base.py::test_a_file_there_before_a_round_opened_is_none_of_its[changed]
    FAILED tests/test_land_base.py::test_following_the_first_landing_s_words_keeps_the_round_s_edit[stage]
    FAILED tests/test_land_base.py::test_following_the_first_landing_s_words_keeps_the_round_s_edit[move]
    7 failed, 4 passed, 234 deselected in 6.30s

### Call 66

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    built = factory.read_snapshot(folder, factory.build_round(folder))
        made = set().union(*owners["owned"].values(), owners["after"]) if owners else set()
        if built is None and not made:
            why = (
                f"untracked outside the change's folder, with no snapshot of build round "
                f"{factory.build_round(folder)} to say whether the build wrote them: "
                + ", ".join(found)
            )
            return [], why, UNSNAPPED
        if strays := [p for p in found if p not in (built or {}) and p not in made]:
            why = "untracked outside the change's folder, not in the build's snapshot: " + ", ".join(
                strays
            )
            return [], why, UNSNAPPED'''
    new='''    built = factory.read_snapshot(folder, factory.build_round(folder))
        made = set().union(*owners["owned"].values(), owners["after"]) if owners else set()
        if built is None and not made:
            head = (
                f"untracked outside the change's folder, with no snapshot of build round "
                f"{factory.build_round(folder)} to say whether the build wrote them: "
            )
            return [], *_strays_said(found, head, (owners or {}).get("before", {}))
        if strays := [p for p in found if p not in (built or {}) and p not in made]:
            head = "untracked outside the change's folder, not in the build's snapshot: "
            return [], *_strays_said(strays, head, (owners or {}).get("before", {}))'''
    assert old in s; s=s.replace(old,new)
    old='''    where the question names it changed since its last review before the yes; a put-back refuses
        the same edit (`unmade_edits()`), since its amend commits whatever is staged (828)."""
        entries = _status_entries(root)'''
    new='''    where the question names it changed since its last review before the yes; a put-back refuses
        the same edit (`unmade_edits()`), since its amend commits whatever is staged (828). So a stray
        a patch round changed, there before it opened (`owners`' `before`), is named apart, told to be
        staged or moved out, never removed (`_strays_said()`, 843 R14)."""
        entries = _status_entries(root)'''
    assert old in s; s=s.replace(old,new)
    old='''def _stage(root: Path, *paths: str) -> str | None:'''
    new='''def _strays_said(paths: list[str], head: str, before: dict[str, int]) -> tuple[str, str]:
        """The first landing's why and plain line for stray `paths` (843 R14, R16): those no patch
        round changed as `head` names them, today's words; then each one `before` says a round changed
        though it was there before the round opened, by that round (`BEFORE_SAID`), with the way that
        keeps the round's edit (`FIRST_BEFORE_WAY`), never `remove each`."""
        rest = [p for p in paths if p not in before]
        by_round: dict[int, list[str]] = {}
        for p in paths:
            if p in before:
                by_round.setdefault(before[p], []).append(p)
        said = [head + ", ".join(rest)] if rest else []
        said += [
            f"{BEFORE_SAID.format(k=k)}: {', '.join(named)}: {FIRST_BEFORE_WAY}, then rerun the landing"
            for k, named in sorted(by_round.items())
        ]
        if not by_round:
            return "; ".join(said), UNSNAPPED
        plain = f"{FIRST_BEFORE_PLAIN}; {OTHERS_UNSNAPPED}" if rest else FIRST_BEFORE_PLAIN
        return "; ".join(said), plain


    def _stage(root: Path, *paths: str) -> str | None:'''
    assert old in s; s=s.replace(old,new,1)
    old='''BEFORE_WAY = (
        "keep a copy of each outside the worktree and remove it here before the next patch round "
        "opens, for that round to add it back, or leave it out"
    )
    '''
    new='''BEFORE_WAY = (
        "keep a copy of each outside the worktree and remove it here before the next patch round "
        "opens, for that round to add it back, or leave it out"
    )
    # A first landing's way for the same path (843 R14): staged there, the landing commit takes it in
    # and names it changed since its last review (`unreviewed`), which a put-back's amend can't.
    FIRST_BEFORE_WAY = (
        "stage each with git add to land it with the round's edit, or move it out of the worktree to "
        "leave it out"
    )
    FIRST_BEFORE_PLAIN = (
        f"untracked files a patch round changed, there before it opened: {FIRST_BEFORE_WAY}, then "
        "rerun the landing"
    )
    # The plain line's way for the other strays beside such a path (843 R16), `UNSNAPPED`'s own.
    OTHERS_UNSNAPPED = (
        "the other untracked files the build didn't write: remove each, or stage it with git add, "
        "then rerun the landing, or ship it by hand"
    )
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "first_landing" tests/test_land_base.py -k "first_landing or there_before_a_round_opened_is_none" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-300 | head -20
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: the worktree as it was
    E       assert 'M README.md\...? scratch.txt' == 'M README.md\...? scratch.txt'
    E
    E         Skipping 624 identical leading characters in diff, use -v to show
    E           est.md
    E         + ?? .sdlc/work/001-first/runs/land-step.md
    E           ?? scratch.txt
    E       AssertionError: the worktree as it was
    E       assert 'M README.md\...? scratch.txt' == 'M README.md\...? scratch.txt'
    E
    E         Skipping 624 identical leading characters in diff, use -v to show
    E           est.md
    E         + ?? .sdlc/work/001-first/runs/land-step.md
    E           ?? scratch.txt
    FAILED tests/test_land_base.py::test_following_the_first_landing_s_words_keeps_the_round_s_edit[stage]
    FAILED tests/test_land_base.py::test_following_the_first_landing_s_words_keeps_the_round_s_edit[move]
    2 failed, 9 passed, 234 deselected in 7.63s

### Call 67

Command:
    python3 - <<'EOF'
    p='tests/test_land_base.py'
    s=open(p).read()
    old='''    _refused_as_it_was(tree, capsys, _first_before(1, "scratch.txt"))
        moved = tmp_path / "scratch.txt"'''
    new='''    index = _git(tree, "ls-files", "-s")
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["refusals"]) == (1, [_first_before(1, "scratch.txt")]), out
        assert _git(tree, "ls-files", "-s") == index, "nothing staged"
        moved = tmp_path / "scratch.txt"'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "first_landing" tests/test_land_base.py -k "first_landing or there_before_a_round_opened_is_none" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-300 | head -20
Exit: 0
Stages: 0 0 0 0
Output:
    11 passed, 234 deselected in 8.50s

### Call 68

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''        f"{BEFORE_SAID.format(k=k)}: {', '.join(named)}: {FIRST_BEFORE_WAY}, then rerun the landing"
            for k, named in sorted(by_round.items())'''
    assert old in s
    s=s.replace(old,'''        f"{BEFORE_SAID.format(k=k)}: {', '.join(named)}: {BEFORE_WAY}, then rerun the landing"
            for k, named in sorted(by_round.items())''')
    old2='''    if not by_round:
            return "; ".join(said), UNSNAPPED'''
    assert old2 in s
    s=s.replace(old2,'''    if True:
            return "; ".join(said), UNSNAPPED''')
    open(p,'w').write(s)
    EOF
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "first_landing" tests/test_land_base.py -k "first_landing or there_before_a_round_opened_is_none" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200 | grep -v "^E  " | head -20
Exit: 0
Stages: 1 0 0 0 0
Output:
    FAILED tests/test_land.py::test_a_first_landing_names_a_file_a_patch_round_changed[True]
    FAILED tests/test_land.py::test_a_first_landing_names_a_file_a_patch_round_changed[False]
    FAILED tests/test_land.py::test_a_first_landing_words_a_round_s_file_and_a_stray_apart[True]
    FAILED tests/test_land.py::test_a_first_landing_words_a_round_s_file_and_a_stray_apart[False]
    FAILED tests/test_land_base.py::test_a_file_there_before_a_round_opened_is_none_of_its[changed]
    FAILED tests/test_land_base.py::test_following_the_first_landing_s_words_keeps_the_round_s_edit[stage]
    FAILED tests/test_land_base.py::test_following_the_first_landing_s_words_keeps_the_round_s_edit[move]
    7 failed, 4 passed, 234 deselected in 6.71s

### Call 69

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    s=s.replace('''        f"{BEFORE_SAID.format(k=k)}: {', '.join(named)}: {BEFORE_WAY}, then rerun the landing"
            for k, named in sorted(by_round.items())''','''        f"{BEFORE_SAID.format(k=k)}: {', '.join(named)}: {FIRST_BEFORE_WAY}, then rerun the landing"
            for k, named in sorted(by_round.items())''')
    open(p,'w').write(s)
    EOF
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "first_landing" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200 | head -12
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: untracked files the build didn't write: remove each, or stage it with git add, then rerun the landing, or ship it by hand
    E       assert ('untracked fi...ip it by hand' == 'untracked fi...n the landing'
    E
    E         - untracked files a patch round changed, there before it opened: stage each with git add to land it with the round's edit, or move it out of the worktree to leave it out, then rerun the land
    E         + untracked files the build didn't write: remove each, or stage it with git add, then rerun the landing, or ship it by hand)
    E       AssertionError: untracked files the build didn't write: remove each, or stage it with git add, then rerun the landing, or ship it by hand
    E       assert ('untracked fi...ip it by hand' == 'untracked fi...n the landing'
    E
    E         - untracked files a patch round changed, there before it opened: stage each with git add to land it with the round's edit, or move it out of the worktree to leave it out, then rerun the land
    E         + untracked files the build didn't write: remove each, or stage it with git add, then rerun the landing, or ship it by hand)
    E       AssertionError: assert 'untracked fi...ip it by hand' == 'untracked fi...ip it by hand'
    E

### Call 70

Command:
    sed -n 3266,3275p plugins/factory/scripts/landing.py; python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    s=s.replace('''    if True:
            return "; ".join(said), UNSNAPPED''','''    if not by_round:
            return "; ".join(said), UNSNAPPED''')
    old='''    said = [head + ", ".join(rest)] if rest else []
        said += ['''
    assert old in s
    s=s.replace(old,'''    said = []
        said += [''')
    old2='''        for k, named in sorted(by_round.items())
        ]
        if not by_round:'''
    assert old2 in s
    s=s.replace(old2,'''        for k, named in sorted(by_round.items())
        ] + ([head + ", ".join(rest)] if rest else [])
        if not by_round:''')
    old3='''        landed += f" unreviewed={len(unreviewed)}"'''
    assert old3 in s
    s=s.replace(old3,'''        pass''')
    open(p,'w').write(s)
    EOF
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "first_landing" tests/test_land_base.py -k "first_landing" 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | cut -c1-200 | grep -v "^E  " | head -12
Exit: 0
Stages: 1 0 0 0 0
Output:
            landed += f" impact={persons} proposed={proposed or 'unset'}"
        if unreviewed is None:
            paragraphs.append("No snapshot of its last review.")
            landed += " unreviewed=unknown"
        elif unreviewed:
            paragraphs.append(f"Changed since its last review: {', '.join(unreviewed)}")
            landed += f" unreviewed={len(unreviewed)}"
        signals, unread = landed_signals_field(by, entry)
        if unread:
            paragraphs.append(SIGNALS_UNREAD_SAID.format(why=unread))
    FAILED tests/test_land.py::test_a_first_landing_words_a_round_s_file_and_a_stray_apart[True]
    FAILED tests/test_land.py::test_a_first_landing_words_a_round_s_file_and_a_stray_apart[False]
    FAILED tests/test_land_base.py::test_following_the_first_landing_s_words_keeps_the_round_s_edit[stage]
    3 failed, 6 passed, 236 deselected in 6.01s

### Call 71

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    s=s.replace('''    said = []
        said += [''','''    said = [head + ", ".join(rest)] if rest else []
        said += [''')
    s=s.replace('''        for k, named in sorted(by_round.items())
        ] + ([head + ", ".join(rest)] if rest else [])
        if not by_round:''','''        for k, named in sorted(by_round.items())
        ]
        if not by_round:''')
    s=s.replace('''        paragraphs.append(f"Changed since its last review: {', '.join(unreviewed)}")
            pass''','''        paragraphs.append(f"Changed since its last review: {', '.join(unreviewed)}")
            landed += f" unreviewed={len(unreviewed)}"''')
    open(p,'w').write(s)
    EOF
    git diff plugins/factory/scripts/landing.py | grep -n "^[-+]" | grep -v "^[0-9]*:[-+][-+]" | head -120
Exit: 0
Stages: 0 0 0 0
Output:
    115:+        return "; ".join(said), UNSNAPPED
    116:+    plain = f"{FIRST_BEFORE_PLAIN}; {OTHERS_UNSNAPPED}" if rest else FIRST_BEFORE_PLAIN
    117:+    return "; ".join(said), plain
    118:+
    119:+
    127:+# A first landing's way for the same path (843 R14): staged there, the landing commit takes it in
    128:+# and names it changed since its last review (`unreviewed`), which a put-back's amend can't.
    129:+FIRST_BEFORE_WAY = (
    130:+    "stage each with git add to land it with the round's edit, or move it out of the worktree to "
    131:+    "leave it out"
    132:+)
    133:+FIRST_BEFORE_PLAIN = (
    134:+    f"untracked files a patch round changed, there before it opened: {FIRST_BEFORE_WAY}, then "
    135:+    "rerun the landing"
    136:+)
    137:+# The plain line's way for the other strays beside such a path (843 R16), `UNSNAPPED`'s own.
    138:+OTHERS_UNSNAPPED = (
    139:+    "the other untracked files the build didn't write: remove each, or stage it with git add, "
    140:+    "then rerun the landing, or ship it by hand"
    141:+)

### Call 72

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    bad='''        return f"the landing question's record ({LAND_SHOWN}) couldn't be marked: {e}", f"what the landing showed couldn't be recorded ({LAND_SHOWN}): {e}"'''
    assert s.count(bad)==1
    s=s.replace(bad,'''        return None, f"what the landing showed couldn't be recorded ({LAND_SHOWN}): {e}"''')
    open(p,'w').write(s)
    EOF
    git diff plugins/factory/scripts/landing.py | grep -c "couldn't be recorded"; git diff plugins/factory/scripts/train.py plugins/factory/scripts/autopilot.py | grep "^[-+]" | grep -v "^+++\|^---"
Exit: 0
Stages: 0 0 0
Output:
    +    if factory.landing.shown_used(record):
    +        return used_refusal(record, idents)
    +def used_refusal(record: dict, idents: list[str]) -> str:
    +    """Why a person's begin may not use the landing question `record` again (843 R1–R3): a train
    +    began on its answer (`landing.shown_used()`), so it covers no change, every one of `idents`
    +    named, and the train that used it while its mark is text."""
    +    began = record.get("train_began")
    +    by = f"the train begun {began}" if isinstance(began, str) and began else "a train"
    +    return (f"train --begin --by person lands once on its question's answer, and the answer to "
    +            f"the last landing question was already used by {by}: nothing moved for "
    +            f"{', '.join(idents)}. Ask again (/sdlc-factory:land)")  # fmt: skip
    +
    +
    +# Why a begin that left every change out couldn't take its mark back (843 R6), after the why.
    +UNMARK_FAILED = (
    +    "the landing question's answer now reads as used, though no train began on it: ask again "
    +    "(/sdlc-factory:land)"
    +)
    +
    +

### Call 73

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_stray_there_as_a_patch_round_opened_is_refused tests/test_land.py::test_a_file_added_after_a_round_ended_unfinished_is_refused tests/test_land_base.py::test_land_commits_the_builds_new_file_and_refuses_a_stray tests/test_land_base.py::test_land_without_a_snapshot_refuses_an_untracked_path tests/test_land_base.py::test_following_the_words_for_a_file_there_before_a_round_lands_it tests/test_land_base.py::test_a_file_there_before_a_round_opened_is_none_of_its tests/test_land.py -k "first_landing or stray or round_ended" tests/test_land_base.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ...............                                                          [100%]
    15 passed, 230 deselected in 10.02s

### Call 74

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_land.py::test_a_stray_there_as_a_patch_round_opened_is_refused tests/test_land.py::test_a_file_added_after_a_round_ended_unfinished_is_refused tests/test_land_base.py::test_land_commits_the_builds_new_file_and_refuses_a_stray tests/test_land_base.py::test_land_without_a_snapshot_refuses_an_untracked_path tests/test_land_base.py::test_following_the_words_for_a_file_there_before_a_round_lands_it tests/test_land_base.py::test_a_file_there_before_a_round_opened_is_none_of_its 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    10 passed in 7.68s

### Call 75

Command:
    grep -n "835\|didn't ask\|asked about" plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills/land/SKILL.md | head -20; grep -n "Short questions" plugins/factory/README.md; grep -n "as it is with no patch round" plugins/factory/README.md docs/*.md; grep -n "summary.md" plugins/factory/README.md plugins/factory/skills/autopilot/SKILL.md | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:50:--begin --by person` also refuses a change the last recorded question didn't ask about, naming
    docs/REFERENCE.md:532:refused, and asked about again, never pushed unreviewed. It refuses a local base branch ahead of the
    docs/REFERENCE.md:646:didn't ask about, or every change when no record reads (835): it moves nothing, and a part of the
    docs/REFERENCE.md:2669:tracks changes on GitHub, with `assignees: tracker` on and the other fields asked about; one
    docs/REFERENCE.md:2931:an earlier change wrote that a later one replaced, found by blame and asked about, never counted;
    plugins/factory/skills/land/SKILL.md:245:passes `--way`. `--by person` refuses any change Step 2's recorded question didn't ask about, and
    30:**Short questions, the full terms one answer away.** `start --for build` and `land-check` give
    plugins/factory/README.md:1179:at the landing, as it is with no patch round; each reviewer's reply counts only for the build it
    plugins/factory/README.md:2256:cancel, and writes `.sdlc/reports/autopilot/<started>/summary.md` beside `escalations.md`: how long
    plugins/factory/README.md:2546:  `escalations.md` and `summary.md`), for the board's band (`autopilot_band()`).
    plugins/factory/skills/autopilot/SKILL.md:70:`.sdlc/reports/autopilot/<started>/summary.md`: how long it ran and what it cost, its goal and its
    plugins/factory/skills/autopilot/SKILL.md:218:`.sdlc/reports/autopilot/<id>/summary.md`.

### Call 76

Command:
    sed -n 30,56p plugins/factory/README.md; echo ----; sed -n 640,652p docs/REFERENCE.md; echo ----; sed -n 240,250p plugins/factory/skills/land/SKILL.md; echo ----; sed -n 1170,1190p plugins/factory/README.md; echo ----; sed -n 2252,2266p plugins/factory/README.md; echo ----; sed -n 66,76p plugins/factory/skills/autopilot/SKILL.md
Exit: 0
Output:
    drained (and "The register grew faster than this run drained it" when more was filed), its goal,
    each wave's plan and what waits, what landed, what is mid-build and where, what is held and why,
    the seeds left for you as already fixed or wrong, every call it made, each budget and what spent
    it, and the risks to weigh. A call you disagree with is
    fixed forward, by a revert or a new seed; autopilot never edits a landed change, and never runs
    a session on Fable: `--begin` refuses while the base branch's `[models]` names it. Autopilot never
    spends a person's stop either: `factory.py rerun` refuses as its child, so a change whose session
    you stopped stays stopped for you.

    ----
    spent nothing new starts and what is in flight is taken on to `stage: test` and left there
    unlanded; once the dollars or the hours are spent, no agent session starts at all. The dollars
    count every change it opened, a landed one's landing included, and a train under way when a
    budget runs out, or when you cancel, stops after its step in flight. Then it writes
    `.sdlc/reports/autopilot/<started>/summary.md`: how long it ran and what it cost, its goal and its
    plans, what landed, what is mid-build and where, what is held and why, the seeds it left for you,
    every call it made, each budget and what spent it, the risks to weigh, and whether the register
    grew faster than the run drained it.

    ## Step 0 — The repo, and a run already under way (mechanical, no confirmation needed)

### Call 77

Command:
    git grep -n "land-shown\|LAND_SHOWN" -- '*.md' | cut -c1-220; git grep -n "only by .land-check --asking\|written only by" -- '*.md' 'plugins/**/*.py' | cut -c1-200 | head
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/README.md:44:`sdlc-factory-land-shown.json`, each change's terms as last shown, and
    plugins/factory/README.md:45:`sdlc-factory-land-shown.md`, the preview whole, which the preview's last line names when it is
    plugins/factory/README.md:597:  question `land-check --asking` recorded for the person's yes (`LAND_SHOWN`'s `kinds`, which
    plugins/factory/scripts/factory.py:2827:        # build, or a change a train put back; written only by `patch`, after the yes.
    plugins/factory/scripts/factory.py:2834:            # An escalated change, sent back: reported here, written only by `restart`, after

### Call 78

Command:
    python3 - <<'EOF'
    import re
    def rep(p, old, new):
        s=open(p).read()
        assert s.count(old)==1, (p, old[:60])
        s=s.replace(old,new)
        open(p,'w').write(s)

    rep('plugins/factory/README.md',
    '''each, or every change when no record reads, and moves nothing: ask again with
    `/sdlc-factory:land`; a part of the batch, as `leave one out` leaves, still begins.
    ''',
    '''each, or every change when no record reads, and moves nothing: ask again with
    `/sdlc-factory:land`; a part of the batch, as `leave one out` leaves, still begins. An answer
    starts one landing: once a train has begun on it, marked `train_began` in the record, `train
    --begin --by person`, with or without `--way direct`, refuses every change that question asked
    about, the one that landed, the one put back and the one left out alike, saying the answer was
    already used, until a new question is asked. A begin refused before its train starts leaves the
    answer to use, and a train under way, its resume and a change the marshal adds need no new one.
    ''')
    rep('docs/REFERENCE.md',
    '''didn't ask about, or every change when no record reads (835): it moves nothing, and a part of the
    batch still begins, as `leave one out` leaves. It never''',
    '''didn't ask about, or every change when no record reads (835): it moves nothing, and a part of the
    batch still begins, as `leave one out` leaves. An answer starts one landing (843): once a person's
    train begins on it, the record is marked `train_began`, and every later `train --begin --by
    person`, with or without `--way direct`, refuses each change named, saying the answer was already
    used, until `/sdlc-factory:land` asks again; a begin refused before its train starts leaves it
    unused, and neither `--by auto` nor `--by autopilot` reads or writes the mark. It never''')
    rep('plugins/factory/skills/land/SKILL.md',
    '''passes `--way`. `--by person` refuses any change Step 2's recorded question didn't ask about, and
    moves nothing: ask again from Step 0.
    ''',
    '''passes `--way`. `--by person` refuses any change Step 2's recorded question didn't ask about, and
    moves nothing: ask again from Step 0. An answer starts one landing: once a train has begun on it,
    `--by person` refuses every change that question asked about, saying the answer was already used,
    and moves nothing: ask again from Step 0.
    ''')
    rep('plugins/factory/README.md',
    '''each wave's plan and what waits, what landed, what is mid-build and where,''',
    '''each wave's plan and what waits, what landed, each change with the approver's notes its landing
    commit carries (those on what went unchecked first), what is mid-build and where,''')
    rep('plugins/factory/skills/autopilot/SKILL.md',
    '''plans, what landed, what is mid-build and where,''',
    '''plans, what landed, each change with the approver's notes its commit carries, what is mid-build
    and where,''')
    rep('plugins/factory/README.md',
    '''at the landing, as it is with no patch round; each reviewer's reply''',
    '''at the landing, as it is with no patch round. One the round changed is named apart at a first
    landing, to be staged with `git add` to land it with the round's edit, where the question names it
    changed since its last review, or moved out of the worktree to leave it out; each reviewer's reply''')
    EOF
    sed -n 2256,2266p plugins/factory/README.md
Exit: 0
Output:
    can't leave the cancel unread: it answers `cancelling` only while a loop still holds the run
    (786). A loop that reads the cancel and ends the run within that wait leaves the cancel saying the
    run is cancelled (`CANCEL_DONE`); `nothing cancelled` is said only of a run that ended for another
    reason. `--begin` keeps a digest of every file of the code the run runs, wherever the plugin is
    read from, and the loop ends the run, starting nothing more, once one differs (a landing by hand,
    an edit, a `claude plugin update`): one run never mixes versions.
    The run ends then, or when no candidate is left, or on a
    cancel, and writes `.sdlc/reports/autopilot/<started>/summary.md` beside `escalations.md`: how long
    it ran and what it cost, the register's count at the start and the end with what was filed and
    drained (and "The register grew faster than this run drained it" when more was filed), its goal,
    each wave's plan and what waits, what landed, each change with the approver's notes its landing

### Call 79

Command:
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 843 2>&1 | tail -15
Exit: 0
Output:
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "55a3e3ce47011d6eba04e8d74a32955ff14743c4",
      "problems": [],
      "warnings": []
    }

### Call 80

Command:
    for f in plugins/factory/README.md docs/REFERENCE.md plugins/factory/skills/land/SKILL.md plugins/factory/skills/autopilot/SKILL.md plugins/factory/scripts/landing.py; do git show HEAD:$f > /tmp/843-base-$(basename $(dirname $f))-$(basename $f); done; ls /tmp/843-base-*; g(){ grep -qzE "$1" "$2" && echo "PASS(bad) $2" || echo "fails on base: $2"; }; g 'An[[:space:]]+answer[[:space:]]+starts[[:space:]]+one[[:space:]]+landing' /tmp/843-base-factory-README.md; g 'An[[:space:]]+answer[[:space:]]+starts[[:space:]]+one[[:space:]]+landing[[:space:]]+\(843\)' /tmp/843-base-docs-REFERENCE.md; g 'An[[:space:]]+answer[[:space:]]+starts[[:space:]]+one[[:space:]]+landing' /tmp/843-base-land-SKILL.md; g 'marked[[:space:]]+used[[:space:]]+by[[:space:]]+`train[[:space:]]+--begin[[:space:]]+--by[[:space:]]+person`' /tmp/843-base-scripts-landing.py; g "what[[:space:]]+landed,[[:space:]]+each[[:space:]]+change[[:space:]]+with[[:space:]]+the[[:space:]]+approver's[[:space:]]+notes" /tmp/843-base-factory-README.md; g "what[[:space:]]+landed,[[:space:]]+each[[:space:]]+change[[:space:]]+with[[:space:]]+the[[:space:]]+approver's[[:space:]]+notes" /tmp/843-base-autopilot-SKILL.md; g 'named[[:space:]]+apart[[:space:]]+at[[:space:]]+a[[:space:]]+first[[:space:]]+landing' /tmp/843-base-factory-README.md; rm /tmp/843-base-*
Exit: 0
Output:
    /tmp/843-base-autopilot-SKILL.md
    /tmp/843-base-docs-REFERENCE.md
    /tmp/843-base-factory-README.md
    /tmp/843-base-land-SKILL.md
    /tmp/843-base-scripts-landing.py
    fails on base: /tmp/843-base-factory-README.md
    fails on base: /tmp/843-base-docs-REFERENCE.md
    fails on base: /tmp/843-base-land-SKILL.md
    fails on base: /tmp/843-base-scripts-landing.py
    fails on base: /tmp/843-base-factory-README.md
    fails on base: /tmp/843-base-autopilot-SKILL.md
    fails on base: /tmp/843-base-factory-README.md

### Call 81

Command:
    grep -n "read_shown\|write_shown\|asked_refusal\|commit_notes" tests/test_modules.py | head; uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests
Exit: 1
Output:
    E501 Line too long (101 > 100)
        --> tests/test_autopilot.py:3846:101
         |
    3844 |         f"- {a}: its commit {closes[a]['commit'][:7]}",
    3845 |         unchecked, "    - the drafts page went unchecked",
    3846 |         shown, "    - it reads flat", f"    - the log sits in {factory.run_records.CLONE_MARK}/logs",
         |                                                                                                     ^
    3847 |         f"- {b}: its commit {closes[b]['commit'][:7]}",
    3848 |         shown, "    - the copy is terse",
         |

    Found 1 error.

### Call 82

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    old='''        shown, "    - it reads flat", f"    - the log sits in {factory.run_records.CLONE_MARK}/logs",'''
    assert old in s
    s=s.replace(old,'''        shown, "    - it reads flat", f"    - the log sits in {clone}/logs",''')
    s=s.replace('''    shown = f"  - {factory.landing.SHOWN_HEAD}"
        assert _landed_part(text) == [''','''    shown = f"  - {factory.landing.SHOWN_HEAD}"
        clone = factory.run_records.CLONE_MARK
        assert _landed_part(text) == [''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests
Exit: 1
Output:
    2158 | @pytest.mark.parametrize("snapshot", [True, False])
         - def test_a_first_landing_words_a_round_s_file_and_a_stray_apart(
         -     tmp_path, capsys, snapshot
         - ) -> None:
    2159 + def test_a_first_landing_words_a_round_s_file_and_a_stray_apart(tmp_path, capsys, snapshot) -> None:
    2160 |     """843 R16: a round's file beside an ordinary stray is one refusal naming each in its own
         |

    unformatted: File would be reformatted
       --> tests/test_train.py:700:61
        |
    699 | )  # fmt: skip
        - def test_a_begin_refused_before_its_train_leaves_the_answer(
        -     tmp_path, capsys, case
        - ) -> None:
    700 + def test_a_begin_refused_before_its_train_leaves_the_answer(tmp_path, capsys, case) -> None:
    701 |     """843 R4: each refusal before the mark (a train under way, a change not ready, a bad
        |

    2 files would be reformatted, 317 files already formatted

### Call 83

Command:
    uv run --group dev ruff format tests/test_land.py tests/test_train.py && uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests && timeout 600 uv run --group dev pytest -q -p no:randomly tests/test_autopilot.py -k "notes" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    2 files reformatted
    All checks passed!
    319 files already formatted
    7 passed, 235 deselected in 1.91s
    [This command modified 2 files you've previously read: tests/test_train.py, tests/test_land.py. Call Read before editing.]

### Call 84

Command:
    git grep -n "asked_refusal\|way_refusal\|835" -- plugins/factory/scripts/*.py docs/*.md plugins/factory/README.md | grep -v "def \|843" | cut -c1-200
Exit: 0
Stages: 0 0 0
Output:
    docs/REFERENCE.md:646:didn't ask about, or every change when no record reads (835): it moves nothing, and a part of the
    plugins/factory/scripts/landing.py:5065:    earlier person's train's `signals=` (835). Nothing else in the message moves; it is amended
    plugins/factory/scripts/train.py:781:    `yes, land directly` with `--way direct`, each change then landed directly (`way_refusal()`,
    plugins/factory/scripts/train.py:894:    if way and (why := way_refusal(main, idents, by)):
    plugins/factory/scripts/train.py:896:    if by == "person" and (why := asked_refusal(main, idents)):
    plugins/factory/scripts/train.py:1099:    about, its `batch` naming no change it names (835); every one with no record."""
    plugins/factory/scripts/train.py:1105:    """Why `--begin --by person` may not begin with `idents` (835), or None: the person's yes

### Call 85

Command:
    git grep -n "what landed, what is mid-build\|what landed," -- '*.md' | cut -c1-200; git grep -n "remove each, or stage it with git add" -- '*.md' | cut -c1-200
Exit: 0
Stages: 1 0
Output:
    plugins/factory/README.md:2266:each wave's plan and what waits, what landed, each change with the approver's notes its landing
    plugins/factory/skills/autopilot/SKILL.md:71:plans, what landed, each change with the approver's notes its commit carries, what is mid-build
    plugins/factory/skills/autopilot/SKILL.md:86:under way: show its summary (what landed, what is in flight, what is held, the calls made, each
    plugins/factory/skills/autopilot/SKILL.md:235:under, what landed, each change `proposed` with its pull request (the train left under way, and

### Call 86

Command:
    git grep -n "summary.md" -- docs/ README.md | cut -c1-220; git grep -n "untracked files the build didn't write\|as it is with no patch round" -- docs/ README.md | cut -c1-200
Exit: 0
Stages: 1 0
Output:
    docs/REFERENCE.md:2233:the run ends, the band says when and why, with a link to its `summary.md`, for a day; a run whose
    docs/REFERENCE.md:2285:`escalations.md` or `summary.md`), refuses a request naming another host,

### Call 87

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 843 > /tmp/843-check.log 2>&1; echo "exit $?"; tail -40 /tmp/843-check.log | cut -c1-250
Exit: 0
Stages: 0 0
Output:
    remote-gate-time 9.341 tests/test_patch_lifecycle.py
    remote-gate-time 7.535 tests/test_prompt_paths.py
    remote-gate-time 111.485 tests/test_pull_request.py
    remote-gate-time 37.555 tests/test_pull_review.py
    remote-gate-time 21.067 tests/test_record_lifecycle.py
    remote-gate-time 5.288 tests/test_register_edits.py
    remote-gate-time 12.566 tests/test_release.py
    remote-gate-time 6.954 tests/test_release_lifecycle.py
    remote-gate-time 79.374 tests/test_release_pull_request.py
    remote-gate-time 5.192 tests/test_setup_lifecycle.py
    remote-gate-time 4.605 tests/test_suite_shape.py
    remote-gate-time 14.068 tests/test_surface.py
    remote-gate-time 56.838 tests/test_train_resolve.py
    remote-gate-time 2.963 tests/test_work_folder.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_modules.py::test_the_line_between_landing_and_its_modules_holds[train] - AssertionError: only train.py calls these; they should move: ['shown_used', 'mark_shown']
    FAILED tests/test_land_base.py::test_a_kept_far_behind_change_stops_where_it_was - AssertionError: {'refusals': ["train --begin --by person lands once on its question's answer, and the answer to the last landing question was already used by
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    Remote gate red (red at gate (2): pytest, gate (4): pytest, gate (1): pytest): run 53235776677

### Call 88

Command:
    grep -n "drop the argument" -A6 /tmp/843-check.log | head -12; grep -n "def test_the_line_between_landing_and_its_modules_holds" -A40 tests/test_modules.py | head -60
Exit: 0
Stages: 0 0
Output:
    1272-
    1273-def test_no_name_is_defined_twice_across_the_split() -> None:
    1274-    """500 R7: neither new module defines a top-level name `factory.py`, `landing.py` or the other
    1275-    new module defines, the binding aside, so no alias keeps an old reach working while the code
    1276-    calls another copy."""
    1277-    for module, other in ((TRAIN_PY, PATCH_PY), (PATCH_PY, TRAIN_PY)):
    1278-        elsewhere = set().union(*(_defined(_tree(p)) for p in (FACTORY_PY, LANDING_PY, other)))
    1279-        both = (_defined(_tree(module)) & elsewhere) - {"factory"}
    1280-        assert not both, f"{module.name} defines these again: {sorted(both)}"
    1281-    # 616 R19: nor does `tuning.py` define one `factory.py`, a module bound beside it or the
    1282-    # records' reader defines.
    1283-    others = [p for p in (*FACTORY_BOUND.values(), RECORDS_PY) if p != TUNING_PY]
    1284-    elsewhere = set().union(*(_defined(_tree(p)) for p in (FACTORY_PY, *others)))
    1285-    both = (_defined(_tree(TUNING_PY)) & elsewhere) - {"factory"}
    1286-    assert not both, f"tuning.py defines these again: {sorted(both)}"
    1287-    # 769 R21: nor does `trial.py`, so taking it out leaves no other module's name behind.
    1288-    others = [p for p in (*FACTORY_BOUND.values(), RECORDS_PY) if p != TRIAL_PY]
    1289-    elsewhere = set().union(*(_defined(_tree(p)) for p in (FACTORY_PY, *others)))
    1290-    both = (_defined(_tree(TRIAL_PY)) & elsewhere) - {"factory"}
    1291-    assert not both, f"trial.py defines these again: {sorted(both)}"

### Call 89

Command:
    python3 - <<'EOF'
    lp='plugins/factory/scripts/landing.py'
    s=open(lp).read()
    a=s.index('def shown_used(record: dict | None) -> bool:')
    b=s.index('def shown_changes(')
    block=s[a:b]
    s=s[:a]+s[b:]
    s=s.replace('''--asking` (`write_shown()`) and marked used by `train --begin --by person` (`mark_shown()`,
    # 843), never committed''','''--asking` (`write_shown()`) and marked used by `train --begin --by person` (`train.mark_shown()`,
    # 843), never committed''')
    open(lp,'w').write(s)
    block=block.replace('(`read_shown()`)','(`landing.read_shown()`)')
    block=block.replace('record, said = read_shown(root)','record, said = factory.landing.read_shown(root)')
    block=block.replace('({LAND_SHOWN})','({factory.landing.LAND_SHOWN})')
    block=block.replace('factory._slot_dir(root) / LAND_SHOWN,','factory._slot_dir(root) / factory.landing.LAND_SHOWN,')
    block=block.replace('(`LAND_SHOWN`)','(`landing.LAND_SHOWN`)')
    print(block)
    tp='plugins/factory/scripts/train.py'
    t=open(tp).read()
    anchor='def used_refusal(record: dict, idents: list[str]) -> str:'
    t=t.replace(anchor, block+anchor,1)
    t=t.replace('factory.landing.shown_used(','shown_used(').replace('factory.landing.mark_shown(','mark_shown(')
    t=t.replace('(`landing.shown_used()`)','(`shown_used()`)')
    t=t.replace('begin marks it used, `landing.mark_shown()`)','begin marks it used, `mark_shown()`)')
    open(tp,'w').write(t)
    import glob
    for p in ['tests/test_train.py','tests/test_land_question.py','tests/train_driver.py']:
        x=open(p).read()
        x=x.replace('factory.landing.shown_used','factory.train.shown_used').replace('factory.landing.mark_shown','factory.train.mark_shown').replace('factory.landing, "mark_shown"','factory.train, "mark_shown"')
        open(p,'w').write(x)
    EOF
    grep -rn "landing.shown_used\|landing.mark_shown\|landing, \"mark_shown\"" plugins tests; grep -n "mark_shown\|shown_used" plugins/factory/scripts/train.py | head -20
Exit: 0
Stages: 0 0
Output:
        if began is not None:
            marked["train_began"] = began
        try:
            factory._write_atomic(
                factory._slot_dir(root) / factory.landing.LAND_SHOWN, json.dumps(marked, indent=2, ensure_ascii=False)
            )
        except OSError as e:
            return f"the landing question's record ({factory.landing.LAND_SHOWN}) couldn't be marked: {e}"
        return None



    779:    begin marks it used, `mark_shown()`), with the person's own
    981:    if marked and (why := mark_shown(main, asked, state["began"])):
    999:        if marked and (why := mark_shown(main, asked, None)):
    1090:    if shown_used(record):
    1113:    if shown_used(record):
    1124:def shown_used(record: dict | None) -> bool:
    1131:def mark_shown(root: Path, asked: str | None, began: str | None) -> str | None:
    1156:    began on its answer (`shown_used()`), so it covers no change, every one of `idents`

### Call 90

Command:
    python3 - <<'EOF'
    tp='plugins/factory/scripts/train.py'
    t=open(tp).read()
    t=t.replace('''    """Whether the landing question `record` (`landing.read_shown()`) records has had its answer used: a
        person's train began on it (843 R8), `train_began` present and not `null`. Any other value
        reads as used, so a damaged mark fails closed; a record from before 843 has none, unused."""''','''    """Whether the landing question `record` (`landing.read_shown()`) records has had its answer
        used: a person's train began on it (843 R8), `train_began` present and not `null`. Any other
        value reads as used, so a damaged mark fails closed; a record from before 843 has none,
        unused."""''')
    t=t.replace('''    """Mark the landing question's record (`landing.LAND_SHOWN`) used by the train begun at `began`, or
        unmark it with None (843 R5, R6): the record read again, and written whole with `train_began`
        set or dropped, atomically. None, or why it couldn't be: the record gone, unreadable, or no
        longer the question asked at `asked`, a newer one recorded meanwhile."""''','''    """Mark the landing question's record (`landing.LAND_SHOWN`) used by the train begun at
        `began`, or unmark it with None (843 R5, R6): the record read again, and written whole with
        `train_began` set or dropped, atomically. None, or why it couldn't be: the record gone,
        unreadable, or no longer the question asked at `asked`, a newer one recorded meanwhile."""
        shown = factory.landing.LAND_SHOWN''')
    t=t.replace('''        return said or f"the landing question's record ({factory.landing.LAND_SHOWN}) is gone"''','''        return said or f"the landing question's record ({shown}) is gone"''')
    t=t.replace('''        factory._write_atomic(
                factory._slot_dir(root) / factory.landing.LAND_SHOWN, json.dumps(marked, indent=2, ensure_ascii=False)
            )
        except OSError as e:
            return f"the landing question's record ({factory.landing.LAND_SHOWN}) couldn't be marked: {e}"
        return None


    ''','''        factory._write_atomic(
                factory._slot_dir(root) / shown, json.dumps(marked, indent=2, ensure_ascii=False)
            )
        except OSError as e:
            return f"the landing question's record ({shown}) couldn't be marked: {e}"
        return None

    ''')
    open(tp,'w').write(t)
    lp='plugins/factory/scripts/landing.py'
    s=open(lp).read()
    old='''# the factory's own state in the git common dir, read here alone, written by `land-check
    # --asking` (`write_shown()`) and marked used by `train --begin --by person` (`train.mark_shown()`,
    # 843), never committed: a write with no WAIT, state like the main lock. A way to read the terms,
    # never the terms.'''
    assert old in s
    s=s.replace(old,'''# the factory's own state in the git common dir, read here alone (`read_shown()`), written by
    # `land-check --asking` (`write_shown()`) and marked used by `train --begin --by person`
    # (`train.mark_shown()`, 843), never committed: a write with no WAIT, state like the main lock. A
    # way to read the terms, never the terms.''')
    open(lp,'w').write(s)
    EOF
    uv run --group dev ruff check plugins tests && uv run --group dev ruff format --check plugins tests; git diff plugins/factory/scripts/landing.py | head -30
Exit: 0
Stages: 0 0
Output:
    +# `land-check --asking` (`write_shown()`) and marked used by `train --begin --by person`
    +# (`train.mark_shown()`, 843), never committed: a write with no WAIT, state like the main lock. A
     # way to read the terms, never the terms.
     LAND_SHOWN = "sdlc-factory-land-shown.json"
     LAND_SHOWN_TEXT = "sdlc-factory-land-shown.md"
    @@ -3791,7 +3792,9 @@ def _ship_args(
         after a failed commit finds the build's files already staged. A path in `after`, changed since
         the round that made it ended, or one the build made changed since its review, is taken in here,
         where the question names it changed since its last review before the yes; a put-back refuses
    -    the same edit (`unmade_edits()`), since its amend commits whatever is staged (828)."""
    +    the same edit (`unmade_edits()`), since its amend commits whatever is staged (828). So a stray
    +    a patch round changed, there before it opened (`owners`' `before`), is named apart, told to be
    +    staged or moved out, never removed (`_strays_said()`, 843 R14)."""
         entries = _status_entries(root)
         if entries is None:
             return [], "git status failed in the change's worktree", STATUS_FAILED
    @@ -3804,21 +3807,39 @@ def _ship_args(
         built = factory.read_snapshot(folder, factory.build_round(folder))
         made = set().union(*owners["owned"].values(), owners["after"]) if owners else set()
    [This command modified 2 files you've previously read: plugins/factory/scripts/landing.py, plugins/factory/scripts/train.py. Call Read before editing.]

### Call 91

Command:
    uv run --group dev ruff format plugins/factory/scripts/train.py && sed -i '' 's/^def test_the_summary_says_when_a_change_s_notes_are_unread(tmp_path, monkeypatch) -> None:/def test_the_summary_says_when_a_change_s_notes_are_unread(tmp_path) -> None:/' tests/test_autopilot.py && grep -n "def test_the_summary_says_when" tests/test_autopilot.py; grep -n "def test_a_kept_far_behind_change_stops_where_it_was" tests/test_land_base.py
Exit: 0
Output:
    1 file reformatted
    3856:def test_the_summary_says_when_a_change_s_notes_are_unread(tmp_path) -> None:
    1543:def test_a_kept_far_behind_change_stops_where_it_was(tmp_path, capsys, monkeypatch) -> None:
    [This command modified 2 files you've previously read: plugins/factory/scripts/train.py, tests/test_autopilot.py. Call Read before editing.]

### Call 92

Command:
    grep -n "def _kept_to_resolve" -A15 tests/test_land_base.py
Exit: 0
Output:
    1404:def _kept_to_resolve(root: Path, stale: Path, capsys, monkeypatch, by: str = "person") -> dict:
    1405-    """`train --begin` over the far-behind `stale` alone, no agent allowed to run, then `land` and
    1406-    the stack the reading names: the stack's output, its conflict met."""
    1407-    L = factory.train
    1408-    with monkeypatch.context() as patched:
    1409-        patched.setattr(factory, "cmd_agent", lambda *a, **k: pytest.fail("no agent at begin"))
    1410-        code, out = _run(capsys, L.cmd_train, root, begin=["001"], by=by)
    1411-    assert code == 0 and out["state"] == "begun", out
    1412-    code, out = _run(capsys, L.cmd_train, root)
    1413-    assert (out["next"], out["change"], out["ejected"]) == ("commit", stale.name, []), out
    1414-    code, out = _run(capsys, factory.landing.cmd_land, stale, "001", by)
    1415-    assert (code, out["state"]) == (0, "committed"), out
    1416-    code, reading = _run(capsys, L.cmd_train, root)
    1417-    assert (reading["next"], reading["change"]) == ("stack", stale.name), reading
    1418-    assert reading["onto"] == _git(root, "rev-parse", "main"), "onto the base's tip"
    1419-    code, out = _run(capsys, L.cmd_resolve, stale, "001", False, onto=reading["onto"])

### Call 93

Command:
    grep -n "_kept_to_resolve(" tests/*.py | head; timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_land_base.py -k "kept" tests/test_modules.py tests/test_suite_shape.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    tests/test_land_base.py:1404:def _kept_to_resolve(root: Path, stale: Path, capsys, monkeypatch, by: str = "person") -> dict:
    tests/test_land_base.py:1480:    stacked = _kept_to_resolve(root, stale, capsys, monkeypatch, by="auto")
    tests/test_land_base.py:1563:    _kept_to_resolve(root, stale, capsys, monkeypatch)
    .                                                                        [100%]
    1 passed, 403 deselected in 2.12s

### Call 94

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_land_base.py::test_a_kept_far_behind_change_stops_where_it_was tests/test_modules.py 2>&1 | tail -2; timeout 900 uv run --group dev pytest -q -p no:randomly --static tests/test_suite_shape.py 2>&1 | tail -2
Exit: 0
Stages: 4 0
Output:
    .........................................                                [100%]
    257 passed in 12.67s

    no tests ran in 0.01s

### Call 95

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses 2>&1 | tail -2; timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_train.py -k "answer or used or mark" tests/test_land_question.py -k "marked_record or asking_again" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 11.20s
    2 passed, 208 deselected in 1.34s

### Call 96

Command:
    timeout 900 uv run --group dev pytest -q -p no:randomly tests/test_train.py::test_a_persons_answer_begins_one_train tests/test_train.py::test_a_used_record_covers_no_change tests/test_train.py::test_any_mark_reads_as_used tests/test_train.py::test_a_begin_refused_before_its_train_leaves_the_answer tests/test_train.py::test_a_begin_that_cant_mark_its_answer_refuses tests/test_train.py::test_a_used_answer_holds_no_train_up tests/test_land_direct_train.py::test_way_direct_refuses_an_answer_already_used tests/test_land_direct_train.py::test_only_a_direct_train_records_its_way 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    29 passed in 15.90s

### Call 97

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 843 > /tmp/843-check.log 2>&1; echo "exit $?"; grep -E "FAILED|passed|failed|Remote gate|green|red" /tmp/843-check.log | tail -15 | cut -c1-250
Exit: 0
Stages: 0 0 0
Output:
    exit 0
    10 passed, 785 deselected in 1.50s
    Remote gate run 53236762101 dispatched
    Remote gate passed: run 53236762101
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed

### Call 98

Command:
    git status --short && git log --oneline -1 && git diff --stat && ls /tmp/843-* 2>/dev/null; rm -f /tmp/843-check.log
Exit: 0
Output:
     M tests/test_train.py
     M tests/train_driver.py
    ?? .sdlc/work/
    55a3e3ce4 Close 846-cards-follow-the-work
     docs/REFERENCE.md                         |   6 +-
     plugins/factory/README.md                 |  14 +-
     plugins/factory/scripts/autopilot.py      |  22 ++-
     plugins/factory/scripts/landing.py        |  56 +++++--
     plugins/factory/scripts/train.py          |  73 ++++++++-
     plugins/factory/skills/autopilot/SKILL.md |   3 +-
     plugins/factory/skills/land/SKILL.md      |   4 +-
     tests/test_autopilot.py                   |  84 ++++++++++
     tests/test_land.py                        |  67 ++++++++
     tests/test_land_base.py                   |  51 +++++-
     tests/test_land_direct_train.py           |  30 ++++
     tests/test_land_question.py               |  47 ++++++
     tests/test_train.py                       | 260 ++++++++++++++++++++++++++++++
     tests/train_driver.py                     |   5 +-
     14 files changed, 694 insertions(+), 28 deletions(-)
    /tmp/843-check.log

