VERDICT: PASS

## Notes

I found no Critical or High issues. These trust boundaries matter here:

- **`runs/held.md` in a worktree.** It is now read as approval to spend paid runs.
- **`hold.run` and `hold.approves`.** The skill takes these from `start`'s JSON and puts them into a bash command.
- **The base branch's `factory.toml` and `[commands] check`.** They feed the run digest.
- **`land --close`.** It now reads every open change's hold record after a close.

**STRIDE reasoning:**
- **Spoofing and tampering: a forged approving record.** `release_state()` will not start a record unless `vouched()` passes. `vouched()` needs a ledger line in the git common dir that matches the change, the record's path and a hash of its content. A worktree file that adds `APPROVES:` by hand is therefore never an approval. A plain hold never gets a ledger line and never approves anything (R4). In `cmd_hold`, a matching record that already exists is not re-vouched. A forged but identical file stays unvouched, so it fails safe.
- **Tampering: a forged or stale `--run`.** `cmd_hold` recomputes `run_digest()` and refuses on any mismatch. `--approves` has fixed choices (`build|spec`), and `RUN_RE` only accepts 64 hex characters. So the skill's substitution cannot inject anything meaningful, and no shell is involved (argparse).
- **Elevation: a change loosening its own approved run.** `_run_fields()` reads `factory.toml` through `git show <base>:…`, and `_base_check()` and `_sensitive()` also read the base branch, so a change cannot move its own digest. This matches the base-branch-only contract. D1 records the remaining gap: the question's own wording uses the checkout's config. That is a fidelity question, not something an attacker can exploit, since no agent runs on a held change before it is released.
- **Repudiation and replay.** `RELEASED:` is vouched before it is written and spends the yes. `held_approves()` and `release_state()` both treat a spent record as approving nothing.
- **Autopilot.** `cmd_hold` checks `autopilot_running()` before any branch, so `--approves`, `--release` and `--wait` are all refused under autopilot, as R12 requires.
- **The landing (`landing.py`, sensitive).** `released_by()` only reads. `_start_out()` is the old `cmd_start` with `record_closes()` moved out, and I grepped it for writes, `_vouch` and `record_` calls and found none. `RUN_STEPS`, locks and commits are unchanged, and no agent is started from the train.

**Medium and Low findings (not blocking):**
- **Low: replaying a vouched pre-release text.** The ledger vouches by content hash, and the line for the approving text written before release stays in the ledger. Anything that writes the old text back into `runs/held.md` while the change is still at a `HOLDS` stage would make it vouched and unspent again. The only window is an `approves: spec` release: the change stays at `stage: plan` while the spec-writer runs, and the spec-writer has no Write. So I don't see it as exploitable through the factory's own agents. A cheap hardening: have `release_state()` also refuse while `runs/` shows a session for this change already started after `SINCE:`. Or mark the earlier text superseded in the ledger.
- **Low: a race between `--release` and `fresh`.** `hold --release` checks the digest against the base branch, and `fresh` then rebases onto the base as it is at that moment. A base commit that lands between the two and changes `rounds` or the gate would start a run the yes didn't name. The window is seconds, and the gate itself still runs the base's check. Optionally, have `fresh` refuse if the base moved past the commit `--release` read.
- **Medium (robustness, not security): exceptions from `released_by()` after a close.** In `cmd_land_close`, `released_by()` runs after `sdlc.py close` succeeded, and only `OSError` and `ValueError` are caught. Any other exception from `_start_out()` or `release_state()` on some other change's tree, such as a `KeyError` or `AttributeError`, would lose the close's JSON and stop the train on a change that has already landed. Catching `Exception` there, or giving each change its own try, would keep one bad tree from failing the landing.

- NIT: plugins/factory/scripts/landing.py:2003: only OSError/ValueError are caught around `released_by()`, so another exception on an unrelated change's tree turns a finished close into a failed step {robustness S med}
- NIT: plugins/factory/scripts/factory.py:2234: an approving record's content-hash vouch outlives `--release`, so restoring the pre-release text re-arms it while the change is still at a HOLDS stage; consider refusing a release once a session started after SINCE {robustness M low}
- NIT: plugins/factory/skills/build/SKILL.md:757: one line runs far past the file's wrap width {style S low}

**Done well:**
- An approving hold is vouched before it is written. A plain record stays unvouched, so a hold made before this change can never be read as an approval.
- Each `why` is named separately, and every stop fails closed.
- The digest covers the base branch's gate and the `[review] sensitive` list, not only `factory.toml`.

**What I checked:**
- Read `intent.md`, `spec.md` and `decisions.md` (D1–D3 are open defaults; I'm not raising any decision).
- Read the full diff of `factory.py`, `landing.py`, `factory_records.py`, `sdlc.py`, `board.py` and both skills.
- Read `vouched()` and `vouched_text()`, and grepped `_start_out()` for writes.
- Read the gate record: attempt 1 failed (1 failed, 4928 passed), and attempt 2 passed with `claude plugin validate --strict` green. I did not run the gate myself.
