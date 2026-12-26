VERDICT: PASS

No Critical or High finding. Below are one decision for you to make, the Medium and Low findings, and what I checked.

- DECISION: [default: policy] Should the spike skill keep its unscoped `Write` grant? I'm assuming it gets narrowed to the findings folder.
  - OPTION: narrow it to the spike's own state folder (an `Edit(...)`/`Write(...)` path rule on `.sdlc/reports/spikes/**`, in whatever form `tests/test_skills.py` accepts) — the session can no longer write a file anywhere in the repo without a prompt; the cost is that the files an experiment writes in the worktree go through your normal permission prompts
  - OPTION: keep plain `Write`, as `/sdlc-factory:build` has it — no prompts while experimenting; the risk is a prompt-injected session (one reading web pages, or a workflow agent's output) writing `.git/hooks/*` or a test file and then running it through `factory.py spike <id> --check`, which is granted with no prompt. That pair is code execution without a single Bash prompt
  - WHY: the spike is the one skill built for open-ended research, which reads untrusted content during a turn where `Write` is granted. Only Step 3's findings file needs a grant with no prompt, and the build skill's pair has a narrower job.

## Notes

**Trust boundaries looked at:**
- **The seed id from argv:** checked by `ENTRY_ID_RE`, which is anchored, before any path is built (`cmd_spike`, `_spike_refusals`). No path traversal into `spike_folder()` or `shutil.rmtree` in `remove_spike_folders()`: its ids come from `entry.md` through the anchored `ENTRY_RE`.
- **The model's findings:** text that becomes evidence for the spec-writer, so a possible prompt-injection carrier. Three controls hold: the WAIT shows the exact section, `shown`'s sha256 ties the end to the exact bytes shown, and `##` lines outside a fence are refused so findings can't break out of their section. The prompt-level WAIT is the plugin's usual boundary; `spike *` being granted means a model could run `--question` then `--end` on its own. That is the same as every other skill here.
- **The command `--check` runs:** read from the base branch's committed config (`_base_check(main, base)`), never from the worktree the session edits. It runs through `_run_check()` with `child_env()` and no shell beyond `_sh()`, so the spike can't change which command runs.
- **Destructive git:** `worktree remove --force` acts only on the path git lists for `sdlc-spike/<id>` (`_spike_listed`). The branch goes with `-d`, never `-D`, so a commit on it isn't lost (R11). Nothing is pushed or committed, and the register is never edited.
- **Agent sessions and autopilot:** a spike is refused in both (`AGENT_SESSION_ENV`, `autopilot_running()`) on `--begin`, and on every other mode once a mode is given.

**Medium:** `plugins/factory/scripts/factory.py` `_spike_row()` writes `why = f"sdlc.py branch-figures failed: {text[-200:]}"`, the raw tail of `sdlc.py`'s stdout and stderr. A traceback or `sdlc_path()`'s reason there carries absolute paths, home directory and user name included. `open-seed` copies the row into `runs/spike.jsonl`, which is committed on the change's branch (`runs/` files are tracked, as 583's are), stays in history after close, and in this public repo reaches GitHub. That breaks R12 ("no path") and AGENTS.md's rule against workspace paths. `tests/test_factory_spike.py:561` leaves `why` out of its no-path check, so nothing catches it. Fix: write fixed words with the exit code (`"sdlc.py branch-figures failed (exit N)"`) and send the full text to stderr only.

**Low:**
- `_spike_end` and `_spike_drop_branch` take `state["branch"]`, and `_spike_begin`'s resume takes `state["worktree"]`, from `state.json`. The session can write that file with its `Write` grant. Rebuilding both from `SPIKE_BRANCH`/`SPIKE_TREE` and the seed id costs nothing and stops a tampered state from pointing `git branch -d`/`worktree add` at another branch or path. Harm is limited today: `-d` only deletes merged branches, and git refuses a branch that is checked out.
- `--begin` doesn't lock: two concurrent `--begin` calls on one id race on `state.json`. Same user, and git refuses the second `worktree add -b`, so nothing is lost.

- NIT: plugins/factory/scripts/factory.py:14347: rebuild the branch and worktree from the seed id rather than reading them back from `state.json` {robustness S med}
- NIT: tests/test_factory_spike.py:561: the no-path check leaves out `why`, the one free-text field in the row {tests S med}

**Done well:**
- The `shown` hash ties the yes to exact bytes.
- Every end step can be safely rerun, with the answer recorded before any write.
- Appends are prefix-only.
- Spike names start with a letter, so `DIR_RE` and numbering never take a spike for a change.
- The figures are numbers only, through the pure `metrics.branch_figures()`.

**What I checked:** I read the intent, the spec, the gate record (PASS, round scope), the new skill, and the diffs of `factory.py`, `metrics.py`, `run_records.py`, `sdlc.py`, `closing.py` and `retro.py`. I also read the helpers they lean on (`_sdlc`, `_run_check`, `_reports`, `filed_notes`, `_group_of`, `ENTRY_RE`/`ENTRY_ID_RE`), checked that `runs/` files are committed in history, and compared other skills' `Write`/`Edit` grants. I ran no tests and not the gate.
