VERDICT: PASS

I found nothing that is now false in the docs, and nothing the diff adds that a reader couldn't find. The new `stop` and `rerun` commands, the `runs/stopped-by-person.md` record, the session and stop-request files, and the `"stopped": true` cost row are all documented in `plugins/factory/README.md`. The README's step table, the build skill's `SKILL.md`, `rerun.md` and `words.md` agree with `cmd_stop` and `cmd_rerun` in `factory.py`: both are refused in an agent's session and as autopilot's child, and `stop` refuses a landing's or patch round's session. I ran nothing; I read the diff and grepped the docs.

## Notes
- NIT: AGENTS.md:340: it says "`tell` and `instruct` are refused in an agent's session". `stop` and `rerun` are refused the same way now, so a pointer to the README's `stop` paragraph would complete the list. {docs S low}
- NIT: `plugins/factory/skills/build/words.md`, the new "Words to stop a change's agent" section: one line runs past the file's wrap width ("role when more than one of the change's sessions runs, as reviewers do. No rule of this skill grants it, so the harness"). {docs S low}
- Done well:
  - The README's *Mechanism* paragraph says how a stop is requested, ended and recorded, and that a gate, check, precheck, landing or patch round is never stopped this way.
  - The README's *Autopilot* section says a person's stop stays stopped under autopilot.
  - The skill's side files name the new `stopped` branch.
- Docs read: AGENTS.md, README.md, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` (grepped for `stop`/`rerun` only), `plugins/factory/README.md`, the build skill's `SKILL.md`, `rerun.md` and `words.md`, and the `cmd_stop` and `cmd_rerun` docstrings and bodies.
