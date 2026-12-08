VERDICT: PASS

## Notes

Every requirement has a test that would fail without it. R6 is the exception by design: it pins wording that must stay the same, so it passes without the change but fails if one of those stops is reworded.

| Req | Test | What it proves |
|---|---|---|
| R1 | `test_kept_at_landing_reads_the_newest_answered_round` | Drop-only, later pass, empty newer round, unread arbitration, and the offer reading back through `read_fix_words()` |
| R2 | `test_a_fix_after_a_kept_round_counts_as_tried` | Both directions, plus an earlier round that kept nothing |
| R3 | `test_land_check_signals_or_excludes_a_kept_change`, `test_every_signal_has_a_kind` | The exact signal and exclusion wording, and `clear` false |
| R4 | `test_land_shown_offers_the_kept_lines` | The preview block, and its absence with no kept round |
| R5 | `test_a_kept_landing_round_points_back_to_the_factory` | Both reasons, word for word |
| R6 | `test_only_a_kept_change_goes_back_to_the_factory` | Each listed stop. The second conflict is checked by reading `cmd_resolve`'s source line. The unvouched case exercises the gate record only; the accept record shares that branch |
| R7 | `test_a_kept_change_lands_through_a_fix_at_its_next_landing` | Eject, `land-check`, fix, gate, a full review in a new round, then landing |
| R8 | `test_a_landing_fix_is_said_in_the_commit` | Paragraph position, trailers unchanged, never twice, nothing added for a fix already made |
| R9, R10 | `test_land_sends_a_kept_change_back_to_its_builder` | The skill's phrases, one WAIT, and the README |

- **Open default D1:** R7's first train is begun by the person. A kept change whose first landing approved itself (`by=auto`) still stops at close after its fix. The build recorded this in `decisions.md`, and I haven't raised it again.
- **Checks:** the change has no `checks.md`.
- **Gate:** `build/round-1.gate.md` records PASS, `./check.sh` exit 0. The lines it keeps don't include a pytest count.
- **Run:** I ran the ten new or extended tests by name with `uv run --group dev pytest`: 10 passed. The tree was unchanged afterwards.

- NIT: tests/test_land.py:5043: every kept line in the new tests comes from `behaviour`, so no test shows `kept_at_landing()` reading a change kept from another reviewer, or from two at once, with each `<role>:` prefix in the offer {tests S low}
- NIT: tests/test_land.py:5068: no case has `land-10` beside `land-9`, so sorting the round folders by name instead of number would still pass {tests S low}
- NIT: plugins/factory/scripts/landing.py:2199: if `_say_fixed` fails after `_amend_record` has succeeded, a rerun of `land-fix --commit` finds nothing changed and takes the already-made path, so the paragraph is never added; no test covers that failure {robustness S low}
