VERDICT: PASS

The docs still tell the truth after this diff.

- `docs/CONTRIBUTING.md:179-183` now says `SDLC_BROWSER=required` makes a browser test fail instead of skip. That matches the fixture (`_missing()`) and `remote_gate.BROWSER_ENV`.
- The new sentence on the first shard installing Chromium and carrying `BROWSER_FILES` matches `tests/remote_gate.py` and `gate.yml`.
- Round 2 only changed `tests/test_board_browser.py`: it added a test that goes through the `chromium` fixture. That change makes no doc false.
- The kept change was test coverage, not a doc fix, so it falls outside this review.

## Notes
- NIT: docs/CONTRIBUTING.md:182: "Linux job installs it, so they always run there" doesn't say that `check.yml`'s Linux job doesn't set `required`, so a missing browser there would still skip. This is still true. Saying so is optional. {docs S low}
- Done well: the doc change is two sentences, placed where the browser tests are already explained. It names the env var and says where it is set, without repeating the code.
- Read: AGENTS.md, README.md, `docs/CONTRIBUTING.md` (the diff and `SDLC_BROWSER` context), and `tests/test_board_browser.py`, `tests/remote_gate.py` and `gate.yml` for the claims. I found no `SDLC_BROWSER` mention in README.md, AGENTS.md or REFERENCE.md, and none is needed. I ran no commands beyond `git diff` and `grep`.
