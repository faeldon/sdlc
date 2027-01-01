VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:183: the `- PERSON:` sentence now runs past the wrapped width, because `The approver files no look for a published interface…` was joined onto the same line. Re-wrap it. {docs S low}
- NIT: plugins/factory/README.md:2116-2117: the `- UNCHECKED:` line wraps raggedly. {docs S low}

Done well:
- **Docs match the diff.** Five docs were updated together and agree with each other: `docs/REFERENCE.md`, the factory README, `approver.md`, `mend.md` and the `land` and `decide` skills.
- **Both note kinds and both heads are named consistently.** The docs cover `- SHOWN:` and `- UNCHECKED:`, the `Approver's notes on what went unchecked:` and `Approver's notes:` heads, and the rule that only an unchecked note gives the `shown` signal.
- **The autopilot wording was updated.**
- **The old-decision caveat is recorded.** REFERENCE.md says a decision written before the unchecked kind holds plain notes alone.
- **No stale wording left.** `git grep` finds no `Shown at landing:` in the docs I read, and the "seen as shown" question text still matches. The one hit, `SHOWN AT LANDING` in REFERENCE.md and the README, is a separate ledger marker and is unaffected.

I read `intent.md`, the diff for `docs/REFERENCE.md`, the factory README, the approver agent, the `mend` prompt and the `land` and `decide` skills, and checked `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` with grep. I ran no commands beyond `git diff`, `git status` and `git grep`. I did not read `spec.md`, `plan.md` or the code diff in `landing.py`, so I did not verify that the docs' claims match the behaviour they describe.
