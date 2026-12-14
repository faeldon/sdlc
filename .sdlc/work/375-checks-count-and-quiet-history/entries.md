# 375-checks-count-and-quiet-history — entries

## [2026-12-14-32] [nit] Let the arbiter count a checks.md check as a requirement's proof, as the code reviewer and approver do

Left undone by 375-checks-count-and-quiet-history, filed as a nit when it landed: pre-existing: plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when "a requirement it names really has no code or no test", with no exemption for one that only a revert could fail and that `checks.md` proves. It could still keep a "no test" finding for such a requirement. Add the same clause the code reviewer and approver now carry. The intent's title says "every factory role", but its Outcome names only those two, so I've filed this instead of sending it back.
See .sdlc/work/375-checks-count-and-quiet-history/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/agents/arbiter.md
Cost: S
Value: med
Raised by: 375-checks-count-and-quiet-history
