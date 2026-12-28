VERDICT: PASS

## Notes
- NIT: plugins/factory/skills/build/SKILL.md:208-212: the reflowed quote leaves a short line (`> base's,`) and then a gap before the next line. Re-wrapping it would read better. {docs S low}
- Done well: the diff changes two things the docs could have gone stale on. Those are the build question's skip clause and the preview's `less` clause. The build skill's quoted form was updated to match `skips_clause()`.
- I grepped `README.md`, `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` for the old wording ("less any of", "skips with a reason", "builder skips"). None of them quotes it. The `left out` hits in those docs are unrelated.
- The rest of the diff is test-only: the fixture default flips to light depth, and the board card keeps its `left out` label. No doc describes either, so none needed a change.
- I read `intent.md`, the `factory.py` and `SKILL.md` diffs, and the docs named in the prompt. I did not read `tests/` closely, since no doc depends on it. I ran no commands beyond `git` and `grep`.
