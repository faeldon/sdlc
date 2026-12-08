VERDICT: CHANGES

- CHANGE: .sdlc/round-tests.py:201: the caller match misses a chained attribute such as `sdlc.closing.cmd_close` (only an attribute whose receiver is a bare name counts). After breaking `_inherit_lock` in `scripts/closing.py`, the selector picks neither `tests/test_cleanup.py` nor `tests/test_push.py`, which call `cmd_close` and fail (18 failures). R11b says a test naming a caller is selected, and D2's default still selects a test that reads the caller in code. The scripts use the same form (`sdlc.factory_records.pipeline_counts` in `scripts/retro.py`), so those caller edges are dropped too. Count every attribute in a chain rooted at a module-level name, and pin it with a test in `tests/test_round_tests.py`.

## Notes

**What worked end to end.** I used a scratch clone whose base branch holds this change, with a scratch change `900-reopen-drafts`.
- With no code edits, `factory.py gate 900` ran `./round-check.sh`, reported `scope: round` and passed. Its record carried `Scope: round`.
- With the broken helper, the same gate went red (64 failed, 1818 passed, 1 skipped). Other picked tests caught that break, so this example is not a green miss. A break covered only by the dropped files would pass the round.
- The six test files the spec's Verification names passed (573 tests).
- The suite's result for this round is the gate record `build/round-1.gate.md`, which is green.

**The 60-second target, for the person at landing.** The one-line edit to `scripts/closing.py` picked 22 test files, and its round gate took 267.7 s. That is not a widening path, so the intent's "under 60 s for a typical round" did not hold here. The spec leaves this timing to the person, so I haven't raised it as a change. Fixing the CHANGE above will pick more files, not fewer.

**Doc edits also pick widely.** A one-line edit to `docs/PROCESS.md` picked 45 test files, because rule (f) matches the parent folder name `docs`. That follows the spec as written.

**A related gap I did not test by breaking code.** A script function called on a local or fixture receiver (not a module-level name) is also invisible to the caller match. D2 describes its risk as only "a caller named inside a string", which understates this.

**checks.md.** The change folder has none, so there are no acceptance checks to assess.

**One slip on my side.** A slow probe of mine passed its timeout and the harness moved it to the background. I stopped it with `pkill`, reran a faster version in the foreground, and rest nothing on the stopped run. The worktree's `git status` showed only the change's own files afterwards.

## Evidence

$ cd <path-to-clone>/.claude/worktrees/321-fast-round-gate && uv run --group dev pytest -q -n 4 -p no:cacheprovider tests/test_round_tests.py tests/test_factory_gate.py tests/test_hand_gate.py tests/test_retro.py tests/test_config_resolution.py tests/test_factory_docs.py
$ cd <tmp>/tmp.mIs1I3pcwe/repo && git diff --stat && SDLC_CHANGED=scripts/closing.py SDLC_FORK=main uv run --quiet --script .sdlc/round-tests.py
$ cd <tmp>/tmp.mIs1I3pcwe/repo && uv run --quiet --group dev pytest -q -n 4 -p no:cacheprovider --tb=no tests/test_cleanup.py tests/test_push.py
$ cd <tmp>/tmp.mIs1I3pcwe/repo && git checkout -q scripts/closing.py && uv run --quiet --script plugins/factory/scripts/factory.py gate 900
