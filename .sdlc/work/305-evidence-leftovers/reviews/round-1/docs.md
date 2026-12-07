VERDICT: PASS

- PREEXISTING: [context] skills/ship/factory.md:20: it says the builder reports and behaviour check end with `## Evidence` holding "each command with its output and exit". The factory's agents cite `$ ` lines only, with no `exit:` line and no copied output (`plugins/factory/agents/builder.md:238`, `reviewer-behaviour.md:101`). Each exit and output is in the reply's evidence record, `build/*.evidence.md`.

## Notes

No nits.

**Done well:**
- `docs/REFERENCE.md:951-954`, `skills/ship/behaviour.md`, `templates/findings.md` and `factory.py`'s copy of the findings note all describe the new `## Evidence` shape. They match `findings_evidence()`: `$ ` lines are read, no `exit:` line is owed, and `Behaviour check: ran` with no command is still reported.
- The new `cd` rule is written in `evidence.py`'s docstring. `plugins/factory/README.md` and `AGENTS.md` already point there for the check's rules, so neither needs the text again.
- The `EXIT_RE` comment says why it stays and no longer names the removed `EVIDENCE_EXIT_RE`.

**Lines checked that still hold:**
- `AGENTS.md:381-385`: the check never reads the reply's own `exit:` lines.
- `docs/REFERENCE.md:895`: paths are written as `<path-to-clone>`.
- `plugins/factory/README.md:359` and `reviewer-behaviour.md:97`: agents are still told to cite a command exactly as they ran it. The leading-`cd` tolerance only widens what the check accepts.

**Read:** `intent.md`, `plan.md`, `decisions.md` (this Tier 1 change has no `spec.md`), `git status`, `git diff`, and the relevant passages of the docs above. I grepped `AGENTS.md`, `README.md`, `docs/`, the factory's README and agents, `skills/`, `agents/`, `guide/`, `defaults/`, `templates/` and `.sdlc/SDLC.md` and `REVIEW.md` for the exit, evidence, symlink and placeholder wording. I did not run the gate.
