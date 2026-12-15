
Resolved:

- **Open question 1 (`main()` or reading phases):** `main()`. Every child and every wait empties the memo (R2, R3), the two long-running loops run without one (R4), and an AST test keeps future call sites honest. Today 6 of the ~31 `subprocess` sites empty it. R2 lists the ones that don't, from `factory.py`, `landing.py` and `autopilot.py`.
- **Open question 2 (the in-process step and `_GIT_MEMO`):** yes. The step starts with no memo of its own and the parent's is emptied afterwards, as across a real process boundary (R6). The refusal goes.
- **Open question 3 (which `sdlc.py` reads):** no memo in `sdlc.py`. `_change_trees()` gets the structural fix (R8), the common dir becomes a per-checkout constant (R9), and the detected trunk is already cached in `_TRUNKS`. A `[git] base` set in config needs no git.
- **Open question 4 (test-setup git):** none of it here. Proposed as a fixture-template change afterwards (see *Alternatives rejected*).
- **No nits taken in.** The intent names none, and the prompt offered none on these paths, so the Requirements section has no `Nits taken in:` line.

Left for the person:

- **Is per-call enough for `change_dirs()`?** The intent's outcome says "a `sdlc.py` command reads its change folders … once". This spec makes each call cost one git process (R8) but doesn't keep the list across calls in a command. Caching it per command would cut a few more processes from `status` and `board`, but `new` and `close` change the list mid-command, so it needs a rule for when the list goes stale. If you want it, it needs a requirement saying which commands may keep it.
- **R11's bar:** at most half of the old count for a driven train of two. A firmer number would need a measurement first. Say if you'd rather fix the absolute bound now.
- **Lowering `STEP_GIT_BOUND` (175):** left to the builder's measurement. Say if you want it lowered as a requirement.
