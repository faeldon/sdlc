---
id: 782
slug: setup-applies-pull-request-defaults
kind: spec
created: 2026-12-31
updated: 2026-12-31
---

# 782 — A yes to pull requests at setup brings direct landing for admins and working auto-merge · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

1. **R1. `[git] direct` takes `"none"`.** `_apply_config()` accepts `"none"` beside `DIRECT_FLOORS`
   with no warning. Any other value still warns and reads as unset. `direct_reading()` returns
   `{floor: "none", role: None, offered: False, why}` for it, where `why` says the base branch's
   `[git] direct` names nobody. It reads no role. An unset key still returns None. Checked by a new
   case in `tests/test_config_resolution.py`'s `[git] direct` test. A test in
   `tests/test_land_direct_train.py` fails if `"none"` reads a role, if it is offered, or if an
   unset key's `pr-check` `direct` stops being null.
2. **R2. `direct_unchosen(root)`** is true only when the checkout's own `.sdlc/config.toml` parses,
   sets `[archive] target = "github"`, writes `land = "pr"` under `[git]` and holds no `direct` key
   there. Like `land_unchosen()`, it reads the file alone, with no git and no network. A
   truth-table test fails on any wrong row: `land` absent, `"local"` or `"pr"`; `target` `none` or
   `github`; `direct` absent, `"admin"` or `"none"`; a file that won't parse.
3. **R3. `readiness` has a `direct` item** wherever `archive.target` is `github` and the file writes
   `land = "pr"`. It is `missing` ("not chosen: setup offers admins a direct landing and turns on
   auto-merge") while `direct_unchosen()` is true, so `complete` is false. Otherwise it is `ok`,
   naming the floor, or `none: nobody lands directly`. It is absent on a repo tracked locally or
   landing here. Checked by a test of the three cases. `test_the_set_up_fixture_is_complete` keeps
   passing on the unchanged `set-up` fixture, which tracks locally.
4. **R4. The nudge offers it once, on an update.** When the record is older than the plugin and
   `direct_unchosen()` is true, `setup_nudge()` returns its line. Once `direct` is written (any
   value, `"none"` included) and nothing else is pending, it returns None. Checked by a test in
   `tests/test_setup_lifecycle.py` beside `test_an_unchosen_land_keeps_the_nudge_until_setup_records`,
   and `test_a_release_that_changed_nothing_leaves_no_nudge` keeps passing.
5. **R5. `pr-check` says what auto-merge would wait on.** A new advice line, `auto-merge waits on`,
   is:
   - `met` when the base branch requires at least one status check, or at least one approving
     review, by a ruleset or by classic protection;
   - `unmet` when both were read and neither is required. Its `do` says auto-merge has nothing to
     wait on, so GitHub refuses it and each pull request is merged by hand. It also says what fixes
     that: require a check, such as CI's job, in a ruleset on the base branch. And it says that a
     required check can also refuse an admin's direct landing unless the ruleset lets admins
     bypass it;
   - `unknown` with why, otherwise.

   It is advice, so it never changes the exit code. Tests with the fake `gh`, one per state:
   - a `required_status_checks` rule is `met`;
   - a `pull_request` rule with `required_approving_review_count: 1` is `met`;
   - a `pull_request` rule with a count of 0 and no checks is `unmet`;
   - unreadable rules are `unknown`.

   `test_pr_check_s_advice_never_fails_it` gains the line, and its exit stays 0.
6. **R6. `pr-check` stays read-only.** Every `gh` call that `pr-check`, `pr-check --setup` and the
   tracker's new read (`merge_requirements()`) make is a GET or a GraphQL query, never a mutation,
   `-X PATCH`, `-X POST` or `-X PUT`. Checked by a test that runs both forms against the fake `gh`
   and asserts on its call log.
7. **R7. `pr-check --setup` reports what a `pr` answer brings**, as a `pr_defaults` part:
   `{direct: "admin", auto_merge: {allowed, role, offer, do}}`.
   - `role` is read through the tracker's `permission()`, once and only under `--setup`.
   - `offer` is the clause setup's question carries (`and turn on "Allow auto-merge" in the repo's
     settings on GitHub`). It is set only when `allowed` is false, the tracker is GitHub's (or
     assumed so on a first setup) and `role` is `admin`.
   - Otherwise `offer` is null, and `do` says what to turn on, where, and that an admin can.

   Tests:
   - allowed already on: no offer;
   - off and admin: offer;
   - off and maintain: no offer, and `do` names the setting;
   - off and the role unreadable: no offer;
   - a plain `pr-check` reads no role and prints no part.
8. **R8. `sdlc.py allow-auto-merge` turns the setting on, and does nothing else.** It refuses with
   exit 1, and makes no write call to `gh`:
   - when `archive.target` isn't `github`;
   - when GitHub can't be read;
   - when the account's role isn't `admin`, naming the setting and where it is.

   With auto-merge already allowed, it exits 0 with `changed: false` and writes nothing. Otherwise
   it makes one call, `gh api -X PATCH repos/{owner}/{repo} -F allow_auto_merge=true`, through the
   tracker's `allow_auto_merge()`. Then it reads the setting back, and `on` is what the re-read
   says. A GitHub that refuses gives exit 1 with GitHub's words. Checked by one test per path
   against the fake `gh`, asserting on its call log.
9. **R9. Only setup can run it.** `allow-auto-merge` is in neither `READ_ONLY` nor `ALLOW_RULES`.
   Setup's `allowed-tools` holds its one `Bash(...)` rule, exactly as the skill runs it. No other
   skill, `hooks/hooks.json`, `scripts/closing.py`, `scripts/land_*.py`, `scripts/updates.py` or any
   module under `plugins/factory/scripts/` names the command or the tracker's `allow_auto_merge()`.
   Checked by a test in `tests/test_skills.py` that greps those files and fails on a caller, beside
   the existing rule-coverage tests.
10. **R10. Setup drafts the defaults with the `pr` answer** (`skills/setup/drafts.md`):
    - **Beside the landing question:** `pr_defaults` and the `auto-merge waits on` line, one line
      each.
    - **On a `pr` answer that `pr-check` didn't refuse:** the config draft holds
      `direct = "admin"` beside `land = "pr"`, with a comment saying it was asked at setup, and
      `<commit>` carries `offer` when it isn't null.
    - **On a repo whose `readiness` `direct` item is `missing`:** setup asks once, "Should an admin
      also be offered `yes, land it directly`, and auto-merge be turned on? (yes / no)". A yes
      drafts the same edits. A no drafts `direct = "none"` with the same comment, and no clause.
    - **Never:** on a repo tracked locally, or one whose landing answer was `local`.

    Checked by a `checks.md` section, `setup drafts the pull request defaults`, which greps
    `drafts.md` for `pr_defaults`, `direct = "admin"`, `direct = "none"` and `auto-merge waits on`.
11. **R11. Setup's WAIT, write and report cover it** (`skills/setup/SKILL.md`).
    - **Step 4:** `offer` is added to `<commit>` as tune's `and file <ids>` clause is. The yes
      options' `preview` names the GitHub change, that it covers the whole repo, and that git can't
      undo it: it is turned off in the repo's settings.
    - **Step 5:** runs `allow-auto-merge` after `setup-commit`, and only when the chosen yes
      carried the clause. Its failure leaves the commit as it is, and the report says why.
    - **Step 6:** the report says who may land directly (the floor, or nobody) and whether
      auto-merge will work: on and waiting on something, on with nothing to wait on (with the
      line's `do`), or off (with `do`).

    `pull-request.md` says the setting is changed at once while the config edit waits on its pull
    request. Checked by a `checks.md` section, `setup's WAIT names the GitHub change`, which greps
    `SKILL.md` for `allow-auto-merge`, `offer` and `who may land directly`. The existing
    `test_skills.py` rule tests fail on a command without its rule.
12. **R12. The docs say it.** `docs/REFERENCE.md` covers:
    - *Landing directly* names `"none"`;
    - the config sample's `direct` line names `"none"`;
    - *To switch* names the defaults a `pr` answer writes, the auto-merge clause, the update offer
      and `pr-check`'s new advice line;
    - *After an update* and the `.sdlc/setup.json` paragraph name the `direct` question beside the
      landing one.

    `docs/CONTRIBUTING.md`'s *Writing a tracker* names `merge_requirements()` and
    `allow_auto_merge()` as optional. `docs/FEATURES.md` maps `allow-auto-merge`:
    `tests/test_feature_map.py` fails without it. The REFERENCE and CONTRIBUTING sentences are
    checked by a `checks.md` section, `the docs name the pull request defaults`, which greps them.

## Design

**One recorded answer, in the config.** The defaults offer is open while the checkout's config
writes `land = "pr"` and holds no `direct` key: `direct_unchosen()`, built like `land_unchosen()`,
reads the file and never `load_config()`. Two ways close it:
- a yes, which writes a floor (`"admin"` by default);
- a no, which writes the new value `"none"`, meaning nobody.

An unset key keeps meaning nobody (R1), so nothing changes for a repo whose person never answers.
Auto-merge has no record of its own. It is offered only with the `direct` question, so once `direct`
is written the offer is over, whatever became of the setting. After that, `pr-check`'s existing
`auto-merge` advice line still says when it is off.

**What `pr-check --setup` adds.** Two reads, both GETs:
- The account's role, through the tracker's existing `permission()`.
- The base branch's merge requirements, through a new tracker method,
  `merge_requirements(base, timeout)` → `{checks, reviews, whole, why}`. `checks` are
  `required_checks()`'s names, from the same GETs. `reviews` is the largest
  `required_approving_review_count` read from a ruleset's `pull_request` rule's `parameters`, or
  from classic protection's `required_pull_request_reviews`. `_requires_pr()` already reads those
  payloads, and today keeps only whether they exist.

`required_checks()` becomes the `checks` half of `merge_requirements()`, so `_required_line()` and
the new `auto-merge waits on` line share one read. GitHub shows classic protection to an admin
alone, so for any other account `whole` is false and the line is `unknown` rather than `unmet`.
The `pr_defaults` part (R7) puts these reads together with `allows["auto_merge"]`. The skill then
shows facts and drafts. It works nothing out itself.

**The one write on GitHub.** `cmd_allow_auto_merge()` in `scripts/sdlc.py`:
1. Loads the config and refuses unless `archive.target` is `github`.
2. Reads `proposal(None)` and `permission()`.
3. Calls `tracker().allow_auto_merge(timeout)` and re-reads `proposal(None)`.

The tracker method is the only code that sends the PATCH, through the tracker's existing `_gh()`,
so core still never calls `gh`. The tracker reads nothing under `.sdlc/`. The fake `gh` in the
tests learns `api -X PATCH repos/{owner}/{repo}` and logs every call, so R6, R8 and R9 can assert on
the log.

**Order in setup.**
- Step 2 runs `pr-check --setup` as today and shows `pr_defaults` beside the landing question. On a
  repo already on `pr` whose `direct` item is `missing`, it asks the yes/no question with the same
  facts above it.
- Step 3 drafts the `direct` line.
- Step 4's question carries `offer`.
- Step 5 writes the files, records them, runs `setup-commit`, and then runs `allow-auto-merge` when
  the yes carried the clause. On a first setup the config, with `target = "github"`, is written by
  then, so the command's own check passes.

Where a refresh goes through a pull request, the setting changes at once and the `direct` line waits
on the merge. Meanwhile `readiness`'s `proposal` is not null, so setup does only that proposal, and
`setup_nudge()` returns its waiting line before it reads `direct_unchosen()`. Nothing is offered
twice.

**Edge cases.**
- A `pr` answer that `pr-check` refuses drafts no `land` line, so it drafts no `direct` line and no
  clause either: both wait for the landing answer.
- A "leave one out" of the `direct` line in Step 4 writes nothing, so the offer stands for the next
  run. Step 6 says so. Declining is `"none"`, by "change one" or by the update question's no.
- A role read that times out gives no offer, and `do` says what to turn on.
- A required review on a repo whose only committer is its author is still `met`. Required checks
  and reviews decide what merges, and setup changes neither.

## Contracts touched

- **Setup's one WAIT** (`test_skills.py`): there is still exactly one `WAIT` heading. The GitHub
  change is a clause in its literal question, named in every yes option's `preview`. The new yes/no
  question in Step 2 approves nothing: it only decides what Step 3 drafts.
- **Narrow `allowed-tools`:** one new rule, `Bash(uv run --quiet --script
  "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge *)`, written as the skill runs it, and
  used. No plain `Bash`, and no logic in the bash block: whether to run it is the yes, read in prose
  by the step.
- **`readiness`'s `complete` errs towards false:** the new item is `missing` until answered, so a
  wrong true is impossible for an unanswered repo. A local repo's `complete` is untouched (R3).
- **No nudge when nothing changed:** `direct_unchosen()` is false once any value is written (R4).
- **`pr-check` changes nothing:** its new reads are GETs (R6). The write lives in a command of its
  own, outside `READ_ONLY`.
- **Trackers:** core renders and decides, and the tracker runs `gh`. The new methods are optional,
  and a tracker without them gives `unknown` and no offer.
- **Writes before a WAIT / with no WAIT:** none added. The GitHub write comes after the yes, so
  neither test list changes.
- **Only the named steps push:** nothing new pushes.
- **`breaking` and `RETIRED_KEYS`:** no key is renamed or dropped, and no template heading is read,
  so no entry is needed. A teammate on an older plugin reads `direct = "none"` as a config warning
  and as unset: nobody, the same meaning.
- **The base branch:** `direct_unchosen()` reads the checkout's file, as `land_unchosen()` does.
  Close and `pr-check` still read `direct` from the base branch (`direct_reading()`), unchanged.
- **`[review] sensitive`:** `scripts/trackers/` and `scripts/land_change.py` are both touched, so
  ship's deep review runs.
- **Windows:** the new `gh` call goes through the tracker's existing `_gh()`, which already passes
  `encoding="utf-8"`, and no platform module is imported.
- **`defaults/` and `guide/`:** untouched, so no `sdlc.py record` is owed.
- **Design rule (a prescription added):** setup's new question and its drafting lines are
  prescriptions. A fact can't ask a person, and every fact the question shows comes from
  `pr-check`'s JSON, not from the skill's prose.

## Alternatives rejected

- **Reading an unset `direct` as `admin`** (the subtraction). It needs no question and no setup
  edit. But it would let admins push directly in every repo already on `pr` that never chose it,
  and the choice wouldn't be visible in the file. The intent rules it out.
- **Recording a decline in `.sdlc/setup.json`.** It needs no new config value. But that record is
  what setup offered and what `drift` compares, not a host's choice, and nobody reads it in review.
  A decline written as `direct = "none"` is seen where the key is.
- **`direct = false`.** It mixes a boolean into a key of role names, and every reader would need two
  types.
- **A separate approval for auto-merge.** A writing skill has one WAIT. The clause in that WAIT's
  literal question, previewed with how to undo it and droppable by "leave one out", is a chosen yes
  that names the change. The setting can't be reverted in git, but it is one checkbox on GitHub.
- **A third landing answer, `pr, without the defaults`.** The intent keeps the landing question as
  it is. Declining goes through "change one" or the update question's no.
- **Folding the GitHub write into `setup-commit`.** Where a refresh goes through a pull request,
  `setup-commit` runs again on later runs that bring the refresh in. A write folded in there would
  be retried, or would need a state of its own. A separate command, run once after the yes, has
  neither problem.
- **A `--apply` flag on `pr-check`.** `pr-check` is read-only, and the session-start path and
  `land-check` lean on that.
- **Setup adding a ruleset or a required check** so auto-merge has something to wait on. The wrong
  rule can refuse an admin's direct landing, and which check gates a repo is the host's choice, so
  the intent rules it out. `pr-check` says what's missing instead.
- **Making `auto-merge waits on` a prerequisite** (exit 1). A repo may merge each pull request by
  hand on purpose, and close already handles a refused auto-merge.
- **Close or the update hook turning the setting on.** The intent rules it out: a setting on GitHub
  changes only behind setup's yes.

## Verification

- `./check.sh`: ruff, format, `pytest --static`, the suite and both validates, all green, with no
  test collected as zero.
- `uv run --group dev pytest -q tests/test_config_resolution.py tests/test_setup_lifecycle.py
  tests/test_pull_request.py tests/test_land_direct_train.py tests/test_direct_landing.py
  tests/test_skills.py tests/test_evals.py tests/test_feature_map.py`: every one passes, the new
  R1–R9 tests among them.
- Ship's `accept` runs the three `checks.md` sections (R10, R11, R12), each exiting 0.
- `uv run --quiet --script scripts/sdlc.py readiness` in this repo: `direct` `ok`, `admin: …`, and
  `complete` as before, since this repo sets `direct = "admin"`.
- `uv run --quiet --script scripts/sdlc.py pr-check --setup` in this repo: the `auto-merge waits on`
  line is `met` (`main`'s ruleset requires `linux` and `windows`). `pr_defaults` holds `offer: null`
  if auto-merge is already allowed, and the exit is the same as before the change.
- **The person's:**
  - `/sdlc:setup` on a scratch repo on GitHub, owned by an admin account, with *Allow auto-merge*
    off and no ruleset. The landing question shows the defaults, and a `pr` answer's WAIT names the
    clause. After the yes the setting is on in the repo's settings, and the report says auto-merge
    has nothing to wait on.
  - Run it again with a `pull_request` rule requiring one review: the line reads `met`.
  - Then a repo already on `land = "pr"` with `direct` unset, after a version bump: the nudge
    shows, the yes/no question is asked once, and a no writes `direct = "none"`. The next run asks
    nothing.
  - `sdlc.py run-cases` for the `setup` case, a paid run.

