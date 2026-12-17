DECISION: READY

**Why:** The change touches only `tests/test_train.py`, and all three round-1 reviewers returned PASS. Each merged test keeps its requirement ids. The one weakened case, "1 and 3 land" becoming "1 lands", is named in `notes.md` and covered by `test_a_kept_landing_change_ejects_only_its_change`. The reviewer didn't check that claim, so look at it at ship. The first gate attempt failed in an unrelated file, and the second passed on the same tree. The file's one-worker time fell from 567.0 s to 471.5 s. The suite's wall time didn't measurably change, and `notes.md` says so.

**Open items:**
- NIT (code reviewer): `tests/test_train.py:1895-1917` runs the `--continue` refusals in sequence in one repo. A refusal that leaves partial state could hide a failure in the cases after it. Each case's status check guards against this.

**Decisions to confirm:** none. `decisions.md` has no open defaults.

**For the person at ship:**
- Look first at the unreadable-reply test, `test_a_reply_still_unreadable_after_its_mend_ejects_only_that_change`, now on two changes. Check that `test_a_kept_landing_change_ejects_only_its_change` does cover "a change after the ejected one re-stacks and lands".
- Then look at the in-sequence `--continue` refusal tests. Their final check is now "status back to what it was" instead of "the resolution goes through" in every case.
- No published interface is touched.

- IMPACT: none — only tests changed, and nothing anyone receives is different.

- UNDONE: `tests/test_surface.py::test_growth_reads_each_release_tag` failed once in round 1's gate: its first `git add -A` in its own scratch repo exited 128 (stderr not in the gate's tail). It passes by name, and the next full gate passed with nothing changed, so it reads as a flake under load, outside this change's file. Worth a look if it recurs. → seed: Look into the intermittent `git add -A` exit 128 in `test_growth_reads_each_release_tag`
