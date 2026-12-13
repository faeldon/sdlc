VERDICT: PASS

- PREEXISTING: [context] plugins/factory/README.md:759: `mode = "auto"` sits under the `[light]` header in the config block, so a host that copies the block gets `light.mode`, an unknown key, and the mode it set is ignored. Move `mode` above `[light]`.

## Notes

- NIT: plugins/factory/README.md:302: "always finds room" overstates it. A `check` run from a session still waits while another gate or accept holds the pool. Say it is never blocked by the agent sessions themselves. {docs S low}
- NIT: plugins/factory/README.md:762: the new comment calls `gate_jobs` "a top-level key, kept above [machine]", but the line is still under `[light]`, so uncommenting it there gives `unknown key light.gate_jobs`. My round 1 nit asked only for it to go above `[machine]`, which was not far enough. Move it above `[light]`, with `mode`. {docs S low}

Both nits are still true. The text they quote is now at `plugins/factory/README.md:304` and `:762-763`.

The one change kept from round 2, a code change, was made. `machine_slots()` in `factory.py` and `_hand_slot()` in `scripts/sdlc.py` now read memory behind the head only when `slot_pick()` gives the step something from the free slots. The docs already say this: a step behind the head reads memory when it "finds a slot of its own free" (`plugins/factory/README.md:334`, `docs/REFERENCE.md`, *The machine's share*). The rework made no doc false.

**Done well**
- The "of its own free" wording in both docs matches the new rule. A gate with no turn free has no slot of its own, so it waits on the slot and never reads memory.
- The `machine_slots()` comment gives the reason for the no-turn case where the rule is applied.

**What I read**
- My round 2 review, `decisions.md` and `build/round-3.md`.
- The diff of `plugins/factory/README.md`, and `slot_pick()`, `take_plan()`, `machine_slots()` and `_hand_slot()`.
- I checked the memory, slot and `SDLC_CPUS` lines of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` by `grep`, not by a full read this round.
- Commands run were `git status`, `git diff`, `grep`, `sed -n`, `cat` and `ls`. I ran no tests.
