
**The intent's open questions, answered from the code**

- **Keep begin's move or drop it for a change git can't bring up?** Drop it for that change alone and keep it for everything git settles. A cleanly aborted conflict stays in the train unmoved, and its first stack meets the conflict where the resolver already runs. Removing the move for every change is under Alternatives rejected, because the intent's Outcome keeps it.
- **Can the resolver run on `fresh`'s rebase at begin?** No, not as it is. `cmd_resolve()`'s train path needs the train's `on`, the conflict stages `resolve --onto` keeps, and the landing round the stack opens (the `land-<n>` the marker names and the review reads). At begin there is none of these, and the work is only `fresh`'s temporary commit. With the conflict deferred, the change gets its landing commit first, at `commit`.
- **Does a resolution made this way count as "a resolved conflict no reviewer has seen" for the question's signals?** Not at this landing's question. The resolution is only made after the yes, at the stack. `resolution_signals()` raises it only on a later landing question while a kept resolution is still unreviewed (after a gate's ejection, as today).

**Nits**

- **Taken: 2026-12-25-25** (`closed_on_base()` trusts a subject alone). It is cost S, on `landing.py`, which this design edits, and the check it asks for is the shape `proposed_entry()` already reads. It is R10.
- **Left: 2026-12-25-26** (a resumed proposal falls through to `close --approved` on `stale`). It is S on paper, but `close --check` reports `stale` as one bit (`proposal_state()`'s `moved`). Telling "close's own unfinished push" from a moved base needs a new field from `scripts/closing.py`/`sdlc.py`, which this design doesn't edit. It also changes what a resumed landing does under its yes. It deserves its own spec.

**Design notes, accounted for**

- "Treat the begin-time conflict the same as a stacking conflict": R1–R3.
- "It stays left out only when the resolver can't settle it, and then shows under Needs you": met by the stack's existing failure path. `_land_refused()` records a landing stop, which `needs_of()` shows. No new code is needed for it.
- "That is bug 2026-12-26-4": not taken in. After this change, that bug only applies to begin's remaining refusals (base not running, a failed abort and the like), which still eject with no stop record. It is its own change.
- The notes and the intent don't disagree. The notes name no image or file I couldn't read.

**Left for you to decide**

1. **"Put back with why" in the Outcome.** I've read this as the stack's existing behaviour. A resolver that can't settle the conflict, or a review that keeps the resolution, stops the loop for you, shows under Needs you, and your rerun of `/sdlc-factory:land` leaves the change out with `train --eject`. If you want the loop to put it back by itself and land the rest without stopping, that changes `RUN_EJECTS`/`RUN_STOPS` for every stack conflict, not just far-behind ones. It is a separate decision.
2. **The new key's name, `to_resolve`.** The skill reads it and says each entry in a line. Renaming it now costs nothing, but later it costs a shim.
3. **Removing the begin move altogether**, as a later change: less code, but it reopens 415's and 422's records and their undo.
