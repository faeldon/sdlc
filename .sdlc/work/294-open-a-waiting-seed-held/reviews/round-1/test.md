VERDICT: CHANGES

- CHANGE: tests/test_factory_seed.py: R5's "union over the group, unique and ascending" has no test that would fail without it. `test_seed_gives_the_after_seeds_changes_as_depends_on` only ever expects `[]` or `["009"]`, from at most one entry with a wait, so `group_depends()` could return duplicates in any order and still pass. Add a case where two group members' `depends_on` overlap and differ, for example `factory.group_depends(["a", "b"], {"a": {"depends_on": ["1000", "009"]}, "b": {"depends_on": ["999", "009"]}}) == ["009", "999", "1000"]`.

## Notes

- NIT: tests/test_next_up.py:872: R1 says `depends_on` is unique, but no case has two `After:` seeds taken by the same change, so a list in place of the set in `_standings()` would pass. Add one and assert the number appears once {tests S med}
- NIT: tests/test_factory_seed.py:1500: the "only an `edits` wait" case asserts only the `--task spec` refusal, which a case with no wait at all also gives. Assert that `factory.waits_on()` reports an `edits` wait for that draft, so the case can't pass without one {tests S med}
- NIT: tests/test_factory_seed.py:1568: R11's check on the intent skill doesn't assert that a `waiting` or `building` seed stops the run, so that sentence could be dropped and the test would pass. Assert a short token such as `the run stops` {tests S low}
- NIT: tests/test_factory_seed.py:1454: `missing_waits()` says it matches by value (`9` and `009` are one number), and no test writes `depends_on: [9]` {tests S low}
- NIT: tests/test_factory_seed.py:1481: R9 says the hold-only preview carries the draft intent, but the test asserts only its first line and that `## Requirements` is absent. Assert a line from the draft's Problem {tests S low}

**Coverage by requirement**
- R1 (apart from uniqueness), R2, R3, R4 and R6 to R10 each have a test that depends on the new behaviour.
- R7's third reason, a seed taken by an open change, is covered by the updated `test_open_seed_refuses_a_seed_taken_since_shown`.
- R11 is a check of the skills' wording, at the level the spec asks for.
- R6 also says a departed `After:` seed is named by title. `not_open()` lists only seeds still in the register, which matches the Design's "no wait", so I haven't asked for a test of it.

**Checks:** the change has no `checks.md`.

**The run:** I ran no tests; the findings come from reading the tests and the code. `build/round-1.gate.md` says `GATE: PASS` (attempt 2, `./check.sh`, exit 0). The kept tail of that attempt shows no test count. Attempt 1 reported `1 failed, 4857 passed, 30 skipped`, the failure being `test_no_test_takes_a_fixture_it_never_uses`, which the builder then fixed.
