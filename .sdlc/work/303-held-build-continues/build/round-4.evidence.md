# Evidence: build/round-4.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 219ec282-6a41-4760-865b-de7eb89e4d47
Task: rework

### Call 1

Command:
    grep -n "Seven, each\|Never a stash\|outside the seven above" AGENTS.md; grep -rn "Seven\|seven above\|Eight" tests/*.py | head
Exit: 0
Output:
    116:**Writes before a WAIT.** Seven, each a named exception to confirm-before-writing: ship's `base` and
    130:changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). Never a stash (the stack is shared
    257:`review_rounds_of()`), are the three writes made with no WAIT outside the seven above, since each is

### Call 2

Command:
    python3 - <<'EOF'
    p='AGENTS.md'
    s=open(p).read()
    for old,new in [
     ("**Writes before a WAIT.** Seven, each","**Writes before a WAIT.** Eight, each"),
     ("changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). Never a stash",
      "changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). And the factory's `start --for build`\non an approving hold that doesn't start, which adds `RELEASED:` to the change's `runs/held.md`,\nvouched, before the build question: it only takes the earlier yes away, and never under autopilot\n(`cmd_start()`, `spend_hold()`). Never a stash"),
     ("outside the seven above","outside the eight above")]:
        assert s.count(old)==1, old; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    sed -n 126,136p AGENTS.md
Exit: 0
Output:
    `/sdlc-factory:build <register id> …`, which drafts a seed group's intent, a Tier 2's spec (the
    spec-writer's run) and the hashes of what its question shows in `.sdlc/reports/seeds/<lead>/`,
    which ignores itself, and makes no branch, worktree, issue, commit or number and runs no host
    command until `open-seed` runs after the yes, refusing a draft, group or setup command that
    changed since it was shown (`cmd_seed()`, `cmd_open_seed()`). And the factory's `start --for build`
    on an approving hold that doesn't start, which adds `RELEASED:` to the change's `runs/held.md`,
    vouched, before the build question: it only takes the earlier yes away, and never under autopilot
    (`cmd_start()`, `spend_hold()`). Never a stash (the stack is shared
    across worktrees), and never a merge of `main` into the branch, which close would put on `main`'s
    first-parent line, where `closed_changes()` walks. `cmd_base()`, `cmd_resolve()`.

### Call 3

Command:
    grep -n "SEEN\|seen" tests/test_factory.py | sed -n 1,30p
Exit: 0
Output:
    1198:    train absorbs (289): `SEEN:` records it, and once 288 closes the hold starts though 289 is
    1211:    assert "SEEN: 289\n" in (folder / "runs" / "held.md").read_text(encoding="utf-8")

### Call 4

Command:
    sed -n 1192,1222p tests/test_factory.py
Exit: 0
Output:
        heat = EVIDENCE.replace("return 1", "return 2")
        _write(_open(root, "289-open-two") / "src" / "evidence.py", heat)
        tree = _open(root, "008-reopen-drafts", "design", 2,
                     problem=SAME + " Heat files: `src/evidence.py`.")  # fmt: skip
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        hold = _waits(capsys, tree)["hold"]
        assert hold["on"] == ["288"] and hold["first"] is True, hold
        code, out = _run(capsys, factory.cmd_hold, tree, "008", "288", "build", hold["run"])
        assert code == 0, out
        assert "SEEN: 289\n" in (folder / "runs" / "held.md").read_text(encoding="utf-8")
        assert factory.vouched(tree, folder, folder / "runs" / "held.md")
        _close(root, "288-open-one")
        out = _waits(capsys, tree)
        assert out["hold"] and out["hold"]["on"] == ["289"], "289 still overlaps, offered typed"
        assert out["released"]["starts"] is True, out["released"]

        _write(_open(root, "290-open-three") / "src" / "evidence.py", heat)
        out = _waits(capsys, tree)
        assert out["released"]["starts"] is False, out["released"]
        assert "a new wait the yes didn't weigh: 290-open-three" in " | ".join(out["released"]["why"])

### Call 5

Command:
    python3 - <<'EOF'
    p='tests/test_factory.py'
    s=open(p).read()
    anchor='''def test_a_mixed_wait_releases_once_the_holding_change_closes(tmp_path, capsys) -> None:'''
    new='''def test_seen_names_only_what_the_train_absorbs(tmp_path, capsys) -> None:
        """303 round 3: a same-code change opened while the question was open is never recorded as
        seen, since the question couldn't name it as the train's to absorb: `SEEN:` keeps only the
        waits whose `hold` is false, and the newcomer still blocks the release."""
        root = _code_host(tmp_path)
        _write(_open(root, "288-open-one") / "src" / "run_state.py", EDIT_NAMED["src/run_state.py"])
        heat = EVIDENCE.replace("return 1", "return 2")
        _write(_open(root, "289-open-two") / "src" / "evidence.py", heat)
        tree = _open(root, "008-reopen-drafts", "design", 2,
                     problem=SAME + " Heat files: `src/evidence.py`.")  # fmt: skip
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        hold = _waits(capsys, tree)["hold"]
        _write(_open(root, "291-open-four") / "src" / "run_state.py", EDIT_NAMED["src/run_state.py"])
        code, out = _run(capsys, factory.cmd_hold, tree, "008", "288", "build", hold["run"])
        assert code == 0, out
        record = (folder / "runs" / "held.md").read_text(encoding="utf-8")
        assert "SEEN: 289\\n" in record, record
        _close(root, "288-open-one")
        state = _waits(capsys, tree)["released"]
        assert state["starts"] is False, state
        assert "a new wait the yes didn't weigh: 291-open-four" in " | ".join(state["why"]), state


    '''
    assert s.count(anchor)==1; s=s.replace(anchor,new+anchor)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory.py::test_seen_names_only_what_the_train_absorbs
Exit: 1
Output:
                         problem=SAME + " Heat files: `src/evidence.py`.")  # fmt: skip
            folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
            hold = _waits(capsys, tree)["hold"]
            _write(_open(root, "291-open-four") / "src" / "run_state.py", EDIT_NAMED["src/run_state.py"])
            code, out = _run(capsys, factory.cmd_hold, tree, "008", "288", "build", hold["run"])
            assert code == 0, out
            record = (folder / "runs" / "held.md").read_text(encoding="utf-8")
    >       assert "SEEN: 289\n" in record, record
    E       AssertionError: HELD: 288
    E         SINCE: 2026-12-07T21:54:26Z
    E         APPROVES: build
    E         RUN: fae1fc8d1bab6cbdce35b89d881789e1ab2896ca16ec8d475dfb93fac4f48c5f
    E         SEEN: 289, 291
    E
    E       assert 'SEEN: 289\n' in 'HELD: 288\nSINCE: 2026-12-07T21:54:26Z\nAPPROVES: build\nRUN: fae1fc8d1bab6cbdce35b89d881789e1ab2896ca16ec8d475dfb93fac4f48c5f\nSEEN: 289, 291\n'

    tests/test_factory.py:1212: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory.py::test_seen_names_only_what_the_train_absorbs - A...
    1 failed in 6.57s

### Call 6

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    old='''        # The overlaps the yes saw beside what it holds on, which the train absorbs (302 R9).
            shown, _ = waits_on(root, base, depends_ids(text), folder.name, change_texts(folder))
            seen = [DIR_RE.match(w["change"]).group(1) for w in shown
                    if not any(names_change(w["change"], i) for i in ids)]  # fmt: skip'''
    new='''        # The overlaps the yes saw beside what it holds on, which the train absorbs (302 R9):
            # only a wait whose `hold` is false, so a same-code change opened while the question
            # was open, which it couldn't name as the train's, is never read as seen.
            shown, _ = waits_on(root, base, depends_ids(text), folder.name, change_texts(folder))
            seen = [DIR_RE.match(w["change"]).group(1) for w in shown
                    if not w["hold"] and not any(names_change(w["change"], i) for i in ids)]  # fmt: skip'''
    assert s.count(old)==1; s=s.replace(old,new)
    s=s.replace('''`RUN:`, `run`, which must be `run_digest()` of the run as it stands, and `SEEN:`,
        the other open changes it overlaps (`waits_on()`) that the question named as the train's to
        absorb,''','''`RUN:`, `run`, which must be `run_digest()` of the run as it stands, and `SEEN:`,
        the other open changes it overlaps (`waits_on()`, each wait's `hold` false) that the question
        named as the train's to absorb,''')
    open(p,'w').write(s)
    EOF
    grep -n "each wait's .hold. false" plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_factory.py::test_seen_names_only_what_the_train_absorbs tests/test_factory.py::test_a_mixed_wait_releases_once_the_holding_change_closes
Exit: 0
Output:
    5673:    the other open changes it overlaps (`waits_on()`, each wait's `hold` false) that the question
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 15.13s

### Call 7

Command:
    python3 - <<'EOF'
    p='.sdlc/work/303-held-build-continues/plan.md'
    s=open(p).read()
    old="record names the overlaps the yes was told the train absorbs on a vouched `SEEN:` line, which\n  `hold` reads from `waits_on()`,"
    new="record names the overlaps the yes was told the train absorbs on a vouched `SEEN:` line, which\n  `hold` reads from `waits_on()`, only the waits whose `hold` is false (round 3),"
    assert s.count(old)==1; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    grep -rln "AGENTS.md" tests/ | head
Exit: 0
Output:
    tests/test_factory_docs.py
    tests/test_preflight.py
    tests/test_readiness.py
    tests/test_archive.py
    tests/test_skills.py
    tests/test_modules.py
    tests/test_factory_seed.py
    tests/test_setup_lifecycle.py
    tests/test_sdlc.py
    tests/test_config_resolution.py

### Call 8

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory_docs.py tests/test_skills.py tests/test_modules.py tests/test_nothing_local.py tests/test_feature_map.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 21%]
    ........................................................................ [ 32%]
    ........................................................................ [ 43%]
    ........................................................................ [ 54%]
    ........................................................................ [ 65%]
    ........................................................................ [ 76%]
    ........................................................................ [ 86%]
    ........................................................................ [ 97%]
    ...............                                                          [100%]
    663 passed in 21.66s

### Call 9

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory.py -k "hold or released or release or run_fields or stop_that_asks or held or seen or mixed"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ................................................                         [100%]
    48 passed in 22.61s

### Call 10

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    5672 |     starts) and `RUN:`, `run`, which must be `run_digest()` of the run as it stands, and `SEEN:`,
    5673 |     the other open changes it overlaps (`waits_on()`, each wait's `hold` false) that the question
    5674 |     named as the train's to absorb, and the records ledger vouches for it before it is written (`_vouch()`). Refused,
         |                                                                                                     ^^^^^^^^^^^^^^^^^
    5675 |     writing nothing, for a `run` that isn't, `approves` without `run` or `run` without
    5676 |     `approves`, and an approval off its stage. `release` (R6) spends an approving hold whose
         |

    E501 Line too long (101 > 100)
        --> plugins/factory/scripts/factory.py:5755:101
         |
    5753 |         shown, _ = waits_on(root, base, depends_ids(text), folder.name, change_texts(folder))
    5754 |         seen = [DIR_RE.match(w["change"]).group(1) for w in shown
    5755 |                 if not w["hold"] and not any(names_change(w["change"], i) for i in ids)]  # fmt: skip
         |                                                                                                     ^
    5756 |     now = held_record(folder)
    5757 |     want = (ids, approves, run, seen, None)
         |

    Found 2 errors.

### Call 11

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    for old,new in [
     ('''    named as the train's to absorb, and the records ledger vouches for it before it is written (`_vouch()`). Refused,
        writing nothing,''','''    named as the train's to absorb, and the records ledger vouches for it before it is written
        (`_vouch()`). Refused, writing nothing,'''),
     ('''        seen = [DIR_RE.match(w["change"]).group(1) for w in shown
                    if not w["hold"] and not any(names_change(w["change"], i) for i in ids)]  # fmt: skip''',
      '''        seen = [DIR_RE.match(w["change"]).group(1) for w in shown if not w["hold"]
                    and not any(names_change(w["change"], i) for i in ids)]  # fmt: skip''')]:
        assert s.count(old)==1, old; s=s.replace(old,new)
    open(p,'w').write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (109 > 100)
        --> plugins/factory/scripts/factory.py:5675:101
         |
    5673 |     the other open changes it overlaps (`waits_on()`, each wait's `hold` false) that the question
    5674 |     named as the train's to absorb, and the records ledger vouches for it before it is written
    5675 |     (`_vouch()`). Refused, writing nothing, for a `run` that isn't, `approves` without `run` or `run` without
         |                                                                                                     ^^^^^^^^^
    5676 |     `approves`, and an approval off its stage. `release` (R6) spends an approving hold whose
    5677 |     `release_state()` says it starts, adding `RELEASED:`, vouched, and refuses otherwise, naming
         |

    Found 1 error.

### Call 12

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (106 > 100)
        --> plugins/factory/scripts/factory.py:5676:101
         |
    5674 |     named as the train's to absorb, and the records ledger vouches for it before it is written
    5675 |     (`_vouch()`). Refused, writing nothing, for a `run` that isn't, `approves` without `run` or
    5676 |     `run` without `approves`, and an approval off its stage. `release` (R6) spends an approving hold whose
         |                                                                                                     ^^^^^^
    5677 |     `release_state()` says it starts, adding `RELEASED:`, vouched, and refuses otherwise, naming
    5678 |     why; `wait` (R7) waits it out (`hold_wait()`). Every form is refused under autopilot (R12)."""
         |

    Found 1 error.

### Call 13

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory.py -k "hold or released or release or run_fields or stop_that_asks or held or seen or mixed"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ................................................                         [100%]
    48 passed in 22.33s

### Call 14

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    E501 Line too long (116 > 100)
        --> plugins/factory/scripts/factory.py:5678:101
         |
    5676 |     `run` without `approves`, and an approval off its stage. `release` (R6) spends an approving
    5677 |     hold whose `release_state()` says it starts, adding `RELEASED:`, vouched, and refuses
    5678 |     otherwise, naming why; `wait` (R7) waits it out (`hold_wait()`). Every form is refused under autopilot (R12)."""
         |                                                                                                     ^^^^^^^^^^^^^^^^
    5679 |     if autopilot_running(root):
    5680 |         return emit({"refusals": ["a hold is the person's answer: never under autopilot"]}, 1)
         |

    Found 1 error.

### Call 15

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    423 files already formatted

### Call 16

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory.py -k "hold or released or release or run_fields or stop_that_asks or held or seen or mixed"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ................................................                         [100%]
    48 passed in 18.80s

## Run 2

Session: 219ec282-6a41-4760-865b-de7eb89e4d47
Task: mend

### Call 1

Command:
    uv run --group dev pytest -q tests/test_factory.py::test_seen_names_only_what_the_train_absorbs tests/test_factory.py::test_a_mixed_wait_releases_once_the_holding_change_closes
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..                                                                       [100%]
    2 passed in 4.50s

### Call 2

Command:
    uv run --group dev pytest -q -n 6 tests/test_factory_docs.py tests/test_skills.py tests/test_modules.py tests/test_nothing_local.py tests/test_feature_map.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 21%]
    ........................................................................ [ 32%]
    ........................................................................ [ 43%]
    ........................................................................ [ 54%]
    ........................................................................ [ 65%]
    ........................................................................ [ 76%]
    ........................................................................ [ 86%]
    ........................................................................ [ 97%]
    ...............                                                          [100%]
    663 passed in 6.89s

