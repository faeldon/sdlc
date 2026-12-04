VERDICT: PASS

## Notes
- The spec names no end-to-end command. I ran the closest path, which the change's own tests exercise. A decision at `stage: build` reads `handback`. After `factory.py stage 008 test` it reads `done`. `verdicts` does not move the stage.
- The board test shows a `handback` reading fills the track like `done`. The autopilot change treats `handback` like `done` in `build_step` and in the repeat check. Build's skill has a `handback` bullet running `factory.py stage <NNN> test`, and the old "Hand it back" line is gone.
- The gate record `build/round-1.gate.md` shows `GATE: PASS`. I did not rerun the gate.
- There is no `checks.md` for this change, so I read no acceptance checks.

## Evidence
$ cat .sdlc/work/272-handback-step-verdicts-names/build/round-1.gate.md
$ uv run --group dev pytest -q tests/test_factory_loop.py::test_a_decision_at_stage_build_is_handed_back_before_done tests/test_board.py::test_a_handback_step_fills_the_track tests/test_skills.py::test_the_build_skill_handles_every_step_verdicts_names
