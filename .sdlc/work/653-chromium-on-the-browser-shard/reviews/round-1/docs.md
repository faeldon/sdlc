VERDICT: PASS

The docs match the diff, so I have no CHANGE lines.

## Notes
- NIT: docs/CONTRIBUTING.md:179-183: the sentence "Linux job installs it, so they always run there" sits just before the `SDLC_BROWSER=required` sentence. It is still true. It does not say that `check.yml`'s Linux job doesn't set `required`, so a missing browser there would still skip. Saying so is optional. {docs S low}
- Done well:
  - The CONTRIBUTING edits are short. They state the pin, which shard installs, the test that enforces the file list, and the `required` behaviour.
  - The `remote_gate.BROWSER_FILES` name in the docs matches `tests/remote_gate.py:147`. The intent said `test_board_browser.py`, but the code defines it in `remote_gate.py`, and the docs follow the code.
  - The `gate.yml` header comment and the `pyproject.toml` marker text were updated with the change.
- I read `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`. I grepped them for Chromium, Playwright and `SDLC_BROWSER`, and only CONTRIBUTING mentions them. I also read the diff and `intent.md`, and ran no gate or tests.
