VERDICT: PASS

## Notes

This change moves no trust boundary: it shortens AGENTS.md's `## Architecture` and edits docstrings, with no code behaviour changed. I found no Critical, High or Medium findings.

**Where the risk would be.** AGENTS.md goes into every session and every factory agent, so dropping a safety rule could change what an agent does. STRIDE threats with no code control behind them would get worse if the map lost their rule. I checked each safety rule the diff cut from AGENTS.md. Every one is either enforced in code or still stated where its pointer leads:
- **Upstream bug filing.** `scripts/upstream.py`'s docstring covers `UPSTREAM_RECORD` (written behind the yes), the key-hashed send, and that "An upstream number is never one of the host's own issue records".
- **Review workspace.** `scripts/pull_review.py`'s docstring covers `REVIEW_DIR`: nothing the person works in moves, the tree is inert and no file in it is run.
- **Autopilot.** `plugins/factory/scripts/autopilot.py` holds the ranking file taken by its hash and removed, the `.gitignore` the reports folder gets, the `guards` unset policy, and `own_paths()` "whatever `guards` says". `TRAIN_RUN_ENV` is in `train.py`.
- **`land-check --asking`.** Code refuses it in an agent's session and under autopilot (`landing.asking_refusal()`).
- **Close.** `_open_deploys()`, `_agreed()`, `_unmerged()` and `_read_fixups()` are still in `closing.py` with their comments and docstrings. The new `_step_deploy()` docstring keeps `DEPLOY_LOCK`, `DEPLOY_RECORD` and the "never retried, nothing read into what it prints" rule.
- **Retro.** `cmd_hosts()` still says `--fetch` is its one write. `cmd_harness()` still says only `--probe` makes the paid call.
- **Register.** `REGISTER_SENDS` is in `register_github.py`'s docstring.
- **Board.** `repo_id` (a hash, never the path) and `train_run_held()` (read-only, never created) are in `board.py`'s docstring.
- **Factory reports.** The factory README still says the eval and review write only under `.sdlc/reports/`.

The boundaries a session leans on most are all still in the shortened map:
- the board serves `127.0.0.1` alone and is in neither `READ_ONLY` nor `ALLOW_RULES`
- the page builds every node with `textContent`
- `[review] sensitive` is read from the base branch so a change can't lighten its own review
- `close_cleanup` and `land_deploy` are read from config as it was before the merge
- no agent edits an approved spec, and `tell` and `instruct` are refused in an agent's session
- `--by autopilot` is refused outside the loop's children, said plainly to be a guard against accident and not a boundary

**New docstring claims checked against code:**
- `cmd_drop()` refuses a change whose `entries.md` holds an entry: true (`held_entries(...)`, "which a drop would never file").
- `_passes_report()` says no pass applies on a factory run: true (`DECISION_FILE` exists → "a factory run: its own reviewers ran").
- `machine_pool.py` says the slots are never the core's `sdlc.lock`. This only moves the line into the module's docstring; the rule is unchanged.

**Secrets and attribution.** The diff and the change folder hold no secret, token or home path. The gate record shows `<home>`, not a real path.

**Dependencies.** None added.

**What I checked and ran.** I read `intent.md`, the full diff (AGENTS.md, `factory.py`, `machine_pool.py`, `board.py`, `closing.py`, `retro.py`, `sdlc.py`) and the gate record: green on both attempts, scope round. I ran read-only `grep` and `sed` over `scripts/`, `plugins/factory/` and `docs/` to confirm each cut rule is still stated. I did not run the gate or any test.
