I'm checking the landing round's merge, where this change was combined with 580. No new security issue turns up.

VERDICT: PASS

## Notes

**What this round changed.** The rebase brought in 580. Since then, `_bring_up_behind()` returns `kept`, the far-behind changes whose conflict git can't settle and which stay in the train, apart from `left`. The merge in `plugins/factory/scripts/train.py:598` calls `_record_left_out(state, left)` on `left` only, after `write_train()` and once the train has begun. So:
- **Changes kept in the train:** a change 580 keeps gets no stop record. It goes on to its first stack, as 580 intends.
- **A begin that refuses outright:** when every change is in `left`, begin still returns early through `len(left) == len(picked)`, before `_record_left_out`. It records nothing, as the Constraints require. `test_a_change_left_out_at_begin_records_its_stop` checks this.
- **No new input:** the merge reads no new input and adds no new write. The README now names only "another reason" refusals as left out, which matches the code.

**Where outside text comes in, and what it can reach** (same as round 1, checked again on the merged code):
- **Where it comes from:** the only outside text is `fresh_branch()`'s reason: git's or `sdlc.py base`'s output, which can include file names from the conflict.
- **`runs/land-step.md`:** each problem goes through `_placeholders()` and then `land_step_text()`, which turns all whitespace into single spaces. A newline in a file name can't add a fake `STEP:`, `AFTER:` or `- PROBLEM:` line. `AFTER:` is the constant `BEGIN_AFTER`.
- **`runs/ejections.jsonl`:** the row is JSON. Its fields are fixed values, the round and the train's `began`, with no outside text.
- **The board:** it builds every node with `textContent`.
- **`status`:** it prints plain text, and the only change to the reason is commas turned into semicolons.

**STRIDE:**
- **Spoofing and elevation:** nothing new. The way-on text in the need is advice for the person, and nothing runs it.
- **Tampering:** the write paths come from the train's own state (`worktree`, `work_rel()`, the change name), and earlier train steps already write to those paths.
- **Repudiation:** better than before. A change left out now leaves a record.
- **Information disclosure:** only the change's own git output, written to its own folder.
- **Denial of service:** one record per change left out. If the ejections row can't be written, that comes back as a problem rather than an error.

**Destructive operations:** none. Begin's left-out path still commits nothing, moves no branch and changes no register entry. It writes only the two uncommitted `runs/` files.

**`_record_land`'s new `after` argument:** `after` is reset to None for any step other than `stop` or `eject`. Callers that don't pass it behave as before.

**Low / Info:**
- **Info (unchanged from round 1):** `status` prints the begin reason to the terminal, git output included. A file name holding terminal escape characters could reach the screen. Problem lines already reached the screen this way before this change, and only the change's own author controls the file name. No action needed.
- **Robustness, outside this review's scope:** `_record_land` doesn't catch an `OSError` on its final `write_text`. If that write failed after `write_train()`, begin would raise with the train already begun. That is not a security issue, so I'm only noting it.

**What I checked:** I read `intent.md`, `decisions.md`, `build/land-1.md` and `build/land-1.gate.md`. The gate was green on `./check.sh --remote`, the full check. I also read the full diff from `8161cd11…`, the merged `_train_begin()`, `_record_left_out()`, `_record_ejection()` and `_record_land()`. I didn't run the gate or any tests.
