VERDICT: PASS

## Notes

**The two test changes kept last round are both done**
- **`--unit` (R9):** `test_another_unit_is_asked_again` covers what was asked. It asks again, refuses the run without the key with nothing pushed, and retitles the one pull request `Release reader 0.5.0`.
- **Tag only what the base holds:** `test_no_tag_names_a_commit_the_base_doesn_t_hold` reaches both refusals. It also covers a commit that is on the base only as a merge's second parent. Each case asserts that no tag was made, the local base didn't move and the record was kept.

**The rework has tests**
These would fail if the behaviour they name were reverted:
- the base branch in the key;
- the refusals for files that are only on the disk;
- the file check at the finish;
- `■ Release due` leaving out what a waiting release carries;
- a refused run listing no `--check` steps.

The file-check nit handed to the builder is done.

**Nits from round 1 that are still true**
- NIT: tests/test_release_pull_request.py:1011: the auto-merge-off wording, both `status`'s and the report's `then`, is never asserted {tests S low}
- NIT: tests/test_release_pull_request.py:932: the question's wording for several units, and for finishing when `git.push` leaves release out, is never compared {tests S low}
- NIT: tests/test_release_pull_request.py:833: `--check` on a closed pull request isn't compared with `_all()`, so a fetch or an object written in that state would go unseen {tests S low}

**`checks.md`, *The docs say release lands this way*** (read, not run)
I still expect it to pass on this tree and fail without the change. It writes nothing and joins lines before matching prose.

**The run**
- `build/round-2.gate.md` reads `GATE: PASS`, `Command: ./check.sh --round`, `Scope: round`, `Exit: 0`. The saved excerpt gives no test count.
- I ran `uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_release_pull_request.py -k "another_unit or no_tag_names or another_base or never_taken or other_files or said_due"`: 12 passed.
