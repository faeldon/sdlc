# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: plugins/factory/agents/reviewer-code.md:67: the code reviewer counts "code but no test that would fail without it" as a finding, and line 100 makes a requirement with no test Required. Neither exempts a requirement proved by a `checks.md` section, as `guide/review.md` (Pass 1) does. It can ask for the very suite test this change tells reviewer-test to reject. Add the same "unless only a revert could fail it and `checks.md` holds the check" clause. → bug: 2026-12-14-1
- [x] pre-existing: plugins/factory/agents/approver.md:55: "a requirement with no test" (also line 112) is always a reason to escalate, with no exemption for a requirement that a sound `checks.md` section proves. Say that such a requirement counts as covered. → bug: 2026-12-14-2
