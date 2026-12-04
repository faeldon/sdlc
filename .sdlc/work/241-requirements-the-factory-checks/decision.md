DECISION: ESCALATE

**Why:** Every requirement R1–R18 has a test or an acceptance check, the round-1 gate is green, and all five reviewers returned PASS. One finding is still open and is written down nowhere. The security reviewer found a Medium defect in `move_spec()` that I couldn't clear from the files. It touches the spec-editing step this change adds, so a person should look first.

**Open items:**
- Security: `requirement_items()` and `move_spec()` stop an item at the first line starting with `-` or `*`. A moved requirement's sub-bullets stay in `## Requirements` and only part of its text reaches Verification. The reviewer reproduced it. This spec's own R9 and R14 have that shape. It is not in `notes.md` or `findings.md`.
- Code: the sentence at `build/SKILL.md:187` runs past the wrap width (nit, minor).
- Code: `requirement_items` and `move_spec` don't track code fences (nit, minor).
- Security: the docstring of `requirement_items()` says an item ends at a heading, but the loop doesn't stop there (nit, recorded).
- Test: R7's `write no$` check in `checks.md` pins a line wrap (nit, minor).
- Docs: the README change-folder tree doesn't mention a `move` answer in `decisions.md` (nit, minor).

**Decisions to confirm:**
- SETTLED: D1: The spec's Design says only that the Verification line is added "after a blank line", which reads as separating it from the Verification text above. `test_move_edits_the_spec_exactly` pins the built behaviour byte for byte, and no reviewer objected.

**Every other reason I escalate for:**
- ESCALATED: look: `plugins/factory/scripts/factory.py: requirement_items()/move_spec()` — a requirement with sub-bullets is moved only in part. Its sub-bullets are left under the "Moved" stub as live requirements, and the Verification line loses them. It is a Medium correctness flaw that no reviewer recorded and the arbiter didn't weigh. The person should decide whether to fix it now (treat indented or bulleted lines after `R<n>.` as part of the item, or refuse an item that has sub-bullets) or to accept it.

**For the person at ship:**
- Look first at `move_spec()` and `requirement_items()` in `factory.py` and the new `move` step in `loop_state()`. Then look at the autopilot refusals: `autopilot_answer()`, `build_step()` and `cmd_move()`.
- The person approved the contracts in *Contracts touched* in `spec.md`: no agent edits an approved spec, so the script makes the edit; the `move` step is not a seventh write before a WAIT; and the new narrow `allowed-tools` rule. Nothing outside that list is touched.

- IMPACT: minor — a factory run can now ask the person in round 1 to move an untestable requirement to Verification, and the process guide gains a new *Checks only a person runs* slot.

- UNDONE: pre-existing: plugins/factory/scripts/factory.py:1107: the run never checks the builder's own edits under `.sdlc/work/` (`decisions.md`, `spec.md`), so a builder could write a person's `→ decided:` answer itself. Snapshotting the hashes of `decisions.md` and `spec.md` before each agent run, and treating an agent's change to either as a stop, would close it. → seed: Stop a run when an agent edits decisions.md or spec.md

- RECOVER: defaults/SDLC.md: revert the commit, then rerun `uv run --quiet --script scripts/sdlc.py record` so `.sdlc/setup.json` matches. A host that already took the new *Checks only a person runs* block keeps it as its own text. Nothing reads it, and its next setup proposes nothing.
- RECOVER: templates/spec.md: revert the commit. This is a one-sentence `>` note, and a spec already written from it is plain prose that nothing depends on. A spec a `move` already edited stays as the person's answered move, so fix forward by editing that spec by hand if it should come back.
