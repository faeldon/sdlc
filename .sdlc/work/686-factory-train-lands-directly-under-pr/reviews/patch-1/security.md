VERDICT: PASS

## Notes

Round 1 does what D6 asked for. `train.way_refusal()` now refuses `--way direct` whenever `AGENT_SESSION_ENV` is set, whatever `LAND_SHOWN` holds. That closes the path where an agent session could use an old `direct: true` record to push changes the person declined straight to the remote's base. I found no Critical or High issue in what the round changed.

**Trust boundary.** The risk was a factory agent's session, which has Bash and can run `factory.py`, starting a direct train. Such a train pushes each `Close` to `refs/heads/<base>` with no pull request. Before this round, `way_refusal()` checked `--by`, `through_pr()`, the `LAND_SHOWN` offer and pr-check's offer again after the pull. None of those tells a person's session from an agent's: an agent could reuse a `LAND_SHOWN` record the person's earlier question left behind. The new check runs right after the `--by` check, before `pull-base` or any write to the train state. It is the same check `landing.asking_refusal()` and `tell` / `instruct` / `spike` already make. The factory sets `told[AGENT_SESSION_ENV] = "1"` for every agent's child and gives it back to the agent's own commands (`session_marker()`), so a builder's or reviewer's `factory.py train --begin --way direct` now fails. As the decision's RISK line and AGENTS.md say, this marker is a guard and not a boundary against a same-user process: a process could clear the variable itself. That is the same limit every other check on this marker has. It is not a new weakness, so it is not a finding.

**Coverage.** `way_refusal()` has one caller, `_train_begin()` at train.py:868, and that call happens before the pull. So every way of beginning a direct train passes through the new check. A later `train --run` from an agent session only continues a train the person already approved with `yes, land directly`, so the check doesn't need to run there.

**Test.** `test_way_direct_refuses_at_begin[agent]` records the person's question first, so `LAND_SHOWN` offers `direct`, then sets the variable. It asserts exit 1, a refusal, no train state and no `pull-base` call. The builder reports this case went red before the fix. One weakness: the assertion `"--way direct" in said` would match any of the refusals. Checking for `AGENT_SESSION_ENV` in the refusal text would tie the case to this particular check. This is Low, not a blocker.

**Docs.** REFERENCE.md's *A direct train* now lists the agent's-session refusal, and the `way_refusal()` docstring names D6.

**Checks.** I read the round's diff against `eb68ba57` for the two tracked files, and compared the test file with its version in that commit (it is untracked now). I also read `decisions.md` (D6), `build/patch-1.md`, the patch gate record (`build/patch-1.gate.md`: PASS, round scope, exit 0), and the code of `asking_refusal()` and `way_refusal()`. I confirmed that `os` is imported in `train.py` and that `way_refusal()` has one caller. I ran no tests and not the gate.

- NIT: docs/REFERENCE.md:565: the rewrap left one line at 117 characters, where the paragraph around it wraps under 100; move "or a fold stops" onto the next line {style S low}
- NIT: tests/test_land_direct_train.py:356: the `agent` case would pass on any refusal that contains `--way direct`, not only the agent's-session one; assert `factory.AGENT_SESSION_ENV in said` for that case {tests S med}
