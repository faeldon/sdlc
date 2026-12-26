VERDICT: PASS

There are no Critical or High findings. Both security answers from round 1 are built. The landing round itself changed only one block of `plugins/factory/README.md`, a list of files.

- NIT: plugins/factory/scripts/factory.py:14347: rebuild the branch and worktree from the seed id rather than reading them back from `state.json` {robustness S med}

## Notes

**The decisions from round 1 are both built:**
- **D1 (the write grant):** done. `plugins/factory/skills/spike/SKILL.md` no longer grants plain `Write`. Its only edit rule is `Edit(.sdlc/reports/spikes/*/findings.md)`, and Step 2 says that any other write asks the person first. That breaks the path from a write with no prompt to `spike --check` running what was written, which was the risk behind D1. `state.json` can no longer be written without a prompt either.
- **D2 (the `why` field):** done. `_spike_row()` (factory.py:14385–14393) writes `why` only when it matches one of the two reasons it builds itself from trusted state. Anything else becomes `sdlc.py branch-figures failed (exit N)`, so no command output reaches the committed `runs/spike.jsonl`.

**Trust boundaries, checked again on the whole diff:**
- **The seed id:** `ENTRY_ID_RE` checks it before any path is built, in `cmd_spike` and `_spike_refusals`. `remove_spike_folders()` only deletes folders named by ids from `_group_of()`, and never one that still holds a `state.json`.
- **The rows behind `Sdlc-Spike`:** `closing._spike_keys` reads `runs/spike.jsonl` from the change's own branch through `git show`. A row passes `spike_rows()` only if every key is in `SPIKE_ROW_KEYS`, `seed` is a string and `kept` is a boolean. `_seed_keys` sums the figures as numbers. A tampered string value raises `TypeError` inside the `try` in `measure_change`, which leads to `rework=failed`. It never reaches the trailer text, so the `Sdlc-*` trailers can't be injected into.
- **`sdlc.py branch-figures`:** it checks `--since` with `fromisoformat` and reads transcripts through `metrics.py` alone. It writes nothing and returns only numbers, and it is not in `READ_ONLY`.
- **The check command:** it still comes from the base branch's committed config (`_base_check`), through `_run_check()` and the machine pool.
- **Destructive git:** `worktree remove --force` acts only on the worktree git lists for `sdlc-spike/<id>`. The branch is deleted with `-d`, never `-D`. Nothing is pushed or committed.
- **The merge resolved while landing (`land-1.md`):** it combined two entries in a README list, with nothing that bears on security.

**Low (unchanged from round 1, risk now lower):**
- `_spike_end` and `_spike_drop_branch` still take `state["branch"]`, now at lines 14379 and 14409.
- `_spike_begin` still takes `state["worktree"]`, at line 14216.
- Since D1, the session can't change `state.json` without a prompt, so this is now a robustness nit (repeated above as it was worded in round 1, since the patch didn't make it), not an exposure.

**Medium:** none.

**Gate record:** I found no `build/land-1.gate.md` in the change folder. Only `round-1.gate.md` and `patch-1.gate.md` are there, both PASS. `land-accept.md` shows the acceptance check passing on build `5f7fece9`. I'm relying on the factory having run the gate before this review started; I didn't look for the record anywhere else.

**What I checked and ran:**
- I read the change's intent, `decisions.md`, `land-1.md`, `patch-1.md`, the gate records, my round-1 review and the full spike skill.
- I read the whole diff from `f758489e` to HEAD for `factory.py`, `metrics.py`, `sdlc.py`, `closing.py`, `run_records.py` and `retro.py`.
- I checked that `_reports()` keeps `.sdlc/reports/` out of git with its own `.gitignore`.
- I ran only read-only `git` and `grep` commands. I ran no tests and not the gate.
