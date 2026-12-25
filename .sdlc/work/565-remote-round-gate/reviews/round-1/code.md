VERDICT: PASS

I found no Critical or Required findings. I read the diff against R1–R21 and the gate record, which is green. I ran no tests myself, and no `checks.md` section.

- **R1–R2** (`check.sh`): the `case` takes only the five argument shapes, and every other mix exits 2. Status 0 skips the local ruff and pytest steps, 75 runs the local `--round` steps, and anything else exits with that status. A caught signal gives 128+n, which hits that last branch, so the gate fails and doesn't fall back.
- **R3–R7:** all have code and a named test. These cover the mirror shape check, the temp-index scratch commit, the push and ref delete, the retry, and the `gate.yml` blob comparison. The mirror is reached only through the explicit URL, with `credential.helper` reset for those calls.
- **R8–R12:** the `changed` input is cut to the triggers, `changed_set` carries the unset case, and the shard split is greedy and deterministic. The verdict reads job steps, and `verdict()` also requires each job's `pytest` step. The red output strips prefixes and ANSI codes and ends on the run id.
- **R13–R15:** every printed line goes through `say()` and the mirror redactor. `BUDGET` and `START_WAIT` are enforced, the signal handlers cancel the run and delete the ref, and the sweep is limited to the caller's own login prefix.
- **R16–R18:** the workflow is dispatch-only with read-only permissions, inputs reach steps through `env:`, and the matrix has `fail-fast: false`. `round_check` is the remote form, and `land_rest` is gone.

The build report lists its departures from the spec, and `plan.md` records them. None of them changes behaviour in a way I'd object to.

## Notes
- NIT: tests/remote_gate.py:186: A shard whose files all have every test deselected by `--round` would exit pytest 5, which reads as a red `pytest` step. It is very unlikely with about 100 files over 4 shards, since left-out files still hold non-`tmp_path` tests. Mapping exit 5 to pass in `shard()` would close it. {robustness S low}
- NIT: tests/remote_gate.py:471: `poll()` measures `START_WAIT` from the dispatch, but `find()` can already have spent most of it waiting for the run to appear. A run found late gets almost no time to start a job. Restarting the clock once the run is found would fix it. {robustness S low}
- Done well:
  - Tests read the pushed commit from a local bare mirror rather than from the helper's own values, so R4 and R5 are checked independently.
  - A fault the helper doesn't expect falls back with exit 75, so an infrastructure fault never reads as a red build.
  - Redaction covers the checkout path as well as the mirror's name and URLs.
