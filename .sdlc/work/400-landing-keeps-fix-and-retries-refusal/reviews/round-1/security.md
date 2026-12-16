Nearly done: I've read the diff, the spec and the gate record. The verdict is PASS, with three low findings in the notes below.

VERDICT: PASS

## Notes

**Trust boundaries I checked.** There are three places where outside data enters the landing train:
1. **The `runs/land-fix-carried` file, which decides that a builder runs.** It is read only while the records ledger vouches for it (`carried_fix()` → `factory.vouched()`). It is written only after its ledger line (`_carry_fix()` → `factory._vouch()` before `write_text`). The words shown and made come from the person's ticked `(person, fix)` line in `decisions.md`, never from the file. `read_fix_words()` matches the id against a single-line regex (`^- \[x\] (R\d+) \(person, fix\): (.+?)\s*$`), so a forged file can't add text or line breaks to the question. The id goes into `land-fix --ask` as a list argument (`RUN_STEPS`), with no shell, and only after `read_fix_words()` has found the matching line.
2. **The authority to make a fix.** `_stored_fixes()` refuses `--by auto` and `--by autopilot` over a carried fix, and autopilot holds such a change before it begins a train (`land_batch()`). A batch with a carried fix gets a `fixed` signal, so it is never `clear`. So no fix is made without a yes whose question showed it (`Carried fix:` line plus the clause). The spec's WAIT contract holds.
3. **The worktree print that turns a refusal into a retry.** A changed print only re-reads the train. The step then reruns its own checks (`_land_readiness()`, `sdlc.py ship`, `resolve --continue`), so a refusal can't be got past by editing the worktree: a cause still there refuses again with a fresh print. A `gate` or `review` fault never sets `failed`, so it can't be retried. A retried resolve (R10) skips only the resolver session; `--continue`'s checks still run, and nothing is replayed from `runs/land-resolution` (289 R5 still holds).

**STRIDE, briefly.**
- **Spoofing and tampering of the carried file:** blocked by the ledger.
- **Elevation of privilege (an unattended landing with a fix):** blocked in both the script and autopilot.
- **Repudiation:** the put-back still writes its ejection row.
- **Information disclosure:** nothing new is logged.
- **Denial of service:** a retry needs the person's rerun, and the loop's stop on a refusal is unchanged.

**Destructive operations.** `_put_back()`'s new `git checkout <pre> -- <doc>` and `git rm -q -f -- <doc>` stay inside the change's own folder, on the fixed `FIX_DOCS` paths. Before the reset, `_amend_record()` sweeps any dirty records into the stacked commit, so whatever is restored or removed can still be got back from that commit, which is the undo it prints (`git reset --keep <kept>`). There is no force, stash or merge.

**Low findings:**
- **Low: an old vouch can be replayed.** A ledger line vouches for content (`R<n>\n`), not for a moment in time. After `land-fix --commit` deletes the carried file, a later write of the same bytes is vouched again. That could come from a builder session in a later fix, or from a checkout of an older commit. The impact is small: the id must still match a ticked person's fix line, the batch can't be `clear`, autopilot and `--by auto` are refused, and the person sees the `Carried fix:` line before saying yes. So it can only re-propose a fix the person already approved, openly. No change needed. If tighter binding is ever wanted, the file could include the train's `began` stamp.
- **Low: runs/ is left out of the print.** A cause that sits under the change's `runs/` (unlikely for any refusal today) would never look changed. In that case the reading stays `eject`, which fails safe.
- **Info: the print is only a trigger, not a security check.** A hash collision or an unrelated edit just reruns a step that checks itself.

- NIT: plugins/factory/scripts/landing.py:3631: `carried_fix()` matches a vouched file by content alone, so the same `R<n>` written again after `land-fix --commit` removed it reads as carried again. Putting the train's `began` in the file would tie it to one put-back {robustness S low}

**What's done well.** The carried file holds only an id, and the words are always re-read from the person's own ticked line. The `--by auto|autopilot` refusal is enforced in the script, not only in the skill. The print is used only to decide whether to rerun a step that checks itself, so it never stands in for a check.

**What I checked and ran.** I read `intent.md`, `spec.md` and `git diff` of `landing.py` and `autopilot.py`. I also read `read_fix_words()`/`FIX_WORDS_RE`, `vouched()`/`vouched_text()`, `_put_back()` in full, and the single caller of `_train_fail()` (landing.py:150). The gate record `build/round-1.gate.md` is `GATE: PASS`, from `./check.sh`, exit 0. I did not run the gate.
