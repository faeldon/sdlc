VERDICT: PASS

The spec names no command a person would run. Its Verification is the three test files plus `./check.sh`, and the paid cases and factory run are the person's. So I ran the closest path: the spec's named test files against the rebased diff.

- The diff has no conflict markers, and the code matches R1–R8:
  - `read_ledger()` gives each line a `version`, set only for lines the person decided and never for looks or autopilot's answers.
  - `cmd_ask()` compares a line's words with `KEPT_ANSWER`, so a kept default that ends `@ v3` still counts as kept.
  - `_task()` adds `common versions` to every builder task, and the `decided` branch adds `decided version`.
  - `version_mismatches()` and the review branch tell one reviewer, `code` first.
  - `PROMPT_PARTS` declares all three new parts.
- 718 tests passed across `test_factory_decisions.py`, `test_prompts.py` and `test_skills.py`.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- The gate record `build/round-1.gate.md` says `GATE: PASS` with exit 0. I did not rerun the gate.
- The paid `run-cases` and the factory run the spec leaves to the person were not run.

## Evidence
$ git diff bd2ec8f68611aa155e8b0985996fb130b5a6196c...HEAD --stat
$ cat .sdlc/work/274-decision-records-version/build/round-1.gate.md; ls .sdlc/work/274-decision-records-version/ .sdlc/work/274-decision-records-version/build
$ cat .sdlc/work/274-decision-records-version/spec.md .sdlc/work/274-decision-records-version/build/land-1.md
$ git diff bd2ec8f68611aa155e8b0985996fb130b5a6196c...HEAD -- plugins/factory/scripts/factory.py
$ uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_prompts.py tests/test_skills.py -n auto
$ ls .sdlc/work/274-decision-records-version/checks.md; git status --short | head
