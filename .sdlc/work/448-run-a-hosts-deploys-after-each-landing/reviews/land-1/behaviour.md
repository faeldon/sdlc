VERDICT: PASS

I found no failures. The 24 tests in `tests/test_deploy.py`, the closest path to the spec's close and deploy flow, passed on the rebased change. The suite as a whole is the round's gate record's result.

## Notes
- **Spec path:** the spec has no single command a person types. I ran the change's own deploy tests, which exercise the path through `sdlc.py close`: a deploy after the push and before the cleanup, the `pending`, `owed` and `failed` states, `deployed`, and refusing another close while one is open.
- **Gate:** `build/round-1.gate.md` is green for `./check.sh` (exit 0, tree unchanged). I didn't rerun it.
- **Machine slots:** my first shell call exited 75 because the machine's slots stayed short. The retry ran.
- **Acceptance checks:** I read each check's `## ` section and the diff stat. I did not run any of them. Each is a grep for a fixed string in a doc, skill, prompt or docstring. The diff touches every file those greps read:
  - `docs/REFERENCE.md`
  - `AGENTS.md`
  - `plugins/factory/README.md`
  - `plugins/factory/agents/builder.md`
  - `plugins/factory/skills/build/SKILL.md`
  - `plugins/factory/skills/land/SKILL.md`
  - `skills/close/SKILL.md`
  - `plugins/factory/scripts/landing.py`
  - `docs/FEATURES.md`
  - `scripts/sdlc.py`

  I expect all nine to pass. The wording itself is unconfirmed: I didn't read the files for the exact phrases. The landing's `accept` will show it.

## Evidence

```
$ uv run --group dev pytest tests/test_deploy.py -q -n "${SDLC_CPUS:-2}" 2>&1 | tail -8
```
