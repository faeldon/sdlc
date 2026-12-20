VERDICT: PASS

## Notes

This change moves the train and the patch-round code into two new modules, `train.py` and `patch_round.py`. It has no Critical or High finding. It adds no new way for untrusted data to come in. No new input, command, environment variable, subprocess, dependency or file path appears, and none of the existing ones is renamed. Going through each threat class:

- **Spoofing:** the agent-session refusal and the autopilot refusal in `cmd_patch` and `cmd_patch_verdicts` moved unchanged. They now read `factory.AGENT_SESSION_ENV`, `factory.autopilot_running` and `factory.NO_PATCH_AUTOPILOT` through the binding.
- **Tampering:** the code that changes branches moved unchanged. That is `--eject`/`--stop`'s `reset -q --keep` (`train.py:395`) and `resolve --onto`/`--continue`.
- **Repudiation:** the vouch calls (`factory._vouch`) moved unchanged.
- **Elevation of privilege:** `train.py` and `patch_round.py` make no `commit`, and call neither `ship`/`close` nor `_land_commit`/`_amend_patch`. The train amends a change's records only through `factory.landing._amend_record()`.
- **Information disclosure and denial of service:** nothing new.

Steps still run as `[sys.executable, str(factory.FACTORY_SCRIPT), …]` with `_run_env(main)` (`train.py:1601`, `:1624`), so the new module never runs its own path.

**What I checked and ran:**
- I read `intent.md`, `spec.md`, `decisions.md` (D1–D4, all open defaults that don't touch security), `build/round-1.gate.md` (GATE: PASS, `./check.sh --round`, exit 0) and the change's diffs.
- **A script comparing every top-level definition** (`python3 -I /tmp/rev500/cmp.py`) against the base. It compared `HEAD:landing.py` and `HEAD:factory.py` with the new `landing.py`, `factory.py`, `train.py` and `patch_round.py`, after normalising the `factory.<owner>.` prefixes and whitespace:
  - 124 definitions moved and none went missing.
  - The new names are only the two loaders and their module globals.
  - I read each of the 12 that differed through a line-by-line comparison of their bodies (`/tmp/rev500/show.py`). Each was a prefix, a rewrap, or a local renamed under R13 (`train` → `found`/`placed`/`state`).
  - Two of the 12, `cmd_patch` and `cmd_patch_verdicts`, also lost their `@memo_call` decorator. `_memo_commands(mod)` now wraps them as the module is loaded (`factory.py:698`, `_load_train()`, `_load_patch_round()`).
- **A check for stale reaches** (`python3 -I /tmp/rev500/stale.py`): every `landing.`/`train.`/`patch_round.`/`factory.` attribute reach in `plugins/factory/scripts/*.py` names something its owner defines. The two hits were `PATCH_DONE` and `PATCH_STOP`, which are defined in a tuple assignment at `factory.py:8078` that the script doesn't parse. So no check, such as autopilot's `factory.train.train_running` refusal, was left pointing at a name that no longer exists. Any name the move left unprefixed would fail ruff's `F821` in the gate.
- **`[review] sensitive`** now lists `plugins/factory/scripts/train.py`. The config is read from the base branch, so this change itself is reviewed at full depth because it touches `landing.py`. `patch_round.py` is left off, as the spec chose. Its guards came from `factory.py`, which was never listed. The only code that loses full depth is the two ~10-line readers `patch_unamended()`/`patch_amended()`, which decide nothing about what the landing commit stages.
- **Side effect:** my first comparison script ran past 120 s and was moved to the background. I waited for it in the foreground until it finished, and started nothing else meanwhile.

- NIT: .sdlc/REVIEW.md:72: the rewrap leaves `spec draft's split)` on a short line of its own, and the next line runs on unwrapped {style S low}
