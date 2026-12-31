VERDICT: PASS

## Notes

The spec names no command for a person to run, so I ran the closest path, which is the change's own end-to-end tests. They cover a landing that stops after the push and is then run again, the `finish` step, `status`, archiving a closed issue, and the kept note on an unread bug. They cover all three ways of landing, one test per way.

I did not run `checks.md`'s command. I read it and expect it to return 0. It has one check, R15, "The docs say a landing finishes its closes". It is six `grep` lines over `plugins/factory/README.md`, the land skill's `resume.md` and `docs/REFERENCE.md`. I ran the same patterns as a read-only look at the text: the README, `resume.md` and REFERENCE phrases are all present. The README's old "kept in the train's state from" phrase is absent, which the check requires.

The landing's conflict resolution was one list entry in `tests/test_stage_lifecycle.py`. It keeps both sides, and `tests/test_stage_lifecycle.py` passed in the resolver's own run (52 passed).

## Evidence

The gate record `build/land-1.gate.md` is `GATE: PASS` (`./check.sh --remote`, exit 0, tree unchanged). I did not run the gate again. I ran 308 named tests with `-n 2`. They came from `tests/test_train.py`, `tests/test_status.py`, `tests/test_archive.py`, `tests/test_land_pr.py`, `tests/test_land_direct_train.py`, `tests/test_train_loop.py` and `tests/test_direct_landing.py`. I picked them with `-k "finish or unfinished or landed or archive or fixes_unknown or closed"`. All 308 passed.
