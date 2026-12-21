DECISION: READY

**Why:** All seven round-1 reviewers returned PASS and the round gate is green. I found no open finding and no disagreement. The two person-only UI checks are the maintainer's UI pass. The spec and the board tests already cover the same behaviour (R13–R16), so neither one replaces a test the repo could run. Both defaults are settled by the spec's own requirements, and nothing in the ledger is blocking.

**Open items:** none.

**Decisions to confirm**
- SETTLED: D1: Spec R12 says the ask record's patterns are defined once in `run_records.py`. `patch_ask_builds()` needs all five patterns to judge "won't read" as the factory's `read_patch_ask()` does. Moving all five matches R12 and the "one reader of a run's records" rule in the spec's constraints.
- SETTLED: D2: The intent's Outcome puts the `P<k> builds:` line beside the live `→ now:` line (spec R14–R15). The `P` rows already show finished rounds. Showing the line only while the round runs is a display detail and changes no contract.

**What the person should see at the landing**
- SHOWN: The diff touches the sensitive paths `scripts/closing.py` and `plugins/factory/scripts/train.py`. The `waiting` deploy state is new, and an older `train.py` still stops on it and words it `stopped (exit 77)`, as the spec's two-versions note says. — This is where the deep review applies.

**PERSON**
- PERSON: On a scratch host with `land_deploy = "sh deploy.sh {id}"` (a script that prints `{"command": "! make deploy -- {id}"}` and exits 77) and `land_deploy_handover = [77]`, close a change. Check that the board card reads `deploy · waiting on you`, that its drawer shows the command and copy buttons, that `status` lists it under Needs you, and that `sdlc.py deployed <NNN>` clears it. The maintainer runs this.
- PERSON: Look at a card during a real patch round. Expect a `P1` row, `→ now: patching · <step>`, and `P1 builds: D6`. The maintainer runs this UI pass.

**For the person at ship:** Look first at `scripts/closing.py` (the deploy `waiting` state and handover exit), `plugins/factory/scripts/train.py`, and `run_records.py` (the moved ask patterns and `patch_round_rows`). Then look at `board.py` (`_patching`, `next_action`). The spec's *Contracts touched* approves the published interface, which is the new `land_deploy_handover` config key. It is additive and not `breaking`.

- IMPACT: minor — a host can now set `land_deploy_handover` so a deploy that needs the person reads as waiting, not stopped. The board cards also gain patch-round rows.

- UNDONE: `landing.py`'s `CLOSE_KEYS` (the keys whose change a landing flags as a `commands` signal) doesn't name `land_deploy_handover`. It decides no command a close runs, only how one exit reads, so the spec left it out; but a change that sets it in a batch changes how a later change's deploy reads in the same train. Worth a look whether it should be a signal too. → seed: Decide whether land_deploy_handover is a landing commands signal
- UNDONE: `status`'s Landing line for a put-back change still says `→ /sdlc-factory:land NNN` while a patch round runs on it; R16 fixed the board's next step alone. `status` builds that line in `_close_line()`, apart from `board.next_action()`. → seed: Make status's Landing line say a patch round is running
