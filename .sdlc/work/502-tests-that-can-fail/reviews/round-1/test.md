VERDICT: PASS

I found nothing that needs rework. Every requirement R1–R20 has a test or check that fails without it, going by the builder's recorded mutation runs and my own run of the central tests. I spot-checked the code and tests for R15 and R16, and the R13, R14 and R17 tests by running them. For the other requirements I relied on `notes.md`'s `## Can it fail` table and the gate record. I did not rerun those mutations or read their diffs.

- **R15/R16:**
  - The test runs `unreleased`, a checked release, a checked publish and `measure_change`. The three register readers and a guard on the register's path all raise, and the test also asserts that a recorded-reads list stays empty.
  - The control, `analyze()`, trips the same stand-ins.
  - The new `_open_change_names()` returns exactly `analyze()["open"]` on six folders: open, shipped, dropped, no stage, broken YAML and no intent.
- **R13/R14/R17:** `tests/test_nits.py`, `tests/test_round_gate.py`, `tests/test_prompts.py` and R17's retro test passed together: 145 passed in 9.62s, `-n 2`. I ran those files whole, not by test name, so the count is larger than R13's, R14's, R15's, R16's and R17's tests alone.
- **Gate:** `build/round-1.gate.md` records `GATE: PASS`, `./check.sh --round`, exit 0, 444.0s.
- **Test count:** `notes.md` gives `Tests before: 7527 tests` and `Tests after: 7536 tests`. Both are builder-reported, and I didn't rerun the whole suite.

## Notes

- **Two builder decisions I accept, both defaults:** R16 parses `stage:` with `frontmatter.load`, not `frontmatter_list()`. That is the only way to equal `analyze()` on every folder, including the broken-YAML one. R9's board half is a sibling `needs_node` test, so the non-node halves still run without node.
- **Checks I did not run:**
  - `Every drifted file has a disposition`: it greps `notes.md` for `` - `tests/…`: <disposition>. `` on each of the ten paths. I read all ten lines and each has one of the five words.
  - `The way to look again is written down`: it greps the `### A test that can fail` heading and six lead sentences. I did not confirm they sit in `docs/CONTRIBUTING.md`, but the check squeezes whitespace first, so a rewrap won't break it.
  - `Each rewrite was tried against a mutation`: it greps for twelve test-name rows and the two count lines. The table has a row for each name, and the `Tests before:` and `Tests after:` lines match the regexes. R9 has two rows, which is fine.
  - None of the three changes the tree.
- **Left for later:** the builder's `## Left for later` list in `notes.md` has six unticked leads. They aren't rework for this change.
- **FINDING:** `seed_preview()` in `plugins/factory/scripts/factory.py` calls `build_preview(start, check)` without `sensitive`, so a seed's preview never names the docs-only round that its question names. No test catches this. It is outside this change's scope and is already in `notes.md`.
- **NIT:** `tests/test_nits.py`: R15's guard reads the register only through `builtins.open` and `Path.read_text`, so `Path.read_bytes` or `os.open` would pass unseen. The three reader stand-ins still cover the real code paths {robustness S low}
