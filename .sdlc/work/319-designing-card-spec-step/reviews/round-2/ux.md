VERDICT: PASS

- PREEXISTING: scripts/board.py:1009: an upgraded factory run at `stage: plan` (`STEP: spec`, paused build track) still says `next: /sdlc:spec`, which points the person to draft the spec by hand although the factory run is the one drafting it

## Notes

**Kept changes, all made:**
- **Revision reads running:** `spec_running()` now also reads running from a `(person, revise)` line that is newer than the draft. Case `022-spec-revising` uses one session id with its cost row, and `027` and `028` cover the returned and stale revisions. This covers both the code and the behaviour finding.
- **Upgraded run keeps its track:** `_spec_progress()` returns None once `runs/step.md` exists, and a test covers it both running and with the draft in.
- **Next line:** a `spec` track now says to wait while it runs, or to answer in the factory's session once the draft is in. Tests pin both strings.

**Read:**
- Both round-2 screenshots.
- `intent.md`, `decisions.md` and the round-2 gate record (PASS, exit 0).
- The changed parts of `scripts/board.py` and `scripts/factory_records.py`, and the spec tests in `tests/test_board.py`.
- The relevant lines of `board.html` and the factory's spec and build skills.

**Not visible:**
- The waiting card (016) is below the fold at 1280×800. At 390px only Needs you is in view, so neither Designing card shows there.
- I judged `waiting on you: spec draft` from the `STEP_WORDS` and `.step.paused` code and from the tests.
- The revising, stale and returned states were judged from code and tests.

**Smaller findings:**
1. `/sdlc-factory:build` also drafts a Tier 2's spec. In that case the next line names a `/sdlc-factory:spec NNN` session that was never started. "The factory session that is drafting it" would fit both.
2. If a revision's session fails without rewriting the draft, the card keeps reading `running` until `AGENT_TIMEOUT`. The "if its session ended" wording gives the person a way out.
3. D1 assumes the recheck gap is stated in `_spec_progress()`'s docstring, but I don't see it there.

**Done well:** the running card (015) reads clearly at a glance. It shows `now: spec`, the elapsed time with `running`, and a next line that says to wait rather than start a second draft. It uses the same step styling and wording as the build and landing tracks.
