# 405-landing-honours-the-base-ignore — entries

## [2026-12-17-2] [idea] The review-staleness signal honours the base branch's ignore rules

Left undone by 405-landing-honours-the-base-ignore, carried forward when it landed: The review-staleness signal (`land_unreviewed()`, through `factory._tree_hashes()` and `_changed_with_fork()`) still counts an untracked file the base ignores as "changed since its last review", and the build-round snapshot records it. So a gate's output written before the commit takes an `auto` landing away (the gate is the person's), and a relanded change carrying such output asks the person. This change covers the untracked and dirty checks alone, as its intent scopes; the test lands as the person for that reason.
See .sdlc/work/405-landing-honours-the-base-ignore/notes.md in its commit.
Raised 2026-12-17.
