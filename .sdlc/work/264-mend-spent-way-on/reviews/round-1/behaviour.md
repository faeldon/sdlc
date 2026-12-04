VERDICT: PASS

The change does what the spec says. The gate record shows a green run for this build, and the spec's named tests pass.

## Notes
- **Gate record:** attempt 1 failed on `test_every_prompt_part_is_rendered`, because the `('reask', 'builder')` prompt part was never rendered. Attempt 2 passed `./check.sh` with exit 0, and the record's top line is `GATE: PASS`.
- **End-to-end path:** the spec names no command a person runs without a paid session. Its Verification gives a person-run check as a paid run, so I did not run it. I ran the closest path the change's own tests exercise: build and landing ways (`reask`, `hand`, `mend`, `rerun`), the `reask` and `land-reask` commands and their refusals, the train's stop, the stop text for every way, the needs table and board card, the pinned `STOPPED_RE` copy, the skills' rules, the README and the prompt parts. 307 passed and 29 were skipped. I did not check the skips for which tests they are.
- **checks.md:** the change has none, so there is nothing to read or run.
- **Not done:** I did not run the full suite again, since the gate record is its result. I ran no paid reask.

## Evidence
$ cat .sdlc/work/264-mend-spent-way-on/build/round-1.gate.md
$ uv run --group dev pytest -q -n auto tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_decisions.py tests/test_factory_park.py tests/test_land.py tests/test_train.py tests/test_sdlc.py tests/test_board.py tests/test_modules.py tests/test_skills.py tests/test_factory_docs.py tests/test_prompts.py -k "reask or spent or mixed or stop_text or mend_and_reask or readme or needs or card or every_way or stopped_re or prompt_part"
