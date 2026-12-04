VERDICT: PASS

## Notes

**What I reviewed this round:** the reworked paths: `AGENTS.md`, `plugins/factory/scripts/landing.py`, `plugins/factory/scripts/run_state.py`, and the test changes for them in `tests/test_land.py` and `tests/test_factory_loop.py`. I checked the kept change and the nit handed to the builder.

**The kept change was made.** In `AGENTS.md`, "The factory" paragraph now lists, after the `uncarried()` clause, "an ESCALATE with no reason the script reads (`NO_REASON`, `unreasoned()`; a `- ESCALATED:` line in one pair of backticks is read unwrapped, `unwrapped()`, copied in `factory_records.py` and pinned)". That covers both parts of the request.

**The handed nit was made.** `landing.py`'s `_ship_args()` now builds `--add={p}` and `--leave={p}` as one argument each. argparse splits a joined value only at the first `=`, so a path that starts with `-` or contains `=` reaches `sdlc.py ship` as one value and is never read as an option. The new test, `test_land_leaves_a_stray_whose_name_starts_with_a_dash`, failed before the fix with `argument --leave: expected one argument`. It now commits and lists `-x.lock` in `left`, which shows the landing fails closed before the fix and works after it.

**Security of the rework:**
- **`_ship_args()`** still runs before `_set_impact` and before `stamp_shipped`. With strays and no snapshot it refuses through `_land_refused` (`UNSNAPPED`), which is fail-closed. The rerun-after-failed-commit branch gets the same guard.
- **The folder prefix** still ends in a trailing slash, so a sibling folder can't pass as the change's own.
- **`STATE_FILES`** is exactly `.sdlc/last-id` and is pinned to `sdlc.py`'s list.
- **Commands** are still built as lists, with no shell anywhere.
- **`unreasoned()`** strips whitespace before matching `RECONSIDER`. A trailing space can now only turn a stop into `done` when a real RECONSIDER section is there, and that section is something the person still sees. This is the safe direction, and it matches `reconsider_section()`.

**Gate:** the record `build/round-2.gate.md` is green (`./check.sh`, exit 0). I didn't run it myself.

**Done well:** the fix to the nit is covered by a regression test that was watched failing first, and the comment in the code says why the path is joined to its flag.
