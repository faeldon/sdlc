Still reviewing the change for security. I've read the diff, the tracker's new GitHub reads and the test stub; next comes the verdict.

VERDICT: PASS

## Notes

**Where untrusted data enters, and what it can reach (checked with STRIDE)**

- **GitHub's API responses reaching `land_facts()`** (`scripts/trackers/github.py`): branch protection, rulesets, review settings, `isInOrganization` and up to 100 commits.
  - Every call goes through `_read()` → `_gh()`, which passes a list of arguments with no shell.
  - Every call is a read: `gh repo view --json …`, or `gh api` with no `--method`, no `-f`/`-F` and no `--input`, so it is a GET. Nothing changes a setting on GitHub. This holds the spec's "read, never set" constraint, and `test_land_facts_only_reads` pins it.
  - Malformed data is handled: each reply's type is checked (`isinstance(... dict/list/bool)`), and a bad reply becomes null with a reason, never a crash or a guess.
  - Commit authors' logins and emails are used only as keys in a set, and only the count leaves the tracker. No email reaches the JSON, the model or a file, so no personal data leaks.
- **The base branch name in a URL path:** `quote(base, safe="")` encodes `/`, `?`, `&` and `#`. A base name therefore can't add query parameters or reach another endpoint. A literal `..` would only reach another GET on the same repo, and git branch names can't be `..`. The `since` value is built by the script and quoted too.
- **`gh`'s error output in the `why` fields:** what it says reaches the model's view through `pr-check --setup` and setup's prose. That text is GitHub's own error messages, or a timeout or launch failure the script words itself. No commit message, PR text or other user-written content is echoed. This is low exposure and needs no change.
- **The config file (`land_unchosen()`):** it parses only, and checks types with `isinstance` before reading a key. A file that won't parse gives `(None, err)`, so the function returns false. In `setup_nudge()` the call sits inside the existing `try`, so the session-start hook can't crash on it. It touches no network or git.

**Authorization and permissions**

- Setup's `allowed-tools` gains `pr-check --setup *`. That lets setup's own turn read GitHub, with the person's `gh` login, without a prompt. This reverses 532 R16 for setup alone.
  - The spec's *Contracts touched* names this, and the approved spec holds it. `ALLOW_RULES` still has no `pr-check`, and `test_setup_alone_runs_pr_check_for_its_question` checks both points. Nothing runs it unasked outside setup.
  - The `*` allows only extra arguments, and `pr-check`'s parser takes no argument but `--setup`. The command is read-only in every form, so the rule grants nothing that writes.
- `pr-check --setup` with no config file changes only the in-memory `cfg` (`assumed`). It writes nothing to disk or the remote, and R5's tests check both.
- The write the answer leads to (`[git] land`, and `[register] backend = "issues"` on a first setup) goes into `.sdlc/config.toml` through the existing Step 4 WAIT and `setup_writable()`. There is no new write path and no push.

**Destructive operations**

- None were added. `_base_line()` now suggests `git push -u <remote> <trunk>` as text in a `do` line. Setup has no push rule and only reports the line. The remote name comes from the host's own config, which the host already trusts, so this isn't an injection path.

**Secrets**

- None in code, fixtures or the change's files. The fake `gh` in `tests/conftest.py` returns only made-up data.

**What I checked and ran**

- I read `intent.md`, `spec.md`, `decisions.md` and the full diff of `scripts/`, `skills/` and `tests/conftest.py`. I also read the existing `_read()`, `_gh()`, `_numbers_line()`, `backend_problem()` and `_config_data()` the new code relies on.
- The round 1 gate record (`build/round-1.gate.md`) is PASS: `./check.sh --round --remote`, round scope, exit 0. I didn't run the gate.

**Info (no action needed)**

- D1, the builder's open decision, isn't a security matter: on a busy repo with one author, the single page of 100 commits fills, `capped` is set and no recommendation is made. It costs only usefulness, and it errs towards recommending nothing, which is the safe side.
