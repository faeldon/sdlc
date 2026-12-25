Only `AGENTS.md` still had conflict markers. `skills/setup/SKILL.md` and `tests/test_retro.py` were already merged cleanly, and I checked both. I'm writing up the result now.

## What I did

**AGENTS.md** (the *Setup: `drift()` and `readiness`* paragraph)
- **From main's side:** I took the whole newer wording. That covers "a wrong true skips a host's setup without a word", the staging by literal pathspec, the `work_rel()` note, and "a commit git refuses is unstaged again". It also covers "never pushes the base branch" and the `--check`-before-the-question line.
- **From 561:** I added its one new claim, the `/sdlc:setup tune` sentence. `tune` reads `sdlc.py tune` (`retro.tune()`) and each key's figures over the last `ARCH_LOOKBACK` changes by git reads alone. Its yes files seeds by `inbox-commit` before the config.
- **Dropped:** 561's shorter rewording of the sentences main had already extended. Keeping both versions would have repeated the paragraph.

**skills/setup/SKILL.md** and **tests/test_retro.py**: I left both as they stood.
- **SKILL.md:** it carries main's wording (the commit step, `pull-request.md`, "never pushing the base branch") and 561's `tune` additions (the `tune` argument-hint, the description clause, and the "With seeds" and "After the yes" steps).
- **test_retro.py:** the branches assertion is `{"drafts.md", "pull-request.md", "tune.md"}`, which covers both sides' side files.

I couldn't keep nothing from either spec.

## Noticed, left alone
- `tests/test_retro.py` has no test of its own for `retro.tune()`. Only the side-file set mentions `tune`. If 561's spec calls for one, it may live in another test file.

## Evidence

```
$ grep -n '^<<<<<<<\|^=======\|^>>>>>>>' AGENTS.md skills/setup/SKILL.md tests/test_retro.py   (no matches after the edit)
$ uv run --quiet --group dev pytest -q -n 2 tests/test_retro.py tests/test_skills.py
```

The pytest run passed (1072 passed). I didn't run the `grep` as a negated check, so I haven't confirmed its exit status.
