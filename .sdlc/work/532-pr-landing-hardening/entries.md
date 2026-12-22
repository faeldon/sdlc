# 532-pr-landing-hardening — entries

Retire 2026-12-22-19: taken in by 532-pr-landing-hardening
Retire 2026-12-22-21: taken in by 532-pr-landing-hardening
Retire 2026-12-22-22: taken in by 532-pr-landing-hardening
Retire 2026-12-22-23: taken in by 532-pr-landing-hardening
Retire 2026-12-22-24: taken in by 532-pr-landing-hardening
Retire 2026-12-22-25: taken in by 532-pr-landing-hardening
Retire 2026-12-22-26: taken in by 532-pr-landing-hardening

## [2026-12-23-2] [idea] Defuse a linked issue URL after a closing keyword if GitHub follows it

Left undone by 532-pr-landing-hardening, carried forward when it landed: `defused()` quotes a reference that stands right after a closing keyword. A link whose text is words, "fixes [the crash](https://github.com/o/r/issues/12)", has the words between the two, so its URL is left as it is. Whether GitHub closes an issue by such a link can't be told offline: try it beside the quoted reference in the throwaway repo the spec's Verification names.
See .sdlc/work/532-pr-landing-hardening/notes.md in its commit.
Raised 2026-12-23.

## [2026-12-23-3] [nit] the characters allowed between keyword and reference leave out list markers, so "Fixes:\n- #12" and "Fixes:\n1.

Raised by the security review of 532-pr-landing-hardening, round 1: scripts/trackers/github.py:57: the characters allowed between keyword and reference leave out list markers, so "Fixes:\n- #12" and "Fixes:\n1. #12" are sent unquoted, as are `fixes&nbsp;#12` and `fixes [the bug](https://github.com/o/r/issues/12)`. I don't know that GitHub closes an issue from any of these, but the comment says the pattern errs towards a match. Allow `-`, `+` and `\d+[.)]` at a line start, and add these shapes to the person's throwaway-repo check

Theme: robustness
Paths: scripts/trackers/github.py
Cost: S
Value: med
Raised by: 532-pr-landing-hardening (contract)

## [2026-12-23-4] [nit] the R9 test adds its commit only after `_step_unrecorded` has returned, so moving the `c.verified` read below `_unmerged()` would still pass, although a commit made during the checks could then be lost; add a case that commits from inside `_unmerged`

Raised by the test review of 532-pr-landing-hardening, round 1: tests/test_pull_request.py:1508: the R9 test adds its commit only after `_step_unrecorded` has returned, so moving the `c.verified` read below `_unmerged()` would still pass, although a commit made during the checks could then be lost; add a case that commits from inside `_unmerged`

Theme: tests
Paths: tests/test_pull_request.py
Cost: S
Value: med
Raised by: 532-pr-landing-hardening (correctness)
