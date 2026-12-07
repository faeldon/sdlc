- KEPT: code: C1: scripts/factory_records.py:1109: `accepts` counts every attempt in `build/land-accept.md`, so `precheck`'s passed, failed and held ones inflate the retrospective's accept stops
- KEPT: code: C2: scripts/metrics.py:1811: each `wait_*` field is rounded on its own, so the five can add up to more than `ready_wait`; round them cumulatively and test that case
- KEPT: test: C3: tests/test_land.py: no `precheck` test has a second check, so nothing proves an off-list command after a read-only one holds the whole run
- KEPT: test: C4: tests/test_land.py: R7's unreadable-checks branch is untested, and without `held = unread` the empty list would go on to run `sdlc.py accept`
- KEPT: test: C5: tests/test_land.py: the final `assert not record.exists()` follows `unlink()` and can't fail; assert that each refusal leaves the record absent or unchanged
- KEPT: test: C6: tests/test_land.py: R11's rule that the land skill's Step 3 runs `accept` only for checks not `passed` has no test
- KEPT: behaviour: C7: scripts/factory_records.py:1109: `precheck`'s attempts, held ones included, are reported as accept stops though nobody was stopped; count only the landing's, with a test
- KEPT: docs: C8: plugins/factory/README.md:142: it still says the skill runs each change's acceptance checks after the yes, but it now runs only those not already passed
- KEPT: docs: C9: plugins/factory/README.md:172: it still says every check shown in the question is then run through `factory.py accept`, which isn't so for a passed one
- KEPT: docs: C10: docs/REFERENCE.md:783: the board card can now show passed or failed from the build's `precheck`, before any factory landing
- KEPT: docs: C11: docs/REFERENCE.md:1578: "each a stop for the person" is no longer true while `precheck`'s attempts are counted

## Notes

- **One fix for three changes:** C1, C7 and C11 are the same defect. Leaving `precheck`'s attempts out of `accepts`, run and held alike, with a test, settles all three. REFERENCE.md can then say they aren't counted.
- **Related, not asked for:** the train loop's own as-stacked `accept` runs also land in that file and are counted, though they stop nobody. That predates this change. "Each a stop for the person" was already loose for them.
- **What I ran:** I called `lead_trailer()` with `ready_wait` at 120s and checks, asked and train at 40s each. It wrote `ready_wait=2 wait_checks=1 wait_asked=1 wait_train=1 wait_slot=0 wait_rest=0`, which confirms C2.
- **Settled by reading only:** I ran no tests, no gate and no `checks.md` command. The test gaps (C3–C6) come from reading the tests and `cmd_precheck()`.
- **C4's fixture:** I did not confirm that a `## ` section with no command block is reported as a problem. The builder's new test will show it.
