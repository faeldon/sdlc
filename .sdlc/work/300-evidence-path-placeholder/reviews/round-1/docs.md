VERDICT: PASS

## Notes

- NIT: plugins/factory/scripts/evidence.py:30-33: the docstring says `<path-to-clone>` may stand for the main checkout or the worktree the command ran in, and "no other path". `_cloned()` rewrites any worktree under `.claude/worktrees/`, so a run in a sibling worktree gets the same key. Say "any worktree of this checkout". {docs S low}
- NIT: plugins/factory/README.md:351: "cited as `$ <command>`, exactly as it ran it" leaves out the `<path-to-clone>` form the check now accepts. Line 358 already points to the docstring for the check's rules, so adding "paths" to that parenthesis would be enough. {docs S low}

**Done well:** both new rules (the path placeholder, and a `! ` citation under `set -o pipefail`) are stated in `evidence.py`'s docstring, which is where AGENTS.md and the factory README send a reader. The behaviour reviewer's brief also tells the agent the placeholder form and to cite a variable as it ran, not its value.

**Why no CHANGE:**
- AGENTS.md (the Evidence paragraph, around line 381) hands the check's rules to the docstring, so it stays true.
- `docs/REFERENCE.md`'s notes on path placeholders in records (around line 888) and on mend causes (around line 1514) are unaffected.
- `README.md` and `docs/CONTRIBUTING.md` showed nothing about this behaviour in my search.

**What I read:**
- `intent.md`, `plan.md` and `decisions.md`. There is no `spec.md` in the change folder. D1 is an open default and I raise nothing new on it.
- The diff of `evidence.py` and the behaviour brief (part of the combined output was truncated), and the top of the round 1 gate record, which says PASS.
- `_placeholders()` in `factory.py`.
- A grep of AGENTS.md, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, the factory README and the agent briefs for the evidence, placeholder and pipefail terms, then the matching passages. I did not read those docs end to end.
