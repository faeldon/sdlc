# Decisions

- [x] D1 (builder round 1, default): Raise the test-selection limits for `cmd_ready` (24→25) and `folder_ignores` (61→62) for `tests/test_guard.py`, the way 355 did for `_resolve_trunk`? Going ahead with the raise unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: raise by one — keeps `test_guard.py`'s end-to-end process run and its command strings; a round that changes those functions runs 0.7s more of tests
  - OPTION: change `test_guard.py` so the selector skips it (drop the process test, build command strings indirectly) — limits stay; the end-to-end shape is no longer tested, and the test is shaped to dodge the selector
  - WHY: the selector is being conservative, it already has a precedent for this, and the cost is under a second
- [x] D2 (code round 1, default): The guard also refuses `sdlc.py record`, which `/sdlc:setup` grants. This repo's `AGENTS.md` tells whoever edits `guide/` or `defaults/` to run it, and a factory builder has no typed skill. Once this lands, a session with the plugin loaded would refuse that step, and the gate's drift test would then fail. Keep R2 as approved for now? → decided: the assumed default, confirmed
  - OPTION: keep R2 as approved — no unapproved change to the spec; a person runs `! … sdlc.py record`, but an unattended build that edits `guide/` or `defaults/` can't finish
  - OPTION: exempt `record` by one named, test-pinned exception — unattended builds keep working and it writes only `.sdlc/setup.json`; R2 is no longer purely derived, and a model can re-record a host's setup unasked
  - OPTION: give this repo another way to re-record that the guard doesn't match (e.g. a small script of its own) — the guard stays as specified; more code, and another path to the same write
  - WHY: the spec is approved and R2 says the set is derived, never listed by hand, so I wouldn't change it without your say. If unattended builds here edit `guide/` often, take the second option. The same match also refuses a command that only mentions a step, such as `grep "sdlc.py ship" docs`, as R7 words it.
