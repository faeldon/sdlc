# 608 — Grilling marks a question that needs a spike: build round 1

All twelve requirements are built and nothing is committed. The full gate passed: ruff, the format check, the whole suite on the remote gate (run 51945441858) and plugin validation. The four `checks.md` checks pass through `accept`.

## Slices built

1. **The reader.** `spike_marks(text)` sits beside `SPIKE_HEADING` and touches no file. It finds `(needs a spike: …)` bullets outside a code fence, in any letter case, with `-` or `*`. It handles parentheses inside the tag, bullets continued on indented lines, and a tag that never closes, which still counts as a mark. It also finds each `## From a spike, <day>` heading, using a regex built from `SPIKE_HEADING` itself. A spike heading answers only the marks above it in the same seed's notes, up to the previous `# ` heading. The idea skill's template gains the marked bullet (R1–R3).
2. **`seed`.** A new `notes_by_seed()` reads each seed's filed notes on its own, and `seeds_notes()` now returns its texts. `seed` gives `spikes` (R4) and `spike_offer`; when it offers, it exits 0 and writes nothing (R5). It goes on with `--without-spike`, when the lead's folder already exists, or when every mark is answered (R6). With the register on GitHub issues it adds a warning for each mark instead of offering (R7).
3. **`start` and the question.** `start` gives `spikes` (`findings`, `unanswered`), read from the same `notes.md` that `shown` hashes. The short question, `details` and the preview name the spike findings, and the short question names each mark left unanswered, all through one helper, `spike_days()`. With no spike in the notes, all three are unchanged byte for byte (R8).
4. **Prose.**
   - `grill.md` gets the round rule, the rule for what Step 3 files, and the stop for a question that decides whether to file at all (R1, R10).
   - `seed.md` S1 gets the offer paragraph (R9).
   - The comments above `SEED_NOTES` and `FILED_NOTES` now say what the script reads in the notes.
   - REFERENCE.md and the factory README describe the mark, the offer and `--without-spike` (R11).
   - `NOTES_CODE` gains `spike_marks`, `notes_by_seed`, `seed_question` and `seed_short`.

## Tests added, and each requirement's broken run

- **R2:** `test_the_grilling_template_holds_one_spike_mark`. I broke the reader's tag to `(needs spike:` and the test failed with `assert (0 == 1)`.
- **R3:** `test_spike_marks_reads_the_shapes_a_model_writes` (15 cases, `portable`) and `test_spike_marks_reads_a_spikes_own_section` (the spike test file, `portable`).
  - With the code that marks a mark answered setting False instead, `[answered]`, `[two spikes]` and the `spike_section()` round trip failed.
  - With the `*` bullet and case-insensitivity removed from the tag regex, `[any case]` and `[star]` failed.
- **R4:** `test_seed_lists_each_seeds_spike_marks`. With every mark attributed to the lead, `[marked]` failed.
- **R5:** `test_seed_offers_a_spike_and_writes_nothing`. With the offer disabled, it failed on `[] == [{…}]`.
- **R6:** `test_seed_goes_on_past_a_mark`.
  - With `without_spike` ignored, `[without]` and `[held]` failed.
  - With the folder check dropped, `[held]` failed alone.
  - `[answered]` rests on the R3 answered break above.
- **R7:** `test_seed_on_issues_warns_rather_than_offers`. With the issues guard dropped, it failed on `spike_offer`.
- **R8:** `test_the_seed_question_names_what_the_notes_hold`. With the `details` clause emptied it failed on that clause, and with the unanswered `⚠ ` line skipped it failed on that line. `test_the_seed_question_shows_the_notes` passes unchanged.
- **R11:** `test_nothing_else_names_the_notes` failed on its assertion, naming the four new names, before I added them to `NOTES_CODE`. The docs half is a `checks.md` check.
- **R1, R9, R10, and R11's docs:** `checks.md` sections, so no broken run is needed. All four pass.
- **R12:** the full gate, green.

Every break was undone with Edit. Both test files pass in full (174 tests), and a grep of the diff shows none of the breaks left.

## Changes from the plan

- **`argument-hint`:** the build skill's `argument-hint` does not name `--without-spike`. Adding it took `SKILL.md` 52 bytes past its budget, so `seed.md` names the flag in prose instead.
- **S1's code block:** left as it was, because `test_the_build_skill_runs_the_same_commands` pins it.
- **`spike_days()`:** one small helper the plan didn't list.

`plan.md` records all three.

## `notes.md`

- [ ] Naming `--without-spike` in the build skill's `argument-hint` needs a cut elsewhere in that `SKILL.md`.

## Docs that restate the change

I searched for every doc mention of `seed`'s flags (`git grep -- --discard`) and its output keys (`git grep offered_nits`, `nits_beyond`). The README's list of writes before a WAIT needs no change, since `--without-spike` writes what `seed` always wrote. No doc lists the output keys.

- DECISION: [default] Leave `--without-spike` out of the build skill's `argument-hint`, named only in `seed.md` and the docs? Going ahead with that unless told otherwise.
  - OPTION: leave it out — the skill stays under its byte budget; someone reading the hint won't see the flag
  - OPTION: name it and cut ~60 bytes elsewhere in `SKILL.md` — the flag is visible; this means editing unrelated skill prose in this change
  - WHY: the spec doesn't ask for the hint, and a cut elsewhere is outside this change's scope
- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 608
$ uv run --quiet --script scripts/sdlc.py accept 608 > /dev/null
$ uv run --quiet --script scripts/sdlc.py vet
```
