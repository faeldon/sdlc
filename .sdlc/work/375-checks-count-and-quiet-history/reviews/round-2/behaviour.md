VERDICT: PASS

- PREEXISTING: plugins/factory/agents/arbiter.md:56: the arbiter keeps a change when a requirement "really has no code or no test", with no exemption for one a `checks.md` check proves. It could still keep a request for a suite test that `guide/review.md` doesn't ask for.

## Notes

**The kept change was made.** `docs/REFERENCE.md:319` now reads "every measured block that held 2 seconds or more adds the cores it used to", which matches `_use_end()` and `HISTORY_MIN_WALL = 2.0`. The factory README's opening "Every measured block appends" sentence is qualified later in the same sentence, where it says a block under 2 seconds adds none.

**End to end.** The intent's path is that a block under the floor writes a use row but no history row, and that instant blocks leave `measured_cores()` as it was. The rework touched only docs, so I didn't repeat round 1's scratch-repo run. I ran the seven named history and measure tests again, and all passed.

**Gate.** `build/round-2.gate.md` records PASS for `./round-check.sh` (`Scope: round`). I did not run the gate or the whole suite.

**`checks.md`** (read, not run). Both checks only read their files, and the rework didn't touch either one.
- *The code reviewer counts a checks.md check as a requirement's proof*: I expect it to pass. With whitespace squeezed, `reviewer-code.md` holds both quoted strings.
- *The approver reads a sound checks.md section as a requirement's test*: I expect it to pass. `approver.md` holds the new clause exactly twice and holds the "has its test" sentence. "a requirement with no test" no longer appears.

**Open default.** The 2.0 s floor is D1 in `decisions.md`, and I have nothing against it. If the person picks another value, `docs/REFERENCE.md`, the factory README and the constant must all change to match.

## Evidence

$ SDLC_CPUS=1 uv run --group dev pytest -q tests/test_machine.py -k "under_the_floor or instant_blocks or cannot_be_written or adds_to_the_machine_history or trim_keeps or measured_cores"
$ grep -n "measured block" docs/REFERENCE.md plugins/factory/README.md
