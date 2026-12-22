VERDICT: PASS

## Notes

- NIT: tests/test_pull_request.py:192: the `CREDIT` messages are all invented; add one copied from a real ship commit in history, with its full body and `Sdlc-*` trailer block, since `_credited()` reads text an agent wrote {tests S low}
- NIT: tests/test_pull_request.py:1989: `test_an_author_s_name_forges_no_trailer` puts the line breaks only in the name, so the email collapse in `_read_commit()` (`"".join(email.split())`) has no test that would fail without it; add one author whose email holds U+2028 and a `Sdlc-*` line {tests S med}

**The kept changes, all made**
- **Failed branch fetch:** `test_a_branch_that_can_t_be_fetched_is_no_rewrite` covers `--check` and the run. It asserts there is no "rewrote" and no `--force-with-lease`, and that nothing changed.
- **Forged trailers:** `test_an_author_s_name_forges_no_trailer` covers nine separators and compares `parse_trailers()` before and after the fold. The email gap is the second nit above.
- **`.sdlc/work/` in another case:** `test_a_fixup_under_the_work_folder_is_refused` now includes `.SDLC/work/…` and `.sdlc/Work/…`, each plain and reverted. The fixups are built through the index, so this works on any filesystem.
- **Docs on what `--check` fetches:** `skills/close/pull-request.md` and the docstrings in `closing.py` were reworked.
- **The check that couldn't fail:** fixed, see below.

**The nit handed to the builder:** done. `test_a_drop_folds_no_fixup` asserts the pull request is withdrawn, nothing is folded and the teammate's branch is left as it was.

**`checks.md`, "The docs say a teammate's commits are folded in"** (read, not run)
- I expect it to pass on this tree.
- It would fail without the change: at `HEAD`, `docs/REFERENCE.md` still says a teammate's commits "aren't taken up".
- It now matches whole words, so "folder" no longer satisfies it. The REFERENCE match is limited to the *Landing through a pull request* section, which keeps the board's "folds" cards out.
- It only reads files, so it leaves the tree unchanged.

**The run**
- The gate record (`build/round-2.gate.md`) shows PASS for `./check.sh --round`, exit 0, tree unchanged, scope `round`. Its last 80 lines show only plugin validation, so I have no test count from it.
- I ran `uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_pull_request.py -k "can_t_be_fetched or forges_no_trailer or under_the_work_folder or hide_another or drop_folds or credited or names_an_agent"`: 31 passed.
