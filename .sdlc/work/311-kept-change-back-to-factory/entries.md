# 311-kept-change-back-to-factory — entries

## [2026-12-08-31] [idea] A retried land-fix commit still adds the Fixed while landing paragraph

Left undone by 311-kept-change-back-to-factory, carried forward when it landed: If `_say_fixed()` fails, or the process dies, after `_amend_record()` has amended the fix in, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the `Fixed while landing` paragraph is never added (the code and test reviewers' nit, round 1).
See .sdlc/work/311-kept-change-back-to-factory/notes.md in its commit.
Raised 2026-12-08.
