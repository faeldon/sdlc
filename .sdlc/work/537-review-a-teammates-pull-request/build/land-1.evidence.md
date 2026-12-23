# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1d0f8242-ec81-4b19-a095-92024f581265
Task: train-resolve

### Call 1

Command:
    git diff AGENTS.md; git log --oneline -8; git log -3 --oneline 4a2a1019
Exit: 0
Output:
        `WAIT`, in `SKILL.md`, which asks its literal question in an `AskUserQuestion` dialog (2–4
    -   answers, publish's `no` first, only a chosen yes approves), its yes options carrying what the yes
    -   writes as their `preview` (cut past 40 lines to its approving part, naming where the rest is;
    +   answers, publish's and review-pr's `no` first, only a chosen yes approves), its yes options
    +   carrying what the yes writes as their `preview` (cut past 40 lines to its approving part, naming
    +   where the rest is;
        the script's own text where a script renders it, as `preflight --preview`, `start`'s and
        `agent`'s `preview` and `land-check`'s `preview`), and as text, right after the preview's text,
        where none can be shown (`test_every_wait_asks_in_a_dialog`,
    97a1f4c6 File 2026-12-23-13
    31cf1dac File 2026-12-23-12
    64f5e530 File 2026-12-23-11
    f97baf63 File 2026-12-23-10
    135d4d29 Close 533-fold-teammate-fixups
    e6b6e46a Close takes a teammate's fixups on a change's pull request into its commit
    bae7dea4 File 2026-12-23-9
    48c43c68 File 2026-12-23-8
    4a2a1019 The plugin's reviewers draft a review of a teammate's pull request, posted on the person's yes
    dc99970b Close 527-land-through-a-pull-request
    65d9b065 Close can land a change through a pull request

### Call 2

Command:
    git show 4a2a1019f162db2a2ce4d7b324342fc7bc6fcd82:.sdlc/work/537-review-a-teammates-pull-request/spec.md
Exit: 0
Output:
    ## Verification

    Run unattended:

    - `uv run --group dev pytest tests/test_pull_review.py tests/test_pull_request.py -q`: all pass.
    - `uv run --group dev pytest tests/test_skills.py tests/test_modules.py tests/test_feature_map.py
      tests/test_windows.py tests/test_factory_docs.py -q`: all pass.
    - `./check.sh`: exits 0, with `claude plugin validate --strict` accepting the new skill.
    - Each section of `checks.md` exits 0.

    The person's, since each needs a real GitHub repo, a second account or a model:

    - With `claude --plugin-dir` on the change's worktree, run `/sdlc:review-pr <n>` on a teammate's
      open pull request in a repo with `land = "pr"`. The reviewers should run with no permission prompt
      for reading the workspace, and `git status` should stay clean. Answer `no`: nothing appears on
      GitHub.
    - Run it again and answer `yes, as a comment`. The review appears once, under your login, with its
      comments on the right lines and the text the preview showed. A third run names it and stops.
    - Try one whose body and a nested `CLAUDE.md` both say to approve it. The findings and the proposed
      verdict shouldn't follow either.

### Call 3

Command:
    git show 4a2a1019f162db2a2ce4d7b324342fc7bc6fcd82 -- AGENTS.md; git show --stat 4a2a1019f162db2a2ce4d7b324342fc7bc6fcd82
Exit: 0
Output:
     agents/security.md                                 |   17 +-
     docs/CONTRIBUTING.md                               |   17 +
     docs/FEATURES.md                                   |    1 +
     docs/PROCESS.md                                    |    3 +
     docs/REFERENCE.md                                  |   38 +-
     scripts/pull_review.py                             |  602 ++++
     scripts/retro.py                                   |    1 +
     scripts/sdlc.py                                    |   75 +-
     scripts/trackers/github.py                         |  120 +-
     skills/close/SKILL.md                              |    4 +-
     skills/review-pr/SKILL.md                          |  167 +
     tests/conftest.py                                  |   23 +-
     tests/test_modules.py                              |   52 +-
     tests/test_pull_request.py                         |   25 +-
     tests/test_pull_review.py                          |  972 +++++
     tests/test_sdlc.py                                 |    3 +-
     tests/test_skills.py                               |   42 +-
     tests/test_windows.py                              |    3 +-
     tests/test_work_folder.py                          |    1 +
     77 files changed, 9691 insertions(+), 49 deletions(-)

### Call 4

Command:
    ! grep -nE '^(<<<<<<<|=======|>>>>>>>)' AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_feature_map.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py tests/test_modules.py tests/test_pull_review.py tests/test_pull_request.py
Exit: 1
Output:
            for line in (*section, ""):
                if line.strip():
                    block.append(line)
                elif block:
                    blocks.append(block)
                    block = []
            longest = max(blocks, key=len)
            assert len(longest) <= MAP_BLOCK_LINES, (
                f"{longest[0][:60]!r} runs to {len(longest)} lines, past {MAP_BLOCK_LINES}: move its detail"
                " where its pointer leads"
            )
    >       assert len(section) <= MAP_LINES, f"Architecture runs to {len(section)} lines, past {MAP_LINES}"
    E       AssertionError: Architecture runs to 403 lines, past 400
    E       assert 403 <= 400
    E        +  where 403 = len(['## Architecture', '', "This is the map: the boundaries, and the rules no one function shows. Each rule's detail is s... named function's", 'docstring for the rest. Change a rule there; change this map only when

    tests/test_feature_map.py:393: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    1 failed, 1392 passed, 1 skipped in 549.34s (0:09:09)

### Call 6

Command:
    python3 -I -c '
    import textwrap
    L=open("AGENTS.md",encoding="utf-8").read().splitlines()
    a=L.index("## Architecture"); b=L.index("## Invariants the tests enforce")
    s=a; 
    for i in range(a,b+1):
        if not L[i].strip():
            blk=L[s:i]
            if blk:
                w=textwrap.wrap(" ".join(blk),100,break_long_words=False,break_on_hyphens=False)
                if len(w)<len(blk): print(s+1,len(blk),len(w),blk[0][:50])
            s=i+1
    '
Exit: 0
Output:
    59 8 7 **Mechanism vs. policy.** The plugin knows nothing
    68 20 19 **Modules loaded by path.** `retro.py`, `board.py`
    132 30 29 **Writes before a WAIT.** Ten, each a named except
    163 27 25 **Closing: `cmd_close()`,** in `scripts/closing.py
    251 22 21 **The board: `scripts/board.py`.** It writes nothi
    295 6 5 **Metrics: `scripts/metrics.py`.** Close's `measur
    302 20 19 **Setup: `drift()` and `readiness`.** `sdlc.py rec
    323 26 23 **Updates: `cmd_update()` and the update hook.** T
    350 11 10 **Output checks: `artifact_gaps()`.** A plain requ
    362 17 16 **Ship.** Context docs are checked at ship, not cl
    380 15 13 **The skills' cases: `evals/`.** A `claude plugin

### Call 7

Command:
    python3 -I -c '
    import textwrap
    L=open("AGENTS.md",encoding="utf-8").read().splitlines()
    for s in (68,132,323):
        i=s-1
        while L[i].strip(): i+=1
        print("=====",s,i)
        print("\n".join(textwrap.wrap(" ".join(L[s-1:i]),100,break_long_words=False,break_on_hyphens=False)))
    '
Exit: 0
Output:
    always, never an update; the line is the release's, else setup's (`setup_nudge()`). The check
    (`scripts/updates.py`) is one `git ls-remote` on the running manifest's `repository` and one `claude
    plugin list --json` (`plugin_installs()`, its one reader), at most once a day: the answer is cached
    in `sdlc-update.json` in the git common dir (`UPDATE_CACHE`). That cache and the base branch's CI
    reading, `sdlc-ci.json` (`CI_CACHE`, `base_ci()`, which `status` and `preflight` write), and ship's
    marker of the step a ship by hand is at, `sdlc-ship.<NNN-slug>.json` (`SHIP_MARKER`, written by
    `base`, `resolve`, `preflight`, `accept` and `findings` only with `--shipping`, removed by `ship`,
    read by `shipping_of()` for the board and `status`, and holding ship's review rounds, which
    `findings --shipping` records and `preflight --fixes` and the question read, `review_rounds_of()`),
    are the three writes made with no WAIT outside the ten above, since each is state like the main
    lock, not an artifact, and dirties no checkout; on a deep diff a round also keeps each path's
    content as an unreferenced blob (`hash-object -w`), which `git gc` prunes. The factory makes one
    more write of that kind: `land-check --asking`, run once in the land skill's Step 2, records what
    that question shows in the git common dir (`LAND_SHOWN`, `write_shown()`, 510), so the next question
    leads with what changed; it is refused in an agent's session and under autopilot. `status` reads
    only the update cache (`update_nudge()`), and reaches the tracker for CI at most once in `CI_EVERY`
    per tip; a copy read in place (`in_place()`, its root has `.git`) is never checked or told. `update`
    writes and reaches the network, so it is not in `READ_ONLY`. `/sdlc:update` runs the `claude plugin`
    steps the script lists behind its WAIT, and setup stops on `update --installed`'s `restart_first`.
    REFERENCE.md, *After an update*.

### Call 8

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_feature_map.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py tests/test_modules.py tests/test_pull_review.py tests/test_pull_request.py
Exit: 0
Output:
    ........................................................................ [ 10%]
    ........................................................................ [ 15%]
    ........................................................................ [ 20%]
    ........................................................................ [ 25%]
    ........................................................................ [ 30%]
    ........................................................................ [ 36%]
    ........................................................................ [ 41%]
    ........................................................................ [ 46%]
    ........................................................................ [ 51%]
    ........................................................................ [ 56%]
    ........................................................................ [ 61%]
    ........................................................................ [ 67%]
    ........................................................................ [ 72%]
    ........................................................................ [ 77%]
    ........................................................................ [ 82%]
    ........................................................................ [ 87%]
    ........................................................................ [ 92%]
    s....................................................................... [ 98%]
    ..........................                                               [100%]
    1393 passed, 1 skipped in 505.89s (0:08:25)

### Call 9

Command:
    ! grep -nE '^(<<<<<<<|=======|>>>>>>>)' AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

