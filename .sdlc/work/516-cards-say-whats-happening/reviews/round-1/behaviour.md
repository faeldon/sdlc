Skips are intentional parametrized pairs that share no stage, not node being absent, so I'm done checking.

VERDICT: PASS

## Notes

- I found no spec path beyond what the tests exercise. The closest end-to-end path is the deploy and board test set below. It passed in full, with 157 passed and 19 skipped. The skips are `PRECEDENCE`/`BOTH` pairs that set different stages. They are not missing `node`: `node` is installed, and the node-run board tests passed.
- The gate record `build/round-1.gate.md` is green. It was scoped to the round, and I did not rerun it.
- `checks.md`, read and not run:
  - **The docs name the handover (R17): I expect it to pass.** `land_deploy_handover` appears in `REFERENCE.md` (3 times), `AGENTS.md`, the factory `README.md` and `skills/close/SKILL.md`. I grepped each required phrase. All are present, though some are split across lines. The check collapses whitespace first, so line breaks don't matter.
    - `land_deploy_handover = [77]`
    - `- \`waiting\`: it exited with a code`
    - `deploy · waiting on you`
    - `\`waiting\` on an exit`
    - `\`waiting\` on you`
    - `\`deploy.state\` \`waiting\``
  - **The supervisor reads a handover as the person's (R18): I expect it to pass.** In `orienting.md`, pick 1 holds "a deploy that stopped". Pick 2 holds "a deploy waiting on the person". Pick 1 does not contain "waiting on the person".
- I did not run the whole suite, which is the gate's job.

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_deploy.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_status.py -k "deploy or patch or waiting or round or precedence"
$ uv run --group dev pytest -q -rs tests/test_board.py -k "patch or deploy or labelled"
```
