# 279-train-resolver-fixes — entries

## [2026-12-05-2] [idea] Name the factory's resolve --continue in cmd_resolve's conflict-marker refusal for a train change

Left undone by 279-train-resolver-fixes, carried forward when it landed: `cmd_resolve()`'s conflict-marker refusal names `sdlc.py resolve <n> --continue` (and `--abort`, for a ship by hand) as its way on, where its sibling refusals name `factory.py resolve <n> --continue, or eject <n>`: in a train, `sdlc.py`'s `--continue` finishes the rebase without the train's own record of the stack, so the factory's is the way on that works.
See .sdlc/work/279-train-resolver-fixes/notes.md in its commit.
Raised 2026-12-05.

## [2026-12-05-3] [nit] the suggested `rm -- …` joins paths without shell quoting; use `shlex.join(backups)` so a path with a space or metacharacter can't break or change the command

Raised by the security review of 279-train-resolver-fixes, round 1: plugins/factory/scripts/landing.py:3367: the suggested `rm -- …` joins paths without shell quoting; use `shlex.join(backups)` so a path with a space or metacharacter can't break or change the command

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 279-train-resolver-fixes (contract)

## [2026-12-05-4] [nit] the intent's constraint "an ejection the person chose is never undone by a later success" has no test.

Raised by the test review of 279-train-resolver-fixes, round 1: tests/test_train.py: the intent's constraint "an ejection the person chose is never undone by a later success" has no test. `train_names()` returns None for a non-live change, so the code holds, but a test that ejects, then runs `resolve --continue`, and asserts the change stays ejected would pin it.

Theme: tests
Paths: tests/test_train.py
Cost: S
Value: med
Raised by: 279-train-resolver-fixes (correctness)
