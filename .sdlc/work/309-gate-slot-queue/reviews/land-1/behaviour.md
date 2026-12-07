VERDICT: PASS

The gate queue works as the spec describes on the rebased change. I found nothing the conflict resolution in `tests/test_board.py` broke: both the 303 and 309 tests pass.

I ran it in a scratch repo with `gate_jobs` at 1, one gate holding the slot and four waiting (three factory `check`s and one hand `gate`):

- **Order:** change 003 ranked first, with two waiting on it (one through `depends_on:`, one through a `held.md` with 303's `APPROVES:` line). After `factory.py urgent 005`, change 005 moved ahead of it. The gates then ran 005, 003, 002 and 006 (the hand gate), the order `status` showed.
- **Place lines:** each waiter, the hand gate included, printed its waiting line and then a new place line as its place or level changed.
- **`status` and the board:** both listed the same queue in the same order. With nothing waiting, `status` had no `Gate queue` section and `/state.json` gave `[]`.
- **`urgent`:** it left the main checkout and 005's worktree clean, refused an id with no change, and `--clear` emptied the mark.
- **Cleanup:** no ticket files were left.

## Notes

- **Acceptance checks:** the change folder has no `checks.md`, so there are none to predict.
- **Suite:** `build/land-1.gate.md` is green. I ran only the queue and hand gate test files and three named tests (111 passed).
- **Not run end to end:** a real `gate --land` needs a landing round. Its priority over builds rests on the named tests, as do the no pre-emption, dead ticket, memory pressure and autopilot refusal rules.
- **Board page:** I checked `/state.json` but did not render the strip in a browser.
- **Hand gate without the factory:** in a scratch repo that did not enable `sdlc-factory`, the hand gate took no slot and joined no queue. The code comment says it shares slots only while the factory is enabled, so I enabled it for the runs above.
- **Fast checks:** when the other checks finished almost at once, a waiter skipped some intermediate place lines. With one-second checks, every change of place printed.

## Evidence

$ sh /tmp/behaviour309land.de3VmB/e2e.sh "$PWD" /tmp/behaviour309land.de3VmB/final
$ uv run --group dev pytest -q tests/test_gate_queue.py tests/test_hand_gate.py tests/test_board.py::test_the_board_shows_the_gate_queue tests/test_board.py::test_an_approving_hold_names_its_run_on_status_and_the_board tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other
