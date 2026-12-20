I've finished reading the round's diff and the deploy code around it. Here is the review.

VERDICT: PASS

## Notes

**Trust boundaries in this round.** Only two things changed, and neither adds a new way in for untrusted data.
- The deploy record and the deploy lock in the git common dir are local state, written by other `close` processes. The round only changes when one close trusts the other's write.
- The host's `land_deploy` command is unchanged: it is still read from the base branch's config before the merge, and still runs once.

So the useful STRIDE question is tampering and races between two concurrent closes on the same record. D4 is aimed at exactly that.

**D4 (`scripts/closing.py:1748-1760`) is a correct check-and-set.**
- The re-read of the entry and the write of `started` now happen inside the same `_main_lock()` span. That lock is a real lock across processes.
- So when two closes both believe they hold the deploy lock (the unlock-then-unlink gap: one has an fd on the old inode, the other on the new file), only the first gets through. The second finds `started` and returns `ran: false` without running the deploy.
- The early `return` inside the `with` block releases the lock through the context manager. The deploy lock fd stays on `c` for the cleanup, the same as the existing early returns.
- **Lock order:** the Close-commit step takes main then deploy, but takes the deploy lock as a try-lock that doesn't wait. The deploy step takes deploy then main, waiting for main. The try-lock means this can't deadlock.

**The new test exercises the race.** `test_a_deploy_another_close_started_in_the_gap_is_never_run` swaps in `deploy_record` so that the first read (line 1732) returns the entry without `started`, then writes `started` to disk. The re-read under the lock then sees it. The builder says it failed before the fix (the deploy ran and reported `done`), and it asserts that nothing ran and the other close's record is left as it was.

**Low: the wording when the re-read finds nothing.** `deploy_record()` returns `{}` when the record won't read. In that case the re-read takes the "another close started its deploy" branch.
- This fails safe: nothing runs and nothing is written.
- But the reason given is wrong for an unreadable or missing record. That is a diagnostics issue, not an exposure.

**D2 (`remove_in = "2.1.0"`) has no security effect.**
- Once `older_deploy()` is removed, an earlier plugin's `pending` entry keeps `state: "pending"`. Line 1733 then reads it as "its record holds no deploy to run".
- So an old record can cause a deploy to be skipped, never run twice.
- The release friction the builder raised (`/sdlc:release` refuses until the shim is removed) is their FINDING, not this pass's.

- NIT: scripts/closing.py:1752: when the re-read under `_main_lock()` finds no entry (a record that won't read, or one a finished close removed), the report still says "another close started its deploy"; split the `not now` case to say "its record holds no deploy to run", as line 1735 does {robustness S low}

**Checked:** I read the diff of the three paths since `7e4ec840`, `_hold_deploy`, `_let_deploy_go`, `_step_deploy` whole, `deploy_record` and `older_deploy` in `scripts/sdlc.py`, `decisions.md` (D2 and D4 answered, D5 accepted), and `build/patch-1.gate.md`. The gate passed: `./check.sh --round`, scope round, exit 0. I ran no tests; nothing here rests on one I didn't read.
