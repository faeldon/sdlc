# Evidence: build/land-3.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ecfffbd6-02ee-4e90-83c1-bda03bcbe8aa
Task: train-resolve

### Call 1

Command:
    git diff --name-only --diff-filter=U; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' AGENTS.md plugins/factory/scripts/factory.py
Exit: 0
Output:
    AGENTS.md
    plugins/factory/scripts/factory.py

### Call 2

Command:
    grep -n '<<<<<<<\|=======\|>>>>>>>' AGENTS.md plugins/factory/scripts/factory.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    git status --short | head; git diff | head -50
Exit: 0
Output:
    + `factory_records.py` and pinned), or a `verified.md` the script can't read, is the one stop a run
    + mends, once a round for each role, a landing round counting as its own (`agent --task mend` or
     -`--task land-mend`, recorded in `runs/mended`). No agent but the builder runs `checks.md`
    ++`--task land-mend`, recorded in `runs/mended`); a reply still unread after its mend is a `reask`
    ++stop, one fresh session of that role a round, the landing's counted apart, run only behind the
    ++person's yes (`--task reask` or `--task land-reask`, recorded there too, `reasked()`), and after it
    ++`hand`, shipped by hand. No agent but the builder runs `checks.md`
    + (`test_no_agent_but_the_builder_runs_checks`). Only the current `decision.md` is ever a run's
    + decision: an ESCALATE sent back for another build (`restart_state()`, `cmd_restart()`) is kept as
    + `decision-<n>.md`, never written over, and its new run counts its rounds from the round its
    + `build/round-<R>.restart.md` names. The eval and the review write only under `.sdlc/reports/`, and
    + never the register.

      ## Invariants the tests enforce

    diff --cc plugins/factory/scripts/factory.py
    index 870d9070,35753ee6..00000000
    --- a/plugins/factory/scripts/factory.py
    +++ b/plugins/factory/scripts/factory.py
    @@@ -2639,30 -2404,9 +2436,30 @@@ def _flipped(exit: int, flip: bool) ->

### Call 4

Command:
    git diff plugins/factory/scripts/factory.py | head -150; git diff --stat | tail -3
Exit: 0
Output:
          # What the session ran, from its own stream, beside the reply that owes evidence for it: a
    -     # record that can't be written stops nothing, and the reply is judged as before (R6).
    +     # record that can't be written is noted in `runs/unrecorded`, and the reply stops (280).
          if role in EVIDENCE_ROLES and evidence_record(folder, target) is not None:
              out["evidence"] = _record_evidence(root, folder, target, session, task, calls)
     -    if task in ("mend", "land-mend"):
     -        rnd = mend_round(state, role) if task == "mend" else f"land-{land_round(folder)}"
     +    if task in ("mend", "land-mend", REASK, "land-reask"):
     +        landed = task in LAND_TASKS
     +        rnd = f"land-{land_round(folder)}" if landed else mend_round(state, role)
     +        kind = f" {REASK}" if task in (REASK, "land-reask") else ""
              with (folder / MENDED).open("a", encoding="utf-8", newline="\n") as f:
     -            f.write(f"{role} {rnd}\n")
     +            f.write(f"{role} {rnd}{kind}\n")
          # The reply is filed for the person to read, and the run stops on the edit (276).
          if edited:
              return emit({**out, "problem": edited}, 1)
     plugins/factory/scripts/factory.py                 | Unmerged
     plugins/factory/scripts/factory.py                 | 341 +++++----------------
     5 files changed, 95 insertions(+), 291 deletions(-)

### Call 5

Command:
    grep -n "read_evidence\|is_read(" plugins/factory/scripts/factory.py AGENTS.md | head; uv run --quiet --script plugins/factory/scripts/factory.py --help >/dev/null && echo ok
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2168:def read_evidence_record(text: str) -> list[dict]:
    plugins/factory/scripts/factory.py:2486:    calls = read_evidence_record(record.read_text(encoding="utf-8"))
    ok

### Call 6

Command:
    uv run --group dev pytest -q -n auto -k "evidence or reads_a_file or reask or modules" 2>&1 | tail -8
Exit: 0
Output:
    E
    E         At index 0 diff: 'pass' != 'stop'
    E         Use -v to get more diff

    tests/test_land.py:3193: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_landing_round_reasks_once_then_stops - Asse...
    1 failed, 149 passed in 23.98s

### Call 7

Command:
    sed -n 3150,3200p tests/test_land.py
Exit: 0
Output:
        sessions = folder / "runs" / "reviewer-behaviour.sessions"
        before = sessions.read_text(encoding="utf-8") if sessions.is_file() else None
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert (code, out["to"]) == (0, f".sdlc/work/{tree.name}/reviews/land-1/behaviour.md"), out
        [argv] = calls
        assert "--session-id" in argv and "--resume" not in argv
        assert "Review landing round 1" in argv[argv.index("-p") + 1]
        step = factory.read_land_step((folder / factory.LAND_STEP).read_text(encoding="utf-8"))
        assert step["step"] == "mend", step
        assert mended.read_text(encoding="utf-8").splitlines()[-1] == "behaviour land-1 reask"
        assert (sessions.read_text(encoding="utf-8") if sessions.is_file() else None) == before
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
        assert "/sdlc:ship 001" in out["problems"][-1], out["problems"]
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert code == 1 and "not a reask for behaviour" in out["refusals"][0] and len(calls) == 1


    def test_the_landing_loop_names_its_mend() -> None:
        """109 R14, 147: the landing's loop runs `land-mend` for each role `land-verdicts` names."""

### Call 8

Command:
    grep -n "^NO_EXIT" -A8 tests/test_land.py | head -20; git show 6f8870925e4e94c8388eb9742421e7efe6db53d9 --stat | grep tests; git show 6f8870925e4e94c8388eb9742421e7efe6db53d9 -- tests/test_land.py | head -80
Exit: 0
Output:
         assert not asks(), "every reviewer at the run's depth passed it"
         assert factory.landing._amend_record(tree, folder) is None
         assert not asks(), "the landing's own record moved HEAD: the pass still stands"
    @@ -1524,6 +1530,7 @@ def test_a_resolution_the_build_reviewed_is_no_signal_and_one_after_it_is(tmp_pa
         (folder / "reviews" / "round-1").mkdir(parents=True)
         for role in roles:
             (folder / "reviews" / "round-1" / f"{role}.md").write_text(_verdict(role), encoding="utf-8")
    +        _recorded(folder / "reviews" / "round-1" / f"{role}.md")
         assert asked() == [], "the round's reviewers read the resolution as it stands"
         (tree / "README.md").write_text("rebuilt's one, edited after\ntwo\nthree\n", encoding="utf-8")
         assert asked() == [f"{said}: README.md"], "edited after the round's snapshot"
    @@ -1549,6 +1556,7 @@ def test_an_auto_landing_never_closes_over_a_resolution_no_review_passed(tmp_pat
         cfg = factory.load_config(tree)[0]
         for role in factory.landing.land_verdict(tree, folder, cfg, 1)["missing"]:
             (reviews / f"{role}.md").write_text(_verdict(role), encoding="utf-8")
    +        _recorded(reviews / f"{role}.md")
         code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
         assert code == 0 and "merge" in out["done"], out

    @@ -2627,63 +2635,12 @@ def test_resolve_onto_the_base_outside_a_train(tmp_path, capsys) -> None:

### Call 9

Command:
    git show 6f8870925e4e94c8388eb9742421e7efe6db53d9 -- tests/test_land.py | grep -n "reask" ; git log --oneline -3; git show c7e84d6e1768656c8ff2c984e12f881a272153df --stat | head -20
Exit: 0
Output:
    commit c7e84d6e1768656c8ff2c984e12f881a272153df
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Sun Dec 6 20:06:12 2026 +0800

        With the factory on, status recommends build for a seed, not intent

        `sdlc.py status` hard-codes every seed's command as `/sdlc:intent <id>` (the `seed()` row in `scripts/sdlc.py`, a theme's group `/sdlc:intent <id> <id>`, and "pay down the [<theme>] nits"), which status's `SKILL.md` repeats and the boar

        Carried forward:
        - `seed_command()` copies only the refusals of `cmd_seed()` that hang on the seed itself (a → 2026-12-06-1
        - A theme's group command takes its ideas only, as it did; build now takes bugs and nits in a → 2026-12-06-2

        Refs #284
        Sdlc-Landed: by=person

     .../build/round-1.behaviour.evidence.md            |  131 ++
     .../build/round-1.evidence.md                      | 1295 ++++++++++++++++++++
     .../build/round-1.files                            |   12 +
     .../build/round-1.gate.md                          |   94 ++
     .../284-status-recommends-build/build/round-1.md   |   52 +

### Call 10

Command:
    uv run --group dev pytest -q tests/test_land.py::test_a_landing_round_reasks_once_then_stops 2>&1 | grep -n "^E\|Error" | head; grep -n "def _replies" -A25 tests/test_land.py | head -50
Exit: 0
Output:
    2984-        calls.append(argv)
    2985-        return 0, [reply], None, figures, said_calls(reply)
    2986-
    2987-    monkeypatch.setattr(factory, "_claude", fake)
    2988-    return calls
    2989-
    2990-
    2991-@needs_uv
    2992-def test_a_landing_review_reads_the_change_from_its_rounds_own_base(tmp_path, capsys) -> None:
    2993-    """121: a commit that reaches the base branch after the landing rebased the change is never
    2994-    in the diff its reviewers and arbiter are told to read, so it never reads as the change's."""
    2995-    root, tree = _landing(tmp_path, capsys)
    2996-    folder = _folder(tree)
    2997-    rebased_onto = _git(root, "rev-parse", "main")
    2998-    (root / "later.txt").write_text("filed after the rebase\n", encoding="utf-8")
    2999-    _git(root, "add", "later.txt")
    3000-    _git(root, "commit", "-q", "-m", "main moves again, under the landing")
    3001-    moved = _git(root, "rev-parse", "main")
    3002-    (folder / "reviews" / "land-1" / "code.md").write_text(
    3003-        "VERDICT: CHANGES\n- CHANGE: later.txt:1: put it back\n", encoding="utf-8"

## Run 2

Session: bd36c781-4a5d-4e88-9088-f32767d29415
Task: land-fix

### Call 1

Command:
    grep -n "reask" tests/test_land.py | head -40
Exit: 0
Output:
    3127:    assert out["next"] == "reask", "still disagreeing after its one mend: asked afresh (264)"
    3156:def test_a_landing_round_reasks_once_then_stops(tmp_path, capsys, monkeypatch) -> None:
    3157:    """264 R8: a landing reply still unread after its one mend is `reask`, counted apart from every
    3158:    build round's; `land-reask` runs that role in a fresh session, writes over its reply under
    3167:    mended.write_text("behaviour 1\nbehaviour 1 reask\n", encoding="utf-8")
    3169:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    3170:    assert code == 1 and "not a reask for behaviour" in out["refusals"][0], "its mend is left"
    3172:    assert (out["next"], out["mend"], out["reask"]) == ("mend", ["behaviour"], []), out
    3176:    assert (out["next"], out["mend"], out["reask"]) == ("reask", [], ["behaviour"]), out
    3178:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    3183:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    3190:    assert mended.read_text(encoding="utf-8").splitlines()[-1] == "behaviour land-1 reask"
    3193:    assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
    3195:    code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
    3196:    assert code == 1 and "not a reask for behaviour" in out["refusals"][0] and len(calls) == 1

### Call 2

Command:
    sed -n 3100,3200p tests/test_land.py; uv run --group dev pytest -q tests/test_land.py -k "reask or mend" 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -20
Exit: 0
Output:
        step = factory.read_land_step((folder / factory.LAND_STEP).read_text(encoding="utf-8"))
        assert step["step"] == "mend", step
        assert mended.read_text(encoding="utf-8").splitlines()[-1] == "behaviour land-1 reask"
        assert (sessions.read_text(encoding="utf-8") if sessions.is_file() else None) == before
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert (out["next"], out["mend"], out["reask"]) == ("stop", [], []), out
        assert "/sdlc:ship 001" in out["problems"][-1], out["problems"]
        code, out = _run(capsys, factory.cmd_agent, tree, "001", "land-reask", "behaviour", None)
        assert code == 1 and "not a reask for behaviour" in out["refusals"][0] and len(calls) == 1


    def test_the_landing_loop_names_its_mend() -> None:
        """109 R14, 147: the landing's loop runs `land-mend` for each role `land-verdicts` names."""
    E       AssertionError: {'change': '001-mended', 'round': 1, 'reviews': {'behaviour': {'verdict': 'PASS', 'changes': []}}, 'missing': [], ...}
    E       assert ('pass', [], []) == ('stop', [], [])
    E
    E         At index 0 diff: 'pass' != 'stop'
    E         Use -v to get more diff
    FAILED tests/test_land.py::test_a_landing_round_reasks_once_then_stops - Asse...
    1 failed, 7 passed, 125 deselected in 13.67s

### Call 3

Command:
    grep -n "^def _replies" -A12 tests/test_land.py
Exit: 0
Output:
    2978:def _replies(monkeypatch, reply: str, figures: dict | None = None) -> list[list[str]]:
    2979-    """A stand-in for `claude -p` that replies `reply`, reporting `figures`; the argv of each
    2980-    call, in order."""
    2981-    calls: list[list[str]] = []
    2982-
    2983-    def fake(argv: list[str], cwd: Path):
    2984-        calls.append(argv)
    2985-        return 0, [reply], None, figures, said_calls(reply)
    2986-
    2987-    monkeypatch.setattr(factory, "_claude", fake)
    2988-    return calls
    2989-
    2990-

### Call 4

Command:
    python3 - <<'EOF'
    p='tests/test_land.py'
    s=open(p).read()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:60]
        s=s.replace(old,new)
    rep('''def _replies(monkeypatch, reply: str, figures: dict | None = None) -> list[list[str]]:
        """A stand-in for `claude -p` that replies `reply`, reporting `figures`; the argv of each
        call, in order."""
        calls: list[list[str]] = []

        def fake(argv: list[str], cwd: Path):
            calls.append(argv)
            return 0, [reply], None, figures, said_calls(reply)
    ''','''def _replies(
        monkeypatch, reply: str, figures: dict | None = None, ran: str | None = None
    ) -> list[list[str]]:
        """A stand-in for `claude -p` that replies `reply`, reporting `figures`, its session's stream
        the calls `ran` says it ran (`reply`'s own when None, `said_calls()`); the argv of each call,
        in order."""
        calls: list[list[str]] = []

        def fake(argv: list[str], cwd: Path):
            calls.append(argv)
            return 0, [reply], None, figures, said_calls(reply if ran is None else ran)
    ''')
    rep('''    mended.write_text("behaviour 1\\nbehaviour 1 reask\\n", encoding="utf-8")
        calls = _replies(monkeypatch, NO_EXIT)''','''    mended.write_text("behaviour 1\\nbehaviour 1 reask\\n", encoding="utf-8")
        # The fresh session runs nothing its reply cites, so the reply is still unread after it (280).
        calls = _replies(monkeypatch, NO_EXIT, ran="")''')
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff format tests/test_land.py >/dev/null 2>&1; echo ok
Exit: 0
Output:
    ok
    [This command modified 1 file you've previously read: tests/test_land.py. Call Read before editing.]

### Call 5

Command:
    uv run --group dev pytest -q tests/test_land.py -k "reask or mend"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 125 deselected in 35.01s

### Call 6

Command:
    uv run --group dev ruff check tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!

### Call 7

Command:
    uv run --group dev ruff format --check tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

