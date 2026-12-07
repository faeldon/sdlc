# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 246eb6e0-8420-4a20-bd5e-96241bd38478
Task: land-review

### Call 1

Command:
    git diff 121952eb75f3e6c920a32297ca6c9879623b4db9...HEAD --stat && git status --short && ls -R .sdlc/work/296-factory-test-gaps
Exit: 0
Output:
    .sdlc/work/296-factory-test-gaps/reviews/land-1:

    .sdlc/work/296-factory-test-gaps/reviews/round-1:
    behaviour.md
    code.md
    docs.md

    .sdlc/work/296-factory-test-gaps/runs:
    approver.sessions
    builder.sessions
    costs.jsonl
    held.md
    land-step.md
    land-times.jsonl
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md

### Call 2

Command:
    git diff 121952eb75f3e6c920a32297ca6c9879623b4db9...HEAD -- tests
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
    ls .sdlc/work/296-factory-test-gaps/checks.md .sdlc/work/296-factory-test-gaps/decisions.md; git log --oneline -5
Exit: 0
Output:
    ls: .sdlc/work/296-factory-test-gaps/checks.md: No such file or directory
    ls: .sdlc/work/296-factory-test-gaps/decisions.md: No such file or directory
    3f26e6ec Close five gaps the factory's test reviewers left in its tests
    121952eb Pay down the docs and style nits, and tell the supervisor to run the gate in the background
    816bcd7a Retire 2026-12-07-24
    aff71496 Close 293-park-module-and-child-env
    aface313 The factory's park and readiness code has a module of its own, and every host command it starts gets an explicit env

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/296-factory-test-gaps/plugins/factory/scripts && grep -n "def person_steps" -A30 factory.py; grep -n "def _met_lock" -A20 landing.py; grep -n "def _train_cleared" -A20 landing.py; grep -n "def _train_failed" -A20 landing.py; grep -n 'answered' factory.py | head -60; grep -n 'handback' ../../../scripts/board.py
Exit: 0
Output:
    3552:    kept change goes to `approve`. At a `review` step, `answered` is the round's reading as a round
    3963:    "build/round-*.answered.md",
    4491:# Who passed a landing's gate, or answered a call: the person, the batch itself (no risk signal),
    4935:    # Busy only with the tree as the check found it: a check that edited the change and answered
    5560:                   "answered": "round before answers delta settled",
    6206:        answered = state.get("answered") or {}
    6207:        if answered.get("narrowed"):
    6212:                f"{i}: {(ledger.get(i) or {}).get('answer') or 'not answered in decisions.md'}"
    6213:                for i in answered["decisions"]
    6216:                "review", "answered", round=rnd, before=rnd - 1, answers="; ".join(answers),
    6217:                delta=", ".join(answered["delta"] or []) or "nothing",
    6242:            expected = (state.get("answered") or state).get("reviewers") or []
    6901:    # answered after the verdict never replaces it (`holds()`). `replies[-1]` is safe: `_claude()`
    6919:        out["answered"] = record_answer(root, folder, target, decided, before)
    8884:    answered = False
    8887:            answered = True
    8895:    if answered:
    8896:        why = f"port {port} answered, but the dev server had exited {proc.returncode}"
    81:# `handback`, the decision in and only the move to `stage: test` owed, are past them all. An
    603:    if step in ("handback", "done"):

### Call 5

Command:
    S=/tmp/bhv296 && rm -rf $S && mkdir -p $S && git clone -q <path-to-clone>/.claude/worktrees/296-factory-test-gaps $S/repo && cd $S/repo && git checkout -q 3f26e6ec && git rev-parse HEAD && cat > $S/mutate.py <<'EOF'
    import sys
    from pathlib import Path

    path, old, new = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    text = path.read_text()
    assert text.count(old) == 1, (old, text.count(old))
    path.write_text(text.replace(old, new))
    EOF
Exit: 0
Output:
    3f26e6ec521b09f4b59881d9b50ebb97bdfb0d4d
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/296-factory-test-gaps

### Call 6

Command:
    sed -n 595,612p <path-to-clone>/.claude/worktrees/296-factory-test-gaps/scripts/board.py; sed -n 6236,6250p <path-to-clone>/.claude/worktrees/296-factory-test-gaps/plugins/factory/scripts/factory.py
Exit: 0
Output:
        # A run stopped early: the record's reasons, and the words the approve step says them in.
        early = (
            {"stuck": rec["stuck"], "untestable": rec["untestable"]}
            if rec["stuck"] or rec["untestable"]
            else None
            before, nits = earlier_nits(state["rounds"], rnd, role, handed)
            if nits:
                prompt += " " + prompt_part("review", "earlier", before=before, nits="; ".join(nits))
            if mismatches := version_mismatches(folder, rnd):
                # One reviewer raises it, so the arbiter weighs one CHANGE (274 R7): `code` when it
                # reviews the round, else the first expected in `REVIEWERS` order.
                expected = (state.get("answered") or state).get("reviewers") or []
                told = "code" if "code" in expected else next(
                    (r for r in REVIEWERS if r in expected), None
                )  # fmt: skip
                if role == told:
                    said = [
                        f"{m['id']}: approved @ {m['approved']}, "
                        + (f"round {m['round']}'s report names {m['named']}" if m["named"]
                           else "the builder's reports name none")

### Call 7

Command:
    cd /tmp/bhv296/repo && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers tests/test_board.py::test_a_handback_step_fills_the_track tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 46ms
    ......                                                                   [100%]
    6 passed in 41.52s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/296-factory-test-gaps

### Call 8

Command:
    cd /tmp/bhv296/repo && python3 ../mutate.py plugins/factory/scripts/factory.py ' + ([upgrade["round"]] if upgrade else []))' ')' && python3 ../mutate.py plugins/factory/scripts/factory.py '(state.get("answered") or state).get("reviewers")' 'state.get("reviewers")' && python3 ../mutate.py scripts/board.py 'if step in ("handback", "done"):' 'if step == "done":' && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers tests/test_board.py::test_a_handback_step_fills_the_track
Exit: 1
Output:
            _run_at(repo, "handback", None)  # no decision.md: the step record alone fills the track
    >       assert _states(_cards(repo)["016-draft-tags"]) == ["done"] * 6
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    tests/test_board.py:915:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    card = {'change': '016-draft-tags', 'id': '016', 'slug': 'draft-tags', 'title': '016 — Draft tags', ...}

        def _states(card: dict) -> list[str]:
    >       return [s["state"] for s in card["progress"]["steps"]]
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^
    E       TypeError: 'NoneType' object is not subscriptable

    tests/test_board.py:822: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round
    FAILED tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers
    FAILED tests/test_board.py::test_a_handback_step_fills_the_track - TypeError:...
    3 failed in 3.61s

### Call 9

Command:
    cd /tmp/bhv296/repo && grep -n "def train_names" -A22 plugins/factory/scripts/landing.py; git checkout -q . && python3 ../mutate.py plugins/factory/scripts/landing.py ' and result["argv"][0] not in ("gate", "accept"):' ':' && uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock
Exit: 1
Output:
        @pytest.mark.portable
        def test_only_a_landing_commands_own_words_meet_gits_lock(tmp_path, capsys, monkeypatch) -> None:
            """268: a red gate or a failed check whose output names `index.lock` is the host's output, so
            it is tried once and left to the next reading; a step's `problem` naming the lock is git's."""

            def said(argv: list[str], **kw) -> dict:
                return {"argv": argv, "code": 1, "said": LOCKED, "out": None, **kw}

            met = factory.landing._met_lock
            assert met(said(["land", "002-bb"])), "a landing command's stderr"
    >       assert not met(said(["gate", "--land"])) and not met(said(["accept", "002-bb"]))
    E       assert (not True)
    E        +  where True = <function _met_lock at 0x109687880>({'argv': ['gate', '--land'], 'code': 1, 'said': "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\nAnother git process seems to be running in this r
    E        +    where {'argv': ['gate', '--land'], 'code': 1, 'said': "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\nAnother git process seems to be running in this repository", 'out': None} = <function test

    tests/test_train.py:2299: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock
    1 failed in 0.65s

### Call 10

Command:
    cd /tmp/bhv296/repo && git checkout -q . && python3 ../mutate.py plugins/factory/scripts/landing.py 'words = [out.get("problem") or "", *(out.get("refusals") or [])]' 'words = [*(out.get("refusals") or [])]' && uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock
Exit: 1
Output:
        def test_only_a_landing_commands_own_words_meet_gits_lock(tmp_path, capsys, monkeypatch) -> None:
            """268: a red gate or a failed check whose output names `index.lock` is the host's output, so
            it is tried once and left to the next reading; a step's `problem` naming the lock is git's."""

            def said(argv: list[str], **kw) -> dict:
                return {"argv": argv, "code": 1, "said": LOCKED, "out": None, **kw}

            met = factory.landing._met_lock
            assert met(said(["land", "002-bb"])), "a landing command's stderr"
            assert not met(said(["gate", "--land"])) and not met(said(["accept", "002-bb"]))
            problem = said(["gate", "--land"], said="", out={"problem": LOCKED})
    >       assert met(problem), "a problem the script words is never the host's output"
    E       AssertionError: a problem the script words is never the host's output
    E       assert False
    E        +  where False = <function _met_lock at 0x109126fc0>({'argv': ['gate', '--land'], 'code': 1, 'said': '', 'out': {'problem': "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\nAnother git process seems

    tests/test_train.py:2301: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock
    1 failed in 0.47s

### Call 11

Command:
    cd /tmp/bhv296/repo && git checkout -q . && python3 ../mutate.py plugins/factory/scripts/landing.py 'if state is None or folder.name not in train_live(state):' 'if state is None or folder.name not in state["changes"]:' && uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
Exit: 1
Output:
            assert before["failed"], "the refusal is kept"
            backup.unlink()
            code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
            assert (code, out["state"]) == (0, "resolved"), out
    >       assert _train_entry(root, tree.name) == before
    E       AssertionError: assert {'worktree': ...266268a', ...} == {'worktree': ...d': None, ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Differing items:
    E         {'failed': None} != {'failed': 'the resolution left README.md.bak, the backup an in-place sed writes beside the file it edits: delete it in its worktree (rm -- README.md.bak), then factory.py resolve 002 --continue, or eject 002 f
    E         {'on': '85c6c5ec834cf84c67274b9e4124068c648ac420'} != {'on': '6eeec5fc93a3353707f410e8805f095975574394'}
    E         {'fault': None} != {'fault': 'the resolution left README.md.bak, the backup an in-place sed writes beside the file it edits: delete it in its worktree (rm -- README.md....
    E
    E         ...Full output truncated (9 lines hidden), use '-vv' to show

    tests/test_train.py:1387: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue
    FAILED tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
    2 failed in 22.39s

### Call 12

Command:
    rm -rf /tmp/bhv296
Exit: 0
Output:
    (Bash completed with no output)

## Run 2

Session: 297b2c2f-1e42-46c5-8470-a89f76dc4986
Task: land-mend

### Call 1

Command:
    git diff 121952eb75f3e6c920a32297ca6c9879623b4db9...HEAD --stat && git status --short && ls -R .sdlc/work/296-factory-test-gaps
Exit: 0
Output:
    behaviour.md

    .sdlc/work/296-factory-test-gaps/reviews/round-1:
    behaviour.md
    code.md
    docs.md

    .sdlc/work/296-factory-test-gaps/runs:
    approver.sessions
    builder.sessions
    costs.jsonl
    held.md
    land-step.md
    land-times.jsonl
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md

### Call 2

Command:
    ls -la /tmp/bhv296 /tmp/bhv296/repo
Exit: 1
Output:
    ls: /tmp/bhv296: No such file or directory
    ls: /tmp/bhv296/repo: No such file or directory

### Call 3

Command:
    git diff 121952eb75f3e6c920a32297ca6c9879623b4db9...HEAD -- tests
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

### Call 4

Command:
    ls .sdlc/work/296-factory-test-gaps/checks.md .sdlc/work/296-factory-test-gaps/decisions.md
Exit: 1
Output:
    ls: .sdlc/work/296-factory-test-gaps/checks.md: No such file or directory
    ls: .sdlc/work/296-factory-test-gaps/decisions.md: No such file or directory

### Call 5

Command:
    rm -rf /tmp/bhv296 && mkdir -p /tmp/bhv296 && git clone -q . /tmp/bhv296/repo && git -C /tmp/bhv296/repo rev-parse HEAD && git rev-parse HEAD && cat > /tmp/bhv296/mutate.py <<'EOF'
    import sys
    from pathlib import Path

    path, old, new = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
    text = path.read_text()
    assert text.count(old) == 1, (old, text.count(old))
    path.write_text(text.replace(old, new))
    EOF
Exit: 0
Output:
    3f26e6ec521b09f4b59881d9b50ebb97bdfb0d4d
    3f26e6ec521b09f4b59881d9b50ebb97bdfb0d4d

### Call 6

Command:
    cd /tmp/bhv296/repo && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers tests/test_board.py::test_a_handback_step_fills_the_track tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 22ms
    ......                                                                   [100%]
    6 passed in 17.43s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/296-factory-test-gaps

### Call 7

Command:
    cd /tmp/bhv296/repo && python3 ../mutate.py plugins/factory/scripts/factory.py ' + ([upgrade["round"]] if upgrade else []))' ')' && python3 ../mutate.py plugins/factory/scripts/factory.py '(state.get("answered") or state).get("reviewers")' 'state.get("reviewers")' && python3 ../mutate.py scripts/board.py 'if step in ("handback", "done"):' 'if step == "done":' && uv run --group dev pytest -q -p no:cacheprovider tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers tests/test_board.py::test_a_handback_step_fills_the_track
Exit: 1
Output:
            _run_at(repo, "handback", None)  # no decision.md: the step record alone fills the track
    >       assert _states(_cards(repo)["016-draft-tags"]) == ["done"] * 6
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

    tests/test_board.py:915:
    _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

    card = {'change': '016-draft-tags', 'id': '016', 'slug': 'draft-tags', 'title': '016 — Draft tags', ...}

        def _states(card: dict) -> list[str]:
    >       return [s["state"] for s in card["progress"]["steps"]]
                                        ^^^^^^^^^^^^^^^^^^^^^^^^^
    E       TypeError: 'NoneType' object is not subscriptable

    tests/test_board.py:822: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_person_steps_start_at_the_upgrade_round
    FAILED tests/test_prompts.py::test_an_answered_round_tells_the_mismatch_to_its_own_reviewers
    FAILED tests/test_board.py::test_a_handback_step_fills_the_track - TypeError:...
    3 failed in 0.87s

### Call 8

Command:
    cd /tmp/bhv296/repo && git checkout -q . && python3 ../mutate.py plugins/factory/scripts/landing.py ' and result["argv"][0] not in ("gate", "accept"):' ':' && uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock
Exit: 1
Output:
        @pytest.mark.portable
        def test_only_a_landing_commands_own_words_meet_gits_lock(tmp_path, capsys, monkeypatch) -> None:
            """268: a red gate or a failed check whose output names `index.lock` is the host's output, so
            it is tried once and left to the next reading; a step's `problem` naming the lock is git's."""

            def said(argv: list[str], **kw) -> dict:
                return {"argv": argv, "code": 1, "said": LOCKED, "out": None, **kw}

            met = factory.landing._met_lock
            assert met(said(["land", "002-bb"])), "a landing command's stderr"
    >       assert not met(said(["gate", "--land"])) and not met(said(["accept", "002-bb"]))
    E       assert (not True)
    E        +  where True = <function _met_lock at 0x10b25f880>({'argv': ['gate', '--land'], 'code': 1, 'said': "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\nAnother git process seems to be running in this r
    E        +    where {'argv': ['gate', '--land'], 'code': 1, 'said': "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\nAnother git process seems to be running in this repository", 'out': None} = <function test

    tests/test_train.py:2299: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock
    1 failed in 0.22s

### Call 9

Command:
    cd /tmp/bhv296/repo && git checkout -q . && python3 ../mutate.py plugins/factory/scripts/landing.py 'words = [out.get("problem") or "", *(out.get("refusals") or [])]' 'words = [*(out.get("refusals") or [])]' && uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock
Exit: 1
Output:
        def test_only_a_landing_commands_own_words_meet_gits_lock(tmp_path, capsys, monkeypatch) -> None:
            """268: a red gate or a failed check whose output names `index.lock` is the host's output, so
            it is tried once and left to the next reading; a step's `problem` naming the lock is git's."""

            def said(argv: list[str], **kw) -> dict:
                return {"argv": argv, "code": 1, "said": LOCKED, "out": None, **kw}

            met = factory.landing._met_lock
            assert met(said(["land", "002-bb"])), "a landing command's stderr"
            assert not met(said(["gate", "--land"])) and not met(said(["accept", "002-bb"]))
            problem = said(["gate", "--land"], said="", out={"problem": LOCKED})
    >       assert met(problem), "a problem the script words is never the host's output"
    E       AssertionError: a problem the script words is never the host's output
    E       assert False
    E        +  where False = <function _met_lock at 0x107812fc0>({'argv': ['gate', '--land'], 'code': 1, 'said': '', 'out': {'problem': "the commit failed: fatal: Unable to create '/r/.git/index.lock': File exists.\n\nAnother git process seems

    tests/test_train.py:2301: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_only_a_landing_commands_own_words_meet_gits_lock
    1 failed in 0.15s

### Call 10

Command:
    cd /tmp/bhv296/repo && git checkout -q . && python3 ../mutate.py plugins/factory/scripts/landing.py 'if state is None or folder.name not in train_live(state):' 'if state is None or folder.name not in state["changes"]:' && uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
Exit: 1
Output:
            backup.unlink()
            code, out = _run(capsys, factory.landing.cmd_resolve, tree, "002", True)
            assert (code, out["state"]) == (0, "resolved"), out
    >       assert _train_entry(root, tree.name) == before
    E       AssertionError: assert {'worktree': ...b3dcd04', ...} == {'worktree': ...d': None, ...}
    E
    E         Omitting 7 identical items, use -vv to show
    E         Differing items:
    E         {'stacking': None} != {'stacking': '4154554f593f95441d4c9a3c8cd5a26089b194b9'}
    E         {'on': '4154554f593f95441d4c9a3c8cd5a26089b194b9'} != {'on': 'cbb1552e38453ea4f25b51bca806c3b17cf85e29'}
    E         {'fault': None} != {'fault': 'the resolution left README.md.bak, the backup an in-place sed writes beside the file it edits: delete it in its worktree (rm -- README.md.bak), then factory.py resolve 002 --continue, or eject 002 fro
    E         {'failed': None} != {'failed': 'the resolution left README.md.bak, the backup an in-place se...
    E
    E         ...Full output truncated (8 lines hidden), use '-vv' to show

    tests/test_train.py:1387: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_an_ejected_change_stays_ejected_after_resolve_continue
    FAILED tests/test_train.py::test_a_resolution_that_finishes_never_clears_an_ejected_changes_entry
    2 failed in 13.18s

### Call 11

Command:
    rm -rf /tmp/bhv296
Exit: 0
Output:
    (Bash completed with no output)

