VERDICT: PASS

- DECISION: [blocking] With the default `gate_jobs = 1`, two gates still can't run at once under measured fit (`plugins/factory/scripts/factory.py:4946`, `gate_turns()`). The spec's Verification step 2 expects "Gates sometimes run two at once", and the intent's Outcome says it "stops serialising steps that would fit". R6 and R9 keep `take_plan()` and `slot_pick()` unchanged, so the build follows them and can't meet that expectation. Recommend landing as built, striking that expectation and filing the gate turn as a follow-up.
  - OPTION: land as built and file the gate turn — follows the approved R6 and R9; gates stay one at a time, so most of the hoped-for extra concurrency waits for the follow-up
  - OPTION: let gates admitted by fit share or skip the turn in this change — meets the intent's Outcome; contradicts R9, changes `slot_pick()` or `gate_turns()` and their pinned copies, and needs the spec changed
  - WHY: the turn is a separate bound on the pool that the approved spec leaves alone, and lifting it deserves its own design

## Notes

**End-to-end**
The spec's Verification is a person's paid factory run. The closest path I could run was `factory.py check` and `sdlc.py status` in throwaway repos, with a small CPU-burning check command and a load of about 16–21 on 10 cores.

What matched the spec:
- With no history, a check held 7 of 10 slots (fixed weight).
- After 5 runs, the next one held 1 slot, admitted by measured fit, and the `Machine` line said so.
- It was still told `SDLC_CPUS=7`.
- With the CPU reading turned off, and again with the history deleted, it went back to 7 slots by fixed weight.
- With `gate_jobs = 2` in the second repo, a second check printed `waiting for cores (16.0 of 10 in use, this step needs 1.0)`. `status` showed `cores busy`, and it started once it was alone.

What the decision rests on:
- In the first repo (default one gate turn), check 002 needed 1 slot with 9 of 10 free. It waited about 24s with `waiting for a gate slot (1 of 10 in use)` until check 001 ended.
- From reading `slot_range()` (not run): agents keep the same top 4 slots and already weigh 1, so fit doesn't add agent concurrency either. `accept` steps take no turn, so they can gain.

The first script also set `[machine] slots = 10` in `config.toml`, which the factory doesn't read. The pool was 10 anyway, from the 10 usable cores.

**`checks.md`** (read against the diff, not run)
1. Factory README: I expect it to pass. All four phrases are in *One machine budget* and *The gate queue*.
2. REFERENCE.md: I expect it to pass. "admitted by **measured fit**", the history file name and "falls back to its fixed weight" are all there.
3. AGENTS.md: I expect it to pass. The factory paragraph has the new "measured fit weight" wording and the file name.
4. Docstrings: I expect it to pass. `step_weight()` and `machine_slots()` carry both phrases.

**Gate**
`build/round-1.gate.md` is green with `Scope: round` (`./round-check.sh`). I didn't run it or the suite again.

**Not run**
I didn't open the board in a browser. A real factory run with agents and a landing is the person's to do.

## Evidence

$ python3 /tmp/b366.TKYwzY/drive.py "$PWD"
$ python3 /tmp/b366.TKYwzY/drive2.py "$PWD"
