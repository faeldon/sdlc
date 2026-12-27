VERDICT: PASS

## Notes

- **Check "The build skill reports the landing facts" (R17):** I expect it to pass. I ran only its text matching, a `tr | grep -F` over two files. It matched both phrases in `SKILL.md` and `patch-round.md`, and it exited 0. I did not run the section itself.
- **Check "The docs name the paired rounds" (R18):** I expect it to pass. The same kind of text match over the README, `land/steps.md`, `AGENTS.md`, `marshal.md` and `prompts/marshal.md` found every phrase and exited 0.
- **Not run:** the full suite and the gate command. The gate record, `build/land-1.gate.md`, is `GATE: PASS` (`./check.sh --remote`, exit 0, build 2d0d80fa, tree unchanged).
- **Not run:** a live train with real agents. Pairing is only exercised through the test drivers.

## Evidence

The spec's own Verification section names no person-run command. I took the closest path to be its named test commands, which drive a train through the pair and the handback with the repo's test drivers.

1. **Train:** `pytest tests/test_train.py -k "pair or fault or aside or independent or restack_conflict_after"` with `SDLC_CPUS` workers gave 33 passed. These cover R1–R11 and R19:
   - the two-change `FAULT` and its proof of each change;
   - opening a pair, and the fallback to the serial path;
   - each round building on its own stack;
   - the two rounds running in one group;
   - a single tip gate;
   - the set-aside after a shared path;
   - the rerun after a red tip;
   - the restack conflict;
   - every way a pair ends.
2. **Patch rounds, lifecycle, records, modules, factory loop:** a selection from `test_patch_round`, `test_patch_lifecycle`, `test_run_records`, `test_modules` and `test_factory_loop`, covering R6, R8's `aside` row, R12–R16 and the `near()` move. It gave 259 passed.
3. **Docs and skills:** the two `checks.md` blocks, as above, both exited 0.

I found no failure, and I'm raising no CHANGE or DECISION.
