VERDICT: PASS

## Notes
- `checks.md` has one check, `R10`. I expect it to pass, and I didn't run it. I re-ran each of its `grep` patterns by hand against the three docs, with newlines folded. Each pattern matches the file the check names.
  - `pr.md` has `Recommended:`, the `holds \`yes, land directly\`, \`yes\`` wording, and the `on a base that names no \`[commands] check\`, it holds \`yes\`` wording.
  - `REFERENCE.md` has "says which answer is recommended" and "plain \`yes\`, first, for one change".
  - `README.md` has "recommended and first for two or more changes" and "plain \`yes\` is recommended and first for one change".
  - None of the three docs contains "15 to 20 minutes" or "18 minutes".
- I did not run a live `land-check` on a real repo. The tests build their own two-change hosts, and I relied on them for the end-to-end path.
- The gate record `build/round-1.gate.md` shows PASS, and I didn't run the gate again.

## Evidence
- **Scope of the change:** `git diff` against c35f450 touches 5 files: `landing.py`, `pr.md`, `REFERENCE.md`, `README.md` and `tests/test_land_direct_train.py`. `landing.py` adds the `DIRECT_RECOMMENDED`, `PR_RECOMMENDED` and `UNCHECKED_RECOMMENDED` constants, and picks one by case.
- **End-to-end path:** I ran `uv run --group dev pytest tests/test_land_direct_train.py -q -n 2` with `SDLC_CPUS=2`. All 51 tests passed. The file covers the spec's R1 to R9 through `land-check` and `land_short()`: the order of answers, the recommendation sentence, the unchanged `details`, the count after `[land] batch` and `leave one out`, and the recorded `direct: true`. That is the closest path to the spec's, because the spec names no other command.
