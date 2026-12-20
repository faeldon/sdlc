I've built the change: a slow-gate step the person answers `done` or `not needed` no longer counts as an answer the build doesn't follow, in either the factory's copy or core's. The four touched test files pass (562 tests), and ruff check and format are clean. I didn't run the whole suite; the gate will. Nothing is committed.

**Plan.** `plan.md` has one slice plus the README sentence. The build matches it, so I didn't change it afterwards.

**Slice: the rule in both copies, test first**
- **`factory.py`:** `before_build_raises()`'s two options are now one constant, `BEFORE_BUILD_OPTIONS`. The answer words, `BEFORE_BUILD_ANSWERS = ("done", "not needed")`, are read from it, so the options are written once. A new `slow_gate_settled()` checks for a blocking line whose text starts with `BEFORE_BUILD_TEXT` and whose answer is one of those two words (version dropped, trimmed, any case). `unbuilt_answers()` skips such a line before deciding whether it changed. Every other line is read as before.
- **`scripts/factory_records.py`:** copies of `BEFORE_BUILD_TEXT` and `BEFORE_BUILD_ANSWERS` under the factory's names, so the existing name-pinning test compares them automatically. `unbuilt()` has the same skip.
- **`plugins/factory/README.md`:** the *A step only a person can take* paragraph now says such a step asks for no patch round, and that one answered in the person's own words is built as a direction.

**Tests added**
- `test_a_slow_gate_step_answered_done_is_never_unbuilt` in `tests/test_factory_decisions.py`. The fixture comes from a real `decisions` run and has four lines:
  - D1 is a plain blocking line answered `done`, so it stays changed.
  - D2 is a step answered `done` and D3 one answered `Not needed @ v1`; neither counts as unbuilt.
  - D4 is a step answered in the person's own words, so it stays changed.
  - A later `- BUILT:` line clears D1 and D4.
  - `ask --answered D2,D3` says `ship` with nothing unbuilt.
  
  It failed on today's code because D2 and D3 came back unbuilt.
- `test_core_reads_a_slow_gate_step_as_the_factory_does` in `tests/test_modules.py`: core's `unbuilt()` reads the fixture the same way as `unbuilt_answers()`, with the records ledger and without (only D1 and D4), and the two copied names equal the factory's. It failed before core's copy was added.

`notes.md`: nothing left.

- DECISION: [default] Accept a slow-gate answer as settled in any case and with spaces trimmed (`Done`, ` not needed `), not only the exact lowercase words. Going ahead with that unless told otherwise.
  - OPTION: any case, trimmed — a tick written `Done` by hand still settles the step; any wording beyond the two options is still a changed answer
  - OPTION: exact lowercase only — follows the intent's "exactly" to the letter; `Done` would ask for a patch round
  - WHY: the existing landing-list rule (`BEFORE_BUILD_SETTLED_RE`) already ignores case, so the two readings agree

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_modules.py tests/test_factory_decisions.py tests/test_factory_loop.py tests/test_feature_map.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_modules.py tests/test_factory_decisions.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py scripts/factory_records.py tests/test_modules.py tests/test_factory_decisions.py
```
