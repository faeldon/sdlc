# Evidence: build/land-3.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 61a4b18d-8682-480d-9cd9-dbec888563ae
Task: train-resolve

### Call 1

Command:
    git show 674a35d8dc96fd1e1cc91ab881e9bf9da3fd70d5
Exit: 0
Output:
    +## Attempt 1
    +
    +Verdict: FAIL
    +Command: ./check.sh
    +Build: 3503533b374940ee
    +Exit: 1
    +Seconds: 360.7
    +Waited: 362.7
    +Tree: unchanged
    +
    +Last 80 lines of its output:
    +
    +    ........................................................................ [ 27%]
    +    ........................................................................ [ 28%]
    +    ........................................................................ [ 29%]
    +    ........................................................................ [ 31%]
    +    ........................................................................ [ 32%]
    +    ........................................................................ [ 33%]
    ...
    </persisted-output>

### Call 2

Command:
    git log --oneline -8 HEAD && git log --oneline -6 674a35d8dc96fd1e1cc91ab881e9bf9da3fd70d5 -- tests/test_windows.py && git log --oneline -6 HEAD -- tests/test_windows.py
Exit: 0
Output:
    845dd160 Close 324-test-gaps-gate-popen
    0404297f Pin `gate --land`'s refusal of an unvouched record, and scan `Popen` calls for Windows
    c098e006 Close 321-fast-round-gate
    7a7fcc71 A build round's gate runs only what the round's diff can affect
    fd74631f Close 316-accept-stops-counted-right
    e7ff3ab0 Only a landing's accept that stopped the person counts as a stop, and a rerun after a refused commit runs unpassed checks
    a4087417 Close 322-evidence-false-stops
    db51e3c0 The evidence check stops no change for a command that did run
    674a35d8 Text read on Windows names its encoding, in the tests' helpers and factory_records.py's readers
    01bdb9bd The factory's modules are all under the Windows rules and the heat indicator, and the park's copies read their source
    aface313 The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env
    0825e0ba The factory's evidence check has a module of its own
    4eade6fe CI on main passes again on Linux and Windows
    58672143 Comment health as an indicator
    0404297f Pin `gate --land`'s refusal of an unvouched record, and scan `Popen` calls for Windows
    7a7fcc71 A build round's gate runs only what the round's diff can affect
    d3a7487f The train reads git once per question, and the slow and drifted tests are pruned
    36c48af1 sdlc.py's self-contained jobs move into modules of their own
    cffb48cd The gate queue's leftovers: a real POSIX unlock, its grace tested, and memory read by every waiter
    01bdb9bd The factory's modules are all under the Windows rules and the heat indicator, and the park's copies read their source

### Call 3

Command:
    git ls-files -u; git diff --stat HEAD -- tests/test_windows.py; git diff HEAD -- tests/test_windows.py
Exit: 0
Output:
    +        '    open(p, "w", encoding="utf-8")\n'
    +        "@pytest.fixture(autouse=True)\n"
    +        "def env(p):\n"
    +        "    p.read_text()\n"
    +    )
    +    assert _helper_findings(source, shared) == [
    +        "_git:2",
    +        "_read:7",
    +        "_write:4",
    +        "base:19",
    +        "conftest.py:_shared:2",
    +        "conftest.py:env:5",
    +        "plugin:16",
    +    ]
    +    assert _helper_findings(source.replace("@pytest.mark.portable\n", ""), shared) == []
    +
    +
     def test_every_script_is_a_windows_script() -> None:
         """299: every Python script the plugin runs, core's and the factory's, and this repo's own
         the retrospective runs (`.sdlc/*.py`, 310), is held to the Windows rules, so a module split

### Call 4

Command:
    git show 674a35d8dc96fd1e1cc91ab881e9bf9da3fd70d5 -- tests/test_windows.py
Exit: 0
Output:
    +        '    open(p, "w", encoding="utf-8")\n'
    +        "@pytest.fixture(autouse=True)\n"
    +        "def env(p):\n"
    +        "    p.read_text()\n"
    +    )
    +    assert _helper_findings(source, shared) == [
    +        "_git:2",
    +        "_read:7",
    +        "_write:4",
    +        "base:19",
    +        "conftest.py:_shared:2",
    +        "conftest.py:env:5",
    +        "plugin:16",
    +    ]
    +    assert _helper_findings(source.replace("@pytest.mark.portable\n", ""), shared) == []
    +
    +
     def test_every_script_is_a_windows_script() -> None:
         """299: every Python script the plugin runs, core's and the factory's, is held to the Windows
         rules, so a module split out later fails here until it is listed."""

### Call 5

Command:
    git show 0404297f -- tests/test_windows.py; git show 7a7fcc71 -- tests/test_windows.py
Exit: 0
Output:
        - Rule (e) of `.sdlc/round-tests.py` (a test whose text holds `uv_run` or `--script`) adds 20 → 2026-12-08-35

        Dropped:
        - `verdicts`' `gate.command` (`run_state._gate_state()`) still names `check` when a round: weighed low value in review (F4); the gate record's `Command:` line, which is the evidence, is right

        Refs #321
        Sdlc-Landed: by=person

    diff --git a/tests/test_windows.py b/tests/test_windows.py
    index 99ad8c66..b6f5a2b8 100644
    --- a/tests/test_windows.py
    +++ b/tests/test_windows.py
    @@ -42,6 +42,7 @@ SCRIPTS = [
         # This repo's own retro indicators and evidence, which the retrospective runs on Windows as
         # anywhere.
         REPO / ".sdlc" / "function-heat.py",
    +    REPO / ".sdlc" / "round-tests.py",
         REPO / ".sdlc" / "comment-health.py",
         REPO / ".sdlc" / "evidence.py",
     ]

### Call 6

Command:
    git show 674a35d8dc96fd1e1cc91ab881e9bf9da3fd70d5:.sdlc/work/315-encoding-on-windows/intent.md
Exit: 0
Output:
    ## Constraints

    - No test is skipped or loosened to make the check pass; a helper is fixed instead.
    - `factory_records.py` stays pure (no subprocess, no import of `sdlc.py`), and every pinned copy
      keeps its pin.

    ## Open questions

    - How far does "a helper a portable test calls" reach: the same file and `conftest.py`, or
      anything imported?

    ## Approach

    Add `encoding="utf-8", errors="replace"` to `_git()` in `tests/test_sdlc.py` and `newline="\n"`
    to line 3256's write. Extend `tests/test_windows.py`: for each portable test, collect the
    module-level functions it calls in its own file and in `tests/conftest.py` (by AST), and apply the
    same unencoded-text check to their bodies; add a test that a planted unencoded helper is caught;
    fix every helper it then finds. In `scripts/factory_records.py`, add one `_read_text(path)` that
    returns the file's text (UTF-8, `errors="replace"`) or `""`, and route each file-or-empty reader
    through it where its handling matches, noting any that stay apart. Run the gate.

### Call 7

Command:
    diff <(git diff -U0 1f5f68ca 96272d3a | grep '^[+-]' | grep -v '^[+-][+-][+-] ') <(git diff -U0 84acc149 -- tests/test_windows.py | grep '^[+-]' | grep -v '^[+-][+-][+-] ')
Exit: 0
Output:
    (Bash completed with no output)

### Call 8

Command:
    diff <(git diff -U0 1f5f68ca 84acc149 | grep '^[+-]' | grep -v '^[+-][+-][+-] ') <(git diff -U0 96272d3a -- tests/test_windows.py | grep '^[+-]' | grep -v '^[+-][+-][+-] ')
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    ! grep -nE '^(<<<<<<<|=======|>>>>>>>|\|\|\|\|\|\|\|)' tests/test_windows.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    uv run --group dev pytest -q -n auto tests/test_windows.py
Exit: 1
Output:
        @pytest.mark.parametrize("test_file", TESTS, ids=lambda p: p.name)
        def test_every_portable_test_s_helpers_name_their_encoding(test_file: Path) -> None:
            """315: a helper a portable test calls runs on Windows too, so `_unencoded()`'s check, a
            text-mode subprocess's `encoding=` and a write's `newline=` hold in its body as well: an
            unencoded `_git()` is how a portable test's `—` came back from git as cp1252."""
            bad = _helper_findings(
                test_file.read_text(encoding="utf-8"), CONFTEST.read_text(encoding="utf-8")
            )
    >       assert bad == [], f"{test_file.name}: a portable test's helper names no encoding at {bad}"
    E       AssertionError: test_land.py: a portable test's helper names no encoding at ['_land_round:5246', '_land_round:5247', '_land_round:5250', '_land_round:5253']
    E       assert ['_land_round...d_round:5253'] == []
    E
    E         Left contains 4 more items, first extra item: '_land_round:5246'
    E         Use -v to get more diff

    tests/test_windows.py:474: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_land.py]
    1 failed, 237 passed in 1.22s

### Call 11

Command:
    git log -L5238,5256:tests/test_land.py --oneline HEAD
Exit: 0
Output:
    @@ -5150,0 +5157,19 @@ def test_an_inconclusive_host_run_is_shown_signalled_and_approved_as_shown(tmp_p
    +) -> Path:
    +    """Landing round `land-<k>` as its reviewers and arbiter leave it: the behaviour check asking
    +    for `asks` (passing without any), the code reviewer passing, the arbiter keeping `kept` and
    +    dropping `dropped` (each `<role>: <change>`; no `verified.md` without either), and with `ask`,
    +    the person's fix for the round in `build/land-<k>.ask.md`."""
    +    path = folder / "reviews" / f"land-{k}"
    +    path.mkdir(parents=True, exist_ok=True)
    +    says = "CHANGES" if asks else "PASS"
    +    (path / "behaviour.md").write_text(_verdict("behaviour", says, asks), encoding="utf-8")
    +    (path / "code.md").write_text(_verdict("code"), encoding="utf-8")
    +    if kept or dropped:
    +        lines = [f"- KEPT: {c}" for c in kept] + [f"- DROPPED: {c} — not so" for c in dropped]
    +        (path / factory.VERIFIED).write_text("\n".join(lines) + "\n", encoding="utf-8")
    +    if ask is not None:
    +        factory.land_ask_path(folder, k).parent.mkdir(parents=True, exist_ok=True)
    +        factory.land_ask_path(folder, k).write_text(ask + "\n", encoding="utf-8")
    +    return path
    +
    +

### Call 12

Command:
    grep -n -B4 "_land_round" tests/test_land.py; git ls-files -u; git diff HEAD --stat
Exit: 0
Output:
     tests/test_adoption.py                             |   9 +-
     tests/test_autopilot.py                            |   2 +-
     tests/test_bugs.py                                 |  12 +-
     tests/test_evals.py                                |   4 +-
     tests/test_factory_agent.py                        |  36 +-
     tests/test_factory_decisions.py                    |   8 +-
     tests/test_factory_gate.py                         |   8 +-
     tests/test_factory_loop.py                         |   4 +-
     tests/test_gate_queue.py                           |   2 +-
     tests/test_modules.py                              |  41 +-
     tests/test_next_up.py                              |  11 +-
     tests/test_readiness.py                            |   3 +-
     tests/test_register_lands.py                       |  12 +-
     tests/test_sdlc.py                                 |  25 +-
     tests/test_setup_lifecycle.py                      |  35 +-
     tests/test_train.py                                |  48 +-
     tests/test_update.py                               |   4 +-
     tests/test_upstream.py                             |  17 +-
     tests/test_windows.py                              | 177 ++++-
     64 files changed, 2712 insertions(+), 132 deletions(-)

### Call 13

Command:
    git log --oneline 3d2855f6 -1 && git log --oneline 674a35d8~1 -1 && ! git log --format=%h 674a35d8~1 | grep -q '^3d2855f6'
Exit: 0
Output:
    3d2855f6 A change the landing review kept goes back to the factory, not to ship by hand
    c7f40854 File 2026-12-08-12

### Call 14

Command:
    git show --stat=120 --format='%h %p %s' 674a35d8dc96fd1e1cc91ab881e9bf9da3fd70d5 -- tests/test_land.py tests/test_windows.py && git diff HEAD --stat -- tests/test_land.py
Exit: 0
Output:
    674a35d8 c7f40854 Text read on Windows names its encoding, in the tests' helpers and factory_records.py's readers

     tests/test_windows.py | 177 ++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++----------
     1 file changed, 159 insertions(+), 18 deletions(-)

### Call 15

Command:
    sed -n 5236,5256p tests/test_land.py; git diff 674a35d8~1 674a35d8 --stat=120 -- tests
Exit: 0
Output:
     tests/test_adoption.py          |   9 +++--
     tests/test_autopilot.py         |   2 +-
     tests/test_bugs.py              |  12 ++++--
     tests/test_evals.py             |   4 +-
     tests/test_factory_agent.py     |  36 +++++++++++------
     tests/test_factory_decisions.py |   8 +++-
     tests/test_factory_gate.py      |   8 +++-
     tests/test_factory_loop.py      |   4 +-
     tests/test_gate_queue.py        |   2 +-
     tests/test_modules.py           |  41 ++++++++++++++++++-
     tests/test_next_up.py           |  11 ++---
     tests/test_readiness.py         |   3 +-
     tests/test_register_lands.py    |  12 +++---
     tests/test_sdlc.py              |  25 +++++++-----
     tests/test_setup_lifecycle.py   |  35 ++++++++++------
     tests/test_train.py             |  48 +++++++++++++---------
     tests/test_update.py            |   4 +-
     tests/test_upstream.py          |  17 +++++---
     tests/test_windows.py           | 177 +++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++---------
     21 files changed, 360 insertions(+), 112 deletions(-)

### Call 16

Command:
    uv run --group dev pytest -q -n auto tests/test_windows.py --deselect "tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_land.py]"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 30%]
    ........................................................................ [ 60%]
    ........................................................................ [ 91%]
    .....................                                                    [100%]
    237 passed in 1.20s

### Call 17

Command:
    ! uv run --group dev pytest -q "tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_land.py]"
Exit: 0
Output:
        @pytest.mark.parametrize("test_file", TESTS, ids=lambda p: p.name)
        def test_every_portable_test_s_helpers_name_their_encoding(test_file: Path) -> None:
            """315: a helper a portable test calls runs on Windows too, so `_unencoded()`'s check, a
            text-mode subprocess's `encoding=` and a write's `newline=` hold in its body as well: an
            unencoded `_git()` is how a portable test's `—` came back from git as cp1252."""
            bad = _helper_findings(
                test_file.read_text(encoding="utf-8"), CONFTEST.read_text(encoding="utf-8")
            )
    >       assert bad == [], f"{test_file.name}: a portable test's helper names no encoding at {bad}"
    E       AssertionError: test_land.py: a portable test's helper names no encoding at ['_land_round:5246', '_land_round:5247', '_land_round:5250', '_land_round:5253']
    E       assert ['_land_round...d_round:5253'] == []
    E
    E         Left contains 4 more items, first extra item: '_land_round:5246'
    E         Use -v to get more diff

    tests/test_windows.py:474: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_land.py]
    1 failed in 0.09s

### Call 18

Command:
    ! git show --name-only --format= 674a35d8dc96fd1e1cc91ab881e9bf9da3fd70d5 | grep -x tests/test_land.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    uv run --group dev ruff check tests/test_windows.py && uv run --group dev ruff format --check tests/test_windows.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

## Run 2

Session: 0660e36b-7c94-4e44-b989-d5a3701c3d13
Task: land-fix

### Call 1

Command:
    grep -n "def spec_running" -A25 scripts/factory_records.py; grep -n "def _land_round" -A22 tests/test_land.py | grep -n "read_text\|write_text\|open("
Exit: 0
Output:
    504-        if not path.is_file():
    505-            return None
    506-        ids = path.read_text(encoding="utf-8", errors="replace").split()
    507-        mtime = path.stat().st_mtime
    508-        costs = folder / COSTS
    509-        text = costs.read_text(encoding="utf-8", errors="replace") if costs.is_file() else ""
    510-        ledger, draft = folder / LEDGER_FILE, folder / SPEC_DRAFT
    511-        revised = None
    512-        if draft.is_file() and ledger.is_file():
    513-            lines = ledger.read_text(encoding="utf-8", errors="replace").splitlines()
    514-            asked = ledger.stat().st_mtime
    515-            if any(map(REVISION_RE.match, lines)) and asked > draft.stat().st_mtime:
    516-                revised = asked
    517-    except OSError:
    518-        return None
    519-    if not ids:
    11:5246-    (path / "behaviour.md").write_text(_verdict("behaviour", says, asks), encoding="utf-8")
    12:5247-    (path / "code.md").write_text(_verdict("code"), encoding="utf-8")
    15:5250-        (path / factory.VERIFIED).write_text("\n".join(lines) + "\n", encoding="utf-8")
    18:5253-        factory.land_ask_path(folder, k).write_text(ask + "\n", encoding="utf-8")

### Call 2

Command:
    grep -n "costs\b" scripts/factory_records.py | sed -n 1,40p | grep -n "^5[0-3][0-9]:"; python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
    for i in (5246, 5247, 5250, 5253):
        s = lines[i - 1]
        assert s.count('encoding="utf-8")') == 1 and "write_text" in s, (i, s)
        lines[i - 1] = s.replace('encoding="utf-8")', 'encoding="utf-8", newline="\\n")')
    p.write_text("".join(lines), encoding="utf-8", newline="\n")
    EOF
    uv run --group dev ruff format tests/test_land.py scripts/factory_records.py && uv run --group dev ruff check tests/test_land.py scripts/factory_records.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file reformatted, 1 file left unchanged
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 3

Command:
    grep -ln "spec_running" tests/*.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    grep -rn "spec_running" scripts plugins tests | grep -v "def spec_running" | head
Exit: 0
Output:
    scripts/board.py:667:    a spec-writer session runs, a first draft or a revision (`factory_records.spec_running()`);
    scripts/board.py:677:    started = sdlc.factory_records.spec_running(folder, now)
    scripts/factory_records.py:1852:    session runs, a first draft or a revision, by `spec_running()` (`since` when it started);
    scripts/factory_records.py:1885:        if (started := spec_running(folder, now)) is not None:

### Call 5

Command:
    grep -ln "spec_writing\|seed_drafts\|319" tests/test_board.py tests/test_modules.py tests/test_seed*.py 2>/dev/null
Exit: 0
Output:
    (eval):1: no matches found: tests/test_seed*.py

### Call 6

Command:
    grep -ln "seed_drafts\|319" tests/*.py
Exit: 0
Output:
    tests/test_board.py
    tests/test_modules.py

### Call 7

Command:
    uv run --group dev pytest -q -n 4 tests/test_board.py tests/test_modules.py tests/test_land.py "tests/test_windows.py::test_every_portable_test_s_helpers_name_their_encoding[test_land.py]" "tests/test_windows.py::test_every_portable_test_names_its_encoding[test_land.py]"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...............s...........................s...s.s.s.s.s.s.s.s.s........ [  9%]
    ............s...................s.s...................s.s.s.ssss..s.s... [ 18%]
    ...s.s.s.s.s.sssssss.............ssss.s......s......s.s.s............s.s [ 27%]
    s....sss................................................................ [ 36%]
    .....................ss.........ss...................................... [ 46%]
    ........................................................................ [ 55%]
    ........................................................................ [ 64%]
    ........................................................................ [ 73%]
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    .............................................................            [100%]
    727 passed, 54 skipped in 104.82s (0:01:44)

### Call 8

Command:
    uv run --group dev pytest -q tests/test_windows.py -k "helpers_name_their_encoding or names_its_encoding"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 40%]
    ........................................................................ [ 81%]
    ................................                                         [100%]
    176 passed, 62 deselected in 1.91s

