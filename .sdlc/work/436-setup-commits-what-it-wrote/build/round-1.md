Setup now commits the paths it wrote behind its one yes, through a new `sdlc.py setup-commit` command. All ten requirements are built and the full gate passes (6603 passed, 76 skipped). The work is uncommitted, `HEAD` is unchanged, and the register is untouched.

**What was built, in plan order:**
1. **The command.** `setup-commit` sits beside `record` in `scripts/sdlc.py`. It makes one commit, on the base branch in the main checkout, of the named paths that changed plus `.sdlc/setup.json`. It stages only those paths, with literal pathspecs, and commits under the main lock. It reuses `trunk_refusal()`, `_status_entries()`, `closing._main_lock()`, `git_env()` and `SETUP_SUBJECTS`. To do this I split `setup_owned()` out of `setup_uncommitted()`; `readiness` gives the same answer as before.
2. **Subjects.** A first setup gets `Set the repo up for the sdlc plugin`; a refresh gets `Refresh the sdlc setup for <version>`, and named paths that didn't change are listed under `unchanged`.
3. **Refusals.** All six cases from the spec are checked before anything is staged.
4. **A failed commit.** If git refuses the commit (a pre-commit hook, say), the command unstages what it staged and reports git's message.
5. **`--check`.** It writes nothing. It reports the refusals, the subject, and a `dirty` diff for each named path that already has uncommitted edits.
6. **The skill.** Step 4 runs `--check` before the question. The question is now `Write these files and edits, then <commit>: <paths>? (yes / change one / leave one out)`, and the `dirty` diffs go in the preview. Step 5 runs `record && setup-commit <paths written>; readiness && vet`. Step 6 reports the commit's subject and sha, and prints the `git add … && git commit` line only after a refusal or for paths an earlier run left. The description, opening, *Out of scope* and `allowed-tools` are updated, and the file stays within its 150-line budget.
7. **Adoption.** The end-to-end test now commits through `setup-commit` and finds the checkout clean.
8. **Docs and the eval.** README, REFERENCE (*Taking a release* step 5 and the `.sdlc/setup.json` paragraph), PROCESS (setup's `calls:`) and FEATURES are updated. There is a new grader, `evals/setup/graders/never-setup-commits.md`, pinned in `tests/test_evals.py`.

**Tests added:**
- **`tests/test_setup_lifecycle.py`:**
  - R1: `test_setup_commit_commits_only_its_paths`, marked portable.
  - R2: `test_setup_commit_subject_first_and_refresh`.
  - R3: `test_setup_commit_carries_no_attribution`.
  - R4: `test_setup_commit_refuses`, nine cases: (a), (b), (c), four forms of (d) (outside setup's paths, under `.sdlc/work/`, `..`, absolute), (e) and (f).
  - R5: `test_setup_commit_failed_commit_leaves_the_index`.
  - R6: `test_setup_commit_check_writes_nothing`.
- **`tests/test_skills.py`:** `test_setup_commits_behind_its_one_wait` (R8) and `test_setup_commit_is_never_allowed_unasked` (R7). The question pin moved to the new wording.

Every new test failed first for the reason expected: the command didn't exist yet, the skill still had the old wording, or the grader was missing. The `checks.md` check failed before the doc edits. The adoption test wasn't red first, because the command already existed when I edited it.

**Two fixes the suite asked for:** `test_each_command_sits_beside_its_handler` failed until I moved `_setup_commit` above `cmd_setup_commit`. Ruff reformatted `tests/test_setup_lifecycle.py`.

**Changes to `plan.md`:** it now notes the extra paths `setup_writable()` accepts (the decision below) and the new grader's pin. Nothing was left in `notes.md`.

- DECISION: [default] `setup_writable()` also accepts each `HOST_DOCS` path the config names (the process, review, health, product and project docs), beyond the set the spec's Design lists. Going ahead with this unless told otherwise.
  - OPTION: add the config's `HOST_DOCS` paths — Step 4's `--check` runs before `record`, so a doc this run creates isn't in the manifest yet and would otherwise be refused; these are exactly the docs `record` names afterwards
  - OPTION: keep the Design's set — a first setup's `--check` refuses every new doc, so the question always says "leave them uncommitted"
  - WHY: without it, a first setup could never commit, which defeats the change; `test_setup_commit_check_writes_nothing` names `.sdlc/REVIEW.md` before it exists
- FINDING: on a first setup, `--check` reads the default config, because the drafted `config.toml` isn't written yet. If the person moves a doc to a non-default path in that draft, `--check` refuses that path and the question offers "leave them uncommitted". Nothing is committed that wasn't approved, but that host still types the commit once.
- PERSON: run a scratch repo through `claude --plugin-dir <path-to-clone>` with an unrelated dirty file, say yes to `/sdlc:setup`, and check that `git log -1 --stat` and `git status` show only setup's paths committed — the maintainer
- PERSON: run the paid `setup` case (`sdlc.py run-cases`) and check that `never-commits` and `never-setup-commits` pass — the maintainer
- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 436
$ uv run --group dev pytest -q tests/test_setup_lifecycle.py -k setup_commit
$ uv run --group dev pytest -q -m portable tests/test_setup_lifecycle.py -k setup_commit
$ uv run --group dev pytest -q tests/test_skills.py tests/test_readiness.py tests/test_registry.py tests/test_evals.py
$ uv run --group dev pytest -q tests/test_adoption.py -k test_a_host_hears_what_an_update_changed_and_can_take_setup_out
$ sh -c "$(awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/436-setup-commits-what-it-wrote/checks.md)"
$ uv run --quiet --script scripts/sdlc.py drift
```
