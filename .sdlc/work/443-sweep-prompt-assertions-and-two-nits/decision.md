DECISION: READY

**Why:** The one reviewer (code) gave PASS, and the behaviour reviewer raised nothing against the build. All three outcomes have code and a test that would fail without it. The sweep has `test_a_slug_never_reaches_a_swept_assertion` and a scan test proved able to fail. `MACHINE.md` is checked by a test that renders its quotes from the code's own helpers. `run_mode()` has an agreement test across `status`, `status --json` and the board, plus a no-copy check. The gate record is `GATE: PASS`. D2 and D3 are ticked and honest: the work is preventive cleanup, not a fix.

**Open items:** none. The round's only nit is the `test_prompt_paths.py:23` scan limit, carried below.

**Decisions to confirm:**
- SETTLED: D1: The intent's constraint that `status` output stays as it is today rules out a second signal for "non-factory `runs/`". `plan.md` and `test_status_json_and_the_board_read_mode_as_status_does` show the one rule, `runs/` present or absent, is tested in both states across all three readers. This is a test-method call, not scope, policy or an interface.
- D4 and D5 are unticked behaviour-reviewer notes, not blocking lines and not defaults. They restate D3 and D1, so they need no separate line.

**For the person at ship:**
- Look first at `tests/factory_helpers.py` (`slug_holding()`, `unpathed()`), then `tests/test_prompt_paths.py`, then `run_mode()` in `scripts/sdlc.py` and its call in `scripts/board.py`. After that, check `plugins/factory/MACHINE.md` against the strings in the code.
- No published interface is touched (the intent's Contracts: none).

- IMPACT: none — the change tightens tests, corrects a factory doc's quotes, and replaces three copies of the `mode` rule with one helper. Nothing anyone receives changed.

**Undone items:**
- UNDONE: `test_no_prompt_assertion_guards_a_word_a_slug_can_hold` reads only a prompt a test names `prompt`, `prompts` or `told`. `seen` and `sent` also hold prompts in a few tests, but name other things in `test_machine.py` and `test_push.py`. Today no `seen`/`sent` prompt guard holds a word a slug could hold. → nit: tests/test_prompt_paths.py: Widen the exposed-guard scan to prompts held under other names {tests S low}
- UNDONE: `test_land.py`'s own copy of `factory.py` (`factory_landing`) is out of `slug_holding()`'s reach. Its one guard a slug could hold, `moved` (a 40-hex commit id on a land-review prompt, which carries no path), is left as it is. → dropped: that prompt carries no path, so a slug can't reach it, and the guard can't go red from a slug today.
