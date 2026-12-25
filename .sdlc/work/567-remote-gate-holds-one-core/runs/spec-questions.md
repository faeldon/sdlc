
Questions I settled from the code:
- **How does the factory know a gate runs remotely?** Through a base-branch key,
  `[commands] round_remote`, read before anything runs, with exit 75 handed back to the factory.
  Reading the command's text and having the command ask the pool are both rejected above.
- **Is the fallback a second attempt?** No. It is one attempt in the same record. `Command:` names
  `round_check` and the tail holds both outputs (R5).
- **What does `./check.sh --round --remote` do when you run it yourself?** It exits 75 with the
  helper's reason and `./check.sh --round` named as the gate to run here, and runs nothing local
  (R12). If you'd rather keep the automatic fallback when you run it yourself, the factory needs a
  second command form, and the older-worktree problem below stays either way.
- **What does the remote wait hold?** One agent slot, admitted as agent steps are, so it takes no
  gate turn and declares about one core. No new kind (R2).
- **Should a step that holds nothing fill cores the head of the queue can't use?** Left out as a
  separate idea, as the notes suggest. It's worth filing as its own seed.
- `machine_pool.py` and `run_records.py`, named under the intent's *Affected*, need no edit (see
  *What isn't edited*).

Left for you:
- **Worktrees branched before this lands.** Their old `check.sh` still falls back on its own. Once
  the base branch names `round_remote`, a round gate there whose remote can't run would run the
  local round gate inside one agent slot, until the change rebases on the base branch. This is
  rare: only open changes, and only when the remote can't run. Accept it, or name a new
  `check.sh` form that the old `check.sh` refuses. That turns the problem into a red gate the
  builder may try to fix, which I think is worse.
- **`run_digest()` without `round_remote`.** A held run isn't asked again if only `round_remote`
  changes on the base branch. Say if you want the yes to cover where the gate runs; that is four
  callers.
- **`Command:` after a fallback.** It now names `round_check`, the command whose exit is
  recorded, rather than the one command `check.sh` used to run. The intent's constraint says the
  record doesn't change; its lines don't, but this one line's meaning moves.
- **One remote run is already in this machine's gate history** as a local `gate` row. It's left to
  age out: it can't move the 90th percentile of the last 20.

Nits: I took in 2026-12-25-14 (cost S, on `tests/remote_gate.py`, which this design edits) as
R14. I left none.

Design notes:
- **Your decision** (about one core while it waits, a full share only on the fallback): R2 and
  R4.
- **The supervisor's readings** (sizing never reads remoteness, fall back before the full share is
  taken, history is skewed, the landing gate keeps its share): R2, R4, R9 and R10. Its idea of
  telling remoteness from `--remote` on the command is under *Alternatives rejected*.
- **The queue behind it:** fixing the reservation means the remote gate no longer holds the 10.5
  cores that 559's gate waited for, which in turn held up 558. The idea of filling idle cores is
  not taken (above).
- The notes and the intent don't disagree, and the notes name no image or file I couldn't read.
