# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3ede5d55-db91-417a-96ac-4a9e7f37ec29
Task: build

### Call 1

Command:
    ls .sdlc/work/501-stalled-says-how-long && cat .sdlc/work/501-stalled-says-how-long/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Add one small formatter for an idle span in words (`25 minutes`, `2 hours`, `3 days`, singular at
    one), beside `_ago()` in `scripts/sdlc.py`, and use it in the status printer's Stalled line and in
    `board.py`'s `yours()` (as `sdlc.<name>`), each from the stall's `since` and the record's `now`.
    Change `paintDeploy()`'s empty sentence to `No open deploy for ${open.deploy} now.`. Move the pins
    in `tests/test_board.py` (the `yours` table's stalled row, the stalled `detail`, the deploy drawer
    test's sentence) and `tests/test_stalled.py` to the new words, and add a case for the hour and day
    forms of the formatter.

    Nits taken in: 2026-12-20-32.
    </content>
    </invoke>
    <invoke name="Bash">
    <parameter name="command">cd <path-to-clone> && uv run --quiet --script "<path-to-clone>/plugins/factory"/scripts/factory.py start 2026-12-20-31 --for build > /private/tmp/claude-501/s/4494111
    import json;d=json.load(open('/private/tmp/claude-501/s/449411126887/scratchpad/s31.json'))
    print('refusals',d.get('refusals'));print('warnings',d.get('warnings'))
    print('waits_on',json.dumps(d.get('waits_on'))[:1500]); print('hold',json.dumps(d.get('hold'))[:600])
    print('QUESTION:',d.get('question'));print('PREVIEW:');print(d.get('preview'))"?? .sdlc/work/501-stalled-says-how-long/
    fd7f1961 Close 498-bare-number-citations-match
    0206993c Read a reply through `_own_folder()` before `_placeholders()` so a bare-number folder citation matches its record
    7562e9b4 Close 496-deploy-test-sigkill-on-windows

### Call 2

Command:
    tail -c 600 .sdlc/work/501-stalled-says-how-long/intent.md | cat -A | tail -8; ls -R .sdlc/work/501-stalled-says-how-long/runs
Exit: 0
Output:
    cat: illegal option -- A
    usage: cat [-belnstuv] [file ...]
    builder.sessions
    machine-use.jsonl
    machine-waits.jsonl
    session-start.jsonl

### Call 3

Command:
    tail -5 .sdlc/work/501-stalled-says-how-long/intent.md
Exit: 0
Output:
    <parameter name="command">cd <path-to-clone> && uv run --quiet --script "<path-to-clone>/plugins/factory"/scripts/factory.py start 2026-12-20-31 --for build > /private/tmp/claude-501/s/4494111
    import json;d=json.load(open('/private/tmp/claude-501/s/449411126887/scratchpad/s31.json'))
    print('refusals',d.get('refusals'));print('warnings',d.get('warnings'))
    print('waits_on',json.dumps(d.get('waits_on'))[:1500]); print('hold',json.dumps(d.get('hold'))[:600])
    print('QUESTION:',d.get('question'));print('PREVIEW:');print(d.get('preview'))"

### Call 4

Command:
    grep -n "Nits taken" -A20 .sdlc/work/501-stalled-says-how-long/intent.md; uv run --quiet --script scripts/sdlc.py vet 2>&1 | grep -n 501 | head
Exit: 0
Output:
    90:Nits taken in: 2026-12-20-32.
    91-</content>
    92-</invoke>
    93-<invoke name="Bash">
    94-<parameter name="command">cd <path-to-clone> && uv run --quiet --script "<path-to-clone>/plugins/factory"/scripts/factory.py start 2026-12-20-31 --for build > /private/tmp/claude-501/s/4494
    95-import json;d=json.load(open('/private/tmp/claude-501/s/449411126887/scratchpad/s31.json'))
    96-print('refusals',d.get('refusals'));print('warnings',d.get('warnings'))
    97-print('waits_on',json.dumps(d.get('waits_on'))[:1500]); print('hold',json.dumps(d.get('hold'))[:600])
    98-print('QUESTION:',d.get('question'));print('PREVIEW:');print(d.get('preview'))"
    2:    ⚠  .sdlc/work/501-stalled-says-how-long: intent.md is still the template at stage: build

### Call 5

Command:
    grep -n "_ago\b\|def _ago\|since\b.*UTC\|UTC" scripts/sdlc.py | head -30; grep -n "since\|UTC\|def yours\|\"now\"\|now" scripts/board.py | head -60; grep -n "No open deploy" -r scripts tests docs plugins README.md
Exit: 0
Output:
    727:def yours(entry: dict) -> dict | None:
    774:        state, words = "stalled", f"Stalled at {stall['step']} since {stall['since'][11:16]} UTC"
    793:        *([f"stalled at {stall['step']} since {stall['since'][11:16]} UTC"] if stall else []),
    870:def _since(text: str | None) -> float | None:
    873:    return datetime.strptime(text, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC).timestamp()
    877:    entry: dict, folder: Path, problems: list[str], history: dict | None, now: float
    884:        return _mend_progress(entry, mend, now)
    895:        return _land_progress(entry, folder, problems, history, now)
    896:    if spec := _spec_progress(entry, folder, now):
    901:    blank = {"round": None, "limit": None, "reviewers": [], "since": None, "stuck": [],
    952:    start = rec.get("at") or _since(rec["since"])
    953:    elapsed = max(0, round(now - start)) if running and start is not None else None
    985:def _spec_progress(entry: dict, folder: Path, now: float) -> dict | None:
    1002:    started = sdlc.factory_records.spec_running(folder, now)
    1011:        "elapsed": None if waits else max(0, round(now - started)), "typical": None,
    1016:def _mend_progress(entry: dict, mend: dict, now: float) -> dict:
    1019:    after), labelled `mending <role>`, its time running since the mend started, with no typical
    1020:    figure, since a mend is open-ended."""
    1031:    start = _since(mend["since"])
    scripts/board.html:1873:    : h("p", { class: "empty" }, `No open deploy for ${open.deploy} now: sdlc.py deployed cleared it.`)));

### Call 6

Command:
    sed -n 6905,6935p scripts/sdlc.py; sed -n 14185,14210p scripts/sdlc.py; sed -n 727,800p scripts/board.py; sed -n 565,575p scripts/board.py; sed -n 630,640p scripts/board.py
Exit: 0
Output:
                read(sdlc.factory_records.PARKED.as_posix(),
                     lambda: sdlc.factory_records.park(folder, sdlc._park_deadline_at(home, trunk)),
                     None)
                if rec["stage"] == "build"
                else None
            )  # fmt: skip
            entry["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
            entry["progress"] = read(
                sdlc.factory_records.STEP.as_posix(),
        # What an approving hold approves (303), so its next step names the approved run.
        entry["held_approves"] = sdlc.factory_records.held_approves(folder) if entry["held"] else None
        entry["problems"] = problems
        entry["spec_filled"] = "spec.md" in entry["artifacts"] and "spec.md" not in entry["unfilled"]
        # A step its supervisor owes, with nothing running on it (435 R11), as `status` reads it.
        if entry["mode"] == "factory":
            entry["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        fields = read(
            sdlc.factory_records.OWED.as_posix(),
            lambda: (stall or sdlc._stall_reading(home))(folder, entry),
            {"owed": None, "live": None, "autopilot_held": False},

### Call 7

Command:
    sed -n 14340,14375p scripts/sdlc.py; grep -n "def stalled_of" -A40 scripts/factory_records.py | grep -n "since\|now" ; grep -n "since\|UTC\|minutes" tests/test_stalled.py | head -30; grep -n "since.*UTC\|No open deploy\|deployed cleared" tests/test_board.py
Exit: 0
Output:
            rec["shipping"] = reading["shipping"] = shipping_of(
                home, reading["change"], rec["stage"], now
            )
            rec["needs"], rec["answered"] = needs_of(reading), answered(reading)
            rec["mend_running"] = mend_running(reading)
            # Its board column, by the one rule: how far a change built by hand has got, too.
    26:def _stamp(minutes_ago: float, now: str = NOW) -> str:
    27:    when = datetime.strptime(now, "%Y-%m-%dT%H:%M:%SZ") - timedelta(minutes=minutes_ago)
    48:        "step": "gate", "round": 1, "since": _stamp(30), "by": "agent build",
    76:def test_stalled_of_only_past_the_minutes() -> None:
    77:    minutes = sdlc.factory_records.STALL_MINUTES
    78:    inside = _rec()["owed"] | {"at": _stamp(minutes)}
    80:    past = _rec()["owed"] | {"at": _stamp(minutes + 1)}
    146:    assert "reopen-drafts" in body and "stalled at gate since" in body, body
    169:    assert row["state"] == "stalled" and row["words"].startswith("Stalled at gate since "), row
    4085:    since = datetime.fromtimestamp(time.time() - ago, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    6034:        "said": "290-open-two's deploy is running since 04:41 UTC: make deploy 290",
    6153:    assert "sdlc.py deployed cleared it." in script
    6676:    ("stalled", {"stalled": STALL}, None, "Stalled at arbitrate since 09:05 UTC"),
    6831:    assert stalled["detail"] == ["stalled at arbitrate since 09:05 UTC"], stalled["detail"]

### Call 8

Command:
    sed -n 120,175p tests/test_stalled.py; grep -n "^STALL\b\|^STALL =" -A4 tests/test_board.py; sed -n 6640,6700p tests/test_board.py; sed -n 6810,6835p tests/test_board.py; sed -n 6140,6160p tests/test_board.py
Exit: 0
Output:
        `innerHTML`, since a tail line is the host's raw output; a click on a deploy card opens it, a
        poll repaints it, saying so once the entry is gone, and closing it returns to the card."""
        _, script = _page_parts()
        for name in ("deployCard", "deployView", "deployMeta", "openDeploy", "paintDeploy"):
            body = re.search(rf"^function {name}\([^)]*\) \{{(.*?)^\}}", script, re.S | re.M)
            assert body, name
            assert "innerHTML" not in body.group(1), name
        for name in ("deployCard", "deployView", "deployMeta", "paintDeploy"):
            body = re.search(rf"^function {name}\([^)]*\) \{{(.*?)^\}}", script, re.S | re.M)
            assert "h(" in body.group(1), name
        assert "openDeploy(b.dataset.deploy)" in script
        assert "if (open && open.deploy) paintDeploy();" in script
        assert "sdlc.py deployed cleared it." in script
        close = re.search(r"^function closeDrawer\(\) \{(.*?)^\}", script, re.S | re.M).group(1)
        assert "data-deploy" in close


    @pytest.mark.portable
    def test_icons_are_built_never_parsed() -> None:
        """455 R14: one SVG builder makes every SVG node by name in the SVG namespace and sets each

### Call 9

Command:
    grep -n "^def _decided" -A22 tests/test_board.py; grep -n "ROW_STATES" tests/test_board.py; grep -n "def _age" -A10 tests/test_stalled.py; grep -n "def stalled_of" -A30 scripts/factory_records.py | head -45
Exit: 0
Output:
    6635-    card["answered"] = sdlc.answered(card)
    6636-    card.update(board.unbuilt_row(card))
    6637-    card["next"] = board.next_action(card)
    6638-    card["column"] = sdlc.column(card)
    6639-    card["yours"] = board.yours(card)
    6640-    return card
    6641-
    6642-
    6643-LAND_STOP = {"kind": "land", "stopped": True, "after": "gate", "steps": [],
    6644-             "problems": ["the gate was red: `uv run --group dev pytest -q`"]}  # fmt: skip
    6645-UNBUILT = [{"id": "D1", "source": "code round 1", "question": "page at 50"}]
    6646-STALL = {"step": "arbitrate", "round": 2, "since": "2026-12-19T09:05:00Z", "by": None,
    6647-         "command": "/sdlc-factory:build 060"}  # fmt: skip
    6648-STOP = {"way": "rerun", "problems": ["round-1 code.md holds no VERDICT"],
    6655:ROW_STATES = [
    6708:    for _, fields, _, _ in ROW_STATES:
    6717:@pytest.mark.parametrize("state,fields,icon,words", ROW_STATES)
    6800:    for state, fields, _, _ in ROW_STATES:
    6842:    """A page card for each of `ROW_STATES`: `CARD`'s fields under the row's own."""
    6843:    return [{**CARD, **_decided(**fields)} for _, fields, _, _ in ROW_STATES]

### Call 10

Command:
    grep -n "_age\b\|def _age" tests/test_stalled.py | head -3; grep -rn "def stalled_of" scripts/ plugins/ | head; 
Exit: 0
Output:
    20:from test_factory_sweep import HOLD_LOCK, SCRIPTS, _age, _args, _folder
    135:    _age(root, 30)
    scripts/sdlc.py:7825:def stalled_of(rec: dict) -> dict | None:

### Call 11

Command:
    sed -n 7825,7860p scripts/sdlc.py; grep -n "Stalled at\|stalled at .* since\|since HH" -r docs README.md plugins/factory/README.md scripts/*.md 2>/dev/null | head
Exit: 0
Output:
            idle = datetime.strptime(rec["now"], fmt) - datetime.strptime(owed["at"], fmt)
        except (KeyError, TypeError, ValueError):
            return None
        if idle.total_seconds() <= factory_records.STALL_MINUTES * 60:
            return None
        return {"step": owed["next"], "round": owed.get("round"), "since": owed["at"],
                "by": owed.get("by"), "command": f"/sdlc-factory:build {rec.get('id')}"}  # fmt: skip


    def waiting_on(rec: dict, open_changes: list[str]) -> list[str]:
        """The numbers on a change's `depends_on` (`rec["depends_on"]`, as ints or text) that name a
        change in `open_changes` (the names of `status`'s open and ready-to-close changes, the dropped
        left out), in order, matched by `names_change()`: what it waits on to land (291). The factory's
        `dep_states()` reads the same, pinned by a shared fixture. It reads nothing itself."""
        me = f"{rec.get('id')}-{rec.get('slug')}"
        found: list[str] = []
        for dep in rec.get("depends_on") or []:
            name = next((n for n in open_changes if names_change(n, str(dep)) and n != me), None)
            number = DIR_RE.match(name).group(1) if name else None
    (eval):1: no matches found: scripts/*.md

### Call 12

Command:
    git grep -n -i "stalled at\|since .*UTC\|deployed cleared\|No open deploy" -- docs README.md plugins '*.md' | grep -v "^.sdlc/work" | head -20
Exit: 75
Output:
    501-stalled-says-how-long: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 13

Command:
    git grep -n -i "stalled at\|since .*UTC\|deployed cleared\|No open deploy" -- docs README.md plugins '*.md' | grep -v "^.sdlc/work" | head -20
Exit: 75
Output:
    501-stalled-says-how-long: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 14

Command:
    wc -l .sdlc/work/501-stalled-says-how-long/intent.md && tail -3 .sdlc/work/501-stalled-says-how-long/intent.md
Exit: 75
Output:
    501-stalled-says-how-long: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 15

Command:
    uv run --group dev pytest -q tests/test_stalled.py -k "idle_for or stalled_section or board_state_carries" -p no:cacheprovider 2>&1 | tail -8
Exit: 75
Output:
    501-stalled-says-how-long: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 16

Command:
    grep -n '"now"\|\["now"\]\|a\["at"\]\|"at": ' scripts/sdlc.py | sed -n 1,40p
Exit: 75
Output:
    501-stalled-says-how-long: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 17

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_stalled.py tests/test_board.py -k "idle_for or stalled_section or board_state_carries or yours_carries or row_states or deploy_drawer_is_built or the_row" 
Exit: 0
Output:
    Using CPython 3.12.10
    Creating virtual environment at: .venv
    Installed 12 packages in 32ms
    ..............                                                           [100%]
    14 passed, 642 deselected in 43.80s

### Call 18

Command:
    sed -n 6719,6722p tests/test_board.py; grep -n "def test_the_deploy_drawer" tests/test_board.py; git grep -n -i "stalled at .* since\|since .* UTC\|deployed cleared\|No open deploy" -- docs README.md plugins scripts tests ':!.sdlc/work'; tail -3 .sdlc/work/501-stalled-says-how-long/intent.md
Exit: 0
Output:
    @pytest.mark.portable
    @pytest.mark.parametrize("state,fields,icon,words", ROW_STATES)
    def test_each_state_has_its_row(state, fields, icon, words) -> None:
    6139:def test_the_deploy_drawer_is_built_by_h() -> None:
    docs/REFERENCE.md:1017:<step> since HH:MM UTC: /sdlc-factory:build NNN`, the command that reads the run again and takes
    docs/REFERENCE.md:1103:land it`), a stall (`Stalled at arbitrate since 09:05 UTC`), a Ready built by hand (`Ready · ship
    scripts/board.html:1873:    : h("p", { class: "empty" }, `No open deploy for ${open.deploy} now.`)));
    scripts/sdlc.py:4868:            since = f"{at.group(1)} UTC" if at else "an unknown time"
    tests/test_board.py:4085:    since = datetime.fromtimestamp(time.time() - ago, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    tests/test_board.py:6034:        "said": "290-open-two's deploy is running since 04:41 UTC: make deploy 290",
    tests/test_board.py:6154:    assert "`No open deploy for ${open.deploy} now.`" in script
    tests/test_board.py:6155:    assert "deployed cleared it" not in script
    tests/test_deploy.py:600:        (DEPLOYING, True, "009-other's deploy is running since 04:41 UTC: make deploy 9"),
    tests/test_deploy.py:649:        "said": "009-other's deploy is running since 04:41 UTC: make deploy 9",
    tests/test_status.py:229:    running = "290-open-two's deploy is running since 04:41 UTC: make deploy 290"
    forms of the formatter.

    Nits taken in: 2026-12-20-32.

### Call 19

Command:
    sed -n 1012,1020p docs/REFERENCE.md; sed -n 1100,1106p docs/REFERENCE.md
Exit: 0
Output:
    train's gate, and a factory landing in flight on its change's line. The board's next step says the
    same.

    `■ Stalled`, just above Needs you and printed only when it holds a change, lists each factory
    change at `build` left idle at a step only its supervisor takes: its line, and under it `stalled at
    <step> since HH:MM UTC: /sdlc-factory:build NNN`, the command that reads the run again and takes
    the step. A change is stalled when the last factory command to end on it (`runs/owed.md`, which
    each `agent`, `gate`, `check`, `precheck`, `tell`, `move`, `amend`, `upgrade`, `restart`, `park`
    and `verdicts --record` writes as it ends) named a step that is the supervisor's (never a decision,
    a stopped landing (`Landing stopped at gate · fix it, then land again`), an open escalation
    (`Escalated · answer D2, D3`, with its other needs), answers not built (`Answers not built · build
    it first`), an answered escalation (`Escalated, answered · land it`), an approved READY (`Approved ·
    land it`), a stall (`Stalled at arbitrate since 09:05 UTC`), a Ready built by hand (`Ready · ship
    it`), and any other need in `/sdlc:status`'s own words, a card's problems counted as one (`fix its
    2 problems`); a need the row's words leave out is counted (`· 1 more`). The badge is a straight
    arrow for a factory run's READY with nothing escalated and every answer built (defaults carried to

### Call 20

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py tests/test_stalled.py -k "test_each_state_has_its_row or test_yours_carries_the_detail_problems_and_command or test_board_state_carries_stalled" 2>&1 | tail -6
Exit: 0
Output:
    tests/test_stalled.py:184: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_each_state_has_its_row[stalled-fields7-None-Stalled at arbitrate for 25 minutes]
    FAILED tests/test_board.py::test_yours_carries_the_detail_problems_and_command
    FAILED tests/test_stalled.py::test_board_state_carries_stalled - AssertionErr...
    3 failed, 12 passed, 641 deselected in 37.99s

### Call 21

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_board.py tests/test_stalled.py -k "test_status_prints_a_stalled_section or test_the_deploy_drawer_is_built_by_h or test_idle_for_says_how_long_in_words" 2>&1 | grep -E "^E  |FAILED|passed|failed" | head -20
Exit: 0
Output:
    E       assert '`No open deploy for ${open.deploy} now.`' in '\n"use strict";\nconst POLL_MS = 2000;\nconst $ = (id) => document.getElementById(id);\n// The two columns that wait ... if (!open) return;\n  if (e.key === "Escape") closeDrawer
    E       AssertionError: assert '1 minutes' == '1 minute'
    E
    E         - 1 minute
    E         + 1 minutes
    E         ?         +
    E       AssertionError: assert '1 hours' == '1 hour'
    E
    E         - 1 hour
    E         + 1 hours
    E         ?       +
    E       AssertionError: assert '1 days' == '1 day'
    E
    E         - 1 day
    E         + 1 days
    E         ?      +
    E       AssertionError:
    E             008  T1 build     80d  reopen-drafts                intent plan spec  · behind main by 1: /sdlc:ship brings it up to date  · touched 0m ago
    E                                       008 — Reopen saved drafts
    E                                       stalled at gate since 13:29 UTC: /sdlc-factory:build 008

### Call 22

Command:
    uv run --group dev pytest -q -p no:cacheprovider -n "${SDLC_CPUS:-2}" tests/test_board.py tests/test_stalled.py tests/test_status.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    .....sss.........ss..................................s.sssssssss..s..... [ 21%]
    ..................s......................................ss.........ss.. [ 32%]
    ...s.........ss..............ss......sssssssss..s................sssss.s [ 43%]
    s..s......sss..s.....sss..s....sss..s...sss..s..sss..s..ss..s..s........ [ 54%]
    ........................................................................ [ 65%]
    ........................................................................ [ 76%]
    ........................................................................ [ 86%]
    ........................................................................ [ 97%]
    ...............                                                          [100%]
    595 passed, 68 skipped in 112.48s (0:01:52)

### Call 23

Command:
    uv run --group dev ruff check scripts/sdlc.py scripts/board.py tests/test_board.py tests/test_stalled.py && uv run --group dev ruff format --check scripts/sdlc.py scripts/board.py tests/test_board.py tests/test_stalled.py
Exit: 0
Output:
    All checks passed!
    4 files already formatted

### Call 24

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_stalled.py tests/test_board.py -k "test_idle_for_says_how_long_in_words or test_status_prints_a_stalled_section or test_board_state_carries_stalled or test_each_state_has_its_row or test_yours_carries_the_detail_problems_and_command or test_the_deploy_drawer_is_built_by_h"
Exit: 0
Output:
    .........................                                                [100%]
    25 passed, 631 deselected in 1.69s

### Call 25

Command:
    ! git grep -n -e "since HH:MM UTC" -e "Stalled at arbitrate since" -e "deployed cleared it" -- docs README.md plugins scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 26

Command:
    git status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M scripts/board.html
     M scripts/board.py
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_stalled.py
    ?? .sdlc/work/501-stalled-says-how-long/

