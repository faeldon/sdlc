---
id: 387
slug: xdist-worksteal
kind: plan
created: 2026-12-15
updated: 2026-12-15
---

# 387 — Run the suite with xdist's worksteal so no worker sits idle at the end · plan

> The build's plan for a Tier 1 change whose Approach touches more than a couple of files,
> written after reading them.

## Files to change

- `check.sh`: the pytest line gains `--dist worksteal`, after `-n "${SDLC_CPUS:-auto}"`.
- `round-check.sh`: the same flag on its pytest line, before the picked test paths.
- `.github/workflows/check.yml`: the Linux job's `pytest -q -n auto` gains `--dist worksteal`;
  the Windows job (`-m portable`, no `-n`) is untouched, since `--dist` without workers does
  nothing.
- `pyproject.toml`: `pytest-xdist>=3` → `>=3.2` (worksteal's first release); `uv.lock` follows
  through `uv lock` (only the recorded specifier changes; 3.8.0 stays locked).
- `.sdlc/config.toml`: `retro.test_times` runs the suite the way the gate does (a `[default]`
  decision; see the report).
- `AGENTS.md`, `docs/CONTRIBUTING.md`: the quoted pytest lines in *Commands* and *The gate*.
- `tests/test_hand_gate.py::test_check_sh_takes_the_share`: the pinned `check.sh` line.
- `tests/test_round_tests.py`: the two expected command lines (`:1595`, `:1623`).
- `.sdlc/work/387-xdist-worksteal/checks.md` (new): the CI line and the dependency floor, each
  pinned as an acceptance check, since only a revert could change them.
- `.sdlc/work/387-xdist-worksteal/notes.md` (new): the timing figures.

Left alone: `docs/REFERENCE.md`'s `pytest -n "${SDLC_CPUS:-auto}"` is a host-facing example of
taking a share, not this repo's gate.

## Work order

1. The gate's line: update the pinned lines in `test_hand_gate.py` and `test_round_tests.py`
   first, see them fail, then edit `check.sh` and `round-check.sh` until they pass.
2. CI and the floor: write `checks.md`, see each check fail, then edit `check.yml`,
   `pyproject.toml` and `uv lock`.
3. The docs and `retro.test_times`: the quoted lines follow the scripts.
4. `notes.md`: the timings.

## Tests

- check.sh runs worksteal: `test_check_sh_takes_the_share`.
- round-check.sh runs worksteal: `test_round_check_runs_its_steps_in_order`,
  `test_round_check_with_no_changed_path_runs_the_always_set_and_validates`.
- CI's Linux job runs worksteal, Windows' unchanged; the floor is `>=3.2`: `checks.md`.
- The whole suite passes under worksteal: the gate (`check.sh`, run by `factory.py check`).
- Wall time before and after at `-n auto`: not run by the builder, whose share is `SDLC_CPUS`;
  a step for the person at the landing (see the report).

## Rollback

`git revert` undoes all of it; nothing is written outside the repo.
