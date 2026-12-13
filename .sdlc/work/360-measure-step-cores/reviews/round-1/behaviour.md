VERDICT: PASS

The end-to-end path does what the spec says for the steps I could run without a paid call. I found no failure.

## Notes

- **checks.md:** the change has none, so there is no check to predict.
- **End-to-end run:** I used a scratch repo in `/tmp` with a CPU-burning `[commands] check`, on macOS. My session sets `SDLC_MACHINE_HELD`, so I unset it for the run.
  - A `factory.py check` in a change with no `runs/` wrote no row. This is D1's default, still open in `decisions.md`.
  - With `runs/` present, `check` and a round's `gate` each added one row to `runs/machine-use.jsonl`. Each row had a non-zero `wall`, a `cpu` near 1 core, and `share`, `weight`, `nested`, `pool` and `peak_kb`.
  - After `sdlc.py ship` and `close`, the `Close` commit carried one `Sdlc-Use` line each for `gate` and `check`, in that order.
  - `sdlc.py retro` gave `pipeline.use` by step (cores, share, slots, ratio, `peak_mb`, `changes`, `n`), and per-change figures with `--metrics`.
  - The script's first `gate` exits 1 on purpose-independent grounds: no builder report existed yet. The second, with a report, passed.
- **Not run end to end:** `gate --land`, `gate --land --build`, `accept`, `precheck` and an `agent` session (a paid model call). For these I rely on the change's tests and on the gate record `build/round-1.gate.md`, which is green. That record is `Scope: round`, so the whole suite runs at the landing's gate.
- **Landing and the new file:** from reading `landing.py`, `_amend_record()` takes everything dirty in the change's folder into the commit, so rows written during a landing shouldn't block the close. I did not run a train.
- **Stale wording, not a failure:** `factory.py`'s module docstring (about line 77) and `cmd_check()`'s docstring still say `check` "writes nothing". In a change with a `runs/` folder it now appends a use row.

## Evidence

$ env -u SDLC_MACHINE_HELD -u SDLC_CPUS sh /tmp/use360.mEtKBp/e2e.sh "$PWD" /tmp/use360.mEtKBp
$ git status --short
