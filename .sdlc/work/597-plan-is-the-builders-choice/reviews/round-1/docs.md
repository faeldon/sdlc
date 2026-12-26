VERDICT: PASS

I found no CHANGE lines. The diff updates the docs it makes false, and I found nothing else a reader needs that is missing.

## Notes
- NIT: docs/REFERENCE.md:3566: the `Sdlc-Spec:` format line is now one very long line, past the wrap the surrounding prose keeps. Re-wrap it. {docs S low}
- NIT: docs/PROCESS.md:37: the stage diagram still says "plan mode writes plan.md, then the code". It is true for a build by hand and is a diagram, so I left it. A "(by hand)" would match the other updated maps. {docs S low}
- Done well:
  - AGENTS.md, REFERENCE.md (*Output checks*, `upgrade`, `Sdlc-Spec`), the factory README (artifacts, the trade-off paragraph, the agent table, the upgrade flow, the file list), FEATURES.md, `guide/process.md` and `skills/status/SKILL.md` all say the same thing.
  - The new `runs/builder.sessions` dependency is recorded in the factory README's list of what sdlc reads.
  - The new `plan=<0|1>` trailer field is documented, including how a line closed before it existed reads.
- I read these docs: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md, docs/FEATURES.md, docs/PROCESS.md, `guide/process.md`, the factory README and the status skill. I also read the intent and the `git diff`. I checked the other `plan.md` mentions by grep and ran nothing else.
- README.md:113 says the user approves the plan in plan mode. That is the by-hand flow, so it is still true.
