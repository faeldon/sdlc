VERDICT: PASS

## Notes

**Trust boundaries in round 3.** Round 3 changes one thing: D3, answered "drop it when the checks passed". `land_signals()` now counts only the checks `land_parts()` doesn't mark `passed`. A batch whose only signal was passed checks can now approve itself under `[land] auto`, and the train then runs those checks again, as stacked, with no person (`checks_clearance()` clears them "as approved", since the `checks_sha` matches what the auto yes covered).

- **Medium (elevation of privilege, defense in depth), `plugins/factory/scripts/landing.py:552`.**
  - **What it is:** `passed` is only `_accept_state(...) == "PASS"`, the latest attempt on the build as it stands, whoever wrote it. It doesn't ask whether that PASS came from `precheck`, the one writer that ran nothing off the read-only list.
  - **Another path to a PASS:** `factory.py accept` has no stage refusal and no read-only gate. Since R6, `accept_build()` gives the same digest at `stage: build` as at `stage: test`. So a builder session, which runs in permission mode `auto` with `Bash`, or the build skill's own session could run `factory.py accept` on checks that aren't read-only. The only thing stopping it is a prompt line ("Never run `factory.py accept` here", build SKILL.md:748).
  - **What follows:** the record would read PASS, the signal would drop, the batch would approve itself, and the train would run those commands again with no person ever having seen them.
  - **Why Medium, not High:** a builder that wanted this could already run anything in its own session, or delete `checks.md` so no signal is raised at all. What it gains here is small. D3 was also decided on the understanding that a passed check is one `precheck` cleared, so this isn't a CHANGE.
  - **Fix:** mark checks `passed` only when every current command still passes `read_only_command()`, or only when the latest PASS attempt carries `PRECHECK_BY`. Add a test where a `factory.py accept` PASS on `touch <marker>` still raises "acceptance checks to run: 1".
  - **Effect on a person's own run:** a person who ran `factory.py accept` would still see the signal for checks off the list. That is the conservative way to fail.
- **Medium (information disclosure), carried from rounds 1 and 2, not raised again.** A read-only check such as `cat .env` writes the last `GATE_TAIL` lines of its output into `build/land-accept.md`, which is amended into the change's commit. With D3, a batch can now land with no person seeing that output, and be pushed when `git.push` names close. The person weighed this with D1 and D3, and decision-1.md names it.
- **Repudiation:** an auto landing is still recorded as `Sdlc-Landed: by=auto`, unchanged, so a self-approved batch can be told from the person's.
- **Kept changes:** none for this round. Nothing settled was raised again.

- NIT: plugins/factory/scripts/landing.py:553: `passed` is one flag for the whole change, copied onto every check. It is correct today, since the record has one verdict, but a later per-check reader would take it for a per-check result. A comment saying so would help {docs S low}

**What I checked and ran:**
- Read the round-3 report, `decision-1.md` and `decisions.md` (D1, D2 and D3 are all answered), and my round-2 review.
- Read the diffs of `landing.py` and `factory.py`.
- Read `checks_clearance()`, `_accept_state()`, `cmd_accept()` and `cmd_precheck()`, and the builder agent's tools and permission mode.
- Read `build/round-3.gate.md`: the gate passed.
- Ran `uv run --group dev pytest -q tests/test_land.py -k "no_signal or lands_as_today"`: 8 passed.

**Done well:**
- A held, failed, stale or edited `precheck` still raises the signal, and `test_a_failed_held_or_stale_precheck_lands_as_today` covers all four cases.
- The train's re-run as stacked is still guarded by `checks_sha`, so a `checks.md` edited after the yes goes back through the read-only list and the approver.
