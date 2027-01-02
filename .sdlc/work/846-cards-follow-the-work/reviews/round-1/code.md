VERDICT: PASS

## Notes

- NIT: scripts/board.html:1216: when a draft's lead has gone, `holds` is `[]`, which is truthy in JS, so `held.join(", ") || d.seed` puts the gone lead's id in the card's number. The ids still open in the draft aren't shown, so the card's number is the one seed that has left, right above the line saying it left. The node test `test_a_seed_card_names_each_seed_that_has_gone` pins this on purpose. A clearer card would show the ids that haven't gone (`ids` minus `gone`) and fall back to the lead only when none are left. {robustness S med}
- NIT: scripts/sdlc.py:19061: `status`'s ready list reads `patch` only for a put-back change. The board reads it for every factory change (`card_reading`). So a `shipped` change with a recorded stop that `put_back()` calls false (branch tip moved, no `Close`) could show as Building or Ready on the board but Needs you in `status`. I'm not sure that case can happen: it needs a landing that stopped at `shipped` while the branch tip isn't the landing's commit. A cell in `tests/land_fix_cells.py` for it would settle it. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:15175: with `drafts` given, a non-opened folder that `seed_draft()` keeps with empty `ids` is now passed over. Before, the lead's own folder with a different group refused. It's an edge case (an `entry.md` with no entries), and today's behaviour is arguably better. {robustness S low}
- What's done well:
  - `land_fix()` is pure and checks "in flight" first. R3's rules map one to one onto its three branches.
  - R6's table is a single fixture (`tests/land_fix_cells.py`) shared by the board and `status` tests, so the two readers are held to the same cells.
  - Old records read as "order unknown", which shows Needs you.
  - `seed_drafts()` keeps every card when there is no standing, and the board takes the standing from the `next_up()` reading it already makes, with no new read.
  - The R14 test stubs the base-branch read to raise, so it can't pass by accident.
- The builder's three defaults (D1–D3) are reasonable and fit R6, R7 and R12. I raise no decision against them.
- What I checked:
  - I read the intent, spec, decisions, `checks.md`, the round-1 report and gate record (PASS, `Scope: round`), and the diff of `scripts/sdlc.py`, `run_records.py`, `board.py`, `board.html`, `factory.py` and `landing.py`.
  - I read the diffs of the new tests in `test_land.py`, `test_land_checks.py`, `test_patch_lifecycle.py` and the seed and board tests.
- What I ran:
  - `uv run --group dev pytest -q -p no:xdist tests/test_factory_seed.py -k "846 or gone or retired or lone_lead or taken"`, plus `tests/test_board.py::test_a_seed_card_follows_the_registers_standing` and `tests/test_land_checks.py::test_an_accept_attempt_redacts_by_the_config_its_caller_holds`: 14 passed.
  - I didn't run the gate or any `checks.md` section.
