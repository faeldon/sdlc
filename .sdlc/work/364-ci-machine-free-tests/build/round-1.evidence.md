# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 63a42696-0b5f-4c43-ab5b-8bbb693d3ccf
Task: build

### Call 1

Command:
    ls .sdlc/work/364-ci-machine-free-tests/ && cat .sdlc/work/364-ci-machine-free-tests/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Approach

    - In `tests/test_evidence_record.py`, take the probe's path out of `/tmp`: write it under a path
      `_placeholders()` never redacts on either platform (one built from the test's own fixed,
      neutral directory, not the machine's temp dir), and expect exactly that path in the record.
      Don't weaken the assertion to accept either form: the test checks the cited command is recorded
      as run, word for word.
    - In `tests/test_factory_ui.py`, pin `[machine] slots` in the base branch's config the test writes
      (`_on_main`), high enough for both UI reviewers' weight at once, so the barrier's meeting no
      longer rests on the machine's core count. Read `step_weight()` for the ui-agent's weight rather
      than writing the number twice, if the test can reach it.
    - Look for any other test in those two files that leans on `/tmp` or the default slot count the
      same way, and fix it the same way; touch no code outside `tests/`.
    - Verify with `./check.sh` locally. The Linux run itself is the CI's, after the landing pushes.
    </content>
    </invoke>
    ?? .sdlc/work/364-ci-machine-free-tests/
    90f08fc5 File 2026-12-13-26
    d0acae26 File 2026-12-13-24, 2026-12-13-25
    f99ccc67 File 2026-12-13-21

### Call 2

Command:
    grep -n "tmp\|probe" tests/test_evidence_record.py | head -60; grep -n "_placeholders" -A30 plugins/factory/scripts/evidence.py | head -60
Exit: 0
Output:
    122-import json
    123-import re
    124-import shlex
    125-from pathlib import Path
    126-
    127-# `factory.py`'s own names, bound by its loader to a live view of them: never read while loading.
    128-factory = None
    129-
    130-
    131-# What a builder report and a behaviour check end with: each command its claims rest on
    132-# (`$ <command>`), checked against the session's own record of it (`evidence_problems()`, 244),
    133-# never against the reply's own `exit:` lines: with no record the script can trust, the reply is a
    134-# stop naming the record (280).
    135-EVIDENCE = "## Evidence"
    136-# An `exit: <n>` line, as an echoed exit prints it (`ECHO_EXIT_RE`): a note may follow the code
    137-# after a space, and an `exit:` with no code is no exit (232). No prompt asks for one any more, but
    138-# `session_calls()` still reads a session's own echoed exit by it: without it, `X; echo "exit: $?"`
    139-# reads exit 0 whatever `X` did (305).
    140-EXIT_RE = re.compile(r"^\s*exit:\s*(-?\d+)(?:\s.*)?$")
    141-# The reviewers whose replies owe evidence too: the ones that run the change.

### Call 3

Command:
    grep -n "def _placeholders" -A40 plugins/factory/scripts/factory.py; sed -n 640,700p tests/test_evidence_record.py; sed -n 900,965p tests/test_evidence_record.py
Exit: 0
Output:
    def test_a_cited_heredoc_and_the_line_after_it_count_as_run(tmp_path) -> None:
        """352: a call that writes a script with a heredoc and runs it on the next line (344's and
        348's behaviour replies), cited as two commands, reads as run; for the builder the exit rule
        stands, so only a part whose exit the call tells clears its claim, and a heredoc call that
        exited non-zero clears no earlier command's."""
        written = "cat > /tmp/probe.py <<'EOF'\nimport json\nprint(json.dumps({1: 2}))\nEOF"
        run = "python3 /tmp/probe.py"
        call = _call(f"{written}\n{run}", 0)
        reply = f"Done.\n\n## Evidence\n\n$ {written}\n$ {run}\n"
        found = _judged(tmp_path, "reviews/round-1/behaviour.md", reply, [call], role="behaviour")
        assert found == [], found
        assert _parted(tmp_path, run, [call]) == []
        found = _judged(tmp_path, "build/round-1.md", f"Done.\n\n## Evidence\n\n$ {written}\n", [call])
        assert len(found) == 1 and "doesn't tell" in found[0], "the exit after it is `python3`'s"
        red = {**call, "exit": 1}
        assert _parted(tmp_path, run, [red]) == [f"build/round-1.md: `{run}`: its last run exited 1"]
        chained = _call(f"cd wt; {written} && {run} && git status", 0)
        assert factory.evidence.command_parts(chained["command"]) == [("", chained["command"])], (
            "a delimiter line with more on it closes nothing, so the call stays whole"
        )

### Call 4

Command:
    grep -n "_on_main\|slots\|Barrier\|step_weight\|/tmp\|def test_" tests/test_factory_ui.py | head -60; grep -n "def step_weight" -A30 plugins/factory/scripts/factory.py; grep -n "def machine_slots" -A25 plugins/factory/scripts/factory.py
Exit: 0
Output:
    5349-    held (`k`) and how many seconds the wait took (0.0 for none). `machine` is `_machine()`'s;
    5350-    the weight `step_weight(kind, ...)`, less `held`, what the step's caller already holds (an
    5351-    agent's, for a check inside its session, R7): a need of 0 takes nothing and doesn't wait.
    5352-    While it waits it keeps a ticket at `level` (`land` or `normal`), of its kind and need, with
    5353-    the dependents `gate_dependents()` counts once, and takes its slots only when `take_plan()`
    5354-    gives them; the ticket goes once it holds them, and on every other way out. Slots found free
    5355-    under pressure are let go at once and memory read again every `MEMORY_POLL` (237 R8, R10), by
    5356-    the head and by a step behind it alike (317): with none of its slots free, memory is not read.
    5357-    Each wait says so once, on stderr, and the place line again when the place or the level
    5358-    changes; the waits share one clock of at most `SLOT_WAIT` seconds: past it, `SlotWaitExpired`
    5359-    (`MemoryWaitExpired` when its slots were free but memory short) is raised as the block is
    5360-    entered, holding nothing. Outside a git repo there is no pool: `(None, 0.0)`, and the step
    5361-    runs unlimited, with no memory wait.
    5362-
    5363-    What it publishes (359), none of which changes when the step starts: its ticket's `cause`
    5364-    each time the reason it waits changes (R2), each memory reading (R5), a hold for as long as
    5365-    it holds its slots (R4), and, for `step` (the command, `kind` when not given) with a change
    5366-    folder `record`, the wait's row once it waited past the grace, taken or run out (R10)."""
    5367-    where = _slot_dir(root)
    5368-    slots, jobs = machine["slots"], machine["gate_jobs"]

### Call 5

Command:
    sed -n 1,37p tests/test_factory_ui.py; sed -n 200,376p tests/test_factory_ui.py; grep -rn "def _on_main" -A15 tests/; grep -n "def _machine\b\|def _machine(" -A25 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    962-    table, warnings = base.get("machine", {}), []
    963-    slots = None
    964-    if not isinstance(table, dict):
    965-        warnings.append("machine must be a table holding slots, a whole number of 1 or more")
    966-        table = {}
    967-    warnings += [f"unknown key machine.{key}" for key in table if key not in DEFAULTS["machine"]]
    968-    if "slots" in table:
    969-        value = table["slots"]
    970-        if isinstance(value, int) and not isinstance(value, bool) and value >= 1:
    971-            slots = value
    972-        else:
    973-            warnings.append(
    974-                "machine.slots must be a whole number of 1 or more, so the usable cores run"
    975-            )
    976-    if "gate_jobs" in base:
    977-        warnings.append(_gate_jobs_warning(root, base["gate_jobs"]))
    978-    return machine_of(slots or usable_cores(), gate_jobs), warnings
    979-
    980-
    981-def key_line(text: str, key: str) -> int | None:

### Call 6

Command:
    grep -n "def usable_cores" -A15 plugins/factory/scripts/factory.py; grep -n "ui-agent" plugins/factory/scripts/factory.py | head; grep -n "/tmp" tests/test_factory_ui.py tests/test_evidence_record.py
Exit: 0
Output:
    5492-    cores = count() if count else None
    5493-    if not cores and hasattr(os, "sched_getaffinity"):
    5494-        cores = len(os.sched_getaffinity(0))
    5495-    return cores or os.cpu_count() or 1
    5496-
    5497-
    5498-def machine_share(weight: int, slots: int) -> int:
    5499-    """A step's share of the machine (355 R11): the usable cores times its `weight` over the
    5500-    pool's `slots`, rounded down, never below 1."""
    5501-    return max(1, usable_cores() * weight // max(1, slots))
    5502-
    5503-
    1029:STEP_KINDS = ("gate", "accept", "agent", "ui-agent")
    1041:    elif kind == "ui-agent":
    5373:    kind = "agent" if kind == "ui-agent" else kind
    6854:    """`machine_slots()` for an agent session (355 R4): `kind` `agent`, or `ui-agent` for a UI
    7793:                "ui-agent" if shooting else "agent",
    tests/test_evidence_record.py:951:    written = "cat > /tmp/probe.py <<'EOF'\nimport json\nprint(json.dumps({1: 2}))\nEOF"
    tests/test_evidence_record.py:952:    run = "python3 /tmp/probe.py"
    tests/test_evidence_record.py:966:    split, opened = factory.evidence.command_parts, "cat > /tmp/probe.py <<'EOF'"

### Call 7

Command:
    sed -n 962,985p tests/test_evidence_record.py; grep -n "def _parted" -A10 tests/test_evidence_record.py; sed -n 1,28p tests/test_evidence_record.py
Exit: 0
Output:
    from __future__ import annotations

    import json
    import re
    from pathlib import Path

    import pytest
    from factory_helpers import NAME, _build_report, _change, _git, _run, factory, sdlc
    from test_prompts import Case, _reviewed
    from test_prompts import factory as prompted

    STREAM = Path(__file__).resolve().parent / "fixtures" / "stream-bash-calls.jsonl"
    SCRIPTS = Path(__file__).resolve().parents[1] / "plugins" / "factory" / "scripts"

    # ---------------------------------------------------------------- R1: the mend names its problems

    BUILDER = "build/round-1.md: `./check.sh` has no `exit:` line"
    BEHAVIOUR = "reviews/round-1/behaviour.md's `## Evidence` shows no command run (`$ <command>`)"
    OTHER = "reviews/round-1/verified.md: C2 answered twice"

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_evidence_record.py")
    t = p.read_text()
    old = '''def test_a_cited_heredoc_and_the_line_after_it_count_as_run(tmp_path) -> None:
        """352: a call that writes a script with a heredoc and runs it on the next line (344's and
        348's behaviour replies), cited as two commands, reads as run; for the builder the exit rule
        stands, so only a part whose exit the call tells clears its claim, and a heredoc call that
        exited non-zero clears no earlier command's."""
    '''
    new = '''def test_a_cited_heredoc_and_the_line_after_it_count_as_run(tmp_path, monkeypatch) -> None:
        """352: a call that writes a script with a heredoc and runs it on the next line (344's and
        348's behaviour replies), cited as two commands, reads as run; for the builder the exit rule
        stands, so only a part whose exit the call tells clears its claim, and a heredoc call that
        exited non-zero clears no earlier command's. 364: the machine's temp dir is `/tmp`, as on a
        Linux runner, so a probe written there would be recorded as `<tmp>/…`."""
        import tempfile

        monkeypatch.setattr(tempfile, "tempdir", "/tmp")
    '''
    assert old in t
    p.write_text(t.replace(old, new), newline="\n")
    p = Path("tests/test_factory_ui.py")
    t = p.read_text()
    old = '''    _on_main(root, toml)
        _touch(root, "web/page.html")
        _build_report(root, 1)
        # Both copy their fixture before either serves'''
    new = '''    _on_main(root, toml)
        # 364: a runner with one core, where the pool the cores give can't hold both reviewers.
        monkeypatch.setattr(factory, "usable_cores", lambda: 1)
        _touch(root, "web/page.html")
        _build_report(root, 1)
        # Both copy their fixture before either serves'''
    assert old in t
    p.write_text(t.replace(old, new), newline="\n")
    EOF
Exit: 1
Output:
    Traceback (most recent call last):
      File "<stdin>", line 21, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'

### Call 9

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once 2>&1 | tail -30
Exit: 0
Output:
        File "<path-to-clone>/.claude/worktrees/364-ci-machine-free-tests/plugins/factory/scripts/factory.py", line 10092, in _serve
          served, problem = _fixture_copy(root, where, ui.get("fixture"))
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "<path-to-clone>/.claude/worktrees/364-ci-machine-free-tests/tests/test_factory_ui.py", line 340, in held
          together.wait()
        File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/threading.py", line 725, in wait
          self._wait(timeout)
        File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/threading.py", line 763, in _wait
          raise BrokenBarrierError
      threading.BrokenBarrierError

      Enable tracemalloc to get traceback where the object was allocated.
      See https://docs.pytest.org/en/stable/how-to/capture-warnings.html#resource-warnings for more info.
        warnings.warn(pytest.PytestUnhandledThreadExceptionWarning(msg))

    -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    =========================== short test summary info ============================
    FAILED tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run
    FAILED tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
    2 failed, 2 warnings in 67.08s (0:01:07)

### Call 10

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run 2>&1 | grep -m3 "tmp>\|assert"
Exit: 0
Output:
            Linux runner, where a probe written there is recorded as `<tmp>/…`."""
            assert found == [], found
            assert _parted(tmp_path, run, [call]) == []

### Call 11

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run 2>&1 | grep -m5 "^E "
Exit: 0
Output:
    E       AssertionError: assert ['build/round...run exited 1'] == ['build/round...run exited 1']
    E
    E         At index 0 diff: 'build/round-1.md: `python3 <tmp>/probe.py`: its last run exited 1' != 'build/round-1.md: `python3 /tmp/probe.py`: its last run exited 1'
    E         Use -v to get more diff

### Call 12

Command:
    sed -n 946,960p tests/test_evidence_record.py
Exit: 0
Output:
    def test_a_cited_heredoc_and_the_line_after_it_count_as_run(tmp_path, monkeypatch) -> None:
        """352: a call that writes a script with a heredoc and runs it on the next line (344's and
        348's behaviour replies), cited as two commands, reads as run; for the builder the exit rule
        stands, so only a part whose exit the call tells clears its claim, and a heredoc call that
        exited non-zero clears no earlier command's. 364: the machine's temp dir is `/tmp`, as on a
        Linux runner, where a probe written there is recorded as `<tmp>/…`."""
        import tempfile

        monkeypatch.setattr(tempfile, "tempdir", "/tmp")
        written = "cat > /tmp/probe.py <<'EOF'\nimport json\nprint(json.dumps({1: 2}))\nEOF"
        run = "python3 /tmp/probe.py"
        call = _call(f"{written}\n{run}", 0)
        reply = f"Done.\n\n## Evidence\n\n$ {written}\n$ {run}\n"
        found = _judged(tmp_path, "reviews/round-1/behaviour.md", reply, [call], role="behaviour")
        assert found == [], found

### Call 13

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
Exit: 1
Output:
                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "<path-to-clone>/.claude/worktrees/364-ci-machine-free-tests/plugins/factory/scripts/factory.py", line 10092, in _serve
          served, problem = _fixture_copy(root, where, ui.get("fixture"))
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
        File "<path-to-clone>/.claude/worktrees/364-ci-machine-free-tests/tests/test_factory_ui.py", line 342, in held
          together.wait()
        File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/threading.py", line 725, in wait
          self._wait(timeout)
        File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/threading.py", line 763, in _wait
          raise BrokenBarrierError
      threading.BrokenBarrierError

      Enable tracemalloc to get traceback where the object was allocated.
      See https://docs.pytest.org/en/stable/how-to/capture-warnings.html#resource-warnings for more info.
        warnings.warn(pytest.PytestUnhandledThreadExceptionWarning(msg))

    -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    =========================== short test summary info ============================
    FAILED tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
    1 failed, 1 passed, 2 warnings in 23.62s

### Call 14

Command:
    sed -n 6850,6885p plugins/factory/scripts/factory.py; sed -n 5367,5400p plugins/factory/scripts/factory.py; grep -n "def machine_of" -A15 plugins/factory/scripts/factory.py; grep -n "def _base_factory" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1032-def step_weight(kind: str, slots: int, gate_jobs: int) -> int:
    1033-    """The slots a step of `kind` takes from a pool of `slots` (355 R3): a gate and an accept the
    1034-    pool's `GATE_SHARE` divided by `gate_jobs`, an agent session 1, a UI reviewer's (whose hold
    1035-    covers its screenshots) 2; each between 1 and `slots`. The plugin's alone: no host key sets
    879:def _base_factory(root: Path) -> dict:
    880-    """The base branch's `factory.toml`, never this checkout's: what a change may do unasked is
    881-    set where the change can't edit it. Empty when there is none, or it won't parse."""
    882-    base = _base(root)
    883-    if not base:
    884-        return {}
    885-    try:
    886-        return tomllib.loads(_git(root, "show", f"{base}:{CONFIG_FILE.as_posix()}") or "")
    887-    except tomllib.TOMLDecodeError:
    888-        return {}
    889-
    890-
    891-def _models(table: object) -> tuple[dict, list[str]]:
    892-    """`[models]`, the base branch's (`load_config()`): a change can't pick its own agents'
    893-    models, and a setting committed on the base branch reaches a change whose worktree predates
    894-    it. Each bad entry is a warning that leaves the role's rule (`model_for()`)."""

### Call 15

Command:
    sed -n 7770,7810p plugins/factory/scripts/factory.py; grep -n "usable_cores()" plugins/factory/scripts/factory.py
Exit: 0
Output:
                    level,
                    record=folder,
                )
            )
        except SlotWaitExpired as e:
            out = {"change": folder.name, "task": task, "role": role}
            return emit({**out, "problem": _agent_wait_problem(e)}, 1)
        with hold:
            if shooting:
                rnd = state["round"] if task == "review" else mend_round(state, role)
                label = f"land-{land_round(folder)}" if task in LAND_TASKS else f"round-{rnd}"
                paths, record = shots(root, folder, label, cfg["ui"], role)
                if record["problem"]:
                    why = f"the screenshots failed, so the {role} review doesn't run blind: "
                    return emit({"refusals": [why + record["problem"]], "shots": record}, 1)
                base = _base(root)
                changed = _changed_paths(root, base) if base else []
    978:    return machine_of(slots or usable_cores(), gate_jobs), warnings
    5488:def usable_cores() -> int:
    5501:    return max(1, usable_cores() * weight // max(1, slots))

### Call 16

Command:
    uv run --group dev pytest -q -s tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once 2>&1 | grep -iv "^  \|traceback\|^\s*\^" | head -30
Exit: 0
Output:
    monkeypatch = <_pytest.monkeypatch.MonkeyPatch object at 0x1092f5160>

    >       assert codes == {"ui": 0, "ux": 0}, printed
    E       AssertionError:
    E       assert {} == {'ui': 0, 'ux': 0}
    E
    E         Right contains 2 more items:
    E         {'ui': 0, 'ux': 0}
    E         Use -v to get more diff

    tests/test_factory_ui.py:357: AssertionError
    =============================== warnings summary ===============================
    tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once

    tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once

    -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    =========================== short test summary info ============================
    FAILED tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
    1 failed, 2 warnings in 20.98s

### Call 17

Command:
    grep -n "printed = capsys.readouterr().out" tests/test_factory_ui.py
Exit: 0
Output:
    356:    printed = capsys.readouterr().out

### Call 18

Command:
    uv run --group dev pytest -q tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once 2>&1 | grep -A15 "AssertionError: DEBUG" | head -30
Exit: 0
Output:
    E       AssertionError: DEBUG008-reopen-drafts: waiting for 2 agent slots (2 of the 2 slots agents may hold in use; 2 of 4 in the pool)
    E         008-reopen-drafts: place 1 in line for 2 agent slots (normal; 0 open changes wait on it; waited 0s)
    E
    E       assert {} == {'ui': 0, 'ux': 0}
    E
    E         Right contains 2 more items:
    E         {'ui': 0, 'ux': 0}
    E         Use -v to get more diff

    tests/test_factory_ui.py:357: AssertionError
    =============================== warnings summary ===============================
    tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
      <path-to-clone>/.claude/worktrees/364-ci-machine-free-tests/.venv/lib/python3.12/site-packages/_pytest/threadexception.py:58: PytestUnhandledThreadExceptionWarning: Exception in thread Thread-2 (review)

      Traceback (most recent call last):
        File "<home>/.local/share/uv/python/cpython-3.12.10-macos-aarch64-none/lib/python3.12/threading.py", line 1075, in _bootstrap_inner

### Call 19

Command:
    grep -n "slots agents may hold" -B5 -A5 plugins/factory/scripts/factory.py | head -40; grep -n "def agent_cap\|def _agent_cap\|AGENT_SHARE\|def agent_room" -A12 plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    5312-    if kind != "agent":
    5313-        return f"{slots - len(free)} of {slots} in use"
    5314-    room = slot_range(kind, slots, gate_jobs)
    5315-    busy = sum(k not in free for k in room)
    5316-    pool = f"{slots - len(free)} of {slots} in the pool"
    5317:    return f"{busy} of the {len(room)} slots agents may hold in use; {pool}"
    5318-
    5319-
    5320-def _place_line(change: str, place: int, ticket: dict, waited: float, what: str) -> str:
    5321-    """What a waiting step says of its place in line (309 R13), counted from 1."""
    5322-    return (

### Call 20

Command:
    grep -n "def slot_range" -A20 plugins/factory/scripts/factory.py
Exit: 0
Output:
    4942-    """The slots a ticket of `kind` may lock in a pool of `slots` (355 R6): an agent only the top
    4943-    `slots - gate_weight + 1`, so a check inside one always finds the rest; a gate or an accept
    4944-    any, a gate's turn among them (`gate_turns()`). Pure; `factory_records.py` keeps a copy,
    4945-    pinned."""
    4946-    if kind == "agent":
    4947-        return range(step_weight("gate", slots, gate_jobs) - 1, slots)
    4948-    return range(0, slots)
    4949-
    4950-
    4951-def slot_pick(kind: str, weight: int, left: set[int], slots: int, gate_jobs: int) -> list[int]:
    4952-    """The slots of `left` a ticket of `kind` would take, at most `weight`, best first: an agent
    4953-    the highest of its range; a gate the lowest free turn, none without one, and then the lowest
    4954-    slots that are no turn before another gate's turn; an accept the same order, with no turn of
    4955-    its own. Pure; `factory_records.py` keeps a copy, pinned."""
    4956-    if kind == "agent":
    4957-        return [k for k in reversed(slot_range(kind, slots, gate_jobs)) if k in left][:weight]
    4958-    turns = gate_turns(slots, gate_jobs)
    4959-    first = []
    4960-    if kind == "gate":
    4961-        first = [k for k in turns if k in left][:1]

### Call 21

Command:
    grep -n "def _gate_jobs" -A12 plugins/factory/scripts/factory.py; grep -n '"machine":' plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    954-
    955-
    956-def _machine(root: Path, gate_jobs: int) -> tuple[dict, list[str]]:
    957-    """The machine's budget as the base branch holds it (355 R1, R2): `machine_of()` its
    958-    `[machine] slots`, else the usable cores, with `gate_jobs`, read by `_gate_jobs()`. A change
    --
    996:def _gate_jobs_warning(root: Path, value: object) -> str:
    997-    """`gate_jobs`'s deprecation (357 R9), naming the base branch's file and the key's line as
    998-    written, so a host that never runs setup knows what to edit."""
    999-    entry, base = DEPRECATED_KEYS["gate_jobs"], _base(root)
    1000-    code, text = _git_call(root, ("show", f"{base}:{CONFIG_FILE.as_posix()}"), "text")
    1001-    text = text if code == 0 else ""
    1002-    n = key_line(text, "gate_jobs")
    1003-    where = f"{CONFIG_FILE.as_posix()} on {base}"
    1004-    if n:
    1005-        where += f", line {n}: {text.split(chr(10))[n - 1].strip()}"
    1006-    default = entry["default"]
    1007-    if type(value) is type(default) and value == default:
    1008-        then = (
    273:    "machine": {"slots": None},

### Call 22

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py::test_a_cited_heredoc_and_the_line_after_it_count_as_run tests/test_factory_ui.py::test_the_ui_and_ux_reviews_of_a_round_run_at_once
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 3.14s

### Call 23

Command:
    uv run --group dev ruff check tests/test_evidence_record.py tests/test_factory_ui.py && uv run --group dev ruff format --check tests/test_evidence_record.py tests/test_factory_ui.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 24

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_evidence_record.py tests/test_factory_ui.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 80%]
    .................                                                        [100%]
    89 passed in 54.65s

### Call 25

Command:
    grep -n "gettempdir\|cpu_count\|usable_cores\|machine\]\|Barrier" tests/test_evidence_record.py tests/test_factory_ui.py; git status --short
Exit: 0
Output:
    tests/test_factory_ui.py:339:    _on_main(root, toml + f"\n[machine]\nslots = {slots}\n")
    tests/test_factory_ui.py:340:    monkeypatch.setattr(factory, "usable_cores", lambda: 1)
    tests/test_factory_ui.py:344:    together, copy = threading.Barrier(2, timeout=20), factory._fixture_copy
     M tests/test_evidence_record.py
     M tests/test_factory_ui.py
    ?? .sdlc/work/364-ci-machine-free-tests/

