VERDICT: PASS

The `docs/CONTRIBUTING.md` addition matches `tests/conftest.py`. Both describe the `posix_spawn` wrapper on macOS, the `SDLC_TESTS_FORK_GIT=1` switch, and the case where a call goes through as given. I checked the doc text against the conftest diff with a grep, not a full read of it. `tests/test_spawn_git.py` exists, as the doc says it does.

## Notes
- NIT: docs/CONTRIBUTING.md:~107: the new paragraph leaves the following line, "`pyproject.toml` only gives the tests an environment…", running on from it. It makes one long paragraph about unrelated things, and a paragraph break before it would read better. {docs S low}
- Done well: the paragraph is short. It says what the switch is, where the tests pin the behaviour, and that scripts run as processes still fork their own git. It gives no restatement of the code.
- I read AGENTS.md, README.md, docs/CONTRIBUTING.md (the diff) and docs/REFERENCE.md (by grep for the terms). I also read intent.md and the diff of `tests/conftest.py`. I ran no commands beyond `git` and `grep` reads.
- I found no other doc that is now false. AGENTS.md's "Invariants" section doesn't mention the harness, and the feature adds no command or config key for a host to see.
