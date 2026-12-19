VERDICT: PASS

The spec's path is the evidence check. It now refuses a citation that sits inside a call the check can't split with a message that says why, and every other refusal reads as before. The six new tests pass.

## Notes
- **End-to-end path:** the change has no command a person runs. The path is `evidence_problems()` judging a reply, so I ran the new tests that drive it. They cover each of the eight reasons a call stays whole, for both the builder and behaviour roles. They also cover a `! ` citation, a plain chain that still passes, and a citation in no call or only part of a word, which keeps the old wording. The mend cause stays `never-run`. The prompt-sentence test passes for the builder, behaviour reviewer, resolver and mend prompts.
- **`checks.md`:** the change has none, so there is no check to read.
- **Gate:** I read the gate records (`build/land-1.gate.md` and `build/round-1.gate.md`) and did not rerun the gate.
- **Spec match:** the new refusal names the whole call, the reason and "run it on its own and cite that run". `command_parts()` returns what it always did. The new code only changes a refusal's wording, so nothing refused today passes.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_evidence_record.py -k "kept_whole or other_citations or evidence_prompts"
```
