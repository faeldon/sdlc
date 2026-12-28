# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 053881a5-c597-4af9-b34b-1f581a370fbc
Task: build

### Call 1

Command:
    ls .sdlc/work/645-bisect-names-remote-failures && cat .sdlc/work/645-bisect-names-remote-failures/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
      static set exists yet (2026-12-28-7 adds one), and a test that fails only on the runner (576's
      shard-coverage test) would pass locally and wrongly clear a prefix. Recommended: leave it out of
      this change; take it up with 2026-12-28-7's static set.

    ## Approach

    In `named()`, after reading the tail, look for the remote gate's failures block: the line `The
    remote gate's failures:` (shared with `remote_gate.summary()` as one constant, or matched as its
    literal text), then lines up to `Remote gate red (` or the tail's end. When the block is there,
    read its `FAILED <id>` lines with `FAILED_RE` (cut at ` - `), deduplicated in order; refuse when
    it holds an `ERROR`/`ERROR:` line, a ruff finding (`path:line:col: CODE`), a `Would reformat:` line
    or a `... and <k> more` line, or no `FAILED` line, each with its own reason; otherwise return the
    ids with a reason naming the remote's block. With no block, the reading is today's. Tests in
    `tests/test_failed_gate.py`: a tail shaped as 599's land-1 attempt 1 (shard lines, one shard's
    `1 failed` summary, then the block of 20 ids and the `Remote gate red` line) names the 20; the cut,
    `ERROR` and ruff variants name none; the existing local cases still pass.
    ?? .sdlc/work/645-bisect-names-remote-failures/
    26fa50de File 2026-12-28-6, 2026-12-28-7
    67d8b7ca Close 642-evidence-informs-never-stops
    5104ffdf The evidence check informs the reviewers and never stops a build

### Call 2

Command:
    cat tests/failed_gate.py && grep -n "failures\|def summary\|Remote gate red\|SUMMARY_MAX\|and .* more" tests/remote_gate.py | head -40 && wc -l tests/test_failed_gate.py
Exit: 0
Output:
    def main() -> int:
        """One line on stderr saying which runs and why; 0 to run pytest on the ids alone, else 1."""
        ids, why = named(os.environ.get(GATE_ENV), os.environ.get(ATTEMPT_ENV))
        if ids is None:
            print(f"check.sh --failed: running the whole check: {why}", file=sys.stderr)
            return 1
        print(f"check.sh --failed: running pytest alone, on {why}", file=sys.stderr)
        return 0


    if __name__ == "__main__":
        sys.exit(main())
    116:SUMMARY_MAX = 60
    505:def summary(lines: list[str]) -> list[str]:
    506:    """At most `SUMMARY_MAX` lines naming what failed: pytest's `FAILED` and `ERROR` lines, ruff's
    509:    if len(found) > SUMMARY_MAX - 1:
    510:        found = [*found[: SUMMARY_MAX - 2], f"... and {len(found) - (SUMMARY_MAX - 2)} more"]
    511:    return ["The remote gate's failures:", *found]
    1138:        self.say(f"Remote gate red ({why}): run {self.run_id}")
         124 tests/test_failed_gate.py

### Call 3

Command:
    sed -n 480,515p tests/remote_gate.py && sed -n 1110,1145p tests/remote_gate.py && cat tests/test_failed_gate.py && ls .sdlc/work/645-bisect-names-remote-failures/runs
Exit: 0
Output:
        path = {"record": str(_record(tmp_path, TAIL)), "missing": str(tmp_path / "gone.md")}
        ids, why = failed_gate.named(path.get(where, where), attempt)
        assert ids is None and said in why, why


    def test_run_as_a_script_it_says_which_and_exits_by_it(tmp_path, monkeypatch, capsys) -> None:
        """`main()`: one line on stderr saying which ran and why; exit 0 to run the ids alone, else
        1."""
        monkeypatch.setenv("SDLC_RED_GATE", str(_record(tmp_path, TAIL)))
        monkeypatch.setenv("SDLC_RED_ATTEMPT", "1")
        assert failed_gate.main() == 0
        err = capsys.readouterr().err
        assert err.count("\n") == 1 and "pytest alone" in err and "2 test ids" in err, err
        monkeypatch.delenv("SDLC_RED_GATE")
        assert failed_gate.main() == 1
        err = capsys.readouterr().err
        assert err.count("\n") == 1 and "the whole check" in err and "SDLC_RED_GATE" in err, err
    builder.sessions
    machine-use.jsonl
    session-start.jsonl

### Call 4

Command:
    grep -n "SUMMARY_LINE\s*=" -A4 tests/remote_gate.py; grep -n "failed_gate\|import" tests/remote_gate.py | head -20; git log --all --oneline -- '.sdlc/work/599-*/build/land-1.gate.md' | head -3
Exit: 0
Stages: 0 0
Output:
    77:from __future__ import annotations
    79:import datetime as dt
    80:import json
    81:import math
    82:import os
    83:import re
    84:import secrets
    85:import shutil
    86:import signal
    87:import subprocess
    88:import sys
    89:import tempfile
    90:import time
    91:import tomllib
    92:from collections.abc import Callable
    93:from pathlib import Path
    94:from xml.etree import ElementTree
    96:import failed_gate
    76866bd7 Close 599-hold-waits-through-a-landing
    fb7d12e0 A hold keeps waiting while the change it waits on is being landed

### Call 5

Command:
    git show fb7d12e0^:.sdlc/work/599-hold-waits-through-a-landing/build/land-1.gate.md 2>/dev/null | head -120 || git show 76866bd7^ --stat | grep land-1
Exit: 0
Stages: 128 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    git show 76866bd7^1 --name-only --format= | grep -i 599 | head; git ls-tree -r --name-only 76866bd7^2 2>/dev/null | grep 599.*land | head
Exit: 0
Stages: 128 1 0
Output:
    .sdlc/work/599-hold-waits-through-a-landing/build/land-1.gate.md
    .sdlc/work/599-hold-waits-through-a-landing/build/land-2.gate.md
    .sdlc/work/599-hold-waits-through-a-landing/build/land-3.gate.md
    .sdlc/work/599-hold-waits-through-a-landing/build/land-4.behaviour.evidence.md
    .sdlc/work/599-hold-waits-through-a-landing/build/land-4.gate.md
    .sdlc/work/599-hold-waits-through-a-landing/build/round-1.behaviour.evidence.md
    .sdlc/work/599-hold-waits-through-a-landing/build/round-1.evidence.md
    .sdlc/work/599-hold-waits-through-a-landing/build/round-1.files
    .sdlc/work/599-hold-waits-through-a-landing/build/round-1.gate.md
    .sdlc/work/599-hold-waits-through-a-landing/build/round-1.md
    (eval):1: no matches found: 599.*land

### Call 7

Command:
    git ls-tree -r --name-only 76866bd7^1 | grep '599-hold' | head -30
Exit: 0
Stages: 0 0 0
Output:
    .sdlc/work/599-hold-waits-through-a-landing/build/round-1.panel.md
    .sdlc/work/599-hold-waits-through-a-landing/decision.md
    .sdlc/work/599-hold-waits-through-a-landing/findings.md
    .sdlc/work/599-hold-waits-through-a-landing/intent.md
    .sdlc/work/599-hold-waits-through-a-landing/plan.md
    .sdlc/work/599-hold-waits-through-a-landing/reviews/land-4/behaviour.md
    .sdlc/work/599-hold-waits-through-a-landing/reviews/round-1/behaviour.md
    .sdlc/work/599-hold-waits-through-a-landing/reviews/round-1/code.md
    .sdlc/work/599-hold-waits-through-a-landing/reviews/round-1/docs.md
    .sdlc/work/599-hold-waits-through-a-landing/runs/approver.sessions
    .sdlc/work/599-hold-waits-through-a-landing/runs/builder.sessions
    .sdlc/work/599-hold-waits-through-a-landing/runs/costs.jsonl
    .sdlc/work/599-hold-waits-through-a-landing/runs/land-step.md
    .sdlc/work/599-hold-waits-through-a-landing/runs/land-times.jsonl
    .sdlc/work/599-hold-waits-through-a-landing/runs/land-train.md
    .sdlc/work/599-hold-waits-through-a-landing/runs/machine-use.jsonl
    .sdlc/work/599-hold-waits-through-a-landing/runs/machine-waits.jsonl
    .sdlc/work/599-hold-waits-through-a-landing/runs/owed.md
    .sdlc/work/599-hold-waits-through-a-landing/runs/ready-waits.jsonl
    .sdlc/work/599-hold-waits-through-a-landing/runs/reviewer-behaviour.sessions

### Call 8

Command:
    git show 76866bd7^1:.sdlc/work/599-hold-waits-through-a-landing/build/land-1.gate.md | sed -n '1,/## Attempt 2/p' | cut -c1-160
Exit: 0
Stages: 0 0 0
Output:
        FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets - AssertionError: sdlc-factory:land's SKILL.md is 33019 bytes,
        FAILED tests/test_train.py::test_a_term_in_a_pushed_file_is_a_red_landing_gate[term] - AssertionError: [{'under_way': True, 'next': 'eject', 'change': '001-
        FAILED tests/test_register_github.py::test_triage_on_issues - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_an_idea_filed_from_an_issue_is_held_on_it - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_an_adoption_stopped_part_way_finishes_once - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_an_adopted_issue_is_read_as_its_seed - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_a_change_takes_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_a_dropped_change_gives_the_filed_issue_back - TypeError: _Run.once() takes 3 positional arguments but 4 were give
        FAILED tests/test_register_github.py::test_preflight_names_a_filed_own_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[mark-removed] - TypeError: _Run.once() takes 3 positional argumen
        FAILED tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body[seed-marker-planted] - TypeError: _Run.once() takes 3 positional
        FAILED tests/test_register_github.py::test_a_planted_seed_marker_still_gets_the_filed_mark - TypeError: _Run.once() takes 3 positional arguments but 4 were
        FAILED tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal - TypeError: _Run.once() takes 3 positional arguments but
        FAILED tests/test_register_github.py::test_an_own_issue_closed_before_start_keeps_its_signal - TypeError: _Run.once() takes 3 positional arguments but 4 wer
        FAILED tests/test_register_github.py::test_triage_tells_an_adopted_issue_once - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_intake.py::test_intake_never_offers_an_adopted_issue - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        FAILED tests/test_archive.py::test_sync_and_close_keep_the_filed_text - TypeError: _Run.once() takes 3 positional arguments but 4 were given
        Remote gate red (red at gate (1): pytest, gate (2): pytest, gate (4): pytest): run 51903520479

### Call 9

Command:
    grep -n "GATE_STEPS\s*=\|red at\|def verdict\|def failed_steps" -A3 tests/remote_gate.py | head -50
Exit: 0
Stages: 0 0
Output:
    115:GATE_STEPS = ("ruff check", "ruff format --check", "pytest")
    116-SUMMARY_MAX = 60
    117-# What a finished run prints of its check's own seconds (575 R7), which the factory subtracts from
    118-# the remote's whole time to learn its overhead.
    --
    400:def verdict(run: dict) -> tuple[int, str] | None:
    401-    """What a run, as `gh run view --json status,conclusion,jobs` gives it, says: None while it
    402-    goes; 1 when a gate step failed; 0 when every job and every step succeeded, each job with its
    403-    `pytest` step; 75 with why in every other case."""
    --
    414:        return RED, "red at " + ", ".join(red)
    415-    conclusion = run.get("conclusion")
    416-    if conclusion == "startup_failure":
    417-        return FALLBACK, "the run failed to start"

### Call 10

Command:
    sed -n 400,440p tests/remote_gate.py
Exit: 0
Output:
            return FALLBACK, "the run had no jobs"
        for job in jobs:
            steps = job.get("steps") or []
            if not steps:
                return FALLBACK, f"{job.get('name')} ran no steps (the minutes may have run out)"
            for step in steps:
                if step.get("conclusion") != "success":
                    return FALLBACK, f"{job.get('name')}: {step.get('name')} {step.get('conclusion')}"
            if job.get("conclusion") != "success":
                return FALLBACK, f"{job.get('name')} {job.get('conclusion')}"
            if not any(step.get("name") == "pytest" for step in steps):
                return FALLBACK, f"{job.get('name')} ran no pytest step"
        if conclusion != "success":
            return FALLBACK, f"the run concluded {conclusion}"
        return PASSED, "every job and step passed"


    def check_seconds(run: dict) -> float | None:
        """The seconds a finished run's check took on its runners, which only the remote knows (575
        R7): the longest job's span from its first gate step's (`GATE_STEPS`) `startedAt` to its last

### Call 11

Command:
    cat >> tests/test_failed_gate.py <<'EOF'


    def _remote_ids(n: int) -> list[str]:
        """`n` failed test ids, as a remote gate's shards name them."""
        return [f"tests/test_r.py::test_{k}" for k in range(n)]


    def _remote_tail(block: list[str]) -> list[str]:
        """645: a remote attempt's tail shaped as 599's land-1: one shard's own lines and its summary,
        then the remote gate's failures block and the run's number, last."""
        return [
            "=========================== short test summary info ============================",
            "FAILED tests/test_r.py::test_19 - TypeError: once() takes 3 positional arguments",
            "1 failed, 2556 passed in 331.05s (0:05:31)",
            "remote-gate-time 92.232 tests/test_r.py",
            "##[error]Process completed with exit code 1.",
            "The remote gate's failures:",
            *block,
            "Remote gate red (red at gate (1): pytest, gate (2): pytest): run 51903520479",
        ]


    def test_a_remote_failures_block_names_its_ids_whatever_the_shard_summary_says(tmp_path) -> None:
        """645: the remote gate's own block, every shard's `FAILED` lines once, names the ids, in
        order and once each, though the tail's one shard summary counts 1 failed."""
        ids = _remote_ids(20)
        block = [f"FAILED {i} - AssertionError: no" for i in ids] + [f"FAILED {ids[3]}"]
        got, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
        assert got == ids, why
        assert "20 test ids" in why and "remote" in why, why


    @pytest.mark.parametrize(
        ("extra", "said"),
        [
            (["... and 3 more"], "cut"),
            (["ERROR tests/test_r.py::test_x - fixture 'y' not found"], "error"),
            (["ERROR: not found: tests/test_r.py::test_x"], "error"),
            (["scripts/sdlc.py:12:5: F401 `os` imported but unused"], "lint"),
            (["Would reformat: scripts/sdlc.py"], "lint"),
        ],
        ids=["cut", "an-error", "an-error-colon", "ruff", "format"],
    )
    def test_a_remote_block_it_cannot_trust_names_none(tmp_path, extra, said) -> None:
        """645: a block cut by `SUMMARY_MAX`, or naming an error, a ruff finding or a file to
        reformat, names none, so the whole check runs."""
        block = [*(f"FAILED {i}" for i in _remote_ids(2)), *extra]
        ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
        assert ids is None and said in why, why


    def test_a_remote_block_with_no_failed_line_names_none(tmp_path) -> None:
        """645: a block with no `FAILED` line names none, whatever the shard's summary says."""
        ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail([]))), "1")
        assert ids is None and "no FAILED" in why, why


    def test_the_remote_block_s_lines_are_the_ones_remote_gate_prints() -> None:
        """645: `remote_gate.summary()` opens its block with the header `named()` looks for."""
        import remote_gate

        assert remote_gate.summary(["FAILED tests/t.py::a"])[0] == failed_gate.REMOTE_FAILURES
    EOF
    uv run --group dev pytest -q tests/test_failed_gate.py 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    >       assert remote_gate.summary(["FAILED tests/t.py::a"])[0] == failed_gate.REMOTE_FAILURES
                                                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'failed_gate' has no attribute 'REMOTE_FAILURES'

    tests/test_failed_gate.py:186: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_failed_gate.py::test_a_remote_failures_block_names_its_ids_whatever_the_shard_summary_says
    FAILED tests/test_failed_gate.py::test_a_remote_block_it_cannot_trust_names_none[cut]
    FAILED tests/test_failed_gate.py::test_a_remote_block_it_cannot_trust_names_none[an-error]
    FAILED tests/test_failed_gate.py::test_a_remote_block_it_cannot_trust_names_none[an-error-colon]
    FAILED tests/test_failed_gate.py::test_a_remote_block_it_cannot_trust_names_none[ruff]
    FAILED tests/test_failed_gate.py::test_a_remote_block_it_cannot_trust_names_none[format]
    FAILED tests/test_failed_gate.py::test_a_remote_block_with_no_failed_line_names_none
    FAILED tests/test_failed_gate.py::test_the_remote_block_s_lines_are_the_ones_remote_gate_prints
    8 failed, 19 passed in 0.59s

### Call 12

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/failed_gate.py")
    s = p.read_text()
    s = s.replace('''error, and exactly `N` distinct `FAILED` ids, each cut at ` - ` or the end of its line. Anything
    else''', '''error, and exactly `N` distinct `FAILED` ids, each cut at ` - ` or the end of its line, or, for a
    remote run (`tests/remote_gate.py`), when the tail holds the remote gate's own failures block
    (`REMOTE_FAILURES`, up to `REMOTE_RED`'s line), every shard's `FAILED` lines once, where the tail's
    summaries are one shard's alone (645): then the block's ids are named, once each, unless it is cut
    (`... and <k> more`), names an error, a ruff finding or a file to reformat, or no `FAILED` line.
    Anything else''')
    s = s.replace('''FAILED_RE = re.compile(r"^FAILED (.+?)(?: - .*)?$")
    ''', '''FAILED_RE = re.compile(r"^FAILED (.+?)(?: - .*)?$")
    # The remote gate's failures block (`remote_gate.summary()`, which prints this header) and the line
    # after it (`RemoteGate.report_red()`), and the lines in it that leave failures the ids don't cover.
    REMOTE_FAILURES, REMOTE_RED = "The remote gate's failures:", "Remote gate red ("
    UNNAMED = (
        (re.compile(r"^\\.\\.\\. and \\d+ more$"), "is cut"),
        (re.compile(r"^ERROR:? "), "names an error"),
        (re.compile(r"^(?:\\S+:\\d+:\\d+: [A-Z]+\\d+ |Would reformat: )"), "names a lint or format finding"),
    )
    ''')
    s = s.replace('''    counts = None
        for line in tail:''', '''    if REMOTE_FAILURES in tail:
            return _remote(tail, attempt)
        counts = None
        for line in tail:''')
    s = s.replace('''def main() -> int:''', '''def _remote(tail: list[str], attempt: str) -> tuple[list[str] | None, str]:
        """The ids the tail's last remote failures block names, or None when it can't stand for every
        failure; and why."""
        start = len(tail) - tail[::-1].index(REMOTE_FAILURES)
        block = []
        for line in tail[start:]:
            if line.startswith(REMOTE_RED):
                break
            block.append(line)
        where = f"attempt {attempt}'s remote failures block"
        for line in block:
            for pattern, why in UNNAMED:
                if pattern.match(line):
                    return None, f"{where} {why}"
        ids = list(dict.fromkeys(m.group(1).strip() for x in block if (m := FAILED_RE.match(x))))
        if not ids:
            return None, f"{where} has no FAILED line"
        return ids, f"the {len(ids)} test id{'' if len(ids) == 1 else 's'} {where} names"


    def main() -> int:''')
    p.write_text(s)
    p = Path("tests/remote_gate.py")
    s = p.read_text()
    s = s.replace('''    return ["The remote gate's failures:", *found]''', '''    return [failed_gate.REMOTE_FAILURES, *found]''')
    s = s.replace('''        self.say(f"Remote gate red ({why}): run {self.run_id}")''', '''        self.say(f"{failed_gate.REMOTE_RED}{why}): run {self.run_id}")''')
    p.write_text(s)
    EOF
    git diff --stat; uv run --group dev pytest -q tests/test_failed_gate.py 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
     tests/failed_gate.py      | 38 +++++++++++++++++++++++++++--
     tests/remote_gate.py      |  4 +--
     tests/test_failed_gate.py | 62 +++++++++++++++++++++++++++++++++++++++++++++++
     3 files changed, 100 insertions(+), 4 deletions(-)
    ...........................                                              [100%]
    27 passed in 0.07s

### Call 13

Command:
    uv run --group dev pytest -q tests/test_failed_gate.py 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
            order and once each, though the tail's one shard summary counts 1 failed."""
            got, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    E       AssertionError: attempt 1's tail names 20 test ids for 1 failed
    E       assert None == ['tests/test_r.py::test_0', 'tests/test_r.py::test_1', 'tests/test_r.py::test_2', 'tests/test_r.py::test_3', 'tests/test_r.py::test_4', 'tests/test_r.py::test_5', ...]
    tests/test_failed_gate.py:153: AssertionError
            ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    E       AssertionError: attempt 1's tail names 3 test ids for 1 failed
    E       assert (None is None and 'cut' in "attempt 1's tail names 3 test ids for 1 failed")
    tests/test_failed_gate.py:173: AssertionError
            ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    E       AssertionError: attempt 1's tail names 3 test ids for 1 failed
    E       assert (None is None and 'error' in "attempt 1's tail names 3 test ids for 1 failed")
    tests/test_failed_gate.py:173: AssertionError
            ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    E       AssertionError: attempt 1's tail names 3 test ids for 1 failed
    E       assert (None is None and 'error' in "attempt 1's tail names 3 test ids for 1 failed")
    tests/test_failed_gate.py:173: AssertionError
            ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    E       AssertionError: attempt 1's tail names 3 test ids for 1 failed
    E       assert (None is None and 'lint' in "attempt 1's tail names 3 test ids for 1 failed")

### Call 14

Command:
    uv run --group dev pytest -q tests/test_failed_gate.py -k "cannot_trust" 2>&1 | grep -E "^E  .*assert \(|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
            ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    E       assert (['tests/test_r.py::test_0', 'tests/test_r.py::test_1'] is None)
    tests/test_failed_gate.py:173: AssertionError
            ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    E       assert (['tests/test_r.py::test_0', 'tests/test_r.py::test_1'] is None)
    tests/test_failed_gate.py:173: AssertionError
            ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    E       assert (['tests/test_r.py::test_0', 'tests/test_r.py::test_1'] is None)
    tests/test_failed_gate.py:173: AssertionError
            ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")

### Call 15

Command:
    uv run --group dev pytest -q tests/test_failed_gate.py -k "no_failed_line" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    ______________ test_a_remote_block_with_no_failed_line_names_none ______________
        def test_a_remote_block_with_no_failed_line_names_none(tmp_path) -> None:
            ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail([]))), "1")
    E       AssertionError: the 0 test ids attempt 1's remote failures block names

### Call 16

Command:
    uv run --group dev pytest -q tests/test_failed_gate.py -k "whatever_the_shard" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
            order and once each, though the tail's one shard summary counts 1 failed."""
            got, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    E       AssertionError: the 21 test ids attempt 1's remote failures block names

### Call 17

Command:
    uv run --group dev pytest -q tests/test_failed_gate.py -k "remote_gate_prints" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    >       assert remote_gate.summary(["FAILED tests/t.py::a"])[0] == failed_gate.REMOTE_FAILURES
    E       assert "The remote gate's failure:" == "The remote gate's failures:"
    E

### Call 18

Command:
    git diff tests/remote_gate.py tests/failed_gate.py && uv run --group dev ruff check tests/ && uv run --group dev ruff format --check tests/ && uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_failed_gate.py tests/test_remote_gate.py 2>&1 | tail -2; git grep -n "The remote gate's failures" ; git grep -n "Remote gate red (" -- tests docs README.md | head
Exit: 0
Stages: 0 0
Output:
       |

    E501 Line too long (101 > 100)
      --> tests/failed_gate.py:47:101
       |
    45 |     (re.compile(r"^\.\.\. and \d+ more$"), "is cut"),
    46 |     (re.compile(r"^ERROR:? "), "names an error"),
    47 |     (re.compile(r"^(?:\S+:\d+:\d+: [A-Z]+\d+ |Would reformat: )"), "names a lint or format finding"),
       |                                                                                                     ^
    48 | )
       |

    Found 2 errors.
    tests/failed_gate.py:41:# The remote gate's failures block (`remote_gate.summary()`, which prints this header) and the line
    tests/failed_gate.py:43:REMOTE_FAILURES, REMOTE_RED = "The remote gate's failures:", "Remote gate red ("
    tests/test_failed_gate.py:141:        "The remote gate's failures:",
    tests/test_remote_gate.py:901:    header = lines.index("The remote gate's failures:")
    tests/test_remote_gate.py:924:    assert remote_gate.summary(lines) == ["The remote gate's failures:", *lines]
    tests/failed_gate.py:43:REMOTE_FAILURES, REMOTE_RED = "The remote gate's failures:", "Remote gate red ("
    tests/test_failed_gate.py:143:        "Remote gate red (red at gate (1): pytest, gate (2): pytest): run 51903520479",

### Call 19

Command:
    git grep -n "failed_gate\|N failed\|names the failed\|bisect_remote" -- docs README.md AGENTS.md .sdlc/SDLC.md conftest.py check.sh | head; uv run --group dev ruff check tests/ && uv run --group dev ruff format --check tests/ && uv run --group dev pytest -q -n 2 tests/test_failed_gate.py tests/test_remote_gate.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    .sdlc/SDLC.md:80:--remote`, the `bisect_remote`, falling back the same way to `./check.sh --failed`, the
    check.sh:15:# (`SDLC_RED_GATE`, attempt `SDLC_RED_ATTEMPT`). When `tests/failed_gate.py` can name the test ids
    check.sh:29:# back to `check`, `./check.sh`. `--failed --remote` is its `bisect_remote` (572): it asks
    check.sh:30:# `tests/failed_gate.py` first, as `--failed` does; with ids it runs `run --failed`, those ids
    check.sh:70:if [ "$failed" = true ] && uv run --quiet --group dev python tests/failed_gate.py; then
    docs/CONTRIBUTING.md:83:./check.sh --failed --remote                  # this repo's bisect_remote: a red tip's failed tests alone, on GitHub Actions; 75 if it couldn't run
    docs/CONTRIBUTING.md:156:repo's `[commands] bisect_check` (564): `tests/failed_gate.py` reads the red attempt the factory
    docs/CONTRIBUTING.md:157:names (`SDLC_RED_GATE`, `SDLC_RED_ATTEMPT`), and when its tail holds pytest's `N failed` with no
    docs/CONTRIBUTING.md:160:only when `./check.sh --failed --remote`, this repo's `[commands] bisect_remote` (572), couldn't
    docs/CONTRIBUTING.md:217:bisect_remote`, asks `tests/failed_gate.py` first, as `--failed` does: with ids it runs
    All checks passed!
    213 files already formatted
    149 passed in 29.68s

### Call 20

Command:
    sed -n 152,164p docs/CONTRIBUTING.md; sed -n 12,20p check.sh; sed -n 76,84p .sdlc/SDLC.md
Exit: 0
Output:
    comes to import or load repo code that is neither its trigger nor in `UNTRIGGERED`, where each is
    named with why a change to it needn't bring the tests back. It also runs a copy of `check.sh` with
    # out for the same `SDLC_CHANGED`: a landing's `[commands] land_rest`, which this repo no longer
    # sets (565), so it runs by hand. `--failed` is this repo's `[commands] bisect_check` (564): a
    # bisected prefix of a landing train whose tip's gate was red, told that gate's record
    # (`SDLC_RED_GATE`, attempt `SDLC_RED_ATTEMPT`). When `tests/failed_gate.py` can name the test ids
    # that failed there, pytest alone runs, told `--failed`, which keeps only those ids; when it can't
    # (a failure outside pytest, an error, fewer ids than pytest's count, no record), every step runs,
    # as a plain run. Its pass settles only the bisect: the train's tip is always gated by `check`
    # (or `land_remote`). Run plainly, as CI and ship run it, and as every landing runs it when its
    # remote can't run, nothing is left out.
    the `round_check`, here on a gate's share (docs/CONTRIBUTING.md, *The round gate off this
    machine*). Every landing's gate is the whole suite (no `land_rest`): `./check.sh --remote`, the
    `land_remote`, its pytest across the same runners and the validates here, and `./check.sh` here,
    the `check`, only when that exits 75. A red tip's bisected prefixes run `./check.sh --failed
    --remote`, the `bisect_remote`, falling back the same way to `./check.sh --failed`, the
    `bisect_check`: only the tests the tip's red record names as failed, or the whole check when it
    can't name them. Its pass only says which change is at fault; the tip is gated by the whole suite.
    A gate record's `Remote:` line names the remote that decided an attempt. So nothing runs the
    whole suite on macOS before a change lands unless a remote can't run. Each remote runs first only

### Call 21

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 645 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/645-bisect-names-remote-failures/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    645-bisect-names-remote-failures: the remote gate warns: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01: raising it by $150 would carry it there

### Call 22

Command:
    ls .sdlc/work/645-bisect-names-remote-failures/build 2>/dev/null; ls -t .sdlc/work/645-bisect-names-remote-failures/runs; git status --short
Exit: 0
Output:
    machine-use.jsonl
    owed.md
    machine-waits.jsonl
    builder.sessions
    session-start.jsonl
     M check.sh
     M docs/CONTRIBUTING.md
     M tests/failed_gate.py
     M tests/remote_gate.py
     M tests/test_failed_gate.py
    ?? .sdlc/work/645-bisect-names-remote-failures/

### Call 23

Command:
    cat .sdlc/work/645-bisect-names-remote-failures/runs/owed.md | head; tail -2 .sdlc/work/645-bisect-names-remote-failures/runs/machine-use.jsonl
Exit: 0
Output:
    NEXT: build
    ROUND: 1
    OWED: supervisor
    BY: check
    AT: 2026-12-28T01:58:15Z
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-28T01:50:02Z", "until": "2026-12-28T01:58:15Z", "wall": 493.68, "cpu": 2.385, "peak_kb": 128608}
    {"step": "command", "kind": "agent", "level": "normal", "share": 1, "weight": 1, "nested": 0, "pool": 18, "admitted": "fit", "since": "2026-12-28T01:58:18Z", "until": "2026-12-28T01:58:18Z", "wall": 0.024, "cpu": 0.019, "peak_kb": 8592}

