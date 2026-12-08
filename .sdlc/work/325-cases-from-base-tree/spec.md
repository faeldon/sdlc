---
id: 325
slug: cases-from-base-tree
kind: spec
created: 2026-12-08
updated: 2026-12-08
---

# 325 — A host's cases scope and runner run from the base branch's own tree · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-08-24, 2026-12-08-27, 2026-12-08-28, 2026-12-08-29, 2026-12-08-30

Each check below is a pytest test that `./check.sh` runs. The file is `tests/test_host_cases.py` unless another is named. The fake runner (`FAKE`) gains two abilities: importing a module that sits next to it, and logging the placeholders it was given. "Fails today" means the code on the base branch as it stands would let the test fail.

R1. A host's `scope` runs with its working directory set to a fresh checkout of the base branch's tip (the base tree). The tip is the commit `_host_cases()` read the `[cases]` config from. A new placeholder, `{checkout}`, is filled with the change's checkout as a POSIX path, quoted for `sh`. `{base}` is still the merge base. `test_the_scope_runs_from_the_base_tree` asserts three things: the logged `cwd` is neither the change's worktree nor the main checkout; the `argv` holds the merge base and `h.tree.as_posix()`; and a file only the change adds is absent from the logged `cwd`. Fails today: `cwd` is the change's checkout.

R2. Code that a host's command reaches indirectly is the base branch's, never the change's. The base branch's `tools/cases` imports `tools/casemap.py`. The change edits `casemap.py` so that `scope` would print an empty `cases` and `run` would print a passing note. Two tests check the result:
- `test_a_change_editing_a_module_its_scope_imports_gets_the_base_answer` asserts that `_cases_report()` returns the base branch's scope, not `unread` and not empty.
- `test_a_change_editing_a_module_its_run_imports_gets_the_base_verdict` asserts that `cmd_run_cases()` reports the base runner's note, never the change's pass.

Both fail today.

R3. (2026-12-08-30) A symlink or a `cd` can't reach the change's copy:
- The base branch's `tools/cases` is a symlink to `tools/real`, and the change points it at a script that prints an empty scope.
- The base branch's command is `cd tools && <python> cases scope {base} {checkout}`, and the change edits `tools/cases`.

`test_a_changed_symlink_or_a_cd_still_runs_the_base_script` is parametrized over both and asserts the base branch's scope each time. It is skipped where symlinks can't be made. Fails today for both.

R4. A `[cases]` command whose text holds no `{checkout}` runs nothing:
- A `scope` without it is `unread` with the fixed reason `the base branch's [cases] scope names no {checkout}`.
- A `run` without it is skipped with `the base branch's [cases] run names no {checkout}`, and no report folder is made.

`test_a_command_without_checkout_runs_nothing` asserts both reasons, that `h.calls() == []` for the scope, and that `.sdlc/reports` doesn't exist after the run. `test_ship_refuses_a_host_change_whose_note_says_nothing_of_its_cases` gains an `{checkout}`-less case, asserting that ship still refuses without a `Skill evals:` note.

R5. The base tree is made only when a host's `scope` or `run` is about to start. It is not made:
- when there is no `[cases]`;
- when there is no change (`cases` with no id, status's nudge, `_release_cases()`);
- in this plugin's own repo with `evals/`;
- when R4 refuses.

It lives under `tempfile.gettempdir()`, outside every worktree, the main checkout and the git common dir. It is removed after the command returns, whatever the outcome: success, non-zero exit, unreadable output, timeout, or `OSError`. The output of `git worktree list --porcelain`, and of `git status --porcelain` in the main checkout and in the change's checkout, is the same before and after, even when the scope writes a file into its working directory.

`test_the_base_tree_is_made_only_to_run_and_removed_after` spies on `_base_tree()` and checks each case above. It is parametrized over the outcomes and over a scope that writes into its working directory.

R6. Two runs never share a base tree. `test_two_scopes_get_two_trees` makes two `_cases_report()` calls and asserts they log two different `cwd`s, and that neither exists afterwards.

R7. The base tree is the base branch's tip, not the merge base. A host's base branch adds `tools/cases` after the change was cut, and its config names it. `test_a_scope_added_on_the_base_branch_after_the_cut_still_runs` asserts the scope is read, not `unread`. It fails if the tree is built from the merge base.

R8. (2026-12-08-24) A `scope` runs in its own process group: `start_new_session` on POSIX, `CREATE_NEW_PROCESS_GROUP` on Windows. When it times out, the whole group is killed, not only `sh`, and the wait after the kill is bounded by `CASE_KILL_GRACE`. Two tests check this:
- `test_a_timed_out_scope_takes_its_children_with_it` (POSIX). The fake starts a grandchild that sleeps 30 s while holding stdout, with `CASE_SCOPE_TIMEOUT` set to 0.5. The test asserts that the report is `unread` with `timed out`, that the call returns in under 10 s, and that the grandchild's pid is gone within 5 s. Fails today: the grandchild outlives the scope.
- `test_a_timed_out_scope_on_windows_kills_the_tree`, marked `portable`. It fakes `os.name == "nt"`, `_sh()` and a `Popen` whose `communicate` times out every time. It asserts that `taskkill /T /F /PID <pid>` runs and that the second `communicate` is given `CASE_KILL_GRACE`.

`tests/test_windows.py` keeps passing, with no top-level `signal`, `fcntl` or `msvcrt` import added.

R9. (2026-12-08-29) Every reason taken from a host command's output is cut to 200 characters and JSON-quoted. This includes `run`'s two skip reasons, "printed no Skill evals note (exit N)" and "exited N". One helper, `_their_words()`, does it for both `_host_scope()` and `_run_host_cases()`. The `ROWS` table in `test_a_host_runs_exit_and_note_are_read_as_the_table_says` expects `(exit 0): "all good"` and `exited 3: "Skill evals: ran, 2 of 2"`. It gains a row whose last line is 300 characters, expecting its first 200 characters, quoted. An empty output still reads `nothing`, unquoted.

R10. (2026-12-08-27, 2026-12-08-30) `_scope_runner_edited()` is removed, and nothing calls it. The base tree leaves it nothing to guard, and its out-of-date docstring goes with it. `test_the_runner_edit_guard_is_gone` asserts `not hasattr(sdlc, "_scope_runner_edited")`, and asserts that `_run_host_cases.__doc__` names the R4 skip. Two 313 tests used to expect `unread` and a skip when the change edits a script its command names: `test_a_change_editing_the_script_its_scope_runs_is_unread` and `test_a_change_editing_the_script_its_run_calls_is_a_skip`. Both are renamed and now assert the base branch's scope and note, and that the change's copy never ran (the fake logs a distinct `kind`).

R11. (2026-12-08-28) `docs/REFERENCE.md` changes in four places:
- The `[cases]` example lines name `{checkout}`.
- The placeholder list describes `{checkout}`. It also says that both commands run from a fresh checkout of the base branch's tracked files at its tip, with nothing installed.
- The `scope` and `run` bullets say that the code they run, and everything it imports or reads, is the base branch's. They say that a command naming no `{checkout}` is unread or skipped, and that only a path the host builds on `{checkout}` runs the change's own code.
- The `[review] sensitive` advice and the "edits a file the command names" sentences are gone.

`test_the_docs_name_a_hosts_cases` asserts that `{checkout}` appears in the example table and in the *Your own skills' cases* section, and that the section no longer contains `[review] sensitive` or `edits a file the`.

R12. `AGENTS.md`'s paragraph on the skills' cases no longer says a host's `scope` runs "from the change's checkout" or is "code the change can edit". It names the base branch's tree instead. `test_the_docs_name_a_hosts_cases` asserts both old phrases are absent from that paragraph and that `base branch` is in it. `skills/ship/cases.md` calls a host's run "the base branch's own runner", and the same test asserts that phrase.

R13. Nothing changes in this plugin's own repo. `test_the_plugins_own_repo_keeps_its_suite` keeps passing as it is, with one added assertion that the `_base_tree()` spy was never called.

## Design

**Where the code comes from.** `_host_cases(home, trunk)` first resolves the base branch to a commit with `_git(home, "rev-parse", "--verify", "-q", f"{trunk}^{{commit}}")`. It reads the config with `_config_at(home, sha)` from that commit, and returns `{"scope", "run", "commit": sha}`. The config and the code therefore come from one commit, even if the base branch moves between the two reads. `has_cases()` is unchanged; it ignores `commit`.

**The base tree.** A new context manager, `_base_tree(home, commit)`, in `sdlc.py`:
1. It makes a folder with `tempfile.mkdtemp(prefix="sdlc-cases-")`.
2. It runs `git read-tree <commit>` with `GIT_INDEX_FILE=<tmp>/index`.
3. It runs `git checkout-index -a --prefix=<tmp>/tree/` with the same index file and `GIT_LFS_SKIP_SMUDGE=1`, so the checkout stays offline. Both git calls go through a new `_git_env()` helper, because `_git()` takes no `env`; the helper uses `encoding="utf-8"`.
4. It yields `<tmp>/tree`.
5. In `finally`, it removes `<tmp>`, making each path writable first as `_remove_workspace()` does. A tree that won't remove is left under its `sdlc-cases-*` name, and never changes the result.

Nothing is written into a checkout, an index, `.git/worktrees/` or the common dir. No `git worktree add` runs, so `worktrees()`, `_change_trees()`, close and the board never see the tree. Each call has its own tree, so parallel `preflight`s (a train's `land-check`s) need no lock. If `read-tree` or `checkout-index` fails, the scope is `unread` with `couldn't check out the base branch at <short sha>`, and the run is a skip with the same reason.

**The scope.** In `_cases_report()`:
- If `host["scope"]` has no `{checkout}`, the result is R4's `unread`, and no tree is made.
- Otherwise it runs `with _base_tree(home, host["commit"]) as tree: _host_scope(tree, checkout, base, host["scope"])`.

`_host_scope()` fills `base` and `checkout` and runs with `cwd=tree`. The call to `_scope_runner_edited()` goes.

**The bounded run (R8).** `_host_scope()` replaces `subprocess.run(timeout=…)` with a `Popen`:
- started through `_sh()`, with `stdin=DEVNULL`, captured output, `encoding="utf-8"` and `errors="replace"`;
- in its own group: `start_new_session=True` on POSIX, `creationflags=subprocess.CREATE_NEW_PROCESS_GROUP` on Windows;
- read with `communicate(timeout=CASE_SCOPE_TIMEOUT)`.

On `TimeoutExpired`, a new `_kill_group(proc)` kills the group:
- On POSIX it calls `os.killpg(proc.pid, signal.SIGKILL)`, importing `signal` inside the branch.
- On Windows it runs `taskkill /T /F /PID`.

It then calls `communicate(timeout=CASE_KILL_GRACE)`, set to 2 s. If that times out too, it closes the pipes and stops waiting. The result is `unread("timed out after …s")`.

`factory.py` keeps its own `_stop()`, because it never imports `sdlc.py`. The two aren't pinned, because they differ on purpose: a scope that overran has nothing to save, so it gets no SIGTERM grace period.

**The run.** In `_run_host_cases()`:
- If `host["run"]` has no `{checkout}`, it skips with R4's reason before `_case_run_dir()`.
- Otherwise it makes the report folder and writes `scope.json` as now. Then, inside `with _base_tree(...)`, it runs `run` with `cwd=tree`, filled with `base`, `checkout` and `out`.

`run` gets no timeout and no process group: it is paid, it runs behind the person's prompt, and it owns its time. The call to `_scope_runner_edited()` goes.

**Quoting (R9).** `_their_words(line)` returns `json.dumps(line.strip()[:200], ensure_ascii=False)`. It is used for `_host_scope()`'s non-zero exit and for both of `_run_host_cases()`'s skip reasons. An empty last line stays `nothing`.

**Docs.**
- `docs/REFERENCE.md`:
  - The example becomes `scope = "./cases scope {base} {checkout}"` and `run = "./cases run {base} {checkout} {out}"`.
  - The placeholder list adds `{checkout}`, the change's checkout as an absolute path. It says both commands run from a fresh checkout of the base branch's tracked files at its tip, with nothing installed. A runner uses only tools on `PATH` and reaches the change through `{checkout}`, for example `git -C {checkout} diff --name-only {base}`.
  - The two bullets are rewritten as R11 says.
- `AGENTS.md`'s sentence becomes: "A host's `scope`, offline and free by its contract, runs from a fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the change's checkout given to it as `{checkout}`: the one host command a `READ_ONLY` command runs, with no prompt."
- `skills/ship/cases.md` changes "the host's own runner" to "the base branch's own runner".

**Edge cases.**
- With no merge base, the scope is `unread` as today, and no tree is made.
- If the base tip has no `[cases]`, there is no suite.
- A runner that needs installed dependencies fails in the bare tree, and reads `unread` with its own quoted words. That is loud, never an empty scope.
- In this plugin's own repo, `evals/` is taken first, so none of this runs.

## Contracts touched

- **Nothing public names the agent.** This change writes no commit message, trailer or issue text of its own, so it doesn't come near the rule.
- **Mechanism vs. judgment, and vs. policy.** All the new logic (the tree, the group kill, the quoting) is in `sdlc.py`. No skill gains a bash block or a rule. The plugin still knows nothing about what a host's runner does; it decides only where the runner runs and what it is given.
- **The base branch: `git.base`.** The tree is built from the commit resolved from `trunk`, and no git call names a branch literally. `test_no_git_call_names_main_itself` keeps passing.
- **`.sdlc/work/` and worktrees.** No worktree is added, so worktrees under `.claude/worktrees/` still belong to changes alone. `change_dirs()`, `worktrees()` and `_change_trees()` are untouched, and R5 asserts that `git worktree list` doesn't change.
- **Writes before a WAIT, and the three state writes with no WAIT.** `preflight` makes a folder in the system temp dir and removes it. It writes nothing in the repo, a checkout, an index, the git common dir, a change's folder or the register, so it adds neither a ninth write before a WAIT nor a fourth state write. The temp dir is already where the eval's `e-*` workspaces live (`_workspace_of()`). If you read a removed temp folder as a write that `READ_ONLY` forbids, that is a policy decision, and it is left as a question below.
- **The skills' cases (`AGENTS.md`).** **This edits the policy doc's map.** The sentence saying the scope is "code the change can edit, with no prompt" becomes false on purpose, and R12 rewrites it. That narrows what an unprompted `READ_ONLY` command runs. Nothing else in `AGENTS.md` changes. `run-cases` stays out of `ALLOW_RULES`, every skill's `allowed-tools`, `check.sh` and CI.
- **The host-facing contract (`docs/REFERENCE.md`, `[cases]`).** **This is a breaking change for a host that sets `[cases]`.** Its commands must now name `{checkout}`, and must work from a working directory that isn't the change's. Until the host edits its base branch's config, its scope reads `unread` and its run is a skip, each saying why. It is never an empty scope, which would turn the cases off with no word. No key is renamed or dropped, so `RETIRED_KEYS` and setup's `breaking` stay as they are. The release note says what a host must change.
- **Ship.** `preflight` is still the one read ship makes, and the shape of its `cases` part is unchanged: `scope`, `cases`, `cap_usd`, `unread`. Ship still never runs `run`, and its question and `findings.md` note rules are untouched.
- **The factory.** `land-check` reaches the scope only through `sdlc.py preflight`, as now. `factory.py` doesn't import `sdlc.py`, and nothing in `plugins/factory/` changes. `landing._cases_part()` reads the same fields.
- **The scripts run on Windows.** `signal` and `os.killpg` are reached only inside the POSIX branch. Every text-mode subprocess call names `encoding="utf-8"`, with `errors="replace"` for the host's commands. `{checkout}` is `as_posix()`. No call uses `shell=True`; `_sh()` builds the argv. The tree's removal makes read-only files writable first. The Windows branch is tested by R8's `portable` test.
- **Script dependencies.** Only the standard library is used (`tempfile`, `signal`, `subprocess`), so the PEP 723 block and the `dev` group are unchanged.
- **Nothing about a project or a workspace.** The test data stays neutral (`tools/cases`, `casemap.py`, `reopen-drafts`), and no path names the author's machine.
- **Doc claims a change makes false (`REVIEW.md`).** Every doc that names the scope's checkout or `_scope_runner_edited()` is in scope: `docs/REFERENCE.md`, `AGENTS.md` and `skills/ship/cases.md`. The factory README's line about `land-check` stays true and is left as it is.

## Alternatives rejected

- **A detached `git worktree add` in the git common dir, kept and moved for each run (the intent's suggestion).** It writes `.git/worktrees/` entries, and it shows in `git worktree list`, which `worktrees()`, `_change_trees()`, close and the board read. It needs a lock for parallel `preflight`s. A reused tree also keeps whatever an earlier `run` wrote into it: the change's skills run there under `--trust-plugin`.
- **`git archive` into `tarfile`.** It leaves out files marked `export-ignore`, and it needs tarfile's `filter=`, which not every Python 3.11 has.
- **Keeping `{checkout}` optional and falling back to the change's checkout.** That keeps the hole open for every host that doesn't opt in.
- **Running from the change's checkout and passing the base tree as `{tree}`.** Relative paths, `cd`, `python -m` and `make` would still resolve in the change's tree.
- **Building the tree from the merge base.** The config is read from the tip, so a script the tip names may not exist at the merge base (R7). The tip is equally out of the change's reach.
- **Keeping `_scope_runner_edited()` for paths built on `{checkout}`.** A host that writes `{checkout}/tools/cases` has chosen to run the change's code, and REFERENCE says so. Guessing at a shell string's words is the brittleness that 2026-12-08-30 filed.
- **A timeout and a process group for `run`.** The intent doesn't ask for them, and `run` is paid and runs behind the person's prompt.

## Verification

- `uv run --group dev pytest tests/test_host_cases.py -q`: every test passes, R1–R13's included. On macOS or Linux, R8's POSIX test takes about 1 s, not 30.
- `uv run --group dev pytest tests/test_windows.py tests/test_skills.py tests/test_nothing_local.py -q -n auto`: passes.
- `uv run --group dev pytest -q -m portable`: passes, including R8's Windows test. CI's Windows job runs this set.
- `./check.sh`: ruff check, ruff format check, the full suite and `claude plugin validate --strict` all pass.
- **The person's, never a requirement's:** in a scratch host whose `[cases]` runner calls `claude plugin eval` on `{checkout}`, run `sdlc.py run-cases <NNN>` once. That is a paid call, which the process doc keeps for a person. A healthy result is a `Skill evals: ran, …` note whose cases match the skills the change touched, so the runner evaluated the change's skills, not the base branch's.

**Boundaries.**
- **Always:** a host's `[cases]` code runs from the base branch's tip, and the tree is removed after each run.
- **Ask first:** any new write into the repo or the git common dir.
- **Never:** run a host command from the change's checkout, add a worktree, touch the register, change this repo's `evals/` path, or add anything to `ALLOW_RULES`.

