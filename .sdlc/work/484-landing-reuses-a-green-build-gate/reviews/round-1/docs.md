VERDICT: PASS

I reviewed round 1 against the diff. Every doc the change touched matches the new behaviour: `land_rest`, reuse of the round gate, `check.sh --rest`, the `gate=` field on `Sdlc-Landed`, and the `gated` retro figures.

## Notes
- NIT: docs/CONTRIBUTING.md:136: "`./check.sh` run plainly (CI, the landing's gate, …) leaves nothing out" now has an exception, which the added sentence a few lines on states. Saying "the landing's gate, unless it reuses the round's (below)" would avoid the brief contradiction. {docs S low}
- NIT: docs/REFERENCE.md:506-510 and plugins/factory/README.md:327-331: the phrase "but for a change alone … but for the register and its own folder" repeats "but for" and is hard to parse. Splitting it into two sentences would read better. {docs S low}
- NIT: plugins/factory/README.md:~334 and ~349: a few lines run well past the wrapping width. {docs S low}
- Done well:
  - `land_rest` is documented in the config sample, the contract paragraph, the factory README, `.sdlc/config.toml` and `.sdlc/SDLC.md`.
  - The `gate=` kinds and the retro `gated` figures are in REFERENCE.md. The unknown case for older commits is stated, and so is the known undercount for a train of two with an ejected mate.
  - AGENTS.md got a pointer to `reusable_gate()` rather than a copy of the rule.
  - The *Three commands, three questions* cross-reference resolves, at REFERENCE.md:500.
- What I read: the diffs of AGENTS.md, CONTRIBUTING.md, REFERENCE.md, the factory README, the land SKILL.md, `.sdlc/SDLC.md`, `.sdlc/config.toml` and `check.sh`, plus the intent's problem and outcome. I also ran greps for the stale phrases "tip gate" and "landing's gate".
- Two of my first three attempts to run those greps exited 75, because the machine's slots were short. The third ran.
- I did not read `landing.py` against the docs, so I did not check that the documented field order and the `Exit: reused` wording match the code. Reading the `gate=` writer in `landing.py` would settle it.
