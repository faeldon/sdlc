`--aside` now treats every path as a literal file name, as you answered for D2. All four git calls in `_set_aside()` pass `--literal-pathspecs`, the same way `landing._stage()` and `closing.py` already do. The full check passed after the last code edit; I edited only a docstring after it, then ran the new test unpiped. Nothing is committed.

The bug is slightly different from how the finding described it. Git matches an exact path before treating it as a pattern. So a round's edit to `app/[id]/page.tsx` was still put back, and the set-aside code itself didn't stay in place. The real damage came from added paths. Git's default pattern matching lets `*` cross `/`, so removing an added `app/*.tsx` from the index also removed `app/[id]/page.tsx`, `app/i/page.tsx` and `app/d/page.tsx`. That left three staged deletions of files the round never touched.

- **Test first:** `test_setting_aside_reads_each_path_literally` sets aside a round that edited `app/[id]/page.tsx` and added `app/*.tsx`. It checks four things: the edit is put back, only the added file is removed, `app/d/page.tsx` is as it was, and nothing in `app/` is staged or changed.
- **Red before the fix:** it failed on its assertion, `git status` showing `D app/[id]/page.tsx`, `D app/d/page.tsx` and `D app/i/page.tsx`. The first version stayed green without the fix because it didn't check the index; I added that check.
- **Fix:** `train.py` gets one constant, `LITERAL = "--literal-pathspecs"`, used by all four calls. Two calls were rewrapped to fit the line limit, and the docstring says each path is read as itself.
- **Proof it can fail:** I took `LITERAL` off the `rm --cached` call for added paths and the test went red with the same staged deletions. I put it back, and the test passes.
- **Runs:** the aside, pair, literal-path and lifecycle tests across `test_train.py`, `test_train_lifecycle.py`, `test_patch_lifecycle.py` and `test_modules.py` gave 281 passed. ruff check and format are clean.

- BUILT: D2: `train._set_aside()` passes `--literal-pathspecs` (`LITERAL`) on its `ls-tree`, `checkout` and both `rm --cached` calls, so a path holding `*`, `?`, `[` or starting with `:(` names only itself.

## Evidence

```
$ uv run --quiet --group dev pytest -q -p no:cacheprovider "tests/test_train.py::test_setting_aside_reads_each_path_literally"
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 614
```
