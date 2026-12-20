VERDICT: PASS

I found no failures in patch round 1. The patch makes every landing gate scan the change folder for leaks first. It does this for a reused gate and a `land_rest` gate too. A hit turns the gate red with `Exit: leak` and runs nothing. In a train, the change holding the leak is ejected before close.

## Notes
- **End-to-end path:** the spec names no command a person runs for this. I ran the closest path, the two new tests in `tests/test_train.py`, and 4 passed. The builder reports `test_a_leak_in_the_folder_is_a_red_landing_gate` across three gate kinds: reuse, `land_rest` and `check`. Each ends in a red gate with `Exit: leak`, no check run, no reuse reported, and the change ejected. The tip-ejection test covers a leak under the tip: it ejects the first change, and the second lands.
- **Gate:** I did not run the full gate again. `build/patch-1.gate.md` reads `GATE: PASS` (`./check.sh --round`, exit 0).
- **D6:** the person's decision was to run the leak scan over the change folder at every landing, a reused or `land_rest` gate included. A hit is a red gate. The docs diff matches that: `docs/REFERENCE.md`, the factory README and the land skill all describe the leak gate.
- **checks.md (one check, "The docs name the reused landing gate"):** I read it and did not run it. I expect it to pass. The patch only adds wording, and I saw no diff hunk removing the strings it greps for (`REUSED GATE:`, `land_rest`, `gate=<kind>`, `gate_reused`, `commands.land_rest`, the `reuses no round gate` phrase). The wording it forbids, "The landing still runs `check`", is not added by the patch.
- **Not covered, and not a change request:** a host with no `[commands] check` has no landing gate, so nothing is scanned there. Text written between the gate and close isn't scanned either. The builder lists both in `plan.md`.

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider -n 1 tests/test_train.py -k "leak_in_the_folder or leak_under_the_tip"
```
