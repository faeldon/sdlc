
**Questions resolved**

- *At what moment is the answer used?* When the train begins. Concretely, the mark is written after every refusal and right before the train's state is first written, and it is undone when the bring-up leaves every change out. This is the supervisor's recommendation in the notes, which you were told would be here for you to confirm. **Please confirm.** One departure from the intent's open question: a begin killed in the instant between the mark and the state's first write leaves a used answer with no train. Only git reads come between the two writes. The cost is one more landing question, and nothing lands unasked. Strict "neither" would mean reading the train log, which its own docstring says may lose a row, so a lost row could let one answer land twice. I chose the side that asks again.
- *What should a begin do when it can't record that the answer was used?* It refuses, writes no train state and moves no branch. The answer stays unused, so a rerun can begin. It also refuses when a newer question was recorded while the begin ran, so the mark never overwrites another session's record.
- *When one change of the batch is left out of the begin, is the answer used for it too?* Yes. A used record covers no change (R3).
- *At a first landing, does `git add` let the landing take the round's edit, and is it the way out to name?* Settled by you on this round: yes to both. Staged, the file is committed with the round's edit, named `changed since its last review`, and recorded `unreviewed=1` (R14, R15). Moving it out of the worktree leaves it out. A put-back keeps 828's words (R17).
- *Should the summary's notes come from each landed commit or from what `train --run` prints?* From each landed commit, through `train.commit_notes()`. That covers all three routes to `landed` with no new state.

**Where the spec now departs from the intent**

- The intent's *Adds or removes* says "The third part reuses 828's words and adds no check." Your direction on this round replaces the words for a first landing: `BEFORE_SAID` is reused, and the way out is a new `FIRST_BEFORE_WAY`. It still adds no check, and whether the landing refuses is unchanged. The intent's Outcome ("names the round and says how to keep its edit, and never tells the person to remove it") now holds word for word. I've followed your direction over that one line. You may want the line in the intent updated to match before approving both.

**Left for you**

- **The exact wording** of the new refusal (`USED_SAID`) and the new lines (`FIRST_BEFORE_WAY`, `FIRST_BEFORE_PLAIN`, `OTHERS_UNSNAPPED`) is the builder's, within R1 and R14 to R16. I've proposed wording for the two `FIRST_BEFORE_*` lines in the Design. If you want any of them fixed, say so.

**The design notes, accounted for**

- *The person's decision* to build all three seeds together, 2027-01-02-4 first: taken as the scope. The requirements are ordered that way.
- *Used when the landing starts*: taken as R4 and R5, with the kill window above.
- *The record*: R8.
- *Why not delete it*: the first item under Alternatives rejected.
- *The begin's order*: the Design's *When the answer is used*.
- *Both refusals use `uncovered()`*: R2 and R3.
- *Autopilot's three routes*: R10.
- *The refused file*: R14 to R16, with two changes from the notes' reading on your direction. The first landing doesn't reuse `unmade_said()`'s `BEFORE_WAY`. Both whys and their plain lines get the new way out, and a mix names each in its own words.
- *Landing beside 846*: no shared function. The spec names functions, not line numbers.
- The notes name no image or file I couldn't read.

**Nits**

- The prompt offered no open nits, and the intent names none, so none are taken in.
