VERDICT: PASS

The spec names no command to run, so I ran the closest path: the change's own tests, which drive `cmd_open_seed`, `cmd_agent` with a mid-session `tell`, and `cmd_verdicts`. All 18 passed.

- **Open-seed nit guard (R1):** `open-seed` now calls `beyond_refusals()`, the same check `start` uses. When a nit beyond the group has been claimed since `start`, it refuses with exit 1 and names the nit and the claiming change. It runs no `new` and writes nothing. `test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start` pins this.
- **Removed direction (R2):** `agent` counts the person's-write rows when a builder or resolver session starts. `session_edits()` stops when rows were added during the session but `decisions.md` ends as it began. It writes a vouched `TOLD:` section in `runs/edited.md` that names the direction, and `verdicts` returns `stop` with way `rerun`. A direction left in place, or told before the session started, stops nothing. Two tests cover these cases.
- **Register edit (R3):** `register_problems()` runs inside `loop_state`, so it is read before any gate or reviewer. It catches a committed, staged, unstaged or untracked change to `.sdlc/work/inbox.md` against the fork point. It gives `stop` with way `rerun`, and the message names `entries.md`. It never restores the file. Tests cover the in-tree and committed cases. `builder.md` carries the rule beside "never commit", and the README documents `TOLD:`.
- **Open question:** the register check sits in `verdicts` and adds no new step or way, so `STEPS` and `WAYS` stay unchanged.
- **Gate:** the gate record `build/round-1.gate.md` is PASS, built from `./check.sh`. I did not rerun it.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- The `tell` tests fail inside an agent session because `SDLC_FACTORY_AGENT_SESSION` is set there. This is settled as decision D1, so I ran them with `env -u SDLC_FACTORY_AGENT_SESSION`.

## Evidence
```
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -n 2 tests/test_factory_edits.py tests/test_factory_seed.py::test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start
```
