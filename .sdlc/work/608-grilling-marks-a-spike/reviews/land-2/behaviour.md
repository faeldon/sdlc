VERDICT: PASS

## Notes

I read each section of `checks.md` against the tree as it stands, after the rebase, and ran none of them. I expect all four to exit 0.

- **Grilling writes the marked line:** I expect a pass. `skills/idea/SKILL.md` has the tagged template bullet. `grill.md` has the "only trying it" rule, the "keeps its mark" wording and "One the person decided in a round is decided, with no mark." The diff shows these as line-wrapped text, which the check collapses before it greps.
- **The build skill says the offer:** I expect a pass. `seed.md` has all six phrases: the `spike_offer` sentence with "before S2"; the `command` run in a session of the person's own; the "after the spike brings in its findings" line; the `go on` and `--without-spike` wording; "On `go on`, run S1 again with `--without-spike`."; and "add it to `seed`'s."
- **A feasibility question stops the filing:** I expect a pass. The grill.md bullet matches the quoted sentence once its line wraps are collapsed.
- **The docs say the offer:** I expect a pass. The comments above `FILED_NOTES` in `run_records.py` and above `SEED_NOTES` in `factory.py` carry the required phrases. I did not re-check the REFERENCE.md and README phrases in this round's diff. Round 1 found them present, and this round only rebased the change.
- **What I couldn't run:** a live grilling and a live spike session. The spec has no single command that covers them.

## Evidence

This round rebased the change onto main with no conflict. I read the whole diff from `463bd540...HEAD`. The source changes are the same ones round 1 reviewed:

- `spike_marks()` and its regexes in `factory.py`.
- `notes_by_seed()`.
- `cmd_seed`'s `--without-spike` option and its `spikes` and `spike_offer` output.
- `seed_question`, `seed_short` and `seed_preview` naming the spike findings.
- `cmd_seed_start`'s `spikes` output.
- The prose edits in the idea skill and the build skill.

The gate record `build/land-2.gate.md` says `GATE: PASS` for `./check.sh --remote`, exit 0, tree unchanged, so I did not rerun the gate.

For the closest end-to-end path, I ran `uv run --group dev pytest -q -n 2 tests/test_factory_seed.py tests/test_factory_spike.py -k "spike or marks"`. All 62 tests passed. They cover the marked-line reader, the offer writing nothing, `--without-spike`, the GitHub-issues warning, and the question and short form naming the findings and unanswered marks.

Reading the code, `cmd_seed` takes the offer path only when an open mark exists, the lead's folder doesn't yet exist, `without_spike` is unset and the register is not on GitHub issues. It returns before `_reports` or `mkdir`, so it writes nothing, as the spec's R5 says.
