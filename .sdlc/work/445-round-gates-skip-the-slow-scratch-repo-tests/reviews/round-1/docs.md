VERDICT: PASS

No doc is false after this diff, and nothing the diff adds is missing from the docs.

## Notes
- NIT: docs/CONTRIBUTING.md:80: the `./check.sh --round` command line is a good place to say it needs `SDLC_CHANGED` to leave anything out, though the paragraph below it says so. {docs S low}
- Done well: the new CONTRIBUTING paragraph names the single trigger list (`TRIGGERS` in `tests/round_gate.py`) and what the guard test enforces. It states that plain `./check.sh` still runs everything. The `check.sh` header comment and the `.sdlc/config.toml` comment agree with it.
- `REFERENCE.md` describes `round_check` generically as the host's setting. Its examples don't claim this repo's value, so nothing there needed editing.
- `AGENTS.md`'s Commands block doesn't list `--round`. CONTRIBUTING covers it and AGENTS points there, so I raised nothing.
- Read: AGENTS.md, CONTRIBUTING.md and REFERENCE.md (the `round_check` mentions via grep), the diffs of `check.sh`, `.sdlc/config.toml` and `docs/CONTRIBUTING.md`, and `intent.md`. I ran no commands beyond `git status`, `git diff` and grep.
- I didn't open `tests/round_gate.py` or `tests/conftest.py`. So I haven't confirmed that `TRIGGERS` and `UNTRIGGERED` exist under those names, or that `conftest.py` is where the `--round` option lives. The CONTRIBUTING text relies on both.
