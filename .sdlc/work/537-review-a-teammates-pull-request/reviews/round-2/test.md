VERDICT: PASS

## Notes

- NIT: scripts/pull_review.py:90: `_WHERE_RE` takes `**Where:**` but not `**Where**:`, a shape the reviewer lines do accept (`**Fresh review**:`). Such a finding silently loses its line comment and goes into the body with the `Where` line as plain text {robustness S low}
- NIT: tests/test_pull_request.py:379: R2's set of write flags misses `--field`, `--raw-field` and `--method=…`, so `reviewed()` could write with one unnoticed {tests S low}

**Kept changes:** all eight are made, and both nits handed to the builder are done.

| Kept change | What now covers it |
|---|---|
| Stale doc lines carry no text | `test_the_docs_reviewer_is_told_what_to_read` fails if the doc line's words appear in the JSON or `gathered.json` |
| `Where:` ranges and backticks | new cases in `test_a_finding_goes_on_its_line_or_under_its_path`, plus the test for a range that starts above the hunk |
| Refusals say the mend | `test_a_refused_draft_is_told_its_mend` asserts the wording. It is a new test rather than the one the change named, which does the same job |
| Retargeted base or auto-merge turned on | `retargeted` and `auto-merge` cases, and `test_auto_merge_turned_off_since_stops_nothing` for the other direction |
| Draft shapes and the two untested refusals | `test_a_draft_is_read_in_the_shapes_a_session_writes`, and the unclosed-code-block and repeated-section cases |
| Remote URL forms | `test_the_remote_is_known_in_every_form_people_have` |
| Draft pull request | `test_a_draft_pull_request_is_read_and_said_to_be_one` |
| Tracker methods in `docs/CONTRIBUTING.md` | both are listed and required, and `test_a_tracker_short_of_any_method_it_calls_is_refused` covers the refusal |

- **`writes()`:** it now counts `-f`, `-F`, `--field`, `--raw-field`, `--method` and `-X` as writes.
- **Uncommitted config:** the `land-uncommitted` case covers an uncommitted `land = "pr"`.

**`checks.md`** (I ran neither check):
- **Agents:** I expect it to pass, and to fail without the new sections. The reworked `agents/docs.md` keeps its section, and the check changes nothing in the tree.
- **Docs:** I expect it to pass. It can fail, since it needs the new names and the section heading and rejects the old sentence, and it changes nothing.

**The run:** `build/round-2.gate.md` records `GATE: PASS` for `./check.sh --round` (`Scope: round`, exit 0, `Tree: unchanged`). The lines it keeps show plugin validation but no pytest count. The builder's record shows `128 passed in 112.64s` for `tests/test_pull_review.py` and `1117 passed` for the skills, modules, feature-map, Windows and nothing-local tests. Those are the builder's figures, not the gate's.

I ran no tests. My last shell command, a line-number lookup, exited 75 because the machine's slots stayed short. I read those lines with the file reader instead, so the verdict doesn't depend on it.
