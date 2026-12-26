I addressed the one kept change and the security nit, and the full check passes on the remote gate.

## The kept change and the nit

- **KEPT docs C1** (`docs/REFERENCE.md:815`): I re-wrapped the `commands.bisect_check` sentence. Its lines are now 90, 98 and 74 characters, in step with the rest of the paragraph.
- **Security nit** (`train.py`): the scan no longer passes silently when git can't list the pushed files. If the merge base or the file listing fails while there are terms to look for, `pushed_leaks()` returns a single hit, the new constant `UNLISTED` ("git couldn't list the files the landing pushes, so none could be read"). The gate then fails with nothing run (`Exit: leak`), as for any other hit. I updated its docstring to match.

## Test added, and proof it can fail

- **New test:** `tests/test_train.py::test_a_pushed_file_list_git_cannot_give_is_a_hit`. With terms set, a clean repo gives `[]`. With `factory._git_z` replaced so it returns `None`, the scan gives `[UNLISTED]`.
- **Broken run:** I changed the new `return [UNLISTED]` to `return []`. The test failed on its assertion, `assert [] == ["(git couldn...uld be read)"]`. I put the line back, and the 7 leak tests in `test_train.py` passed.

## Other changes

- **`plan.md`:** its Tests section now lists the new test.
- **Docs:** the docs need no other change, since none of them describe what happens when git fails.
- **Earlier decision:** the round-1 `[default]` decision stands as raised. Outside the change folders the scan looks only for the terms in `.sdlc/terms.local`, not the other leak patterns.

Nothing new is in `notes.md`, and I raised no new decision.

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_train.py -k "test_a_pushed_file_list or test_a_term_in_a_pushed_file or leak"
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 594
```
