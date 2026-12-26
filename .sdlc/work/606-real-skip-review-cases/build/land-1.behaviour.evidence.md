# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a7363492-7868-46c9-8e0e-c65572b28e26
Task: land-review

### Call 1

Command:
    cat .sdlc/work/606-real-skip-review-cases/intent.md; ls .sdlc/work/606-real-skip-review-cases .sdlc/work/606-real-skip-review-cases/build; git diff d8c60b705a53fb4492e23477a614397a2345ab88...HEAD --stat
Exit: 0
Output:
     .sdlc/work/606-real-skip-review-cases/findings.md  |  28 +++
     .sdlc/work/606-real-skip-review-cases/intent.md    |  71 +++++++
     .../reviews/round-1/code.md                        |  16 ++
     .../reviews/round-1/docs.md                        |   7 +
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../606-real-skip-review-cases/runs/costs.jsonl    |   5 +
     .../606-real-skip-review-cases/runs/land-step.md   |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  23 +++
     .../606-real-skip-review-cases/runs/mend-causes    |   1 +
     .sdlc/work/606-real-skip-review-cases/runs/mended  |   1 +
     .sdlc/work/606-real-skip-review-cases/runs/owed.md |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   4 +
     .sdlc/work/606-real-skip-review-cases/runs/step.md |   7 +
     tests/test_run_records.py                          |  43 +++-
     26 files changed, 607 insertions(+), 4 deletions(-)

### Call 2

Command:
    git diff d8c60b705a53fb4492e23477a614397a2345ab88...HEAD -- tests/test_run_records.py; git show d048a465^:.sdlc/work/586-*/build/round-1.md 2>&1 | grep -n "SKIP REVIEW"; git ls-tree -r --name-only d048a465^ | grep 586 | head -3; git show 75335430:.sdlc/work/590-*/build/round-1.md 2>&1 | grep -n "SKIP REVIEW"
Exit: 0
Output:
    +    ids=["586-skip-line", "590-prose-mention"],
    +)
    +def test_a_real_builder_report_reads_as_its_builder_meant(
    +    report: str, read: list[tuple[str, str]]
    +) -> None:
    +    """R1 on what builders really wrote (606): a real skip line reads as its pair, its
    +    backticks and closing stop kept in the reason, and the tag named in a sentence is no skip
    +    and no problem."""
    +    text = f"Built it.\n\n{report}\n## Evidence\n"
    +    assert run_records.skipped_reviews(text) == (read, None)
    +
    +
     @pytest.mark.portable
     def test_a_fenced_skip_line_is_an_example_never_read() -> None:
         """R1: a line inside a code fence is the report quoting the shape, never a skip."""
    (eval):1: no matches found: d048a465^:.sdlc/work/586-*/build/round-1.md
    .sdlc/work/586-register-and-gate-wording/build/land-1.behaviour.evidence.md
    .sdlc/work/586-register-and-gate-wording/build/land-1.evidence.md
    .sdlc/work/586-register-and-gate-wording/build/land-1.md
    (eval):1: no matches found: 75335430:.sdlc/work/590-*/build/round-1.md

### Call 3

Command:
    git show "d048a465^:.sdlc/work/586-register-and-gate-wording/build/round-1.md" | grep -n "SKIP REVIEW"; git ls-tree -r --name-only 75335430 | grep '/590-.*round-1.md$'; git log --all -G'^\s*[-*] SKIP REVIEW:' --oneline -- '.sdlc/work/*/build/round-*.md' | head; uv run --group dev pytest tests/test_run_records.py -q -k "skip or real" 2>&1 | tail -4
Exit: 0
Output:
    23:- SKIP REVIEW: behaviour: the diff only rewords prose and two refusal strings, whose `tests/test_bugs.py` pins are updated; no branch or condition changes.
    .sdlc/work/590-retro-reads-the-issue-register/build/round-1.md
    f74c1d83 Test skipped_reviews() against real `- SKIP REVIEW:` replies
    d048a465 Close 586-register-and-gate-wording
    f833adf2 Say close retires a seed, and name the bisect attempt in the gate clause
    .........                                                                [100%]
    9 passed in 0.08s

### Call 4

Command:
    git show 75335430:.sdlc/work/590-retro-reads-the-issue-register/build/round-1.md | grep -n "SKIP REVIEW"; git log --all -G'^\s*[-*] SKIP REVIEW:' --oneline -- '.sdlc/work/*/build/round-*.md' | wc -l; ls .sdlc/work/606-real-skip-review-cases/checks.md 2>&1 | tail -1
Exit: 0
Output:
    90:No decisions raised. No `- UNTESTABLE:` lines. No `- SKIP REVIEW:` lines, because the diff touches sensitive paths (`scripts/trackers/github.py`, `scripts/register_github.py`, `scripts/closing.py`).
           3
    (eval):1: no matches found: .sdlc/work/606-real-skip-review-cases/checks.md

