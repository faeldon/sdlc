VERDICT: PASS

Every requirement R1–R11 has a test that would fail without it. The gate record (`build/round-1.gate.md`) reads `GATE: PASS`, with `./check.sh` exiting 0. I read that record and ran no tests myself. It gave no pass count in the text I searched.

## Notes

- **R1:** `test_every_shared_name_is_the_factorys` now covers the two regexes through `RECORD_NAMES`. `test_reconsider_section_is_the_factorys` is parametrised over the three fixtures the spec asks for (with the section, without, and followed by another `## ` heading). It compares core's copy to the factory's output.
- **R2:** `test_requirements_are_read_from_their_section_alone` covers 19 items, plain `1.`/`2.` items, an `R5` mentioned in Design, list markers and `**`, and a spec with no section.
- **R3:** `test_spec_counts_reads_a_runs_records` covers the following.
  - `R7` named untestable in two builder reports counts once.
  - `UNTESTABLE` lines in a gate record are not read.
  - Revisions are counted.
  - A `D<n>` reason line is excluded from `said`.
  - A hand folder gives `draft` None and `escalate` False.
  - A `show` that raises gives None, so it never raises.
- **R4:** `test_spec_line_counts_what_failed` covers the host case and field order, `model=hand`, and `unknown`. It also covers uncited ids (`D3`, `R99`, a revise id), drift counts and ids, and the omitted fields.
- **R5:** `test_close_writes_the_spec_line` asserts the line follows `Sdlc-Runtime:`, and that a Tier 1 and a dropped change get none. `test_a_spec_line_that_fails_never_stops_close` asserts close succeeds and coverage ends ` spec=failed`.
- **R6, R7:** the no-text and round-trip tests are sound. The Rework test proves `spec_edits` is unchanged with the new line present.
- **R8:** `test_history_gives_what_close_would_have` asserts the history row equals the trailer row. That equality is a strong check, not just a count.
- **R9, R10:** `test_spec_figures_by_group` covers each figure's own `n` and its null case, `where`, `missing_because`, a Tier 1 change being absent, and `_lean_out`. `test_the_report_shows_spec_figures` covers both the paragraph and the no-Tier-2 sentence.
- **R11:** covered by the existing `test_every_fixed_term_has_an_entry`.
- **Checks:** there is no `checks.md` in the change folder, so there is nothing to judge.
- **Nits:**
  - NIT: tests/test_retro.py: `test_spec_figures_by_group` leaves the `0` and `21+` bands unasserted; only the `1-5` and `11-20` bands are checked. {tests S low}
  - NIT: tests/test_archive.py: `_tier2_shipped` rewrites the intent by string surgery, which is brittle if the intent template changes. {tests S low}
