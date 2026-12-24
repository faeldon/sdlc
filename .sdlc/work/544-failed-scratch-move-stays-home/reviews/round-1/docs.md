VERDICT: PASS

## Notes

- I found no doc that this diff makes false. `plugins/factory/README.md:727-729` lists the new scratch-directory case. The module docstring and `_home_walk()`'s docstring in `evidence.py` both say a failed move under `<tmp>` now leaves the session at home, and any other failed move outside the checkout doesn't. That matches the code in `_scratch()` and `_home_walk()`.
- My search of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` turned up nothing that describes this rule, so none needs an edit.
- **Not covered by this round:** R1 in `decisions.md` asks for a second fix, for a cited command that holds a heredoc and continues after it, with a test. The diff doesn't include it, and `decisions.md` is newer than the build report. If the rework adds it, the changed docstrings and the citation rules in the factory README need checking again.
- **Done well:** the docstring says the evidence only shows `<tmp>` and states what is still refused, so the rule doesn't read as wider than it is.
- **Read:** `intent.md` (Tier 1, so there is no spec or plan), `decisions.md`, the build report and `git diff`. I ran `git status`, `git diff`, `git log`, `ls`, `cat` and `grep` over the four named docs, the factory README, the agent prompts and `evidence.py`. I searched the docs rather than reading each one in full.
