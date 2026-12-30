# 691-landing-tests-split-by-subject — entries

Retire 2026-12-30-70: taken in by 691-landing-tests-split-by-subject
Retire 2026-12-30-71: taken in by 691-landing-tests-split-by-subject

## [2026-12-31-11] [idea] Say the factory tests' `_git` once in `factory_helpers.py`, with `encoding="utf-8"`

Left undone by 691-landing-tests-split-by-subject, carried forward when it landed: The two families' `_git` is the same code, but `tests/factory_helpers.py` already has a `_git` that passes `text=True` where theirs pass `encoding="utf-8"`. Saying it once means changing factory_helpers' to `encoding="utf-8"` (the Windows rule), which changes every factory test file that imports it, so it is left as two copies here.
See .sdlc/work/691-landing-tests-split-by-subject/notes.md in its commit.
Raised 2026-12-31.

## [2026-12-31-12] [idea] Make the train lifecycle tests and the put-back test run inside an agent's session

Left undone by 691-landing-tests-split-by-subject, carried forward when it landed: Run inside an agent's session (`SDLC_FACTORY_AGENT_SESSION` set), all of `tests/test_train_lifecycle.py`'s train tests and `test_a_put_back_change_takes_its_patch_into_its_landing_commit` fail, refused as "never in an agent's session". That was already so at `75dc1e74` (the old `test_train.py` fails the same way). The lifecycle file takes no `as_the_person` mark; why the put-back test fails under the mark wasn't looked into. A gate run outside an agent session doesn't see either.
See .sdlc/work/691-landing-tests-split-by-subject/notes.md in its commit.
Raised 2026-12-31.
