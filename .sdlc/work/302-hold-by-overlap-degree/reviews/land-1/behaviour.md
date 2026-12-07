VERDICT: PASS

## Notes

**End to end.** On the rebased tree, I ran `factory.py start 008 --for build` in scratch clones with the base at `57d2a31f`, using the repo's real files and the other changes open in their own worktrees. All six cases matched the spec.

| Case | `hold.first` | What the question and preview showed |
|---|---|---|
| `evidence.py` only listed, one of its functions edited | false | `yes` first, `mentioned only`, hold on `typed` |
| A function other than the named one edited | false | `yes` first, `names named_paths, untouched` |
| The named function edited | true | hold first, then `yes`, `same code: named_paths` |
| A section of an agent file rewrapped | false | `yes` first, `layout only` |
| `depends_on:` with no shared path | true | hold first, `(depends_on)` |
| One wait in the same code, one not | true, on 988 only | the other overlap named after the clause, and a `Waits on:` line for each |

`git status --short` in each scratch change's worktree printed nothing after `start`, so it wrote nothing git would show.

**Tests.**
- The spec's `-k "wait or hold or symbol or overlap"` run gave 24 passed.
- I also ran `test_factory.py`, `test_factory_seed.py` and `test_train.py` together (R10), which gave 311 passed and 1 skipped, exit 0. That run took 695s, past the tool's 600s limit, so the harness moved it to the background. I waited for it to finish, and I don't list it under Evidence.
- The whole suite's result is the landing gate record, `build/land-1.gate.md`, which is green.

**`checks.md`.** The change folder has none, so there was nothing to read or predict.

**Not run.** The spec's person's check needs a live `/sdlc-factory:build` dialog. The seed form of the question was exercised only by the tests, not from the command line.

## Evidence

$ for c in list other same rewrap dep mixed; do echo "=== $c"; bash /tmp/b302land.pbUAbv/e2e.sh /tmp/b302land.pbUAbv/cited "$PWD" $c; done
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_factory.py -k "wait or hold or symbol or overlap" -n 4
