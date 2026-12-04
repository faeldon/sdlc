VERDICT: PASS

The spec's named test files pass: 895 tests, covering depth, loop, docs, skills, modules and prompts. The factory README's docs-round line (R13) is pinned by `test_readme_names_the_docs_round`, which ran in that set. The repo gate's record for this round ends green. Its first attempt failed on one unused `capsys` fixture, and attempt 2, on the fixed build, passed.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- The spec names no end-to-end command beyond a paid factory run, which it says no requirement rests on. I ran the closest path its own tests exercise instead: the named test files above. They cover the `verdicts` flow (rework, gate, review with `missing: ["docs"]`, approve) and the question and preview wording.
- I did not run `factory.py start` on a scratch repo for the question text. `test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full` and the updated question tests cover it.
- I did not run the gate. Its result is the record in `build/round-1.gate.md`: attempt 1 FAIL, attempt 2 PASS, header `GATE: PASS`.

## Evidence
$ cat .sdlc/work/271-light-last-round-doc-rework/build/round-1.gate.md
$ uv run --group dev pytest -q -n auto tests/test_factory_depth.py tests/test_factory_loop.py tests/test_factory_docs.py tests/test_skills.py tests/test_modules.py tests/test_prompts.py
$ ls .sdlc/work/271-light-last-round-doc-rework/
