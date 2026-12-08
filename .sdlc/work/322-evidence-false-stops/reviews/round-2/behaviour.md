VERDICT: PASS

## Notes

**End-to-end path.** I judged 313's real round-3 behaviour reply against its record with this build's `evidence_problems()`. It returned no problems and the record's bytes were unchanged.

**Refused runs, from stream to record to verdict**, run in scratch repos of my own:

| Case | Result | Mend cause |
|---|---|---|
| Green run, then two refusals | no problem | none |
| Every run refused | stops with the new refusal wording | `refused` |
| Every run refused, and another call printed its `$ ` line (last round's code finding) | stops with the new refusal wording | `refused` |
| Every run refused, cited with a leading `cd` home | stops with the new refusal wording | `refused` |
| Command never ran | "the session never ran it" | `never-run` |
| Home-led citation, command ran only after a move away with no reset line | "the session never ran it" | `never-run` |

**Kept changes.** The rework made all four. The code fix behaves as described in the third row above. The three test cases are in `tests/test_evidence_record.py`, and the selected tests passed (10 passed). I did not repeat the builder's mutant runs.

**checks.md.** The change has none, so there is no check to predict. There is no `decisions.md` either.

**Whole suite.** I did not run it. The round-2 gate record shows `./check.sh` passing with exit 0.

## Evidence

$ uv run --quiet --with python-frontmatter --with pyyaml python "$TMPDIR/beh322/judge313.py" <path-to-clone>
$ uv run --quiet --with python-frontmatter --with pyyaml python "$TMPDIR/beh322/refused.py" <path-to-clone>
$ cd <path-to-clone> && uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "a_refus or only_refused or started_with_no_exit or never_rewrites or cd_home_after or cd_into_the_worktree or cd_elsewhere or response_of_its_own or mend_markers"
