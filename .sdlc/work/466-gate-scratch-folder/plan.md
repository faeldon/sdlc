---
id: 466
slug: gate-scratch-folder
kind: plan
created: 2026-12-19
updated: 2026-12-19
---

# 466 — The gate's test runs can put their temp files in a scratch folder the machine names · plan

> How the change is built: the files it touches, the order, the tests and what a revert leaves.

## Files to change

- `check.sh`: after the argument check, before ruff, read `${SDLC_SCRATCH:-}`; when non-empty,
  refuse with exit 2 and one stderr line naming the variable and the path unless it is a writable
  directory, else `export TMPDIR="$SDLC_SCRATCH"`. Unset or empty: nothing runs, nothing exported.
- `tests/test_round_gate.py`: beside `test_check_refuses_an_unknown_argument`, the other test that
  runs `check.sh`, the scratch tests.
- `docs/CONTRIBUTING.md`, *The gate*: a `### A scratch folder for the suite` section, per platform,
  with placeholders.

## Work order

1. The scratch tests, red against today's `check.sh`, then the block in `check.sh`, green.
2. The CONTRIBUTING.md section.

## Tests

Each copies `check.sh` into `tmp_path` and runs it with stub `uv` and `claude` on `PATH`: the stub
`uv` logs its arguments and the temp folder Python's `tempfile.gettempdir()` gives under the
environment it got, which is the root pytest's `tmp_path_factory` numbers its
`pytest-of-<user>/pytest-N` folders under.

- `test_check_puts_the_suite_temp_files_under_sdlc_scratch`: set to a folder, the pytest step's
  temp folder is that folder (Outcome 1).
- `test_check_leaves_the_temp_folder_alone_without_sdlc_scratch`: unset and empty, the pytest
  step's temp folder is the caller's `TMPDIR`, untouched (Outcome 1, Constraints).
- `test_check_refuses_an_sdlc_scratch_that_is_no_folder`: a missing path and a file, exit 2,
  stderr names `SDLC_SCRATCH` and the path, and no `uv` step ran (Outcome 2).

Outcome 3 (reaching every gate) needs no code: `host_env()` and `child_env()` pass the
environment through; Outcome 4 is the docs section.

## Rollback

Nothing outside the tree: `git revert` undoes it. A scratch folder a person made stays theirs.
