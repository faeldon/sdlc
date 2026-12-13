# 362-revert-only-to-checks — entries

## [2026-12-14-1] [bug] reviewer-code can ask for a suite test for a requirement that checks.md already proves

Found by the review of 362-revert-only-to-checks.
pre-existing: plugins/factory/agents/reviewer-code.md:67: the code reviewer counts "code but no test that would fail without it" as a finding, and line 100 makes a requirement with no test Required. Neither exempts a requirement proved by a `checks.md` section, as `guide/review.md` (Pass 1) does. It can ask for the very suite test this change tells reviewer-test to reject. Add the same "unless only a revert could fail it and `checks.md` holds the check" clause.

Severity: med
Paths: plugins/factory/agents/reviewer-code.md

## [2026-12-14-2] [bug] the approver escalates a requirement that checks.md proves as one with no test

Found by the review of 362-revert-only-to-checks.
pre-existing: plugins/factory/agents/approver.md:55: "a requirement with no test" (also line 112) is always a reason to escalate, with no exemption for a requirement that a sound `checks.md` section proves. Say that such a requirement counts as covered.

Severity: low
Paths: plugins/factory/agents/approver.md

## [2026-12-14-3] [nit] the bullet still opens "each naming the test that would fail without it", which the new sentence a few lines down then contradicts for revert-only requirements.

Raised by the code review of 362-revert-only-to-checks, round 1: plugins/factory/agents/spec-writer.md:41: the bullet still opens "each naming the test that would fail without it", which the new sentence a few lines down then contradicts for revert-only requirements. Say "the test or check that would fail without it".

Theme: docs
Paths: plugins/factory/agents/spec-writer.md
Cost: S
Value: med
Raised by: 362-revert-only-to-checks (correctness)
