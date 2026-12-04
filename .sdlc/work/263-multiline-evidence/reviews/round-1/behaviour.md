VERDICT: PASS

The end-to-end path (the evidence check reading a multi-line citation, the latest run, and a piped part) works. The new tests for each case pass. The gate record is green.

## Notes
- The spec has no `checks.md`, so no acceptance checks were read.
- The new tests cover the three outcomes. A multi-line `python3 -c` citation the record holds is accepted. A red `X` followed by a green `fix && X` is read by its latest run. A piped part is refused with the wording on how to cite it.
- I confirmed the prompt edits in `builder.md`, `resolver.md` and `reviewer-behaviour.md`. The pipe guidance was already in all three briefs. The new sentence covers multi-line commands.
- The `reviewer-behaviour.md` edit leaves one overlong line. It is cosmetic and not a CHANGE.
- Decision D1 (reading `set -o pipefail`) is an open default the builder took. It matches the intent's Outcome, so I raised nothing.

## Evidence
$ cat .sdlc/work/263-multiline-evidence/build/round-1.gate.md
$ uv run --group dev pytest tests/test_evidence_record.py::test_a_multi_line_citation_reads_as_it_ran tests/test_evidence_record.py::test_the_latest_run_wins_whole_or_part tests/test_evidence_record.py::test_a_piped_part_says_how_to_cite_it tests/test_evidence_record.py::test_the_evidence_prompts_ask_for_citations tests/test_evidence_record.py::test_a_cited_part_has_no_better_exit_than_the_call_s -q -p no:cacheprovider
