VERDICT: PASS

The brief now says to cite only a command run in a shell. The refusal now has words for a cited file read that never ran. The gate was green, and the three tests I ran pass. The change is Tier 1 and its Approach names no end-to-end command, so the closest path I ran was its own tests.

## Notes
- **Brief:** `reviewer-behaviour.md` says in both places (the gate-record sentence and the `## Evidence` instruction) that a file read with the Read tool is no command and is named in prose, never as a `$ ` line.
- **Prompts:** no behaviour prompt part names the gate record. `prompts/fix.md` is the builder's prompt, so the intent's "same in the prompt part, if it does" doesn't apply.
- **Refusal:** `_reads_a_file()` matches a single `cat`, `head`, `tail` or `sed -n` of a file, and `evidence_problems()` appends `READ_NOT_RUN` to the existing "session never ran it" line.
  - The "never ran it" test is unchanged, so what passes is the same as before (244).
  - Compound, piped, bare `cat` and non-reader commands keep the old wording. `test_a_cited_file_read_never_run_says_so` asserts this, and 263's multi-line and latest-run handling is untouched.
- **Scope gap, not a finding:** the refusal wording applies to any file-reader command that never ran. The code doesn't check that the session read the path with Read, which the Approach said the record could confirm. Pinned wording like "if you read it with Read" hedges this, so I accept it.
- **Pins:** the tests pin both the brief and the refusal text. `test_factory_depth.py` is updated to the new gate-record wording.
- **checks.md:** none exists for this change.
- **Not run:** the full suite, since the gate record covers it.

## Evidence
$ uv run --group dev pytest tests/test_evidence_record.py::test_a_cited_file_read_never_run_says_so tests/test_evidence_record.py::test_the_behaviour_brief_cites_only_what_ran_in_a_shell tests/test_evidence_record.py::test_a_cited_part_of_a_call_counts_as_run -q -p no:xdist
