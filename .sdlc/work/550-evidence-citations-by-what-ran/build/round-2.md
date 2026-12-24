The kept change and the nit are both done, uncommitted. The evidence, agent and module tests pass (479), and all four acceptance checks exit 0. I didn't rerun the whole suite, so that's left to the gate.

**KEPT, `evidence.py:929`: fixed.** Several commands in a row inside a longer call now pass the builder's rule only when the call tells the exit of every one of them. Otherwise the citation stops as `part-run`.
- **Unchanged:** a citation that is the whole call still takes the call's exit, and the behaviour check still only needs the call to have one.
- **Known red stays red:** if the last command in the row is known to have failed, the citation is judged red even when the earlier exits are untold. Without this, an older green run of the same commands would have cleared it.
- **Test:** the new `test_a_row_is_told_only_when_each_of_its_commands_is` covers seven call shapes, including the reviewer's three.
- **Seen red:** it failed on `test -f nope && pytest -q; git status` before the fix. It failed again when I removed the known-red clause.

**Nit, `$((…))`: done.** `INSIDE` gains two arithmetic cases and `NOT_INSIDE` one. With the `((` test in `_nested()` broken, `test_a_command_inside_an_unsplit_call` went red on `echo $((…))`.

**Correction to my round 1 report.** I said the new judge alone took one citation from 274, a `;` chain run as separate calls. In fact the chain ran inside one longer call, so its earlier exits were never told, and taking it was this same bug. Both judges now refuse it. The replay still shows no citation newly refused, and none refused as never run though it ran.

`plan.md` now states the rule and names the new test. There is still no `notes.md`.

- FINDING: The spec's Design says several commands in a row take the last one's exit, which contradicts R7: a failed or skipped earlier command would pass. I built to R7, so that Design sentence no longer describes the code.

## Evidence

```
$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_agent.py tests/test_modules.py -n 2
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
$ uv run --group dev python "$TMPDIR/checks.py"
```
