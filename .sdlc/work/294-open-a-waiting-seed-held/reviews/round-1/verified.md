- KEPT: code: C1: skills/intent/SKILL.md:60: `next_up.seeds` holds no nits, so Step 0 stops on a nit's id with "no entry has that id"; take a register `[nit]` as before, stop only for an id the register lacks, and pin those words in `test_build_and_intent_write_the_after_wait`
- KEPT: code: C2: scripts/sdlc.py:8071: `taker` only checks the first change naming a seed, so a dropped one hides a later live one and dependents read "no change has taken it" with no `depends_on` (R2); pick the first live match and test the two-change case
- KEPT: code: C3: plugins/factory/skills/build/SKILL.md:340: the text after S4 ignores `hold_only`: `edit the intent` still sends a Tier 2 to the spec-writer for a revision, and the show step names a spec draft and a spec-writer spend that don't exist
- KEPT: test: C4: tests/test_factory_seed.py:1370: no test would fail if `group_depends()` stopped deduplicating or sorting across group members (R5); add a case where two members' `depends_on` overlap and differ
- KEPT: docs: C5: plugins/factory/README.md:55: the paragraph says every waiting Tier 2 skips the spec-writer and is offered the hold alone, which is false when the group holds a nit

## Notes

- I ran only reads: `git status`, `git diff`, `grep` and file reads. I ran no tests and not the gate.
- C1: `next_up()` builds `ideas` with `if not is_nit(e)`, and `_standings()` reads only `ideas`, so no nit can appear in `seeds`.
- C2 is an edge case: it needs a dropped change still awaiting close and a second, live change naming the same seed. I kept it because R2 and the spec's design (build the holder only from changes that aren't dropped) both call for the live change to count. `holder`, which supplies the seed's own `change` and `building` state, can stay as it is unless the builder finds it should prefer the live change too.
- C4: `tests/test_next_up.py` checks the numeric ordering within one seed's `depends_on`, but not the union across a group.
