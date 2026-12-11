# 336-round-selector-reach — entries

## [2026-12-11-14] [idea] Cache the round selector's parsed graph for the tests that run it on the whole checkout

Left undone by 336-round-selector-reach, carried forward when it landed: The R5 and R6 tests each run `select_names()` on the whole checkout (about 3–12 s a call, ten calls); a per-root cache of the parsed graph and test reads would cut that, but it must not go stale on the scratch repos that change between calls.
See .sdlc/work/336-round-selector-reach/notes.md in its commit.
Raised 2026-12-11.

## [2026-12-11-15] [idea] Apply the round selector's entry-point rule to modules loaded by path

Left undone by 336-round-selector-reach, carried forward when it landed: Rule (e) keeps every process-starting test on any change to a module loaded by path (`evidence.py`, `landing.py`, `closing.py`, …), since none defines `main()`: the factory's own rounds touch those most. The name graph does reach them from `factory.py`'s `main()`.
See .sdlc/work/336-round-selector-reach/notes.md in its commit.
Raised 2026-12-11.

## [2026-12-11-16] [idea] Keep failed round gate attempts so the selector's misses can be measured

Left undone by 336-round-selector-reach, carried forward when it landed: No round gate record in the window holds a `Verdict: FAIL`, though rounds did go red; if a fixed round's record keeps only its last attempt, R6's corpus can grow only from land gates.
See .sdlc/work/336-round-selector-reach/notes.md in its commit.
Raised 2026-12-11.
