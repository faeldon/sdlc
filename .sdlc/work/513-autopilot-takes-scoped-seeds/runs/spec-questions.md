
**Resolved from the code**
- **Why a named seed was dropped.** `candidates()` (`plugins/factory/scripts/autopilot.py`) skips every item whose `group` isn't `ready`, before it reads `bounds["seeds"]`. `decide` is `next_up`'s `idea` and `low` rules (`READY_RULES` in `scripts/sdlc.py`). Bugs are always `ready`, so only ideas were left out.
- **A theme goal would hide named seeds.** A theme goal's scope (`goal_scope()`) also lists only `ready` seeds. A named unranked seed would have been narrowed out under `theme:<name>`, so R4 widens the scope and leaves the naming rule to `candidates()`.
- **Open question 1, where the ranking lives.** It is a file in the main checkout's `.sdlc/reports/`, like `instruction.md`. The preview can't write a `shown` file (pinned write-free), so its hash goes back through `--begin --ranking`.
- **Open question 2, which seeds the ranking covers.** It covers the whole run: every candidate, `ready` ones too, in one order, as the intent's Outcome says ("an order across the run's candidates").
- **Open question 4, named or judged.** Yes. Each line carries `named` or `judged`, and the preview says "named by you" or "judged in scope by the supervisor", so the yes covers each.
- **Open question 5, how to change the ranking.** It is a dialog answer, `change the ranking`, the third of three. It approves nothing.
- **Seeds naming can't bring in.** A named seed that is waiting on an `After:`, or taken by an open change, is still no candidate: `next_up` leaves it out of its items, and this change doesn't override that.

**Left for you**
- **Open question 3, what priority does.** This draft has the order alone decide, with priority only shown and given to the planner. The other choice is `low` meaning "only if there is room". That would mean a script rule, for example: a `low` seed may be a WAVE seed only when no `high` or `normal` seed is still unplaced or waiting. It adds a requirement and a test.
- **A ninth write before a WAIT.** The skill's session writes the ranking file before the question, and AGENTS.md's list goes from eight to nine. That is a policy edit and yours to approve.
- **No `Write` grant.** The draft keeps `Write` out of autopilot's `allowed-tools` (216 R7), so you get a permission prompt each time the ranking is drafted or redrafted. Granting it would mean editing that test, and letting this skill write any file with no prompt.
- **Begin removes the ranking file.** `--begin` deletes it after fixing the ranking into the state, as `instruct` deletes the files it reads. The other choice is keeping it, and letting a stale one block the next preview until it is rewritten.

**Nits:** the prompt offered none, the intent names none, and none is taken in, so the Requirements section has no `Nits taken in:` line.

**Design notes:** every decision in them is a requirement (R1, R5–R13, R14) or listed under *Alternatives rejected*. They don't disagree with the intent, and they name no image or file I couldn't read.
