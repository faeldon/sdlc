DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`, and the round-2 gate (`./check.sh`) is green. The only changes asked for in round 1 were two docs fixes, and both are made. In `docs/REFERENCE.md` the `setup-commit` text is now its own paragraph. In `AGENTS.md` the *Setup: `drift()` and `readiness`* paragraph now covers the command. The reviewers found code and tests for R1–R10, and the behaviour reviewer ran the 14 `setup_commit` tests, which passed. The two manual steps (the scratch-repo run and the paid `setup` case) are checks only a person can run. Neither stands in for a test the repo could run, since R1–R6 each have a test.

**Open items:** None. The remaining notes are all low-severity nits:
- code: `--check` reads whole untracked files into its JSON.
- code: the `SETUP_SUBJECTS` comment wraps awkwardly.
- docs: `docs/REFERENCE.md` step 5 is a run-on sentence.
- test: only refusal (e) is exercised in `--check`'s test.
- test: the hook test isn't Windows-portable.
- test: the `checks.md` greps could miss a rewrapped phrase.

**Decisions to confirm:**
- CONFIRM: D1: The build lets `setup-commit` stage each doc path the config names (the process, review, health, product and project docs), beyond the set the spec's Design lists. Step 4's `--check` runs before `record`, so a first setup's new docs would otherwise always be refused. These are the same docs `record` names afterwards, and `test_setup_commit_check_writes_nothing` covers a doc that doesn't exist yet. The person's yes at the landing is enough, because the question names every path the commit carries.
- D2 is already ticked as decided: `seen`.

**For the person at ship:**
- Look first at `setup_writable()` and `cmd_setup_commit()` in `scripts/sdlc.py`. Check that the staging is a literal pathspec and that the refusals come before anything is staged.
- Look at `skills/setup/SKILL.md`: Step 4's `--check` comes before the question, Step 5's `setup-commit` follows `record`, and there is still one WAIT.
- No published interface needs the person's separate approval. The WAIT-step policy change (setup's yes now also commits) and the new `allowed-tools` rule are named in the approved spec's *Contracts touched*.
- Manual steps for the maintainer:
  - Run a scratch repo through `claude --plugin-dir <path-to-clone>` with an unrelated dirty file and say yes to `/sdlc:setup`. Then check that `git log -1 --stat` shows only setup's paths and `git status` shows only the unrelated file.
  - Run `sdlc.py run-cases` for `setup` (a paid call). Check that `never-commits` and `never-setup-commits` both pass.

- IMPACT: minor — setup can now commit what it wrote behind its one yes, which someone holding the previous release couldn't do before.

**Undone items:** `notes.md` doesn't exist, so there are no `- [ ]` items to dispose of.
