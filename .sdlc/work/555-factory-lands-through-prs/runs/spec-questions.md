
**Open questions settled**

- **One pull request per change, all at once, or one at a time?** One at a time, in the train's order: close only proposes onto the base's tip, and proposing all at once lets GitHub merge them out of order, on trees nobody gated. The cost is that a teammate reviews one at a time, and the second pull request doesn't exist until the first has merged. **This trade-off is yours to confirm.** All at once would be faster to review but give up the order and the gate's guarantee.
- **Where does the gate run?** Once at the tip before anything is proposed, as now. It runs again on a change only when the base moved under the train by something other than the train's own merged change (R8, R13), counted against `[land] moves`, which is how a local train treats a moved base.
- **How does the train wait for a merge?** Both, bounded. The background loop re-reads every 60 seconds for up to an hour, then stops at `wait`. A later `/sdlc-factory:land` resumes it with one read, and `status` shows it but never finishes it. The two numbers are constants; tell me if you'd rather have them as config.
- **What does autopilot do while a pull request waits on review?** It keeps building, leaves the landing waiting, re-reads it at most once a minute, and starts no second train meanwhile. At the run's end it leaves the train for you.
- **What does the landing question approve?** Proposing each change in order, and finishing each once GitHub merges it, deploy and cleanup included. A later run asks only if close names something the yes didn't (R3, R7).

**Left for you**

- **A remote base that moved before a proposal stops the train.** You run `git pull --ff-only`, and the next run gates again (R8). The other choice is to let close's own fast-forward move it, but then close would propose a tree nobody gated.
- **One seed shrinks.** Seed 2026-12-24-23 asks `pr-check` to cover "the factory's refusal of pull-request mode". After this change there is no refusal to cover, so that part of it falls away.
- **The intent's `depends_on: [553]`.** 553's register interface is already in this worktree's code (`register_file.py`, `inbox-commit --from`), so I've treated it as landed.

**Design notes**

- The train proposes each change through close's pull-request path, waits, and finishes each once merged: R6, R10 and R12.
- The factory's own records never reach the base: in R12, the base's tree holds no change folder.
- `by=autopilot` and the review rules are unchanged: R12, R20 and R5.
- Designing for the repo that starts solo and turns on pull requests later: R17.
- "It can come last" wasn't taken here: when to build it is the queue's call, not the spec's.
- The register on two backends, and the per-developer register you turned down, belong to other seeds (2026-12-24-18 to -23), so I didn't take them. Nothing in the notes and the intent disagrees, and the notes name no file or image.

**Nits:** the prompt offered none, the intent names none, and I took none.
