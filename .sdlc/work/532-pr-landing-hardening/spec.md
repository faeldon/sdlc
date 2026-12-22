---
id: 532
slug: pr-landing-hardening
kind: spec
created: 2026-12-22
updated: 2026-12-22
---

# 532 — PR landing closes the gaps its first phase left open · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-22-19, 2026-12-22-21, 2026-12-22-22, 2026-12-22-23, 2026-12-22-24, 2026-12-22-25, 2026-12-22-26

**The pull request's body**

R1. No text below the closing lines at the top of a pull request's body holds a closing keyword
followed by an issue reference that GitHub could read. A test of the tracker's function crosses
the nine keywords (`close`, `closes`, `closed`, `fix`, `fixes`, `fixed`, `resolve`, `resolves`,
`resolved`) with each reference form (`#12`, `GH-12`, `owner/repo#12`, an issue's full URL). It
covers either case, a colon, a line break, bold or italic markers, a link's bracket, a code span
and a fenced block. It fails if a reader written in the test, not the function's own pattern,
still finds a pair in the raw text.

R2. An intent that says "fixes #12", with nothing on its `closes:` line, opens a pull request whose
merge leaves issue 12 open and closes the change's own issue. A test in `tests/test_pull_request.py`
runs it through close and the fake merge, whose reading of the body is widened to R1's reader, and
fails if issue 12 ends closed. A second case puts the same words in a finding's title.

R3. The change's own number and every number on its `closes:` line still head the body as
`Closes #N` lines, as today, also when the prose names the same number after a keyword. A test fails
if one of those issues stays open after the fake merge.

R4. Prose with no keyword directly before a reference is sent unchanged: "see #12", "the fix for
drafts" and a heading come out byte for byte. A second pass over defused text changes nothing. The
tracker function's test fails otherwise.

**The two recovery paths**

R5. A dropped change found merged is refused with a command that resets to the parent of the commit
that recorded the drop, not to the proposed commit. A test proposes a change, ships it again with
"the fix", drops it, and merges the earlier head. It then runs the printed command and fails unless
"the fix" is the branch's tip. The next close must refuse and list "the fix". Following that
refusal must finish the change with the commit still on the branch the person kept it on.

R6. For a change not shipped again, R5's command leaves the branch at the proposed commit, and the
next close finishes it. A test runs the printed command and fails if close then refuses.

R7. When commits outside the change's folder follow the drop, the refusal lists them and says to
keep them on a branch of their own before the reset. A test makes one such commit and fails if the
refusal doesn't name it.

R8. `close --unrecorded` finishes on its first run after a refresh that stopped between its rebase
and its record, and then a squash merge: exit 0, `delete branch` in `done`, and the worktree, the
branch and the proposal record gone. A test stops the refresh at `_pr_commit` and at the refresh's
`_save`, and fails if any of the three is left.

R9. A commit that reaches the branch after `--unrecorded` verified it is never lost: the branch
isn't moved or deleted. A test commits between `verify` and `delete branch` and fails if no branch
holds the commit.

**The handoffs, and the skill's flag**

R10. In a scratch copy of the plugin's own repo with `land = "pr"`, a close started from another
copy proposes a change through both handoffs: to `main`'s script, then to the script the base branch
just brought. A test runs the real child processes. It fails unless `ran` names the merged code, the
state is `proposed`, and there is exactly one pull request and one `Close` commit on the branch.

R11. The same repo finishes a merged change through both handoffs, once merged by rebase and once by
squash with `--unrecorded --approved <key>`. The squashed case has a `land_deploy` that no earlier
yes named, so dropping either flag at either handoff makes the child refuse. The test fails on that
refusal, or if the deploy doesn't run exactly once.

R12. A test pins that Step 3 of `skills/close/pull-request.md` passes `--approved <approves>` on
both of its `close` commands, with and without `--unrecorded`. It extends
`test_a_pull_request_s_question_is_the_script_s` in `tests/test_skills.py`.

**`pr-check` and setup**

R13. `pr-check`'s advice has a line named `merged branches deleted`. It is `met` when the repo
deletes a merged branch itself, and `unmet` when it doesn't, with "Automatically delete head
branches" as the setting to turn on. It is `unknown`, with GitHub's reason, when the setting can't
be read. It never changes the exit code. A test covers all three states and fails if an unmet or
unknown one gives exit 1.

R14. `pr-check` still changes nothing here, on the remote or on GitHub, and makes no more calls to
`gh` than today. `test_pr_check_on_a_repo_that_is_ready` already compares the refs, the tree and the
pull requests before and after, and is extended to fail on a second `gh` call.

R15. `/sdlc:setup` says that `[git] land = "pr"` exists and offers `sdlc.py pr-check`, in its Step 6
report when `archive.target` is `github`, and in Step 0's `complete` stop only when `git.land` is
`pr`. A `checks.md` section greps both steps for it.

R16. Setup asks, drafts and allows nothing new. The existing setup tests in `tests/test_skills.py`
pass unchanged: the one WAIT and its question, the four steps in `SKILL.md`, and its 150-line
budget. The new part of a test fails if any setup `allowed-tools` rule names `pr-check`.

**What stays**

R17. With `land` unset or `"local"`, close behaves as today. `test_a_local_close_stays_local`,
`tests/test_archive.py`, `tests/test_push.py` and the existing tests of `tests/test_adoption.py`
pass unchanged, and fail if a local close reads a pull request or prints a new key.

R18. `docs/REFERENCE.md` (*Landing through a pull request*) says that closing keywords in the prose
are quoted, that `pr-check` advises deleting merged branches, and that setup offers it.
`docs/CONTRIBUTING.md` (*Writing a tracker*) lists the new optional method and the new key of
`proposal(None)`. A `checks.md` section greps for each.

## Design

### Assumptions checked in the code

- PR mode needs the GitHub tracker: `_tracker_refusals()` refuses any tracker without `propose` and
  `proposal`. The body is built in one place, `_pr_text()`, which both `--check` and the run use, so
  the person sees the text that is sent.
- `_pr_text()` puts the closing lines first, then the intent, then one line per finding. A finding's
  title is prose too, so it carries the same risk as the intent.
- GitHub's closing syntax belongs to the tracker. `test_core_never_calls_gh_itself` already keeps
  `Closes #` out of core.
- `skills/setup/SKILL.md` is at its limit of 150 lines, which
  `test_setup_s_skill_stays_under_its_budget` pins.
- `CHANGELOG.md` doesn't name `[git] land` yet, so no released version has PR mode.

One assumption can't be checked offline: that GitHub doesn't act on a keyword whose reference is in
a code span. Verification gives the person a way to confirm it.

### Quoting the references (R1 to R4)

The GitHub tracker gets one pure method, `defused(text)`, beside `closing()`. For each closing
keyword followed by a reference, it wraps the reference alone in backticks: "fixes #12" becomes
"fixes `#12`". The reader still sees the number.

Between the keyword and the reference it accepts white space, a colon, and markdown's emphasis,
bracket and angle marks. This also catches "**Fixes:** #12" and "fixes [#12](…)". Matching too much
costs only a pair of backticks, so the pattern leans that way.

The rule is the same everywhere, code spans and fences included, so nothing has to parse markdown.
A backtick always ends up between the keyword and the reference in the raw text, whichever way the
surrounding backticks pair up. The cost is cosmetic: an intent that already writes such a pair in a
code span renders with that span split.

Every pair is quoted, the change's own number included, since the lines at the top already close
what the change owns. `_pr_text()` calls the method on the intent and the findings, when the tracker
has it, before it adds the closing lines and before `_fitted()` cuts to GitHub's limit.

Two things are unchanged. The change's own commit messages land as they would locally, and ship
shows them. A pull request opened before this change keeps its text until the change is shipped
again, because a refresh for a moved base alone doesn't resend it.

### The drop that turned out to have merged (R5 to R7)

`_close_dropped()` builds the refusal before it knows whether it is needed. It becomes a small
function, called at the two places that return it. The function walks the branch's commits that
touched the change's `intent.md`, newest first, and takes the oldest in the unbroken run that reads
`stage: dropped`. That is the drop, even when a second `/sdlc:drop` reworded the reason in a later
commit.

The command is `git -C <worktree> reset --keep <that commit's parent>`, the form `_unmerged()`
already prints. After it, the branch holds everything shipped, and `_unmerged()` compares it with
what merged, as for any other change.

Commits after the drop that touch paths outside the change's folder are listed, with
`git -C <worktree> branch <name>` to run first. If the drop was never committed, there is no commit
to undo, and the refusal says to undo the edit to `intent.md` instead.

### Finishing after a stopped refresh (R8, R9)

`_step_delete_branch()` moves the branch with `update-ref`, giving the record's `commit` as the old
value. A refresh that stopped after its rebase left the branch on another commit, so git refuses,
and by then the worktree is gone.

`_step_unrecorded()` will read the branch's tip before its checks and keep it on `_Close`.
`_step_delete_branch()` then gives that tip as the old value. `_unmerged()` has already shown that
the tip holds nothing the merge lacks. Git still refuses if the tip moved after it was read, which is
R9. A rerun reads it again at its own `verify`.

### The handoff tests (R10, R11)

They go beside `test_the_plugins_own_close_runs_mains_code_then_the_merged_code` in
`tests/test_adoption.py`, and reuse:

- `_plugin_copy()` and `_by()`, for a scratch plugin repo and a second copy that starts the close;
- the fake `gh`, and a bare remote whose path names github.com;
- the merge helper of `tests/test_pull_request.py`, imported as `tests/test_proposal_lifecycle.py`
  does.

For the second handoff to happen, the base branch must bring an edit under `scripts/`. In R10 a
teammate's commit on the remote's base does it. In R11 the merged change's own edit does. If a test
finds a fault in a handoff, the fix is part of this change.

### `pr-check` and setup (R13 to R16)

GitHub's GraphQL `Repository` has `deleteBranchOnMerge`. It joins `ALLOWS` in the tracker as
`delete_branch`, so the one query that reads the merge settings reads it too, with no extra call.
`cmd_pr_check()` adds the advice line after `merge commits off`.

Three things in the tests must follow, since they pin the exact list: the fake's settings answer,
`test_proposal_of_none_says_what_the_repo_allows`, and the `ADVICE` names in
`tests/test_pull_request.py` with the test that counts their states.

Setup only says it. Step 6's report gains one line for a repo tracked on GitHub: a base branch that
takes changes only by pull request can set `[git] land = "pr"`, and `sdlc.py pr-check` lists what
the repo needs first. Setup runs the command only if the person asks, and with no `allowed-tools`
rule for it, Claude Code asks before it runs. The `complete` stop says the same only for a repo
whose `git.land` is already `pr`. Both edits reflow existing lines to stay within the budget.
`readiness` isn't touched, so `complete` means what it did.

### Boundaries

- **Always:** quote before sending, read before moving a branch, and let git refuse when something
  would be lost.
- **Ask first:** any new question in setup, any new config key, any change to what close's yes
  covers.
- **Never:** another forced push, a write from `pr-check`, a merge or approval of a pull request, or
  an edit to the person's `intent.md` to quote a keyword.

## Contracts touched

No invariant needs to change.

- **Core never calls `gh`, and the tracker holds GitHub's syntax.** The keyword pattern and the new
  setting are in `scripts/trackers/github.py`. Core calls an optional method on text it built.
- **Only the named steps push.** No push is added. `_push()` and `_push_change()` are untouched.
- **Closing: every git step is one git refuses when something would be lost.** The `update-ref` keeps
  an exact old value, now the tip that was verified. `branch -d` stays unforced. The reset is a
  command the person runs, and `--keep` refuses to overwrite uncommitted work.
- **Close's WAIT and `--approved`.** The question and what it covers are unchanged. R12 pins the flag
  that carries the yes.
- **Setup's one WAIT and `complete`.** One WAIT, the same question, the same writes. `complete` still
  errs towards false because nothing it reads changes.
- **`allowed-tools` stays narrow.** `pr-check` gets no rule, and stays out of `READ_ONLY` and
  `ALLOW_RULES`.
- **`[review] sensitive`.** `scripts/closing.py` and `scripts/trackers/` are both on the list, so the
  change gets the deep review.
- **The scripts run on Windows.** `defused()` is pure, so its test is marked `portable`.
- **`defaults/` and `guide/`** aren't edited, so `.sdlc/setup.json` needs no new record.

## Alternatives rejected

- **Dropping the `#`** ("fixes 12"). It also stops GitHub, but it changes what the reader sees, and
  it has no clean form for a URL or `owner/repo#12`.
- **Quoting the keyword and the reference together.** That relies on GitHub skipping code spans.
  Quoting the reference alone also separates the pair in the raw text.
- **Leaving pairs already in a code span alone.** Telling a real span from stray backticks needs a
  markdown parser, and a wrong answer closes somebody's issue. A split span is only untidy.
- **Quoting only numbers the change doesn't own.** It needs the owned list passed in and gains
  nothing, since the top lines close the owned ones.
- **Taking the intent out of the body** (the subtraction), leaving a link to the folder. It would
  remove the risk, but the body is what the team reviews, and the `Close` commit removes the folder
  from the branch.
- **Quoting the title too.** GitHub documents closing keywords for descriptions and commit messages,
  not titles. A title reaches a commit only through a squash, which close already refuses.
- **`git revert` for the dropped change.** It keeps every commit, but the drop and its revert would
  then read as work the merge left behind, so an ordinary case would be refused.
- **Deleting the branch before the worktree.** Git won't delete a branch that a worktree has checked
  out.
- **Checking the tip again before the worktree is removed.** A commit made in that window keeps its
  branch, but the branch is then left without a worktree. A local close has the same window, so a fix
  belongs to both and isn't in this intent.
- **A second GitHub call for the new setting.** A separate failure would need its own words, and one
  query already reads the rest.
- **Making the new line a prerequisite.** A branch left on the remote breaks nothing.
- **A setup question about landing.** The intent rules out changing what a local repo is asked.
- **Setup running `pr-check` itself.** It reads the network and would need a new permission rule, for
  a repo that may never switch.

## Verification

Run from the change's worktree:

- `uv run --group dev pytest -q tests/test_pull_request.py tests/test_proposal_lifecycle.py`: all
  pass. The R2, R5 and R8 tests fail on the base branch's `scripts/`.
- `uv run --group dev pytest -q tests/test_adoption.py tests/test_archive.py tests/test_push.py`:
  all pass, with only the new handoff tests added.
- `uv run --group dev pytest -q tests/test_skills.py tests/test_modules.py tests/test_sdlc.py`: all
  pass.
- `sdlc.py accept <NNN>`, with the change's own script: each `checks.md` section (R15, R18) exits 0.
- `./check.sh`: green, with ruff, the formatter check, pytest and `claude plugin validate --strict`
  all run.

For the person, and no requirement's check:

- **GitHub's own reading of a quoted reference.** In a throwaway repo, open a pull request whose body
  says "fixes `#1`" and merge it. Issue 1 should stay open, and the pull request should list no
  linked issue. This is the one assumption no offline test can prove.
- **The setup skill's case**, a paid run through `sdlc.py run-cases`, if you want to see that a
  repo already set up gets the same short answer as before.

