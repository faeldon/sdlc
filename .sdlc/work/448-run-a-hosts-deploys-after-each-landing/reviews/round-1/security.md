VERDICT: PASS

- FINDING: The intent says "No deploy runs without the landing's yes naming it", and that holds for one change but not across a batch. Close reads `land_deploy` from the base branch as it was just before *that change's* merge (`_close_preview()`, `_config_at(main, start)`). The landing's question and `deploy` signal, and autopilot's preview, read it once from the base branch at `land-check` or `--begin` (`base_deploy()`). So if an earlier change in a train edits or adds `[commands] land_deploy`, a later change's close runs a command no question named. If the base branch had no deploy at `land-check`, the batch can even approve itself as `by=auto`. Under autopilot the change that sets it is model-written and unseen, and the command it sets reaches outside the repo. This is the same trust model `close_cleanup` + `close_cleanup_runs` already has (filed as PREEXISTING below), so it isn't a new kind of exposure. But a deploy is where it matters most, and the person should know that their yes doesn't bound it.
- PREEXISTING: scripts/closing.py:1330: `close_cleanup`/`close_cleanup_runs`, read per change from the base branch before that change's merge, can be set by an earlier change in the same train or autopilot run, and the later close then runs it with no question naming the new command. Any key a later close runs from the landed config has the same gap.

## Notes

**Trust boundaries reviewed (STRIDE):**
- **Config → shell:** `land_deploy` comes from the base branch's config, the host's trusted input. The only substitution is `{id}`, which is the change number taken from the branch name.
- **Deploy output → record, status, board, model context:** the `SDLC-OWED:` command and the failure line come from the host's own command.
- **Builder report → ledger:** `- PERSON: [before build]` is model output that becomes a blocking ledger line.
- **The person's `deployed`:** removes a record entry and runs nothing.

**Medium**
- scripts/closing.py:1567 (`_step_deploy`) and scripts/sdlc.py `deploy_line()`:
  - **The problem:** `pending` means both "the close stopped before the deploy" and "the close died while the deploy was running". A close killed mid-deploy leaves `pending` (Ctrl-C, killing the background `train --run` task as the land skill tells the person to, or a machine sleep). `status`, the board and the next close's refusal then say "its close stopped before its deploy ran; rerun /sdlc:close NNN, or run <command> by hand". That invites a second run of a deploy that may have partly run. The rerun advice also can't work, because the worktree and branch are gone by then and `_close_target()` finds no change.
  - **Narrow race:** two concurrent closes of the same change could both read `pending`. Removing the worktree and deleting the branch make that unlikely.
  - **Fix:** under `_main_lock()`, rewrite the entry as `running` (with the time) just before `_run_deploy()`, and run only from `pending`. Word a `running` entry as "its deploy started and its end wasn't recorded: check what it did before running it again".
- plugins/factory/scripts/landing.py:1248 / autopilot.py `preview()` (the FINDING above):
  - **Fix:** in `land-check`, compare each change's `[commands] land_deploy` at its tip with the base branch's. When they differ, add a `deploy` signal naming the new command and put it in the question's clause. In autopilot's `hold_causes()`, hold a change that changes `land_deploy`.

**Low**
- scripts/closing.py:1033 `_deploy_plan()`:
  - **The problem:** when the base branch's config from before the merge can't be read (`at is None`), the command comes from `fallback`. That is the merged config, which is the change's own. The command isn't run, but it is written as `pending` and shown as owed for the person to type. A change could therefore put a command in front of the person to run, and block every later close until `deployed`.
  - **Fix:** with `at is None`, record and say that the deploy couldn't be read, with no command filled from the change's config. This mirrors how the cleanup's existing fallback is shown but not run.
- **Info:** a failed deploy's last stderr line is kept in `sdlc-deploy.json` (git common dir) and shown by `status`, the board (127.0.0.1 only) and close's and the train's JSON, which reach the model. A deploy tool that prints a credential in its error would surface it there. It is not committed: autopilot's summary sits under `.sdlc/reports/`, which ignores itself. A gate's or cleanup's output has the same exposure today.

**Done well:**
- **The change can't turn on its own deploy:** close reads the base branch's config from before the merge. `base_deploy()` reads with `git show <base>:` (`_base_command()`), never the worktree's copy, so deleting the key in the change can't drop the signal.
- **No self-approval:** every change in a batch that deploys gets the `deploy` signal, so the batch never passes itself.
- **Owed rather than run when in doubt:** after a refused push, with no `pending` entry written, or with the config unreadable, the deploy isn't run and is reported owed.
- **The record is gated:** the `pending` entry is written under `_main_lock()` with the `Close` commit, the deploy runs outside the lock, and the merge checks R9 again under the lock.
- **Never retried:** the deploy runs after the worktree and branch are gone, so a rerun of close can't reach it again.
- **Process hygiene:** `subprocess` has `stdin=DEVNULL`, a timeout, `host_env()` and utf-8 with `errors="replace"`, and there is no `shell=True`. The record is written atomically via a tmp file and `os.replace`.
- **`deployed`** is in neither `READ_ONLY`/`ALLOW_RULES` nor any skill's `allowed-tools`.
- **Board:** the card is built through `h()` with text children, never HTML from a string.
- **Autopilot:** it refuses `Before the slow gate:` lines (`AUTOPILOT_PERSON`). R18 settles a step only on `decided_by == "person"`, and a builder that edits `decisions.md` is already stopped by `session_edits()`.
- **Skills:** the `SDLC-OWED:` command is only shown to the person, and no skill tells the model to run it.

**What I checked and ran:**
- Read `intent.md`, `spec.md`, `decisions.md`, `build/round-1.gate.md` (`./check.sh`, exit 0, PASS) and the full diff of `closing.py`, `sdlc.py`, `landing.py`, `factory.py`, `autopilot.py`, `board.py`/`board.html` and the four skills.
- Read `_close_target()`, `_close_preview()`, `_run_close_steps()`, `factory._sdlc()` (`SDLC_TIMEOUT` 3600 > `DEPLOY_TIMEOUT` 1800), `_base_command()`, `_run_end()`, `_run_retried()`/`_met_lock()`, and the land skill's background launch of `train --run`.
- Confirmed `.sdlc/reports/` ignores itself.
- Ran `uv run --group dev pytest tests/test_deploy.py -q -p no:cacheprovider` in the foreground with `SDLC_CPUS=1`: 24 passed, exit 0.
