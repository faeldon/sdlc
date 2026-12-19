VERDICT: PASS

## Notes

This landing round introduces nothing Critical or High. It changes nothing that rounds 1–3 passed. The only new content is the replayed conflict resolution in four files.

**The replayed resolution (`runs/land-resolution`, `runs/land-resolved`: `scripts/board.html`, `scripts/board.py`, `scripts/factory_records.py`, `tests/test_board.py`)**
- I diffed each recorded resolved blob against its main-side blob. The result is main's file plus this change's own lines, with nothing else added or dropped:
  - `board.html`: `e984388d` → `86841019` adds 6 lines, all this change's own.
  - `board.py`: main's 455 changes (`_mark_waits(changes, now)`, `_waited_since()`, the `weight` on machine waits, the `register()` docstring) are kept. This change's lines sit on top: `LAND_AT`, `LAND_LABEL` and `LAND_OPEN` lose `fix`, and `unbuilt_row()` and the patch branches of `next_action()` are added.
  - `factory_records.py`: the diff against `d09130b2` is exactly 456's `unbuilt()`, `patch_reading()` and their pinned regexes.
- **Board output (the trust boundary).** The new row's text and hover come from `decisions.md` question text, which a model wrote and is untrusted. They reach the DOM only through `row.textContent` and `h()`'s `setAttribute("title", …)`. The board still has no `innerHTML`, `insertAdjacentHTML` or `outerHTML` sink. This keeps the board's rule that every node is built with `textContent`, so there is no XSS on the `127.0.0.1` page.
- **Core's reading.** `factory_records.unbuilt()` and `patch_reading()` count a directed, answered, ask, done or stop record only while the records ledger vouches for it, and with no ledger they count none. If anything goes wrong, the change reads as Needs you, never Ready. `cli_status` now passes the ledger from `_ledger_dir(home)`. `_built_after_raise()` builds its path only from `fullmatch(r"builder round (\d+)")`, so the path can't leave `build/`.
- **Autopilot's hold (R27, D5).** It is still in place after the rebase: `land_batch()` holds any change with an `unbuilt` signal (`autopilot.py:1355`). `cmd_patch`, `cmd_patch_verdicts` and the patch task still refuse under autopilot with `NO_PATCH_AUTOPILOT`.

**Medium (carried from rounds 2 and 3, not raised as a CHANGE)**
- **A running patch round gives no landing signal.** `unbuilt_signals()` (`landing.py:1214`) flags only a stopped round. Autopilot can't start a patch round, but a run that begins while the person's round is still running wouldn't hold that change.
  - Fix: give a running round an `unbuilt` signal, or have `land-check` leave it out.
- **`cmd_patch()` still writes `UNTRACKED:` lines without refusing a file name that holds a newline.** Such a name makes the ask record unreadable, which leads to the `KeyError` from round 3's nit. That nit is already recorded, so I haven't repeated it.

**Low**
- R28 trusts a `- BUILT: D<n>` line written after the raise in the same round's report. A builder that correctly guessed the ledger's next id could make an answer count as built too early. The person accepted this trust in D9, and I noted it in round 3.

**What I checked and ran**
- I read `intent.md`, `decisions.md` (D1–D9, R1), my round-3 review, `runs/land-resolution`, `runs/land-resolved`, and the `land-2` gate record: `./check.sh` at `b95a55cc`, PASS.
- I read the diffs against `d09130b2` for `scripts/board.html`, `scripts/board.py`, `scripts/sdlc.py`, `scripts/factory_records.py` and `tests/test_board.py`, and checked `unbuilt_signals()` and the autopilot hold.
- I ran, with `SDLC_CPUS=1` and no workers: `uv run --group dev pytest -q -p no:randomly tests/test_board.py -k "unbuilt or open_ended" tests/test_autopilot.py::test_autopilot_holds_a_change_with_an_unbuilt_signal tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does`. It printed `5 passed, 572 deselected`, and pytest exited 0 (read from `${pipestatus[1]}`).
- I did not run the gate.
