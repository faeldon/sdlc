VERDICT: PASS

## Notes
The spec names R15's check and no other. `checks.md` has one section, `## The docs say a landing finishes its closes`. I read it and did not run it.

I expect it to exit 0. I read each of the six greps against the text it targets:
- `plugins/factory/README.md:311` says "the train's next step is `finish`, before any other".
- `plugins/factory/README.md` no longer says the note is "kept in the train's state from…". The only "train's state" lines are 405, 605 and 1291, and none matches the phrase.
- `resume.md:26-28` says the same "next step is `finish`, before any other".
- `docs/REFERENCE.md:2505-2507` says "GitHub already closed, as a direct", "counts as archived only once it holds the landed text and labels", and "close writes the landed text and labels over it".

The wrapped lines would match too, because the regexes use `[[:space:]]+`.

I didn't run the whole suite. The gate record `build/round-1.gate.md` says PASS: `./check.sh --round --remote`, exit 0, tree unchanged.

## Evidence
I ran the tests that exercise the end-to-end path, with `SDLC_CPUS=2`. I chose them with `-k` on words like finish, landed and archive, so they cover the selected tests only.
- `tests/test_status.py`, `tests/test_archive.py` and `tests/test_train.py`, selected for finish, landed or closed: 31 passed.
- `tests/test_land_direct_train.py`, `tests/test_land_pr.py`, `tests/test_train_loop.py` and `tests/test_direct_landing.py`, selected for finish, killed, unknown, archive or landed: 44 passed, 1 skipped.

The finish tests exist for the landing ways R2 names: a direct landing, a pull-request landing and a local one. Each file carries tests named for `finish`.

I did not exercise `sdlc.py status` against a live repo with a landed, unfinished change. That reading rests on `tests/test_status.py` alone.
