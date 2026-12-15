VERDICT: PASS

No doc now says something false. Nothing in the diff needs a CHANGE.

- `AGENTS.md` and `docs/CONTRIBUTING.md` already show `--dist worksteal` in their gate commands, and CONTRIBUTING gains a sentence on what `worksteal` does.
- `docs/REFERENCE.md:350` shows `pytest -n "${SDLC_CPUS:-auto}"` as a generic example for a host's own check. It isn't this repo's gate, so it stays true.
- `README.md` mentions none of this.

## Notes
- NIT: docs/CONTRIBUTING.md:92: the added sentence is appended mid-paragraph, so the line now runs past the wrap width and ends "No test reads this machine's memory pressure:" on the same line. Rewrap it. {docs S low}
- Done well: every place that names the pytest invocation was updated in the same diff: `AGENTS.md`, `CONTRIBUTING.md`, `check.sh`, `round-check.sh`, CI, `test_times` and the tests that pin them. The `pytest-xdist>=3.2` floor is explained in the `pyproject.toml` comment.
- Read: the full diff, `AGENTS.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` around line 350. I also grepped `README.md`, `docs/*.md` and `.sdlc/*.md` for other `pytest -n` and `xdist` mentions. I ran no commands beyond reading.
