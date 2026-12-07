All 14 requirements (R1–R14) are built and left uncommitted, with `HEAD` still at `65a6a712`. The full gate passes: 4813 passed, 30 skipped, and both plugin validations pass.

**What changed for the person:**
- **Build's question can hold a change.** When a change or seed waits on others, the dialog's first answer is `yes, hold until 288 and 290 land` and `yes` is second. Holding opens the change, sets its `depends_on:`, writes `runs/held.md` and starts no builder.
- **`start` proposes what to wait on.** Besides reading `depends_on:`, it lists any open change whose diff touches a file the intent or spec names. A bare filename only counts when exactly one tracked file has that name, so `README.md` or `SKILL.md` proposes nothing.
- **Status and the board show the wait.** A waiting change gets `· waits on 288` on its line. A held one also shows `→ waits on 288 to land, then /sdlc-factory:build 008`, which becomes `→ /sdlc-factory:build 008` once that change closes. It stays in Planned or Designing, never Needs you.
- **The new `hold` command** refuses, writing nothing, under autopilot, for no such change, for a change a builder has already started, for an empty `--on`, for the change itself, and for an id that no longer waits (it says to run `start` again).

**Slices, in order:** dependency reading in `start` (R1, R9), the overlap proposal (R2), the question and preview (R3–R5), the `hold` command (R6, R7), the held seed (R8), core's shared rule and `status` (R10–R12), the board (R13), then the build skill and docs (R14).

**Tests added and what they prove:**
- `tests/test_factory.py` (new, 18 tests) covers R1–R7 and R9: what `start` waits on, what it proposes, the four question forms, the preview, and `hold`'s edits and refusals.
- `tests/test_factory_seed.py`: R8, a held seed opens at `design` with `depends_on:`, `runs/held.md` and no builder session.
- `tests/test_modules.py`: R10, core and factory read the same five cases (open, shipped-not-closed, closed, dropped, unknown) the same way; R11, the `runs/held.md` reader is one pinned copy.
- `tests/test_sdlc.py`: R12, the status lines before and after the dependency closes.
- `tests/test_board.py`: R13, the card's next step and column, plus a `held` row in the precedence table.

Every new test failed first for the expected reason. The R3–R5 tests passed on their first run because that code went in with slice 1, so I ran them against `HEAD`'s `factory.py`: all three failed, then I restored the new file.

**Existing tests I edited:**
- `test_status_records_only_gain_keys` lists the keys `status` adds to a record, so it now includes `waits_on` and `held`.
- `held.md` joined the module test's record-name list, and `waiting_on`/`held_step` joined its list of rules that must stay in `sdlc.py`.

**`plan.md`** was written before the code and updated after. It now records:
- `named_paths()` takes the list of tracked files rather than the repo root.
- `held_question()` does the clause, the answer order and the cut in one function.
- A shared `held_step()` in `sdlc.py` gives the next-step text to both `status` and the board.
- The board sets each card's wait after all cards are read (`_mark_waits()`).

Nothing was left in `notes.md`.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_factory.py tests/test_factory_seed.py tests/test_modules.py tests/test_board.py tests/test_sdlc.py tests/test_skills.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 291
