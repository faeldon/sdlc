VERDICT: PASS

The change does what the intent says. The evidence check now reads a leading `! ` on a cited command, or on a cited part of a chained one, as "expects non-zero". It matches the record's run of the command with or without the `!`. A cited command the record never ran still fails, and a bare citation keeps the old exit rule. The behaviour reviewer's rule is unchanged. The builder's and resolver's briefs each carry the `! git grep -n "<old name>" -- docs` sentence.

The new tests passed: the negated-citation test, the negated-part test, the prompt-wording test, and the requirement-heading nit test. This round's gate record is `PASS`, exit 0, `./check.sh`.

## Notes
- `checks.md`: the change has no `checks.md`, so there are no acceptance checks to read.
- End-to-end path: the intent names no command a person runs. I used the closest path its own tests exercise: `evidence_problems()` judged against a session record, in `tests/test_evidence_record.py`.
- I did not run the whole suite. Its result is the gate record's.

## Evidence
$ head -20 .sdlc/work/255-expected-exit-evidence/build/land-3.gate.md
$ git diff --stat b34d2fff16344a54c3e1054cf21f2ec2ffa71384...HEAD
$ git diff b34d2fff16344a54c3e1054cf21f2ec2ffa71384...HEAD -- plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_loop.py plugins/factory/agents
$ uv run --group dev pytest tests/test_evidence_record.py tests/test_factory_loop.py::test_a_requirement_ends_at_a_heading -q -k "negated or heading or prompts_ask or 248"
