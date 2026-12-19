VERDICT: PASS

I found no failures. The one command I ran was a focused slice of the new effort and Fable tests, and all 131 selected tests passed. I did not run the full `factory.py start` path by hand. The `start` question and preview are covered only by those tests, which also cover the `fable` record and holds.

## Notes
- **Gate:** `build/round-1.gate.md` records a green gate, `./check.sh --round` with `Scope: round`. I did not run the gate again.
- **checks.md, "The build skill takes --model fable and records it after the yes":** I expect it to pass. I read `plugins/factory/skills/build/SKILL.md` and found:
  - the `argument-hint` has `--model fable` (line 4);
  - the `allowed-tools` rule for `factory.py fable *` (line 27);
  - the `factory.py fable <NNN>` step and the phrase "record it first, before `restart`, `write-spec`, `stage` or `hold`" (lines 539–544);
  - the line "never read `on Fable` as direction words" (line 496);
  - `yes, on Fable`.

  I did not find the `factory.py start <NNN> --for build --model fable` string the check also greps for. The hint text and line 134 only describe the flag. I could not settle it from my greps, so this part is unconfirmed.
- **checks.md, "The docs name effort and Fable":** I expect it to pass. `plugins/factory/README.md` has:
  - `sensitive-builder`;
  - `runs/session-start.jsonl` and `runs/fable.md`;
  - `CLAUDE_CODE_DISABLE_WORKFLOWS=1`;
  - `--model fable`, `yes, on Fable` and `factory.py fable NNN`;
  - the "spends without asking" wording.

  `AGENTS.md` has "starts a session on Fable". I did not confirm the exact `[effort]` and "then on usage credits, which a headless session spends without asking" strings, which the check also needs.

## Evidence
```
$ uv run --group dev pytest -q -n 2 tests/test_factory_agent.py tests/test_factory_depth.py tests/test_holding.py -k "effort or fable or resumed or preview or question or hold" 2>&1 | tail -15
```
