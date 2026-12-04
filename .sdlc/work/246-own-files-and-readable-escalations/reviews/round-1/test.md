VERDICT: PASS

Every requirement R1–R12 has a test that fails without it, and I found nothing that can't fail.

## Notes

**Coverage by requirement** (I read the tests in the diff and did not run any):
- **R1:** `test_ship_stages_an_untracked_file_only_when_added`. It covers the untracked `entries.md` and `.sdlc/last-id` staged unasked, and `drafts.py` staged only through `--add`.
- **R2:** `test_ship_refuses_an_untracked_file_nothing_claims_before_any_write`. It asserts the refusal's text, an unchanged `intent.md`, nothing staged and the marker kept. It then reruns with `--leave` and checks the result.
- **R3:** `test_an_added_path_that_is_not_an_unclaimed_untracked_file_refuses`. It has all five parametrized cases and checks `intent.md` and the index are untouched.
- **R4:** `test_ship_adds_named_paths_only`. It records `_git_err`'s arguments, requires `--` first, and rejects `-A`, `--all`, `.` and directories.
- **R5:** `test_preflight_lists_untracked_paths_outside_the_change`. It checks the order, that the folder's file and `last-id` are left out, and that the problems list stays empty.
- **R6:** `test_ship_skill_names_untracked_and_add`. It checks Step 0 and Step 6 separately and rejects the old wording.
- **R7 and R8:** the land tests check the actual `--add` and `--leave` flags, `left`, the commit's file list and the rerun's flags. They also check that the no-snapshot refusal stages and stamps nothing.
- **R9 and R10:** each is parametrized over both wrapped forms. R9 also covers inner backticks being kept and a quoted `>` example not counting as a reason.
- **R11:** the pin test now includes both wrapped forms, a quote and a wrapped default, and compares the two copies' results and `WRAPPED_RE`'s pattern. The count of 6 is a real check.
- **R12:** the stop test checks `way: mend`, then `rerun` once the mend is spent. The pair test checks a plain look, a backticked look and a `## Reconsider the approach` section, each ending in `done`.

**Other tests:**
- **Fixtures:** the landing fixtures now snapshot after the files are written (`_resnap`), and the `STATE_FILES` copy has its own pin. Existing ship tests pass `--add` where they mean it.
- **The run:** `round-1.gate.md` records `GATE: PASS`, exit 0, with `./check.sh` run on build `9e514612b604f159`. I didn't find a test count in its output, so I'm not quoting one.
- **My runs:** I ran no tests myself.
- **Checks:** there is no `checks.md`, and none is needed. The cases for `skills/ship/` and the manual passes are the person's, in the spec's Verification.

- NIT: tests/test_sdlc.py: `test_ship_adds_named_paths_only`'s last assertion (`is_file() or not exists()`) is hard to read. Name what it forbids, which is a directory. {tests S low}
