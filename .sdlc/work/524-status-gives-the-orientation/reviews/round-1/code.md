VERDICT: CHANGES

- CHANGE: [correctness] skills/status/SKILL.md:238: A factory change that just became Ready never gets its landing step. `factory.md` makes landing a Ready change "a step under pick 2". But this line says "An open change in flight gives no step, but under pick 3", and Step 1 (lines 54-56) says the same unless the change is under `■ Needs you` or `■ Stalled`. "In flight" means touched within 24 hours (`QUIET_HOURS`), and a freshly built Ready change almost always is. So the report says neither "land now" nor "wait", which R11, R15 and the spec's Verification ("a ready change says land now or wait and why") require. Fix: in both places, exempt the factory's landing step (a change under `■ Ready` when `■ Factory: enabled` printed, pick 2) from the in-flight rule, without naming the factory to a host that lacks it, for example "but under pick 3, or a landing the side file names under pick 2". Extend the `checks.md` section *The order of picks* to require that wording.

## Notes

**Done well**
- `stalled_of()` stays pure, and the no-owed-record cases are tested one by one (lock held, stop, park, autopilot, unknown touch).
- The train reader shares `read_train()`'s acceptance rule through `_train_table()`, pinned by a table of good and garbled texts.
- The read-only tests compare file trees and record every child process started.

**What I ran**
- I read the diff, `intent.md`, `spec.md`, `plan.md`, `checks.md` and the gate record (`GATE: PASS`, `./check.sh --round`, scope round).
- I ran no tests; the finding rests on the skill's text and on `scripts/sdlc.py`'s `QUIET_HOURS` and `quiet` reading.
- One read-only `grep`/`sed` command exited 75 (machine slots short). I retried its parts in later commands, and nothing in the verdict depends on what didn't run.
- I didn't run any `checks.md` section.
