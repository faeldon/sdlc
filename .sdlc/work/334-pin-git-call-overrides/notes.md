# Notes

## Which test caught each dropped override (Approach step 4)

Each site mutated in turn, the named tests run, the file restored.

| Site dropped or emptied | new static test | 333's test | resolve/train under `GIT_EDITOR=false` |
| --- | --- | --- | --- |
| `_rebase_settling` `rebase --onto` without `env` | red | green | – |
| `_rebase_settling` `rebase --continue` without `env` | red | green | red (3 train tests) |
| landing `cmd_resolve` `rebase --continue` `env={}` | red | green | red (18 train tests) |
| landing `cmd_resolve` passing `{}` to `_rebase_settling` | red | green | – |
| landing `cmd_resolve` `env.clear()` after binding | red | green | – |
| `_land_close_step` `env={}` | red | red | green: that rebase never stops for an editor |
| `_git_run` `git_env()` without `env` | red | red | – |
| sdlc `cmd_resolve` `_go_on(tree, {})` (the last-id path) | red | green | green: test_resolve never takes it |
| `_go_on` `git_env()` without `over` | red | red | red (2 resolve tests) |
| `_fetch_notes` `git_env()` | red | red | – |
| `_base_tree` without `GIT_LFS_SKIP_SMUDGE` | red | red | – |
| `_base_tree` rebinding `env = {}` | red | green | – |
| `_git_env` `git_env()` without `env` | red | red | – |
| `updates.latest_release` `git_env()` | red | red | – |
| `closing._push` `git_env()` | red | red | – |
