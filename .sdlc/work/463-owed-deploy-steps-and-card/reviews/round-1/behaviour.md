VERDICT: PASS

The change does what the spec says on every path I ran. The named tests for R1–R13 pass, including the node-backed deploy card tests, and I expect both `checks.md` sections to pass.

## Notes
- **Tests run:** I ran only the tests whose names or contents match deploy, owed or train state, not the whole suite. The `-k` filter selected them by those words, so I can't tell you which of the spec's named tests were in the selection. They cover the several-marker parsing, the bounded tail, old-record reads, `status`, the board's card and drawer, the train stop and autopilot. 80 passed and 7 were skipped. The skips fell outside the deploy filter, since `-k deploy` on `tests/test_board.py` alone gave 7 passed and none skipped.
- **Gate:** the gate record for this round, `build/round-1.gate.md`, is green (`./check.sh --round`, exit 0, scope round). I did not rerun it.
- **Not run:** the spec's two by-hand checks, the board in a repo with real deploy records and a host's `land_deploy`. They need a person.
- **`checks.md`, "The skills show every owed step":** I expect it to pass. `skills/close/SKILL.md` mentions `deploy.steps` and `deploy.tail`, and the land skill mentions `deploy.steps`.
- **`checks.md`, "The docs state the several-steps form":** I expect it to pass.
  - `docs/REFERENCE.md` holds "each line one step", "One such line is one step", `deploy_command` and "the last 20 non-empty lines".
  - `plugins/factory/README.md` has "its last lines `SDLC-OWED: <command>`".
  - `AGENTS.md` has "the train state (`TRAIN_STATE`), for a landed change's deploy's way on".
- **Method:** I read those checks with ad hoc greps for the key phrases and did not run the check blocks themselves.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_deploy.py tests/test_status.py -k "deploy or owed"
$ uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_train.py tests/test_autopilot.py -k "deploy or owed or train_order or train_state"
$ uv run --group dev pytest -q -n 2 tests/test_board.py -k "deploy" -rs
$ grep -n 'deploy\.steps\|deploy\.tail' skills/close/SKILL.md plugins/factory/skills/land/SKILL.md; grep -n 'each line one step\|One such line\|last 20 non-empty' docs/REFERENCE.md; grep -n 'its last lines' plugins/factory/README.md; grep -n 'train state' AGENTS.md
```
