# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 56ea6a09-77cd-4227-b5d3-49647114ac8c
Task: train-resolve

### Call 1

Command:
    git show 95297d26509b5ec36bde2b3a81a6d92cd26fd3ce:.sdlc/work/535-checkout-from-remote/spec.md && git show --stat 95297d26509b5ec36bde2b3a81a6d92cd26fd3ce && git show --stat 41d3791e4e2925f61802cf9fa080b932c843c6a2 && git show --stat 67ad672bb5036261fc4b15771392c577b0cba8e5 && git diff --stat && git diff --name-only --diff-filter=U
Exit: 0
Output:
    **Making the worktree**

    R1. `sdlc.py checkout NNN` on a branch whose tip holds the change's folder makes
       `.claude/worktrees/NNN-slug` on a local branch `NNN-slug` at that tip. The test fails if the
       main checkout's `git status --porcelain` isn't empty after it, or if any ref on the remote moved.
    R2. On a proposed change, whose remote tip is its `Close` commit, the local branch is at the commit
       before the `Close` and the worktree holds `.sdlc/work/NNN-slug/intent.md`. The test fails if the
       branch is at the `Close` commit, where the folder is gone.
    R3. The local branch has no upstream. The test fails if `git config branch.NNN-slug.merge` prints
       anything. The Design says why this departs from the intent's "tracking the remote's".
    R4. A local `NNN-slug` branch already at the change's commit, with no worktree, gets the worktree and
       isn't moved. The test compares its sha before and after.
    R5. `NNN` is matched with `names_change()`: `12`, `012` and `012-slug` name `012-slug`, and `120`
       never does. A parametrized test covers each, and a four-digit number.

    **What it refuses**

    ...
    </persisted-output>

### Call 2

Command:
    git diff AGENTS.md scripts/closing.py tests/test_modules.py
Exit: 0
Output:
    --- a/tests/test_modules.py
    +++ b/tests/test_modules.py
    @@@ -84,10 -84,10 +84,17 @@@ CLOSING_NAMES =
          "_close_preview",
          "_close_steps",
          "_run_close_steps",
    ++<<<<<<< HEAD
     +    # 534: a release's own ending through a pull request.
     +    "_ReleasePr",
     +    "_release_pr",
     +    "_forget_release",
    ++=======
    +     # 535: what `checkout` asks of close: the remote, and the record of a proposal made elsewhere.
    +     "_ask_remote",
    +     "proposed_entry",
    +     "adopt_proposal",
    ++>>>>>>> 76191cc2 (A change in review can be picked up on another machine from its remote branch)
      }

      # 312 R1: the update check. The readers of the plugin's installs, which `retro.py` and

### Call 3

Command:
    git show 95297d26509b5ec36bde2b3a81a6d92cd26fd3ce -- AGENTS.md scripts/closing.py tests/test_modules.py
Exit: 0
Output:
    -    said = (c.answer or {}).get("state") or ("unknown" if entry.get("number") else None)
    +    said = (c.answer or {}).get("state") or ("unknown" if unread else None)
         if c.unavailable or said == "unknown":
             why = c.unavailable or "GitHub couldn't be read"
             return _refuse(c, f"{c.branch}'s pull request can't be withdrawn: {why}. Close again")
    diff --git a/tests/test_modules.py b/tests/test_modules.py
    index f85a32d3..92a91986 100644
    --- a/tests/test_modules.py
    +++ b/tests/test_modules.py
    @@ -84,6 +84,10 @@ CLOSING_NAMES = {
         "_close_preview",
         "_close_steps",
         "_run_close_steps",
    +    # 535: what `checkout` asks of close: the remote, and the record of a proposal made elsewhere.
    +    "_ask_remote",
    +    "proposed_entry",
    +    "adopt_proposal",
     }

     # 312 R1: the update check. The readers of the plugin's installs, which `retro.py` and

### Call 4

Command:
    git show 41d3791e4e2925f61802cf9fa080b932c843c6a2 -- AGENTS.md scripts/closing.py tests/test_modules.py; git show 67ad672bb5036261fc4b15771392c577b0cba8e5:.sdlc/work/533-fold-teammate-fixups/spec.md
Exit: 0
Output:
        Shown at landing:
        - `sdlc.py unreleased` gains an `in_flight` field while a release waits — the plan added it beyond the spec, because a merged release otherwise reads as a tag to make by hand.
        - through a pull request, the release commit is made with `commit-tree` — a host's `pre-commit` and `commit-msg` hooks and `commit.gpgsign` don't apply to it (F7), which matters if a host scans for secrets there.

        Refs #534
        Sdlc-Landed: by=person

    diff --git a/AGENTS.md b/AGENTS.md
    index b75baba8..d4136610 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -81,8 +81,8 @@ from beside it, and by `factory.py` from beside the `sdlc.py` of its own version
     `sdlc_path()` names. A record is parsed there alone: no factory script defines a name it defines,
     but the pairs `tests/test_modules.py` lists in `KEPT_APART`. `closing.py`, `landing.py` and
     `train.py` are apart so `[review] sensitive` can name them: a function lives there when it is
    -close's, the push's, the lock's, the landing's or the train's, or only code there calls it
    -(`tests/test_modules.py`). Each module's docstring is its contract.
    ...
    </persisted-output>

### Call 5

Command:
    grep -nE '^(<<<<<<<|=======|>>>>>>>)' AGENTS.md scripts/closing.py tests/test_modules.py
Exit: 0
Output:
    AGENTS.md:199:<<<<<<< HEAD
    AGENTS.md:203:=======
    AGENTS.md:211:>>>>>>> 76191cc2 (A change in review can be picked up on another machine from its remote branch)
    scripts/closing.py:35:<<<<<<< HEAD
    scripts/closing.py:49:=======
    scripts/closing.py:62:>>>>>>> 76191cc2 (A change in review can be picked up on another machine from its remote branch)
    tests/test_modules.py:87:<<<<<<< HEAD
    tests/test_modules.py:92:=======
    tests/test_modules.py:97:>>>>>>> 76191cc2 (A change in review can be picked up on another machine from its remote branch)

### Call 6

Command:
    git diff HEAD -- scripts/closing.py scripts/sdlc.py tests/test_proposal_lifecycle.py skills/status/SKILL.md docs/REFERENCE.md docs/FEATURES.md
Exit: 0
Output:
    <persisted-output>
    Output too large (43KB). Full output saved to: <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-535-checkout-from-remote/56ea6a09-77cd-4227-b5d3-49647114ac8c/tool-results/baqpb8lr7.txt

    Preview (first 2KB):
    diff --git a/docs/FEATURES.md b/docs/FEATURES.md
    index 6c86f893..dee60c9e 100644
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -57,6 +57,7 @@ graph LR
     - **`slow gate`**: `[commands] build`, the second gate, for what needs real services, data or time: run when a changed path matches `commands.build_when`, on a deep review whatever it says, and once at a factory train's tip. Specified: `gu
     - **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retried, and nothing read into what it print
     - **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` commit and opened the pull request, GitHub merges it by rebase under the team's rules, and
    ...
    </persisted-output>

### Call 7

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_checkout.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_modules.py tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_adoption.py tests/test_skills.py tests/test_defaults.py tests/test_nothing_local.py tests/test_feature_map.py tests/test_windows.py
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
    E       AssertionError: Architecture runs to 407 lines, past 400
    E       assert 407 <= 400
    E        +  where 407 = len(['## Architecture', '', "This is the map: the boundaries, and the rules no one function shows. Each rule's detail is s... named function's", 'docstring for the rest. Change a rule there; change this map only when

    tests/test_feature_map.py:393: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    1 failed, 1806 passed, 1 skipped in 790.99s (0:13:10)

### Call 8

Command:
    grep -nE 'def cmd_checkout|def remote_changes' -A110 scripts/sdlc.py | grep -nE 'Close|folder|refus|RELEASE|fixup' ; grep -nE 'def _sort_fixups|def _read_fixups|def _foreign_commits|proposed_entry|adopt_proposal|def _read_proposal' scripts/closing.py
Exit: 0
Output:
    42:3353-    worktree can't be made, so no worktree stands that close would refuse for want of it. The branch
    44:3355-    and a `git pull` would bring in the `Close` commit, which deletes the change's folder."""
    104:3415-    and what it holds checked (`_checkout_commit()`): a refusal leaves behind at most fetched
    106:3417-    goes on from is made too, from its `Close` commit (`_elsewhere_proposal()`), then the worktree,
    114:3425-    def refuse(why: str) -> int:
    120:3431-        return refuse(why)
    123:3434-        return refuse(why)
    128:3439-        return refuse(why)
    146:3457-              f"/sdlc:close refuses it while {remote} holds that branch")  # fmt: skip
    148:3459-        print(f"  ⚠  {cfg['git']['base']} holds its Close or Drop already. If another machine "
    153:3464-        # Everything on it is on the local branch, and the lease refuses if it has moved since.
    202:3513-                    "refusals": []}  # fmt: skip
    45:`proposed_entry()` reads it back from the `Close` commit close made, and `adopt_proposal()` keeps
    2242:def _read_proposal(c: _Close) -> str | None:
    2392:def _read_fixups(c: _Close) -> None:
    2441:def _sort_fixups(c: _Close, sha: str, env: dict | None = None) -> None:
    2537:def _foreign_commits(c: _Close) -> list[str]:
    2867:def proposed_entry(main: Path, close: str) -> tuple[dict | None, str | None]:
    2892:def adopt_proposal(
    2898:    written, when they already are). `sdlc.py checkout` alone calls it, with `proposed_entry()`'s

### Call 9

Command:
    for r in 67ad672bb5036261fc4b15771392c577b0cba8e5~1 67ad672bb5036261fc4b15771392c577b0cba8e5 41d3791e4e2925f61802cf9fa080b932c843c6a2 95297d26509b5ec36bde2b3a81a6d92cd26fd3ce HEAD; do echo "$r $(git show $r:AGENTS.md | awk '/^## Architecture/{f=1} /^## Invariants the tests/{f=0} f' | wc -l)"; done; git diff 67ad672bb5036261fc4b15771392c577b0cba8e5~1 -- AGENTS.md
Exit: 0
Output:
    @@ -463,11 +476,14 @@ Changing a skill or the script usually means satisfying these, so know them befo
       must run its script's `config` and name the config keys listed in `READS_CONFIG`.
     - **Only the named steps push** (`tests/test_skills.py::test_only_the_named_steps_push`): no
       skill has a `push` rule or runs `git push`; the core's two git pushes are in `closing.py`.
    -  `_push()`, never forced, is called only by `cmd_publish`, and by `cmd_close` and `cmd_release`
    -  through `_push_plan()`, so each pushes only when `git.push` names it, behind the question it
    -  already asks. `_push_change()`, the one forced push, is called only by close's `_propose()`, for
    -  a change that lands through a pull request: its own branch alone, with a lease naming the exact
    -  commit expected there. Ship never pushes.
    +  `_push()`, never forced, is called only by `cmd_publish`, and through `_push_plan()` by
    +  `cmd_close`, `cmd_release` and, for the tags of a release its pull request landed, release's
    +  `_push_tags()`, so each pushes only when `git.push` names it, behind the question it already
    +  asks. `_push_change()`, the one forced push, is called only where the repo lands through a pull
    +  request: by close's `_propose()`, for the change's own branch alone, and by release's
    +  `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which the second
    +  deletes. Each names in its lease the exact commit expected there, and the base branch is always
    +  refused. Ship never pushes.
     - **Narrow `allowed-tools`** (`tests/test_skills.py`): a skill's `allowed-tools` *grants* each tool
       without a prompt for the turn that runs it; it restricts nothing. So no skill lists plain `Bash`:
       each lists a `Bash(...)` rule per command it runs, written exactly as the skill runs it (quotes

### Call 10

Command:
    awk '/^## Architecture/{f=1} /^## Invariants the tests/{f=0} f' AGENTS.md | wc -l
Exit: 0
Output:
         404

### Call 11

Command:
    python3 -I -c "
    import textwrap
    for p in open('AGENTS.md').read().split('\n\n'):
        if p.startswith(('**Landing through','**Releasing','**Tiers','**Modules')):
            w=textwrap.wrap(p.replace('\n',' '),100,break_long_words=False,break_on_hyphens=False)
            print(len(p.strip().split('\n')),len(w)); print('\n'.join(w)); print()
    "
Exit: 0
Output:
    `proposed_entry()`, `adopt_proposal()`), never with the pull request's number, so the first close
    there asks. `Sdlc-LandedVia` says how many commits to count back from the `Close`
    (`_change_base()`), whose author date is the proposal's day (`measured_at`). One yes covers the
    later runs unless what it named changed: the script words the question and says `asks`
    (`_covered()`, `_question()`), and a run records or runs only the deploy and cleanup a yes named
    (`_agreed()`, by the key `--approved` carries). It never finishes over commits the pull request
    merged without (`_unmerged()`). The factory lands nothing this way (`pr_mode_refusal()`).
    REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.

    10 10
    **Releasing: `unreleased()`.** `closed_changes()` is the one walk over landed changes, each `Close`
    commit on `main`'s first-parent line. `cmd_release` takes every tracked file it changed into the
    release commit, which is safe only because `_release_refusals()` refuses a main checkout with
    uncommitted tracked changes: loosen that and the release commit sweeps up unrelated work. A shim in
    `sdlc.py`, a `RETIRED_KEYS` entry included, gets an entry in `.sdlc/deprecations.toml`; a path kept
    for good (whatever reads what history holds) is not a shim. REFERENCE.md, *Releases*. Where `[git]
    land` is `"pr"`, or a release is already proposed, `closing._release_pr()` takes it (534), by
    `run_records.release_state()`: it tags only a commit the remote's base branch holds, merged as
    proposed, and a plan other than the one a yes covered (`RELEASE_RECORD`) asks first
    (`_release_agreed()`).

### Call 12

Command:
    awk '/^## Architecture/{f=1} /^## Invariants the tests/{f=0} f' AGENTS.md | wc -l && git grep -n 'AGENTS' -- tests .sdlc/work/53*/checks.md
Exit: 0
Output:
    tests/test_setup_lifecycle.py:636:    assert plan["mentions"] == [{"path": "AGENTS.md", "line": 3, "text": "Run /sdlc:intent first."}]
    tests/test_setup_lifecycle.py:1195:    (bare / "AGENTS.md").write_text("# Guide\n", encoding="utf-8", newline="\n")
    tests/test_setup_lifecycle.py:1196:    _git(bare, "add", "AGENTS.md")
    tests/test_setup_lifecycle.py:1199:    (bare / "AGENTS.md").write_text("# Guide\n\nMy own line.\n", encoding="utf-8", newline="\n")
    tests/test_setup_lifecycle.py:1202:    code, out = _setup_commit(bare, capsys, *paths, "AGENTS.md", ".sdlc/REVIEW.md", check=True)
    tests/test_setup_lifecycle.py:1207:    assert "+My own line." in out["dirty"]["AGENTS.md"]
    tests/test_skills.py:1612:        f"{name}.md" for name in ("reviewer", "insight", *SHIP_AGENTS)
    tests/test_skills.py:1735:SHELL_AGENTS = {n for n, tools in AGENT_TOOLS.items() if "Bash" in tools}
    tests/test_skills.py:1742:    assert len(SHELL_AGENTS) == 8, sorted(SHELL_AGENTS)
    tests/test_skills.py:1754:    for name in sorted(SHELL_AGENTS):
    tests/test_skills.py:1800:SHIP_AGENTS = {"security": "ship-security", "ui": "ship-ui", "ux": "ship-ux", "docs": "ship-docs"}
    tests/test_skills.py:1803:@pytest.mark.parametrize("name, by", SHIP_AGENTS.items())
    tests/test_skills.py:2216:                ROOT / "AGENTS.md"):  # fmt: skip
    tests/test_skills.py:2368:    "AGENTS.md",
    tests/test_skills.py:2381:    # 507 R5: the stops a run mends moved from AGENTS.md to the factory README's Mechanism.
    tests/train_driver.py:230:plan = json.loads(Path(os.environ["TRAIN_AGENTS"]).read_text(encoding="utf-8"))
    tests/train_driver.py:234:log = Path(os.environ["TRAIN_AGENTS_LOG"])
    tests/train_driver.py:253:with open(os.environ["TRAIN_AGENTS_LOG"], "a", encoding="utf-8") as f:
    tests/train_driver.py:289:    monkeypatch.setenv("TRAIN_AGENTS", str(tmp_path / "agents.json"))
    tests/train_driver.py:290:    monkeypatch.setenv("TRAIN_AGENTS_LOG", str(log))

### Call 13

Command:
    python3 -I -c "
    import textwrap
    L=open('AGENTS.md').read()
    s=L[L.index('## Architecture'):L.index('## Invariants the tests')]
    for p in s.split('\n\n'):
        p=p.strip()
        if not p or p.startswith('#'): continue
        w=textwrap.wrap(p.replace('\n',' '),100,break_long_words=False,break_on_hyphens=False)
        n=len(p.split('\n'))
        if len(w)<n or p.startswith(('**Landing through','**Releasing')): print(n,len(w),p[:40]); print('\n'.join(w))
    "
Exit: 0
Output:
    The fresh review is `agents/reviewer.md` (`sdlc:reviewer`). The further passes `preflight`'s
    `passes` part names (`_passes_report()`, never on a factory run) are four more core agents,
    `sdlc:security`, `sdlc:docs`, `sdlc:ui` and `sdlc:ux`, and the behaviour check, ship's own session
    running each command behind the person's prompt. Every core agent has `Read`, `Grep` and `Glob` and
    nothing that writes. Acceptance checks (`acceptance()`) run only through `accept`, and are never
    rerun by a later change. REFERENCE.md, *`.sdlc/work/` and worktrees* and *Risky paths*.
    15 13 **The skills' cases: `evals/`.** A `clau
    **The skills' cases: `evals/`.** A `claude plugin eval` suite in this plugin's repo, or a host's own
    suite, declared by its base branch's `[cases]` `scope` and `run` (`_cases_report()`, which takes
    `evals/` first, `has_cases()`, 313). No command name holds `eval`, which the harness refuses from a
    worktree session. Every run is a paid model call (by the host's contract, for a host's), so
    `run-cases`, the only caller of a host's `run`, is never in `ALLOW_RULES`, a skill's
    `allowed-tools`, `check.sh` or CI. A host's `scope`, offline and free by its contract, runs from a
    fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the change's
    checkout given to it as `{checkout}`: with the factory's `[land] probe`, which `land-check` runs the
    same way (365), the only host commands a read-only reading (`preflight`, `land-check`, read-only but
    under `--asking`, *Updates* above) runs, each with no prompt (`_base_tree()`, 325; REFERENCE.md,
    *Your own skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note.
    `tests/test_evals.py` builds every fixture and runs `vet --strict` on it, so a script change that
    breaks one fails the gate, not a paid run. CONTRIBUTING.md, *The skills' cases*.

### Call 14

Command:
    grep -n "so the first close there asks\|folded into the change's commit, only behind" AGENTS.md; grep -n -A1 "A teammate's plain commits\|with no pull request number" AGENTS.md
Exit: 0
Output:
    192:or approves one. A teammate's plain commits on top are folded into the change's commit, only behind
    198:`adopt_proposal()`), with no pull request number, so the first close there asks. `Sdlc-LandedVia`
    192:or approves one. A teammate's plain commits on top are folded into the change's commit, only behind
    193-a yes naming each (`_folded()`); a rewritten branch, a merge or a change to `work_rel()` is refused.
    --
    198:`adopt_proposal()`), with no pull request number, so the first close there asks. `Sdlc-LandedVia`
    199-says how many commits to count back from the `Close` (`_change_base()`), whose author date is the

### Call 15

Command:
    awk '/^## Architecture/{f=1} /^## Invariants the tests/{f=0} f' AGENTS.md | wc -l
Exit: 0
Output:
         400

### Call 16

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_feature_map.py tests/test_modules.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_host_cases.py tests/test_skills.py tests/test_nothing_local.py tests/test_defaults.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 19%]
    ........................................................................ [ 25%]
    ........................................................................ [ 31%]
    ........................................................................ [ 38%]
    ........................................................................ [ 44%]
    ........................................................................ [ 50%]
    ........................................................................ [ 57%]
    ........................................................................ [ 63%]
    ........................................................................ [ 70%]
    ........................................................................ [ 76%]
    ........................................................................ [ 82%]
    ........................................................................ [ 89%]
    ........................................................................ [ 95%]
    ..................................................                       [100%]
    1130 passed in 187.25s (0:03:07)

### Call 17

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" --dist worksteal tests/test_checkout.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_adoption.py tests/test_windows.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 32%]
    ...s.................................................................... [ 40%]
    ........................................................................ [ 48%]
    ........................................................................ [ 57%]
    ........................................................................ [ 65%]
    ........................................................................ [ 73%]
    ........................................................................ [ 81%]
    ........................................................................ [ 89%]
    ........................................................................ [ 97%]
    ..................                                                       [100%]
    881 passed, 1 skipped in 744.95s (0:12:24)

### Call 18

Command:
    uv run --group dev ruff check scripts/closing.py tests/test_modules.py && uv run --group dev ruff format --check scripts/closing.py tests/test_modules.py && ! git grep -nE '^(<<<<<<<|=======|>>>>>>>)( |$)' -- AGENTS.md scripts/closing.py tests/test_modules.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 19

Command:
    grep -n -A45 '^def _checkout_commit' scripts/sdlc.py
Exit: 0
Output:
    3274-            return "", None, f"{name} on {remote} holds another change: {held} says {key}: {said}"
    3275-    return commit, entry, None
    3276-
    3277-
    3278-def _branch_elsewhere(
    3279-    home: Path, remote: str, name: str, commit: str, entry: dict | None
    3280-) -> str | None:
    3281-    """Why the local branch `name` can't be the change's: it is at another commit than `commit`,
    3282-    and nothing here moves it. None with no such branch, or one at `commit` already."""
    3283-    at = _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{name}")
    3284-    if at in (None, commit):
    3285-        return None
    3286-    if entry and at == entry["close"]:
    3287-        return (
    3288-            f"the local branch {name} is at its {CLOSE_PREFIX}{name} commit ({at[:10]}), not the "
    3289-            f"change's own ({commit[:10]}). {remote} holds everything on it, so `git branch -d "
    3290-            f"{name}` is safe; then check it out again"
    3291-        )
    3292-    return (
    3293-        f"the local branch {name} is at {at[:10]}, and {remote}'s change is at {commit[:10]}: "

### Call 20

Command:
    git grep -n -e 'Co-authored-by' -e 'proposed_entry' -e 'def _release_pr' -e 'def _read_fixups' -- docs/REFERENCE.md scripts/closing.py
Exit: 0
Output:
    docs/REFERENCE.md:409:date and message, and gains a `Co-authored-by:` line for each person whose commit went in, never for
    scripts/closing.py:45:`proposed_entry()` reads it back from the `Close` commit close made, and `adopt_proposal()` keeps
    scripts/closing.py:2392:def _read_fixups(c: _Close) -> None:
    scripts/closing.py:2752:    """The change's `message` with a `Co-authored-by:` line for each of `authors`, `(name, email)`,
    scripts/closing.py:2761:            lines.append(f"Co-authored-by: {name} <{email}>")
    scripts/closing.py:2867:def proposed_entry(main: Path, close: str) -> tuple[dict | None, str | None]:
    scripts/closing.py:2898:    written, when they already are). `sdlc.py checkout` alone calls it, with `proposed_entry()`'s
    scripts/closing.py:3638:def _release_pr(r: _ReleasePr, refused: list[str], plan, flags: tuple) -> int | None:

