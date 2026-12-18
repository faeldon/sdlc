VERDICT: PASS

Both changes kept last round were made:
- **`docs/REFERENCE.md`:** The `setup-commit` and `setup-commit --check` text is now its own paragraph, after the `.sdlc/setup.json` paragraph. "It holds…" now follows "committed with the rest" directly.
- **`AGENTS.md`:** The *Setup: `drift()` and `readiness`* paragraph now covers `setup-commit`: its lock, the paths it stages, its subject, its refusals, no push, and `--check` as no write before a WAIT.

No new CHANGE items. The rework touched only docs, and the round-2 gate (`build/round-2.gate.md`) is `GATE: PASS` (`./check.sh`, exit 0). I ran no tests myself.

## Notes
- NIT: tests/test_setup_lifecycle.py:1119: the R6 `--check` test only exercises refusal (e). The `--check` paths for (a) to (d) are untested; they are shared with commit mode, which R4 covers. {tests S low}
- NIT: tests/test_setup_lifecycle.py:1141: the R5 hook is a `#!/bin/sh` script with `chmod`, so it can't run on Windows. The test isn't marked `portable`, so it doesn't run there. This is consistent with the repo's convention. {tests S low}
- NIT: .sdlc/work/436-setup-commits-what-it-wrote/checks.md:16: the negative greps for `it never commits` and `commits nothing` match a multi-word phrase on one line. A rewrap could split the phrase and the check would pass. The check would better join and squeeze the file's lines first, as the test-review guidance says. The README check on line 19 already does this. {tests S low}
- Checks in `checks.md`: I did not run them. I expect the negative greps to pass, since the docs no longer say "never commits". The README check, which squeezes whitespace, should also pass.
