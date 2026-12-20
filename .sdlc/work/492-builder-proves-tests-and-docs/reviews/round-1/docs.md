VERDICT: PASS

The diff changes only `plugins/factory/agents/builder.md` and `plugins/factory/README.md`. None of the four docs I was given (`AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`) says anything the diff makes false.

## Notes
- The builder's slice steps went from three to four, with *Prove it can fail* as the new step 3. A grep of the docs and the factory README found no reference to the old step numbers. The one mention of step 1 (the red rule) still points at the right step.
- The factory README's new bullet matches the new `builder.md` text. It names the same two sections, *Prove it can fail* and *The lists your docs restate*, and says the same things about citing only the green run and `git grep`.
- NIT: `plugins/factory/agents/builder.md`, in the *What you return* section: the new *The lists your docs restate* paragraph sits under "What you return", but it describes a step to take before the report. It would read better as its own `##` heading. {docs S low}
- What is done well: the README bullet points to the sections that hold the detail instead of repeating them. The rework paragraph also extends the rules to a round's kept changes.
- I read the diff, `intent.md`, and `AGENTS.md`. I grepped `docs/REFERENCE.md` for builder mentions and found none about the prompt's steps. I did not read `docs/CONTRIBUTING.md` or the top-level `README.md` line by line.
