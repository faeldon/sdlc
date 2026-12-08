# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ecf06700-6c12-4abe-95fb-0335a1d5713c
Task: build

### Call 1

Command:
    ls .sdlc/work/317-gate-queue-leftovers && cat .sdlc/work/317-gate-queue-leftovers/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      already happens, never before.
    - Windows keeps its own path (`msvcrt`), imported inside the function.

    ## Open questions

    - Should a gate behind the head read memory itself on each poll, or take the head's last reading?

    ## Approach

    Make `_flock_unlock()` and `_release()` call `fcntl.flock(fd, LOCK_UN)` before closing, as
    `_unlock()` does. Add the two `SLOT_GRACE` tests as 309's notes describe (monkeypatch the grace
    large, a thread drops the ticket ahead), checking each fails with the grace set to 0. Let a gate
    behind the head read memory pressure on its poll and park on `memory` when it holds, and test it.
    Run the gate.

    Nits taken in: 2026-12-08-9.
    ?? .sdlc/work/317-gate-queue-leftovers/
    c7f40854 File 2026-12-08-12
    b7b6a5cc Close 308-ready-wait-cleared
    3075c8cb A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready

### Call 2

Command:
    ls .sdlc/work/317-gate-queue-leftovers/runs; grep -n "_flock_unlock\|def _flock\|LOCK_UN\|msvcrt" scripts/closing.py scripts/board.py plugins/factory/scripts/factory.py scripts/sdlc.py; grep -n "def _release\|_release(" scripts/board.py
Exit: 0
Output:
    scripts/closing.py:60:    import msvcrt
    scripts/closing.py:67:            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
    scripts/closing.py:75:def _msvcrt_unlock(fd: int) -> None:
    scripts/closing.py:76:    import msvcrt
    scripts/closing.py:79:    msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
    scripts/closing.py:82:def _flock_lock(fd: int) -> None:
    scripts/closing.py:88:def _flock_unlock(fd: int) -> None:
    scripts/closing.py:93:_lock, _unlock = (_msvcrt_lock, _msvcrt_unlock) if os.name == "nt" else (_flock_lock, _flock_unlock)
    scripts/board.py:339:        import msvcrt
    scripts/board.py:342:        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
    scripts/sdlc.py:3534:        import msvcrt
    scripts/sdlc.py:3538:            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
    scripts/sdlc.py:3565:    fcntl.flock(fd, fcntl.LOCK_UN)
    plugins/factory/scripts/factory.py:4993:        import msvcrt
    plugins/factory/scripts/factory.py:4997:            msvcrt.locking(fd, msvcrt.LK_NBLCK, 1)
    plugins/factory/scripts/factory.py:5017:        import msvcrt
    plugins/factory/scripts/factory.py:5020:        msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)
    plugins/factory/scripts/factory.py:5024:    fcntl.flock(fd, fcntl.LOCK_UN)
    234:        _release(fd)
    335:def _release(fd: int) -> None:

### Call 3

Command:
    sed -n 40,140p scripts/closing.py; echo ----; sed -n 200,350p scripts/board.py; echo ---; cat .sdlc/work/317-gate-queue-leftovers/runs/step.md
Exit: 0
Output:
        if os.name == "nt":
            import msvcrt

            os.lseek(fd, 0, os.SEEK_SET)
            msvcrt.locking(fd, msvcrt.LK_UNLCK, 1)


    def _repo_id(home: Path) -> str:
        """Which repo a board shows, without its path: the first 16 hex digits of the SHA-256 of the
        main checkout's resolved POSIX path, the same from every worktree, which a second `board`
        compares before it calls a port's board its own."""
        return hashlib.sha256(home.resolve().as_posix().encode("utf-8")).hexdigest()[:16]

    ---
    STEP: build
    ROUND: 1
    LIMIT: 2
    REVIEWERS: code, behaviour
    SINCE: 2026-12-08T00:37:06Z
    DEPTH: light

### Call 4

Command:
    sed -n 4960,5030p plugins/factory/scripts/factory.py; grep -rn "_release\|_flock_unlock\|_unlock\b" tests/*.py | head -30
Exit: 0
Output:
    tests/test_deprecations.py:252:    code, report = _release(capsys, root, check_only=True)
    tests/test_deprecations.py:260:    assert _release(capsys, root, check_only=True)[0] == 0, "1.0.1 doesn't reach 1.5.0"
    tests/test_deprecations.py:261:    code, report = _release(capsys, root, check_only=True, version="2.0.0")
    tests/test_deprecations.py:269:    code, report = _release(capsys, root)
    tests/test_config_resolution.py:166:def test_retro_after_releases_is_a_whole_number(tmp_path: Path, capsys):
    tests/test_config_resolution.py:169:        "after_releases": 2, "evidence": [], "indicators": [], "test_times": [], "test_paths": [],
    tests/test_config_resolution.py:174:    (host / "config.toml").write_text("[retro]\nafter_releases = 3\n", encoding="utf-8")
    tests/test_config_resolution.py:176:    assert out["retro"]["after_releases"] == 3
    tests/test_config_resolution.py:179:        (host / "config.toml").write_text(f"[retro]\nafter_releases = {bad}\n", encoding="utf-8")
    tests/test_config_resolution.py:181:        assert out["retro"]["after_releases"] == 2, bad
    tests/test_config_resolution.py:182:        assert "retro.after_releases must be a whole number, 0 or more" in out["warnings"], bad
    tests/test_config_resolution.py:268:def test_the_release_section_resolves_with_its_defaults(tmp_path: Path, capsys):
    tests/test_config_resolution.py:481:def test_git_push_names_only_close_and_release(tmp_path: Path):
    tests/test_push.py:217:def _released_repo(tmp_path: Path, config: str) -> Path:
    tests/test_push.py:244:def test_release_pushes_main_and_the_tag_when_named(tmp_path, capsys) -> None:
    tests/test_push.py:245:    root = _released_repo(tmp_path, '[git]\npush = ["release"]\n')
    tests/test_push.py:246:    code, out = _run(capsys, sdlc.cmd_release, root, True)
    tests/test_push.py:248:    code, out = _run(capsys, sdlc.cmd_release, root)
    tests/test_push.py:255:def test_a_publish_command_release_left_is_named_with_the_push(tmp_path, capsys) -> None:
    tests/test_push.py:258:    root = _released_repo(tmp_path, 'publish = "true"\n[git]\npush = ["release"]\n')

### Call 5

Command:
    grep -n "def gate_slot\|SlotWaitExpired\|def _memory\|memory_pressure\|def queue_order\|SLOT_GRACE\|def _hand_slot\|class SlotWait" plugins/factory/scripts/factory.py scripts/sdlc.py | head -50
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5288:class MemoryWaitExpired(SlotWaitExpired):
    plugins/factory/scripts/factory.py:5290:    (237 R9): a `SlotWaitExpired`, so every handler of one catches it, naming memory."""
    plugins/factory/scripts/factory.py:5301:        return memory_pressure() is True
    plugins/factory/scripts/factory.py:5332:def gate_slot(
    plugins/factory/scripts/factory.py:5343:    `SLOT_WAIT` seconds: past it, `SlotWaitExpired` (`MemoryWaitExpired` when a slot was free but
    plugins/factory/scripts/factory.py:5372:            if held is None and not said and time.monotonic() - start < SLOT_GRACE:
    plugins/factory/scripts/factory.py:5373:                time.sleep(SLOT_GRACE_POLL)
    plugins/factory/scripts/factory.py:5385:                    raise SlotWaitExpired(round(time.monotonic() - start, 1))
    plugins/factory/scripts/factory.py:5470:def memory_pressure() -> bool | None:
    plugins/factory/scripts/factory.py:5617:    except SlotWaitExpired as e:
    plugins/factory/scripts/factory.py:5706:    except SlotWaitExpired as e:
    scripts/sdlc.py:3269:# (`SLOT_NAME`, `SLOT_POLL`, `SLOT_GRACE`, `CONFIG_FILE`, `DEFAULTS["gate_jobs"]`, `_try_lock()`,
    scripts/sdlc.py:3278:SLOT_GRACE = 0.25
    scripts/sdlc.py:3279:SLOT_GRACE_POLL = 0.01
    scripts/sdlc.py:3302:# `MEMORY_LOAD`, `MACOS_PRESSURE`, `pressure_of()`, `memory_pressure()`, `_short_of_memory()`),
    scripts/sdlc.py:3347:def memory_pressure() -> bool | None:
    scripts/sdlc.py:3392:        return memory_pressure() is True
    scripts/sdlc.py:3709:def _hand_slot(
    scripts/sdlc.py:3749:            if held is None and not said and time.monotonic() - start < SLOT_GRACE:
    scripts/sdlc.py:3750:                time.sleep(SLOT_GRACE_POLL)

### Call 6

Command:
    sed -n 5030,5470p plugins/factory/scripts/factory.py
Exit: 0
Output:
                    if line.startswith("some "):
                        fields = dict(f.split("=", 1) for f in line.split()[1:] if "=" in f)
                        return float(fields["avg10"]) >= MEMORY_PSI
                return None
            if system == "linux-meminfo":
                kb = {}
                for line in text.splitlines():
                    name, _, rest = line.partition(":")
                    if rest.split():
                        kb[name.strip()] = int(rest.split()[0])
                total, free = kb.get("MemTotal"), kb.get("MemAvailable")
                if not total or free is None:
                    return None
                return free < MEMORY_FREE * total
        except (ValueError, KeyError):
            return None
        return None


    def memory_pressure() -> bool | None:

### Call 7

Command:
    grep -n -i "memory" plugins/factory/README.md | head -30; sed -n 5600,5640p plugins/factory/scripts/factory.py; sed -n 5695,5730p plugins/factory/scripts/factory.py
Exit: 0
Output:
            busy = parking.busy_of(code, output, cfg, root)
        changed = sorted(p for p in set(before) | set(after) if before.get(p) != after.get(p))
        # Busy only with the tree as the check found it: a check that edited the change and answered
        # busy is a failed attempt, or the next attempt's snapshot would take the edit in unseen.
        if busy and not changed:
            return parking._gate_busy(root, folder, n, busy, cfg, land)
        verdict = "PASS" if code == 0 and not changed else "FAIL"
        # Checked again after the slot wait and the run, before the earlier record is read: one
        # rewritten by hand meanwhile would be vouched along with this attempt.
        if why := _unvouched_refusal(root, folder, path):
            why = why.replace("nothing was run", "this attempt was not recorded")
            return emit({"change": folder.name, "refusals": [why]}, 1)
        attempt = len((read_gate_file(path) or {"attempts": []})["attempts"]) + 1
        output = _placeholders(output, root)
        tail = "".join(f"    {line}\n" for line in output.rstrip().splitlines()[-GATE_TAIL:])
        tail = tail or "    (no output)\n"
        tree = f"changed: {', '.join(changed)}" if changed else "unchanged"
        section = (
            f"## Attempt {attempt}\n\nVerdict: {verdict}\nCommand: {command}\n"
            f"Build: {built}\nExit: {exit_text}\nSeconds: {seconds}\nWaited: {waited}\n"

### Call 8

Command:
    sed -n 280,300p plugins/factory/README.md; sed -n 3260,3310p scripts/sdlc.py; sed -n 3380,3400p scripts/sdlc.py; sed -n 3520,3570p scripts/sdlc.py; sed -n 3640,3800p scripts/sdlc.py
Exit: 0
Output:
    def _refused(why: str) -> int:
        print(json.dumps({"refusals": [why]}, indent=2, ensure_ascii=False))
        return 1


    def _ledger_dir(root: Path) -> Path | None:
        """The git common dir, where the factory's records ledger lives; None outside a repo."""
        common = _git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
        return Path(common) if common else None


    def _vouch(root: Path, folder: Path, path: Path, text: str) -> None:
        """Append the factory's records ledger line for `text`, about to be written to the hand
        gate's `path` in change `folder`, under the ledger's lock, as `factory.py`'s `_vouch()` does
        (pinned by `tests/test_records_ledger.py`): the factory reads a green hand gate only while the
        ledger vouches for it. Raises OSError when it can't, so no record is written unvouched."""
        where = _ledger_dir(root)
        if where is None:
            raise OSError("no git common dir to keep the records ledger in")
        line = factory_records.ledger_line(folder.name, path.relative_to(folder).as_posix(), text)

### Call 9

Command:
    grep -n "^def test\|SLOT_GRACE\|_short_of_memory\|memory" tests/test_gate_queue.py | head -80
Exit: 0
Output:
    121:def test_the_queue_copies_are_the_factorys(text: str) -> None:
    224:def test_a_waiting_gate_leaves_a_ticket_and_takes_it_away(tmp_path, monkeypatch) -> None:
    226:    slot wait expires, a memory wait expires, or an exception."""
    254:    monkeypatch.setattr(factory, "memory_pressure", lambda: True)
    257:    assert _tickets(root) == [], "a memory wait that expired left its ticket"
    262:    monkeypatch.setattr(factory, "_short_of_memory", boom)
    268:def test_a_freed_slot_goes_to_the_landing_first(tmp_path) -> None:
    283:def test_a_freed_slot_goes_to_the_change_others_wait_on(tmp_path) -> None:
    305:def test_each_gate_asks_its_level(tmp_path, monkeypatch, how, level) -> None:
    345:def test_dependents_count_open_changes_that_wait(tmp_path) -> None:
    362:def test_an_unreadable_intent_elsewhere_never_stops_the_count(tmp_path) -> None:
    373:def test_a_dead_ticket_is_ignored_and_cleared(tmp_path) -> None:
    387:def test_nothing_preempts_a_running_gate(tmp_path) -> None:
    399:def test_memory_pressure_holds_the_head_of_the_queue(tmp_path, monkeypatch) -> None:
    405:    monkeypatch.setattr(factory, "memory_pressure", lambda: True)
    425:def test_an_uncontested_gate_starts_as_before(tmp_path, capsys) -> None:
    448:def test_a_waiting_gate_says_its_place(tmp_path, capsys) -> None:
    511:def test_urgent_is_set_in_the_common_dir_alone(tmp_path, capsys) -> None:
    539:def test_urgent_is_the_persons_alone(tmp_path, capsys, monkeypatch) -> None:
    575:def test_status_shows_the_gate_queue(tmp_path, capsys, monkeypatch) -> None:

### Call 10

Command:
    sed -n 1,70p tests/test_gate_queue.py; sed -n 130,510p tests/test_gate_queue.py
Exit: 0
Output:
    def _urgent_file(root: Path) -> Path:
        return _common(root) / factory.URGENT_FILE


    def _main_and_tree(tmp_path: Path) -> tuple[Path, Path]:
        """The main checkout on `main` and the change's worktree, both committed clean."""
        root = _change(tmp_path)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "the change")
        _git(root, "checkout", "-q", "main")
        tree = root / ".claude" / "worktrees" / NAME
        _git(root, "worktree", "add", "-q", str(tree), NAME)
        (root / ".gitignore").write_text(".claude/\n", encoding="utf-8")
        _git(root, "add", ".gitignore")
        _git(root, "commit", "-q", "-m", "ignore worktrees")
        return root, tree


    @pytest.mark.portable

### Call 11

Command:
    grep -n "^def test\|_take_place\|gate_slot\|_hand_slot\|SLOT_GRACE\|_slot_unlock\|_unlock" tests/test_hand_gate.py | head -80
Exit: 0
Output:
    914:def test_a_hand_written_hand_gate_clears_nothing(repo, capsys) -> None:
    934:def test_a_hand_gate_record_forged_while_it_ran_is_never_appended_to(repo, capsys, tmp_path):
    960:def test_the_hand_gate_gives_its_check_the_share(repo, capsys, monkeypatch, tmp_path, factory_on):
    976:def test_the_share_copies_are_the_factorys(monkeypatch) -> None:
    1007:def test_a_hand_gate_waits_while_memory_is_short(repo, capsys, monkeypatch, tmp_path, factory_on):
    1031:def test_a_hand_gate_past_its_memory_wait_refuses(repo, capsys, monkeypatch, tmp_path) -> None:
    1052:def test_the_memory_copies_are_the_factorys() -> None:
    1075:def test_the_hand_gates_reading_follows_the_suites_switch(monkeypatch) -> None:
    1089:def test_check_sh_takes_the_share() -> None:
    1097:# A child waiting for one slot as `factory.gate_slot()` does at `argv[3]`'s level, or through
    1098:# `sdlc._hand_slot()` when `argv[3]` is `hand`, saying when it got it and holding it a moment.
    1106:    slot = mod._hand_slot(Path(sys.argv[2]), 1, "008-reopen-drafts", 60)
    1108:    slot = mod.gate_slot(Path(sys.argv[2]), 1, "009-landing", sys.argv[3])
    1126:def test_the_hand_gate_waits_its_turn(repo, tmp_path) -> None:
    1143:        # Past its `SLOT_GRACE`, so it has said its place before the landing comes.
    1171:def test_the_hand_gate_counts_its_dependents(repo) -> None:
    1192:def test_the_hand_gate_honours_the_urgent_file(repo) -> None:
    1223:def test_the_hand_gate_takes_its_ticket_away_on_every_way_out(repo, tmp_path, monkeypatch):
    1229:        with pytest.raises(sdlc.SlotTimeout), sdlc._hand_slot(repo, 1, NAME, 0.5):
    1238:    with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, 1, NAME, 0.5):

### Call 12

Command:
    sed -n 500,625p tests/test_hand_gate.py; sed -n 1000,1075p tests/test_hand_gate.py
Exit: 0
Output:
            got = sdlc.pressure_of(system, text)
            assert got is factory.pressure_of(system, text) is pressure, (system, text)
        names = ("MEMORY_POLL", "MEMORY_PSI", "MEMORY_FREE", "MEMORY_LOAD", "MACOS_PRESSURE",
                 "NO_MEMORY_READING")  # fmt: skip
        for name in names:
            assert getattr(sdlc, name) == getattr(factory, name), name
        assert _source_of("memory_pressure", sdlc) == _source_of("memory_pressure", factory)


    def _source_of(name: str, module) -> str:
        """The source of `module`'s top-level function `name`, read from its file: `conftest.py`
        stands a lambda in for the loaded `memory_pressure()`."""
        text = Path(module.__file__).read_text(encoding="utf-8")
        node = next(n for n in ast.parse(text).body if getattr(n, "name", None) == name)
        return ast.get_source_segment(text, node)


    @pytest.mark.real_memory
    @pytest.mark.portable
    def test_the_hand_gates_reading_follows_the_suites_switch(monkeypatch) -> None:

### Call 13

Command:
    sed -n 140,160p scripts/closing.py; grep -n "closing\._unlock\|_unlock(\|closing._lock\b" scripts/*.py | grep -v "def "; grep -rln "_main_lock\|_lock_held\|_msvcrt_unlock" tests/ 
Exit: 0
Output:
            return False
        depth = _lock_depth()
    scripts/closing.py:146:            _unlock(fd)
    scripts/board.py:336:    """The factory's `_unlock()`: Windows unlocks the byte; elsewhere closing the descriptor
    scripts/sdlc.py:3558:    """`factory.py`'s `_unlock()`: let go of a slot or ticket lock on `fd`, which stays open, so a
    scripts/sdlc.py:3561:        closing._unlock(fd)
    scripts/sdlc.py:3577:            _slot_unlock(fd)
    scripts/sdlc.py:3595:                _slot_unlock(fd)
    scripts/sdlc.py:3704:            _slot_unlock(fds[k])
    scripts/sdlc.py:3739:                _slot_unlock(fds[held])
    scripts/sdlc.py:3773:            _slot_unlock(fds[held])
    scripts/sdlc.py:3806:        # and `closing._unlock()` is the one copy of it.
    scripts/sdlc.py:3816:            closing._unlock(fd)
    tests/test_train.py
    tests/test_modules.py
    tests/test_board.py
    tests/test_bugs.py
    tests/test_register_lands.py
    tests/test_hand_gate.py
    tests/test_windows.py

### Call 14

Command:
    sed -n 3795,3825p scripts/sdlc.py; grep -n "_main_lock\|_msvcrt_unlock\|_flock\|_lock_held\|_release" tests/test_windows.py tests/test_modules.py tests/test_board.py | head -30
Exit: 0
Output:
                    f.write(line)
            finally:
                closing._unlock(fd)
        finally:
            os.close(fd)


    def _hand_vouched(root: Path, folder: Path, path: Path) -> bool:
        """Whether the hand gate's record at `path` is one a script wrote, by the factory's ledger
        (`factory_records.vouched_in()`)."""
        where = _ledger_dir(root)
        try:
    tests/test_modules.py:32:    "_msvcrt_unlock",
    tests/test_modules.py:33:    "_flock_lock",
    tests/test_modules.py:34:    "_flock_unlock",
    tests/test_modules.py:41:    "_main_lock",
    tests/test_windows.py:114:    monkeypatch.setattr(mod.closing, "_unlock", mod.closing._msvcrt_unlock)
    tests/test_windows.py:160:    with sdlc.closing._main_lock(root):
    tests/test_board.py:3852:    real = board._lock_held
    tests/test_board.py:3854:        board, "_lock_held", lambda home, name: calls.append(name) or real(home, name)

### Call 15

Command:
    sed -n 95,175p tests/test_windows.py; sed -n 3835,3870p tests/test_board.py
Exit: 0
Output:
        calls = []
        real = board._lock_held
        monkeypatch.setattr(
            board, "_lock_held", lambda home, name: calls.append(name) or real(home, name)
        )
        board.state(repo)
        assert calls == [], "the lock was tried with no state"
        _autopilot_state(repo)
        board.state(repo)
        assert calls == [factory.AUTOPILOT_RUN_LOCK], calls


    @pytest.mark.portable
    def test_a_running_autopilot_fills_the_band(repo) -> None:
        """245 R12: while another process holds the run lock, the band holds the run's id and start,
        its hours and dollars against their bounds, both budgets, the wave and the four counts, and
        the calls waiting for review."""
        state = _autopilot_state(repo)
        _costs(repo / ".sdlc" / "reports" / "autopilot" / RUN_ID, 1.25)
        _costs(repo / ".claude" / "worktrees" / "040-ap-landed" / ".sdlc" / "work" / "040-ap-landed",

### Call 16

Command:
    grep -rn "_take_place\|_slot_unlock\|_queue_at" tests/ | head; grep -n "real_memory\|NO_MEMORY" tests/conftest.py
Exit: 0
Output:
    tests/test_gate_queue.py:519:        assert factory.gate_queue_at(where)[0]["effective"] == "normal"
    tests/test_gate_queue.py:524:        assert factory.gate_queue_at(where)[0]["effective"] == "urgent"
    tests/test_gate_queue.py:530:        assert factory.gate_queue_at(where)[0]["effective"] == "normal"
    37:    gives no reading, and `SDLC_NO_MEMORY_READING=1` (the scripts' `NO_MEMORY_READING`) turns it off
    38:    in every child process a test starts (239); a test marked `real_memory` reads the machine, and
    40:    if request.node.get_closest_marker("real_memory"):
    41:        monkeypatch.delenv("SDLC_NO_MEMORY_READING", raising=False)
    43:    monkeypatch.setenv("SDLC_NO_MEMORY_READING", "1")

### Call 17

Command:
    cat templates/plan.md 2>/dev/null | head -40
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 18

Command:
    sed -n 1,40p tests/test_windows.py; grep -n "^import\|^from\|^board\|^factory\|^sdlc" tests/test_board.py | head -30
Exit: 0
Output:
    7:from __future__ import annotations
    9:import importlib.util
    10:import json
    11:import os
    12:import re
    13:import shutil
    14:import subprocess
    15:import sys
    16:import threading
    17:import time
    18:import urllib.error
    19:import urllib.parse
    20:import urllib.request
    21:from datetime import UTC, date, datetime
    22:from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
    23:from pathlib import Path
    25:import pytest
    37:sdlc = _load("sdlc_board_under_test", ROOT / "scripts" / "sdlc.py")
    38:factory = _load("factory_board_pins", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    39:board = sdlc._load_board()

### Call 19

Command:
    uv run --group dev pytest -q tests/test_windows.py::test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open tests/test_board.py::test_the_boards_release_lets_go_with_the_descriptor_still_open 2>&1 | tail -8
Exit: 0
Output:
    E            +  where False = <function _try_lock at 0x10d31f4c0>(12)
    E            +    where <function _try_lock at 0x10d31f4c0> = sdlc._try_lock

    tests/test_board.py:3838: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open
    FAILED tests/test_board.py::test_the_boards_release_lets_go_with_the_descriptor_still_open
    2 failed in 68.34s (0:01:08)

### Call 20

Command:
    sed -n 20,35p scripts/closing.py
Exit: 0
Output:
    its own names right after: every name this code shares with the rest of the script (`_git`,
    `load_config`, `work_rel`, `tracker` …) is read as `sdlc.<name>` when it runs, so a test's stand-in
    on the loaded `sdlc` module reaches it. `sdlc.py` calls this file's names as `closing.<name>`
    (`claim()` and `inbox-commit` take the lock, release and publish push, `main()` runs close), and
    the tests as `sdlc.closing.<name>`. `sdlc` is unbound while this file loads, so nothing evaluated
    at load (a default argument, a module-level statement) may read it.

    What it keeps: `_push()` is the core's one git push, never forced, called only by `cmd_publish`,
    and by `cmd_close` and `cmd_release` through `_push_plan()`; close holds `_main_lock()` from its
    merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
    `LOCK_HELD_ENV`; `fcntl` and `msvcrt` are imported only inside the functions that need them.
    The measure step reads a factory run's files on the change's branch through
    `sdlc.factory_records` (`scripts/factory_records.py`): the git reads are here (`_branch_files()`),
    the parsing is the module's.
    """

### Call 21

Command:
    uv run --group dev pytest -q tests/test_windows.py::test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open tests/test_board.py::test_the_boards_release_lets_go_with_the_descriptor_still_open 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 8.62s

### Call 22

Command:
    sed -i '' 's/^import json$/import json\nimport os/' tests/test_gate_queue.py 2>/dev/null; sed -n 8,20p tests/test_gate_queue.py; ls tests/*-E 2>/dev/null
Exit: 1
Output:
    from __future__ import annotations

    import importlib.util
    import json
    import os
    import re
    import subprocess
    import sys
    import threading
    import time
    from pathlib import Path

    import pytest
    (eval):1: no matches found: tests/*-E

### Call 23

Command:
    sed -n 1,60p tests/test_hand_gate.py; sed -n 1215,1260p tests/test_hand_gate.py
Exit: 0
Output:
    def test_the_hand_gate_takes_its_ticket_away_on_every_way_out(repo, tmp_path, monkeypatch):
        """309 R14, R9, C3: a hand gate that gives up on a slot or on memory leaves no ticket, and a
        dead ticket ahead of it is removed while it waits."""
        _dead_ahead(repo)
        child = _hold(HOLD_FACTORY, str(FACTORY_PY), str(repo), "60", str(tmp_path / "released"))
        try:
            with pytest.raises(sdlc.SlotTimeout), sdlc._hand_slot(repo, 1, NAME, 0.5):
                pass
        finally:
            child.kill()
            child.wait()
        assert _ticket_count(repo) == 0, "a slot timeout, or the dead ticket, left a file"
        _dead_ahead(repo)
        monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.1)
        monkeypatch.setattr(sdlc, "memory_pressure", lambda: True)
        with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, 1, NAME, 0.5):
            pass
        assert _ticket_count(repo) == 0, "a memory timeout, or the dead ticket, left a file"

### Call 24

Command:
    grep -n "def _ticket_count\|def _dead_ahead\|^import threading\|def _until" tests/test_hand_gate.py; sed -n 1260,1300p tests/test_hand_gate.py
Exit: 0
Output:
    1119:def _until(what) -> None:
    1188:def _ticket_count(repo: Path) -> int:
    1212:def _dead_ahead(repo: Path) -> None:

### Call 25

Command:
    sed -n 1115,1130p tests/test_hand_gate.py; sed -n 1185,1195p tests/test_hand_gate.py; wc -l tests/test_hand_gate.py
Exit: 0
Output:
            time.sleep(0.05)


    def test_the_hand_gate_waits_its_turn(repo, tmp_path) -> None:
        """309 R14: a hand gate waiting first keeps a ticket at `normal` with its change's dependents
        and says its place, and a landing's gate that came later takes the freed slot ahead of it;
        both tickets are gone after."""
        _write(repo / ".sdlc" / "work" / "010-waits" / "intent.md",
        assert sdlc._hand_dependents(repo, NAME) == 3


    def _ticket_count(repo: Path) -> int:
        return len(list(_common(repo).glob("sdlc-factory-gate-ticket-*")))


    def test_the_hand_gate_honours_the_urgent_file(repo) -> None:
        """309 R14, C2: a change the person marked urgent ranks `urgent` in the queue the hand gate,
        `status` and the board read, ahead of an older `normal` ticket with more dependents."""
        common = _common(repo)
        1240 tests/test_hand_gate.py

### Call 26

Command:
    cat >> tests/test_hand_gate.py <<'EOF'


    def test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait(
        repo, capsys, monkeypatch
    ) -> None:
        """317, for 309 R12: `_hand_slot()` as `gate_slot()`: two slots, one held, a live ticket ahead
        dropped just after the hand gate's own appears. Within `SLOT_GRACE` it takes the free slot
        with no wait and says nothing; with no grace it would say it waits."""
        monkeypatch.setattr(sdlc, "SLOT_GRACE", 5.0)
        where = _common(repo)
        taken = os.open(where / sdlc.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
        token, fd = factory._take_ticket(where, "009-ahead", "land", 0)

        def drop() -> None:
            _until(lambda: _tickets_in(repo) == 2)
            factory._drop_ticket(where, token, fd)

        thread = threading.Thread(target=drop)
        try:
            assert sdlc._try_lock(taken)
            thread.start()
            with sdlc._hand_slot(repo, 2, NAME, 60) as (slot, waited):
                assert (slot, waited) == (1, 0.0)
        finally:
            thread.join(timeout=30)
            os.close(taken)
        assert capsys.readouterr().err == ""
        assert _ticket_count(repo) == 0
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 27

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_the_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait tests/test_hand_gate.py::test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 17.38s

### Call 28

Command:
    grep -n '"SLOT_GRACE", 5.0' tests/test_gate_queue.py tests/test_hand_gate.py
Exit: 0
Output:
    tests/test_gate_queue.py:450:    monkeypatch.setattr(factory, "SLOT_GRACE", 5.0)
    tests/test_hand_gate.py:1250:    monkeypatch.setattr(sdlc, "SLOT_GRACE", 5.0)

### Call 29

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_the_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait tests/test_hand_gate.py::test_the_hand_gates_grace_keeps_a_gate_ahead_that_has_just_gone_from_counting_as_a_wait 2>&1 | grep -E "^E |passed|failed" | head -10
Exit: 0
Output:
    E               assert (1, 0.3) == (1, 0.0)
    E
    E                 At index 1 diff: 0.3 != 0.0
    E                 Use -v to get more diff
    E               assert (1, 0.3) == (1, 0.0)
    E
    E                 At index 1 diff: 0.3 != 0.0
    E                 Use -v to get more diff
    2 failed in 2.44s

### Call 30

Command:
    grep -n "HAND_MEMORY_LINE =" tests/test_hand_gate.py && cat >> tests/test_hand_gate.py <<'EOF'


    def test_a_hand_gate_behind_the_head_waits_on_memory(repo, capsys, monkeypatch) -> None:
        """317: `_hand_slot()` as `gate_slot()`: under pressure, behind the head with a slot free, it
        says, and gives up on, memory (`MemoryTimeout`), never a busy slot; with every slot held it
        still waits on the slot."""
        monkeypatch.setattr(sdlc, "MEMORY_POLL", 0.05)
        monkeypatch.setattr(sdlc, "memory_pressure", lambda: True)
        where = _common(repo)
        slot_line = f"{NAME}: waiting for a gate slot (1 of 1 in use), up to 0.5 seconds"
        token, fd = factory._take_ticket(where, "009-ahead", "land", 0)
        try:
            with pytest.raises(sdlc.MemoryTimeout), sdlc._hand_slot(repo, 1, NAME, 0.5):
                pass
            err = capsys.readouterr().err.splitlines()
            assert err == [HAND_MEMORY_LINE + "0.5 seconds"], err
            taken = os.open(where / sdlc.SLOT_NAME.format(0), os.O_RDWR | os.O_CREAT, 0o644)
            try:
                assert sdlc._try_lock(taken)
                with pytest.raises(sdlc.SlotTimeout) as raised, sdlc._hand_slot(repo, 1, NAME, 0.5):
                    pass
            finally:
                os.close(taken)
            assert not isinstance(raised.value, sdlc.MemoryTimeout)
            err = capsys.readouterr().err.splitlines()
            assert err[0] == slot_line and not any("memory" in line for line in err), err
        finally:
            factory._drop_ticket(where, token, fd)
        assert _ticket_count(repo) == 0
    EOF
Exit: 0
Output:
    991:HAND_MEMORY_LINE = f"{NAME}: waiting for memory (the machine reports memory pressure), up to "

### Call 31

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_a_gate_behind_the_head_waits_on_memory tests/test_hand_gate.py::test_a_hand_gate_behind_the_head_waits_on_memory 2>&1 | grep -E "^E  |Failed|passed|failed" | head -12
Exit: 0
Output:
    E                       factory_under_test.SlotWaitExpired: no gate slot came free in 0.5s
    E                       sdlc_hand_gate.SlotTimeout
    2 failed in 5.08s

### Call 32

Command:
    grep -rn "_take_place" plugins/ scripts/ | grep -v "def _take_place"
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5362:            held, free = _take_place(fds, place)
    scripts/sdlc.py:3694:    """`factory.py`'s `_take_place()`: one slot when at least `place + 1` are free now."""
    scripts/sdlc.py:3737:            held = _take_place(fds, place)

### Call 33

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_a_gate_behind_the_head_waits_on_memory tests/test_hand_gate.py::test_a_hand_gate_behind_the_head_waits_on_memory 2>&1 | grep -E "^E  |passed|failed" | head -12
Exit: 0
Output:
    2 passed in 4.40s

### Call 34

Command:
    grep -n -i "memory pressure\|head of the line" docs/REFERENCE.md plugins/factory/README.md README.md docs/*.md | head
Exit: 0
Output:
    docs/CONTRIBUTING.md:91:divided by `gate_jobs`), else one per core. No test reads this machine's memory pressure:
    docs/REFERENCE.md:247:takes a free slot it also reads the machine's memory pressure (macOS's kernel pressure level of
    docs/REFERENCE.md:250:slot go, prints `NNN-slug: waiting for memory (the machine reports memory pressure)` once, and
    docs/REFERENCE.md:938:memory pressure before it takes a free slot (*The machine's share*), printing `NNN-slug: waiting
    docs/REFERENCE.md:939:for memory (the machine reports memory pressure), up to 30 minutes` once, on the same 30-minute
    plugins/factory/README.md:286:  "${SDLC_CPUS:-auto}"`, `make -j`, `--jobs`) or ignore. A gate also waits out memory pressure
    plugins/factory/README.md:298:  skipped and cleared, and memory pressure holds the head of the line as it holds any gate. A
    docs/REFERENCE.md:247:takes a free slot it also reads the machine's memory pressure (macOS's kernel pressure level of
    docs/REFERENCE.md:250:slot go, prints `NNN-slug: waiting for memory (the machine reports memory pressure)` once, and
    docs/REFERENCE.md:938:memory pressure before it takes a free slot (*The machine's share*), printing `NNN-slug: waiting

### Call 35

Command:
    sed -n 244,256p docs/REFERENCE.md; sed -n 296,300p plugins/factory/README.md
Exit: 0
Output:
    ```

    So `gate_jobs` gates at once fill the machine once, not `gate_jobs` times. Before a factory gate
    takes a free slot it also reads the machine's memory pressure (macOS's kernel pressure level of
    warn or worse, Linux's PSI `some avg10` of 10 or more, else `MemAvailable` under a tenth of
    `MemTotal`, Windows' memory load of 90% or more): while the machine reports pressure it lets the
    slot go, prints `NNN-slug: waiting for memory (the machine reports memory pressure)` once, and
    reads again every 5 seconds. The slot wait and the memory wait share one clock, at most
    `SLOT_WAIT` (an hour): past it a build round's gate parks the change on `memory` (held by `other
    processes`), a landing's gate stops the train naming memory, and `factory.py check` exits 1 with
    `no memory came free in …`. A platform with no reading, or a reading that fails, never waits.

    ### A host resource the check waits on: the factory's `[park]`
      longest. A `normal` gate that has waited 30 minutes counts as `urgent`, ahead of fresher build
      gates however many changes wait on them, and still behind every landing's gate. Nothing pre-empts a gate already running, a gate gone (its ticket's lock free) is
      skipped and cleared, and memory pressure holds the head of the line as it holds any gate. A
      waiting gate prints its place after its waiting line, and again when the place or the level
      changes: `NNN-slug: place 2 in line for a gate slot (normal; 1 open changes wait on it; waited

### Call 36

Command:
    uv run --group dev pytest -q -n auto tests/test_gate_queue.py tests/test_hand_gate.py tests/test_windows.py tests/test_modules.py 2>&1 | tail -3
Exit: 0
Output:
    ........................................................................ [ 80%]
    ....................................................................     [100%]
    356 passed in 19.00s

### Call 37

Command:
    uv run --group dev ruff check scripts plugins tests && uv run --group dev ruff format --check scripts plugins tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    195 files already formatted

### Call 38

Command:
    uv run --group dev pytest -q tests/test_board.py -k "release or autopilot or run_lock or unattended or train_run" 2>&1 | tail -2
Exit: 0
Output:
    ......................                                                   [100%]
    22 passed, 405 deselected in 32.89s

### Call 39

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 317 2>&1 | tail -15
Exit: 0
Output:
    Command did not complete within its 600s timeout and was moved to the background (ID: b5z7s6qgf). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-317-gate-queue-leftovers/ecf0670

### Call 40

Command:
    for i in $(seq 115); do grep -qE "passed|failed|error|Error" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-317-gate-queue-leftovers/ecf06700-6c12-4abe-95fb-0335a1d5713c/tasks/b5z7s6qgf.output 2>/dev/null && break; sleep 5; done; tail -15 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-317-gate-queue-leftovers/ecf06700-6c12-4abe-95fb-0335a1d5713c/tasks/b5z7s6qgf.output
Exit: 0
Output:
    (Bash completed with no output)

### Call 41

Command:
    for i in $(seq 110); do test -s /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-317-gate-queue-leftovers/ecf06700-6c12-4abe-95fb-0335a1d5713c/tasks/b5z7s6qgf.output && break; sleep 5; done; tail -15 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-317-gate-queue-leftovers/ecf06700-6c12-4abe-95fb-0335a1d5713c/tasks/b5z7s6qgf.output
Exit: 0
Output:
    [killed]

## Run 2

Session: ecf06700-6c12-4abe-95fb-0335a1d5713c
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_windows.py::test_the_main_locks_unlock_lets_go_with_the_descriptor_still_open tests/test_board.py::test_the_boards_release_lets_go_with_the_descriptor_still_open
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 1.37s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_gate_queue.py::test_a_gate_behind_the_head_waits_on_memory tests/test_hand_gate.py::test_a_hand_gate_behind_the_head_waits_on_memory
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 2.62s

### Call 3

Command:
    uv run --group dev pytest -q -n auto tests/test_gate_queue.py tests/test_hand_gate.py tests/test_windows.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 20%]
    ........................................................................ [ 40%]
    ........................................................................ [ 60%]
    ........................................................................ [ 80%]
    ....................................................................     [100%]
    356 passed in 36.14s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_board.py -k "release or autopilot or run_lock or unattended or train_run"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......................                                                   [100%]
    22 passed, 405 deselected in 32.52s

