VERDICT: PASS

## Notes

- NIT: docs/CONTRIBUTING.md:96: "That variable is the suite's own switch" now follows the sentence about `SDLC_NO_CPU_READING` but was written about `SDLC_NO_MEMORY_READING`, so it reads as covering only the CPU one; say "Both variables are the suite's own switches" {docs S low}
- NIT: docs/REFERENCE.md:318: "starts once those cores fit under the usable cores" leaves out that a step alone in the pool, and a check inside an agent's session, never wait on cores; the factory README says both, so a few words or a pointer to it would do {docs S low}

**Done well**
- The rework changed the lone-step rule, and the factory README changed with it: "A step alone in the pool never waits on cores unless a step ahead of it in line is waiting for them". That matches the `busy is None` branch in `machine_slots()`, which waits only when `_waiting_cores(where, queue[:place])` is above 0.
- The README keeps the nested-check exemption apart from the lone-step rule, matching the `held == 0` guard.
- The `_cpu_busy()` and `machine_slots()` docstrings describe the new rule too.

**Outside this pass:** `spec.md`'s R7 and R6 still have the old wording. The builder raised this as D6 in `decisions.md`, so I haven't raised it again.

**What I read**
- **Change records:** `decisions.md`, `build/round-3.md`, my round 1 and round 2 reviews, and R6 to R9 of `spec.md`. I didn't reread `intent.md` or `plan.md` this round.
- **Diffs:** `plugins/factory/README.md`, `factory.py`, `AGENTS.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`. I didn't read the `tests/test_machine.py` diff.
- **Commands:** `git status`, `git diff`, `grep`, `sed`, `cat` and `ls` only. I ran no tests and no gate.
