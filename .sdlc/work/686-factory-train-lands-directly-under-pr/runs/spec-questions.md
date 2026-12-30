
**Resolved**

- *How does the question offer the direct answer with the dialog full?* In the dialog. I chose
  this as the recommendation; it is still yours to overturn. `dialog_answers()` already puts
  every `yes` answer first, so `yes, land directly` takes the fourth slot and `leave one out`
  becomes typed, still taken when typed. If you would rather keep `leave one out` in the dialog,
  the direct answer becomes typed instead and is named only on the `Also, typed:` line. That
  needs a special case in `ask_fields()`.
- *Is the way taken at `train --begin`, written into the train's state and passed to each close?*
  Yes (R6–R8), as the notes recommended. It is bound further to `LAND_SHOWN`, which records
  whether the asked question offered it.
- *Direct push loses the race mid-train: restack on its own, or stop?* Stop (R12), the way a
  pull-request train meets a moved base today (README; `_pr_first()`). Core leaves nothing half
  done (`_push_direct()` forgets its record when the remote lacks the `Close`). The rerun after
  `git pull --ff-only` counts the move and restacks. Restacking on its own would mean letting
  `pull-base` run mid-train, which widens a named exception in AGENTS.md.
- *Is the role read once per train, or at each close?* Both. pr-check reads it at the question
  and again at begin (R1, R6). Core reads it again at each close's `--check` and run
  (`_direct_offer()`, `_land_direct()`, 682), and this change can't skip that without changing
  core. A role lost mid-train stops the train at that change, and nothing is proposed (R9).
- *Does `pr_refusals()` still hold between a direct train's closes?* Yes. Each close pushes
  before anything local moves and ends by fast-forwarding the local base to the remote's
  (`_step_take_direct()`), so the local base is never ahead. pr-check still runs before each
  close. The one exception is a direct close interrupted after its push: its rerun goes to
  close's record first (R11), because pr-check would see the local base behind.

**Left for you**

- **The push contract.** AGENTS.md's *Only the named steps push* would now let the landing's one
  yes approve `_push_direct()` for every change in the batch. Approving this spec approves that
  edit.
- **A direct landing with your own impact.** No answer combines `yes, with a change` with landing
  directly, so the direct answer takes each approver's impact. Adding one would be a fifth
  answer, and so one more typed.
- **A clear batch can't land directly**, as the intent says: it asks no one. If you want it
  asked, `[land] auto = false` makes every batch a signal, so the question, and the direct
  answer, always come.
- **The mark is a field, not a member state.** A change handed to a direct close stays `live` in
  `MEMBER_LIFECYCLE`, as `proposing` does. If you want it declared as a state of its own, the
  table gains one and every reader of `live` names it. That is a larger change.

**Design notes**

- Every decision in the notes is accounted for: the person's "in from the start" is the whole
  change, the two recommendations are R6–R8 and R6/R10, and the three open questions are answered
  above.
- The notes and the intent don't disagree. The intent widens the notes' "`--by autopilot`
  refused" to `--by auto` too, and R6 follows the intent.
- I read the research file the notes cite only in part: it is too large to read whole, so I
  searched it for the train and landing findings, and checked each claim the spec relies on
  against the code.

**Nits:** the prompt offered none, and the intent names none, so none are taken in.
