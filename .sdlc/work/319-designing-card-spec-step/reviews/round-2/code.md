VERDICT: PASS

## Notes

All four kept changes are made, and so is the nit handed to the builder:

- **Revision:** `spec_running()` now reads a revision as running from the `(person, revise)` line in `decisions.md`. Case 022 uses the real shape (one session id with its cost row, the revise line written after the draft). Cases 027 and 028 cover a returned revision and a stale one.
- **Upgraded run:** `_spec_progress()` returns None once `runs/step.md` exists, and `test_an_upgraded_runs_spec_keeps_its_paused_track` covers it running and with its draft in.
- **Next step:** a `spec` card now says to wait or to answer the draft, never `/sdlc:spec`.
- **`seed_draft()`:** it now calls `spec_running()`.

- NIT: scripts/board.py:569: `_progress()`'s docstring still says the track comes from `runs/step.md` or a first build, and doesn't mention the spec step {docs S low}
- NIT: scripts/board.py:660: D1's default says the `--recheck` gap (the card reads `waiting on you: spec draft` while a recheck runs) is stated in `_spec_progress()`'s docstring, and it isn't; add that sentence {docs S low}
- NIT: scripts/factory_records.py:1828: `seed_draft()`'s docstring still says `state` follows "the rule `specifying()` applies to a change", but running now comes from `spec_running()`, and `specifying()` never reads a revision; drop that clause {docs S low}

**One limit of the revision rule:** if a revision's session fails without rewriting the draft, the card reads running until `AGENT_TIMEOUT` passes. The card's next step already says to rerun `/sdlc-factory:spec NNN` if the session ended, and a first draft that dies without a cost row behaves the same way.

**Done well:** the running rule now lives in one function, shared by change cards and seed cards. The upgrade test compares the whole progress dict before and after the spec-writer's records, so any drift in that track would fail it.

**What I ran:** `git status`, `git diff`, and in the foreground `test_a_designing_card_shows_its_spec_step` and `test_an_upgraded_runs_spec_keeps_its_paused_track` (3 passed). The round-2 gate record is PASS (`./check.sh`, exit 0). I did not run the gate or the whole suite.
