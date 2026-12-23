VERDICT: PASS

## Notes

No doc the prompt names says anything false after this diff, and nothing a reader needs is missing.

- `docs/REFERENCE.md:749-753` (*Templates*) now states both the fence rule and the `checks.md` exception. This matches `is_unfilled()`.
- `AGENTS.md:103-104` says two or more prompt lines outside a fence make a scaffold. This still holds for every file, `checks.md` included. It leaves out the extra case where fenced prompts in `checks.md` also count, which REFERENCE and the docstring both cover. The sentence was reworded with no added line.

**Done well:** the `checks.md` exception is explained to hosts where the scaffold rule is stated, with its reason (the fence is the check itself). The factory's comment also says why its copy leaves the exception out.

**Read:**
- The change's `intent.md`, `plan.md` and `decisions.md`. It is Tier 1, so there is no `spec.md`.
- `git status`, `git diff` and `build/round-1.gate.md` (PASS). I did not run the gate.
- A grep over `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for the scaffold, prompt-line and fence wording. I judged the docs from those matches and the diff, not from a full read of each file.
