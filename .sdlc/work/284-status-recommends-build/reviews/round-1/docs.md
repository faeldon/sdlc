VERDICT: PASS

No doc says something false after this diff, and I found nothing a reader needs that is missing.

## Notes
- NIT: docs/REFERENCE.md:650: the edited sentence starts with a very long first line (`plugin in another repo… Each line's command is the one that starts it: …`). It reads fine but is badly wrapped. {docs S low}
- NIT: skills/idea/SKILL.md:21: the rewrapped line "the command `status` names, which opens the change that builds it. This skill files one, edits one, or retires" is longer than the lines around it. {docs S low}
- Done well:
  - REFERENCE.md says once that the command is build's when the factory is enabled (the settings files alone), else intent's. It also gives the setup and `Issue:` fix cases and says nits and `;` batches stay with intent.
  - README.md and docs/PROCESS.md agree with it.
  - The idea, bug and triage skills now defer to the command status names instead of repeating a fixed one.
  - The `/sdlc:intent <id>` mentions left in README.md:99 (batches) and REFERENCE.md:575 (intent writing `fixes:`) are still true.
- I read AGENTS.md, README.md, docs/REFERENCE.md, docs/PROCESS.md, `intent.md` and the diff. I did not open docs/CONTRIBUTING.md. I grepped the docs for stale `/sdlc:intent <id>` mentions. I did not run the gate.
