VERDICT: PASS

## Notes

- **End to end, on a scratch host** (`/tmp/beh516/e2e.py`, left by an earlier session; I read it before running it). The deploy exits 77 and `land_deploy_handover = [77]`:
  - `close 001` exited 0 with `deploy.state` `waiting`. It took `person_command` from the stdout JSON line even with an error line on stderr, and `deploy` was not in `done`.
  - `close 002` was refused with the waiting line. It was also refused for being behind main, which is expected here.
  - `status` listed the deploy under Needs you, with its kept lines.
  - The board's `/state.json` carried the waiting deploy, with `person_command` and the same wording.
  - `deployed 001` removed the entry, and Needs you then read nothing.
  - The deploy ran once, and the person's command never ran.
  - A second `close 001` exited 1, `'001' matches no worktree(s)`, because the first close had already removed the worktree. It did not run the deploy again.
- **Card and drawer wording, and the patch round's `P<k>` row, `→ now:` line and builds line:** I ran no real patch round and did not view the page in a browser. These rest on the named board tests, among the 184 that passed. I did not list why the other 19 were skipped; `build/land-2.md` says they are `PRECEDENCE` pairs whose two states set different stages.
- **`config` and `drift`:** `config` shows `"land_deploy_handover": []` when the key is unset. `drift` reports nothing breaking, to refresh or to report.
- **The rebase conflict in `tests/test_board.py`:** the resolution kept main's deletion of the test R13 names. `build/land-2.md` says `test_a_patching_card_says_patching_now` covers the `P` labels under node, so I don't count this as a failure.
- **Gate:** `build/` holds `round-1.gate.md` and `patch-1.gate.md`, and I saw no gate record for this landing round. I did not rerun a gate or the whole suite.
- **`checks.md`, read and not run:**
  - **The docs name the handover:** I expect exit 0. All four files name `land_deploy_handover`, and each required phrase is there once whitespace is collapsed.
  - **The supervisor reads a handover as the person's:** I expect exit 0. In `orienting.md`, pick 1 has "a deploy that stopped" and not "waiting on the person", and pick 2 has "a deploy waiting on the person".

## Evidence

```
$ uv run --group dev python /tmp/beh516/e2e.py "$PWD"
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_deploy.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_status.py tests/test_config_resolution.py tests/test_modules.py -k "deploy or patch or waiting or handover or handed or precedence or run_records or defines or nothing_gets"
$ uv run --quiet --script scripts/sdlc.py drift; uv run --quiet --script scripts/sdlc.py config | grep -n land_deploy
$ grep -c land_deploy_handover docs/REFERENCE.md AGENTS.md plugins/factory/README.md skills/close/SKILL.md; for p in 'land_deploy_handover = [77]' '- `waiting`: it exited with a code' '`deploy · waiting on you`'; do tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF -- "$p"; done; tr -s '[:space:]' ' ' < AGENTS.md | grep -cF '`waiting` on an exit'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF '`waiting` on you'; tr -s '[:space:]' ' ' < skills/close/SKILL.md | grep -cF '`deploy.state` `waiting`'; grep -n "a deploy that stopped\|a deploy waiting on the person\|waiting on the person\|^[12]\. \|^\*\*To finish" plugins/factory/prompts/orienting.md
```
