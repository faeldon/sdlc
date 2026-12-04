VERDICT: PASS

The new path behaves as the spec says. The gate record is green on attempt 2. The spec's named tests pass. `preflight --question` on a change with no ledger gives the old wording.

I did not run the full end-to-end path in a scratch repo: a stopped run with open defaults, through `preflight`, then `ship --confirmed`. The tests cover it, and I read them in place of a live run.

## Notes
- **Gate:** `build/round-1.gate.md` shows attempt 1 failing and attempt 2 passing, with exit 0 on `./check.sh`. Attempt 1's failures were `test_archive` cases, `test_each_command_sits_beside_its_handler` and an unused fixture in `test_preflight`. Attempt 2 is the current build's record.
- **Preflight and ship tests:** 31 tests in `test_preflight.py` and `test_findings.py` pass. They cover R1–R6 and R10: the ledger part, branches, the question clause, the changed-id refusal, the preview, and the no-ledger case.
- **Script and skill tests:** 43 tests in `test_sdlc.py`, `test_skills.py` and `test_modules.py` pass. They cover R7–R9 and R12: the ship refusal, `--confirmed`, the skill text and the record-copy pinning.
- **No-ledger path (R10):** `preflight 254 --question` printed the unchanged question, with no assumed-decisions clause.
- **`checks.md`:** the change has none, so there is no acceptance check to read.

## Evidence
$ cat .sdlc/work/254-stopped-run-assumed-decisions/build/round-1.gate.md
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_preflight.py tests/test_findings.py -k "ledger or ship_branches or ship_question or ship_preview or assumed or changed or without_a_ledger or confirmed"
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py tests/test_skills.py tests/test_modules.py -k "ship_refuses or confirmed or assumed or question_with_every or RECORD or pinned"
$ uv run --quiet --script scripts/sdlc.py preflight 254 --question
