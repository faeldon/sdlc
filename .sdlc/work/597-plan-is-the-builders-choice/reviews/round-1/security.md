VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** The diff changes no authentication, network, subprocess, shell or `eval` path, no dependency and no destructive operation. It touches four boundaries:

1. **`run_records.built_by()`**, which decides "factory" or "hand" from whether `runs/builder.sessions` exists in the change folder.
2. **The trailer `close` writes.** `_spec_trailer()` and `retro.spec_view()` now read the branch's `plan.md` blob through `show` to write the trailer's `plan=0|1`.
3. **The board's `shown_artifacts()`.**
4. **The factory's agent prompts**, which are model-facing.

**What a STRIDE pass found:**

- **Spoofing and tampering.** Anyone who can write to the change folder (the person, or a model in a hand session) can create `runs/builder.sessions` and make a hand-built Tier 2 read as `factory`. That drops its `plan.md` requirement. Writing that file takes no more access than filling the plan with filler, and the plan is a process document, not a security control. The spec rejected a frontmatter field because a person could set it by hand; the session file can be made by hand too, just less obviously. This is a process-integrity matter and not exploitable, so it isn't a CHANGE. Info only: if a stronger signal is wanted later, the run's own records ledger (`vouched()`) would be harder to fake than a bare file existing.
- **Information disclosure.** `plan=` is one digit. The plan's text is read only by `unfilled_text()` to count prompt lines, so nothing from it reaches a trailer, log or response. The board still builds its cards with `textContent`, and `shown_artifacts()` only filters a list of names.
- **Denial of service and robustness.** `built_by()` wraps `is_file()` in `try/except OSError` and returns `"hand"` on any error. That fails toward the stricter rule, so a folder it can't read still owes its plan. The board wraps `shown_artifacts()` in its existing `read()` fallback. `_spec_trailer()`'s new lines sit inside its existing `except Exception`, which drops only the `Sdlc-Spec` line.
- **Elevation and the agent boundary.** Self-approved landing (`Sdlc-Landed: by=auto`) still depends only on risk signals, and nothing here touches them. The approver's ESCALATE criterion changes from "a way `plan.md` doesn't explain" to "a way nothing in the folder explains". That widens what can count as an explanation, but only to more builder-written files, and `plan.md` was builder-written too. The change still has to get past the reviewers and the gate. `How to recover:` keeps its structural check ("a path with no item … keeps the change out of the landing"), so recovery lines are still checked against the paths actually touched even without a Rollback section.
- **Destructive operations.** `upgrade` now writes fewer files: it scaffolds `spec.md` alone and reports an existing `plan.md` as `kept`, never overwriting it. That narrows what it writes. Nothing in the diff deletes, force-pushes or publishes.

**What I checked:**
- The diff of `scripts/run_records.py`, `scripts/sdlc.py`, `scripts/board.py`, `scripts/closing.py`, `scripts/metrics.py`, `scripts/retro.py` and `plugins/factory/scripts/factory.py`.
- Every changed agent prompt and `prompts/build.md`.
- Every reader of `BUILDER_SESSIONS` (`board.py`, `run_records.py`, `factory.py`).
- `build/round-1.gate.md`: `GATE: PASS`, round scope (`./check.sh --round --remote`), exit 0. Its saved output doesn't include the test count ("its output went to the session that ran the check"), so I can't quote one.

I ran no tests; nothing my verdict rests on needed one. `closing.py` is a `[review] sensitive` path, and its edit is three lines, read-only, inside the existing exception guard.

**Done well:** removing `first_build()` and `upgraded_build()` takes out two timing-based exceptions that depended on file mtimes, and the rule is now stated once (`owes_plan_by`, read by `plan_owed()`). Every reader fails toward the hand path, which keeps the stricter rule.
