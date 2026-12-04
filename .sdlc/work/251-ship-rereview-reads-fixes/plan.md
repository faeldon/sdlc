---
id: 251
slug: ship-rereview-reads-fixes
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 251 — ship rereview reads fixes · plan

> Written after reading `scripts/sdlc.py`'s ship marker (`_write_ship_marker()`, `_mark_shipping()`,
> `shipping_of()`), `cli_findings`, `cli_preflight`, `_question_head()`, `ship_question()`,
> `cmd_ship_question()`, `changed_paths()`, `_risk_report()`, the ship skill and its tests.

## Files to change

- `scripts/sdlc.py`:
  - `_read_ship_marker()` (new), and `_write_ship_marker(root, change, step, reviews=None)`
    carrying an existing `reviews` over when none is given (R3).
  - `SHIP_ROUNDS = 3` beside `SHIP_STALE`.
  - `_content_keys()` (new): `git hash-object --stdin-paths`, with or without `-w`, path → id or
    None for a path that is no file; `_round_paths()` (new): the change's diff paths, both sides
    of a rename, its own `findings.md` left out (reuses `_diff_rows()`).
  - `review_rounds_of()` (new): the marker's rounds, `[]` when the last is `SHIP_STALE` old (R4).
  - `fix_scope()` (new): R5–R7's object; read-only git only (`rev-parse`, `hash-object` without
    `-w`, `cat-file --batch-check`, `cat-file blob`) (R8).
  - `record_review_round()` (new), called by `cli_findings` with `--shipping` (R1, R2, R6).
  - `question_rounds()` (new): `{"round", "no_important"}` for the question; `_question_head()`
    and `ship_question()` take `rounds`; `cmd_ship_question()` reads them itself (R10–R14).
  - `cli_preflight` gains `--fixes`, refused with `--question`/`--preview` and with the
    question-only flags; marks `review` with `--shipping` (R8, R9).
- `skills/ship/fresh.md`: run `preflight <NNN> --fixes --shipping` first; the `fixes` prompt; the
  `Fresh review: ran, on the fixes since round <n>` note line (R15).
- `skills/ship/SKILL.md`: Step 5's wound-down lead and `fix <ids> first`; Step 6's opening; kept
  within its 483-line budget (R15).
- `AGENTS.md`: *Updates* names the review rounds and the deep diff's blobs (R17).
- `docs/REFERENCE.md`: ship's question paragraph names the wound-down lead and the scoped re-review.
- Tests: `tests/test_ship_rounds.py` (new) for R1–R14 and R16; `tests/test_skills.py` (R15);
  `tests/test_modules.py` (R17); `tests/test_ship_marker.py`'s key-set assertion lets `findings`
  carry `reviews` (R1 makes it).

## Work order

1. Marker carries `reviews`; `record_review_round()` from `findings --shipping` (R1–R4).
2. `fix_scope()` and `preflight --fixes` (R5–R9), and `read` of a `fixes` round (R6).
3. The wound-down question (R10–R14) and the fresh line's reading (R16).
4. Skill, AGENTS.md and REFERENCE.md text (R15, R17).

## Tests

All in `tests/test_ship_rounds.py` unless said, each named as the spec names it:
R1 `test_findings_shipping_records_a_round_and_a_reread_is_the_same_round`; R2
`test_only_a_deep_diff_snapshots_its_paths`; R3 `test_findings_without_shipping_records_no_round`,
`test_other_shipping_steps_keep_the_review_rounds`; R4 `test_a_stale_review_round_starts_over_at_round_one`;
R5 `test_a_fix_inside_read_paths_gets_the_fix_diff_and_the_findings_it_answers`; R6
`test_a_fix_touching_an_unread_path_gets_a_full_review`; R7
`test_the_fix_scope_is_full_without_a_usable_last_round`; R8 `test_preflight_fixes_writes_nothing`;
R9 `test_preflight_fixes_is_refused_with_question_or_preview`; R10
`test_a_round_raising_only_nits_recommends_filing_them`; R11
`test_the_round_limit_recommends_filing_the_nits`; R12
`test_question_never_winds_down_past_an_important_or_without_rounds`; R13
`test_every_question_head_offers_two_to_four_options_yes_first`; R14
`test_the_question_command_reads_the_review_rounds_from_the_marker`; R15
`tests/test_skills.py::test_ship_s_fresh_review_reads_the_fix_diff_the_script_scopes`; R16
`test_a_fixes_round_note_counts_as_the_fresh_review_ran`; R17
`tests/test_modules.py::test_agents_md_names_every_state_write_and_factory_read`.

## Rollback

`git revert` undoes the code. Not covered: ship markers in a host's git common dir may hold a
`reviews` key, which the old code ignores (`shipping_of()` reads three keys) and `ship` removes;
blobs `findings --shipping` wrote on a deep diff are unreferenced and `git gc` prunes them. Nothing
to run.

## As built

- Each round also holds `key`, a SHA-1 of its paths' content ids (hashed without `-w`), so a
  reread is told from a new round on a diff that isn't deep too, where no `blobs` are kept.
- `--fixes`, `--question` and `--preview` refuse each other in one message
  (`… are separate outputs: run each on its own`), the old two-way one widened.
- Step 4 doesn't name the round: no command Step 4 runs prints it, and `findings`' output must
  stay the same with `--shipping` or without. The round shows in the wound-down question and in
  `preflight --fixes`' `round`.
