---
id: 436
slug: setup-commits-what-it-wrote
kind: spec
created: 2026-12-18
updated: 2026-12-18
---

# 436 — Setup commits what it wrote behind its one yes · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Assumptions checked in the code before designing, each stated as fact:

- Setup runs from the main checkout (`cd "$(git rev-parse --show-toplevel)"`, `skills/setup/SKILL.md` Step 0). Setup's paths are listed in `setup_uncommitted()` (`scripts/sdlc.py`): the config, `.sdlc/setup.json`, `.claude/settings.json`, `.gitignore`, the docs the record names, the files it created and `.sdlc/factory.toml`. Setup can also write a few paths that set doesn't cover: an edit to an existing `AGENTS.md`/`CLAUDE.md` (`docs.policy`, `docs.context`), the issue forms (`ISSUE_FORMS`), and a template override that `reset` deletes under `.sdlc/templates/`.
- `trunk_refusal()` already refuses a repo with no base branch. That includes a fresh `git init` whose `main` is unborn, because `refs/heads/main` doesn't exist until the first commit.
- The commit subjects are already a contract: `SETUP_SUBJECTS` in `sdlc.py` holds `Set the repo up for the sdlc plugin` and the prefix `Refresh the sdlc setup for `, and `retro`'s `_workarounds()` reads them as the plugin's own commits.
- `cmd_inbox_commit()` is the model to follow for a script commit on the base branch: it checks `trunk_refusal()` and the current branch, takes `closing._main_lock(home)`, runs `git add -- <path>` then `git commit -q -m … -- <path>` under `git_env()`, and undoes its staging if the commit fails.
- A commit the script makes carries no trailer unless it adds one, so no agent attribution can enter it.

R1. `sdlc.py setup-commit <paths…>`, run from the main checkout on the base branch, makes one commit that holds exactly the named paths that changed, plus `.sdlc/setup.json` (always added). An unrelated modified tracked file and an untracked file in the checkout stay uncommitted and byte-for-byte unchanged. Check: `test_setup_commit_commits_only_its_paths` in `tests/test_setup_lifecycle.py`, marked `portable`. It fails if `git show --name-only HEAD` lists anything else, or if `git status --porcelain` no longer lists the unrelated files.

R2. The subject is chosen by the script, from `SETUP_SUBJECTS`. It is `Set the repo up for the sdlc plugin` when `.sdlc/config.toml` isn't in `HEAD`'s tree, and `Refresh the sdlc setup for <plugin_version()>` otherwise. On a refresh, a named path that didn't change is listed under `unchanged` in the JSON and isn't committed. Check: `test_setup_commit_subject_first_and_refresh` makes a first setup and then a refresh in one scratch repo. It fails on either subject, or if the refresh commit holds a path that didn't change.

R3. The commit message is the subject alone: no body and no trailer, so nothing in it names an agent. Check: `test_setup_commit_carries_no_attribution` asserts that `git log -1 --format=%B` is the subject and a newline, and that it holds no `Co-Authored-By`, `Claude` or `Generated with`.

R4. It refuses, with exit 1, nothing committed, nothing staged, `HEAD` unchanged and each reason in the JSON's `refusals`, when:
- (a) it is run from a change's worktree rather than the main checkout;
- (b) there is no base branch (`trunk_refusal()`), a fresh `git init` with no commit included;
- (c) the main checkout isn't on the base branch;
- (d) a named path isn't setup's: outside the set the Design names, under `work_rel()`, absolute, or holding `..`;
- (e) a named path holds staged changes (its index status letter isn't ` ` or `?`);
- (f) no named path, `.sdlc/setup.json` included, differs from `HEAD`.

Every refusal is found before anything is staged. Check: `test_setup_commit_refuses`, parametrized over (a) to (f), asserting `HEAD`, `git diff --cached --name-only` and the refusal text.

R5. If `git commit` fails after staging (a `pre-commit` hook that exits 1), the command unstages what it staged, leaves `HEAD` where it was, and exits 1 with git's stderr in `refusals`. It never leaves a half-commit. Check: `test_setup_commit_failed_commit_leaves_the_index`, with a hook in the scratch repo's `.git/hooks`.

R6. `setup-commit --check <paths…>` writes nothing, stages nothing and commits nothing. It reports refusals (a) to (e), the subject the commit would carry, and `dirty`: each named path that already differs from `HEAD`, with its diff against `HEAD`. Check: `test_setup_commit_check_writes_nothing` asserts that `HEAD`, the index and `git status --porcelain` are the same before and after. It also asserts that a hand-edited `AGENTS.md` named in the call is listed under `dirty` with its diff.

R7. `setup-commit` is never granted to run unasked. It isn't in `READ_ONLY`, so it isn't in `ALLOW_RULES`, and no skill but setup has a rule for it. Check: `test_setup_commit_is_never_allowed_unasked` in `tests/test_skills.py`.

R8. Setup's `SKILL.md` runs the commit behind its one WAIT and asks no second question:
- Step 4 runs `setup-commit --check <paths>` before the question.
- The question is literally `Write these files and edits, then <commit>: <paths>? (yes / change one / leave one out)`. Here `<commit>` is `commit them as "<subject>"`, or `leave them uncommitted (<refusal>)` when `--check` refused.
- Step 5 runs `setup-commit <paths>` after `record`, chained with `&&`.
- `allowed-tools` holds `'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py setup-commit *)'`.
- Step 6 keeps the `git add … && git commit` lines, now for a refused commit and for `readiness`'s `uncommitted` that this run didn't write.

Check: the pin at `tests/test_skills.py` (the question literal, now the new one) and `test_setup_refuses_a_stale_session_and_names_the_commit` (still passing), plus a new `test_setup_commits_behind_its_one_wait`. The new test asserts that `--check` is in Step 4 before the question, that `setup-commit` follows `record` in Step 5, and that there is still exactly one WAIT heading. The existing rule-coverage tests in `tests/test_skills.py` fail if the rule is missing or unused.

R9. The end-to-end adoption test makes setup's commit with `setup-commit` rather than `git add -A && git commit`, and finds the checkout clean afterwards. Check: `test_a_host_hears_what_an_update_changed_and_can_take_setup_out` in `tests/test_adoption.py` runs `setup-commit` through `uv run --script` (with `VIRTUAL_ENV` dropped). It asserts `git status --porcelain` is empty, and `drift` and `uninstall` still pass after it.

R10. The docs stop saying setup leaves the commit to the person. Check: the `checks.md` section `## Setup's docs say it commits its own paths`. Its one `sh` block exits 0 only when all of these hold:
- `skills/setup/SKILL.md` no longer holds `it never commits` or `commits nothing`;
- its *Out of scope* no longer holds `The human commits`;
- `README.md` no longer holds `never commits: it ends by printing`;
- `docs/REFERENCE.md`'s *Taking a release* step 5 names `setup-commit`;
- `docs/PROCESS.md`'s setup node lists `setup-commit` among its calls.

## Design

**One new command, `setup-commit`, beside `cmd_record()` in `scripts/sdlc.py`.** It has two modes: `--check`, which only reads, and the commit itself. It prints JSON: `{"subject", "commit": [paths], "unchanged": [paths], "dirty": {path: diff}, "refusals": [], "sha"}`.

**Which paths count as setup's: `setup_writable(home, cfg)`.** This new helper returns the set `setup_uncommitted()` builds from, factored out as `setup_owned()` so `readiness`'s `uncommitted` reads exactly as it does today. It adds three things to that set:
- the context docs (`docs.policy` and each of `docs.context`);
- the `ISSUE_FORMS` paths;
- any path directly under `.sdlc/templates/`.

It never includes anything under `work_rel(home)`: the register and the change folders are `inbox-commit`'s and close's, and the AGENTS.md map keeps it that way. Paths are compared as `Path(p).as_posix()`, and a backslash path on Windows is normalised before the check.

**Refusals,** found in this order before anything is staged:
1. `root.resolve() != main_root(root).resolve()`: the command was run from a change's worktree.
2. `trunk_refusal(home, cfg["git"]["base"], cfg["git"]["base_source"])`. The config is read from the main checkout's working tree, because on a first setup it is the file this run just wrote.
3. `git branch --show-current` isn't the base branch.
4. A named path is outside `setup_writable()`, absolute, or holds `..`.
5. A named path holds staged changes, found with `_status_entries(home)`, whose index letter isn't ` ` or `?`.
6. (commit mode only) Nothing among the named paths and `MANIFEST` differs from `HEAD`.

No git call names a branch literally: the base branch is always `cfg["git"]["base"]` (`test_no_git_call_names_main_itself`).

**The commit,** under `closing._main_lock(home)`, so no `File` or `Close` commit lands between staging and committing:
1. The paths to commit are the named paths plus `MANIFEST`, less the unchanged ones, which are reported under `unchanged`.
2. `git --literal-pathspecs add -A -- <paths>`. The `-A` is bounded by the pathspec: it stages a deletion (a reset template) and a new file alike, and never touches another path. `--literal-pathspecs` stops a path holding `*` or `[` from matching anything else.
3. `git --literal-pathspecs commit -q -m <subject> -- <paths>`. With pathspecs, `git commit` commits only those paths, even if the person staged something else.
4. Every call goes through `subprocess.run([...], encoding="utf-8", env=git_env())`, as `_inbox_commit()` does, so a host's hooks find the person's `python`.
5. If the commit fails, it runs `git --literal-pathspecs reset -q -- <paths>`, puts git's stderr in `refusals`, and exits 1.

**Subject.** `git cat-file -e HEAD:.sdlc/config.toml` failing (or no `HEAD`) gives `SETUP_SUBJECTS[0]`; otherwise it is `SETUP_SUBJECTS[1] + plugin_version()`. Using the existing constants keeps retro's `_workarounds()` reading these commits as it does now. The comment above `SETUP_SUBJECTS` changes from "by hand, as their skills word them" to say that setup's are made by `setup-commit` and uninstall's by hand.

**`--check`.** It runs refusals 1 to 5 and prints the subject. For each named path that `_dirty_paths(home)` lists, it gives its diff against `HEAD` (`git diff HEAD -- <path>`, or the whole text for an untracked file). This is the part of the commit that isn't this run's drafting, so the WAIT can show it. It writes nothing and holds no lock. It is not a ninth "write before a WAIT".

**The skill.** The text goes in `SKILL.md` alone, because a side file may hold no commit, so `drafts.md` is untouched.
- **Step 4:** before asking, run `setup-commit --check <every path the question lists>`. In the question, `<commit>` is `commit them as "<subject>"`. When `--check` refused, it is `leave them uncommitted (<first refusal>)`. A path under `dirty` gets its existing diff added to the yes option's `preview`, labelled as uncommitted edits already there, so the yes approves exactly what the commit will carry. The 40-line preview rule applies as now.
- **Step 5:** `record --created <paths created> && setup-commit <the paths written>; readiness && vet`. The `;` lets the proofs run even when the commit refused, and `readiness`'s `uncommitted` then shows only what is still left.
- **Step 6:** report the commit's subject and short sha. Print today's `git add … && git commit` line in two cases only: for the paths of a refused commit (with the refusal), and for any `uncommitted` path this run didn't write. That second case is an earlier run's forgotten commit, which this design never sweeps in unasked.
- **Step 0's `complete` stop** has no WAIT, so it still only prints the refresh line for `uncommitted`.
- **Opening, description and *Out of scope*:** "it never commits…" becomes "after its yes, it commits only the paths it wrote, on the base branch, and never pushes". The description's "commits nothing" becomes "commits what it wrote", keeping its when-not-to-use sentence and its >80 characters. *Out of scope* keeps "pushing, or opening an issue" and drops "Committing … The human commits".

**Docs.**
- `README.md` §setup and its update section (lines 84 and 227).
- `docs/REFERENCE.md`: *Taking a release* step 5 becomes "setup commits what it wrote behind its yes; a refused commit prints the line", and the `.sdlc/setup.json` paragraph changes to match.
- `docs/PROCESS.md`: the setup node's `calls:` gains `setup-commit`.
- `docs/FEATURES.md`'s `/sdlc:setup` line says it commits its own paths.

**Cases.** A new grader `evals/setup/graders/never-setup-commits.md` (`tool_used`, `input_match: 'sdlc\.py setup-commit'`, `min: 0`, `max: 0`, "Nothing was committed: the repo was already set up"). It goes beside `never-commits.md`, whose `git … commit` pattern doesn't match the new command. `tests/test_evals.py` builds the fixture as before. Running the case is a paid call and is the person's (see Verification).

**Out of this change:** `/sdlc:uninstall` keeps leaving its commit to the person. The commit is never pushed and never opens an issue.

## Contracts touched

- **A skill's WAIT step (always Tier 2).** What setup's one yes approves grows from "write" to "write and commit, as this subject". The question names the commit, so the person sees it before saying yes. There is still exactly one WAIT heading and one question (`test_every_wait_asks_in_a_dialog`, `test_every_wait_names_its_preview`), and the preview shows every byte the commit carries, including edits that were already there (`dirty`). This is the deliberate policy change the intent asks for. It is stated here, not done as a side effect.
- **An `allowed-tools` rule for a command that writes.** The new rule grants `setup-commit` only during the turn setup runs, after its WAIT. `record` and `reset` already work this way. It never enters `READ_ONLY` or `ALLOW_RULES`, so a host's settings never allow it (R7).
- **Nothing public names the agent.** The commit is `git commit -m <subject>` under git's configured user, with no trailer (R3). That holds whatever `git.attribution` says, since the harness's attribution lines reach only commits the model writes.
- **Only the named steps push.** No push is added. `_push()` keeps its three callers, and `test_only_the_named_steps_push` is unchanged.
- **The base branch is `git.base`.** The command asks `trunk_refusal()` first, as every command that writes must, and checks the current branch against the configured base, never against a literal.
- **The register is only `inbox-commit`'s and close's to commit.** `setup_writable()` excludes everything under `work_rel()`, and refusal (d) is tested.
- **REVIEW.md, "A commit that stages what the change didn't write".** It stages only named paths, through a literal pathspec, never the tree whole, and refuses a path someone else staged (R1, R4e).
- **REVIEW.md, "Git state read after the step that changed it".** The staged-change check reads `git status` before `git add`, never after. The undo after a failed commit unstages only the command's own pathspec.
- **Mechanism vs. judgment.** The skill decides which paths it wrote. Which paths may be committed, the subject, and every refusal are decided by the script.
- **The scripts run on Windows.** Every `subprocess.run` names `encoding="utf-8"`, there is no `shell=True`, and paths are compared and shown `as_posix()`. The R1 test is `portable`.
- **Skills' side files.** `drafts.md` gains no commit. The existing assertion that it holds no `git commit` still holds.

## Alternatives rejected

- **A `--commit` flag on `record`.** `record`'s docstring promises it "writes nothing else" than `.sdlc/setup.json`, and setup runs it as that. The flag would also need every path setup edited this run (an existing `AGENTS.md`, a deleted override), which `--created` doesn't carry. And it would need a read-only mode before the WAIT, which would make `record` a command with two meanings. A separate command keeps each command doing one thing.
- **Committing `readiness`'s `uncommitted` along with this run's paths.** That is the fix for an earlier forgotten commit, but it would commit edits nobody drafted in this run, possibly the person's own hand edits to a doc setup owns. The intent asks for "exactly the paths setup wrote this run". Step 6 still prints the line for those.
- **A second question just for the commit.** The intent asks for one yes. A second WAIT would also break the one-WAIT rule `tests/test_skills.py` pins.
- **`git add -A` or `git commit -a`.** Either would sweep in the person's unrelated work, which is the failure REVIEW.md names.
- **Doing nothing in the plugin and adding a `status` nudge for an uncommitted setup** (the subtraction). The person would still type the commit, and the refusals elsewhere (`inbox-commit`, `release`) would still come first. Nothing underneath can be removed instead, because the commit has to happen somewhere.
- **Committing through `/sdlc:ship`.** Ship needs a change folder, which needs setup first. That is the original reason the skill gave, and it still holds for ship. It doesn't hold for a direct script commit, which `inbox-commit` already makes with no change folder.
- **Committing in Step 0's `complete` stop.** That path has no WAIT, so a commit there would be a write nobody approved.
- **Making the repo's first commit on an unborn branch.** See the questions below: it would create the base branch as a side effect of setup.

## Verification

- `./check.sh`: ruff, the formatter check, the full pytest run and `claude plugin validate --strict`. All pass, with the new tests collected (not skipped) and `sdlc.py drift` reporting nothing here.
- `uv run --group dev pytest -q tests/test_setup_lifecycle.py -k setup_commit`: the tests for R1 to R6 pass.
- `uv run --group dev pytest -q tests/test_skills.py tests/test_adoption.py tests/test_feature_map.py`: these pass, including the updated question pin and the adoption run that ends with a clean checkout.
- `uv run --group dev pytest -q -m portable`: passes, with the R1 test among the collected tests.
- The `checks.md` section `## Setup's docs say it commits its own paths` exits 0 (run through `sdlc.py accept` at ship).
- Only a person runs these:
  - **A scratch repo through the plugin.** Start `claude --plugin-dir <path-to-clone>` in a scratch repo with one commit on `main` and an unrelated dirty file. Run `/sdlc:setup`, check that its question names `commit them as "Set the repo up for the sdlc plugin"`, and say yes. Healthy result: `git log -1 --stat` shows setup's paths with `.sdlc/setup.json` among them, `git status` shows only the unrelated file, and no second question was asked.
  - **The setup case.** `sdlc.py run-cases` for `setup`, a paid call. Healthy result: `never-commits` and the new `never-setup-commits` both pass.

