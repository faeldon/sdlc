VERDICT: PASS

The change does what the intent's Approach says.

- **Roles outside the builder and resolver:** a cited command counts as run when it is one stage of a `|` pipeline, or one command of a `;`, `&&` or `||` chain, in a call the session ran.
- **Builder and resolver:** a cited part is accepted only where the call's exit speaks for it. That means the last stage of a pipeline, or any command of an `&&` run that exited 0.
- **Hidden failure:** a `pytest … | tail` that exited 0 is refused with the new "ran only as part of … whose exit doesn't tell for it" message.
- **Quoting:** a `|` inside quotes or escaped is not a split point.
- **Unsplittable calls:** a call the script can't split safely (an open quote, `$(…)`, a heredoc, a background `&`, `|&`) stays whole.
- **Unchanged cases:** a part that appears in no call is still "never ran it", and a part of a call with no exit still reports no exit.
- **Fixture:** 248's round-2 behaviour check, run through `evidence_problems()` from its recorded session, reports no problem.

The two open questions in the intent were answered as its draft proposed: the behaviour check's cited `pytest` counts as run, and the builder prompt is unchanged. I raised no decision.

## Notes

- **Gate:** the round-1 gate record is `GATE: PASS` on `./check.sh`, exit 0. I did not rerun it.
- **Diff scope:** `plugins/factory/scripts/factory.py` (`command_parts`, `_part_exit`, `_part_run`, and a branch in `evidence_problems`), `plugins/factory/README.md`, and `tests/test_evidence_record.py`.
- **Tests run:** all 25 tests in `tests/test_evidence_record.py` pass, including the 249 tests for splitting, the cited-part shapes, the exit limits, and the 248 fixture. The `-k 248` run selects only the fixture test, which passes.
- **`checks.md`:** there is none. The change is Tier 1 and its folder holds no `checks.md`, so I read none.
- **End-to-end path:** the intent names none beyond the 248 fixture. I ran the closest one, which is the test that feeds that fixture's reply and session record to `evidence_problems()`.

## Evidence

$ cat .sdlc/work/249-cited-part-of-a-command/build/round-1.gate.md
$ git diff $(git merge-base HEAD main) --stat
$ git diff $(git merge-base HEAD main) -- plugins/factory/scripts/factory.py tests/test_evidence_record.py
$ uv run --group dev pytest tests/test_evidence_record.py -q
$ uv run --group dev pytest tests/test_evidence_record.py -q -k 248
