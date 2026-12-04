All 19 requirements of the 245 spec are built and tested, and the full gate passes in a gate slot: 4327 passed, 30 skipped, exit 0. Nothing is committed and HEAD is still `a9d3dbd`.

## What it does now

- **The board reloads `sdlc.py` along with `board.py` (part A, R1–R2).** When any script in `scripts/` changes, the next request loads a fresh `sdlc.py` and the `board.py` that it binds, and serves the two together. If either won't load, the board keeps serving the pair it had and `reload_error` names the file and says to restart the board. Before this, the board loaded the new `board.py` on the old `sdlc.py`, which is what made every card error.
- **A ship run by hand shows as shipping (part B, R3–R10).** Ship's steps (`base`, `resolve`, `preflight`, `accept`, `findings`) now take `--shipping`. With it they write a marker file for the change in the git common dir, recording the step; without it they write nothing, so the factory's calls are unaffected. `ship` deletes the marker, and one left by a dead ship stops counting after 3 hours.
  - While a ship runs, the card sits under Landing with `shipping: <step>`.
  - It moves to Needs you only while ship's question is open, needing `answer ship's question`. A problem still comes first.
  - `status` places the change the same way and adds `· shipping: <step>` to its line.
  - The ship skill passes the flag on every one of those calls, in `SKILL.md` and `conflict.md`, and runs `preflight <NNN> --shipping` before a fix answer edits anything.
- **The board shows an autopilot run (part C, R11–R18).** The board reads autopilot's state file and run lock without ever creating either. The lock is tried only when the state file exists.
  - While the run holds the lock, a red border and a band at the top show:
    - hours used and left, and cost against its cap
    - review debt and change risk against their limits
    - the current wave
    - counts of changes opened, built, landed and parked
    - the number of calls waiting for review, linked to `escalations.md`
  - After the run, the band says when it ended and why, linked to `summary.md`, for 24 hours. A run whose loop died with no end written shows as interrupted.
  - A state file that won't read becomes a quiet line in the band, never a card's problem.
  - A new route, `/autopilot?file=escalations|summary`, serves only those two files, and only for a run id shaped like a timestamp.
  - Cards autopilot opened get an `autopilot` mark.
- **Policy and docs (R19).** `AGENTS.md` now lists the ship marker as a third write made with no WAIT, beside the update cache and the CI cache, and lists autopilot's state, run lock and report folder among what core reads of the factory. A test pins both. `docs/REFERENCE.md` (*The board*) and `board.py`'s docstring are updated.

## Changes to existing tests
- The old reload test now copies the whole `scripts/` folder, since a reload now loads `sdlc.py` too. Its check that a half-written `board.py`'s error does not say "restart" is reversed, because R2 has every reload error say "restart the board".
- The ship skill's length limit goes from 480 to 483 lines (see the decision below).
- `status`'s list of keys it adds now includes `shipping`.

## Where the build differs from the spec's design
The autopilot lock name lives in `factory_records.py` with the state file's name, not in `board.py` next to the train's lock name as the design sketched. R13 puts the copies there, and a test pins them there. The other differences are listed in `plan.md`. `notes.md` has nothing in it.

- UNTESTABLE: none

- DECISION: [default] Raise the ship skill's line budget from 480 to 483 for the `--shipping` sentence, which every ship run reads. Going ahead with 483 unless told otherwise.
  - OPTION: 483 — the marking rule stays in `SKILL.md`, where every run reads it; the budget rises by 3
  - OPTION: keep 480 by moving the sentence to a side file — the budget holds; a rule every run needs would sit in a file only some runs read
  - WHY: the budget test's own note says a clause that binds every run stays in `SKILL.md` and raises the budget, as 210's did

## Evidence

$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 245 > /tmp/sdlc245/check.out 2>&1; echo "exit: $?"
exit: 0

$ grep -nE "passed|failed|error" /tmp/sdlc245/check.out | head -10
1:All checks passed!
67:4327 passed, 30 skipped in 296.31s (0:04:56)
115:✔ Validation passed
155:✔ Validation passed
exit: 0

$ set -o pipefail; uv run --group dev pytest -q -n 4 tests/test_ship_marker.py tests/test_board.py tests/test_modules.py tests/test_skills.py 2>&1 | tail -1; echo "exit: $?"
939 passed, 29 skipped in 39.00s
exit: 0

$ uv run --group dev pytest -q tests/test_board.py -k "on_disk or reloaded_with or wont_load_keeps" (before `_Live` changed)
FAILED tests/test_board.py::test_the_running_board_serves_board_py_as_it_is_on_disk
FAILED tests/test_board.py::test_a_changed_sdlc_py_is_reloaded_with_the_board
FAILED tests/test_board.py::test_an_sdlc_py_that_wont_load_keeps_the_old_pair_and_says_restart
3 failed, 325 deselected in 8.47s
exit: 1

$ uv run --group dev pytest -q tests/test_ship_marker.py (with `_write_ship_marker` and ship's unlink blanked)
19 failed in 4.81s
exit: 1

$ uv run --group dev pytest -q tests/test_board.py -k "autopilot" (before the band was built)
13 failed, 377 deselected in 4.11s
exit: 1

$ uv run --group dev pytest -q tests/test_modules.py -k "bands_figures or agents_md_names" (before the copies and the AGENTS.md edit)
4 failed, 53 deselected in 0.13s
exit: 1

$ uv run --group dev pytest -q tests/test_skills.py -k ship_marks (before the skill edits)
1 failed, 501 deselected in 0.18s
exit: 1

$ uv run --group dev ruff check . --output-format concise 2>&1 | tail -3
All checks passed!
exit: 0

$ git status --short; git log --oneline -1
 M AGENTS.md
 M docs/REFERENCE.md
 M scripts/board.html
 M scripts/board.py
 M scripts/factory_records.py
 M scripts/sdlc.py
 M skills/ship/SKILL.md
 M skills/ship/conflict.md
 M tests/test_board.py
 M tests/test_modules.py
 M tests/test_skills.py
?? .sdlc/work/245-board-shows-what-runs/
?? tests/test_ship_marker.py
a9d3dbd File 2026-12-04-11
exit: 0
