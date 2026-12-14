# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when "a requirement it names really has no code or no test", with no exemption for one that only a revert could fail and that `checks.md` proves. It could still keep a "no test" finding for such a requirement. Add the same clause the code reviewer and approver now carry. The intent's title says "every factory role", but its Outcome names only those two, so I've filed this instead of sending it back. → nit: 2026-12-14-32
- [x] pre-existing: plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when a requirement "really has no code or no test", with no exemption for one that a `checks.md` check proves. It could still keep a request for a suite test that `guide/review.md` doesn't ask for. The intent's Outcome names only `reviewer-code.md` and `approver.md`, but its title says "every factory role". → dropped: the same arbiter.md:56 fault as the first item, which is filed as a nit
- [x] pre-existing: plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when a requirement "really has no code or no test", with no exemption for one a `checks.md` check proves. It could still keep a request for a suite test that `guide/review.md` doesn't ask for. → dropped: the same arbiter.md:56 fault as the first item, which is filed as a nit
