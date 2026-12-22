
**Resolved**

- **Where do the tables live?** All in `scripts/run_records.py`. Both scripts already load it, so no copy is needed.
- **Is the train's lifecycle the train's, each member's, or both?** Both, as two tables, with a guard from a member's state onto the build. That makes five tables in all, not the four the intent counts.
- **Does `spike` get one wildcard or one row per stage?** One row per stage, written as a loop. Nothing records which stage a spike came from, so no test can check that it returns there.
- **Should the spec be split into phases?** Yes: harness, deploy, train, stages, docs.

**Where the draft differs from the intent**

- **Train states:** the intent lists `stopped` and `done`, and `put back` for a member. No train record holds any of them, so the draft treats the first two as ways a train ends, and `put back` as a fact about the branch.
- **Deploy states:** I split `deploying` in two by whether the lock is held, because `deployed` refuses only while a deploy is really running.
- **`write-spec`:** the intent says it moves the stage. It doesn't.
- **Second train:** the intent credits `start` with refusing one. `train --begin` does that.
- **Builds during a train:** the intent says a factory run never starts while the train holds the change. Nothing enforces that today, so R11 adds it.

**For you to decide**

1. **Are the three guard fixes in scope?** I found them by reading the code, and no test has shown them failing yet. Each one refuses something that works today:
   - **R11:** a build, patch or restart on a change live in a train.
   - **R15:** `factory.py stage` making a move nobody declared, such as `dropped` back to `build`.
   - **R16:** `ship` on a dropped change.

   I recommend all three. Leaving one out means its table has to declare the bad move as allowed.
2. **Should R15 be that strict?** It also stops you using `factory.py stage` to step a change back by hand, such as `build` to `design`. You could still edit the `stage:` line. The looser choice is to refuse only from `shipped` and `dropped`.
3. **Is shipping straight from `spike` right?** It works today, so I declared it. Refusing it would be a fourth behaviour change.
4. **Is the lighter listing for simple stage readers enough (R17)?** The intent asks for a cell per state for every reader. The draft runs the guards and whatever `status` or the board shows. For the rest, it checks which stages the source names. Running every one would be stricter, but slower.

**Design notes**

- Every decision in them is in the spec, and none was left out. The notes name no image or file I couldn't read.

**Nits**

- None were offered, so none were taken in. Nit 2026-12-22-8, on the status skill's Landing line, is related, but I left it because it edits a skill this change doesn't touch.
