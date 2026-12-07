VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:142: it says "After your yes the skill runs each change's acceptance checks and cases behind their own prompts". The land skill's Step 3 now runs `accept` only for a change whose checks aren't `passed`. Edit to "runs the acceptance checks not already passed on the build as it stands (the build's `precheck`), and any cases still unnoted, behind their own prompts".
- CHANGE: [context] plugins/factory/README.md:172: it says each acceptance check shown in the question is "run then through `factory.py accept` behind the harness's own prompt". A check the question shows as passed isn't run after the yes, only again as stacked by the train. Edit to "each one not already passed (shown as passed otherwise) run then through `factory.py accept` …".
- CHANGE: [context] docs/REFERENCE.md:783: it says a board card shows how the acceptance checks' last run went "once a factory landing has run them". `precheck` now writes `build/land-accept.md` during the build, and the card reads its last verdict (`accept_verdict()`, `board.html`), so `passed` or `failed` shows before any landing. Edit to "once the factory has run them (its build's `precheck` or its landing)". A held attempt has no verdict, so the card shows the count alone.
- CHANGE: [context] docs/REFERENCE.md:1578: it says `accept_stops` is "the attempts in `build/land-accept.md`, each a stop for the person". `precheck` now adds passed, failed and held attempts to that file during the build, with no prompt, and `retro` counts every `## Attempt` section. So a change nobody was asked about now counts as a stop. Either leave `precheck`'s attempts out of the count so the sentence holds, or say here that the count includes them and that they stop nobody.

## Notes

- NIT: docs/REFERENCE.md:934: "so a person sees them and answers the prompt" is about ship. A pointer saying a factory build's `precheck` runs read-only-listed checks under the build's yes would stop a host reading it as covering every path. {docs S med}
- NIT: docs/FEATURES.md:54: `acceptance checks` is still "run by `sdlc.py accept` at ship and at a landing". The factory build's `precheck` now runs them too, as the entry below it says. {docs S low}
- NIT: plugins/factory/README.md:577: the "What it leaves in the change's folder" tree doesn't list `runs/ready-waits.jsonl`. REFERENCE.md *Metrics* does name it. {docs S low}
- NIT: plugins/factory/README.md:242: "`gate` and `accept` refuse to add to it" now applies to `precheck` too. {docs S low}

Done well: REFERENCE.md's *Metrics* paragraph matches the code on when the five `wait_*` fields are written, the order for overlaps, `wait_rest` as the remainder, and an unsplit commit never reading as 0. AGENTS.md records both new reads, the train log and what `verdicts` now reads. The build and land skills quote the new question clauses as the script words them.

What I read: `intent.md`, `spec.md`, `plan.md`, `decisions.md` and the uncommitted diff of the docs, skills and scripts. For docs, I searched AGENTS.md, README.md, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README for the affected terms and read the matching passages, not each file end to end; I also checked matching lines in `docs/PROCESS.md`. I used `git grep` and `grep` to confirm how the board and `retro` read the accept record. I ran no tests or gate.
