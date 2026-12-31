# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d3207ade-d04f-476a-8af0-e218374a40fc
Task: review

### Call 1

Command:
    cd .sdlc/work/794-*/ && ls; cat intent.md; ls build reviews 2>/dev/null; cat build/round-1.gate.md | head -30; cat checks.md; git diff 82fb52554867e4737b0a93d22aec9fa9e03df00a --stat | tail -20
Exit: 0
Stages: 0 0
Output:
    ```sh
    grep -qzE 'Allow[[:space:]]+auto-merge"[[:space:]]+in[[:space:]]+<owner/name>.s[[:space:]]+settings' docs/REFERENCE.md
    grep -qzE 'allow-auto-merge[[:space:]]+--repo[[:space:]]+<owner/name>' docs/REFERENCE.md
    grep -qzE 'with[[:space:]]+or[[:space:]]+without[[:space:]]+setup.s[[:space:]]+commit' docs/REFERENCE.md
    grep -qzE 'delete_branch,[[:space:]]+repo,[[:space:]]+signed_in' docs/CONTRIBUTING.md
    grep -qzE 'allow_auto_merge\(repo,[[:space:]]+timeout\)' docs/CONTRIBUTING.md
    grep -qzE 'writing[[:space:]]+to[[:space:]]+that[[:space:]]+repo[[:space:]]+alone' docs/CONTRIBUTING.md
    grep -czE 'allow_auto_merge\(timeout\)' docs/CONTRIBUTING.md | grep -qx 0
    grep -czE 'allow_auto_merge\(timeout\)' docs/REFERENCE.md | grep -qx 0
    ```
     docs/CONTRIBUTING.md       | 13 +++++----
     docs/FEATURES.md           |  2 +-
     docs/REFERENCE.md          |  8 ++++--
     scripts/land_change.py     | 35 ++++++++++++++--------
     scripts/sdlc.py            | 45 ++++++++++++++++++++++-------
     scripts/trackers/github.py | 31 +++++++++++---------
     skills/setup/drafts.md     | 25 +++++++++-------
     tests/fake_gh.py           |  9 ++++--
     tests/test_pull_request.py | 72 ++++++++++++++++++++++++++++++++++++++++++----
     9 files changed, 175 insertions(+), 65 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/794-*/ && cat .sdlc/work/794-*/spec.md | sed -n 1,80p; git diff 82fb52554867e4737b0a93d22aec9fa9e03df00a -- scripts skills docs | head -400
Exit: 0
Stages: 0 0
Output:
    > A requirement names a check that runs with no person present; one only a person runs goes in
    > Verification.

    ## Requirements

    Nits taken in: 2026-12-31-51, 2026-12-31-52

    Facts checked in the code before designing:

    - Every settings call the GitHub tracker makes names the repo as `{owner}/{repo}`, which `gh` fills in from the checkout's remotes each time it runs (`scripts/trackers/github.py`, `_allows()`'s comment and `allow_auto_merge()`'s PATCH).
    - The offer is the fixed string `AUTO_MERGE_OFFER` in `scripts/land_change.py`, which says "the repo's settings".
    - `cmd_allow_auto_merge()` in `scripts/sdlc.py` takes no argument.
    - `review(repo, number, payload)` already writes to an explicit `repos/{repo}/…` path, so passing the name in has a precedent.
    - `skills/setup/SKILL.md` is at exactly 150 lines, which `test_setup_s_skill_stays_under_its_budget` pins.

    1. R1. The GitHub tracker's `proposal(None)` also gives `repo`: the `owner/name` of the repo whose settings it just read. It comes from GraphQL's `nameWithOwner`, read in the same query as the settings, so there is no extra call. It is None
    2. R2. `pr-check --setup`'s `pr_defaults.auto_merge` gains `repo` and `preview`.
       - `offer` names the repo: `and turn on "Allow auto-merge" in <owner/name>'s settings on GitHub`.
    ...
    </persisted-output>

### Call 3

Command:
    sed -n 18,60p .sdlc/work/794-*/spec.md; git diff 82fb52554867e4737b0a93d22aec9fa9e03df00a -- scripts skills | head -300
Exit: 0
Stages: 0 0
Output:
    +  write runs whenever the chosen yes carried `offer`, whether or not `setup-commit` ran, so it
    +  still runs when Step 4's `--check` refused and the yes approved no commit. A refusal leaves the
    +  files, and any commit, as they are, and Step 6 says its `why`:

       ```bash
    -  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge
    +  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge --repo <repo>
       ```

     - **Step 6:** say who may land directly (`readiness`'s `direct`: the floor, or nobody; a `direct`
    -  line left out is offered again on the next run), and whether auto-merge will work: on and
    -  waiting on something (`auto-merge waits on` met), on with nothing to wait on (that line's `do`),
    -  or off (`allow-auto-merge`'s `why`, or `pr_defaults`' `do`).
    +  line left out is offered again on the next run), and whether auto-merge will work in `<repo>`:
    +  on and waiting on something (`auto-merge waits on` met), on with nothing to wait on (that line's
    +  `do`), or off (`allow-auto-merge`'s `why`, or `pr_defaults`' `do`). Where it was turned on and
    +  no commit was made, say the setting changed on GitHub in `<repo>` while the files stay
    +  uncommitted.

     Then Step 4 in `SKILL.md`: the WAIT that approves every draft above.

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/794-*/ && uv run --group dev pytest tests/test_pull_request.py -q -k "auto_merge or setup or proposal" -n 2 2>&1 | tail -5; uv run --quiet --script scripts/sdlc.py allow-auto-merge 2>&1 | tail -2; uv run --quiet --script scripts/sdlc.py allow-auto-merge --repo ../x 2>&1 | tail -3; wc -l skills/setup/SKILL.md
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........................................                               [100%]
    42 passed in 4.38s
    usage: sdlc.py allow-auto-merge [-h] --repo REPO
    sdlc.py allow-auto-merge: error: the following arguments are required: --repo
      "on": null,
      "why": "--repo '../x' isn't a repo on GitHub as owner/name: nothing was changed"
    }
         150 skills/setup/SKILL.md

### Call 5

Command:
    git diff 82fb52554867e4737b0a93d22aec9fa9e03df00a -- docs/REFERENCE.md docs/CONTRIBUTING.md | grep '^[+-]'
Exit: 0
Stages: 0 0
Output:
    +  `delete_branch` is whether the host deletes a merged branch itself, and `repo` the `owner/name`
    +  whose settings these are, read in the same call (794);
    -- `allow_auto_merge(timeout)`: turn on the host's *Allow auto-merge*, `{why}`, None when it took,
    -  else the host's words (782). Optional, and the one call that changes a repo's settings: only
    -  `sdlc.py allow-auto-merge` makes it, behind setup's yes, whose question offers it on the GitHub
    -  tracker alone.
    +- `allow_auto_merge(repo, timeout)`: turn on the host's *Allow auto-merge* in `repo`, `owner/name`,
    +  writing to that repo alone, `{why}`, None when it took, else the host's words (782, 794).
    +  Optional, and the one call that changes a repo's settings: only `sdlc.py allow-auto-merge` makes
    +  it, behind setup's yes, whose question names the repo and offers it on the GitHub tracker alone.
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    -auto-merge" in the repo's settings on GitHub` in setup's question. That yes runs `sdlc.py
    -allow-auto-merge` after setup's commit, the one setting on GitHub the plugin changes, for the whole
    -repo; git can't undo it, so it is turned off in the same settings. Below admin, setup says what to
    +auto-merge" in <owner/name>'s settings on GitHub` in setup's question, naming the repo whose
    +settings `gh` reads from the checkout. That yes runs `sdlc.py allow-auto-merge --repo <owner/name>`
    +after the yes, with or without setup's commit, the one setting on GitHub the plugin changes, for the
    +whole of that repo, and refused where `gh` would read another; git can't undo it, so it is turned
    +off in the same settings. Below admin, or where the repo's name can't be read, setup says what to

