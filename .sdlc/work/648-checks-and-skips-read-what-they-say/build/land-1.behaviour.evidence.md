# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d66758dd-bf81-4756-8b5e-59e8b65cf290
Task: land-review

### Call 1

Command:
    ls .sdlc/work/648-*/ .sdlc/work/648-*/build 2>/dev/null; cat .sdlc/work/648-*/intent.md; cat .sdlc/work/648-*/checks.md; git diff --stat c4b5465dfb5a524340c13c4c0f1675d8a38851cb...HEAD
Exit: 0
Output:
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   4 +
     .../runs/land-step.md                              |   6 +
     .../runs/machine-use.jsonl                         |  29 +
     .../runs/owed.md                                   |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   4 +
     .../runs/step.md                                   |   7 +
     docs/REFERENCE.md                                  |   5 +-
     plugins/factory/README.md                          |   3 +-
     plugins/factory/agents/builder.md                  |   9 +-
     scripts/run_records.py                             |  17 +-
     scripts/sdlc.py                                    |  24 +-
     templates/checks.md                                |   5 +-
     tests/test_acceptance.py                           |  24 +
     tests/test_run_records.py                          |  20 +
     30 files changed, 1114 insertions(+), 21 deletions(-)

### Call 2

Command:
    cat .sdlc/work/648-*/build/round-1.gate.md | head -20; git diff c4b5465dfb5a524340c13c4c0f1675d8a38851cb...HEAD -- scripts/ tests/
Exit: 0
Output:
    +    [
    +        # 627's `build/round-1.md`, copied as its builder wrote it to keep behaviour review.
    +        "- SKIP REVIEW: behaviour: none (left out on purpose: the diff changes what sweep"
    +        " outputs, so behaviour review stays)",
    +        "- SKIP REVIEW: behaviour: None.",
    +        "- SKIP REVIEW: ui: n/a, no page changed",
    +        "- SKIP REVIEW: none (the diff touches a sensitive path)",
    +    ],
    +    ids=["627-kept-review", "none-stop", "n/a-comma", "bare-none-with-words"],
    +)
    +def test_a_skip_whose_reason_is_none_keeps_the_reviewer(line: str) -> None:
    +    """648: a reason that is, or starts with, `none` or `n/a` is no skip, whatever follows it,
    +    while a real skip beside it still reads."""
    +    text = f"Built it.\n\n{line}\n- SKIP REVIEW: ux: no page changed\n"
    +    assert run_records.skipped_reviews(text) == ([("ux", "no page changed")], None)
    +
    +
     @pytest.mark.portable
     def test_a_fenced_skip_line_is_an_example_never_read() -> None:
         """R1: a line inside a code fence is the report quoting the shape, never a skip."""

### Call 3

Command:
    uv run --group dev pytest -q tests/test_acceptance.py -k "errexit or any_of or leaves_alone" tests/test_run_records.py::test_a_skip_whose_reason_is_none_keeps_the_reviewer -p no:xdist 2>&1 | tail -5; sh -e -c 'set -e; false
    true'; echo exit=$?; python3 -I -c "
    import importlib.util as u
    s=u.spec_from_file_location('r','scripts/run_records.py');m=u.module_from_spec(s);s.loader.exec_module(m)
    print(m.skipped_reviews('- SKIP REVIEW: ui: none of the pages changed\n'))"
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 70 deselected in 0.61s
    exit=1
    ([], None)

### Call 4

Command:
    git diff c4b5465dfb5a524340c13c4c0f1675d8a38851cb...HEAD -- templates docs plugins | head -90
Exit: 0
Stages: 0 0
Output:
    -the whole panel. Leaving a reviewer in costs a review; leaving one out wrongly costs an escape, so
    +the whole panel; a line whose reason starts with `none` or `n/a` skips nothing. Leaving a reviewer in costs a review; leaving one out wrongly costs an escape, so
     when unsure write no line. Each skip is shown to the person, with its reason.

     **End it with `## Evidence`:** what you ran and what it showed, in prose: each command your claims
    diff --git a/templates/checks.md b/templates/checks.md
    index 8a4881cb..625f7c49 100644
    --- a/templates/checks.md
    +++ b/templates/checks.md
    @@ -4,8 +4,9 @@
     > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
     > it commits. A factory landing runs the ones its build's `precheck` already passed only as
     > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    -> stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    -> working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    +> stacked. A check passes when its one `sh` block, run under `set -e`, exits 0 within its time
    +> limit and leaves the working tree as it found it, so any command failing outside an `if` or
    +> `while` test, a `||` or `&&` list or a `!` fails it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
     > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
     > reads each section's name, that line and that block, nothing else.

