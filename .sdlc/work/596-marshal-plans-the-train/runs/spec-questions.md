
**Resolved**
- **The intent's `STEPS`:** that is the build loop's list in `factory.py`. The train's steps are
  `TRAIN_STEPS` and `RUN_STEPS` in `train.py`, so `marshal` goes there and `STEPS` is untouched.
- **Is 581 in place?** Yes: `patch_round.py` has `train_rounds()`, `open_train_round()` and
  `stop_train_round()`, and `train.py` has `_round_step()` and `_patch_halt()`.
- **Called on every train, or two or more?** Two or more live changes, as recommended (R5).
- **What counts as a loop?** The same (patcher, broken) pair twice, the two changes different, as
  recommended (R8 (b)). 581's per-change halts are unchanged and come first.
- **Default model:** opus, as recommended (R1). Effort is left at the default `medium`; `[effort]
  marshal` changes it.
- **"Before a resolution is patched again":** I read this as before the resolver runs a second time
  on the same change's stack conflict in one train (R8 (c)), which is the "conflicts the same way"
  case in the Problem. A replayed or retried resolution doesn't count.
- **The signals check on a plan:** an order can only name changes the yes covered (R7). So no
  change whose signals you didn't see can come in, and the marshal has no answer that approves a
  signal.
- **Where the marshal's sessions are measured:** in the folder of the change each call is about,
  for the plan the first live change's. Its `Sdlc-Role` line appears on that change's `Close`
  commit.

**Disagreements, the intent winning**
- **Plan timing.** The intent says the marshal plans "at `train --begin`", and that begin checks
  the plan and falls back. I made the plan the train's first loop step, before any commit or stack:
  begin would otherwise start a paid session outside `RUN_STEPS`, the run lock and `--cancel`, and
  `agent` is the one place `claude` runs. The effect is the same (the order is set before anything
  stacks, checked, with a fallback). Say if you want it inside begin instead.
- **Repeated pair.** The notes say the script "stops on a repeated pair". The intent says it
  "calls the marshal" on one. I followed the intent.

**Left for you**
- **The landing question changes** (R17). For two or more changes it will say the marshal may
  reorder, put back or stop. This changes the words your yes approves, a Tier 2 contract. I judged
  it necessary, since the question today says "in this order". Confirm the wording is acceptable.
- **Resuming the marshal's session.** The notes allow it as a speed-up, and the intent recommends
  allowing it. This design always runs fresh and doesn't build resume:
  - Building it now adds a second path, and tests that prove the fresh path anyway.
  - Leaving it out keeps "the records are enough" the only way the marshal works.

  Say if you want it in this change.
- **A ruling that fails a check falls back to today's rule rather than stopping** (R11), while a
  forged reply stops (R13). The constraint allows either. Stopping would be stricter, at the cost
  of more stops.
- **Should the marshal be asked before 581's per-change halts**, so it could put a change back
  instead of stopping for you? Not in this design, since the intent keeps those limits as they are.
  It would cut stops further (O3).
- **The land skill's byte budget.** `SKILL.md` was within 8 bytes of its 33,000 limit when 581
  landed. This design adds only short mentions there and puts the rest in `resume.md`. If that
  doesn't fit, the room would come from moving the `commit` bullet's dispositions to a side file,
  which is seed 2026-12-26-26, an idea I haven't taken in. Say if it may come in here.

**Nits**
- **2026-12-26-27 (S, med, docs; `train.py`): taken in (R22).** 581 has closed, so its spec can't
  be amended. The fix is the code's own docstring saying D1 replaced R15's wording, and why.
- **2026-12-26-33 (S, med, tests; `tests/test_patch_round.py`): taken in (R23).** It pins today's
  behaviour: a patch gate on `round_check` tries `round_remote` first, and one on `check` never
  does. I judged that right, since a patch round's tree is uncommitted like a build round's, which
  `round_remote` already gates. If you want patch gates kept local, that's a different change.

**Design notes:** they name no image or other file, so nothing was left unread.
