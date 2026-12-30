---
id: 682
slug: qualifying-account-lands-directly-under-pr
kind: spec
created: 2026-12-30
updated: 2026-12-30
---

# 682 — A qualifying account may land directly under land = "pr" · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-30-11

The requirements come in two parts, so the review can split them if it gets too wide (intent,
*Constraints*). R1–R7 cover the key, the role read and `close --check`'s report. R8–R21 cover the
landing and its question. The new tests are in `tests/test_direct_landing.py` unless another file is
named. Like `tests/test_pull_request.py`, they use a bare local remote and the fake `gh`.

R1. `[git] direct` is a new key in `DEFAULTS["git"]`, unset by default. It takes `"admin"`, `"maintain"`
or `"write"`. Any other value is a config warning that names the three, and the key then reads as
unset. Unset, nobody is offered a direct landing. Check: `tests/test_config_resolution.py::test_git_direct_takes_three_roles_and_warns_on_any_other`.

R2. The key is read from the base branch and nowhere else: at the remote's base tip when this repo
holds that commit, else at `refs/heads/<base>`. That is never the main checkout's working
`config.toml` and never the change's own. Where the config there won't parse, the answer isn't
offered, and `direct.why` says why. Check: `test_the_key_is_read_from_the_base_branch_alone`, with
three cases: a change that sets the key in its own config isn't offered, an uncommitted edit in the
main checkout isn't read, and a remote base whose config won't parse isn't offered.

R3. The factory's `landing.CLOSE_KEYS` includes `("git", "direct")`, so the landing question shows a
change that sets, changes or removes the key. Check: `tests/test_modules.py`'s pin of `CLOSE_KEYS`
against `CONFIG_KEYS`, plus a `close_keys_set()` case that names `git.direct`.

R4. The GitHub tracker gets an optional `permission(timeout)` method. It returns `{role, why}` from
one `gh repo view --json viewerPermission` given `timeout` seconds. `role` is `admin`, `maintain`,
`write`, `triage` or `read`. Anything else is `None` with `why`: another value, a timeout, a `gh`
that fails or exits 4 (signed out), or output that isn't JSON. Core never calls `gh` for it. Check:
`tests/test_archive.py::test_permission_reads_the_viewer_s_role_and_nothing_else_counts`, with the
fake `gh`.

R5. The answer is offered only when all of these hold:
- the base branch lands through pull requests;
- the key is set;
- the change has no entry in `sdlc.PROPOSALS` (nothing proposed or pushed for it);
- the tracker has `permission()`;
- the role read in this process ranks at or above the key (`read` < `triage` < `write` < `maintain` < `admin`).

With the key set, `close --check` keeps `land: "pr"` and adds `direct: {floor, role, offered, why}`.
With the key unset it adds no `direct` key, and the report is byte for byte what it is today.
Check: `test_check_reports_direct_only_when_the_key_is_set` and
`test_direct_is_offered_by_rank_and_never_on_an_unknown_role`, the second parametrized over every
role against every floor, plus `None`.

R6. When the answer isn't offered, `--check`'s `question`, `preview` and `approves` are word for word
what they are today. When it is offered:
- the `question` names both ways and ends `(yes / yes, land it directly / no)`;
- its direct clause says the run pushes the change's `Close` commit to `<remote>`'s `<base>` now,
  whatever `[git] push` says and never forced, then fast-forwards `<base>`, archives the change and
  removes its worktree and branch;
- `direct.approves` is a key that differs from `approves`, built from the same deploy and cleanup
  commands plus the way;
- `direct.preview` lists what the push sends (the coming `Close` first, then the change's own
  commits), then what the landing deletes from the main checkout, then the deploy and cleanup it runs.

Check: `test_an_account_below_the_floor_sees_today_s_question` and
`test_a_qualifying_account_gets_the_third_answer_and_its_own_key`.

R7. `_through_pr()` reads `[git] land` at `refs/heads/<base>`, never at the bare branch name, so a tag
with the base branch's name can't decide the route. Check:
`tests/test_pull_request.py::test_a_tag_named_as_the_base_branch_never_decides_the_route`. In that
test, a tag `main` on a commit whose config says `local` sits beside a branch `main` that says `pr`,
and close goes the pull-request way.

R8. The role is read in the run itself, with a timeout, and never taken from `--check`, a cache or
`status`. A `--way direct` run whose own read doesn't qualify refuses before it writes anything.
Check: `test_the_run_reads_the_role_again`. In it, the fake `gh` says `admin` to `--check` and `read`
to the run. The run exits 1 and leaves no `PROPOSALS` entry, no new ref and the remote unchanged.

R9. `sdlc.py close <NNN> --way direct --approved <key>` refuses, with nothing written, in each of
these cases:
- the base branch's `land` isn't `pr`;
- the answer isn't offered (R5);
- the change has a `PROPOSALS` entry;
- `--approved` is missing or isn't `direct.approves`, the propose key `approves` included;
- `--unrecorded` is given too.

`--way` takes `pr` (today's default) or `direct`. Check: `test_way_direct_refuses_what_no_yes_named`,
one case per bullet.

R10. Before anything is written, a direct landing refuses:
- a local base branch ahead of the remote's, in `_local_ahead()`'s words;
- a change whose commit doesn't hold the remote's base tip (behind). This refusal names its two ways
  on: ship it again on the new base, or answer `yes` to propose it.
- everything `_proposal_refusals()` refuses except the repo's merge settings and a teammate's fold:
  an open deploy, a branch carrying another change, the output checks' gaps, an issue the change
  wasn't numbered from, and the register plan's refusals.

It never rebases. Check: `test_a_change_behind_the_remote_is_refused_and_never_rebased`, which
asserts the change's branch, its worktree's `HEAD` and the remote are unchanged, and
`test_a_local_base_ahead_is_refused`.

R11. A direct landing runs in this order, and nothing local moves before the push:
1. Fetch the remote's base.
2. Under `_main_lock()`, build the `Close` commit with `git commit-tree` on the change's commit,
   moving no branch, index or checkout. It holds what a pull request's `Close` holds (the folder
   removed, a file register's edits, the measured trailers, `Sdlc-Base: <remote tip>`). It also holds
   the `Closes #N` lines for the change's issue and its `closes:` line, and, last,
   `Sdlc-LandedVia: way=direct`.
3. Record the choice in the change's `PROPOSALS` entry as `direct: <Close sha>`, with the commands
   the yes `approved`.
4. With the lock free, push that commit unforced as exactly `<Close sha>:refs/heads/<base>` to
   `release.remote`, whatever `[git] push` says.
5. Only after that push succeeds, finish locally (R15).

Check: `test_a_direct_landing_pushes_first_then_finishes`. After it, the remote's base and the local
base are both the `Close`, the folder is gone, the fake `gh` saw the issue archived, the worktree
and branch are gone, and `done` lists `push base` before `merge`. A stand-in for `_push()` records
that the local base, the change's branch and the issue were untouched when it ran.

R12. A refused push exits 1, and its refusal quotes what git printed, which holds GitHub's words. It
names the two ways on: `/sdlc:close <NNN>` again, or `yes` to propose it. The refusal can come from
the remote moving after the fetch or from a hook or ruleset. Either way, the local base, the
change's branch and worktree, its folder, the register and its issue are as before. So is the
remote's base. There is no `PROPOSALS` entry, and no ref the run wrote remains. Check:
`test_a_refused_push_changes_nothing_here_or_there`, parametrized over a commit pushed to the remote
after the fetch and a `pre-receive` hook that rejects.

R13. When git reports the push failed, close reads the remote's base again before forgetting
anything:
- if the remote holds the `Close`, it goes on to finish;
- if it doesn't, it is R12;
- if the remote can't be read, it keeps the record and refuses, saying that closing again settles
  it.

Check: `test_a_push_reported_failed_that_landed_still_finishes`, with a stand-in `_push()` that
pushes and then returns an error, and `test_an_unreadable_remote_after_a_failed_push_keeps_the_record`.

R14. `run_records.PROPOSAL_LIFECYCLE` declares a `direct` state, with the moves `(None, "direct",
"close")` and `("direct", None, "close")`. `proposal_state()` returns `direct` for an entry holding
`direct`, before it reads `number`. A rerun with a direct record reads the remote afresh:
- if the remote's base holds the recorded `Close`, the rerun finishes it, asking nothing while the
  deploy and cleanup are the ones the yes named (`_agreed()`);
- otherwise it forgets the record and refuses with "nothing landed: close again", so the next
  `--check` asks afresh.

Check: `tests/test_proposal_lifecycle.py`'s table tests, plus
`test_a_stop_between_the_push_and_the_finish_resumes_as_direct`, where a stand-in makes the first
finish step fail and the rerun finishes, and `test_a_direct_record_the_remote_lacks_is_forgotten`.

R15. The local finish runs these steps under `_main_lock()` from the first:
1. Fast-forward the local base to the remote's (`merge --ff-only`).
2. Verify that the `Close` sits on the base's first-parent line, with the change's commits right
   before it.
3. Where the register is on GitHub issues, write it (`_step_register()`).
4. Archive.
5. Record the landing, deploy noted (`_step_record_landing()`).
6. Remove the worktree, then delete the branch, without force.
7. Run the deploy and cleanup the yes named, read from the base before the change (`_plans()`).

It pushes and commits nothing, and leaves `PROPOSALS` without the entry. A fast-forward git refuses
leaves the record, and a rerun goes on. Check: `test_the_finish_moves_nothing_it_can_t_take_back`,
in which a commit made on the local base between the push and the finish is refused at the
fast-forward, then the record is kept and nothing is lost.

R16. Both handoff argv builders, `cmd_close()`'s to main's script and `_same_run()`'s to the merged
script, carry `--way direct` when the run has it. Check:
`test_way_direct_survives_both_handoffs`.

R17. Readers of the record treat a direct entry correctly:
- `proposal_said()`, which `status` and the board both use, says a change with a direct record is
  landing directly and that `/sdlc:close <NNN>` finishes it.
- `sdlc.py drop` refuses such a change (`_undroppable()`).
- `proposed_entry()` still refuses a `Close` whose `Sdlc-LandedVia` isn't `way=pr`, so `sdlc.py
  checkout` never adopts a direct one.

Check: `test_status_says_a_direct_landing_waits_on_close`, `test_a_change_landing_directly_can_t_be_dropped`
and `tests/test_checkout.py`'s refusal cases with a `way=direct` row.

R18. Once landed, a direct change reads as landed:
- `closed_changes()` and release's `unreleased()` list it;
- `_change_base()` takes its `Sdlc-Base:` as where it starts;
- `metrics.parse_trailers()` reads `landedvia == {"way": "direct"}`;
- `retro.pull_requests()` doesn't count it.

Check: `test_a_direct_landing_is_landed_to_release_and_retro`.

R19. `_push()`'s callers are exactly `cmd_publish`, `_step_push`, `cmd_release`, `_push_tags` and the
one direct-landing push function. That function has one caller, and its destination is always
`refs/heads/<base>`. Check: `tests/test_skills.py::test_only_the_named_steps_push`, with its sets and
docstring updated.

R20. The close skill offers the third answer. When `direct.offered` is true, `pull-request.md` tells
the WAIT to ask the three answers:
- `yes`, with `preview`;
- `yes, land it directly`, with `direct.preview`;
- `no`.

`yes, land it directly` runs `sdlc.py close <NNN> --way direct --approved <direct.approves>`. Step 4
says what a direct landing reports, and a refused push's two ways on. Check: `checks.md` section
*The close skill offers the direct answer*. The `tests/test_skills.py` WAIT tests stay green.

R21. The docs say what changed:
- REFERENCE.md's *Landing through a pull request* documents `[git] direct`: its values, that it is
  read from the base branch, that it only decides who is offered the answer, that GitHub's reply to
  the push is the authority and the key no boundary, and that a ruleset stays optional. It also
  documents the direct landing and `Sdlc-LandedVia: way=direct`.
- `metrics.py`'s docstring and FEATURES.md's `Sdlc-LandedVia` entry name `way=direct`.
- AGENTS.md's *Only the named steps push* and *Landing through a pull request* name the new push.
- CONTRIBUTING.md's *Writing a tracker* names the optional `permission()`.

Check: `checks.md` section *The docs name the direct landing*.

## Design

**What I took as given, checked in the code.**
- `_pr_commit()` builds a `Close` with `commit-tree` and moves nothing (`scripts/closing.py`).
- `_push()` takes any refspec, is never forced, and never prompts.
- `_local_ahead()` and `_read_base()` already fetch and refuse for the pull-request path.
- A change with a `PROPOSALS` entry always goes through `_close_pr()` (`_through_pr()`).
- `pr` already needs the GitHub tracker and GitHub's numbering (`_tracker_refusals()`).
- `metrics.parse_trailers()` reads any `Sdlc-LandedVia` fields generically.
- `_change_base()` counts back only for `way=pr`, and otherwise uses `Sdlc-Base:`, which for a
  direct landing is the change's real base.

**The key and the offer** (`sdlc.py`, `closing.py`). `DEFAULTS["git"]["direct"] = None`. It is checked
in `_apply_config()` the way `git.push` is (a warning, then ignored). A rank tuple `read, triage,
write, maintain, admin` decides the floor. In `_close_pr()`, once `_read_base()` has set `c.tip`, and
only while `c.entry is None`, a new `_direct_offer(c)` does three things:
- reads the key with `_config_at()` at `c.tip` when held, else `refs/heads/<base>`;
- asks `sdlc.tracker(...).permission(ROLE_TIMEOUT)` (10 seconds) when the tracker has the method;
- sets `c.direct = {floor, role, offered, why}`.

`--check` calls it the same way. `_check_pr()` adds `direct` to the report when the key is set. When
it's offered, `_question(c, "propose")` gains the direct clause and the three answers, and
`_commands_key()` takes the way, so `direct.approves` can never equal `approves`. `direct.preview` is
built from `_base_moves()` and the commits `c.tip..<change>`, the coming `Close` first.

**The landing** (`closing.py`). `cmd_close()` and the `close` subcommand take `--way`.
`_close_pr()`, with state `None` and `--way direct`, calls `_land_direct(c)` instead of
`_propose(c)`. `_land_direct()`:
1. checks R8–R10 (the role read again, the key from the yes, ahead, behind, then
   `_proposal_refusals()`'s other checks);
2. under the lock, checks the open deploys again and `_step_verify()`, then calls
   `_pr_commit(c, commit, again=False)`. `_pr_commit()` gains a way, written into `Sdlc-LandedVia`,
   and the closing lines, from the tracker's `closing()` for the change's number and its `closes:`
   line, as `_pr_text()` gathers them;
3. saves `direct`, `commit`, `commits`, `base` and `approved` with `_save()`;
4. lets the lock go and calls the one new push function, which calls
   `_push(main, remote, f"{close}:refs/heads/{trunk}")`.

On an error it fetches the base again (R13) and either finishes, or forgets the entry with
`_forget_proposal()` and refuses with git's words (R12), or keeps it and refuses. On success it
writes `BASE_REF` to the remote tip it built on and runs `_finish_direct(c)`. The start ref is
written only then, so a refused push leaves no ref.

`_finish_direct()` is `_finish()`'s frame with its own steps (R15). Its `merge` is `_move_base()`
to a freshly fetched tip. Its `verify` checks that the recorded `Close` is on the tip's
first-parent line with `commits` of the change's own right before it. The other steps are the
existing `_step_register`, `_step_archive`, `_step_record_landing`, `_step_remove_worktree` and
`_step_delete_branch`. `_run_close_steps()` runs them, so the own-repo handoff after the merge and
the lock's hold work as they do today. `report["push"]` says `pushed directly`, and the report gains
`way: "direct"`.

**The record and its readers** (`run_records.py`, `sdlc.py`). The direct mark is a `direct` field in the
change's existing `PROPOSALS` entry, with no `number`, `url` or `pushed`. So `pr_reading`, which reads
only entries with a `number`, and `remote_proposals()`, which compares `pushed`, ignore it.
`_through_pr()` still routes a rerun to `_close_pr()`. `PROPOSAL_LIFECYCLE` declares `direct` and
its two moves. `proposal_state()`, `proposal_said()` and `_undroppable()` each gain the one case. A
direct `Close` never goes to the change's own remote branch, and `proposed_entry()` already refuses
`way` ≠ `pr`. So `sdlc.py checkout` on another machine has nothing to adopt. There the change simply
shows up on the base branch once pulled.

**The tracker** (`trackers/github.py`). `permission()` sits beside `land_facts()`. It goes through
`_read()`, so a timeout or a failure is `None` with `why`. The module docstring and CONTRIBUTING's
*Writing a tracker* name it as optional.

**The skill.** Only `pull-request.md` and one line of `SKILL.md`'s Step 2 change: the third option
and its preview, the run with `--way direct`, and the report. The existing `Bash(... sdlc.py close
*)` rule covers the new command.

**The nit.** In `_through_pr()`, `_config_at(main, ... else trunk)` becomes `f"refs/heads/{trunk}"`,
matching `_land_unread()` beside it. The new key's read uses the same form.

**Boundaries.**
- Always: read the remote before writing, push first and finish after, record before the push,
  refuse rather than rebase or force, and say GitHub's words on a refusal.
- Ask first: every direct landing, by the close question's own answer and key. No earlier yes covers
  one, and a proposed change is never switched to direct.
- Never: a direct way for release, the retrospective, setup, the register move, drops or the
  factory's train (seed 2026-12-30-8), all of which stay on the pull-request path. Never a forced
  push or a push of any ref but the base, never reading a ruleset's bypass list, never a setup
  question for the key, and never an offline mode. Autopilot and a factory landing never pass
  `--way direct`, so they always propose.

## Contracts touched

- **Only the named steps push (this changes, and needs the person's yes).** Today `_push()` is
  called by close only through `_push_plan()`, so only when `git.push` names close. The direct
  landing adds a caller that pushes the base branch whatever `git.push` says, as the intent decides
  (*Constraints*). It stays inside the rest of the rule: never forced, no prompt, the base branch
  alone, behind the close question's own answer, which says so in words. AGENTS.md's bullet,
  `_push()`'s docstring, `closing.py`'s module docstring and `test_only_the_named_steps_push` change
  in this change (R19, R21).
- **Landing through a pull request.** The plugin still never merges, approves or reviews a pull
  request. A change already proposed still finishes through it, because the offer needs `c.entry is
  None`. AGENTS.md's paragraph gains one sentence naming the direct way and its record.
- **Closing.** Every git step is one git refuses when something would be lost: an unforced push,
  `merge --ff-only`, `worktree remove` without force, and `branch -d`. A rerun resumes from the
  record, which the remote's content decides (R13, R14). The lock covers the `Close` commit and the
  record. Unlike a local close, it is free during the push, so no other close waits on the network.
  A `File` commit that lands on the local base in that window makes the fast-forward refuse, and
  `_local_ahead()` then names it. Nothing is lost.
- **Mechanism vs. policy, and a change can't turn on its own.** The key is read only through
  `load_config`'s `_config_at()`, at the base branch. The factory's `CLOSE_KEYS` shows a change that
  sets it (R2, R3).
- **Trackers.** Core reads the role through the tracker's optional method and never calls `gh`.
- **The lifecycle tables.** The new state and its moves are declared in `PROPOSAL_LIFECYCLE`, and
  nothing lists them inline.
- **Metrics.** `Sdlc-LandedVia` is extended with `way=direct`, never redefined. `way=pr`'s meaning
  and its readers stay as they are.
- **Output checks.** `_output_refusals()` runs before anything is written, as for a proposal.
- **Every WAIT's dialog and preview.** Close keeps one WAIT, now with three answers (within 2–4),
  and each yes carries its own preview from the script.
- **`git.base`.** No git call names `main`, and every destination is built from `trunk`.
- **Writes before a WAIT, and the six state writes.** None are added. `--check` only reads, the role
  included. The `PROPOSALS` entry is written after the yes, as close's record already is.
- **Windows.** The new `gh` call goes through `_gh()`, the push through `_push()` (UTF-8, no shell),
  and paths through `as_posix()` where git's output is compared.
- **Nothing public names the agent.** The `Close` message is `_close_message()`'s, with `Sdlc-*`
  trailers only.

## Alternatives rejected

- **A third `[git] land` value.** The person ruled it out: the mix lives inside `pr`.
- **Reusing the local close for the direct way.** It archives the issue and removes the worktree and
  branch before it pushes (`_close_steps()`), and none of that can be undone when the remote refuses.
- **Rebasing a change that is behind.** Ship's gate and review ran on the old base, and nothing reruns
  them. The pull-request path can rebase because GitHub's rules and CI run again on the pushed
  branch, and a direct push has neither.
- **Fast-forwarding the local base before the push.** The design notes recommended it. The intent
  says nothing local moves before the push, and the intent wins. The fast-forward happens in the
  finish, which also brings whatever else the remote holds.
- **Plain `yes` meaning direct for a qualifying account.** The person chose plain `yes` to propose
  for everyone. Direct is the extra answer, so an owner wanting a review needs no other step.
- **Making the key a boundary**, by refusing every push the role doesn't allow or reading a
  ruleset's bypass list. GitHub already decides, and its refusal is reported like any other. A second
  authority in the plugin could only disagree with it.
- **Taking the role from `--check`, a cache or `status`.** A role can change between the question and
  the run. A cache would let a stale reading offer what GitHub now refuses.
- **A separate record file for the direct mark.** `status`, the board, `drop` and close's own routing
  all read `PROPOSALS` already. A second file would need each of them to learn it, and a rerun
  wouldn't reach `_close_pr()` without another check in `_through_pr()`.
- **Letting `[git] push` govern the direct push.** A direct landing is the push. Leaving it to
  `git.push` would let a run "land directly" with nothing reaching the remote, which is what
  `land = "local"` already is.
- **The subtraction: keep `land = "local"` and have non-owners open pull requests by hand.** Non-owners
  would lose close's proposal, its fold of a teammate's commits, and its counted shape. Every owner
  landing would also skip the remote read that this design adds.
- **`commits=<n>` on `way=direct`.** A direct `Close` sits right on its `Sdlc-Base:`, so nothing has to
  count back. The intent names the line as `way=direct`.

## Verification

- `./check.sh` is green: ruff, the format check, the static tests, pytest across the cores, and
  `claude plugin validate --strict`.
- `uv run --group dev pytest -q tests/test_direct_landing.py tests/test_pull_request.py
  tests/test_proposal_lifecycle.py tests/test_checkout.py tests/test_config_resolution.py
  tests/test_archive.py tests/test_skills.py tests/test_modules.py` passes, and the new tests are
  collected (a run with zero new tests is a failure).
- `uv run --group dev pytest -q -m portable` passes, as CI's Windows job runs it.
- `checks.md`'s two sections exit 0 through `accept`.
- The person's: one read of `gh repo view --json viewerPermission` signed in to an organisation repo
  through a custom role, to settle whether the five values cover it (intent, *Open questions*). Until
  then, an unknown value is never offered.
- The person's: one direct landing against a real GitHub repo, once with no ruleset (it lands and
  finishes) and once with a ruleset that refuses the push (GitHub's words shown, nothing changed,
  both ways on named). This is a manual pass against a live service, so it is never a requirement's
  check.

