I've built all nine requirements, and the full gate passed: 6382 passed, 76 skipped, ruff clean, the plugin validator clean. Nothing is committed.

**Slices built**
1. **A missing `serves:` line is no longer a problem (R1, R2, R3, R6).** `serves_errors()` in `scripts/sdlc.py` now returns nothing when there is a product doc and no line. I removed its `stage` parameter, whose only use was that branch, and changed its one call site. The empty, mixed, unknown-id and no-product-doc checks are word for word what they were.
2. **The build question (R4).** I made no code change in `factory.py`. `serving_clause("")` already says "serving no outcome", so I added a test for it and updated its docstring.
3. **The GitHub tracker's refusal (R8).** It now ends ``Keep `[archive] target` off "github" until those changes are closed``. It still refuses the same calls and still closes the issue.
4. **Commands written message-first (R9).** `COMMAND_RE` now accepts an optional `<command-message>` block before the name, the same pattern `guard.py`'s `MESSAGE_RE` uses. `tests/test_guard.py` passes unchanged.
5. **Docs (R7).** I reworded the sentences in `docs/REFERENCE.md`, setup's Step 6, `skills/setup/drafts.md`, the comment in `analyze()`, and the docstrings of `serves_errors()`, `retro.py`'s product pass and `serving_clause()`.

**Tests added and what they prove**
- The missing-line row of `test_with_a_product_doc_every_open_change_says_what_it_serves` now expects no error (R1). It was red, showing `serves: missing`, before the fix.
- New `test_a_missing_serves_line_is_no_need_at_build`: such a change at `stage: build` gets no `serves` need from `needs_of()` and isn't put under Needs you by `column()` (R3). It was red before the fix.
- `test_a_change_owes_serves_only_once_its_own_branch_has_the_product_doc` now gives both changes `serves: [O9]`. It asserts exactly one "isn't an outcome" error, the one from the branch that has the product doc, and that the other branch gets "no product doc" (R6). It needed no fix to pass, because it only restates the rule without relying on the retired error.
- An assertion that `serving_clause("")` says "serving no outcome" (R4).
- The refusal test now checks that stderr names `` `[archive] target` `` and has no `ids =` (R8). It was red before the fix.
- New `test_a_slash_command_written_message_first_is_a_command`: such an entry counts as a command, as one word, and not as a stop (R9). It was red before the fix, counting as not a command.
- R2's other rows and R5's retro assertion are unchanged and pass.
- `checks.md`, *Docs read a missing serves: line as no problem* (R7): it greps that the old sentences are gone and the new ones are there. It failed before the doc edits and passes now. To run it I copied its `sh` block into `/tmp/410-check.sh` (not part of the change).

**Named runs**
- The serves tests in `test_sdlc.py`: 16 passed.
- The metrics, guard, factory-seed and retro test files, plus the archive refusal test: 770 passed.
- One earlier run had a single failure in `test_the_architecture_block_stays_small_however_large_the_repo`, where a `git commit` inside the test exited 128. It touches none of this change, passed when run alone, and passed in the full gate. The second run above left it out.

**plan.md** now has the plan, written after reading the code. The build followed it with no changes. `notes.md` has nothing left in it.

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 410
$ sh /tmp/410-check.sh
$ uv run --group dev pytest -q tests/test_sdlc.py -k "serves or product_doc or missing_serves" tests/test_metrics.py tests/test_guard.py tests/test_archive.py::test_an_issue_number_a_local_folder_holds_is_refused tests/test_factory_seed.py -n 4
$ uv run --group dev pytest -q tests/test_metrics.py tests/test_guard.py tests/test_archive.py::test_an_issue_number_a_local_folder_holds_is_refused tests/test_factory_seed.py tests/test_retro.py -k "not architecture_block" -n 4
$ uv run --group dev pytest -q tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo
```
