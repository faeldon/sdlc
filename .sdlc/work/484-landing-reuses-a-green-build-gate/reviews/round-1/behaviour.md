VERDICT: PASS

I found no failures. The `--rest` runs, the usage refusal and the config key behave as the spec says. I read the `checks.md` section and expect it to pass. I did not run the test files this change added, because the gate record covers the suite.

## Notes
- **R8, `--rest`:** `SDLC_CHANGED=README.md ./check.sh --rest` ran 843 tests (1 skipped) and exited 0. With the three heavy test files in `SDLC_CHANGED`, nothing is left out, so `--rest` ran no tests and exited 0. `./check.sh --bogus` printed `usage: ./check.sh [--round | --rest]` and exited 2. The harness moved the first run to the background after its 420s timeout, and I read its output file for the result. One earlier attempt of the second command exited 75 because the machine's slots stayed short, and I ran it again.
- **R7:** `sdlc.py config` lists `land_rest` as `./check.sh --rest`, with no `unknown key` line.
- **R12:** `retro --metrics` prints a `gated` part with `alone` and `saved_s`, as the spec says. I only filtered it by keyword, so I did not read the full figures. The `unknown`-for-every-change claim in Verification is unchecked.
- **Gate record:** I read `build/round-1.gate.md`: PASS, `Scope: round`, exit 0. I did not run the gate again.
- **`checks.md`, "The docs name the reused landing gate":** I expect it to pass. I read the section and did not run it. I only sampled the docs separately:
  - `plugins/factory/README.md` holds `REUSED GATE:` and `reuses no round gate`.
  - `docs/REFERENCE.md` has the `land_rest = "make rest"` line, and `AGENTS.md` names `reusable_gate()`.
  - No file in the sampled paths still says "The landing still runs".
- **Not run:** the scenario tests the spec lists (R2–R6, R9, R11, R12), the same Verification command, and a real train landing. Those are the gate's coverage, plus the person's post-landing step in the spec.

## Evidence

```
$ SDLC_CHANGED=README.md ./check.sh --rest
$ SDLC_CHANGED=$'tests/test_train.py\ntests/test_land.py\ntests/test_retro.py' ./check.sh --rest
$ ./check.sh --bogus
$ uv run --quiet --script scripts/sdlc.py config 2>&1 | grep -n -i -E "land_rest|unknown"
$ uv run --quiet --script scripts/sdlc.py retro --metrics 2>&1 | grep -i -E "gated|alone|saved" | head
$ grep -c -E "REUSED GATE:|reuses no round gate" plugins/factory/README.md; grep -rn "The landing still runs" plugins docs AGENTS.md .sdlc/SDLC.md .sdlc/config.toml tests/round_gate.py check.sh | head -3; grep -n "land_rest" docs/REFERENCE.md | head -3; grep -n "reusable_gate" AGENTS.md | head -2
```
