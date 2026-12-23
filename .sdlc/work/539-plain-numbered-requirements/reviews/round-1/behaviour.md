VERDICT: PASS

The change does what the intent's Approach describes, and I found nothing to send back.

- **Spec edits:** on a plain-numbered spec, `amend` adds `4.` after three items. `change`, `drop` and `move` keep the item's number.
- **Specs in history:** 21 of the 279 `spec.md` versions read as plain-numbered. On all of them the factory and `metrics.requirements()` read the same ids. Every edit I applied kept those ids, and `amend` added exactly one.
- **`verdicts`:** the change's test reads past a `change R2 to:` answer on a plain spec, names `rewrite`, and then moves on to `review`.
- **`instruct --clear`:** `--help` lists the flag. The tests run it through `factory.main()` and cover clearing either part or both, plus the refusals.

## Notes

- **`checks.md`:** the change folder has none, and no `spec.md` (Tier 1), so there are no acceptance checks to assess.
- **Gate:** `build/round-1.gate.md` records PASS (`./check.sh --round`, round scope, exit 0). I did not rerun it.
- **Live ledger:** I didn't run `instruct --set --clear` against one. It is the person's write and is refused in an agent's session, and I did not work around that.
- **First test run:** its `-k` filter also applied to `tests/test_supervisor.py`, so I ran the supervisor's clear and set tests separately.
- **Diff against `main`:** `git diff main` also lists files this change didn't edit, so I reviewed the uncommitted changes with `git diff HEAD`.

## Evidence

```
$ uv run --group dev pytest -q -n 1 tests/test_factory_loop.py -k "plain or keeps_a_plain or amend or rewrite or move" tests/test_supervisor.py
$ uv run --group dev pytest -q -n 1 tests/test_supervisor.py -k "clear or set or flag"
$ uv run --group dev pytest -q -n 1 tests/test_skills.py -k instruct
$ uv run --group dev python <tmp>/tmp.qAipbxBs6N/hist.py
$ uv run --group dev python $TMPDIR/edge539.py
```
