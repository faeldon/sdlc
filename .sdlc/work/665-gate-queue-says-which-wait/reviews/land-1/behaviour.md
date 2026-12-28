VERDICT: PASS

## Notes
- **`## The docs name each kind of wait`** (the only check in `checks.md`): I expect it to pass. I ran the same twelve `grep -qF` tests as separate commands, which did not run the check itself. `cores booked`, `behind`, `deciding` and `fallback` are each present in `plugins/factory/MACHINE.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`. All twelve printed `ok`.
- The spec's three open questions are all marked resolved in the intent. `decisions.md` holds no unanswered decision.
- I did not run the gate, `./check.sh` or the whole suite.

## Evidence
- **Gate record:** `build/round-2.gate.md` says `GATE: PASS` (`./check.sh --round`, scope round, exit 0). `build/land-1.gate.md` says `GATE: PASS` for the landing gate (`./check.sh --remote`, exit 0). I read both and did not rerun either.
- **End-to-end path:** the spec has no single command, so I ran the closest path the change's own tests exercise. These were `tests/test_gate_queue.py`, `tests/test_board.py` and `tests/test_hand_gate.py`, which cover the ticket's `wait` field, the `status` words and the board rows. Result: 968 passed, 87 skipped, with `-n 2`.
- **Check on `run_records.py`:** I imported it directly and called `wait_words`, and I also called `read_wait`.
  - `wait_words({"kind": "deciding"})` returns `deciding`.
  - `read_wait` rejects an unknown kind (`bogus`) and a `cpu-booked` wait that lacks its required facts, returning None. A ticket with an unknown kind therefore falls back to today's `cause` words, as the intent requires.
  - `WAIT_KINDS` holds 14 kinds: `behind`, `cpu-behind`, `cpu-booked`, `cpu-busy`, `cpu-stalled`, `deciding`, `mem-outside`, `mem-own`, `mem-unread`, `pool-full`, `room-full`, `short` and `turn-held`, plus `turn-kept`.
  - Calling `wait_words` directly on an unvalidated dict raises `KeyError`. The only caller, in `sdlc.py`, takes the wait from a ticket that `read_wait` has already validated, so this is not a finding.
- **Prior rounds:** the round-2 rework changed only `docs/REFERENCE.md`, in the Gate queue row description. The round-2 behaviour review found it matched what the earlier review asked for.
