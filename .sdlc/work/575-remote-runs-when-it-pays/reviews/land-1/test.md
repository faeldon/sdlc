VERDICT: PASS

The landing round only resolved two conflicts, in `plugins/factory/README.md` and `tests/test_machine.py`. In both, the resolution kept both sides whole. I found no conflict markers left under `tests`, `plugins` or `docs`.

The landing gate record, `build/land-1.gate.md`, reads `GATE: PASS`. It ran `./check.sh --remote` with exit 0, and its `Tree: unchanged` line shows the run left the tree as it found it. I ran no tests myself this round. The round-1 test review already ran the change's 46 new tests, and all passed. The landing's own `tests/test_machine.py` run printed `550 passed`.

## Notes
- **Coverage:** R1 to R10 each map to a named test in `tests/test_factory_gate.py`, `tests/test_machine.py` or `tests/test_remote_gate.py`. The round-1 review's list stands. The conflict resolution kept 575's block and the base's 577 block in `tests/test_machine.py`, so no 575 test was lost.
- **R11 and R12:** these are acceptance checks in `checks.md`, which I read and did not run. The landing runs them.
  - *No new switch (R11):* I expect it to pass. It counts the three remote keys in `REMOTE_PAIRS` and checks that `scripts/sdlc.py` and `defaults/` are unchanged. It also checks that no switch key is set and that `REMOTE_PAYS = 2`. Reverting the rule or adding a switch would fail it.
  - *The docs say when a remote pays (R12):* I expect it to pass. It squeezes whitespace before grepping, so a rewrap won't break it. Only a deliberate rewording of those docs would fail it.
  - Neither check changes the tree.
- **README conflict:** the README's joined sentence is documentation only. `checks.md` greps for "A remote runs first only when it pays (575)", which sits elsewhere in the README, not in the merged paragraph.
