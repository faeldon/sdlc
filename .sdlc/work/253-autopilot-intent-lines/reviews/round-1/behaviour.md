VERDICT: PASS

I found no failures. The gate record is green and the new autopilot-intent tests pass. I did not run `open_seed()` end to end, so what `opened_intent()` writes for a real seed was checked only through those tests.

## Notes
- `checks.md` doesn't exist for this Tier 1 change, so there are no acceptance checks to assess.
- The Outcome's lines are met in `opened_intent()`. It sets `serves:` and `origin:` by line, so `id:` is kept as written. It rewrites the first `# NNN` heading with the change's number. The tests I ran cover these.
- I did not read the `serves` fallback to `none`, nor how `origin: host` is taken from a seed's register entry. Neither is checked here, and the passing tests are my only evidence for them.
- The two open questions in the intent are not decided by the code. They are the person's call, and I raise no decision on them.

## Evidence
$ cat .sdlc/work/253-autopilot-intent-lines/build/round-1.gate.md
$ uv run --group dev pytest tests/test_autopilot.py -q -k "intent or serves or origin or heading"
