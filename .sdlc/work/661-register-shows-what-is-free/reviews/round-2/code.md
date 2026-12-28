VERDICT: PASS

The change kept last round is made. In `scripts/board.html:1349`, the Not taken filter now says "nothing free to start: All shows what holds each open seed" when open seeds exist and every one is held. The "no open seeds" text is kept for an empty register. `anyOpen` also counts waiting seeds. `test_not_taken_says_nothing_is_free_when_every_seed_is_held` in `tests/test_board.py` pins both messages. I didn't run it.

## Notes
- The rework touched only `docs/REFERENCE.md`, `scripts/board.html` and `tests/test_board.py`. Nothing in the reworked code raised anything new, and I didn't re-review the rest of the change.
- I read the gate record only as far as the file listing (`build/round-2.gate.md` is there). I didn't open its result or test count.
- Done well: the empty-state test covers both the held-seeds case and the empty-register case.
