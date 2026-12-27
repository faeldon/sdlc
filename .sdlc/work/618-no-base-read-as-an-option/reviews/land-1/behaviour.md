VERDICT: PASS

## Notes
- `checks.md` doesn't exist for this change, so there are no acceptance checks to read.
- The spec names no separate end-to-end command. I ran the closest one, `sdlc.py status` and `sdlc.py config` in a scratch repo with an option-shaped `git.base`.
- I didn't run the whole suite. The gate record `build/land-1.gate.md` is PASS (`./check.sh --remote`, exit 0).

## Evidence
- **Option-shaped base.** I set `[git] base = "--output=<scratch>/pwn"` in a scratch repo.
  - `sdlc.py status` listed a problem: `git.base '--output=…' begins with '-', which git would read as an option; set [git] base in .sdlc/config.toml to a branch's name`.
  - `sdlc.py config` returned the same text in its warnings.
  - The scratch directory held only `r`, so no `pwn` file was written.
- **Valid base.** With `base = "main"`, `config` still gives `"base": "main"` and `"base_source": "config"`, as before.
- **Named tests.**
  - The `base` tests in `tests/test_config_resolution.py` and the base/state tests in `tests/test_factory_spike.py` passed together, 16 in all.
  - The full `tests/test_factory_spike.py` passed, 45 tests.
  - The new tests cover the refused names, `check-ref-format` running once per name, and the spike `state.json` `base` guard.
- **Not run:** a spike resume or drop against an edited `state.json`. I rely on the passing spike tests for that.
