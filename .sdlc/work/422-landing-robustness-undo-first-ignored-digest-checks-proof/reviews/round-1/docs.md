VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:154: "back to its commit as it was before the train" doesn't cover a far-behind change that had no landing commit before `--begin` moved it. That change stays on the newer base, and only `train --stop`'s `moved_undo` names the way back (D1). One clause here or at the `[land] behind` text on line 158 would let a person find it. {docs S low}

Done well: the new behaviour is explained where it lives, in the docstrings of `_landing_hashes()`, `_bring_up_behind()` and `_back_to()`. `_tree_hashes()`' docstring was corrected to name its new readers, and `accept_build()`'s to say what the digest now leaves out.

I checked AGENTS.md (lines around 364–376), README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md (including 2075–2095), plus plugins/factory/README.md and the land skill's eject and stop text. Nothing the diff changes makes a line in them false:
- "Pre-train commit" and "as it was before the train" still hold for a change put back to its pre-move commit.
- "Changes the tree" still describes a red gate.
- The arbiter's README description is unchanged by the new `checks.md` clause.

I read `intent.md`, `plan.md`, `decisions.md` (D1 is an open default) and the diff of `plugins/`, and grepped the docs for behind, pre-train, stop, ignore, digest and arbiter terms. One command exited 75 for lack of slots and ran on its retry. I ran no tests or gate.
