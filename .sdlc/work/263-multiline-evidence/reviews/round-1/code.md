VERDICT: PASS

I found no Critical or Required problems. I did not run the gate or any test myself; I relied on `build/round-1.gate.md`, which records `GATE: PASS`.

Intent.md has no numbered requirements, so I checked each Outcome bullet against the diff:

- **Multi-line cited commands:** `_still_open()` and `cited_commands()` read a citation on through an open quote or heredoc. `test_a_multi_line_citation_reads_as_it_ran` covers a multi-line command the record holds (accepted) and one it doesn't (refused).
- **Latest run wins:** `_expected_run()` and `_part_run()` now compare a whole run and a telling part run by position in the record. `test_the_latest_run_wins_whole_or_part` covers a later green `fix && X` clearing an earlier red `X`, the reverse order, and a masked or piped part never outranking a whole run.
- **Pipes:** `_pipefail()`, `_piped()` and `_part_exit()` refuse a bare `X | tail` with the new wording. They accept a pipe after an unconditional `set -o pipefail`, and refuse the ambiguous forms (`a || set -o pipefail`, `+o`, a piped `set`, an `echo`ed `set`). `test_a_piped_part_says_how_to_cite_it` covers these.
- **Agent briefs:** `builder.md`, `resolver.md` and `reviewer-behaviour.md` each gained the multi-line sentence, and a test pins its wording.

D1 (the open default that reads `set -o pipefail` as making every stage's exit tell) is reasonable and the code follows it.

## Notes
- NIT: plugins/factory/agents/reviewer-behaviour.md:98: the inserted sentence left the line well over the wrapping the file uses, and the next sentence now starts mid-line. Rewrap that paragraph. {style S low}
- NIT: plugins/factory/scripts/factory.py:2288: under `set -o pipefail`, a non-zero call exit is read as the cited stage's exit even if another stage caused it. Say so in `_part_exit()`'s docstring. {docs S low}
- Done well: the tests pin both directions (accepted when the record holds it, refused when it doesn't). They also cover the edge cases around quotes, heredocs and `pipefail` scoping.
- Ran no tests or commands of my own; I read the gate record.
