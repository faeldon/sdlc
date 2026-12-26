# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-12-23-21] [idea] Handback prints the facts for landing now or with others

At handback (`stage NNN test`, and a patch round's `done`), print the facts that *Landing now, or
waiting* in `skills/status/factory.md` weighs: the other changes within a step of ready and their
steps, overlaps with them, the measured landing-gate time and the machine's load. Today the handback
prints only the run's cost, so the land-now, land-together or wait call is easy to skip. Seen
2026-12-23, when 539's patch round finished and was reported ready alone while 541 was minutes from
READY. Seed 2026-12-26-8 adds ready changes to a train already under way; this one comes earlier,
at handback, before any train begins.
Theme: landing
Raised 2026-12-23.

## [2026-12-24-4] [idea] Make plan.md the builder's choice at Tier 2

A Tier 2 change must have a `plan.md` (`TIER_ARTIFACTS`), which under the factory the builder
writes and no person reads before it builds. Requiring the file dictates how the builder organises
its work. Make it optional for a factory build, kept where the builder writes one, with vet and the
board reading its absence as sound; the spec stays required. It changes what a Tier 2 needs, so it
is a Tier 2 change itself.
After: 2026-12-24-3
Theme: simplification
Raised by the retrospective of 2026-12-24.

## [2026-12-24-5] [idea] Weigh factory.py agent against Claude Code's background sessions

`factory.py agent` starts every agent as a headless claude session, files its reply and keeps its
session for resuming. Claude Code now offers background sessions, `claude agents` and messages
between sessions, which may do part of that. Evaluate which parts a built-in covers and which are
guards to keep (the vouched records, the HEAD check, the machine slots). No snapshot of Claude
Code's built-ins was taken this window, so take one with `sdlc.py harness --probe` first. An
evaluation, never a swap.
After: 2026-12-23-23
Theme: simplification
Raised by the retrospective of 2026-12-24.

## [2026-12-24-21] [idea] Move a repo's register to GitHub issues in one approved step

A command, `sdlc.py register --to github`, behind one yes listing every entry: each open entry filed
as an issue through the issues backend, keeping its dated id in its entry marker, so no `After:`,
`Groups:` or `idea:` line needs rewriting and `REGISTER_SENDS` keeps a rerun from filing twice;
then `inbox.md` taken out of the tree and `[register] backend` set to `issues` in the same change.
Today `status` and `vet` name this seed when `inbox.md` is left over.
After: 2026-12-24-18
Theme: register
Raised 2026-12-24.

## [2026-12-24-23] [idea] Landing through pull requests requires the issue register, and pr-check covers a switch from solo

A repo that starts solo and later turns on `land = "pr"` is the common path. `pr-check` adds two
checks: the register is on issues (or it names `sdlc.py register --to github`, 2026-12-24-21, which
moves it), and GitHub's next issue number is above every change number history used, since
`ids_from: github` numbers changes by issue. The factory's refusal of pull-request mode, which this
once named, is gone since 555.
After: 2026-12-24-21
Theme: landing
Raised 2026-12-24.

## [2026-12-24-25] [idea] Setup asks whether changes land through pull requests

Today setup never asks about `[git] land`: a first setup only mentions it in its report, and a repo already set up stops before any question, so a host on the GitHub tracker updating to the release with pull-request support is never told it exists. Setup should ask it, beside attribution, on a first setup and once on an update, for a repo on the GitHub tracker: an unset `git.land` there makes `readiness` incomplete, so an updating host's setup nudge shows. The question shows facts the script reads through the tracker as its evidence, whether the base branch is protected and requires pull requests, whether an org owns the repo, and how many people pushed to the base branch lately (none on a new repo), and recommends `pr` only when they point that way. It runs `pr-check` before a yes, and the answer is written either way, `land = "local"` included, so it is asked once. On a first setup a yes starts the register on issues, with nothing to move; on an update it covers 2026-12-24-23's switch.
After: 2026-12-24-23
Theme: landing
Raised 2026-12-24.

## [2026-12-24-30] [idea] The factory tunes its own settings from what its runs show

`/sdlc-factory:tune`: `factory.py tune` prints the factory's settings in `.sdlc/factory.toml`
(slots, reviewers, rounds, light depth, models, efforts) beside its runs' figures, reading the
core's through its copies, with the same short prompt and the same three outlets as `/sdlc:setup
tune`. `round_check` and `land_rest` are core `[commands]` keys, which `sdlc.py tune` covers since
561.
Theme: machine
Raised 2026-12-24.

## [2026-12-25-7] [idea] The builder writes a comment only where the code can't say it

The builder writes a comment only where the code can't say it, and the code reviewer asks for any
other one to be removed. Allowed: an external reference (a URL, an upstream bug), a constraint the
code can't show (platform, performance, an invariant held elsewhere), or a pointer to the
requirement that sets it (490 R1). Not allowed: restating the code or a docstring, history or
narration, or a shortcut's justification, which is a DECISION or a note instead. The code
reviewer's CHANGE line sends an unneeded comment back to rework, so it is removed in the change,
never filed. Only what a change adds is judged. This is a prescription because no tool can judge
whether a comment is needed: a grep for excuse wording found 1 hit in the repo, a false positive.
Seen 2026-12-25: the last 20 landed changes added 315 comment lines, 17% of them citing a change,
a requirement or a URL.
Theme: simplification
Raised 2026-12-25.

## [2026-12-26-7] [idea] A marshal agent plans the landing train and rules on its patch rounds

A read-only `marshal` agent, its own role, plans the stack's order at `train --begin` and rules on
every patch round past the first, on a loop the records show, and before a resolution is patched
again: CONTINUE, PUT BACK <change> or STOP. `train --run` checks its plan before taking any step.
Its goal is to land what can land on the yes's terms and put back what can't.
After: 2026-12-26-5
Theme: landing
Raised 2026-12-26.

## [2026-12-26-8] [idea] The marshal adds ready changes with no signal to a train under way

The marshal's plan may add a change that became ready mid-landing, but only one with no signal,
which would have landed without asking; one with a signal is proposed for the next landing.
`train --run` checks it against dependencies, the batch limit and the signals.
After: 2026-12-26-7
Theme: landing
Raised 2026-12-26.

## [2026-12-26-11] [idea] Grilling marks a question that needs a spike, and the build offers it

Grilling gains one outcome: an open question it marks "needs a spike", with what would settle it.
/sdlc-factory:build on a seed whose notes hold an unanswered one offers the spike before drafting
the spec, and the build question names the spike's findings when there are some, so the yes sees
them. A feasibility question, one whose answer decides whether to file at all, is spiked during
the idea phase instead.
After: 2026-12-26-10
Theme: spike
Raised 2026-12-26.

## [2026-12-26-15] [idea] Groom the register: refresh, retire and group seeds against the code as it is now

`/sdlc:idea --groom` reads each open seed against the code as it stands and proposes, behind one
approval, which to reword (names and lines that moved, work a landed change already did), which to
retire (superseded, stale, duplicate) and which to retag, and which to build together, as
`/sdlc-factory:build <ids>` groups by the files they share. Status says `Groom due` once enough
changes have landed since the last groom and seeds name code that has changed since they were
filed. Old seeds drift as the code changes, and re-checking them by hand is slow.
Theme: register
Raised 2026-12-26.

## [2026-12-26-17] [idea] Warn before the remote gate's Actions budget runs out, and ask to raise it

When the private mirror's Actions budget is spent, GitHub refuses every remote gate and each
falls back to a full local run until the month resets. Nothing warns before that cliff: on
2026-12-26 it was found only by a local gate running. Have the remote gate forecast, from the
budget, this month's usage and the gates actually run, when the budget runs out, and signal a
fixed line when that is within a few days, which the person sees with the amount to raise it by.
The person raises it; nothing changes a budget unasked.
Theme: machine
Raised 2026-12-26.

## [2026-12-26-19] [bug] Agents may use only 6 of 18 slots, held back for a local gate that now runs remotely, and status hides it

Agent steps may lock only the slots a local gate leaves (`slot_range()`: the top
`slots - gate_weight + 1`, with a gate weighing three quarters of the pool), 6 of 18 here. Round
and landing gates now run on GitHub and hold one local core, so 12 slots sit idle while agents
queue: on 2026-12-26 581's reviewers waited up to 108 s at CPU 0.2×. `status` and the board say
"6 of 18 slots in use (agent 6)", which reads as free while the agents' room is full, so the
"slots full" wait looks false. The agents' room should follow how gates run, and the machine line
should show it (`agents 6 of 6`).

Severity: med
Paths: scripts/run_records.py, plugins/factory/scripts/machine_pool.py, scripts/sdlc.py, scripts/board.html
Theme: machine

## [2026-12-26-20] [nit] `_spike_row()` puts the last 200 characters of the `sdlc.py` output into `why` when `branch-figures` fails.

Raised by the code review of 584-spike-on-a-seed, round 1: plugins/factory/scripts/factory.py:14190: `_spike_row()` puts the last 200 characters of the `sdlc.py` output into `why` when `branch-figures` fails. R12 says a row holds names and numbers only. That text could carry a path or a stack-trace fragment. A fixed phrase such as "branch-figures failed" would keep the row clean.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 584-spike-on-a-seed (correctness)

## [2026-12-26-21] [nit] rebuild the branch and worktree from the seed id rather than reading them back from `state.json`

Raised by the security review of 584-spike-on-a-seed, round 1: plugins/factory/scripts/factory.py:14347: rebuild the branch and worktree from the seed id rather than reading them back from `state.json`

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 584-spike-on-a-seed (contract)

## [2026-12-26-23] [nit] check whether `_post_once()`'s `there()` skip is reachable, and remove it if not

Left undone by 587-pin-what-no-test-proves, filed as a nit when it landed: `register_github._post_once()` (triage's verdict comment) keeps its own `sending` skip, `there()`, which reads `verdicts(home)`, a read of its own, not `plan()`'s view. 587 looked only at `_Run.once()`; whether `there()` can ever find what a lagging listing hides is unchecked.
See .sdlc/work/587-pin-what-no-test-proves/notes.md in its commit.

Theme: robustness
Paths: scripts/register_github.py
Cost: S
Value: low
Raised by: 587-pin-what-no-test-proves

## [2026-12-26-25] [idea] patch-mend for a train round's unreadable arbiter verified.md

Left undone by 581-landing-yes-covers-patch-rounds, carried forward when it landed: A train round whose arbiter writes a `verified.md` the script can't read stops the train (`cause` `patch`) rather than mending it once, as a landing round's `mend` does. A `patch-mend` for the arbiter's own reply would keep the train going.
See .sdlc/work/581-landing-yes-covers-patch-rounds/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-26] [idea] move the land skill's commit-bullet dispositions to a side file

Left undone by 581-landing-yes-covers-patch-rounds, carried forward when it landed: The land skill sits at 32,992 of its 33,000 bytes: the next addition to Step 3 needs another side file, or the `commit` bullet's disposition list moved to one.
See .sdlc/work/581-landing-yes-covers-patch-rounds/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-27] [nit] D1 has the put-back carry each done round's own diff, while spec R15 says "from the first train round's `BASE-TREE` to the stacked tip".

Raised by the code review of 581-landing-yes-covers-patch-rounds, round 2: plugins/factory/scripts/train.py:451: D1 has the put-back carry each done round's own diff, while spec R15 says "from the first train round's `BASE-TREE` to the stacked tip". This is still an open default. Tick D1, or amend the spec when the change lands.

Theme: docs
Paths: plugins/factory/scripts/train.py
Cost: S
Value: med
Raised by: 581-landing-yes-covers-patch-rounds (correctness)

## [2026-12-26-33] [nit] add a test saying whether a patch gate may run `round_remote`

Left undone by 605-tests-moved-past-and-phrase-greps, filed as a nit when it landed: `tests/test_patch_round.py`: a patch round's gate on `round_check` now has scope `round`, and `_gate_step` tries `round_remote` first (`REMOTE_PAIRS["round"]`, added after the file was last touched). `test_a_patch_gate_never_runs_land_remote` checks only `land_remote`; no test says whether a patch gate may run `round_remote`.
See .sdlc/work/605-tests-moved-past-and-phrase-greps/notes.md in its commit.

Theme: tests
Paths: tests/test_patch_round.py
Cost: S
Value: med
Raised by: 605-tests-moved-past-and-phrase-greps

## [2026-12-26-34] [nit] exercise `_shell()` as `PowerShell` in the shell-edit test

Left undone by 605-tests-moved-past-and-phrase-greps, filed as a nit when it landed: `tests/test_metrics.py::test_a_shell_edit_is_known_by_its_command` says a `PowerShell` edit is known by its cmdlets, but calls `_shell()` only as `Bash`; the code applies `PS_WRITES` to any tool, so a PowerShell call is never exercised.
See .sdlc/work/605-tests-moved-past-and-phrase-greps/notes.md in its commit.

Theme: tests
Paths: tests/test_metrics.py
Cost: S
Value: low
Raised by: 605-tests-moved-past-and-phrase-greps

## [2026-12-26-35] [nit] explain `sdlc.py`'s `_GIT_MEMO` in its own `EXEMPT` entry

Left undone by 605-tests-moved-past-and-phrase-greps, filed as a nit when it landed: `tests/in_process.py`: `EXEMPT["_GIT_MEMO"]` explains `factory.py`'s memo, and covers `sdlc.py`'s own `_GIT_MEMO` only because the names match.
See .sdlc/work/605-tests-moved-past-and-phrase-greps/notes.md in its commit.

Theme: tests
Paths: tests/in_process.py
Cost: S
Value: low
Raised by: 605-tests-moved-past-and-phrase-greps

## [2026-12-26-36] [nit] assert the deploy record's why when its lock can't be taken

Left undone by 605-tests-moved-past-and-phrase-greps, filed as a nit when it landed: No test asserts the deploy record's why "its lock couldn't be taken" (`closing.py`'s `_note_deploying` path); the lifecycle test reaches it only as a state.
See .sdlc/work/605-tests-moved-past-and-phrase-greps/notes.md in its commit.

Theme: tests
Paths: tests/test_deploy.py, scripts/closing.py
Cost: S
Value: med
Raised by: 605-tests-moved-past-and-phrase-greps

## [2026-12-26-37] [idea] A landing train patches independent faults at the same time

When two live changes each have a fault the train can prove without a bisect (596's R24), and their
patch rounds touch no path in common, open both rounds at once, each on its own stacked tree, then
amend in order and gate the tip once. The later round builds against the earlier change before its
patch, so a conflict at the restack, or a red tip that still holds either fault's evidence, falls
back to running the later round again on the new stack, one at a time as today: the worst case
costs one wasted round. In the 585/590/594 train this would have saved about 33 minutes.
After: 2026-12-26-7
Theme: landing
Raised 2026-12-26.

## [2026-12-26-30] [idea] Send the GitHub tracker's bodies as bytes so a filer's `\r\n` survives on Windows

Left undone by 585-triage-adopts-the-filed-issue, carried forward when it landed: `trackers/github.py`'s `_gh()` sends a body through text-mode stdin, which on Windows turns each `\n` into `\r\n`. A filer's body written in GitHub's web form already holds `\r\n`, so on a Windows machine `adopt()`'s splice and `sync()`'s kept text would reach GitHub as `\r\r\n`, not byte for byte (R7, R8). Before this change, no body the tracker sent held a filer's text. Sending stdin as bytes (`input=body.encode("utf-8")`, no `encoding=`) in `_gh()` would close it, for every body the tracker sends.
See .sdlc/work/585-triage-adopts-the-filed-issue/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-31] [nit] `issue_drop()` takes an overflow `intent.md` comment from any author; keep only `authorAssociation` in `TRUSTED`, as `history_of()` and `view()` do

Raised by the security review of 590-retro-reads-the-issue-register, round 1: scripts/sdlc.py:9512: `issue_drop()` takes an overflow `intent.md` comment from any author; keep only `authorAssociation` in `TRUSTED`, as `history_of()` and `view()` do

Theme: robustness
Paths: scripts/sdlc.py
Cost: S
Value: med
Raised by: 590-retro-reads-the-issue-register (contract)

## [2026-12-26-32] [nit] read each pushed file's committed content (`git cat-file blob HEAD:<path>`) rather than the working tree, so symlinks are checked by their target text and a dirty tree can't hide a hit

Raised by the security review of 594-landing-scans-every-pushed-file, round 1: plugins/factory/scripts/train.py:1430: read each pushed file's committed content (`git cat-file blob HEAD:<path>`) rather than the working tree, so symlinks are checked by their target text and a dirty tree can't hide a hit

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: M
Value: med
Raised by: 594-landing-scans-every-pushed-file (contract)

## [2026-12-26-38] [nit] command-run stops a call whose eval word shlex can't split
cmd_command_run() calls tool_command() for every Bash call told a stage file, which raises ValueError on an eval word shlex can't close (an ANSI-C $'…' quote), so the agent's command never runs; call it only once a capture would follow.
Theme: evidence
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: low
Raised by: 607-piped-runs-count-as-evidence (correctness)

## [2026-12-26-39] [nit] A run that wrote no stage line can take another run's line
staged_calls() hands out readable lines in order, so a run errexit stopped before its capture, or one that left only its key, can take the next run's line, or a sub-agent's, when the exits agree, and a whole-pipe citation of the later run passes on a red producer.
Theme: evidence
Paths: plugins/factory/scripts/evidence.py
Cost: M
Value: low
Raised by: 607-piped-runs-count-as-evidence (correctness)

## [2026-12-26-40] [nit] A hook-refused call still costs its rerun the stage line
staged_calls() leaves only _refused() calls out of `want`; a call a PreToolUse hook refused never reached command-run either, so leave _hook_refused() calls out too.
Theme: evidence
Paths: plugins/factory/scripts/evidence.py
Cost: S
Value: low
Raised by: 607-piped-runs-count-as-evidence (correctness)

## [2026-12-26-41] [nit] READING_RE misses set -e -v and shopt -o verbose
READING_RE reads only the first option word after `set`, so `set -e -v`, `set -x -v`, `set -euo pipefail -o verbose` and `shopt -o -s verbose` still get a capture bash echoes to stderr.
Theme: evidence
Paths: plugins/factory/scripts/evidence.py
Cost: S
Value: low
Raised by: 607-piped-runs-count-as-evidence (correctness)

## [2026-12-26-42] [bug] An untold piped run can let a red producer pass
Found by the review of 607-piped-runs-count-as-evidence. _expected_run() lets an earlier told green outrank a later untold `pytest -q 2>&1 | tail -5`, and a cited pipe before `&&` is judged by its last stage.
Severity: med
Paths: plugins/factory/scripts/evidence.py

## [2026-12-26-43] [idea] Decode `_git()`'s stderr leniently so a non-UTF-8 path in a git error can't raise

Left undone by 593-release-paths-round-trip, carried forward when it landed: `_git()` decodes git's stderr strictly too, though it discards it: any `_git()` call whose git error names a path with bytes that aren't UTF-8 raises. 593 moved only the release's calls that hand such names back (`_put_back()`'s reset and checkout) to `_git_err()`.
See .sdlc/work/593-release-paths-round-trip/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-44] [idea] Make `closing._handoff()` print a child's JSON through `_json_text()` so a surrogate can't raise

Left undone by 593-release-paths-round-trip, carried forward when it landed: `closing._handoff()` reparses a child's JSON and prints it with `json.dumps(…, ensure_ascii=False)`: a surrogate in it would raise there. Close reads no such names today.
See .sdlc/work/593-release-paths-round-trip/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-45] [idea] Run the release's add, reset and checkout with `--literal-pathspecs` so a glob-named file can't pull in ignored files

Left undone by 593-release-paths-round-trip, carried forward when it landed: pre-existing: scripts/closing.py:4086: a proposed release's `add -f -- *report["files"]` reads each name as a pathspec, not a literal path. The local release's `git add` (scripts/sdlc.py:11019) and `_put_back()`'s `reset` and `checkout` (scripts/sdlc.py:10543–10545) do the same. A tracked file named `*` or `[ab]` that `after_bump` or `prepare` changes therefore matches other files too. I tried it in a scratch repo: with a tracked file named `*`, `read-tree HEAD` and then `add -f -- '*'` in a separate index also staged an ignored `secret.env`. The `swept` check compares only against `report["files"]`, so it wouldn't catch that file, and the release commit would push it to the remote. Fix: run these calls with `--literal-pathspecs` (or `GIT_LITERAL_PATHSPECS=1` in their env), as closing.py:5042 already does.
See .sdlc/work/593-release-paths-round-trip/notes.md in its commit.
Raised 2026-12-26.

## [2026-12-26-46] [nit] `_release_unready()` still reads `ls-tree … -z` through the strict `sdlc._git()`, then splits on `\0` by hand.

Raised by the code review of 593-release-paths-round-trip, round 1: scripts/closing.py:3989: `_release_unready()` still reads `ls-tree … -z` through the strict `sdlc._git()`, then splits on `\0` by hand. This is the one release-path read that 593 left on the strict decode. It only sees `report["files"]`, which looks empty before a release's commands run, so I couldn't show it raising. Switch it to `sdlc._git_paths()` so no path read in the release code can raise

Theme: robustness
Paths: scripts/closing.py
Cost: S
Value: med
Raised by: 593-release-paths-round-trip (correctness)
