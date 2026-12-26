VERDICT: PASS

## Notes

**Where untrusted input comes in, and what it can reach.** This change touches four places:

1. **The resolver's output** (a model's output) now also reaches a far-behind change's conflict.
2. **The base branch's commit history**, which `closed_on_base()` reads to decide whether a change has landed.
3. **The landing question's wording**, which is what the person's yes approves.
4. **`fresh`'s run before a build's yes**, where no agent may run.

**Each threat model category (STRIDE), checked against the diff:**

- **Tampering by the agent.** The resolver's widened reach goes through the stack's existing path, unchanged. `cmd_resolve()`'s fence (`_stray()`, `_staged()`, `_replayed()`) still limits the agent to the files the conflict names. No agent commits. `_bring_up_behind()` runs no agent; it only stops moving a branch for a change it keeps. The resolution is reviewed at the run's depth before `close` (R3, and `land_verdict()` is unchanged).
- **Elevation of privilege: a yes covering more than it says.** The yes now covers the resolver on a far-behind change, and `BEHIND_SAID` says exactly that ("resolved at that stack by the landing agent and reviewed again"). `behind` is still in the signal list (`landing.py:1218`, added at `:1688`). A far-behind change therefore never lets the landing approve itself (`--by auto`): the person sees the question. Under autopilot, sensitive or irreversible paths and the plugin's own code are still held (`hold_causes()`), and the resolver already ran at autopilot's stacks before this change, so autopilot gains no new reach.
- **Tampering by a worktree left mid-rebase.** A failed `resolve --abort` is still `refused` and left out (R4). So the train's `resolve` step never acts on a rebase that `sdlc.py resolve` started over a temporary commit of set-aside work.
- **Before a build's yes.** `cmd_fresh()`'s refusal is still the same text, word for word, and it still leaves the conflict for the person. I ran `test_fresh_refuses_a_real_conflict_for_the_person`: it passes.
- **Spoofing in `closed_on_base()` (nit 2026-12-25-25).** This makes the check stricter. A plain subject match used to be enough to record a change `landed`. Now the commit also needs one parent and `Sdlc-LandedVia: way=pr commits=<n>`, with the count matching where it is recorded. This is the shape `closing.proposed_entry()` already requires. A plain commit, a merge or a wrong count is passed over, and the train stops for `/sdlc:close` by hand rather than recording `landed`. Someone who can push to the base could still write a matching trailer by hand. But they could already put arbitrary content on the base, so this is no new exposure. I ran `test_a_close_subject_alone_never_finishes_a_proposed_change`: it passes.
- **Leaked secrets or data.** Nothing new: no logs, credentials or dependencies are added. The new `to_resolve` reason holds only the change name, the base and the conflicted paths, which `fresh` already printed.
- **Destructive operations.** None are added. A kept change's `moved` record stays `state: refused, undo: None`, so `--stop` and an ejection return it to `pre`, or leave it as it was, and never offer an undo that would drop a commit (R6, and the tests for 415 and 422 pass unchanged according to the gate).

**Medium, Low or Info findings.** None that affect security.

- NIT: plugins/factory/scripts/landing.py:3650: `closed_on_base()` accepts an `Sdlc-LandedVia:` line anywhere in the commit body, not just in its closing trailer block. This is harmless because close writes the body, but the check would be stricter if it read only the closing trailer block, as `metrics.parse_trailers` does {robustness S low}

**Done well:** the change reuses the stack's own resolver path rather than adding a second path with its own fence. It keeps "no agent before the yes" for `fresh`. And it tightens `closed_on_base()` on the way.

**What I checked and ran:** I read `intent.md`, `spec.md`, `checks.md`, the full diff of `plugins/` and the new tests in `tests/test_land_pr.py` and `tests/test_factory_gate.py`, the gate record (`build/round-1.gate.md`, PASS at round scope), `factory._words()`, and the shape of `closing.py`'s `LANDED_VIA` and `proposed_entry()`. I ran the R10 and R5 tests in the foreground with no parallel workers: 2 passed. I did not run the gate itself.
