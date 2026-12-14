VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:566: "the skill's own rules decide, with no prompt beyond its WAIT" reads as a promise about the whole run. What the diff guarantees is narrower: the guard adds no prompt. Saying "and the guard adds no prompt" would claim only that. {docs S low}
- NIT: README.md:211: the README names only the `SessionStart` hook. A user whose session is refused a step would find the guard sooner with one sentence there pointing to REFERENCE.md's *The user-only guard*. Nothing there is false now. {docs S low}

**Done well**
- Every place that said the plugin had one hook now says two: AGENTS.md's map, REFERENCE.md's *How a release is noticed*, FEATURES.md and the `hooks.json` description. A grep of the four named docs found no other "one hook" or "only hook" claim.
- REFERENCE.md's list of what is and isn't guarded matches `guarded()` run on this checkout. `new`, `sync`, `ship`, `close`, `drop`, `base` and `release` are guarded. `upgrade`, `accept`, `gate`, `run-cases` and `hosts` are not.
- CONTRIBUTING.md's layout table has a row for `guard.py`, and the rule is said once in REFERENCE.md, with AGENTS.md pointing to it.

**Not verified:** two sentences in the new REFERENCE.md block depend on how Claude Code behaves: a `deny` overriding a host's `allow` in every mode, and a `!` command never reaching the hook. The spec leaves both to your live checks (Verification steps 1, 3 and 5). If step 5 fails, the `!` bullet has to change before landing.

**Read**
- `intent.md`, `spec.md`, `plan.md`, `decisions.md` and `checks.md`.
- The full `git diff` and `scripts/guard.py`.
- AGENTS.md (as loaded) and the relevant parts of README.md, docs/REFERENCE.md and docs/CONTRIBUTING.md, found by grep. I did not read those three end to end.
- Commands: `git status`, `git diff`, greps over the four docs and `skills/*/SKILL.md`, and a `python3` call printing `guard.guarded()` with bytecode writing off. I did not run the gate or any tests.
