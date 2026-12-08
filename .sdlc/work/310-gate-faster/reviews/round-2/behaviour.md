VERDICT: PASS

## Notes

**Kept changes.** The rework made all three:
- `test_train_run_ejects_a_gate_fault_and_lands_the_rest` now makes the first change the faulty one, and asserts that the second re-stacks and lands.
- `test_train_run_stops_at_a_kept_change_and_resumes` now keeps a change on the first one, and asserts that the resumed run lands the second.
- `test_the_memo_never_keeps_a_working_tree_or_index_read` is there and marked `portable`.

**End to end.** I drove a train of three in a scratch host with a check that fails on change two. Before every plain reading, I ran the real `factory.py train` from both the merge base and this change, restoring the state files in between.
- All 15 readings gave the same exit code and the same JSON.
- The train ended with `001-aa` and `003-cc` landed and `002-bb` ejected for the gate.
- Git calls, counted from git's trace, fell from 870 to 478. This counts each whole script run, so it differs from R2's in-process figures.
- `rev-parse --git-path` calls never rose.
- The spec's `GIT_TRACE=1` line shows nothing on stderr as written, because the factory captures git's stderr. I sent the trace to a file instead.

The memo tests and the portable `memo` selection pass. For the whole suite I rely on `build/round-2.gate.md`, which is green.

**R8 timing.** The two reworked loop tests pass, but took 22.7 s (kept change) and 20.1 s (gate fault) at a load average of about 50 to 60. Both are over the 15 s line at this load. They now do more work than in round 1, because each re-stacks and lands a second change. I did not re-time the other four.

**`checks.md`, read and not run:**
- **Slow train tests:** it would fail if run at today's load. I expect it to pass on a quiet machine, but that is an estimate from earlier load-to-quiet ratios, not a measurement, and the margin may be small. D4 and the builder's `PERSON:` line already leave this to the maintainer, so I raise no change or new decision. Run it on a quiet machine before the landing.
- **Removed tests are accounted for:** I expect a pass. The two names the diff removes are both under `## Tests removed`.
- **Cited tests still exist:** I expect a pass. The change touches none of the docs it reads, and neither removed name was cited when I read it in round 1.
- **Drifted files reviewed:** I expect a pass. All ten files have a row.
- **Nothing newly skipped:** I expect a pass. The only added lines mentioning "skip" that my search found are `# fmt: skip`.
- **Gate time recorded:** I expect a pass. All six keyed lines have numbers. `Suite after` (15258.4) is far above `Suite before` (6483.9), so these seconds are no evidence of a speed-up for M24.

## Evidence

$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider tests/test_train.py -k "memo or git_each or within_its_bound or run_of_sdlc_empties"
$ PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -p no:cacheprovider -m portable -k memo
$ uptime; PYTHONDONTWRITEBYTECODE=1 uv run --group dev pytest -q -n 0 -p no:cacheprovider --durations=0 tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_train.py::test_train_run_ejects_a_gate_fault_and_lands_the_rest
$ git show b7b6a5cc:plugins/factory/scripts/factory.py | diff -q - /tmp/310-behaviour/base/plugins/factory/scripts/factory.py && git show b7b6a5cc:plugins/factory/scripts/landing.py | diff -q - /tmp/310-behaviour/base/plugins/factory/scripts/landing.py && ls /tmp/310-behaviour/host
$ PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/310-behaviour/e2e_trace.py "$PWD" 'test ! -f bb.txt' round2
