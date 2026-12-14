VERDICT: PASS

## Notes

I found no Critical or High issues. The one control this change loosens is the `session_edits()` guard on `decisions.md`. It loosens it narrowly: only a chain of person's-write rows, anchored at the session's own `before` digest, gets past it.

**Trust boundaries and STRIDE**

- **What an agent writes (findings): tampering and elevation.** A `- FINDING:` line comes from model output. `cmd_decisions()` files it as one folded line, and the `(source, finding)` part is set by the script, never by the agent. A finding can't produce pending, assumed, a reason or a `decide` step. It can't be cleared by the agent: the agent can't edit the ledger, `answer --by autopilot` refuses it (`AUTOPILOT_FINDINGS`), and `tell` refuses inside an agent's session. The board builds nodes with `textContent`, so the text isn't parsed as HTML there. The worst an agent can do is add findings, which only makes autopilot hold. That fails safe.
- **The person's write (`tell`): spoofing and repudiation.** `tell` writes the person's-write row before it writes the file. `person_chain()` walks only this change's `decisions.md` rows that carry `from`. An agent edit before a `tell` changes that row's `from`, and one after leaves `now` off the chain, so either still stops the run. The tests named in R3 pin both cases. Because a row with `from` never equals a `_ledger_line()` row, `vouched_text()`'s whole-row match can't treat it as a vouch.
- **Getting round the marker: elevation (accepted, not new).** A builder with Bash could run `env -u SDLC_FACTORY_AGENT_SESSION factory.py tell …`, or append rows to the records ledger in the git common dir directly. The second has always let an agent forge vouches for gate and build records. The spec and `AGENT_SESSION_ENV`'s comment both say the marker guards against an accident, not against a deliberate attack, and AGENTS.md says the same of `AUTOPILOT_RUN_ENV`. This change adds no new kind of exposure.
- **Spec amendment: tampering.** Only a blocking line *the person* decided can make `amend` edit the spec (`amend_answers(ledger)` defaults to `by="person"`). Autopilot does take a blocking line's first option, and the builder can make that `add a requirement: …`. So autopilot can record such an answer, but it never edits the spec: `_amends()` ignores it, `cmd_amend` refuses it, and `hold_causes()` holds the change on it (`a requirement only the person adds`). `amend` writes only `spec.md`, without committing, between sessions.

**Medium**: none.

**Low**
- `runs/tell.md` isn't in `WATCHED`, and while a session runs, `tell` and the builder share the change folder. A builder could write `runs/tell.md` in the gap between the skill's `Write` and `tell` reading it, and its words would be recorded as the person's. The gap is short, and the builder could already forge rows directly (see above), so this adds little. The fix is cheap: the skill could pass a digest of the words it wrote and `tell` could compare it, or `tell` could print the words it recorded so the supervisor shows them to the person.
- `person_chain()` accepts any `now` reachable from `before` through *older* rows. So if the ledger is later set back to an earlier text (for example by a hand restore after a stop), an agent can write it back to a text the person once wrote and the guard won't notice. That only restores the person's own earlier words, so the impact is negligible.

**Checked**
- I read the diffs of `factory.py`, `run_state.py`, `autopilot.py`, `factory_records.py`, `sdlc.py` and the build skill's new `allowed-tools`.
- The two new rules (`tell *`, `amend *`) are written exactly as the skill runs them, and neither grants anything to an agent session.
- `child_env()` strips `AGENT_SESSION_ENV` from host commands. Only an agent's own commands get it back, through `session_marker()`, in `_run_unheld` and `cmd_command_run`.
- `tell` writes with `newline="\n"`, reads as UTF-8 and runs no subprocess.
- The words must be one line, so they can't inject extra ledger lines.
- `--to` is matched only against ids already in the ledger, so it can't be used to reach a path.
- The gate record `build/round-1.gate.md` says `GATE: PASS` (round scope, exit 0). I didn't run the gate myself.

- NIT: plugins/factory/scripts/factory.py:443: `cmd_tell` reports the change and id but not the words it recorded; printing them lets the supervisor show the person the exact line, which would catch a swapped `runs/tell.md` {robustness S med}
