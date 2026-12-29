VERDICT: PASS

No `checks.md` exists for this change, so there were no acceptance checks to read.

## Notes
- **Spec path:** the spec names no command a person would run. This change adds no CLI behaviour, only fewer git reads. I ran the closest paths: the change's own new tests for R1–R19, and `_blobs` against the real repo.
- **Gate:** `build/round-1.gate.md` is green (`GATE: PASS`, `./check.sh --round --remote`, Scope: round). I did not rerun the gate or the whole suite.
- **R12:** `GIT_PER_CHANGE` went from 42 to 16, so it was lowered and not raised.
- **Not run:** I did not run a full `retro` or `close` against a live host. The tests cover those paths with scratch repos.

## Evidence
- **Named tests:** I ran the change's new tests and the existing pins they rest on, with 2 workers, across `tests/test_archive.py`, `test_register_lands.py`, `test_release.py` and `test_retro.py`. They cover:
  - R1–R3: the register plan.
  - R4: `_step_delete_branch`.
  - R5, R6, R9, R11: the batch reader.
  - R7, R8: the retrospective's records.
  - R13–R16: the history walk.
  - R17–R19: close's kept reads and the byte-identical `Close` commit.
  - R12: the `GIT_PER_CHANGE` bound.

  The result was 30 passed.
- **`_blobs` on this repo:** I loaded `scripts/sdlc.py` through `uv` and called `_blobs` on five specs. Those were an existing file, a missing path, a directory, a missing revision and `LICENSE`. For each, the result matched `_git(root, "show", spec)`. An empty spec list returned `{}` with no process started.
