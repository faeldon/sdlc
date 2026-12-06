# Decisions

- [x] D1 (builder round 1, default): Read `worktree_setup` from the base branch's committed config, not from `sdlc.py config`? Going ahead with the base branch unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: base branch's committed config — `seed`, `start` and `open-seed` all read one source, and `open-seed` still runs only `status` before `new`, as the existing test requires; an uncommitted edit to `config.toml` isn't seen until it's committed
  - OPTION: `sdlc.py config` (the working tree) — matches R6's word "current"; costs an extra `sdlc.py` call in `open-seed` and breaks `test_open_seed_refuses_a_seed_taken_since_shown`'s `ran == ["status"]`, which the spec says must still pass
  - WHY: the spec requires that test to pass unchanged, and the factory's other host commands are read from the base branch the same way (`_base_command()`)
