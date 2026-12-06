VERDICT: PASS

I found no failures. The change adds `register` and `seed_drafts` to the board's state, and the tests that exercise them pass.

The spec names no standalone end-to-end command. Its Verification needs a live board and a paid spec-writer run, so I ran the closest path the change's own tests exercise: the register, seed-card, `status --all`, shared-name and board read-only tests. I did not start the board or `/sdlc-factory:build`.

## Notes
- **Gate:** the gate record for round 1 shows `GATE: PASS`, with `./check.sh` exiting 0 on build `cf1f17a45a6f7458`. I did not run the gate again.
- **Named tests:** 39 passed. They cover the register matching `next_up()`, the nit rows and seed-folder cards, the shared-name pin, the read-only board, and `/file` staying inside an open change's folder. A further 190 board tests passed, with 29 skipped; the skips are not named.
- **R2 text:** `status --all` still prints in its usual format.
- **`checks.md`:** the change has no `checks.md`, so there are no acceptance checks to read.
- **Browser test:** `test_board_browser.py` was not run. It skips when Playwright's Chromium is missing.
- **Live board and paid run:** the two person-only checks in the spec's Verification were not run: the live board with the drawer click, and the spec-writer card with `seed --discard`.

## Evidence
$ cat .sdlc/work/287-board-shows-the-register/build/round-1.gate.md
$ uv run --group dev pytest -q tests/test_board.py tests/test_modules.py tests/test_sdlc.py -k "register or seed or shared_name or carry_their_entry or writes_nothing or never_leaves or seeds_view" -n auto
$ uv run --quiet --script scripts/sdlc.py status --all
$ uv run --group dev pytest -q tests/test_board.py -k "page or state" -n auto
