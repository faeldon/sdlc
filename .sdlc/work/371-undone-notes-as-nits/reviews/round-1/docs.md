VERDICT: PASS

I found no doc line that this diff makes false. The prompt names no stale lines.

## Notes

- NIT: docs/REFERENCE.md:679: "the factory offers open nits to its own drafts on the same paths too" doesn't say autopilot's spec drafts are offered none (`offer_part()` returns nothing under `autopilot_running()`). Appending "(an autopilot run's spec-writer is offered none)" would make it exact. {docs S low}

**Done well**

- `docs/REFERENCE.md` now says an approver's nit has a bare `Raised by: NNN-slug` with no pass. Without that, the `(pass)` shape stated just above it would have been wrong for these entries.
- The factory README's landing paragraph quotes the question's `filed as a nit, …` line in the same form `land_parts()` builds it. It also says these nits don't count against the agents' cap.

**What I read**

- The diff of the docs, agent briefs, prompts, skills, `factory.py` and `landing.py`. I did not read the test diffs.
- `spec.md`, `checks.md` and `notes.md`, plus the start of `intent.md` and `plan.md`, where the output was cut.
- The passages on nits, undone notes, the approver and the spec-writer in `plugins/factory/README.md` and `docs/REFERENCE.md`.
- A grep for those terms across `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md`, which I did not read in full beyond the `AGENTS.md` text given to me.

**Commands:** `git status`, `git diff`, `grep` and `sed -n` only. I did not run the gate or any tests.
