- KEPT: code: C1: .sdlc/round-tests.py:604: a change to guide/review.md, guide/process.md or agents/reviewer.md no longer selects tests/test_feature_map.py, which scans those files through a helper's root parameter; resolve that parameter from its callers or add the file to ALWAYS, with a test on this repo
- KEPT: code: C2: .sdlc/round-tests.py:617: a listing of a folder joined with an unread part, or of a loop name over a tuple of folders or over iterdir(), misses files it really lists; widen all three shapes and add them to LISTERS
- KEPT: code: C3: .sdlc/round-tests.py:743: a test that reads script source through a listing is dropped on a prose-only or loose-comment edit; count it as a source reader, run source readers for loose comments too, test both, and update PROSE_CAP and D1's figure
- KEPT: test: C4: tests/test_round_tests.py:935: the R14 "bound" assertion can't fail, since the old docstring already holds "bounded reach"; assert text only the new docstring has
- KEPT: test: C5: tests/test_round_tests.py:700: R3 has no positive case for rglob from ROOT, iterdir, os.listdir, os.scandir, Path(...), joinpath() or a ROOT imported from a tests/ helper; add them
- KEPT: test: C6: tests/test_round_tests.py:302: R8's removal of nested docstrings is untested; add a method or nested-function docstring edit that must not pick a caller's test
- KEPT: test: C7: tests/test_round_tests.py:325: R9 has no case for getsource, getsourcelines, getcomments, get_docstring or read_bytes, nor for those names appearing only in a docstring or comment; add them
- KEPT: test: C8: tests/test_round_tests.py:360: R11's inspect.getdoc branch is untested; add a script case that reads it
- KEPT: test: C9: tests/test_round_tests.py:369: R10 has no case for a "#"-led line inside a module docstring, so dropping the owner guard in _touched() fails nothing; add one that picks tests/test_by_file.py
- KEPT: behaviour: C10: .sdlc/round-tests.py:772: a comment-only edit inside parking.py's park_text no longer selects tests/test_factory_agent.py, whose test_mend_causes_decide_nothing scans every factory script; select the tests that list and read a changed script's folder, and add a test

## Notes

**What I ran**
- I read `intent.md`, `spec.md`, `plan.md`, the selector, the test diff, the old selector at `HEAD` and `build/round-1.gate.md`. The gate is recorded green: `./round-check.sh`, round scope, exit 0. I didn't run the gate or any `checks.md` command.
- I loaded the selector read-only with `python -I -B` and called it directly:
  - **C1:** for all three paths, neither the name match nor `lists()` picks `tests/test_feature_map.py`. The old selector matched on the parent folder's name.
  - **C2:** `lists()` returned False for all three shapes.
  - **C3:** `reads_doc()` returned False where `lists()` returned True.
  - **C10:** a prose-only `park_text` change picks 18 files, without `test_factory_agent.py` or `test_evidence_record.py`.
- I settled C4 to C9 by reading the tests and the old docstring. I didn't mutate any code.

**Overlap**
- C10 is a concrete case of C3, and one fix should answer both. `test_no_old_rules_remain` in `tests/test_evidence_record.py` is dropped the same way.

**Unsure**
- **C2:** I didn't find a current test in this repo that uses one of the three shapes. I kept it because the intent says the selector widens on doubt, and a loop over literal folders is a listing R3 should read.
- **C2, first shape:** spec R3 calls a folder built on a value it can't read a scratch folder, while the code lists the known base instead. The rework should settle which is meant for a path that starts at `ROOT`.
- **Possible related gap, not one of the changes:** `tests/test_surface.py:379` lists through `sdlc.PLUGIN_DIR`, which `_folders()` appears to treat as scratch. Calling `lists()` on that file with a matching path would settle it.

**A mistake of mine**
- One of my commands began with a stray `cat` that waited on stdin, so it moved to the background. I stopped only that `cat`, by its process id, after confirming it came from my own command. The rest of the command then finished normally.
