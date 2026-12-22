# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1cefad0a-25c7-4f58-8a2a-a8b34074c458
Task: train-resolve

### Call 1

Command:
    git show 41d3791e4e2925f61802cf9fa080b932c843c6a2 --stat && git show 67ad672bb5036261fc4b15771392c577b0cba8e5 --stat && git show 95297d26509b5ec36bde2b3a81a6d92cd26fd3ce --stat && git diff --name-only --diff-filter=U && git log --oneline -5
Exit: 0
Output:
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/535-checkout-from-remote/runs/step.md   |    6 +
     .sdlc/work/535-checkout-from-remote/spec.md        |  246 ++
     AGENTS.md                                          |   10 +-
     docs/FEATURES.md                                   |    1 +
     docs/REFERENCE.md                                  |   52 +-
     scripts/closing.py                                 |   90 +-
     scripts/sdlc.py                                    |  337 +-
     skills/status/SKILL.md                             |    5 +
     tests/test_checkout.py                             |  854 +++++
     tests/test_modules.py                              |    4 +
     tests/test_proposal_lifecycle.py                   |    3 +
     58 files changed, 8116 insertions(+), 32 deletions(-)
    docs/REFERENCE.md
    scripts/closing.py
    03ce5537 Close takes a teammate's fixups on a change's pull request into its commit
    6e10430b Close 532-pr-landing-hardening
    f0750aa7 PR landing closes the gaps its first phase left open
    6a190acc File 2026-12-23-1
    9c3864b2 Close 531-instruct-skill

### Call 2

Command:
    grep -nE '^(<<<<<<<|=======|>>>>>>>|\|\|\|\|\|\|\|)' docs/REFERENCE.md scripts/closing.py
Exit: 0
Output:
    docs/REFERENCE.md:438:<<<<<<< HEAD
    docs/REFERENCE.md:441:=======
    docs/REFERENCE.md:447:>>>>>>> bfdfb8df (Release lands through a pull request when the repo lands changes that way)
    scripts/closing.py:35:<<<<<<< HEAD
    scripts/closing.py:48:=======
    scripts/closing.py:60:>>>>>>> bfdfb8df (Release lands through a pull request when the repo lands changes that way)
    scripts/closing.py:2372:<<<<<<< HEAD
    scripts/closing.py:2381:=======
    scripts/closing.py:2414:>>>>>>> bfdfb8df (Release lands through a pull request when the repo lands changes that way)
    scripts/closing.py:2445:<<<<<<< HEAD
    scripts/closing.py:2500:=======
    scripts/closing.py:2506:>>>>>>> bfdfb8df (Release lands through a pull request when the repo lands changes that way)

### Call 3

Command:
    git show 67ad672bb5036261fc4b15771392c577b0cba8e5 -- scripts/closing.py
Exit: 0
Output:
        Sdlc-Landed: by=person

    diff --git a/scripts/closing.py b/scripts/closing.py
    index 16d914da..35f740f0 100644
    --- a/scripts/closing.py
    +++ b/scripts/closing.py
    @@ -29,16 +29,18 @@ the tests as `sdlc.closing.<name>`. `sdlc` is unbound while this file loads, so
     at load (a default argument, a module-level statement) may read it.

     What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
    -`cmd_publish`, and by `cmd_close` and `cmd_release` through `_push_plan()`. `_push_change()` is
    -the one forced push, called only by `_propose()`: a change's own branch, never the base's, with a
    -lease naming the exact commit expected there. While a change waits on its pull request, its `Close`
    -commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local branch, whose
    -folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop is safe to
    -rerun, and close never merges, approves or rebases on GitHub. Close holds `_main_lock()` from its
    -merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
    -`LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so
    ...
    </persisted-output>

### Call 4

Command:
    git show 41d3791e4e2925f61802cf9fa080b932c843c6a2 -- scripts/closing.py
Exit: 0
Output:
        - A release whose pull request was closed, then made locally with the key back at `local`, leaves `sdlc-release` on the remote. A later release through a pull request refuses it and names the command that removes it; release could delet

        Shown at landing:
        - `sdlc.py unreleased` gains an `in_flight` field while a release waits — the plan added it beyond the spec, because a merged release otherwise reads as a tag to make by hand.
        - through a pull request, the release commit is made with `commit-tree` — a host's `pre-commit` and `commit-msg` hooks and `commit.gpgsign` don't apply to it (F7), which matters if a host scans for secrets there.

        Refs #534
        Sdlc-Landed: by=person

    diff --git a/scripts/closing.py b/scripts/closing.py
    index 16d914da..8a871b12 100644
    --- a/scripts/closing.py
    +++ b/scripts/closing.py
    @@ -10,15 +10,18 @@ trailers, the cleanup, the handoff to the merged script), run as named steps (`_
     land = "pr"`) is here too, from `_through_pr()` down: `cmd_close()` hands such a change to
     `_close_pr()`, which proposes it (`_propose()`), waits on it, or finishes it once GitHub merged
     it (`_finish()`, whose steps are `_finish_steps()`). A local close runs none of it, and
    -`cmd_pr_check()` says what a repo needs first. This repo lists the file in `[review] sensitive`,
    ...
    </persisted-output>

### Call 5

Command:
    git show 67ad672bb5036261fc4b15771392c577b0cba8e5:.sdlc/work/533-fold-teammate-fixups/spec.md
Exit: 0
Output:
    - `uv run --group dev pytest tests/test_modules.py tests/test_skills.py tests/test_adoption.py
      tests/test_archive.py -q`: all pass, with the two push tests unedited.
    - `uv run --group dev pytest -q -m portable`: the credit-line tests are in the run.
    - `./check.sh`: green in full.
    - `sdlc.py accept NNN`: the docs check passes.

    The person's, never a requirement's check:

    - On a scratch GitHub repo with `[git] land = "pr"`, propose a change, push a fixup from a second
      account, and close. The question names the fixup, the pull request then shows two commits, and
      GitHub shows the second account as co-author.
    - `sdlc.py run-cases` for the close skill, a paid run, since `pull-request.md` changes.

    Boundaries:

    - **Always:** name every commit before folding it; push with a lease on the exact tip that was
      named; leave the remote alone on any refusal.
    - **Asks first:** each fold, every time, whatever an earlier yes covered.
    - **Never:** overwrite a diverged branch; fold a merge or anything under `.sdlc/work/`; credit an
      agent; merge, approve or change a setting on GitHub.

### Call 6

Command:
    git show 41d3791e4e2925f61802cf9fa080b932c843c6a2:.sdlc/work/534-release-through-a-pull-request/spec.md
Exit: 0
Output:
    Healthy is every test passing, with this change making no edit to `tests/test_release.py`,
    `tests/test_release_units.py`, `tests/test_push.py` or `tests/test_pull_request.py`.

    Then the whole gate, offline:

    ```bash
    ./check.sh
    ```

    Healthy is ruff clean, the formatter with nothing to change, pytest green and
    `claude plugin validate --strict` passing. Ship reruns the `checks.md` section of R22.

    For a person, never a requirement's check:

    - **On GitHub,** in a scratch repo with a protected base and `land = "pr"`: land a change, propose a
      release, merge it with *Rebase and merge*, and run `/sdlc:release` again. The tag on GitHub should
      name the commit the base shows, and `sdlc-release` should be gone. Do it once more with a squash,
      which should be refused with the tag command. The fake `gh` can't show how GitHub words a squash's
      subject or answers under real branch protection.
    - **The skills' cases,** a paid run. Release has none in `evals/` today, and this change adds none.

### Call 7

Command:
    git show 41d3791e4e2925f61802cf9fa080b932c843c6a2 -- docs/REFERENCE.md && git log --format='%h %s' -3 -S'offers on a repo tracked on GitHub' -- docs/REFERENCE.md && git log --format='%h %p %s' -1 41d3791e4e2925f61802cf9fa080b932c843c6a2^
Exit: 0
Output:
    +- **Closed unmerged,** it counts as no release: the next run asks to propose it afresh, or makes a
    +  local one if the key is back at `local`.
    +- **A commit on `sdlc-release` that release didn't push** is listed and never overwritten.
    +- **A file only your disk has** is never proposed: a changelog or version file nobody committed is
    +  refused first, and so is a file that was untracked before the release and `after_bump` staged.
    +- **What `prepare` built** is noted on the tag only when the merged commit holds the files it was
    +  built from. Otherwise `prepared_stale` says so, and publish shows nothing prepared.
    +
    +There is no `undo`. `/sdlc:status` shows the release in place of the next one's line, and says no
    +release due for what it carries, from what release last saw, never asking GitHub. What release keeps between its runs is `sdlc-release.json` in
    +the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, and a
    +release already proposed finishes this way even after the key goes back to `local`. As the base
    +branch moves without you here, publish pushes a tag the remote lacks although landed work follows
    +it, once the remote's base branch is where yours is.
    +
     ## Retrospectives

     `sdlc.py status` says **Retro due** after `retro.after_releases` releases since the last one (2
    f0750aa7 PR landing closes the gaps its first phase left open
    dc99970b 65d9b065 Close 527-land-through-a-pull-request

### Call 8

Command:
    ! grep -nE '^(<<<<<<<|=======|>>>>>>>)' docs/REFERENCE.md scripts/closing.py && grep -nE 'def (_others_commits|_no_rebase_merge|_read_fixups|_foreign_commits|_named)\b|_others_commits\(|_no_rebase_merge\(|_foreign_commits\(|_read_fixups\(' scripts/closing.py && ! grep -n "aren't taken up\|A release still pushes" docs/REFERENCE.md && uv run --group dev ruff check scripts && uv run --group dev ruff format --check scripts
Exit: 0
Output:
    2132:    change's own branch, into a folder it removes (`_read_fixups()`), never the base branch.
    2135:    base branch, read what others pushed to the change's own (`_read_fixups()`), and act on
    2159:        _read_fixups(c)
    2359:def _others_commits(c, branch: str, sha: str, pushed: str | None) -> tuple[str, str]:
    2374:def _no_rebase_merge(c) -> str | None:
    2387:def _read_fixups(c: _Close) -> None:
    2527:def _named(fold: dict) -> str:
    2532:def _foreign_commits(c: _Close) -> list[str]:
    2533:    """The refusal for what `_read_fixups()` found on the change's remote branch: commits that
    2546:    found = _local_ahead(c) + _foreign_commits(c)
    2548:    if why := _no_rebase_merge(c):
    2993:            _read_fixups(c)
    2994:            arrived = _foreign_commits(c)
    3077:    if why := _foreign_commits(c):
    3452:        report["refusals"] += _foreign_commits(c)
    3721:    said, back = _others_commits(r, branch, sha, entry.get("pushed"))
    3749:    if why := _no_rebase_merge(r):
    All checks passed!
    12 files already formatted

### Call 9

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_pull_request.py tests/test_release_pull_request.py tests/test_proposal_lifecycle.py tests/test_release_lifecycle.py tests/test_lifecycles.py tests/test_modules.py tests/test_skills.py
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 17%]
    ..s..................................................................... [ 22%]
    ........................................................................ [ 28%]
    ........................................................................ [ 34%]
    ........................................................................ [ 39%]
    ........................................................................ [ 45%]
    ........................................................................ [ 51%]
    ........................................................................ [ 57%]
    ........................................................................ [ 62%]
    ........................................................................ [ 68%]
    ........................................................................ [ 74%]
    ........................................................................ [ 79%]
    ........................................................................ [ 85%]
    ........................................................................ [ 91%]
    ........................................................................ [ 96%]
    ......................................                                   [100%]
    1261 passed, 1 skipped in 609.06s (0:10:09)

