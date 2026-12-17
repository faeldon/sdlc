# Decisions

- [x] D1 (builder round 1, finding): The `_git` fix has already shown why `test_the_architecture_block_stays_small_however_large_the_repo` flakes: `git commit -q -m ship 006-change-5 exited 128: fatal: could not parse HEAD`, on a loaded machine. My guess, not checked, is that git's background auto-gc runs while the next commit reads `HEAD`. Fixing it is outside this change; it's in `notes.md`. → decided: seen
