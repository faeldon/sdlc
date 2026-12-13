VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:2118: the edited line "and `wait_rest`, … A moment two of the timed ones share counts" runs well past the file's wrap width; rewrap the paragraph {docs S low}
- NIT: plugins/factory/README.md:699: the `runs/` file tree has no `runs/machine-waits.jsonl` line. It is described under *The gate queue*, and the tree already leaves out `ready-waits.jsonl`, so this is optional {docs S low}
- NIT: docs/REFERENCE.md:1755: the rework's edits to the `pipeline` paragraph left lines 1755, 1763 and 1789 well past the wrap width; rewrap it along with the other one (the long line cited above is now 2119) {docs S low}

**Kept docs changes from round 1: all three are done**
- `docs/REFERENCE.md` now says "as fields" for both the `ready_wait` and the `idle` splits.
- The `pipeline` paragraph lists `runs/machine-waits.jsonl`, says what `machine` is and points to *Metrics*.
- The *Speed* sentence names the waits for the machine.

**Done well**
- The new `machine` sentence points to *Metrics* rather than repeating it.
- The reworded refusal for an expired wait ("no attempt was recorded") is matched by the updated docstring and comments in `factory.py` and `landing.py`. No doc I read quotes the old wording.

**What I read**
- `build/round-2.md`, `decisions.md` and my round-1 review.
- The diffs of `docs/REFERENCE.md`, `plugins/factory/README.md`, `AGENTS.md`, `factory.py` and `landing.py`. The worktree is uncommitted, so these show the whole change, and I used the builder's report to tell what the rework touched. I did not read the test diffs.
- Line ranges and greps of `docs/REFERENCE.md` and `plugins/factory/README.md`, and greps of `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md`.
- Commands: `git status`, `git diff`, `grep`, `awk` and `sed -n`. I did not run the gate or any tests.
