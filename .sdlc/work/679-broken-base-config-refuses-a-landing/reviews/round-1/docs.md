VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:385: the new paragraph lists publish as refusing on an unparsable base config. `cmd_publish` refuses only when the repo is versioned (`if versioned and ...`). Say "publish, where it tags" or similar. {docs S low}
- NIT: docs/REFERENCE.md:385: a reader may take "close, drop" to cover every close. A close of a change whose merge already landed doesn't refuse (`not landed` guard in `_through_pr`). That is a corner case, so I'd leave it. {docs S low}

Done well:
- The REFERENCE.md paragraph sits in the pull-request landing section, where a reader looks for how `land` is read. It says the base branch with no config is still the defaults.
- The factory README's *commands* signal line now separates the change's own broken config (still a signal) from the base branch's (a refusal). That matches `landing._base_land` and `pr_refusals`.
- Both new docstrings say why the code refuses, rather than restating it.

I read the diff for `docs/REFERENCE.md`, `plugins/factory/README.md`, `scripts/closing.py`, `scripts/sdlc.py`, `scripts/retro.py` and `plugins/factory/scripts/landing.py`, plus `intent.md`. I didn't read `AGENTS.md`, `README.md` or `docs/CONTRIBUTING.md` in full. I checked them only through the diff. No path was deleted or renamed, and no key, flag or command was added or changed. Nothing in them became false, and no invariant needs a new line there.
