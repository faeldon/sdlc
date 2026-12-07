VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:928: the hand gate is said to be ranked by its dependents and its wait, but a `factory.py urgent` mark on its change also moves it up (`_queue_at()` reads the marks). Add "or ahead of other `normal` gates when you mark its change urgent". {docs S low}
- NIT: docs/REFERENCE.md:753: the section on what the board shows doesn't mention the new gate queue strip. The factory README and `board.py`'s docstring do, so a short pointer there would be enough. {docs S low}

**Kept changes that touch docs, both made:**
- **Aging sentence:** `plugins/factory/README.md` now says an aged `normal` gate goes ahead of fresher build gates and still behind every landing's gate, in the words asked for.
- **Running `urgent`:** the README now gives the runnable `uv run` line, `--clear`, where to run it and how to find the plugin folder. The command and flag match `cli_urgent()`. The clone path matches the `Read from:` row of `claude plugin list`, and the GitHub-install path matches the cache layout on this machine.

**Done well:** the `urgent` instructions cover both ways the plugin can be installed, so a reader doesn't have to guess where `factory.py` is.

**Read:**
- **Diffs:** `AGENTS.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`, plus `git status`.
- **Change files:** my round-1 review.
- **Code:** `cmd_urgent()`, `cli_urgent()`, `gate_dependents()`, `_queue_at()`, `gate_queue()` and `_hand_dependents()`.
- **Commands:** `claude plugin list`, a listing of the plugin cache, and greps of the docs.

I didn't re-read `README.md` or `docs/CONTRIBUTING.md` in full. Round 1 passed them, and the rework's changes give no sign of making them false.
