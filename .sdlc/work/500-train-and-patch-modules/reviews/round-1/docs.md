VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:1566-1580: the paragraph says `land --close` is part of the landing's own code, but the `README.md` command table I didn't re-check may still list `train` and `resolve` as `landing.py`'s. I found no other doc line naming `landing.py` for them. {docs S low}
- Done well: the docs carry the split without repeating rules. AGENTS.md has the binding sentence and the `factory.train.<name>` reach. The CONTRIBUTING.md file table has a row for each new module. The factory README says "change a rule there, not here" and points to the docstrings. The `.sdlc/config.toml` change adds `train.py` to `[review] sensitive`, and the docs match it. `.sdlc/REVIEW.md` lists `patch_round.py` among the readers of what an agent writes.
- Checked: `cmd_patch`, `cmd_patch_verdicts`, `cmd_train` and `cmd_resolve` sit in the modules the docs name. I grepped `train.py` and found no commit call. Its `"commit"` hits are the names of the steps the train's reading returns and of records it reads.
- Read: AGENTS.md, docs/CONTRIBUTING.md, plugins/factory/README.md and .sdlc/REVIEW.md, each as its diff; and grepped README.md, docs/REFERENCE.md and docs/CONTRIBUTING.md. No `landing.py` mention in README.md or docs/REFERENCE.md goes stale. I didn't read the full `train.py` or `patch_round.py` docstrings.
- Ran: `git status`, `git diff` on the docs and config, and `grep` on the module files.
