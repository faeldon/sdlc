# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: cf4e4fba-e121-44ae-ac53-b092d84392cf
Task: review

### Call 1

Command:
    ls -R .sdlc/work/296-factory-test-gaps && git log --oneline -5 && git status --short && git diff $(git merge-base HEAD main) --stat
Exit: 0
Output:
    held.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    816bcd7a Retire 2026-12-07-24
    aff71496 Close 293-park-module-and-child-env
    aface313 The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env
    61532b4c Close 297-ship-case-graders
    5d2831f8 The ship cases' graders pass a run that did right
     M tests/test_board.py
     M tests/test_factory_loop.py
     M tests/test_prompts.py
     M tests/test_train.py
    ?? .sdlc/work/296-factory-test-gaps/
     tests/test_board.py        |  3 +-
     tests/test_factory_loop.py | 13 ++++++++
     tests/test_prompts.py      | 18 +++++++++++
     tests/test_train.py        | 80 ++++++++++++++++++++++++++++++++++++++++++++++
     4 files changed, 112 insertions(+), 2 deletions(-)

### Call 2

Command:
    git diff
Exit: 0
Output:
    +        return {"argv": argv, "code": 1, "said": LOCKED, "out": None, **kw}
    +
    +    met = factory.landing._met_lock
    +    assert met(said(["land", "002-bb"])), "a landing command's stderr"
    +    assert not met(said(["gate", "--land"])) and not met(said(["accept", "002-bb"]))
    +    problem = said(["gate", "--land"], said="", out={"problem": LOCKED})
    +    assert met(problem), "a problem the script words is never the host's output"
    +    assert not met(said(["land", "002-bb"], code=0)), "a step that succeeded met nothing"
    +    ran = _answers(monkeypatch, [{"code": 1, "said": LOCKED}, {}])
    +    readings = iter([_step("gate"), {"next": "done"}])
    +    monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    +    capsys.readouterr()
    +    code = factory.landing._run_loop(tmp_path)
    +    out = json.loads(capsys.readouterr().out)
    +    assert (code, out.get("done")) == (0, True) and len(ran) == 1, (out, ran)
    +
    +
     @pytest.mark.portable
     def test_train_run_never_retries_a_refusal(tmp_path, capsys, monkeypatch) -> None:
         """268: a refusal that isn't git's lock stops the loop at once, as before: one try."""

### Call 3

Command:
    grep -n "def person_steps" -A30 plugins/factory/scripts/factory.py; grep -n "def _met_lock" -B3 -A22 plugins/factory/scripts/landing.py; grep -n "def train_names\|def _train_cleared\|def _train_failed\|def train_live" -A22 plugins/factory/scripts/landing.py; grep -n 'state\["answered"\]\|state.get("answered")' plugins/factory/scripts/*.py; grep -n "handback" scripts/board.py
Exit: 0
Output:
    2249-        return
    2250-    state, mine = named
    2251-    if not mine.get("failed") and mine.get("fault_cause") != "refusal":
    2252-        return
    2253-    mine["failed"] = None
    2254-    if mine.get("fault_cause") == "refusal":
    2255-        mine["fault"], mine["fault_cause"] = None, None
    2256-    write_train(root, state)
    2257-
    2258-
    2259-def _stacked_now(root: Path, folder: Path, state: dict, mine: dict) -> None:
    2260-    """A stack that finished: the change sits on what it was stacking onto."""
    2261-    mine["on"], mine["stacking"] = mine["stacking"], None
    2262-    mine["stacked"] = factory._git(root, "rev-parse", "HEAD")
    2263-    write_train(root, state)
    2264-
    plugins/factory/scripts/factory.py:6206:        answered = state.get("answered") or {}
    plugins/factory/scripts/factory.py:6242:            expected = (state.get("answered") or state).get("reviewers") or []
    81:# `handback`, the decision in and only the move to `stage: test` owed, are past them all. An
    603:    if step in ("handback", "done"):

### Call 4

Command:
    D=$(mktemp -d /tmp/behav296.XXXXXX) && rsync -a --exclude .git --exclude .venv --exclude __pycache__ --exclude .pytest_cache --exclude .ruff_cache <path-to-clone>/.claude/worktrees/296-factory-test-gaps/ "$D/" && echo $D
Exit: 0
Output:
    /tmp/behav296.GO3geW

### Call 5

Command:
    cd /tmp/behav296.GO3geW && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_factory_loop.py::test_person_steps_read_the_run_s_builder_reports tests/test_board.py::test_a_handback_step_fills_the_track tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry -rs
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 107ms
    .......                                                                  [100%]
    7 passed in 103.85s (0:01:43)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/296-factory-test-gaps

### Call 6

Command:
    M=$(mktemp -d /tmp/behav296m.XXXXXX) && cat > "$M/mutate.py" <<'EOF'
    import pathlib, subprocess, sys

    root = pathlib.Path(sys.argv[1])
    F, L, B = "plugins/factory/scripts/factory.py", "plugins/factory/scripts/landing.py", "scripts/board.py"
    T = "tests/test_train.py::"
    EJ = [T + "test_an_ejected_change_stays_ejected_after_resolve_continue",
          T + "test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry"]
    LOCK = [T + "test_only_a_landing_commands_own_words_meet_gits_lock"]
    cases = {
        "upgrade": (F, ' + ([upgrade["round"]] if upgrade else []))', ')',
                    ["tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round"]),
        "lock-exclusion": (L, ' and result["argv"][0] not in ("gate", "accept")', '', LOCK),
        "lock-problem": (L, 'words = [out.get("problem") or "", ', 'words = [', LOCK),
        "answered": (F, 'expected = (state.get("answered") or state).get', 'expected = state.get',
                     ["tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers"]),
        "handback": (B, 'if step in ("handback", "done"):', 'if step in ("done",):',
                     ["tests/test_board.py::test_a_handback_step_fills_the_track"]),
        "ejected-live": (L, 'if state is None or folder.name not in train_live(state):', 'if state is None:', EJ),
    }
    for name, (rel, old, new, tests) in cases.items():
        path = root / rel
        text = path.read_text(encoding="utf-8")
        assert text.count(old) == 1, (name, text.count(old))
        path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
        try:
            r = subprocess.run(["uv", "run", "--group", "dev", "pytest", "-q", "-p", "no:cacheprovider", *tests],
                               cwd=root, capture_output=True, encoding="utf-8", errors="replace", timeout=400)
            tail = [l for l in r.stdout.splitlines() if l.startswith("FAILED") or " passed" in l or " failed" in l]
            print(name, "exit", r.returncode, *tail, sep="\n  ", flush=True)
        finally:
            path.write_text(text, encoding="utf-8", newline="\n")
    EOF
    echo "$M"
Exit: 0
Output:
    /tmp/behav296m.1X7bPw

### Call 7

Command:
    python3 -I /tmp/behav296m.1X7bPw/mutate.py /tmp/behav296.GO3geW
Exit: 1
Output:
    upgrade
      exit
      1
      FAILED tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round
      1 failed in 1.40s
    Traceback (most recent call last):
      File "/tmp/behav296m.1X7bPw/mutate.py", line 23, in <module>
        assert text.count(old) == 1, (name, text.count(old))
               ^^^^^^^^^^^^^^^^^^^^
    AssertionError: ('lock-exclusion', 2)

### Call 8

Command:
    python3 -I - <<'EOF'
    import pathlib
    p = pathlib.Path("/tmp/behav296m.1X7bPw/mutate.py")
    t = p.read_text()
    t = t.replace("""(L, ' and result["argv"][0] not in ("gate", "accept")', '', LOCK)""", """(L, 'if result["code"] and result["argv"][0] not in ("gate", "accept"):\\n        words.append', 'if result["code"]:\\n        words.append', LOCK)""")
    p.write_text(t, newline="\n")
    EOF
    python3 -I /tmp/behav296m.1X7bPw/mutate.py /tmp/behav296.GO3geW
Exit: 0
Output:
              """268: a red gate or a failed check whose output names `index.lock` is the host's output, so
      E        +  where False = <function _met_lock at 0x1070f8860>({'argv': ['gate', '--land'], 'code': 1, 'said': '', 'out': {'problem': "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\nAnother git process see
      FAILED tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock
      1 failed in 0.31s
    answered
      exit
      1
      FAILED tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers
      1 failed in 0.37s
    handback
      exit
      1
      FAILED tests/test_board.py::test_a_handback_step_fills_the_track - TypeError:...
      1 failed in 2.81s
    ejected-live
      exit
      1
      FAILED tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue
      FAILED tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
      2 failed in 78.52s (0:01:18)

## Run 2

Session: ae6a23e3-bf1d-4340-9339-56b2d2f60f68
Task: mend

### Call 1

Command:
    ls -R .sdlc/work/296-factory-test-gaps && git log --oneline -5 && git status --short && git diff $(git merge-base HEAD main) --stat
Exit: 0
Output:
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    stopped.md
    816bcd7a Retire 2026-12-07-24
    aff71496 Close 293-park-module-and-child-env
    aface313 The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env
    61532b4c Close 297-ship-case-graders
    5d2831f8 The ship cases' graders pass a run that did right
     M tests/test_board.py
     M tests/test_factory_loop.py
     M tests/test_prompts.py
     M tests/test_train.py
    ?? .sdlc/work/296-factory-test-gaps/
     tests/test_board.py        |  3 +-
     tests/test_factory_loop.py | 13 ++++++++
     tests/test_prompts.py      | 18 +++++++++++
     tests/test_train.py        | 80 ++++++++++++++++++++++++++++++++++++++++++++++
     4 files changed, 112 insertions(+), 2 deletions(-)

### Call 2

Command:
    git diff $(git merge-base HEAD main) -- tests
Exit: 0
Output:
    +        return {"argv": argv, "code": 1, "said": LOCKED, "out": None, **kw}
    +
    +    met = factory.landing._met_lock
    +    assert met(said(["land", "002-bb"])), "a landing command's stderr"
    +    assert not met(said(["gate", "--land"])) and not met(said(["accept", "002-bb"]))
    +    problem = said(["gate", "--land"], said="", out={"problem": LOCKED})
    +    assert met(problem), "a problem the script words is never the host's output"
    +    assert not met(said(["land", "002-bb"], code=0)), "a step that succeeded met nothing"
    +    ran = _answers(monkeypatch, [{"code": 1, "said": LOCKED}, {}])
    +    readings = iter([_step("gate"), {"next": "done"}])
    +    monkeypatch.setattr(factory.landing, "_run_one", lambda m, argv, cwd: (0, next(readings), ""))
    +    capsys.readouterr()
    +    code = factory.landing._run_loop(tmp_path)
    +    out = json.loads(capsys.readouterr().out)
    +    assert (code, out.get("done")) == (0, True) and len(ran) == 1, (out, ran)
    +
    +
     @pytest.mark.portable
     def test_train_run_never_retries_a_refusal(tmp_path, capsys, monkeypatch) -> None:
         """268: a refusal that isn't git's lock stops the loop at once, as before: one try."""

### Call 3

Command:
    d=$(mktemp -d /tmp/behav296.XXXXXX) && rsync -a --exclude .git --exclude .venv --exclude __pycache__ ./ "$d"/ && echo "$d"
Exit: 0
Output:
    /tmp/behav296.ksUShL

### Call 4

Command:
    grep -n -A22 "def _met_lock\|def train_names\|def _train_cleared\|def _train_failed" plugins/factory/scripts/landing.py; grep -n -A20 "def person_steps" plugins/factory/scripts/factory.py; grep -rn 'handback' scripts/board.py; grep -n '\["answered"\]\|get("answered")' plugins/factory/scripts/*.py
Exit: 0
Output:
    2246-        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    2247-        for m in filter(None, map(PERSON_RE.match, lines)):
    2248-            step = " ".join(m.group(1).split())
    2249-            if step not in steps:
    2250-                steps.append(step)
    2251-    return steps
    2252-
    2253-
    2254-NO_DECISION = (
    2255-    "decision.md holds no DECISION: READY or DECISION: ESCALATE the script reads (first, or the "
    scripts/board.py:81:# `handback`, the decision in and only the move to `stage: test` owed, are past them all. An
    scripts/board.py:603:    if step in ("handback", "done"):
    plugins/factory/scripts/run_state.py:323:        expected = (_docs_at(docs, built) or run["answered"].get(built) or run)["reviewers"]
    plugins/factory/scripts/run_state.py:327:        reading = _docs_at(docs, last["round"]) or run["answered"].get(last["round"])
    plugins/factory/scripts/run_state.py:342:    out["answered"] = run["answered"].get(out["round"]) if out["next"] == "review" else None
    plugins/factory/scripts/factory.py:2203:    run["answered"] = {}
    plugins/factory/scripts/factory.py:2207:            run["answered"][n] = reading
    plugins/factory/scripts/factory.py:6206:        answered = state.get("answered") or {}
    plugins/factory/scripts/factory.py:6242:            expected = (state.get("answered") or state).get("reviewers") or []
    plugins/factory/scripts/factory.py:6919:        out["answered"] = record_answer(root, folder, target, decided, before)

### Call 5

Command:
    cd /tmp/behav296.ksUShL && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_factory_loop.py::test_person_steps_read_the_run_s_builder_reports tests/test_board.py::test_a_handback_step_fills_the_track tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry -rs
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 88ms
    .......                                                                  [100%]
    7 passed in 38.63s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/296-factory-test-gaps

### Call 6

Command:
    m=$(mktemp -d /tmp/mut296.XXXXXX) && cat > "$m/mutate.py" <<'EOF'
    import subprocess
    import sys
    from pathlib import Path

    root = Path(sys.argv[1])
    F = "plugins/factory/scripts/factory.py"
    L = "plugins/factory/scripts/landing.py"
    LOOP = "tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round"
    LOCK = "tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock"
    PROMPT = "tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers"
    BOARD = "tests/test_board.py::test_a_handback_step_fills_the_track"
    EJECT = [
        "tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue",
        "tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry",
    ]
    MUTATIONS = [
        ("upgrade cutoff", F, ' + ([upgrade["round"]] if upgrade else []))', ")", [LOOP]),
        ("gate/accept exclusion", L, ' and result["argv"][0] not in ("gate", "accept")', "", [LOCK]),
        ("problem word", L, 'words = [out.get("problem") or "", ', "words = [", [LOCK]),
        ("answered reviewers", F, 'expected = (state.get("answered") or state)', "expected = state",
         [PROMPT]),
        ("handback step", "scripts/board.py", 'if step in ("handback", "done"):',
         'if step in ("done",):', [BOARD]),
        ("live check", L, "if state is None or folder.name not in train_live(state):",
         "if state is None:", EJECT),
    ]
    for label, rel, old, new, tests in MUTATIONS:
        path = root / rel
        text = path.read_text(encoding="utf-8")
        assert text.count(old) == 1, (label, text.count(old))
        path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
        try:
            run = subprocess.run(
                ["uv", "run", "--group", "dev", "pytest", "-q", "-p", "no:cacheprovider", *tests],
                cwd=root, capture_output=True, encoding="utf-8", errors="replace",
            )
        finally:
            path.write_text(text, encoding="utf-8", newline="\n")
        tail = [x for x in run.stdout.splitlines() if x.startswith("FAILED") or " in " in x[-20:]]
        print(f"== {label}: exit {run.returncode}")
        print("\n".join(tail[-4:]))
    EOF
    echo "$m"
Exit: 0
Output:
    /tmp/mut296.41RAFH

### Call 7

Command:
    python3 -I /tmp/mut296.41RAFH/mutate.py /tmp/behav296.ksUShL
Exit: 1
Output:
    == upgrade cutoff: exit 1
    FAILED tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round
    1 failed in 0.71s
    Traceback (most recent call last):
      File "/tmp/mut296.41RAFH/mutate.py", line 30, in <module>
        assert text.count(old) == 1, (label, text.count(old))
               ^^^^^^^^^^^^^^^^^^^^
    AssertionError: ('gate/accept exclusion', 2)

### Call 8

Command:
    git status --short
Exit: 0
Output:
     M tests/test_board.py
     M tests/test_factory_loop.py
     M tests/test_prompts.py
     M tests/test_train.py
    ?? .sdlc/work/296-factory-test-gaps/

### Call 9

Command:
    grep -n 'not in ("gate", "accept")' /tmp/behav296.ksUShL/plugins/factory/scripts/landing.py
Exit: 0
Output:
    3252:    if result["code"] and result["argv"][0] not in ("gate", "accept"):
    3332:                failed = result["code"] and result["argv"][0] not in ("gate", "accept")

### Call 10

Command:
    python3 -I - <<'EOF'
    from pathlib import Path

    p = Path("/tmp/mut296.41RAFH/mutate.py")
    t = p.read_text(encoding="utf-8")
    old = """L, ' and result["argv"][0] not in ("gate", "accept")', "", [LOCK]),"""
    new = """L, 'if result["code"] and result["argv"][0] not in ("gate", "accept"):',
         'if result["code"]:', [LOCK]),"""
    assert t.count(old) == 1
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    python3 -I /tmp/mut296.41RAFH/mutate.py /tmp/behav296.ksUShL
Exit: 0
Output:
    == upgrade cutoff: exit 1
    FAILED tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round
    1 failed in 0.70s
    == gate/accept exclusion: exit 1
    FAILED tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock
    1 failed in 0.88s
    == problem word: exit 1
    FAILED tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock
    1 failed in 0.55s
    == answered reviewers: exit 1
    FAILED tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers
    1 failed in 0.53s
    == handback step: exit 1
    FAILED tests/test_board.py::test_a_handback_step_fills_the_track - TypeError:...
    1 failed in 1.33s
    == live check: exit 1
    FAILED tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue
    FAILED tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
    2 failed in 26.23s

### Call 12

Command:
    grep -n -A8 "^def _states\|^def _run_at" tests/test_board.py; grep -n -B4 -A8 'if step in ("handback", "done"):' scripts/board.py
Exit: 0
Output:
    823-
    824-
    825-TRACKS = {
    826-    "build": ["current", "todo", "todo", "todo", "todo", "todo"],
    827-    "gate": ["done", "current", "todo", "todo", "todo", "todo"],
    828-    "fix": ["done", "current", "todo", "todo", "todo", "todo"],
    829-    "review": ["done", "done", "current", "todo", "todo", "todo"],
    599-        return None
    600-    paused = step in sdlc.factory_records.PAUSES
    601-    after = renamed.get(rec.get("after") or "", rec.get("after") or "")
    602-    at = AT.get(after) if paused else AT.get(step)
    603:    if step in ("handback", "done"):
    604-        at = len(TRACK)
    605-    if at is None:
    606-        return None
    607-    rnd = rec["round"] or (max(entry.get("built") or [0]) or None)
    608-    # A run stopped early: the record's reasons, and the words the approve step says them in.
    609-    early = (
    610-        {"stuck": rec["stuck"], "untestable": rec["untestable"]}
    611-        if rec["stuck"] or rec["untestable"]

