VERDICT: PASS

This is a Tier 1 change, so there is no `spec.md` and no `checks.md`. I judged it against the Outcome and Approach in `intent.md`.

## Notes

- **Gate:** `build/round-1.gate.md` records `GATE: PASS` for `./check.sh` (exit 0). I did not run the gate again.
- **End-to-end path:** the change's evidence tests ran green. The fixture `tests/fixtures/stream-hook-refusal.jsonl` exists and is the captured real hook refusal the intent asked for. The 8 selected tests cover the doubled-backslash citation, the hook-refused call under `! ` and when cited plainly, the agents' prompts, and the mend markers.
- **Agent briefs:** `builder.md`, `reviewer-behaviour.md` and `resolver.md` each now say to put the `$ ` lines in a fenced block, with each command as typed. That matches the intent's third outcome bullet.
- **checks.md:** none exists for this change, so there is nothing to read.
- **Not read:** I did not read `evidence.py` itself or the test bodies. My PASS rests on the green gate, the 8 selected tests and the agent briefs.
- **Shell refusals:** my first two reads of the change folder were refused with exit 75 ("the machine's slots stayed short for 301.3s"). They never ran, so I read the files with the Read tool instead.

## Evidence

```
$ ls tests/fixtures/stream-hook-refusal.jsonl && uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "hook or doubled or prompts_ask or mend_markers"
$ grep -n -i "fenced" plugins/factory/agents/builder.md plugins/factory/agents/reviewer-behaviour.md plugins/factory/agents/resolver.md
```
