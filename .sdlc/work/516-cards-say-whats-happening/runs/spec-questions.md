
**Resolved from the code**
- *Does a handover get a state of its own, or `stopped` with a flag?* A state of its own, `waiting`. Every deploy-record reader already reads an unknown state safely (the comment on `DEPLOY_RECORD`, 503). The train and autopilot already stop on any state but `done` (`train._deploy_stop()`, `autopilot.deploy_stop()`). So only the readers that word a deploy change, and the change is the same for each.
- *How much output is read for the person's command?* Only for a handover exit, and only the kept tails (20 lines per stream, 300 characters each): the newest JSON-object line with a non-empty string `command`, stdout first, then stderr. No other key is read (R3).
- *Where do the patch round's steps come from?* Its own records, read through `run_records.py`. There is no step file: `patch-verdicts` writes only `.done.md` or `.stop.md`, on `--record` (`patch_round.py`, `_record_patch_end()`). The records have a B or L round's shape, so `_round(folder, "patch", k, …)` reads them.

**For you to decide**
- **The policy edit.** Reading the JSON `command` partly reverses 488's "nothing read into what it prints". If you'd rather keep 488 whole, drop R3: `waiting` is then decided by the exit alone, and the card shows the deploy's last line, which will usually be that JSON line anyway.
- **The copy button.** The drawer gives the person's command a copy button (R8). If a command the host printed should be plain text only, R8 loses that copy.
- **The range.** Handover codes run from 2 to 125, narrower than `[park] exit`'s 2 to 255, to keep the shell's own codes from reading as a handover.
- **The landing's signal.** I left `land_deploy_handover` out of the landing's `CLOSE_KEYS`, so a change that sets it gets no `commands` signal. It changes how an outcome is worded, never what runs, and the train stops either way. Adding it would make such a change wait for your yes at the landing.
- **The orienting prompt.** I included the edit to `orienting.md` (R18), so the supervisor treats a handover as your step rather than a broken pipeline. The intent doesn't name it. Say if it should stay out.

**Left out on purpose**
- A put-back `shipped` change in a patch round still sits in the Landing column. `column()` is unchanged.
- The drawer's rounds table gets no P rows.
- The patch row has no timing bar.

Each could be a seed of its own.

**Known limit**
- A round with no review due reads `→ now: patching · reviews 0` for the moment between its green gate and its done record. The records can't tell "review due" from "not due" without the config and the diff, which `patch-verdicts` alone reads.

**Nits and notes**
- No nits were offered for this change, and none were taken in.
- No design notes were named, so none were read.
- The intent and the register entries agree.
