VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:1244: the new "as a running patch round is" sits inside a sentence that sends the change back to `/sdlc-factory:build NNN` so a patch round can build it, but a running round is something to wait for. A short separate sentence ("A running patch round gives the same signal and is waited for") would be clearer. {docs S low}

**Done well**

- The factory README now matches the code on all the new behaviour: the running round's signal (word for word), kept lines clearing only on a done round, those lines being offered again after a stopped round, and a put-back change's unreviewed patch paths.
- `docs/REFERENCE.md` quotes `status`'s new Landing line as `_close_line()` and `patching_step()` produce it.
- `docs/CONTRIBUTING.md` says where the lifecycle is declared and what to fill in when adding a state, so `AGENTS.md` doesn't need to repeat it.

**What I read**

- `intent.md` (partly, as the output was cut), `spec.md` (the first 140 lines), `plan.md` and `checks.md`.
- The diff of `docs/`, `plugins/` and `scripts/`. I didn't read the test diffs; I only checked that `RECORDS`, `READERS` and `PASSES_ON` exist in `tests/test_patch_lifecycle.py`.
- `AGENTS.md`, plus targeted searches and section reads of `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`. I didn't read these four docs end to end.
- The only `CLAUDE.md` or `AGENTS.md` above a changed path is the root `AGENTS.md`; nothing in it is made false.
- Commands: `git status`, `git diff`, `grep`, `sed` and `find`. I didn't run the gate or any tests.
