# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d7a84b2e-cf65-479c-812b-2bba34d1567f
Task: build

### Call 1

Command:
    ls .sdlc/work/606-real-skip-review-cases && cat .sdlc/work/606-real-skip-review-cases/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Adds test cases only. Removing something underneath would not do it: the invented cases are what
    the reader was proven on, and only real replies prove it on what builders write.

    ## Approach

    - Find every real skip line: `git log --all -G'^\s*[-*] SKIP REVIEW:' -- '.sdlc/work/*/build/round-*.md'`
      and each open worktree's `build/round-*.md`. On 2026-12-26 that was 586's alone; 590's report
      mentions the tag in prose.
    - In `tests/test_run_records.py`, beside the existing `skipped_reviews()` cases, add each real
      line, copied as it was written (its backticks included), with the pair it must read as, and
      590's prose line as a case that yields no pair and no problem. Name the change each came from in
      the case's id or a comment, so a later reader can find it.
    - Keep the invented cases that test edges no real reply has; drop one only where a real case now
      tests the same shape.
    - No change to `skipped_reviews()` unless a real line misreads, which would then be a bug the
      builder reports as a decision rather than fixing silently.
    ?? .sdlc/work/606-real-skip-review-cases/
    93f99fda Close 592-offer-hold-and-build
    b4ef2290 Offer both the hold and an immediate build when a change overlaps open ones
    3166bee0 File 2026-12-26-28, 2026-12-26-29

### Call 2

Command:
    git log --all --format='%h %s' -G'^\s*[-*] SKIP REVIEW:' -- '.sdlc/work/*/build/round-*.md' | head -30; echo ---; grep -rn "SKIP REVIEW" ../*/.sdlc/work/*/build/ 2>/dev/null | head -30; echo ---; grep -n "skipped_reviews\|SKIP REVIEW" tests/test_run_records.py scripts/run_records.py | head -40
Exit: 0
Output:
    tests/test_run_records.py:24:        "- SKIP REVIEW: `Test` — the diff adds no requirement's test\n"
    tests/test_run_records.py:26:        "- SKIP REVIEW: none\n"
    tests/test_run_records.py:28:    assert run_records.skipped_reviews(text) == (
    tests/test_run_records.py:36:    assert run_records.skipped_reviews("Built it.\n") == ([], None)
    tests/test_run_records.py:42:    text = "Built it.\n\n```\n- SKIP REVIEW: behaviour: an example\n```\n"
    tests/test_run_records.py:43:    assert run_records.skipped_reviews(text) == ([], None)
    tests/test_run_records.py:50:        ("- SKIP REVIEW: behaviour", "no reason"),
    tests/test_run_records.py:51:        ("- SKIP REVIEW: behaviour:   ", "no reason"),
    tests/test_run_records.py:52:        ("- SKIP REVIEW: arbiter: it judges nothing here", "'arbiter' is no reviewer"),
    tests/test_run_records.py:53:        ("- SKIP REVIEW: test: twice\n- SKIP REVIEW: `test` - again", "names test twice"),
    tests/test_run_records.py:60:    text = f"- SKIP REVIEW: code: fine\n{line}\n"
    tests/test_run_records.py:61:    pairs, problem = run_records.skipped_reviews(text)
    tests/test_run_records.py:63:    assert said in problem and "SKIP REVIEW" in problem, problem
    tests/test_run_records.py:71:        assert "SKIP REVIEW" not in text, path.relative_to(ROOT).as_posix()
    tests/test_run_records.py:72:    assert "SKIP REVIEW" in Path(run_records.__file__).read_text(encoding="utf-8")
    scripts/run_records.py:1210:# A builder report's reviewer left out of a light run's panel (569 R1), `- SKIP REVIEW: <reviewer>:
    scripts/run_records.py:1212:# or ` - ` before the reason. Read by `skipped_reviews()` alone, from the run's first report alone
    scripts/run_records.py:1214:SKIP_REVIEW_RE = re.compile(r"^\s*[-*]\s+SKIP REVIEW:\s*(.*?)\s*$", re.I)
    scripts/run_records.py:1219:def skipped_reviews(text: str) -> tuple[list[tuple[str, str]], str | None]:
    scripts/run_records.py:1253:# `skipped_reviews()` read it, else `SKIP: none`, or `UNREAD: <why>` for a list that didn't read.

### Call 3

Command:
    sed -n 1,75p tests/test_run_records.py; sed -n 1205,1252p scripts/run_records.py; git show f833adf2 --stat | head; git show 'd048a465^:.sdlc/work/586-register-and-gate-wording/build/round-1.md' | grep -n "SKIP REVIEW"; ls ../ ; grep -rln "SKIP REVIEW" ../*/.sdlc/work/*/build/ ../*/.sdlc/work/*/runs 2>/dev/null | sort -u
Exit: 0
Output:
    589-register-moves-to-issues
    590-retro-reads-the-issue-register
    591-groom-the-register
    593-release-paths-round-trip
    594-landing-scans-every-pushed-file
    595-pr-check-covers-a-switch
    596-marshal-plans-the-train
    597-plan-is-the-builders-choice
    598-agents-room-follows-remote-gates
    599-hold-waits-through-a-landing
    600-remote-fallback-says-why
    601-begin-stop-next-step
    602-warn-before-actions-budget-runs-out
    603-setup-asks-about-pr-landing
    604-marshal-adds-ready-changes
    605-tests-moved-past-and-phrase-greps
    606-real-skip-review-cases
    ../590-retro-reads-the-issue-register/.sdlc/work/590-retro-reads-the-issue-register/build/round-1.md
    ../594-landing-scans-every-pushed-file/.sdlc/work/590-retro-reads-the-issue-register/build/round-1.md
    ../599-hold-waits-through-a-landing/.sdlc/work/590-retro-reads-the-issue-register/build/round-1.md

### Call 4

Command:
    grep -rlni "skip review" ../*/.sdlc/work/*/build/ 2>/dev/null; git log --all --format='%h %s' -i -G'skip review' -- '.sdlc/work/*/build/*.md' | head
Exit: 0
Output:
    ../590-retro-reads-the-issue-register/.sdlc/work/590-retro-reads-the-issue-register/build/round-1.md
    ../594-landing-scans-every-pushed-file/.sdlc/work/590-retro-reads-the-issue-register/build/round-1.md
    ../599-hold-waits-through-a-landing/.sdlc/work/590-retro-reads-the-issue-register/build/round-1.md
    75335430 Retro reads the issue register's history
    d048a465 Close 586-register-and-gate-wording
    f833adf2 Say close retires a seed, and name the bisect attempt in the gate clause
    237a0518 Close 569-builder-lays-out-light-review
    ba46cb34 Let the builder lay out its own review at light depth

### Call 5

Command:
    uv run --group dev pytest -q tests/test_run_records.py 2>&1 | tail -3
Exit: 0
Output:
    Installed 12 packages in 10ms
    .........                                                                [100%]
    9 passed in 0.54s

### Call 6

Command:
    uv run --group dev pytest -q "tests/test_run_records.py::test_a_real_builder_report_reads_as_its_builder_meant" 2>&1 | grep -E "^E |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: assert ([('behaviour...ated')], None) == ([('behaviour...ges.')], None)
    E
    E         At index 0 diff: [('behaviour', 'the diff only rewords prose and two refusal strings, whose `tests/test_bugs.py` pins are updated')] != [('behaviour', 'the diff only rewords prose and two refusal strings, whose `tests/test_bugs.py
    E         Use -v to get more diff
    1 failed, 1 passed in 0.32s

### Call 7

Command:
    uv run --group dev pytest -q "tests/test_run_records.py::test_a_real_builder_report_reads_as_its_builder_meant" 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Output:
    E       assert ([], '`No dec...ui, ux, docs') == ([], None)
    E
    E         At index 1 diff: "`No decisions raised. No `- UNTESTABLE:` lines. No `- SKIP REVIEW:` lines, because the diff touches sensitive paths (`scripts/trackers/github.py`, `scripts/register_github.py`, `scripts/closing.py`).`: '` lines,
    E         Use -v to get more diff
    1 failed, 1 passed in 0.06s

### Call 8

Command:
    git status --short && git diff --stat && uv run --group dev ruff format --check tests/test_run_records.py && uv run --group dev ruff check tests/test_run_records.py
Exit: 0
Output:
     M tests/test_run_records.py
    ?? .sdlc/work/606-real-skip-review-cases/
     tests/test_run_records.py | 36 ++++++++++++++++++++++++++++++++++++
     1 file changed, 36 insertions(+)
    1 file already formatted
    All checks passed!

### Call 9

Command:
    uv run --group dev ruff format --check tests/test_run_records.py && uv run --group dev ruff check tests/test_run_records.py && uv run --group dev pytest -q tests/test_run_records.py
Exit: 0
Output:
    1 file already formatted
    All checks passed!
    .........                                                                [100%]
    9 passed in 0.07s

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 606 2>&1 | tail -15
Exit: 0
Output:
    remote-gate-time 1.726 tests/test_prompts.py
    remote-gate-time 5.466 tests/test_push.py
    remote-gate-time 36.593 tests/test_record_lifecycle.py
    remote-gate-time 0.783 tests/test_records_ledger.py
    remote-gate-time 8.008 tests/test_resolve.py
    remote-gate-time 0.360 tests/test_risk.py
    remote-gate-time 28.502 tests/test_sdlc.py
    remote-gate-time 0.317 tests/test_session_temp.py
    remote-gate-time 3.823 tests/test_ship_rounds.py
    remote-gate-time 7.006 tests/test_supervisor.py
    remote-gate-time 4.715 tests/test_unrun.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses - AssertionError: ({'name': '001-drafts-crash', 'seed': '2026-11-22-1', 'worktree': '/tmp/pytest-of-runner/pytest-0/popen-gw0/test_autop...held: runs/
    Remote gate red (red at gate (1): pytest): run 51903801112

### Call 11

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses 2>&1 | tail -3
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 12.82s

## Run 2

Session: d7a84b2e-cf65-479c-812b-2bba34d1567f
Task: mend
Replaced: e8b441a02dd14859

### Call 1

Command:
    git log --all --format='%h %s' -i -G'skip review' -- '.sdlc/work/*/build/*.md'
Exit: 0
Output:
    75335430 Retro reads the issue register's history
    d048a465 Close 586-register-and-gate-wording
    f833adf2 Say close retires a seed, and name the bisect attempt in the gate clause
    237a0518 Close 569-builder-lays-out-light-review
    ba46cb34 Let the builder lay out its own review at light depth

### Call 2

Command:
    uv run --group dev pytest -q tests/test_autopilot.py::test_autopilot_run_lands_a_seed_through_real_subprocesses
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 12.13s

