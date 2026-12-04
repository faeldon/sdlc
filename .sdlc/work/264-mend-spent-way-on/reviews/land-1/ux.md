VERDICT: PASS

## Notes

I read both screenshots, the 006 stopped.md fixture, the stop wording in `scripts/sdlc.py` (`FACTORY_STOP_NEEDS`, `mend_running`) and the reask passages in the build skill. I did not read `factory.py`, `landing.py` or the land skill, and I did not read the 390px screenshot. I couldn't check the board at phone width, so reach there is unchecked. The change is mostly CLI and records, and the board is the only visual surface it touches.

- **Task:** The way on for a spent mend is now `reask`, then `hand`. The person is asked before a fresh session, which is a paid run, and `ship` is named as the last way.
- **States:** The board card for 006 says "stopped: rerun to ask an agent again", and its next line gives both `/sdlc-factory:build 006` and `/sdlc:ship 006`. This matches the 006 fixture's `STOPPED: mend`, whose text says what a rerun does and when to ship instead.
- **States not shown:** The screenshots show no card for a `reask` or `hand` stop. I judged those from the strings: "rerun to ask an agent afresh" and "ship it by hand". Both are plain, imperative and in the person's terms.
- **Words:** "Ask an agent again" (a mend) and "ask an agent afresh" (a reask) differ by one word, and a person may not see which is the paid run. The question the rerun asks does name the paid fresh session, so this is minor.
- **Positive:** `rerun` is no longer named where it can't clear the cause. Each stop now says what happens next and offers `ship` as a way out. The in-progress state "now: mending builder" is also visible on the card.
