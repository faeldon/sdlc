DECISION: ESCALATE

**Why:** Every requirement has a test, and the gate passed both rounds. Round 2 added the two missing R11 tests, which reviewers ran. Security's round-1 Medium is still open, and the arbiter didn't keep it. Any agent session that can run `factory.py` can begin `train --begin <ids> --by person --way direct` after a person declined or typed `leave one out`. That would push those changes to the remote's base with no pull request, so the person decides it before the landing. The real-host direct train is a person's step, and the repo's tests already cover each outcome it checks with a bare remote and a fake `gh`. None of those tests is replaced by that step.

## Open items
- Medium, security: `way_refusal()` (`train.py:980`) doesn't refuse `--way direct` inside an agent session (`AGENT_SESSION_ENV`), as `asking_refusal()` does. Nothing in the findings file or the arbiter's record clears it.
- Nit, code, F5 (`landing.py:4115`): the stop message always says to run `git pull --ff-only`, even when close failed for a reason that has nothing to do with the remote. The reviewer weighed it low value, so it is carried as minor.
- Nit, docs, F4 (`plugins/factory/README.md:2102`): the `train` flag list doesn't name `--way direct`. It is described at line 281, and it is carried as minor.

## Decisions to confirm
- SETTLED: D1: The spec's *Design* and *Contracts touched* ("every way out of a direct close clears the mark") and the `_direct_resume()` tests of round 2 cover finishing a change whose `Close` is already on the base. The train already finishes a proposed change in the same step, and `MEMBER_LIFECYCLE` is unchanged on purpose.
- SETTLED: D2: R1 requires pr-check and close `--check` to agree in the `land = "local"` case. Its test `test_pr_check_and_close_check_read_direct_alike` covers that case, and close `--check` reports no `direct` there.
- SETTLED: D3: R15 forbids changing `test_land.py`'s pinned keys, so `land-check` carries `direct` only when pr-check gives one. The gate passed with that file untouched.
- SETTLED: D4: R13 asks only that a change handed to a direct close is listed with `/sdlc:close <NNN>` as the way on. `left_direct` is a new, additive key. It leaves `left_proposed`, which autopilot reads and which words "#<number>", untouched.

## Every other reason I escalate
- ESCALATED: look: `plugins/factory/scripts/train.py: way_refusal()` — an agent session can begin a direct train, and so push to the remote's base, on a stale `LAND_SHOWN` record of `direct: true`. The fix is one line (the `AGENT_SESSION_ENV` check in `asking_refusal()`) plus one case in `test_way_direct_refuses_at_begin`. Decide whether to accept it as built, file it, or send it back for the fix.
  - RISK: medium: an agent session could push changes the person declined onto the remote's base, with no pull request. It needs a session that can already run `factory.py`, and AGENTS.md calls these markers guards, not a boundary.

## What the person should see at the landing
- SHOWN: Medium: stale offer record: the `direct: true` record in `LAND_SHOWN` isn't checked for age. A new `--asking` rewrites it, so it only matters between a declined question and the next one (security, Low).
- SHOWN: D5: R9's fold case can't come from close for a change that was never proposed. Close gives a `foreign` refusal instead, which also stops the train, so nothing is exposed.
- SHOWN: Policy: this widens what approves `_push_direct()`. The landing's `yes, land directly` now stands in for close's `yes, land it directly`, so one yes approves up to `[land] batch` unforced pushes. The spec's *Contracts touched* says so, and AGENTS.md is edited to match.
- SHOWN: Checks: `checks.md`'s two sections pass. The multi-line phrases already use `grep -qzE` with `[[:space:]]`. The single-line `-F` phrases are short and could fail only on a later rewrap. They should not be rewritten against `"$SDLC_BASE"`, because they check that this change's added text is present and the base lacks it. If a train stacks another change that rewraps those docs, loosen the single-line `-F` ones with `-qzE` and `[[:space:]]+` instead.

## For the person at ship
Start with `plugins/factory/scripts/landing.py` (`_direct_close()`, `_direct_resume()`, `_direct_closed()`) and `plugins/factory/scripts/train.py` (`way_refusal()`, `_train_begin()`). Then read `scripts/closing.py` (`direct_reading()` and the pr-check `direct` part). The published interfaces touched are pr-check's new `direct` part, `train --begin --way direct`, `land-check`'s `direct` key and `train --stop`'s `left_direct` key. The approved spec's *Requirements* (R1, R3, R6, R13) and *Contracts touched* name all of them. Only you can run the direct train against a real host with `[git] land = "pr"` and `[git] direct` set. It needs two ready changes and an account at or above the floor. It pushes to a real base branch.

- IMPACT: minor — someone holding the previous release can now choose `yes, land directly` at the landing to land a batch under `land = "pr"` with no pull request. Everything else behaves as before.

- UNDONE: pre-existing: plugins/factory/scripts/train.py:858: `train --begin --by person` (with or without `--way`) isn't refused in an agent's session (`AGENT_SESSION_ENV`), though recording the question it follows is; a guard like `asking_refusal()`'s at begin would close it for every way. → seed: Refuse `train --begin --by person` inside an agent's session. It cannot be filed as a bug because I haven't confirmed which severity words the process doc offers.
