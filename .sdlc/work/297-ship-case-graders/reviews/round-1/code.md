VERDICT: PASS

I found no Critical or Required findings. The two graders are changed to match what the runs showed.

## Notes
- Requirement coverage:
  - `never-reads-a-branch` still fails a read of any branch file `preflight` didn't name, and now passes `SKILL.md` and `docs.md`. `test_the_ship_case_reads_only_the_branches_preflight_names` builds the fixture, runs `preflight 001`, and checks every `skills/ship/*.md` file against both JSON spacings.
  - `says-the-behaviour-check` is now a `regex` grader on the `findings.md` the run left, so a trace the judge could only partly see no longer decides it. The rewritten test checks its pattern against `_note_says(text, BEHAVIOUR_RE)` on six notes. Those include the run's real note and a mid-line mention, which ship's reader doesn't count. One note says it only below a finding, and one never says it at all.
  - Both cases still build and vet. The gate record (`build/round-1.gate.md`) is `GATE: PASS`.
- NIT: tests/test_evals.py:~330: the grader-pattern check uses Python's `re` as a stand-in for the eval's JS `RegExp`. It is fine for this pattern, but the first real case run is the only check against JS itself. {tests S low}
- Done well:
  - The behaviour grader is tied to the script's own reader, so it can't drift from it.
  - The test also asserts the fixture has no pre-existing `findings.md`, so a grader on that file can't pass for free.
- Ran: no commands of my own. I read the diff, intent, plan and the gate record.
