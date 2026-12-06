# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5e61df48-a838-4c6f-9dd7-aa0be7d9e3c3
Task: rework

### Call 1

Command:
    cat .sdlc/work/265-autopilot-hands-back-held/reviews/round-1/verified.md | head -60; sed -n 640,800p plugins/factory/scripts/landing.py
Exit: 0
Output:
        out = []
        if cases.get("failed"):
            each = [f["case"] + (f" ({', '.join(f['graders'])})" if f["graders"] else "")
                    for f in cases["failed"]]  # fmt: skip
            where = f", trace in {cases['run']}" if cases.get("run") else ""
            out.append(f"skills' cases failed: {', '.join(each)}{where}")
        if cases.get("environment"):
            out.append(f"skills' cases hit the environment: {', '.join(cases['environment'])}")
        if cases.get("skipped"):
            out.append(f"skills' cases skipped: {cases['skipped']}")
        return out


    def land_question(
        batch: list[dict], base: str, moves: int | None = None, gated: bool = True
    ) -> str:
        """The batch's question, worded here so the skill never words its own: a clause for the checks
        (run as shown, and again as stacked), the person's steps (run or confirmed by the person),
        the cases, the base branch's build at the tip (a change
        whose `build` is true, `build_due()`), for failed or skipped cases approved as shown, for the

### Call 2

Command:
    grep -rn "SIGNAL_KINDS\|\"nits\", \"unread\"\|nits = \|unread = " --include=*.py --include=*.md --include=*.toml . | grep -v "^./.sdlc/work/[0-9]" | grep -v worktrees | head -20; grep -n "\"autopilot.md\"\|runs/autopilot" -r plugins scripts | head
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py
    plugins/factory/README.md:668:ticked `→ decided by autopilot:`, each in the change's `runs/autopilot.md` and the run's
    plugins/factory/scripts/autopilot.py:1362:    """A line in the change's `runs/autopilot.md`, committed with it: each call and hold."""
    plugins/factory/scripts/autopilot.py:1368:    path = folder / "runs" / "autopilot.md"
    plugins/factory/scripts/autopilot.py:1380:    """Each call in the state, the run's `escalations.md` and its change's `runs/autopilot.md`."""
    plugins/factory/scripts/autopilot.py:1848:        "autopilot:), never as yours, in each change's runs/autopilot.md and the run's "
    plugins/factory/skills/autopilot/SKILL.md:38:yours: the ledger's line says so, each call is in the change's `runs/autopilot.md` and the run's

### Call 3

Command:
    grep -rn "SIGNAL_KINDS" plugins scripts tests docs | head -20; grep -n "risk_weights\|RISK_WEIGHTS" -n plugins/factory/scripts/autopilot.py | head; sed -n 40,68p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    # The base branch's `[autopilot]` (R28), fixed in the state at `--begin`: off until a host turns
    # it on; at most `parallel` changes take a step at once; a batch waits up to `wait` minutes for a
    # change nearly ready; `debt` and `risk` are the budgets' limits. `guards` unset is the policy and
    # review docs, `[review] irreversible` and `[review] sensitive`.
    CONFIG = {"enabled": False, "parallel": 3, "wait": 30, "debt": 40, "risk": 30, "guards": None}


    # Review debt's weight for each kind of call autopilot makes (R24): `[autopilot.debt_weights]`.
    # Not `[autopilot.debt]`, which TOML can't hold beside the limit `[autopilot] debt`.
    DEBT_WEIGHTS = {"default": 1, "look": 2, "blocking": 3, "spec": 2, "intent": 1}


    # Change risk's weight for each signal kind (R26), every other kind 1, and the factors a landing
    # is multiplied by when its close pushed and when its train held more than one change:
    # `[autopilot.risk_weights]`. `impact` weighs 3 only for a major impact.
    RISK_WEIGHTS = {"sensitive": 3, "impact": 3, "escalated": 3, "resolved": 2, "fixed": 2,
                    "unreviewed": 2, "issue": 2}  # fmt: skip
    RISK_OTHER = 1

### Call 4

Command:
    sed -n 250,340p tests/test_autopilot.py; grep -n "signal\b\|kinds\|by=auto\|Signals\|signal kinds" plugins/factory/README.md | head -20
Exit: 0
Output:
        assert "008" not in begun and "009" in begun, begun
        assert got["landed"] == [plain]


    def test_change_risk_weighs_pushed_and_stacked() -> None:
        """R26: each landed change's kinds at their weights, each kind once, `impact` at 3 only for a
    43:  when no change in it carries a risk signal, the factory's rounds standing in for ship's review.
    115:  the last review round any other way is a signal, and the commit says so (`unreviewed=<n>`).
    117:  signal** (a sensitive or irreversible path, `impact: major`, an ESCALATE, an open or assumed
    121:  recorded as `Sdlc-Landed: by=auto` on the change's commit and never as your review. Otherwise
    197:  carrying a default or the landing's `issue` signal. The ledger protects against an agent's Edit
    290:  each before answering, and `leave one out` covers one you couldn't. A step is a signal, so the
    396:  landing (a signal of its own, so a batch holding one never passes itself) and at ship; one it
    574:auto = true                                # a batch with no risk signal lands without asking
    595:[autopilot.risk_weights]                   # each landed change's signal kinds; any other is 1
    597:impact = 3                                 # a major impact; any other impact signal is 1
    669:`escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`. `--by autopilot` is
    700:`closes:` line `/sdlc:intent` writes, so its landing carries the `issue` signal and the issue is
    721:(`[autopilot.debt_weights]`), and change risk sums each landed change's signal kinds' weights
    722:(`[autopilot.risk_weights]`, from `land-check`'s `signal_kinds`), times `pushed` and `stacked`.

### Call 5

Command:
    python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    old='''    assert [r["change"] for r in factory.ready(root)] == [name]
        assert not steps.ran("train", "--begin") and not out["landed"]
    '''
    new='''    assert [r["change"] for r in factory.ready(root)] == [name]
        assert not steps.ran("train", "--begin") and not out["landed"]
        # The landing sees the hold: a signal, so its WAIT never approves itself (`land.auto`).
        code, got, _ = _quiet(factory.landing.cmd_land_check, root, [])
        (entry,) = got["batch"]
        held = [s for k, s in zip(entry["signal_kinds"], entry["signals"], strict=True) if k == "held"]
        assert held and "touches guarded paths" in held[0], entry
        assert got["clear"] is False


    def test_a_held_escalate_is_handed_back_at_stage_test(tmp_path, capsys, monkeypatch) -> None:
        """265 D1: a held ESCALATE moves to `stage: test` too, as the supervisor's own run leaves one."""
        real = ap.finish

        def escalate(main, name, mine, tree, num):
            decision = tree / ".sdlc" / "work" / name / "decision.md"
            decision.write_text(READY_DECISION.replace("READY", "ESCALATE"), encoding="utf-8")
            return real(main, name, mine, tree, num)

        monkeypatch.setattr(ap, "finish", escalate)
        root, steps, out = _held_change(tmp_path, capsys, monkeypatch, list(HAPPY))
        name, mine, folder = _only(root)
        assert factory.read_decision(folder)[0] == "ESCALATE"
        assert mine["place"] == "held" and _stage_of(folder) == "test"
        assert not out["landed"]
    '''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k "handed_back" 2>&1 | grep -v VIRTUAL | tail -15
Exit: 0
Output:
            assert _stage_of(folder) == "test"
            assert [r["change"] for r in factory.ready(root)] == [name]
            assert not steps.ran("train", "--begin") and not out["landed"]
            # The landing sees the hold: a signal, so its WAIT never approves itself (`land.auto`).
            code, got, _ = _quiet(factory.landing.cmd_land_check, root, [])
            (entry,) = got["batch"]
            held = [s for k, s in zip(entry["signal_kinds"], entry["signals"], strict=True) if k == "held"]
    >       assert held and "touches guarded paths" in held[0], entry
    E       AssertionError: {'change': '001-keep-drafts', 'worktree': '<tmp>/pytest-of-jafaeldo...3/test_a_held_ready_change_is_ha0/main/.claude/worktrees/001-keep-drafts', 'decision': 'READY',
    E       assert ([])

    tests/test_autopilot.py:1414: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_autopilot.py::test_a_held_ready_change_is_handed_back_at_stage_test
    1 failed, 1 passed, 101 deselected in 2.53s

### Call 6

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/landing.py'
    s=open(p).read()
    old='''    "cases", "nits", "unread",
    )  # fmt: skip
    '''
    new='''    "cases", "nits", "held", "unread",
    )  # fmt: skip


    # A hold autopilot wrote in the change's `runs/autopilot.md` (`autopilot.hold()`, 265): `- <stamp>
    # held: <why>`. A held change is handed back at `stage: test` for the person, so its landing asks.
    AUTOPILOT_HELD_RE = re.compile(r"^- \\S+ held: (.+?)\\s*$", re.M)


    def autopilot_holds(folder: Path) -> list[str]:
        """Why autopilot held change `folder`, each hold its record holds, oldest first."""
        try:
            text = (folder / "runs" / "autopilot.md").read_text(encoding="utf-8", errors="replace")
        except OSError:
            return []
        return AUTOPILOT_HELD_RE.findall(text)
    '''
    assert old in s; s=s.replace(old,new)
    old='''        add(
                "nits",
                f"nits to file: {n}" + (f", {past} past the cap of {factory.NIT_CAP}" if past else ""),
            )
        return signals, excluded
    '''
    new='''        add(
                "nits",
                f"nits to file: {n}" + (f", {past} past the cap of {factory.NIT_CAP}" if past else ""),
            )
        add("held", *[f"autopilot held it: {why}" for why in autopilot_holds(folder)])
        return signals, excluded
    '''
    assert old in s; s=s.replace(old,new)
    old='''    a resolved conflict no reviewer has seen among it (`resolution_signals()`), and a red CI on'''
    new='''    a resolved conflict no reviewer has seen among it (`resolution_signals()`), each hold
        autopilot recorded on it (`autopilot_holds()`), and a red CI on'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -n "^import re\|^import" plugins/factory/scripts/landing.py | head -5; grep -n "_stamp()" -A3 plugins/factory/scripts/autopilot.py | sed -n 1,4p; grep -n "^def _stamp" -A3 plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    39:import hashlib
    40:import json
    41:import os
    42:import re
    43:import shlex
    1376:        f.write(f"- {_stamp()} {factory._placeholders(line, main)}\n")
    1377-
    1378-
    1379-def record_calls(main: Path, state: dict, calls: list[dict]) -> None:
    307:def _stamp(when: datetime | None = None) -> str:
    308-    return (when or _now()).strftime(TIME_FORMAT)
    309-
    310-

### Call 7

Command:
    grep -n "^TIME_FORMAT" plugins/factory/scripts/*.py; python3 - <<'EOF'
    p='tests/test_autopilot.py'
    s=open(p).read()
    old='''    (folder / "build").mkdir()
        (folder / "build" / "land-1.ask.md").write_text("Rename it.\\n", encoding="utf-8")
        pre = {"risk"'''
    new='''    (folder / "build").mkdir()
        (folder / "build" / "land-1.ask.md").write_text("Rename it.\\n", encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "autopilot.md").write_text(
            "# Autopilot\\n\\n- 20261204T0740Z held: touches guarded paths: src/a.py\\n", "utf-8"
        )
        pre = {"risk"'''
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q -n auto tests/test_autopilot.py 2>&1 | grep -v VIRTUAL | tail -5
Exit: 0
Output:
    plugins/factory/scripts/autopilot.py:137:TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
    bringing up nodes...

    ........................................................................ [ 69%]
    ...............................                                          [100%]
    103 passed in 21.79s

### Call 8

Command:
    sed -i '' 's/- 20261204T0740Z held:/- 2026-12-04T07:40:31Z held:/' tests/test_autopilot.py && sed -n 112,124p plugins/factory/README.md
Exit: 0
Output:
      nothing, answers `FIX: ALREADY MADE` with its evidence, and the train goes on to the gate and
      that review all the same. Your words for it go into the change's
      `decisions.md` as a ticked `(person, fix)` line, never on a command line. A path changed after
      the last review round any other way is a signal, and the commit says so (`unreviewed=<n>`).
      One approval covers the batch, and it **passes itself when no change in it carries a risk
      signal** (a sensitive or irreversible path, `impact: major`, an ESCALATE, an open or assumed
      decision, a default the approver settled, an issue someone filed, a resolved conflict no reviewer
      has seen, a path no review read, a fix made while landing, acceptance checks, skills' cases in
      scope (and any that failed, hit the sandbox or were skipped), undone notes, nits to file),
      recorded as `Sdlc-Landed: by=auto` on the change's commit and never as your review. Otherwise
      its one question shows what your yes approves, for each change: each acceptance check's name
      and command, run then through `factory.py accept` behind the harness's own prompt (a failure
      stops that change and those after it, and a rebased change runs its acceptance checks again, by the loop
    [This command modified 1 file you've previously read: tests/test_autopilot.py. Call Read before editing.]

### Call 9

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    old="scope (and any that failed, hit the sandbox or were skipped), undone notes, nits to file),"
    new="scope (and any that failed, hit the sandbox or were skipped), undone notes, nits to file, a\n  hold autopilot recorded in its `runs/autopilot.md`),"
    assert old in s; s=s.replace(old,new)
    old="back at `stage: test`, as the supervisor's own run leaves one, so `/sdlc-factory:land` takes it\nfor your landing; a move the hold couldn't make is retried as the run ends."
    new="back at `stage: test`, as the supervisor's own run leaves one, so `/sdlc-factory:land` takes it\nfor your landing, its hold a signal there, so the landing always asks; a move the hold couldn't\nmake is retried as the run ends."
    assert old in s; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    git diff --stat
Exit: 0
Output:
     plugins/factory/README.md            |  8 +++-
     plugins/factory/scripts/autopilot.py | 29 +++++++++++-
     plugins/factory/scripts/landing.py   | 20 +++++++-
     tests/test_autopilot.py              | 90 ++++++++++++++++++++++++++++++++++++
     4 files changed, 141 insertions(+), 6 deletions(-)

### Call 10

Command:
    python3 - <<'EOF'
    p='.sdlc/work/265-autopilot-hands-back-held/plan.md'
    s=open(p).read()
    s=s.replace('''- `tests/test_autopilot.py`: three tests''','''- `plugins/factory/scripts/landing.py` (round 1's review): `land_signals()` adds a `held` signal
      kind (`SIGNAL_KINDS`) for each `held:` line autopilot's `hold()` wrote in the change's
      `runs/autopilot.md` (`autopilot_holds()`), so a handed-back change never reads `clear` and its
      landing's WAIT always asks.
    - `tests/test_autopilot.py`: four tests''')
    s=s.replace('''2. The end-of-run pass''','''2. The landing's signal: `land-check` gives the handed-back change a `held` signal, `clear`
       false.
    3. The end-of-run pass''')
    s=s.replace('''- `test_a_held_change_whose_run_is_not_done_stays_at_build`''','''- `test_a_held_escalate_is_handed_back_at_stage_test`: D1, a held ESCALATE moves too.
    - `test_every_signal_has_a_kind` (extended): the `held` kind is reached.
    - `test_a_held_change_whose_run_is_not_done_stays_at_build`''')
    s=s.replace("Outcome 1 and 3; still held, never\n  landed (Outcome 2).","Outcome 1 and 3; still held, never\n  landed (Outcome 2); `land-check` gives it a `held` signal and `clear` false.")
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check plugins/factory/scripts/autopilot.py plugins/factory/scripts/landing.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py plugins/factory/scripts/landing.py tests/test_autopilot.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (101 > 100)
        --> tests/test_autopilot.py:1423:101
         |
    1422 | def test_a_held_escalate_is_handed_back_at_stage_test(tmp_path, capsys, monkeypatch) -> None:
    1423 |     """265 D1: a held ESCALATE moves to `stage: test` too, as the supervisor's own run leaves one."""
         |                                                                                                     ^
    1424 |     real = ap.finish
         |

    Found 1 error.

### Call 11

Command:
    uv run --group dev pytest -q -n auto tests/test_autopilot.py tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_factory_land.py
Exit: 5
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...


    no tests ran in 0.56s

### Call 12

Command:
    sed -i '' 's/"""265 D1: a held ESCALATE moves to `stage: test` too, as the supervisor.s own run leaves one."""/"""265 D1: a held ESCALATE moves to `stage: test` too, as the supervisor'"'"'s run leaves one."""/' tests/test_autopilot.py && ls tests | grep -i land
Exit: 0
Output:
    test_land.py
    test_register_lands.py
    [This command modified 1 file you've previously read: tests/test_autopilot.py. Call Read before editing.]

### Call 13

Command:
    uv run --group dev ruff check plugins/factory/scripts/autopilot.py plugins/factory/scripts/landing.py tests/test_autopilot.py && uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py plugins/factory/scripts/landing.py tests/test_autopilot.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    3 files already formatted

### Call 14

Command:
    uv run --group dev pytest -q -n auto tests/test_autopilot.py tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 24%]
    ........................................................................ [ 48%]
    ........................................................................ [ 72%]
    ........................................................................ [ 96%]
    ...........                                                              [100%]
    299 passed in 35.72s

