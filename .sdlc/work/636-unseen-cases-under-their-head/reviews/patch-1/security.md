VERDICT: PASS

## Notes

This round changes only documentation. It removes the phrase "the one place" in three spots: AGENTS.md (*The factory*), the factory README's `agent` entry under *Mechanism*, and the module docstring in `landing.py`. The new wording in all three says `factory.py` runs a `claude` session only through `_claude()`, reached from `agent`, which calls `cmd_seed_spec()` and `cmd_autopilot_agent()`. That matches decision D4 as the person worded it. No code, input path, permission or command changes, so no trust boundary is affected.

The sentence matters for security because it says where model sessions can start. I checked it against the code. `_claude(` is called from three places in `factory.py`:
- line 12234, in `agent`'s own path;
- line 12473, inside `cmd_autopilot_agent()` (defined at line 12416);
- line 14358, inside `cmd_seed_spec()` (defined at line 14278).

The only call to `cmd_autopilot_agent()` is at line 12375, and the only call to `cmd_seed_spec()` is at line 12382, both in `agent`'s dispatch. No other module calls `_claude()`. So the new wording is accurate and claims no more than the code does. Rewrapping the README lines dropped no other rule from that passage. In `landing.py`, the rest of the sentence still names `_run_check()` and the host's other commands, so its account of which host commands run is unchanged.

The builder's report says it broke the round's "no git command" instruction by running `git grep` twice. Both runs only read files, so nothing was exposed. That's a process point, not a security finding.

What I checked: the diff against `a5cce61` for the three paths; `build/patch-1.md`, `decision.md` and `decisions.md`; the gate record `build/patch-1.gate.md` (PASS, `Scope: round`, remote mirror); and a `grep` for the `_claude()`, `cmd_seed_spec()` and `cmd_autopilot_agent()` call sites. I ran no tests and did not run the gate.
