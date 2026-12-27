VERDICT: PASS

- NIT: docs/REFERENCE.md:2965: the new `build/patch-<k>.gate.md` and `build/land-<n>.build.md` names make one very long line. It is easier to read if wrapped like the lines around it. {docs S low}

## Notes
- The diff makes no doc false. The `build/land-accept.md` line format is now documented in REFERENCE.md (*Configuration*) and the factory README's file list, and the new `patch`, `build` and `accepts` figures are described in REFERENCE.md's *Retrospectives* section.
- The figures match the code: `GATE_KINDS` adds `patch` and `build`, `_accepts` returns `seconds`, `untimed`, `step` and `slowest`, and `indicators.TOP` is 10, as the "ten checks" wording says.
- Docs read: AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md. I also read the factory README's `land-accept.md` entry, the change's intent and the full diff.
- AGENTS.md, README.md and CONTRIBUTING.md name none of these records, so they needed no edit.
- I didn't run any commands to check the docs. I only compared them with the code in the diff.
