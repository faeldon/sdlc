VERDICT: PASS

No doc now says something false after this diff, and the new behaviour is already in the docs.

## Notes
- NIT: plugins/factory/README.md:553: the `guards` comment doesn't mention that the plugin's own code is held whatever `guards` says. The paragraph at line 670 says so, so a reader of the config block could still miss it. {docs S low}
- NIT: plugins/factory/README.md:~690: the paragraph about the run ending now has a short line left over after the inserted text. It reads fine, but the rewrap is untidy. {docs S low}
- Done well:
  - The change updates AGENTS.md, the factory README and the autopilot SKILL.md in step with the code.
  - The hold, the end-of-run behaviour and the in-place/cache distinction are each stated once, and the other docs point to them.
  - The old claim that "the code that runs the rest of the run is never landed unseen" was reworded to what is now true.
- Read: the diff for AGENTS.md, plugins/factory/README.md, the autopilot SKILL.md and autopilot.py, plus intent.md. I grepped README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md for autopilot and guards claims.
- Not read: spec.md and plan.md; I did not need them to judge the docs.
- No stale lines were named in the prompt.
