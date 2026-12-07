VERDICT: PASS

## Notes

**End to end.** I ran `factory.py start 008 --for build` from this build in scratch clones of the repo, with real files and the other changes open in their own worktrees. Each result matched the spec:

| Case | `hold` | What the question and preview showed |
|---|---|---|
| `evidence.py` only listed, with one of its functions edited | `first: false` | `yes` first, `mentioned only`, hold on `typed` |
| A different function from the named one edited in `factory.py` | `first: false` | `yes` first, `names named_paths, untouched` |
| The named function edited | `first: true` | hold first, then `yes`, `same code: named_paths` |
| A section of `reviewer-behaviour.md` rewrapped | `first: false` | `yes` first, `layout only` |
| `depends_on:` with no shared path | `first: true` | hold first, `(depends_on)` |
| One wait in the same code and one not | `first: true`, `on: ['288']` | the other overlap named after the clause; a `Waits on:` line for each |

- **First attempts:** my first loop left out `--for build` and exited on usage. My first `depends_on` case used 288, which the cloned history already closes, so I reran it with 988. Both were mistakes in my setup, not in the change.
- **Named tests:** `test_factory.py`, `test_factory_seed.py` and `test_train.py` gave 306 passed and 1 skipped. The whole suite's result is the round-1 gate record, which is green.
- **Definition spans:** I compared `symbol_spans()` with Python's `ast` over every tracked `.py` file. All 6085 definitions match when counted from the `def` or `class` line, as R3 says.
- **Multi-line decorators:** the docstring says a span starts "from the decorators just above it". That holds for one-line decorators only. A multi-line one, such as `factory.py`'s `@command(...)` blocks, is left out of the span. R3 doesn't ask for decorators, so this is not a change.
- **`checks.md`:** the change folder has none, so there was nothing to read or predict.
- **Not run:** the spec's person's check needs a live `/sdlc-factory:build` dialog. The seed form of the question was exercised only by the tests, not from the command line.

## Evidence

$ S2=$(mktemp -d /tmp/b302.XXXXXX); echo $S2; sed 's/factory\.py" start 008 /factory.py" start 008 --for build /' /tmp/b302.j1Md27/e2e.sh > $S2/e2e.sh && for c in list other same rewrap dep mixed; do echo "=== $c"; bash $S2/e2e.sh $S2 "$PWD" $c; done
$ S3=$(mktemp -d /tmp/b302.XXXXXX); echo $S3; sed 's/288/988/g' /tmp/b302.Ae5JpW/e2e.sh > $S3/e2e.sh && bash $S3/e2e.sh $S3 "$PWD" dep
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory.py tests/test_factory_seed.py tests/test_train.py -n 4
$ S5=$(mktemp -d /tmp/b302.XXXXXX); sed 's/first = min(\[node.lineno\] + \[d.lineno for d in node.decorator_list\])/first = node.lineno/' /tmp/b302.*/spans.py > $S5/spans.py && uv run --group dev python $S5/spans.py
