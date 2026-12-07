VERDICT: PASS

## Notes

**End to end.** I ran `factory.py start 008 --for build` from this build in scratch clones of the repo, using real files and with the other changes open in their own worktrees. Every case matched the spec.

| Case | `hold` | What the question and preview showed |
|---|---|---|
| `evidence.py` only listed, one of its functions edited | `first: false` | `yes` first, `mentioned only`, hold on `typed` |
| A function other than the named one edited | `first: false` | `yes` first, `names named_paths, untouched` |
| The named function edited | `first: true` | hold first, then `yes`, `same code: named_paths` |
| A section rewrapped | `first: false` | `yes` first, `layout only` |
| `depends_on:` with no shared path | `first: true` | hold first, `(depends_on)` |
| One wait in the same code, one not | `first: true`, on 988 only | the other overlap named after the clause, and a `Waits on:` line for each |
| `diff.external` and `color.ui=always` set | `first: true` | `same code: named_paths` |
| Italic section name wrapped across two lines | `first: true` | `same code: What to run` |
| Italic section name holding a code span | `first: true` | ``same code: `.sdlc/work/` and worktrees`` |
| Shared file deleted by the open change | `first: true` | `+0 -781 of 781 lines, same code: evidence_problems` |

- **Kept changes:** the rework made all of them. The diff flags and italic reading show in the runs above. The tests asked for are in `tests/test_factory.py`, including `overlap_of()` with no fork, which now returns `unread`.
- **Named tests:** `test_factory.py`, `test_factory_seed.py` and `test_train.py` gave 311 passed and 1 skipped. The whole suite's result is the round-2 gate record, which is green.
- **`checks.md`:** the change folder has none, so there was nothing to read or predict.
- **Not run:** the spec's person's check needs a live `/sdlc-factory:build` dialog. The seed form of the question was exercised only by the tests, not from the command line.

## Evidence

$ for c in list other same rewrap dep mixed extcfg wrapped codeitalic deleted; do echo "=== $c"; bash /tmp/b302r2.2LIG8L/e2e.sh /tmp/b302r2.2LIG8L "$PWD" $c; done
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory.py tests/test_factory_seed.py tests/test_train.py -n 4
