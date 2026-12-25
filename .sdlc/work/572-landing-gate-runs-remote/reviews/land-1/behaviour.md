VERDICT: PASS

I found nothing to change. The conflicts the landing resolved were in docs only, and I expect all three checks in `checks.md` to pass.

## Notes
- **Round-1 gate record** (`build/round-1.gate.md`): PASS, from the remote `./check.sh --round --remote`. I did not rerun the gate.
- **`gate.yml` is the base branch's:** I expect it to pass. The diff shows no change to `.github/workflows/gate.yml`, and `land-accept.md` records the check passing on the train's attempt.
- **This repo's landing gates run remote first:** I expect it to pass. `.sdlc/config.toml` holds both key lines (`land_remote`, `bisect_remote`) and all four required phrases. The old "every landing runs `check` in full on this machine" sentence is gone.
- **The docs say where a landing gate runs:** I expect it to pass. Every listed file has `land_remote`, `bisect_remote`, `Remote:` and `75`. `CONTRIBUTING.md` and `SDLC.md` each have the macOS sentence, and `SDLC.md`'s "Checks only a person runs" section names both `--remote` commands. The two forbidden sentences are absent.
- **Not run:** `checks.md` itself, as instructed, and the whole suite, which belongs to the gate.

## Evidence
- I read the landing record `build/land-1.md`. It says two docs conflicts were resolved, in `CONTRIBUTING.md` and `REFERENCE.md`, with both sides' wording kept.
- I read the diff of `factory.py`, `check.sh` and `sdlc.py`. It matches the spec.
  - `REMOTE_PAIRS` maps round, land and bisect to their remote and local keys.
  - Exit 75 falls back to the local command, and the record gets a `Remote: <key>` line.
  - The two new keys are in `CONFIG_KEYS`.
- I ran `pytest -n $SDLC_CPUS` on four named files: `tests/test_factory_gate.py`, `tests/test_remote_gate.py`, `tests/test_config_resolution.py` and `tests/test_train.py`. They ended with 682 passed and 1 skipped in 8m32s. Those four files hold the tests this change added or extended for the landing gate, the remote gate, the config keys and the train.
- I checked the three `checks.md` conditions by reading the files, not by running the commands. The greps above are in my own words and not copied from those blocks.
