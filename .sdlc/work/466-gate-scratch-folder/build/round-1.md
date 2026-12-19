I added `SDLC_SCRATCH` to `check.sh`. When it names a folder, the suite's temp files go there instead of the system temp folder. The three new tests pass, and I left everything uncommitted. I didn't run the full gate; the factory runs it after this report.

**What I built** (`plan.md` written first; the build matches it)
1. **`check.sh`**: a new block runs right after the argument check and before ruff. If `SDLC_SCRATCH` is set and non-empty but isn't a folder that can be written, the script stops with exit 2 and prints `SDLC_SCRATCH is not a folder that can be written: <path>`. Otherwise it sets `TMPDIR` to that folder for the rest of the script. pytest then makes its own numbered `pytest-of-<user>/pytest-N` folders there, so gates running at the same time never share or wipe each other's. If the variable is unset or empty, the block does nothing. Every gate that runs `check.sh`, `sdlc.py gate` included, passes the environment through already, so neither script changed.
2. **`docs/CONTRIBUTING.md`**: a new section, *A scratch folder for the suite*, at the end of *The gate*. It says why the variable exists, what it does, that it belongs to this repo and not to a host, and how to set one up:
   - **macOS:** an APFS volume with an empty `.fseventsd/no_log` and Spotlight off (`mdutil -i off`).
   - **Linux:** a folder on disk when `/tmp` is a tmpfs.
   - **Windows:** a Dev Drive.

   Paths are placeholders only (`/Volumes/Scratch`, `<path>`, `<container>`).

**Tests added** (in `tests/test_round_gate.py`, next to the existing test that runs `check.sh`). Each copies `check.sh` into a temp folder and runs it with fake `uv` and `claude` commands. The fake `uv` records each step's arguments and the temp folder Python reports, which is where pytest makes its folders.
- `test_check_puts_the_suite_temp_files_under_sdlc_scratch`: with the variable set to a folder, the pytest step's temp folder is that folder.
- `test_check_leaves_the_temp_folder_alone_without_sdlc_scratch`: unset or empty, the pytest step keeps the caller's own `TMPDIR`.
- `test_check_refuses_an_sdlc_scratch_that_is_no_folder`: a missing path and a file each give exit 2, the message names `SDLC_SCRATCH` and the path, and no step runs.

**Test runs**
- Before the fix, the "set" and "refuse" tests failed as expected: the pytest step ran under the old temp folder, and a missing path got exit 0. The "unset" test already passed, which is right.
- After the fix, `tests/test_round_gate.py` passes 12 of 12 and `tests/test_nothing_local.py` passes 8 of 8. ruff and the format check are clean on the test file.

Nothing left in `notes.md`. A `.venv` appeared in the worktree when `uv run` first ran; `git status` doesn't list it, so git ignores it.

- DECISION: [default: spec] Refuse a bad `SDLC_SCRATCH` with exit 2, as the argument refusal does? Going ahead with exit 2 unless told otherwise.
  - OPTION: exit 2 — matches `check.sh`'s other refusal before any step runs; any non-zero exit reads as red to a gate either way
  - OPTION: exit 1 — a test failure's exit; the two kinds of refusal can no longer be told apart
  - WHY: the intent's Approach says exit 2, and it matches the usage refusal
- DECISION: [default: spec] Test with the real `check.sh` copied into a temp folder and fake `uv`/`claude` on `PATH`, rather than a separate copy of only the scratch block? Going ahead with that.
  - OPTION: the real `check.sh` with fake commands — it tests the script as shipped, including that the refusal comes before ruff; costs about one fake script per command
  - OPTION: a copy of only the scratch block — simpler, but it can drift from the real script and can't show the block runs before ruff
  - WHY: the Outcome's "exits non-zero before ruff runs" can only be shown on the real script

- UNTESTABLE: none

## Evidence

```
$ uv run --group dev ruff check tests/test_round_gate.py && uv run --group dev ruff format --check tests/test_round_gate.py
$ uv run --group dev pytest -q -p no:xdist tests/test_round_gate.py
$ uv run --group dev pytest -q -p no:xdist tests/test_nothing_local.py
```
