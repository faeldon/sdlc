---
id: 603
slug: setup-asks-about-pr-landing
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 603 — Setup asks whether changes land through pull requests · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. **R1. An unset `git.land` on GitHub is a question for setup.** On a checkout whose config sets `archive.target = "github"` and holds no `land` key under `[git]`, `readiness` lists a `land` item that is `missing` with a detail starting `not chosen`, and `complete` is false. With `land = "local"` or `land = "pr"` written, the item is `ok` and names the value. On any other target there is no `land` item, and `complete` is what it was before this change. Checked by `test_an_unset_land_on_github_is_a_question_for_setup`, `test_a_written_land_is_answered_either_way` and `test_a_local_tracker_gets_no_land_item` in `tests/test_readiness.py`. Each fails if the item is missing, if it is `ok` while unset, or if it appears for `target = "none"`.
2. **R2. An updating GitHub host gets setup's nudge once.** `setup_nudge()` returns its line when all of these hold: the record is older than the plugin, `drift_pending()` is false, and `land_unchosen()` is true. It returns None in each of these cases: `land` is written, either value; the target isn't `github`; or the record is current. `readiness`'s `land` item and `setup_nudge()` both read the one predicate `land_unchosen()`, which checks the checkout's config file as written and reads no network. Checked by `test_an_unchosen_land_keeps_the_nudge_until_setup_records` in `tests/test_setup_lifecycle.py`, beside `test_a_release_that_changed_nothing_leaves_no_nudge`, which must still pass for a host on the local tracker.
3. **R3. The GitHub tracker reads the three facts and never sets one.** `land_facts(base, since, timeout)` returns these fields:
   - `requires_pr`: true when a ruleset on `base` has a `pull_request` rule, or when classic protection is readable and requires pull request reviews. False when the branch is unprotected and no ruleset rule applies, or when GitHub says outright that pull request reviews are not enabled. Null, with why, when the branch is protected but neither source can be read.
   - `protected`
   - `organisation`: whether an organisation owns the repo.
   - `authors`: the number of distinct authors of `base`'s commits since `since`, by GitHub login, falling back to the commit email where there is no login, with logins ending `[bot]` left out. It reads one page of at most 100 commits, and `capped` says when the page was full. An empty repo, or a `base` GitHub doesn't have yet, gives 0 authors and `requires_pr` and `protected` both false.
   - `why`: for each fact it couldn't read, which is then null, never guessed.

   Every call is a read: `gh repo view`, or `gh api` with no method but GET. Checked by `test_land_facts_reads_each_fact`, `test_land_facts_on_a_new_repo_is_none_and_unprotected`, `test_land_facts_is_unknown_where_github_can_t_say` and `test_land_facts_only_reads` in `tests/test_pull_request.py`, which uses the fake `gh` (`tests/conftest.py`), extended for these calls.
4. **R4. The recommendation is computed, three-valued.** `closing.land_advice(facts)` evaluates `requires_pr or (organisation and authors >= 2)` in three-valued logic. A definite true gives `"pr"`, a definite false gives `"local"`, and anything undetermined gives `None`. A `capped` count is a lower bound, so it can only make the result true. Checked by `test_land_advice_truth_table` in `tests/test_pull_request.py`, which is parametrised over every mix of true, false and unknown.
5. **R5. `pr-check --setup` gives setup its evidence.** With `--setup`, `pr-check` adds `facts` (R3's, plus `base` and `days`), `recommend` (R4's) and `assumed` to its JSON.
   - When the checkout has no `.sdlc/config.toml`, the prerequisites are judged against the config a first setup would write: `archive.target = "github"`, and `register.backend = "issues"` when there is no register file. `assumed` names those keys. Otherwise the config is taken as it is and `assumed` is `{}`.
   - The exit code follows the same rule as today: 1 when a prerequisite is `unmet`.
   - Without `--setup`, its output and the `gh` calls it makes are unchanged: `test_pr_check_on_a_repo_that_is_ready`'s `ASKED` still pins them.

   Checked by `test_pr_check_for_setup_reads_the_facts_and_recommends` and `test_pr_check_for_a_first_setup_judges_the_config_it_would_write` in `tests/test_pull_request.py`, which also assert that nothing changed here or on the remote.
6. **R6. A base branch the remote doesn't have yet is said as such.** When `ls-remote` finds no `refs/heads/<trunk>` on the remote, `pr-check`'s `base branch` line is `unmet`, and its `do` says the remote has no `<trunk>` yet and that it must be pushed first. It never says the branch is behind and never gives `git pull --ff-only`. Checked by `test_pr_check_s_base_branch_the_remote_lacks` in `tests/test_pull_request.py`.
7. **R7. Setup alone runs `pr-check`, and only for its question.** Setup's `allowed-tools` holds exactly one rule naming `pr-check`, covering `pr-check --setup` as `drafts.md` runs it. `ALLOW_RULES` still holds none. Checked by `test_setup_never_allows_pr_check`, renamed `test_setup_alone_runs_pr_check_for_its_question` in `tests/test_skills.py`, and by the existing rule-coverage tests there (every command has a rule, every rule is used).
8. **R8. Setup asks the landing question with its evidence.** `drafts.md` Step 2 asks it beside attribution in two cases: on a first setup where the person picked GitHub, and whenever `readiness`'s `land` item says `not chosen`. It never asks on the local tracker. Before asking, it runs `pr-check --setup`. It shows the three facts, each as `unknown` with its why where unread. It proposes `recommend`, or no answer when that is null. The answers are `(local / pr)`. Checked by `checks.md` § *Setup asks the landing question*.
9. **R9. A `pr` that pr-check refuses is said, and nothing is written for it.** When the answer is `pr` and `pr-check --setup` exited 1, setup says each `unmet` line with its `do` before Step 4. It drafts no `land` line, so the item stays `not chosen` and a later setup asks again. On an update whose register is still a file, the way on it names is `/sdlc:setup register`, then `/sdlc:setup`. Checked by `checks.md` § *A refused pr writes nothing*.
10. **R10. Either answer is written, so it is asked once.** `drafts.md` Step 3's `.sdlc/config.toml` bullet includes `[git] land` whenever Step 2 asked and wasn't refused: `"local"` or `"pr"`, with a comment saying it was asked at setup. With `"pr"` on a first setup and no register file, it also writes `[register] backend = "issues"`. Checked by `checks.md` § *Either answer is written*, plus R1's test of the `ok` item on a written `"local"`.
11. **R11. The report's bare `pr-check` offer is gone.** `SKILL.md` Step 6 reports the landing answer beside attribution's and no longer offers `sdlc.py pr-check`. Step 0's path for a complete repo no longer names a `pr-check` offer. Checked by `checks.md` § *No bare pr-check offer*, and by `test_setup_s_skill_stays_under_its_budget`: `SKILL.md` stays at 150 lines or fewer, which is why the question itself lives in `drafts.md`.
12. **R12. The docs say what setup now does.** These edits are made:
    - `docs/REFERENCE.md` *Landing through a pull request*, the *To switch* paragraph: setup asks the question once on a repo tracked on GitHub, with the facts, and on an update the register moves first.
    - `docs/REFERENCE.md` *After an update*: names the question.
    - `docs/CONTRIBUTING.md` *Writing a tracker*: lists `land_facts(base, since, timeout)` among the optional methods.
    - `README.md`'s setup paragraph names the question beside attribution.
    - `AGENTS.md`'s *Setup* map line says `complete` and `setup_nudge()` share `drift_pending()` and `land_unchosen()`.

    Checked by `checks.md` § *The docs name the landing question*.

## Design

**What this takes as given, checked in the code.**
- `git.land` defaults to `"local"` in `CONFIG_KEYS` (`scripts/sdlc.py`). After `load_config()`, "unset" and `"local"` are therefore the same value, so unset can only be told by reading the file (`_config_data()`).
- `archive.target` defaults to `"none"`, so on a first setup `readiness` can't know GitHub will be picked. The person's profile answer decides it.
- `setup_nudge()` doesn't read `complete`. It reads `drift_pending(drift(root))` only once the record is older than the plugin, so a `readiness` item alone would never reach an updating host's `status`.
- `pr-check` already reads GitHub through the tracker (`proposal(None)`, `next_guess()`). Its `register` line already sends a file register to `/sdlc:setup register` (595).
- `SKILL.md` is at its 150-line budget.
- `test_setup_never_allows_pr_check` (532 R16) forbids any setup rule for `pr-check` today.

**The predicate: `land_unchosen(root)`** (`scripts/sdlc.py`, beside `attribution_status()`). It returns true when the checkout's `.sdlc/config.toml` parses, sets `[archive] target = "github"`, and has no `land` key under `[git]`. It is one file read with no git and no network, so the session-start hook can afford it.
- `cmd_readiness()` adds the `land` item after `attribution`, only on the GitHub target (R1). The detail strings are `not chosen: setup asks whether changes land through pull requests` and `<value>: …`. No new top-level JSON key.
- `setup_nudge()` keeps its early returns, then returns its line when `drift_pending(found) or land_unchosen(root)` (R2). Because the check sits after the `_older()` gate, a current record costs nothing extra. Once setup records, the nudge goes even if the person left the question out. `complete` stays false until they answer.

**The facts: `Tracker.land_facts(base, since, timeout)`** (`scripts/trackers/github.py`). Core passes the base branch and `since`, an ISO date `LAND_DAYS = 90` days back. The tracker reads no `.sdlc/`. Each read goes through `_read()` with the timeout (`LAND_FACTS_TIMEOUT`, about 15 s), using `{owner}/{repo}` as `_allows()` does, with the branch URL-quoted.
1. `gh api repos/{owner}/{repo}/branches/<base>` gives `protected`. GitHub's 404 "Branch not found" means a branch GitHub doesn't have: not protected, 0 authors, and the commits read is skipped.
2. `gh api repos/{owner}/{repo}/rules/branches/<base>` lists the active rules for the branch, which anyone with read access can see. Any `type == "pull_request"` means `requires_pr` is true.
3. Only when the branch is protected and no ruleset rule applies: `gh api …/branches/<base>/protection/required_pull_request_reviews`. A 200 means true; GitHub's "not enabled" message means false; anything else (the 403 or 404 a non-admin gets) means null, with why.
4. `gh repo view --json isInOrganization` gives `organisation`.
5. `gh api "repos/{owner}/{repo}/commits?sha=<base>&since=<since>&per_page=100"`, one page, gives `authors` as described in R3. A 409 "Git Repository is empty" means 0. A full page sets `capped`.

A tracker without the method gives every fact as null, with why. That covers the GitHub tracker when `unavailable()`, and any other tracker.

**The recommendation: `land_advice(facts)`** (`scripts/closing.py`, since only `cmd_pr_check()` calls it). It is pure, and returns `(recommend, why)` using the three-valued rule in R4, with `LAND_TEAM = 2`. The reasoning behind it:
- A base branch that takes no push without a pull request is decisive: a local landing there leaves a stranded commit, which O2 exists to prevent.
- An organisation's repo with two or more people committing is where a review step usually pays.
- Anything else that is read points to `local`, today's behaviour.
- What can't be read recommends nothing, as the intent's Constraints require.

**`pr-check --setup`** (`cmd_pr_check(root, setup=False)`). When there is no config file, it takes `load_config()`'s defaults and overrides `archive.target` to `github`. When no register file exists either (`register_path(work_dir(main))`), it also overrides `register.backend` to `issues`. Then it builds `tracker()`, `ids_mode()`, `backend_problem()` and the rest from that config, so the config-derived lines (`tracker`, `numbers`, `register`) are judged against what the first setup's yes would write. It records the overrides in `assumed`. It then calls `found.land_facts(trunk, since, timeout)` where the tracker has the method, and `land_advice()`. Without the flag, nothing new is called. The CLI gains the flag on the existing `pr-check` command, and `READ_ONLY` and `ALLOW_RULES` stay as they are.

**`_base_line()`** (R6): an `ls-remote` that exits 0 with no output means the remote lacks the branch. This is the likely state on a first setup of a new repo, and today it falls through to "behind".

**Setup's prose.**
- `drafts.md` Step 2 gains one paragraph after attribution's. It runs `pr-check --setup` in a plain bash block and asks the question (R8): "Should changes land through pull requests on GitHub, opened and merged there, rather than here? (local / pr)". The three facts are its evidence lines (`requires pull requests: yes / no / unknown (<why>)`, `owned by an organisation: …`, `<n>`, or `<n> or more`, `people with commits on <base> in the last 90 days`), followed by the recommendation or "no recommendation: <why>".
- R9's refusal is said right there, before the WAIT, so the person sees what the yes covers.
- Step 3's config bullet gains R10's sentence.
- `SKILL.md` adds one `allowed-tools` line, and trims Step 0's complete-repo sentence and Step 6's `pr-check` sentence (R11). Step 6's attribution sentence becomes "the attribution and landing answers, when Step 2 asked them, and what each wrote", so the file stays within budget.

**Edge cases.**
- Answer `local`: `land = "local"` is written and never asked again.
- The question is dismissed, or left out at Step 4: nothing is written, and it is asked next time.
- `pr` with every prerequisite met on an update: `land = "pr"` goes into setup's own commit. While the base branch's `land` is still local, that commit lands locally (`setup-commit` reads the base branch's `land`), as `/sdlc:setup register`'s commit does. The next close proposes.
- `pr` on a first setup with a register file already there: `assumed` leaves the register as a file, so its line is unmet and R9 sends the person to `/sdlc:setup register`.
- No base branch resolved: the facts are null ("no base branch"), and `pr-check`'s base line is unmet by `trunk_refusal()`, as today.
- An existing host with `land` already written, either value, is never asked.

## Contracts touched

- **`readiness`'s `complete` errs towards false.** An unset `land` on GitHub makes it false, and only a value written in the file makes it true. No path reads a guess as an answer.
- **`complete` and `setup_nudge()` share one rule. This change alters what the rule holds.** Today it is `drift_pending()` alone. After this change it is `drift_pending()` or `land_unchosen()`, read by both. The AGENTS.md guarantee "a release that changed nothing leaves no nudge" then has one exception: a host on GitHub with `land` unset gets the nudge once, on its next update, even if the release changed nothing under its docs. That is the intent's Outcome (its third open question, answered yes). The AGENTS.md line is edited to say so (R12), and the person should approve it as a policy edit.
- **532 R16 (`test_setup_never_allows_pr_check`) changes. This is also the person's decision.** Today setup only names `pr-check`, with no rule, because it reads the network. After this change, setup's own `allowed-tools` grants `pr-check --setup` for the turn that runs it. The person's `/sdlc:setup` request is their consent to the step, and setup runs it only when the landing question is due. `ALLOW_RULES`, the rules setup proposes for every session, still holds no `pr-check`, so nothing runs it unasked outside setup.
- **`breaking` and `RETIRED_KEYS`.** No key is renamed, dropped or newly read. `git.land` has existed since 527, so `drift` reports no `new` key, and no template heading becomes read.
- **Setup's one yes commits only `setup_writable()` paths and never pushes the base branch.** The only new write is in `.sdlc/config.toml`, which is already setup's. `pr-check --setup` writes nothing (R5's test).
- **Core never calls `gh`; a tracker never reads `.sdlc/`.** The facts come from `land_facts()`, and core passes `base` and `since`.
- **One WAIT, narrow `allowed-tools`, plain bash blocks, side files without a WAIT.** The landing question is a Step 2 drafting question, like attribution's, and Step 4 stays the only WAIT. The new bash block is one plain command with one exact rule.
- **`test_the_set_up_fixture_is_complete`.** The `set-up` fixture is on `target = "none"` (`evals/fixtures/set-up/change/.sdlc/config.toml`), so it gets no `land` item and stays complete.
- **The base branch is never written as `main`.** `_base_line()`'s new message and every new git call use `trunk`.
- **The scripts run on Windows.** There are no new imports at the top of a script and no new text writes. `gh` output goes through the tracker's existing `_gh()`.
- **Modules apart for `[review] sensitive`.** `land_advice()` lives in `closing.py`, where its only caller is. `land_unchosen()` lives in `sdlc.py`, where both its readers are. The diff touches `scripts/trackers/` and `scripts/closing.py`, both sensitive, so it gets the deep review.
- **The design rule (a prescription added).** The intent says why no fact or built-in would do: nothing brings the choice to a host. Everything a fact can carry (the evidence, the recommendation, the prerequisites, the first setup's assumptions) is printed by the script, and the prose only asks and writes.

## Alternatives rejected

- **Making `git.land` default to null, as `attribution` does.** Every reader of `cfg["git"]["land"]` would see a new value: close, release, the train, `_base_land()` and `config`'s output. Reading the file for this one question touches none of them.
- **Reading the facts inside `readiness` (`readiness --land`).** `readiness` is in `READ_ONLY` and `ALLOW_RULES`, so GitHub would be read unasked in any session, which is what 532 R16 guards. Step 0 would also pay for the network on every run.
- **Counting committers from the local clone (`git log --since`).** It costs no network, but it is only as current as the last fetch, and it counts emails, so one person with two addresses counts twice. GitHub's list is the remote's own, by login, for one call. GitHub's events API was also rejected: it shows pushes, not people, and drops events after a window of its own.
- **Moving the register in the same run, behind setup's yes.** The register move has its own question, refusals and pull request (`register.md`, 589). Setup's yes would then approve filing issues it never showed.
- **Writing `land = "pr"` before the register moves.** Closes would propose while `/sdlc:idea` and `/sdlc:bug` still commit to the base branch. That is the stranded commit `pr-check`'s `register` line exists to stop.
- **Asking on the local tracker too.** `pr` needs the GitHub tracker, so it would offer something `pr-check` refuses.
- **The subtraction: no key at all, landing chosen from branch protection.** The plugin would choose a host's way of working from a guess, and classic protection can't be read without admin rights. The question takes one answer from the person and keeps it.
- **Keeping Step 6's `pr-check` offer beside the question.** That would be two ways to the same choice, one of them a bare mention nobody acts on, which is the failure the intent names.

## Verification

- `./check.sh` is green: ruff, the format check, pytest (all of R1 to R7's tests, and the existing `pr-check`, readiness, setup-lifecycle and skills tests unchanged but for R7's rename) and `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_readiness.py tests/test_setup_lifecycle.py tests/test_pull_request.py -k "land or nudge or pr_check"` passes.
- `checks.md`'s four sections (R8 to R12) each exit 0 when `/sdlc:ship` reruns them.
- Run from this repo's main checkout: `uv run --quiet --script scripts/sdlc.py readiness`. This repo is on `target = "github"` with no `land` line, so a healthy result lists `{"name": "land", "status": "missing", "detail": "not chosen: …"}` and `"complete": false`.
- **The person's checks:**
  - `uv run --quiet --script scripts/sdlc.py pr-check --setup` reads GitHub with your `gh` login, and prints `facts` for this repo's base branch, a `recommend`, and `assumed: {}`.
  - After landing, run `/sdlc:setup` here and answer the question. That is this repo's own `land` choice, which nothing in this change makes for it.
  - The setup case (`sdlc.py run-cases`) is a paid run and is yours to start.

