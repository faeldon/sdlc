# 564-bisect-by-failing-tests — entries

## [2026-12-25-12] [idea] Name the bisect attempt in the reviewer and arbiter prompts' "landing round runs check" clause

Left undone by 564-bisect-by-failing-tests, carried forward when it landed: The reviewer and arbiter prompts (`plugins/factory/agents/*.md`) say "a landing round always runs `check`". It still holds for what covers a change, the tip's `check`, but a change under a bisected tip now holds `Scope: bisect` attempts in its own `build/land-<n>.gate.md`. A landing reviewer reading that record could take one for the landing's gate; a clause naming the bisect attempt would close that. Left out: the spec doesn't name the prompts, and each is pinned.
See .sdlc/work/564-bisect-by-failing-tests/notes.md in its commit.
Raised 2026-12-25.
