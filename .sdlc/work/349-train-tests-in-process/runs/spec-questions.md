
**Answered from the code:**

- *Can every step be reached in-process by monkeypatching `factory._sdlc` and the loop's step runner, or does `_run_loop()` need a seam?* Yes, by monkeypatching, and no seam is needed. `_run_loop()` calls `_run_one` (landing.py:3652), and `_run_retried()` calls `_run_group` (3612, 3619). Both are looked up in `landing`'s globals at each call, and `_stubbed_loop()` (test_train.py:2349) already replaces them. Every `_sdlc` caller looks it up on `factory` at call time too.
- *What module state must a test reset between in-process steps?*
  - Empty before each call: `sdlc._TRUNKS` (569), `sdlc._MAIN_ROOTS` (911), `sdlc._TRACKERS` (7013), and `board._HISTORY` / `retro._READERS` when loaded.
  - Saved and put back around each call: `factory.LOOP_MARKERS` (4894), which `take_markers()` fills, plus `os.environ` (close pops `LOCK_HELD_ENV` from it, closing.py:955), `sys.argv`, the working directory and the streams.
  - Required clear, refused otherwise: `factory._GIT_MEMO` (518) and `closing._LOCK_DEPTH` (112).

  An `ast` test keeps that list complete as caches are added (R5).
- *Which tests are the boundary set, by name, and does any already exist?* Ten tests, named under Design. Nine already exist, with the same purposes. The only new one is the parity test, `test_in_process_sdlc_answers_as_the_script_does`. These files didn't yet assert the agent-marker part of the boundary (only `test_autopilot.py`'s 228 test did); R9 adds it to `test_train_run_records_each_step`.

**Left for you:**

- **Is a timing outcome a requirement or your measurement?** I put both timing targets in Verification as yours. Under `-n auto` the numbers depend on machine load, so as a gate check they could go red for reasons outside the change. If you want an unattended timing check anyway, it would need a generous bound and a single-worker run (about 40 minutes serial for the two files), and it could still fail on a busy machine.
- **Does the 20s bound cover the boundary set?** The killed-loop tests and the uv handoff test start real `uv` and `factory.py` processes on purpose, and may well take over 20s alone; they weren't timed for this spec. If the bound covers them, it can only be met by changing what they prove. My reading is that the bound applies to the in-process tests and the boundary set is reported but exempt. Say if you mean otherwise.
- **The cancel test.** I kept `test_train_run_cancels_between_steps` fully real, as the intent names "a cancel from another process". It could run its steps in-process and still prove that, since the cancel comes from the stand-in `claude`'s own child process. That makes it faster, but it would no longer prove that the step in flight is a separate process. I recommend keeping it real; switching it is a one-line change to `REAL_PROCESS_TESTS` and its marker.
