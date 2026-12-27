VERDICT: PASS

## Notes

**What this round changed.** The landing round rebased 596 onto `ac13948`. The one conflict was in `tests/test_train.py`: the comment and value of `TRAIN_GIT_BOUND`, now set to 546 (`build/land-1.md`). It touches no code a trust boundary depends on. I reviewed 596's whole diff from `ac13948` anyway, against what I passed in rounds 1 and patch-1. None of the marshal's trust boundaries has changed, and the rebase broke none of them.

### Trust boundaries, checked again on the rebased tree
- **The marshal's reply (model output).**
  - **Filing:** `cmd_agent` vouches the reply (`_vouch`) before it writes it. `--role` accepts only `marshal`. The agent's tools are `Read, Grep, Glob`.
  - **Before acting:** `_settle_call()` stops the train on a reply the ledger doesn't vouch for. `runs/marshal-*.md` is in `RECORD_GLOBS`, so `land` refuses a forged reply or a forged checked record.
  - **Checking a ruling:** `marshal_check()` limits each call to the answers it takes. `order_refusal()` holds an `ORDER` to exactly the live changes, keeps `depends_on` and `[land] batch`, and refuses while a patch round is open. `PUT BACK` and `FAULT` must name a live change.
  - **No widening of the yes:** the ruling can't add a change, skip a gate or open a patch round under autopilot, because `patching()` is still gated by `TRAIN_PATCHERS`.
- **Model text reaching commands.** A `PUT BACK` `WHY:` becomes the ejection reason, which is stored in state and records. The `eject` step's argv is `("train", "--eject", "{change}")`, with no shell and no reason in it, so there is no injection path.
- **The fault evidence check (D3).** `_fault_refusal()` and `_fault_said()` match whole stripped lines with `EVIDENCE_MIN = 12`. This is still in the tree as patch-1 built it, and patch-2 changed nothing.
- **The landing question.** It still tells the person what the marshal may do for a batch of two or more (`MARSHAL_SAID`, `MARSHAL_SHORT`), so `RUN_EJECTS += "marshal"` stays covered by the yes.

### Carried, not raised again
- **Medium (patch-1):** pytest's or a runner's boilerplate lines can still serve as evidence when they appear in the named change's own earlier reds. This is the narrower form of the weakness D3 settled. It is the person's to file if they want it closed.
- **Low (round 1):** `_red_tail()` reads the red record without `vouched()`. This round didn't change it.

### Low (new note, not exploitable without a compromised builder)
`plugins/factory/scripts/train.py`, `_size_said()`. It counts the lines of each untracked file with `(tree / path).read_bytes()`, which follows a symlink.
- **What it allows:** if a change's worktree holds an untracked symlink to `/dev/zero` or to a FIFO, building the marshal's prompt hangs or exhausts memory, and the train stalls.
- **Who can do it:** only the change's own builder or the person can plant one, and either can already do worse through the gate.
- **Fix:** skip any path that is a symlink or not a regular file before reading it. The nit below says the same.

- NIT: plugins/factory/scripts/train.py:2756: `_size_said()` reads untracked files with `read_bytes()`, following symlinks; skip `is_symlink()` or non-regular paths so a planted link to `/dev/zero` or a FIFO can't hang the prompt {robustness S low}

### Done well
- With no reply, a reply that doesn't parse, or a refused ruling, the train goes on as it did before. A reply the ledger doesn't vouch for stops the train and names the file.
- Each call is a fresh session.
- `cmd_resolve()` allows only `runs/marshal-*.md` beyond what it allowed before, and `land` still checks those files against the ledger.

### What I checked and ran
- **Records read:** `build/land-1.md`, `build/land-accept.md` (PASS), `build/patch-2.md` and `build/patch-2.gate.md` (PASS, scope round, remote), `decisions.md`, and my round-1 and patch-1 reviews.
- **No landing gate record:** `build/land-1.gate.md` isn't in this folder. The train's tip gate is presumably filed in another change's folder. I relied on `land-accept.md` and the patch-2 gate.
- **Diff read:** `git diff ac13948…HEAD` for `train.py`, `factory.py`, `landing.py`, `patch_round.py`, `run_records.py`, `retro.py`, and the agent and prompt files.
- **Tests run:** `tests/test_train.py -k "fault or marshal or forged or order"` on one worker gave 24 passed.
- I did not run the gate, and I raise no decisions.
