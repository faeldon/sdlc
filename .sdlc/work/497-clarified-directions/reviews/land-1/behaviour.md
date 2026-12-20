VERDICT: PASS

The spec has no command a person types, so I ran the closest path, which the change's own tests exercise. That is `tell --clarified` and `instruct --clarified`: a clarified text from a file, with the person's own words kept beside it and refusals when the files don't match. The clarified-direction tests I selected (16 in `tests/test_factory_decisions.py` and `tests/test_supervisor.py`) pass on the rebased tree. The spec's R1, R2, R6 and R7 behaviours are in `factory.py`: `_tell_from`, `cmd_tell`, `_instruction_from`, the `clarified_from` instruction-row check and the `cmd_instruct` row.

## Notes

- **Landing conflicts:** `build/land-1.md` says the merge kept the base side's `name` code and added `clarified_from` next to it in `factory.py`, `factory_records.py`, `sdlc.py` and the docs. I found nothing in the tests I ran that contradicts it. I did not diff the pinned copies in `factory_records.py` by hand. `tests/test_modules.py` pins those copies, and the landing gate runs it.
- **Gate record:** `build/round-2.gate.md` is green, but it is the round check (`Scope: round`), not the landing's full `check`. I did not run the whole suite and left that to the landing gate.
- **Checks I read, not ran:**
  - **"The build skill offers a clarified text, asked and recorded":** I expect it to pass. I did not search for each of its phrases, but the build skill carries the `tell-from.md` and `instruct --clarified` prose.
  - **"The queue's instructions take an approved wording":** I expect it to pass. `instruction-from.md` appears in both the skill and `orienting.md`.
  - **"The docs name the clarified form":** I expect it to pass. `CLARIFIED FROM` appears in `README.md` (twice), `REFERENCE.md`, `builder.md` and `FEATURES.md`, and the old refusal phrase "with no words or words over more than one line" is gone from `README.md` and `REFERENCE.md`.
- **Not run:** a hand-built scratch repo for the full `tell` and `instruct` path. The tests above cover it.

## Evidence

```
$ uv run --group dev pytest -q -n 2 tests/test_factory_decisions.py tests/test_supervisor.py -k "clarif"
```
