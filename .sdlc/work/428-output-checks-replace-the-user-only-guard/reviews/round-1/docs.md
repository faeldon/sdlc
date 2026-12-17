VERDICT: PASS

- PREEXISTING: [context] docs/REFERENCE.md:~550: the added sentence "No hook runs before a shell call; *Output checks*, below, say why" is loose. The section below explains why checks replace a hook only by implication. This is wording from this change, not a false statement, so I raised no CHANGE.

## Notes
- NIT: docs/REFERENCE.md:~535: "*Output checks*, below, say why" promises a reason that section doesn't give outright. Say "see *Output checks*, below". {docs S low}
- NIT: docs/REFERENCE.md:~240-250: *Attribution* notes that uninstall removes the attribution object only when it still matches exactly. The new `ask` rule gets no matching sentence on its uninstall path, though the uninstall description does name it. {docs S low}

Done well:
- The guard is gone from every doc I checked. `AGENTS.md`, `docs/CONTRIBUTING.md` (the `guard.py` row), `guide/process.md`, `hooks/hooks.json`'s description and the setup drafts no longer name it. REFERENCE.md says "one hook" where it said two. `AGENTS.md` and REFERENCE.md both describe the new output checks and `Sdlc-ByHand`.
- The new `ask`-rule path is covered in `skills/setup/drafts.md`, the REFERENCE.md *Output checks* section and `skills/uninstall/SKILL.md`. `readiness`'s `ask.present` and `ask.rules` match the code (`ASK_RULES`, `_allowed(root, "ask")`).
- The remaining `PreToolUse` mentions are about the factory's `command-timeout` hook, which is a different hook and still true.

I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `docs/FEATURES.md`. I also read the diffs of `guide/process.md`, `hooks/hooks.json`, `skills/setup/drafts.md` and `skills/uninstall/SKILL.md`, and the change's `intent.md`. I ran `git status`, `git diff` and greps for stale `guard`, `second hook` and `user-only` text, and for the `ask` rule in `scripts/sdlc.py`. I read the *Output checks* section's text but didn't run its commands against the code. The `Stale lines:` list was none.
