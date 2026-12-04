VERDICT: PASS

The register-only move behaves as the spec describes. The gate passed on this build, the targeted tests pass, and the one acceptance check should pass.

## Notes
- **Gate:** the record at `.sdlc/work/270-register-moves-no-regate/build/round-1.gate.md` reads `GATE: PASS`, with exit 0 from `./check.sh` on this build.
- **End-to-end path:** the spec names no command a person would run, so I ran the nearest paths, the change's own train and land tests. `pytest tests/test_train.py tests/test_land.py -k "register or moves or question"` passed 15 tests. Together they cover R1–R8: the register-only detection, the train with no new gate, the race at close, the carrying-register case, the question text, and the unchanged stop outside a train.
- **Spec's Verification grep:** `rg -F "never gated or reviewed again"` hits the question in `plugins/factory/skills/land/SKILL.md` and the clause in `plugins/factory/scripts/landing.py`, one hit in each as the spec's Verification expects.
- **checks.md** has one check, "The land skill quotes the register-move clause in its question". I read it and did not run it. I expect it to pass, because I ran the same `rg -q -F` pattern from it as a read-only match against `SKILL.md` and it exited 0.
- **Not run:** the full suite (the gate record covers it) and the person's real-train check from the spec's Verification, which needs a live train.

## Evidence
$ cat .sdlc/work/270-register-moves-no-regate/build/round-1.gate.md
$ uv run --group dev pytest tests/test_train.py tests/test_land.py -q -n auto -k "register or moves or question"
$ rg -F "never gated or reviewed again" plugins/factory/skills/land/SKILL.md plugins/factory/scripts/landing.py
$ rg -q -F "up to <moves> times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order" plugins/factory/skills/land/SKILL.md; echo rg=$?
$ cat .sdlc/work/270-register-moves-no-regate/spec.md; cat .sdlc/work/270-register-moves-no-regate/checks.md
$ git diff cdb2dc324ffea0fb54dd3320fec9462f01f3fbac...HEAD --stat
