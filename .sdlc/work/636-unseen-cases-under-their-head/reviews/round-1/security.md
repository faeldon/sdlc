VERDICT: PASS

## Notes

I found no Critical or High issues. The fix makes the landing stricter about when a skills' cases result counts as seen. The doc edits are wording only and change no behaviour.

**Where untrusted text gets in.** The landing question shows agent-written text: the approver's `- SHOWN:` notes, findings from the records ledger, nits, undone notes and recovery steps. Before this change, `unseen_cases()` counted a result as seen if its exact words appeared anywhere in the change's recorded block. That included text an agent wrote, so the agent could make a `failed:` or `skipped:` result look seen and let the change land on a yes that never showed it. That is a tampering risk to the yes the person gives. Now a result counts as seen only as an item under the `Skills' cases` head, as `block_items()` reads it. The result lines also lose their four-character `  - ` prefix before the comparison, so they match the items `block_items()` returns.

**Could agent text fake that head?** It would need a newline inside an item. In `land_blocks()`, `listed()` turns each newline in an item into a newline plus two spaces. So an item holding `…\nSkills' cases (x): y\n- skipped: z` would produce a line that `SINGLE_LINE_RE` reads as the `Skills' cases` head, with a `  - skipped:` item under it. I checked where agent text comes from:
- `run_records.shown_items()` joins continuation lines with spaces.
- `open_findings()` takes one ledger line per finding.

So no agent text I checked can carry a newline, and this path isn't reachable today. The only item that does hold a newline is a check's `warning`, which `land_blocks()` adds itself with a fixed `warning:` prefix. Even if a newline got in, it would take more work than before the change, not less.

- Medium: if a future part of the landing question ever lets an item carry a newline from model output, this head check could be spoofed. Replacing newlines with spaces inside `listed()` would close that for good. The recorded format would not change.

**When the record is missing or short.** With no record, an entry with no lines, or the words only under another head, every result stays unseen. The new test checks all three cases. A result whose shown item ran onto continuation lines would join into a longer item and not match, which also leaves it unseen. That matches the intent's rule that a missing or shorter record leaves more out, never less.

**The record itself.** `LAND_SHOWN` is still the factory's own state in the git common dir, and this change doesn't touch it. A hand edit by the same user could still claim a result was shown, and the docstring says so. Nothing changes about who can write it.

**Docs.** I checked that `cmd_seed_spec()` and `cmd_autopilot_agent()` are reached through `agent` (lines 12375 and 12382 of `factory.py`) and that `_claude()` is called only on `agent`'s path (line 12234). `AGENTS.md`, the factory README and `landing.py`'s docstring now say so accurately. Following D1, they name the functions rather than a `seed-spec` command, which doesn't exist. The rewording reveals nothing new.

**What I checked:**
- Read `intent.md` (Tier 1, no `spec.md`), `decisions.md` and the gate record `build/round-1.gate.md` (green).
- Read the full diff, `block_items()`, `SINGLE_LINE_RE` and `PART_HEAD_RE`, `land_blocks()` with `listed()`, `_cases_shown()`, `read_shown()` and `write_shown()`, `decision_shown()`, `run_records.shown_items()` and `open_findings()`.
- I didn't run any tests.

The change adds no dependency, secret, destructive operation or new command.
