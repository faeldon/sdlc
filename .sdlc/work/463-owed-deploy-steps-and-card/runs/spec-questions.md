
Resolved from the code:
- **Which lines of output the record keeps, and from which streams.** Both streams, kept apart: the last 20 non-empty lines of each, each cut to 300 characters. Merging them would let a stderr line hide the markers, which are read from stdout alone (`deploy_outcome()`). The 20 is a default; say if you want more or fewer.
- **Copy only, or tick a step done in the drawer?** Copy only. The board writes nothing (AGENTS.md, *The board*), so a tick would break that contract. `sdlc.py deployed` still clears the whole deploy.
- **How `status` and the board know a landing train is stopped on the change.** Core reads the factory's train state in the git common dir (`TRAIN_STATE`, which `read_train()` reads) through a pinned copy in `factory_records.py`. Close's record keeps no flag, because a flag would go stale once the train stops.

Left for you:
- **Should a host be able to name an exit code that means "owed"?** This spec says no: the `SDLC-OWED:` lines stay the only way, because an exit carries no steps, and a failed card now tells the host to print them. Yes would mean a new key, perhaps `[commands] land_deploy_owed_exit`, unset by default. An exit with no markers would then read as `owed` with no steps, and its card would show the tail and the way on.
- **The change of meaning for several markers.** Several trailing `SDLC-OWED:` lines would mean every step, in order, where today they mean the last line alone. No documented use depends on the old reading. Confirm that's acceptable.

Nits: the prompt offered none, and none is taken in.
