The second gate attempt failed on one test, `tests/test_train.py::test_train_run_stops_at_a_refused_push`. This change caused it, and I fixed it in the test alone. The full gate passed after the fix. I ran no git command, and the work is uncommitted.

# 685 — patch round 3

## Why it failed

`build/land-1.gate.md` attempt 2, on the build carrying round 2's fix, has one failure out of 1218 tests.

The test (147 R4) checks that a close whose push is refused has still landed the change, and stops the train with close's own words, `/sdlc:publish`. It got its refused push from an `origin` pointing at a path that doesn't exist, with `git.push = ["close"]`. Under R8 that is an unreadable remote with the push on, which close now refuses before its merge, so nothing landed. This is the same on-purpose change R15 made to `test_push`'s `test_a_refused_push_never_fails_the_close`.

## What I changed

Only how the test makes the push refused. `origin` is now a real bare repo holding `main`, whose `pre-receive` hook refuses every push. The close reads the remote fine, lands, and its push is refused, so the test checks what it always did: the change landed, `Close 001-aa` is on `main`, and the train stopped at `close` with `/sdlc:publish` in its way on. I changed no code, so no requirement, impact or call changes.

- FIXED: tests/test_train.py::test_train_run_stops_at_a_refused_push

## Proof

The landing gate's attempt 2 is the broken run: the test went red on its `/sdlc:publish` assertion, because close refused the unreadable remote before landing. After the change the test passes.

I searched the tests for another close or release against a remote that can't be read with the push on. The only hits are 681's and this change's own `test_base_pull.py`, `test_retro_hosts.py` and `test_update.py`, none of which closes with a push.

## Decisions

- No new decisions.

- UNTESTABLE: none
- PERSON: one real close in this repo after an empty commit is pushed to `origin/main` from another clone. `/sdlc:close --check` should show `pull.state: behind` with a refusal pointing to `/sdlc:ship`, and after ship the close should land and push with no `push_failed`. The maintainer runs it.

## Evidence

- `build/land-1.gate.md` attempt 2 (build `ffc6feac`): `1 failed, 1216 passed, 1 skipped`. The failure is `test_train_run_stops_at_a_refused_push`; its `reason` is `couldn't read origin: … close pushes main there, so it lands once it can be read. Nothing has landed`.
- `pytest tests/test_train.py::test_train_run_stops_at_a_refused_push` after the change: 1 passed.
- `git grep` for `no-such-remote`, `nowhere.git` and `does-not-exist` in `tests/`: no other close or release with a push against an unreadable remote.
- `ruff check tests` and `ruff format --check tests`: clean.
- `factory.py check 685`: static tests 8 passed, remote gate run 52677358497 passed, and `claude plugin validate` printed `✔ Validation passed`.
