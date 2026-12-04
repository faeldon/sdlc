VERDICT: PASS

## Notes

**Trust boundaries checked.** The change has three places where untrusted text could reach something that matters:
1. Model-written ledger lines in `decisions.md` that could steer `move`.
2. `spec.md`, which `move_spec()` parses and rewrites.
3. Autopilot, which answers blocking lines without a person.

I worked through each with STRIDE. None has a Critical or High finding.

- **Elevation (could autopilot or an agent move a requirement?)**
  - `move_answers()` returns only lines that are blocking, ticked and decided by the person. `read_ledger()` gives superseded, settled, open and `→ decided by autopilot:` lines no `decided_by`, or a different one, so none of them counts.
  - `autopilot_answer()` refuses a first option matching `MOVE_ANSWER_RE`.
  - `build_step()` holds a `move` step with `AUTOPILOT_MOVES`.
  - `cmd_move` names autopilot's decision when it refuses.
  - `agent --task decided` is refused while `verdicts` names `move`, the same way as for `upgrade`.
- **Tampering (could the edit write more than it should?)** `move_spec()` writes only fixed text, the spec's own item text and a decision id taken from `LEDGER_RE`. It uses no shell, no eval, and no path built from input. The file is written with `encoding="utf-8", newline="\n"`.
- **Repudiation:** the moved line names its `D<k>`, and the ledger keeps the person's answer, so the spec is its own record.
- **Destructive operations:** `move` is idempotent: a second run is refused because `verdicts` no longer names `move`. It commits nothing, and the edit can be undone with git like any uncommitted change. Nothing deletes, force-pushes or publishes.
- **Dependencies and secrets:** none added, none found.

**Medium [correctness], not a security finding:** `plugins/factory/scripts/factory.py`, `requirement_items()`/`move_spec()`. An item stops at the first line that starts with `-` or `*`, so a requirement's sub-bullets are left behind. I checked this by running it: for `R1. Thing has:` followed by `- a` and `- b`, the spec is left with `R1. Moved to Verification by D1: …` and the two bullets still under it. The Verification line keeps only `Thing has:`. The result is an approved spec that still states part of a moved requirement as a requirement, and a Verification line with part of it missing. This spec's own R9 and R14 have that shape. Two possible fixes:
- Treat indented or bulleted lines after an `R<n>.` line as part of the item until a blank line or the next `R\d+.` line, and copy them into the Verification line.
- Or have `move` refuse an item that is followed by sub-bullets.

**Low, preexisting:** the builder, a model with Edit access, could write a ticked `→ decided: move R<n> to Verification` line into `decisions.md` itself. Snapshots leave out `work_rel()` paths (`factory.py:1107`), so nothing would catch it. The `upgrade to Tier 2` path has the same gap, and the builder could already edit `spec.md` directly, so this change adds no new ability. The approver and the person would still see the moved line in the spec when it lands.
- PREEXISTING: plugins/factory/scripts/factory.py:1107: the run never checks the builder's own edits under `.sdlc/work/` (`decisions.md`, `spec.md`), so a builder could write a person's `→ decided:` answer itself. Snapshotting the hashes of `decisions.md` and `spec.md` before each agent run, and treating an agent's change to either as a stop, would close it.

- NIT: plugins/factory/scripts/factory.py:1986: `requirement_items()`'s docstring says an item ends at a heading, but the loop stops only at a blank line or a new item, so a `#` line with no blank line before it is read as part of the item {robustness S med}

**Done well:** the spec is the only record of a move, so a rerun finds nothing left to do and there is no new state file. `PAUSES` is updated in both copies, and the copy is pinned. Autopilot is shut out in three places: answering, the step, and the command's refusal.

**What I checked and ran:**
- Read `intent.md`, `spec.md` and `decisions.md`. D1 is an open default about formatting and has nothing to do with security.
- Read the full diff of the scripts, `builder.md` and the build skill.
- The gate record `build/round-1.gate.md` is PASS (`./check.sh` exit 0).
- Ran `pytest tests/test_factory_loop.py tests/test_autopilot.py -k "move or untestable"`: 21 passed.
- Ran `move_spec()` directly on a requirement with sub-bullets to confirm the Medium above.
