VERDICT: PASS

## Notes

The change has no Critical or High finding. An `ADD:` line comes from the marshal, so it is untrusted model output. The script checks each one itself and never acts on the marshal's say-so. Before a change can join, all of the following must hold:
- It is ready now, and it was not in `ready_at_begin`, so a change the person saw and left out never joins.
- It is not already in the train, it has no landing commit, and its intent is at `stage: test`.
- No open instruction line names it.
- Each change it depends on is in the train (and not ejected) or closed on the base branch.
- The train stays within `[land] batch`.
- `land-check`'s own per-change reading (`change_entry()`) finds no signal and no exclusion. That includes `auto_off`, so with `land.auto` off nothing joins.

`land --by auto` checks the signals again before the commit, this time with the host's probe. A refusal there takes the change back out of the train (`_unjoin()`), so a signal that appears between the join and the commit still keeps it out. A joined change is always committed `--by auto`, on both commit paths (`by=` passed through `done()`). `_relanded_by_person()` never rewrites a joined change to `by=person`. Autopilot's trains, and trains begun before this change, take no addition.

**Medium.** `plugins/factory/scripts/train.py`, in `addition_refusal()` and `_candidates_said()`. Whether additions are allowed depends on `[land] auto` as the base branch says it at the time of each marshal call. The train is re-read from the base branch's config on every reading (`load_config(main)` at train.py:582). What the person's question said (`joins`, in `cmd_land_check()`) is not recorded anywhere. So if `land.auto` was off when the person said yes, and then a change in the same batch, or any commit to the base branch, turns it on mid-train, later `ADD:`s will join. The question the person answered never mentioned additions, and the spec's promise in R16 ("stays inside the promise only by saying so in the question") would not hold.

The harm is small: only a change with no signal can join, and once `land.auto` is on it would land by itself at the next landing anyway.

Fix: have `train --begin` record `joins: cfg["land"]["auto"]` in the state, and have `_no_additions()` refuse when it is false. The opposite case is already safe: if `land.auto` goes from on to off, `auto_off` refuses every addition.

**Low.** `plugins/factory/scripts/train.py`, in `_run_steps()`. An unreadable `ADD:` line's text is printed to stderr exactly as the marshal wrote it (`train: ADD {change}: …`), and written to `runs/marshal-<k>.checked.md`. Nothing strips control characters, so a reply holding terminal escape sequences could rewrite what the person sees in the loop's output. The line always starts with `ADD: ` and fits on one line, so it can't pass itself off as an `OUTCOME:` or `RULING:` line in the record. Fix: drop non-printable characters from the unread text in `_added()`.

**Info.** The marshal's prompt now lists the candidates' intent titles (`_candidates_said()`). The live changes' titles were already in it, so the prompt can be steered by text in a change no more than before, and every `ADD:` is checked by the script whatever the prompt said.

**Info.** A joined change records `checks_sha` when it joins. That makes its acceptance checks count as "as approved" for `checks_clearance()`, and its `accept` and cases run before its commit. This is the same as a member of a `land.auto` batch, and the approver has already judged those checks (`CHECKS: HARMLESS`), so the change adds no new exposure here.

**Info.** If the tip goes red, a joined change that hasn't been gated waits above it (`_gating()`). The train lands nothing until the whole live stack is gated green: `_train_gate()` returns None only on a passing tip. So no joined change lands without a gate.

- NIT: plugins/factory/scripts/train.py:2566: `name in state.get("ready_at_begin") or []` is read by Python as `(name in …) or []`, so it raises TypeError if `ready_at_begin` is None. Today `_no_additions()` always runs first and guarantees a list. Write `name in (state.get("ready_at_begin") or [])`. {robustness S med}

What's done well: the "clear" reading now lives in one function, used by both `land-check` and the train. A joined change is checked clear twice, once when it joins and once (probe included) before its commit. The change says the new right in the landing question rather than letting it go unsaid.

What I checked: `train.py`, `landing.py` (`change_entry()`, `_land_readiness()`, `land_signals()`' `auto_off`, `land_message()`, `_relanded_by_person()`), `run_records.py` (`read_ruling()`/`_added()`, `train_next()`), `parking.ready()`, `read_decision()`, and `sdlc.py`'s status lines. I read the round-1 gate record (PASS, attempts 1 and 2). I ran `pytest tests/test_train.py -k "addition or joined or join or read_ruling or land_auto_off" -n 1`, and 11 passed.
