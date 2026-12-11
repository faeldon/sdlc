VERDICT: PASS

## Notes

- NIT: plugins/factory/scripts/evidence.py:45: "A move with no reset line keeps it away" is stated without exception, and the next paragraph then gives one (a failed call's move inside the checkout). Adding "but for the one below" would stop a reader taking the first rule as complete. {docs S low}

**For whoever confirms D3 (not a new finding):** the open default D3 assumes "the docstring says the evidence for it is Bash records only". The *A move inside the checkout* paragraph doesn't say that; it says "every committed record shows such a call's move never carrying". The rework didn't make this false, so I'm not raising it as a change. If D3 is confirmed as worded, that sentence still needs adding.

**Done well**
- The docstring's *A move inside the checkout* now covers both fixes in the rework. An echoed non-zero exit counts as a move, and a path with a backslash or a `:` drive is not inside. Both match `_home_calls()` and `_inside()`.
- The wording now says "no leading `~` or `-`", which fixes the round 1 nit about hyphenated folder names.
- The `plugins/factory/README.md` rule list and the `docs/REFERENCE.md` `by_cause` sentence still hold after the rework.

**Docs and commands read**
- I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` for the `cd` home, never-ran and mend-cause wording. I found nothing the rework makes false.
- I read the diff (its first 420 output lines, covering the docs and the source), the relevant parts of the `evidence.py` docstring and move logic, `spec.md`, `decisions.md`, `checks.md`, `build/round-2.md` and my round 1 review.
- I ran `git status`, `git diff` and the searches. I did not run the gate, any tests or the acceptance check.
