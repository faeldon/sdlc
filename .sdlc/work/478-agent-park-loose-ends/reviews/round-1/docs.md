VERDICT: PASS

## Notes
- The diff only changes how an agent park handles reviewers that start together. It adds a `ROLE:` line to a reviewer's park, and a sibling reviewer's session of the same round now leaves that park in place. Autopilot's build step also stops after an agent step that parked.
- Nothing the docs say became false. `AGENTS.md` (the `PARKED: agent`, 468 passage) and `docs/REFERENCE.md` (the parked-on-memory board and status lines) describe the park at a level this change doesn't touch. `README.md` and `docs/CONTRIBUTING.md` don't mention it.
- The new `ROLE:` line and the sibling-reviewer rule are in `parking.py`'s module docstring, plus the `park_text`, `_agent_busy` and `drop_agent_park` docstrings. That is where `AGENTS.md` and the factory README already point for park rules, so no new pointer is needed.
- NIT: `plugins/factory/README.md:557`: it describes the agent park but not the reviewer's role. It isn't in my docs list, and the docstring covers it. {docs S low}
- Done well: the module docstring was updated in the same change as the behaviour.
- I read the diff and `AGENTS.md`, plus the park mentions in `docs/REFERENCE.md` and the factory README by grep. I did not read `intent.md`, `spec.md` or `plan.md`, and I ran no doc-checking commands. My first shell call exited 75 because no machine slots were free, so I reran it as a narrower command that succeeded.
