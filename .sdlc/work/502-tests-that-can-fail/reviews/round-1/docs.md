VERDICT: PASS

I found nothing false or missing in the docs. I didn't run any commands; I checked the claims by reading the diff and `check.sh`.

## Notes
- The new `docs/CONTRIBUTING.md` text says a plain `check.sh` run takes five steps. That matches `check.sh`: ruff check, ruff format --check, pytest, and two `claude plugin validate` calls.
- The `unreleased()` change keeps the rule in `AGENTS.md` true: release, publish and measuring never read the register. `unreleased()` now takes its open changes from the change folders, not from `analyze()`. The docstring says so.
- The new "A test that can fail" section is self-contained. It doesn't repeat other docs, and its pointers (`unreleased()` and `analyze()`, the pinned-copy tests) match the code.
- NIT: `docs/CONTRIBUTING.md`, "A test that can fail": `(502)` is cited as a bare change number, like the other changes cited in this repo's docs. {docs S low}
- Read: the diff of `docs/CONTRIBUTING.md` and `scripts/sdlc.py`, the `test_round_gate.py` diff for its step list, `check.sh`, and `intent.md`. `AGENTS.md`, `README.md` and `docs/REFERENCE.md` needed no edit.
