VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/evidence.py:796: a call holding one command and a comment (`# probe\npython3 x`, `python3 x # run it`, `python3 x\n# done`) cited as `python3 x` still reads "the session never ran it", for both the builder and the behaviour check. `command_parts()` now returns the one part `python3 x`, but `_part_run()` skips any call with fewer than two parts (`if len(parts) < 2`), and the whole-call match still compares the text with the comment in it. The intent's Outcome says `# probe\npython3 x` has the part `python3 x`, and its Problem is that such a citation reads as never run. Let a lone part whose text differs from the call's stripped command be matched, and add an `evidence_problems()` test for a single command under a comment line.

## Notes

- **`checks.md`:** the change folder has none, so there are no acceptance checks to assess.
- **End-to-end path:** the Approach names no command. I ran the closest one, `evidence_problems()` through the tests' `_parted` helper, on commented calls from a scratch directory.
  - A heredoc after a comment line reads as run.
  - A `cd wt && python3 x` chain after a comment line reads as run.
  - The three single-command shapes above do not. The new tests miss this because their `evidence_problems()` case uses a two-part chain.
- **Gate:** `build/round-1.gate.md` records PASS with `Scope: round`. The three comment-splitting tests also pass here.
- **Something that counted before and no longer does (not raised as a CHANGE):**
  - In `a; # c\nb`, the base branch counted a citation of `a`; now the whole call is one part, so it reads as never run.
  - `cd wt && # go\npython3 x` does the same to `cd wt`.
  - Both now behave as they would with no comment, which matches the Outcome's wording, and the new test asserts the first. The fix would be to stop these leaving an empty part, which is close to the blank-line follow-up in `notes.md`.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_comment_ends_at_its_newline tests/test_evidence_record.py::test_a_command_after_a_comment_line_counts_as_run tests/test_evidence_record.py::test_a_call_splits_into_its_parts
$ uv run --group dev python <tmp>/tmp.kT3lhAkGhz/probe356.py
$ uv run --group dev python <tmp>/tmp.kT3lhAkGhz/cmp356.py <tmp>/tmp.kT3lhAkGhz/base/evidence_base.py
