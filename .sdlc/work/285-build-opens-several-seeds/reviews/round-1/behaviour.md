VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:9909: `seed`'s `id` argument is now `nargs="+"`, so `args.id` is a list. `main()` passes it to `change_root(root, args.id)`, which calls `names_change` and then `ident.isdigit()`. Every real `factory.py seed …` call, one id or several, crashes with `AttributeError: 'list' object has no attribute 'isdigit'` before `cmd_seed` runs. R1 and R13's S1 therefore cannot run end to end. The tests pass because they call `cmd_seed` directly and never go through `main()`. The fix is for `main()` or `change_root` to skip or normalise a list `id`, and for a test to run `seed` through the CLI.

## Notes
- `checks.md` does not exist for this change, so there is nothing to read or expect there.
- The spec's end-to-end path is `factory.py seed <id> [<id> …]`, then `start`, then `open-seed`. I ran it through the CLI in this worktree and it failed at the first step. I did not run `start` or `open-seed` by hand because they depend on a `seed` folder that `seed` cannot write.
- The gate record `build/round-1.gate.md` shows PASS. The seed and nits tests (64) pass when I run them, but they bypass the CLI dispatch, so they miss the crash above.
- I wrote nothing: `git status` is unchanged after the failing `seed` runs.

## Evidence
$ uv run --group dev pytest tests/test_factory_seed.py tests/test_nits.py -q -n auto
$ uv run --quiet --script plugins/factory/scripts/factory.py seed 'a;b'
$ uv run --quiet --script plugins/factory/scripts/factory.py seed 2026-12-05-7
$ git status --short
