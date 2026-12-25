Fix made and tested. Nits: exit 5 unchanged; START_WAIT still from dispatch.

VERDICT: PASS

## Notes
- The kept security change is done. `attempt()` in `tests/remote_gate.py:333-335` asks `gh api repos/<mirror> --jq .private` before the scratch commit. It falls back unless the answer is `true`. `tests/test_remote_gate.py` covers the `false`, empty and `gh` error answers. They exit 75 and nothing is pushed. `docs/CONTRIBUTING.md` step 3 now says the mirror must be private and that the gate refuses one that isn't.
- Both round-1 nits are still true. I raised them in round 1 and the rework didn't touch them:
- NIT: tests/remote_gate.py:186: A shard whose files all have every test deselected by `--round` would exit pytest 5, which reads as a red `pytest` step. It is very unlikely with about 100 files over 4 shards, since left-out files still hold non-`tmp_path` tests. Mapping exit 5 to pass in `shard()` would close it. {robustness S low}
- NIT: tests/remote_gate.py:471: `poll()` measures `START_WAIT` from the dispatch, but `find()` can already have spent most of it waiting for the run to appear. A run found late gets almost no time to start a job. Restarting the clock once the run is found would fix it. {robustness S low}
- Done well: the privacy check runs before any write to the mirror, and its fallback message covers the case where `gh` can't answer.
- I didn't run any tests. I read the diff and the test names and assertions.
