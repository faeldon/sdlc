DECISION: READY

**Why:** Round 1 is all `VERDICT: PASS` (code, behaviour, ui, ux, docs), and the gate record reads `GATE: PASS`. The code reviewer found code and a test that would fail without it for each intent outcome:
- A decide after a mend is placed at the mended role's step (`_role_at()`, shared with `_mend_progress()`).
- A running `decided` or `direct` builder shows as current, with elapsed time and a `next` that says it is acting on the answer.
- A decide after a build shows as before.

The builder's answer is read from the session record the factory already keeps, as the intent allowed, so no new `step.md` record was added. The only findings are two low-value nits, both marked minor in `findings.md`.

**Open items:** none. There is no `notes.md` and no `decisions.md` for this change, so there are no open decisions, defaults or undone items. The two nits (F1 and F2) are minor and need no disposition.

**Decisions to confirm:** none.

- SHOWN: The reviewers saw no screenshot of the new card states (a track after a mend, or a `decided D<n>` or `directed` step). The behaviour check ran the board and factory-agent tests for them: 120 passed, 8 skipped. It did not run a live `factory.py agent` session, which is a paid run.
- SHOWN: The session glob moved into `run_records.py`, the shared reader, and a test pins the factory's session names to it. `status` also gains an `answering` mark, documented in `docs/REFERENCE.md`.

**For the person at ship:** Start with `scripts/board.py` (`_progress()`, `_role_at()`, `_open_ended()`, `_answer_progress()`). Then read `scripts/run_records.py` (`read_answer()`, `SESSION_GLOB`), `scripts/sdlc.py` (`answer_running()`, `answer_words()`, `next_action()`) and the `decided` field `cmd_agent` now writes in `factory.py`. No published interface was touched beyond the docs sentence in `docs/REFERENCE.md`.

- IMPACT: patch — the board and `status` show a more accurate track and `next` for factory cards. Nothing anyone holding the previous release has to do differently, and nothing new they can do.
