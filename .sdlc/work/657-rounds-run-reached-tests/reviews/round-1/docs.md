VERDICT: PASS

- NIT: check.sh:17: the comment line that ends "which this repo no longer sets (565, 657), so it runs by hand. `--failed` is this repo's `[commands] bisect_check` (564): a" is well over the width of its neighbours. Rewrap it. {docs S low}
- NIT: docs/REFERENCE.md:34: the example comment says `land_rest` is "what round_check leaves out". The generic contract in REFERENCE.md is still right, because it is the host's own `round_check`. Only this repo's `--rest` now leaves out less than its `--round` does, and CONTRIBUTING.md already says so. No edit needed. {docs S low}

## Notes
- The new CONTRIBUTING.md text matches the code on every point I checked:
  - `MAX_AGE` is 2 days.
  - `WHOLE_DIRS` is 20.
  - `REACHES_ALL` holds `check.sh`, `pyproject.toml`, `uv.lock`, `gate.yml`, the gate modules and the builder.
  - `SDLC_FORK`, `SDLC_CHANGED` and `SDLC_IMPACT_MAP` are all read as described.
  - `test_no_land_rest_while_rounds_narrow` exists.
- `.sdlc/SDLC.md`, `.sdlc/config.toml` and the `check.sh` header all describe the narrowing and the rebuild command the same way. They point to CONTRIBUTING.md, *The gate*, so the detail is said once.
- Context docs: `AGENTS.md`, `README.md` and `REFERENCE.md` make no claim the diff changes. AGENTS.md says nothing about round narrowing, and REFERENCE.md describes a host's `round_check` contract in general terms.
- I read `AGENTS.md`, `docs/CONTRIBUTING.md` (the diff's sections), `docs/REFERENCE.md` (the `round_check`, `round_remote`, `land_rest` and tune passages), the diff, `intent.md`, and the docstrings of `tests/impact_gate.py` and `tests/impact_map.py`.
- I did not read the whole of `spec.md` or `plan.md`. If the spec promises another doc line, such as a mention in AGENTS.md's *The factory* section, I wouldn't have seen it.
