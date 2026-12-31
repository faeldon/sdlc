
**What I settled, and what I left for you**

Open questions I answered from the code:
1. **How `archive()` tells an issue GitHub closed from one an earlier run archived.** By both the text and the labels. The text above any part someone filed must match the rendered body, which is `told`'s existing comparison, so far made only for a dropped change. The managed labels must be exactly `_wanted()`. Both come in the view `_change_issue()` already fetches (`scripts/trackers/github.py`), so no extra call is made.
2. **Where close should keep the unread bug's note.** In the change's `PROPOSALS` entry, written by the same `_save()` that records its `Close`, under `_main_lock()` and replaced whole. It lives until `_forget_proposal()` at `delete branch`. The `Close` commit's `Sdlc-Fixes: … reported=unknown` lines name the ids for any landing, a local one included.
3. **Stop, or land the rest.** Stop. The intent's own Outcome says the train finishes the close "before it takes the next change". Landing the rest is under Alternatives rejected. If you'd rather it went on, say so: R1 and R4 would change.

Left for you:
4. **Repairing the issues already closed with the old text and labels.**
   - **Not at all:** history and the `Close` commits hold the record. The issues stay wrong, and retro (which reads only drop lines from closed issues) is unaffected.
   - **A one-off `sdlc.py` command:** a new writing surface on GitHub, which needs its own WAIT and tests. Better as its own seed.
   - **A one-off by hand:** nothing committed, but nothing checked either.

   This spec does none of them.
5. **The bug's claim that `status` lists nothing under Landing.** From the code, `ready_to_close()` already lists a shipped change whose worktree stands. For a `direct` entry, `proposal_said()` already prints `landing directly: /sdlc:close NNN finishes it`, unless `needs_of()` moves it to Needs you. R8 pins the wording ("landed, its close unfinished") for all three ways and adds the Train section's line. If you saw something else on 2026-12-31, I couldn't reproduce it by reading the code.

Noticed, not taken:
6. **A close that stopped at `delete branch`.** It leaves a branch and no worktree. `_close_target()` refuses to resume it ("matches no worktree"), so neither the train nor `status` can finish it. It's out of this intent's scope and worth a seed of its own.
7. **The *Writing a tracker* contract in `docs/CONTRIBUTING.md`.** It may describe the old shortcut for a host's own tracker. I didn't change the interface (R12). The docs check at ship should catch any sentence there that this change makes false.

Nits: none were offered with this change, and none are taken in. The idea 2026-12-31-50 is taken in as R13 and R14 through the intent's `idea:` line, not as a nit.

Design notes: none were named in the prompt, so I read none.
