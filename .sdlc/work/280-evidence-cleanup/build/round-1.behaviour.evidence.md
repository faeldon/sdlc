# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: acce2225-e42e-4ed8-9415-345dab098244
Task: review

### Call 1

Command:
    cd .sdlc/work/280-evidence-cleanup && ls . build; cat intent.md; cat build/round-1.gate.md | head -30; cat checks.md 2>/dev/null
Exit: 1
Output:
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight

### Call 2

Command:
    git diff --stat $(git merge-base HEAD origin/main 2>/dev/null || git merge-base HEAD main) HEAD | tail -20; grep -n "read_evidence\|is_read\|def evidence_problems\|unrecorded" plugins/factory/scripts/*.py scripts/*.py | head -40
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2060:            _note_unrecorded(root, folder, target, None)
    plugins/factory/scripts/factory.py:2062:    _note_unrecorded(root, folder, target, problem)
    plugins/factory/scripts/factory.py:2066:def _note_unrecorded(root: Path, folder: Path, target: Path, why: str | None) -> None:
    plugins/factory/scripts/factory.py:2085:def unrecorded(folder: Path, reply: Path) -> str | None:
    plugins/factory/scripts/factory.py:2135:def read_evidence_record(text: str) -> list[dict]:
    plugins/factory/scripts/factory.py:2406:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    plugins/factory/scripts/factory.py:2418:    failed (`unrecorded()`), the reply is one problem naming the record, its own lines never read
    plugins/factory/scripts/factory.py:2424:    if (why := unrecorded(folder, reply)) is not None:
    plugins/factory/scripts/factory.py:2431:    calls = read_evidence_record(record.read_text(encoding="utf-8"))
    scripts/retro.py:1516:    `model=`, and counts as unrecorded for the rest."""
    scripts/retro.py:1534:        "recorded": recorded, "unrecorded": len(changes) - recorded,
    scripts/retro.py:1878:    left = (agents or {}).get("unrecorded") or 0
    scripts/retro.py:2034:        total = side["recorded"] + side["unrecorded"]
    scripts/retro.py:2035:        return f"{side['unrecorded']} of {total} changes {where} recorded none"
    scripts/retro.py:3828:def _unrecorded(m: dict | None) -> str | None:
    scripts/retro.py:3859:        why = _unrecorded(m)
    scripts/retro.py:3892:    closed before they were counted: `unrecorded`, in no group. `changes` holds each change's
    scripts/retro.py:3896:    unrecorded = 0
    scripts/retro.py:3902:                unrecorded += 1
    scripts/retro.py:3928:        "unrecorded": unrecorded,

### Call 3

Command:
    cat .sdlc/work/280-evidence-cleanup/build/round-1.md | head -60
Exit: 0
Output:
    Removing the fallback broke about 45 other tests that filed replies by hand. To fix them:
    - I added `said_calls()` and `_recorded()` to `tests/factory_helpers.py`. They write a vouched record from the commands a reply says it ran.
    - That record is now written by `_build_report()`, `_review()`, `drive_train()` and the hand-filed replies in `test_land.py` and `test_train.py`. The in-process `_claude` stand-ins now return their calls as a stream.
    - `test_records_ledger.py` now counts only the gate's ledger rows.
    - I deleted the tests for the old rules themselves: `test_evidence_headings.py` (deleted with `git rm`, so that deletion is staged), the read-allowlist cases in `test_factory_depth.py`, test_land's 119 and `NO_EXIT` read cases, and test_fac

    **`plan.md`** was written first. I then updated it to list the test-helper changes and the final test names, and corrected the secret-name list (it wrongly included `auth`).

    **`notes.md`** has two items left open:
    - `runs/unrecorded` isn't vouched for. A later agent session could delete a line about an earlier run's failed write. A missing first record is a stop either way.
    - `EXIT_RE` could be retired once nothing asks for an echoed exit.

    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_depth.py tests/test_records_ledger.py tests/test_feature_map.py
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    $ ! git grep -nE "read_evidence\(|is_read\(|_simple_read" -- plugins scripts docs AGENTS.md README.md

### Call 4

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py tests/test_records_ledger.py tests/test_feature_map.py 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .................................................                        [100%]
    49 passed in 13.21s

### Call 5

Command:
    git grep -nE "read_evidence\(|is_read\(|_simple_read" -- plugins scripts docs AGENTS.md README.md; echo rc=$?
Exit: 0
Output:
    rc=1

### Call 6

Command:
    cat .sdlc/work/280-evidence-cleanup/build/round-1.gate.md | sed -n 1,12p
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: c9c4dd80561aa9be
    Exit: 0
    Seconds: 280.6
    Waited: 176.4
    Tree: unchanged

