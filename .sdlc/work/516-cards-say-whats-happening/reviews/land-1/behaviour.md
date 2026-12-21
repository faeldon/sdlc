VERDICT: PASS

## Notes

- **The real close with a handover (scratch host, `sh deploy.sh` exiting 77 with `[77]`):** it did what the spec says.
  - `close 001` exited 0 with `deploy.state` `waiting`, `person_command` taken from the stdout JSON line even with an error line on stderr, and no `deploy` entry in `done`.
  - `close 002` was refused with the waiting line. It was also refused for being behind main, which is expected.
  - `status` listed the deploy under Needs you, with its kept lines.
  - The board's `/state.json` carried the waiting deploy with `person_command` and the same wording.
  - `deployed 001` removed the entry, and Needs you then read nothing.
  - The deploy ran once, and the person's command never ran.
- **Card and drawer wording, and the patch round's `P<k>` row, `→ now:` line and builds line:** I ran no real patch round and did not view the page in a browser. These rest on the named board tests, which are among the 181 passed. The 19 were skipped tests; I did not list their reasons in this round.
- **`config` and `drift`:** `config` shows `"land_deploy_handover": []` when unset. `drift` reports no `breaking` and nothing to refresh.
- **The rebase conflict (`tests/test_board.py`):** the resolution removed the test that 514 had deleted. R13 names that test, but `build/land-1.md` says `test_a_patching_card_says_patching_now` covers the `P` labels under node. I don't count this as a failure.
- **Gate:** `build/` holds `round-1.gate.md` (PASS, scoped to the round) and I saw no gate record for this landing round. I did not rerun any gate or the whole suite.
- **`checks.md`, read and not run:**
  - **The docs name the handover:** I expect exit 0. All four files name `land_deploy_handover`, and each required phrase is present once whitespace is collapsed.
  - **The supervisor reads a handover as the person's:** I expect exit 0. In `orienting.md`, pick 1 has "a deploy that stopped", pick 2 has "a deploy waiting on the person", and "waiting on the person" does not appear in pick 1's lines.

## Evidence

```
$ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_deploy.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_status.py tests/test_config_resolution.py tests/test_modules.py -k "deploy or patch or waiting or handover or handed or precedence or run_records or defines or nothing_gets"
$ uv run --group dev python /tmp/beh516/e2e.py "$PWD"
$ uv run --quiet --script scripts/sdlc.py drift; uv run --quiet --script scripts/sdlc.py config | grep -n land_deploy
$ grep -c land_deploy_handover docs/REFERENCE.md AGENTS.md plugins/factory/README.md skills/close/SKILL.md; for p in 'land_deploy_handover = [77]' '- `waiting`: it exited with a code' '`deploy · waiting on you`'; do tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -cF -- "$p"; done; tr -s '[:space:]' ' ' < AGENTS.md | grep -cF '`waiting` on an exit'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF '`waiting` on you'; tr -s '[:space:]' ' ' < skills/close/SKILL.md | grep -cF '`deploy.state` `waiting`'; grep -n "a deploy that stopped\|a deploy waiting on the person\|waiting on the person\|^[12]\. \|^\*\*To finish" plugins/factory/prompts/orienting.md
```
