VERDICT: CHANGES

- CHANGE: [context] docs/REFERENCE.md:1091: it says "a hand gate holds slots without a hold, so the strip's count leaves it out". The hand gate now keeps a hold while it holds its slots (`_take_hold()` in `_hand_slot()`), so the strip and `status`'s `Machine` line count it. Edit: end the sentence at "they make, take or remove none" and drop the parenthesis. At line 1088, change "from the holds the factory's running steps keep" to "from the holds the running steps keep, a hand gate's among them".
- CHANGE: [context] docs/REFERENCE.md:1083: it lists "`cause unknown` for a step that doesn't say, a hand gate's". A hand gate's ticket now says `slots` or `memory` (`_note_cause()`). Edit: drop ", a hand gate's".
- CHANGE: [context] docs/REFERENCE.md:2238: it says a `check` on a change built by hand leaves it as it was "unless it had to wait for the machine, when its wait row has already made `runs/`". `_append_wait()` now writes only into an existing `runs/`. Edit: cut the "unless …" clause, leaving "(a `check` on a change built by hand leaves it as it was)".
- CHANGE: [context] plugins/factory/README.md:439: the same false clause, "unless it had to wait for the machine, when its wait row has already made `runs/`". Edit: cut it. At line 419, also change "A step with a change folder that waited" to "A step that waited, in a change whose folder has `runs/`,", since a hand-built change's waiting `check` now adds no `runs/machine-waits.jsonl` row.
- CHANGE: [context] plugins/factory/README.md:349: it says a check inside an agent's session never waits on cores because "its session holds slots for it". With per-command holds now the default, the session holds nothing and the command running the check holds the slot. Edit: "(its session, or per command the command that runs it, holds a slot for it)".

## Notes
- NIT: docs/REFERENCE.md:315: "keeps a hold … so the hand gate's hold counts" says "hold" twice over; "so its slots count on the board's machine strip" is plainer {docs S low}

**Done well**
- The "trial" wording and `SDLC_FACTORY_COMMAND_SLOTS` are gone from the docs I searched.
- The fallback list in both `REFERENCE.md` and the factory README now names the settings-file `env` prefix and the main checkout's rules, matching `command_slots()`.
- The timeout hook is described where a host would look, and `FEATURES.md` has its `command-timeout` entry.
- `AGENTS.md` now counts three files core writes for the factory to read.

**What I read**
- `intent.md` and `spec.md` (the output was truncated in the middle), plus `plan.md` and `notes.md`.
- `git status`, `git diff --stat`, and the diffs of the docs, the build skill, `factory.py`, `sdlc.py` and `tests/conftest.py`.
- I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, the factory README and the skills with `grep`, and read the passages around the hits. I did not read the named docs end to end.
- I ran no tests and no gate.
