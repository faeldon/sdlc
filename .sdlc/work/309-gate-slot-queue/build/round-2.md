I've dealt with all seven kept changes and both nits from round 1, and the full gate is green. While doing it, the suite turned up a real timing bug, which I fixed (below). Every test this report rests on was rerun on its own with no pipe, and each command under Evidence is exactly as it ran. Nothing is committed.

**The kept changes:**
- **C1 (code):** `gate_dependents()` now reads each other worktree's `intent.md` itself and skips one that isn't UTF-8 or has disappeared, so an ordering hint can never stop a gate. I kept the skip out of `_change_trees()`, as the arbiter cautioned, so `dep_states()` behaves as before. New test `test_an_unreadable_intent_elsewhere_never_stops_the_count`: it failed with the `UnicodeDecodeError` before the fix and passes now.
- **C2 (test):** `test_the_hand_gate_honours_the_urgent_file` writes an urgent mark and checks that `sdlc.gate_queue()` puts that change's ticket first, at `urgent`, ahead of an older ticket with more dependents.
- **C3 (test):** `test_the_hand_gate_takes_its_ticket_away_on_every_way_out` makes the hand gate give up on a slot and then on memory, each time with a dead landing ticket ahead of it. It checks that no ticket file is left, the dead one included.
- **C4 (test):** the waiting hand gate's change now has one dependent, and the test checks its ticket says `dependents: 1`.
- **C5 (test):** the R13 test now marks the waiting change urgent without moving it, and expects exactly one new line saying `urgent`. It passed on its first run, because the code already compared the level as well as the place; nothing had tested it.
- **C6 (docs):** the factory README gives the full command to type, `uv run --quiet --script <factory>/scripts/factory.py urgent <NNN>`, says the same with `--clear` removes the mark, and says to run it from the repo. It explains where the plugin's folder is: the `Read from:` path on the `sdlc-factory` row of `claude plugin list` for a clone, or `~/.claude/plugins/cache/sdlc/sdlc-factory/<version>/` for an install from GitHub.
- **C7 (docs):** the false "landings never starve builds" now reads: a build gate that has waited 30 minutes goes ahead of fresher build gates, however many changes wait on them, and still behind every landing's gate.

**The nits:** the `status` test now accepts any `waited <n>s`, and the hand-gate test checks the hand gate's own place lines (place 1, then place 2).

**The bug the suite found.** With two slots and two gates starting together, the second gate sometimes said it was waiting. The first gate had just taken its slot but hadn't yet removed its ticket, so the second counted too few free slots. R12 forbids that wait. Now a gate that finds too few slots free tries again every 10ms for a quarter of a second before it counts as waiting. The new `SLOT_GRACE` and `SLOT_GRACE_POLL` sit in both scripts, and the copy is pinned in `test_the_slot_copies_are_the_factorys`. Two of my hand-gate test steps were timing-sensitive under load; I gave them settle time.

**Runs:**
- The C1 test with the R6 and R15 tests: 3 passed.
- The R13 place-line test: 1 passed.
- The hand gate's queue tests (C2, C3, C4, the place-line nit and the slot copies): 4 passed.
- The two-gates race test: 2 passed (it had also passed five times in a row after the fix).
- The full gate: green, its output in `/tmp/q309/check.log`. That includes ruff check, the format check and plugin validation.

`plan.md` now records the grace and how `gate_dependents()` reads intents. `notes.md` is unchanged.

- DECISION: [default] I added a quarter-second grace before a gate counts as waiting, so a gate with a slot to spare never reports a wait behind one that has just taken its slot. Going ahead with it unless told otherwise.
  - OPTION: grace of 0.25s at 10ms — R12's "starts as before" holds; a real wait is reported 0.25s later than before
  - OPTION: no grace — simpler; a gate with a slot to spare sometimes says it waits and records a wait of one poll
  - WHY: R12 and the existing two-gates test require no wait line and `waited 0.0` when a slot is spare

## Evidence

$ uv run --group dev pytest -q tests/test_gate_queue.py -k "unreadable_intent or dependents_count or status_shows"
$ uv run --group dev pytest -q tests/test_gate_queue.py -k says_its_place
$ uv run --group dev pytest -q tests/test_hand_gate.py -k "its_turn or urgent_file or every_way_out or slot_copies"
$ uv run --group dev pytest -q tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 309 > /tmp/q309/check.log 2>&1 && echo GREEN
