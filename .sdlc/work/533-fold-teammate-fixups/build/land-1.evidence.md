# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1f1af5e9-b4c3-43a6-8604-0146c3678729
Task: train-resolve

### Call 1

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

### Call 2

Command:
    git diff HEAD -- docs/REFERENCE.md; git show --stat 67ad672bb5036261fc4b15771392c577b0cba8e5 41d3791e4e2925f61802cf9fa080b932c843c6a2 95297d26509b5ec36bde2b3a81a6d92cd26fd3ce
Exit: 0
Output:
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-security.sessions                |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../runs/session-start.jsonl                       |   11 +
     .../535-checkout-from-remote/runs/spec-draft.md    |  248 ++
     .../runs/spec-questions.md                         |   21 +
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

### Call 3

Command:
    git show 67ad672bb5036261fc4b15771392c577b0cba8e5 -- docs/REFERENCE.md; echo ------; git show 41d3791e4e2925f61802cf9fa080b932c843c6a2 -- docs/REFERENCE.md
Exit: 0
Output:
    +  The refusal gives the `git tag -a` command for the merged commit, and once that tag is made,
    +  release does the rest.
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

### Call 4

Command:
    git show 95297d26509b5ec36bde2b3a81a6d92cd26fd3ce -- docs/REFERENCE.md
Exit: 0
Output:
    +- **A factory run's records are trusted only on the machine that made them.** The factory finds the
    +  change, and takes no earlier gate or build record of it as passed.
    +- **With `[git] land = "pr"`, close refuses a branch pushed by hand and never proposed,** wherever it
    +  runs. `checkout` says so when it makes such a worktree, with the command that takes the branch off
    +  the remote, for you to run before you close.
    +
     ## Numbering

     `/sdlc:intent` settles a change's number before its folder, worktree and branch exist, all named
    @@ -1637,7 +1679,9 @@ after it.
       keeps it, since its `Drop` commit brings the counter to `main`. A fresh clone carries on from the
       committed counter. Two changes open at once both edit it; the second to close rebases and keeps
       the higher number. This only numbers safely on one machine: two machines that take the same
    -  number offline write the same line, which merges without a conflict.
    +  number offline write the same line, which merges without a conflict. `sdlc.py checkout` takes
    +  no number: the worktree keeps its branch's own counter, raised to the change's number only where
    +  it is missing or lower, for `/sdlc:ship` to commit.

     The tracker decides: GitHub numbers its changes, and every other target (`none`, the default, and
     `command`) numbers them from the counter. An issue whose number a local folder already holds is

### Call 5

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' docs/REFERENCE.md; grep -n -i -E "automatically delete|deletes merged|nobody pushed|somebody else|never overwritten|teammate" docs/REFERENCE.md; git log --oneline -4 HEAD
Exit: 0
Output:
    425:<<<<<<< HEAD
    429:=======
    433:>>>>>>> 67ad672b (Close takes a teammate's fixups on a change's pull request into its commit)
    366:   its `Close` commit anew and updates the same pull request. With a teammate's commits on the
    367:   change's branch, it asks to fold them in (*A teammate's commits*, below). Merged, it checks what
    374:change was shipped again, a teammate pushed commits to its branch, or the deploy or cleanup command
    403:**A teammate's commits.** A reviewer can push a fix straight to the change's branch. The next close
    413:here; your CI runs on the branch it pushes. The fold replaces the teammate's commits on the remote,
    426:exact commit it expects there: a commit somebody else pushed is refused, listed and never
    428:the repo deletes merged branches itself (*Automatically delete head branches* in its settings).
    430:exact commit it expects there: a commit somebody else pushed is never overwritten, but for one a yes
    432:on the remote after the merge unless the repo deletes merged branches itself.
    433:>>>>>>> 67ad672b (Close takes a teammate's fixups on a change's pull request into its commit)
    467:  pushes, so a teammate's commit can merge as it is, and close then refuses the shape. A rule that
    6e10430b Close 532-pr-landing-hardening
    f0750aa7 PR landing closes the gaps its first phase left open
    6a190acc File 2026-12-23-1
    9c3864b2 Close 531-instruct-skill

### Call 6

Command:
    git log -p --format='--- %h %s' 9c3864b2..HEAD -- docs/REFERENCE.md
Exit: 0
Output:
    -**To switch,** run `sdlc.py pr-check`, which changes nothing and lists each of these as `met`,
    -`unmet` or `unknown`, with what to do:
    +**To switch,** run `sdlc.py pr-check`, which `/sdlc:setup` offers on a repo tracked on GitHub. It
    +changes nothing and lists each of these as `met`, `unmet` or `unknown`, with what to do:

     - the GitHub tracker, changes numbered by its issues, a remote, and `gh` signed in;
     - *Allow rebase merging* on in the repo's settings;
    @@ -412,9 +420,9 @@ retrospective reports how many changes landed this way and their median wait bet
     - the local base branch where the remote's is, no change part way through a close, and no open
       deploy.

    -It advises, and never fails on, auto-merge allowed, squash merging and merge commits turned off, and
    -`commands.land_deploy` unset where your CI deploys on a merge. Then land an ordinary change that sets
    -`land = "pr"`.
    +It advises, and never fails on, auto-merge allowed, squash merging and merge commits turned off,
    +merged branches deleted by GitHub, and `commands.land_deploy` unset where your CI deploys on a merge.
    +Then land an ordinary change that sets `land = "pr"`.

     **Its limits:**

### Call 7

Command:
    grep -rln "REFERENCE" tests; echo "SDLC_CPUS=$SDLC_CPUS"
Exit: 0
Output:
    tests/test_release.py
    tests/test_factory_docs.py
    tests/test_metrics.py
    tests/test_host_cases.py
    tests/test_findings.py
    tests/test_retro.py
    tests/test_update.py
    tests/test_holding.py
    tests/test_config_resolution.py
    tests/test_skills.py
    tests/test_surface.py
    tests/test_nits.py
    tests/test_modules.py
    tests/test_feature_map.py
    tests/test_defaults.py
    tests/test_factory_seed.py
    tests/fixtures/stream-bash-calls.jsonl
    SDLC_CPUS=1

### Call 8

Command:
    uv run --group dev pytest -q tests/test_release.py tests/test_factory_docs.py tests/test_metrics.py tests/test_host_cases.py tests/test_findings.py tests/test_retro.py tests/test_update.py tests/test_holding.py tests/test_config_resolution.py tests/test_skills.py tests/test_surface.py tests/test_nits.py tests/test_modules.py tests/test_feature_map.py tests/test_defaults.py tests/test_factory_seed.py -k "reference or REFERENCE or docs or documented" 
Exit: 0
Output:
    ........................................................................ [ 79%]
    ...................                                                      [100%]
    91 passed, 2080 deselected in 12.00s

### Call 9

Command:
    ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' docs/REFERENCE.md && ! grep -n "aren't taken up" docs/REFERENCE.md && grep -n -E "Co-authored-by|Automatically delete|but for one a yes" docs/REFERENCE.md
Exit: 0
Output:
    408:date and message, and gains a `Co-authored-by:` line for each person whose commit went in, never for
    425:exact commit it expects there: a commit somebody else pushed is never overwritten, but for one a yes
    427:on the remote after the merge unless the repo deletes merged branches itself (*Automatically delete

