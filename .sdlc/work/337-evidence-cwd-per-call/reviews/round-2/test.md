VERDICT: PASS

## Notes

All five changes kept from round 1 are done, and so is the nit handed to the builder.

| Kept change | What covers it now | Broken version I ran | Result |
|---|---|---|---|
| Echoed exit | the `echoed` case in `test_a_failed_call_s_move_inside_the_checkout_moves_nothing`, and the docstring says it | the echo exclusion removed | test fails, as it should |
| PowerShell paths | six new shapes in `test_a_failed_call_s_move_away_still_leaves` | none, judged by reading | each shape is asserted on its own |
| Part and `cd`-home runs | two new cases in `test_a_reply_is_copied_only_when_its_session_ran_none_of_it` | `_ran_in()` cut to whole runs only | test fails |
| Call with no exit | the `background` case | `failed = call["exit"] != 0` | test fails |
| R11 | `checks.md` | not run | see below |

- **327 test nit:** done. It now asserts that no problem mentions `EVIDENCE_NO_RECORD`, which is `"evidence record"`.
- **Gate:** `build/round-2.gate.md` records PASS for `./round-check.sh` at round scope. Its recorded tail holds only plugin validation output, so it shows no test count.
- **What I ran:** `tests/test_evidence_record.py -k "failed_call or copied or 327"`, which gave 6 passed and 56 deselected. I ran the same selection against the three broken versions above, changed in memory only. The temporary driver script was in `/tmp` and is removed.
- **`checks.md`, R11:** I expect it to pass on the code as it stands, going by the doc diffs I read. It would fail if the change were reverted, since `docs/REFERENCE.md` and the README gain their `copied` wording here. It only reads files, so it leaves the tree unchanged.

- NIT: tests/test_factory_agent.py:1963: no test fails if a non-mending run over an existing reply with `## Evidence` also gets a `Replaced:` line, because the first reply's target doesn't exist yet {tests S low}
- NIT: .sdlc/work/337-evidence-cwd-per-call/checks.md:11: the section says removing the words from the evidence module's docstring would fail it, but `evidence.py` also has `copied reply` in the comment above `CITED_COPIED`, so deleting the docstring paragraph alone would still pass {docs S low}
