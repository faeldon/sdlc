VERDICT: PASS

## Notes

- NIT: plugins/factory/README.md:353: "what it used, its children's CPU seconds and their peak memory over its wall time" reads as if the peak memory were divided by wall time. Say "its wall time, its children's CPU seconds and their peak memory". {docs S low}

**Both kept docs changes were made**
- `plugins/factory/README.md:352` now says every step with a change folder adds a use row, whether it waited or not.
- `docs/REFERENCE.md` (in the `Sdlc-Use` paragraph under *Metrics*) and `plugins/factory/README.md:358-361` now give the exception: a `check` on a hand-built change does gain a row if it had to wait, because the wait row has already made `runs/`.

**Done well**
- *Metrics* states the limits plainly: CPU is a lower bound, the peak is the largest single process's, and a missing line means unmeasured, never 0.
- `cmd_check()`'s docstring no longer says it writes nothing. It now names the wait and use rows it writes.

**What I read**
- `decisions.md`, my round 1 review and `build/round-2.md`.
- The diff of `docs/FEATURES.md`, `docs/REFERENCE.md`, `plugins/factory/README.md` and `factory.py`.
- The sections of `docs/REFERENCE.md` and the factory README about the use and wait records.
- I searched `README.md`, `AGENTS.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for the new names. Only `REFERENCE.md` mentions them, and I didn't reread the other three this round, since the rework made nothing in them false.
- Commands: `git status`, `git diff`, `ls`, `cat`, `grep` and `sed -n`. I ran no tests and didn't run the gate.
