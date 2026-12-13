VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:306: it says that past `SLOT_WAIT` "a gate parks the change on `gate slot` … a `check` exits 1, an agent reports a problem … and a `precheck` or `accept` refuses; none records anything". A build round's gate does record: it writes `runs/parked.md`, vouched (`parking._gate_busy()`). A landing's gate writes nothing and stops the train. Edit: "past it, a build round's gate records no attempt and parks the change on `gate slot` (below), and a landing's gate stops the train; a `check` exits 1, an agent reports a problem naming the machine's slots, and a `precheck` or `accept` refuses, these three recording nothing."
- CHANGE: [context] plugins/factory/README.md:326: *The gate queue* still describes the rest of the line as gates only: "A `normal` gate that has waited 30 minutes counts as `urgent`, ahead of fresher build gates", "Nothing pre-empts a gate already running, a gate gone …", "A waiting gate prints its place", and at line 335 "To put a change's gates ahead of the other build rounds'". `queue_order()` now applies the 30-minute rise and the person's urgent mark to every ticket of a change: gates, `check`, `precheck` and agent sessions. So `factory.py urgent` also moves that change's agents ahead. Edit: "A `normal` step that has waited 30 minutes counts as `urgent`, ahead of fresher `normal` steps … Nothing pre-empts a step already running, a step gone … A waiting step prints its place …", and "To put a change's waiting steps (its gates and agent sessions) ahead of other changes' `normal` ones".

## Notes

- NIT: plugins/factory/README.md:762: `# gate_jobs = 1` sits under `[machine]` while its comment says it is a top-level key above it. Uncommented where it is, it reads as the unknown key `machine.gate_jobs`. Move the line above the `[machine]` header. {docs S med}
- NIT: plugins/factory/README.md:302: "always finds room" overstates it. A `check` run from a session still waits while another gate or accept holds the pool. Say it is never blocked by the agent sessions themselves. {docs S low}
- NIT: plugins/factory/agents/reviewer-code.md:50: the new line "The whole check runs only through the `check` command your prompt names" follows "never run the whole suite … not `factory.py check`" and reads as permission. `reviewer-test.md:41` and `reviewer-docs.md:38` have the same clash, and the arbiter and security prompts follow "never run the gate yourself" with it. These are agent prompts rather than docs, so it is not a CHANGE here. In the agents told not to run it, keep only the share sentence. R12's wording asks for the `check` mention, so check what `test_agents_that_run_commands_are_asked_to_keep_their_share` requires first. {agents S med}

**Done well**
- `docs/REFERENCE.md`, *The machine's share*, states that `SDLC_CPUS` changed for hosts and what it was before.
- The weights, shares (13 of 18 for a gate, 1 for an agent) and hand-gate messages in the docs match `step_weight()`, `machine_share()` and `cmd_gate()`.

**What I read**
- `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `checks.md`, and the top of `build/round-1.gate.md` (PASS, round scope).
- The diffs of `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, the agents, the build skill, `.sdlc/factory.toml`, `.sdlc/deprecations.toml`, `board.html`, `factory.py`, `landing.py`, `sdlc.py` and `factory_records.py`.
- Parts of the factory README around the changed bullets.
- I checked `README.md` and the unchanged parts of the other three docs by `grep` for the slot, queue, `gate_jobs`, `SDLC_CPUS` and memory terms, not by a full read. `AGENTS.md` was also in my context in full.
- Commands run were `git status`, `git diff`, `grep`, `sed -n`, `cat` and `ls`. I ran no tests.

Outside the docs I was given: `.sdlc/DIRECTION.md:108` still describes the autopilot run "with `gate_jobs = 1`". The default it now relies on means the same one gate at a time, so I raise nothing for it.
