VERDICT: CHANGES

- CHANGE: [context] plugins/factory/README.md:352: it says "Once such a step held its slots, it also adds a row to … `runs/machine-use.jsonl`". The "such a step" refers back to "A step with a change folder that waited" (lines 344-346), so it reads as if only steps that waited write a use row. In fact `machine_slots()` writes one for every step with a change folder that holds its block, whether or not it waited (`_use_end()` runs on both `yield` paths, including the no-wait one). Edit: "Every step with a change folder, whether it waited or not, also adds a row to the change's `runs/machine-use.jsonl` as it lets its slots go, failed or timed out included: …".
- CHANGE: [context] docs/REFERENCE.md:2179: it says "a change with no `runs/` folder (one built by hand) gets none", and plugins/factory/README.md:359-360 says "a `check` on a change built by hand leaves it as it was". This isn't true of a hand-built change's `check` that waited for slots past the grace. `_append_wait()` runs before the block and creates `runs/` (`_record_write(..., append=True)` makes the parent folder). `_use_end()` then finds the folder and writes a use row. `notes.md`'s first item records that the wait row creates the folder. Edit both to say a change with no `runs/` folder gets none, and that a `check` on a hand-built change leaves it as it was *unless it had to wait for the machine*, when the wait row has already made `runs/`.

## Notes

- NIT: plugins/factory/README.md:353: "what it used, its children's CPU seconds and their peak memory over its wall time" reads as if the peak memory were divided by wall time. Say "its wall time, its children's CPU seconds and their peak memory". {docs S low}

**Done well**
- `docs/REFERENCE.md` adds `runs/machine-use.jsonl` to the pipeline's record list and names `use` beside `machine`.
- *Metrics* states the limits plainly: CPU is a lower bound, the peak is the largest single process's, steps are never summed into one another, and a missing line means unmeasured, never 0.
- `docs/FEATURES.md` gains the `Sdlc-Use` entry.

**What I read**
- The change folder: `intent.md`, `spec.md`, `plan.md`, `decisions.md`, `notes.md`, and the first part of `build/round-1.md`.
- The diff of the docs, `factory.py`, `closing.py`, `factory_records.py`, `metrics.py` and `retro.py`. I didn't read the test diffs.
- `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, by targeted greps and the sections around each hit, not end to end. I also checked `plugins/factory/README.md`.
- `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` showed nothing this diff makes false.
- Commands: `git status`, `git diff`, `grep` and `sed -n` only. I ran no tests and didn't run the gate.
