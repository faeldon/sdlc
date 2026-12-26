DECISION: READY

**Why:** Every reviewer returned PASS in round 1, and nothing is open. `## Architecture` is now 296 lines, down from 400, with no block over 20. The 400-line cap is unchanged. The edits to the scripts are docstring and comment text only, and the details the map dropped were moved into the docstrings it points at. The gate passed on both attempts, and the four test files that read AGENTS.md passed (330 tests). There is no `notes.md` and no `decisions.md`, so there are no undone items and no open decisions or defaults.

**Open items:** none. The two nits are filed in `findings.md` as `minor` and sit below the filing bar:
- `checks.md`: the check's `awk` runs in `RS=""` paragraph mode, so a blank line inside a code fence could make it under-count the longest block (test reviewer).
- `AGENTS.md`: *Releasing* has a bare line number, `closing._release_pr() (534)`, which was there before this change (docs reviewer).

**Decisions to confirm:** none.

- SHOWN: The intent's open question is still the person's call: retire seed 2026-12-23-15 (warn when open changes push the section past its cap) now that the map has about 100 lines of headroom? Retiring it is the person's choice, and this change doesn't decide it.
- SHOWN: Two reviewers did not confirm that every cut line was moved or already said at its pointer. The behaviour reviewer said it did not check the cut text against the original `## Architecture` text. The test reviewer said it did not check each cut line against its destination. Both did read the docstring additions and found them sound.
- SHOWN: The `checks.md` check (at most 310 lines, no block over 20) was run by the behaviour reviewer only as a measurement in its own shell: 296 lines, longest block 20, exit 0. The landing runs it through `accept`.
- PERSON: Run the `checks.md` check through `accept` at landing, then check that 561 lands with no patch round. That second part can't be tested before landing.

**For the person at ship:** Look first at the `AGENTS.md` diff, `## Architecture` only. `## Invariants the tests enforce` is untouched. Then skim the docstring additions in `sdlc.py` (`cmd_cases`, `cmd_seed`, `cmd_start`, `_step_deploy`, `_close_commit`, `adopt_proposal`, `cmd_setup_commit`, `cmd_drop`, `_passes_report`, `factory_enabled`), `closing.py`, `factory.py`, `retro.py`, `board.py` and `machine_pool.py`. In `_step_deploy` a comment became a docstring. No published interface changed.

- IMPACT: none — the contributor map and docstrings changed, and no behaviour, command, key or path.
