Both readers now treat a reviewer's or approver's default as built when it names a builder default the build already follows. On 594's and 588's ledgers, `ask --answered` now says `ship` where it said `rebuild`. The new tests fail without the rule and pass with it, and the full check passed (ruff, the suite, plugin validation).

## Slices built

1. **`factory.py`**: a new helper, `echoes_followed_builder()`, beside `unbuilt_answers()`. A kept or confirmed default raised by a role other than the builder now counts as built when:
   - its text names at least one `D<m>` that is a builder-raised `default`;
   - every builder line it names was settled by the approver, or decided kept or confirmed (any ` @ <version>` dropped);
   - a superseded builder line is followed to the line that replaced it.

   It only applies to lines read as `kept`. If the reviewer line's own answer changed, it still reads `changed`. The docstring says this.
2. **`scripts/run_records.py`**: the same rule in core's copy, `unbuilt()`, as `_echoes_followed_builder()`. `tests/test_modules.py` requires the two copies to agree, and without this the board and `status` would disagree with `ask`.

## Tests added
- `test_a_reviewer_default_echoing_a_followed_builder_line_is_built[594|588]`: the real ledgers, taken from each `Close` commit's parent and trimmed. `unbuilt_answers()` returns nothing and `cmd_ask` says `next: ship`.
- `test_only_an_echo_of_a_followed_builder_default_reads_built`: lines that still read unbuilt:
  - D3 and D4 name no line;
  - D5 names a builder line answered with an alternative;
  - D6 names another reviewer's line;
  - D7's own answer changed;
  - D12 names a builder line still open;
  - D13 names one followed builder line and one changed one.

  D10, which names a superseded builder line, reads built.
- `test_core_reads_an_echoed_builder_default_as_the_factory_does`: core's copy matches the factory's on all three fixtures, with and without the records ledger.

## Proving the tests can fail
Each break was undone with Edit and the tests reran green.
- **The rule itself:** with `and False` on the new `continue` in `unbuilt_answers()`, all three factory tests failed on their assertions (D2 for 594 and D3 for 588 came back `kept`).
- **"Every named builder line":** with `all(` changed to `any(` in `echoes_followed_builder()`, the cases test failed (D13 dropped).
- **Following a superseded line:** with the `while` loop disabled, the cases test failed (D10 came back `kept`).
- **Builder lines only:** with the `source.startswith("builder")` check removed, the cases test failed (D6 dropped).
- **Core's copy:** with `all` changed to `any` in `_echoes_followed_builder()`, the pin test failed on the `cases` fixture (D13).

## Docs
- `plugins/factory/skills/decide/SKILL.md`: the `rebuild` paragraph now says a default naming a followed builder default is built with it.
- `plugins/factory/README.md`: the decide entry says the same.

The patch-round section (around line 1028) is left alone: its wording was already loose about the builder's own defaults and is still true.

No `plan.md` and no `notes.md`.

- DECISION: [default: spec] A reviewer default naming a builder line whose answer changed reads unbuilt, even after that changed answer was built. Going ahead with this unless told otherwise.
  - OPTION: unbuilt — follows the Outcome ("names one whose answer changed what was built, reads as today"). Confirming the reviewer's restatement of the old default conflicts with the new answer, so a builder should look.
  - OPTION: built once the builder line is built — follows the Approach's "or one built after its raise"; fewer patch rounds, but it can hide a reviewer line that contradicts the person's answer.
  - WHY: the Outcome and the Approach disagree here, and the Outcome is the safer reading.
- DECISION: [default: spec] A reviewer default naming a builder line that is still open reads `kept`, as today. Going ahead with this unless told otherwise.
  - OPTION: kept — only kept, confirmed or settled builder lines count, as the Outcome lists; `ask` says `decide` while any line is open anyway.
  - OPTION: built — the code already is the open default; but the person's later answer could change it.
  - WHY: the Outcome names only decided or settled builder lines.

- UNTESTABLE: none

## Evidence

`uv run --group dev pytest -q tests/test_factory_decisions.py -k echo`: 3 failed on their assertions before the code, then passed. `uv run --group dev pytest -q tests/test_modules.py -k echoed`: failed on the 594 assertion before core's copy, then passed. `uv run --group dev pytest -q tests/test_modules.py tests/test_factory_decisions.py -k "echo or unbuilt or built or slow_gate or look_fix"`: 21 passed. `ruff format --check` and `ruff check` on the four touched Python files: clean. `factory.py check 649` (full gate, run locally because the remote mirror's Actions budget is spent): ended `✔ Validation passed`, the last step of `check.sh`; the only warning was the plugin's missing icon. To find each place that restates the rule: `git grep -n -i "kept default\|reviewer's default\|kept reviewer\|unbuilt"` across the skills, the READMEs and `docs/`, and `git grep -n "unbuilt_answers"` in `tests/`, which found core's pinned copy.
