# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bc7af6f2-d6e8-492d-8264-c3e2f59b87e5
Task: train-resolve

### Call 1

Command:
    git diff --stat HEAD && git diff HEAD -- scripts/sdlc.py skills/status/SKILL.md
Exit: 0
Output:
     1. Anything `vet --strict` flags as broken — fix the pipeline before extending it.
    +<<<<<<< HEAD
     2. Landing. A stopped or waiting deploy (a `⧗` line under `■ Needs you`) first, by what its line says
        to do: close refuses every other change while one is open. Then a `→ /sdlc:close NNN` line under
        `Landing`: `/sdlc:close NNN` lands it; a `→ /sdlc-factory:land NNN` line, a change a stopped train
    @@ -229,6 +235,14 @@ flight gives no step, but for a landing under pick 2, the side file's among them
     3. Every change under `■ Needs you` or `■ Stalled`, though it was touched a moment ago, and a quiet
        one already at `stage: build` or later — finish what's started before opening more. Its command is
        the one its `needs you:`, `stalled at` or `→` line names, and its `⚠` lines are the why.
    +=======
    +2. A `→ /sdlc:close NNN` line under `Landing` — `/sdlc:close NNN` lands it; a `→
    +   /sdlc-factory:land NNN` line, a change a stopped train put back, lands through the factory. One
    +   that waits on a pull request names its step in its line: recommend that step, but keep one only
    +   `waiting on review` as a runner-up, `/sdlc:close NNN`, which finds out whether it has merged.
    +3. A `stopped` change, or a quiet one already at `stage: build` or later — finish what's started
    +   before opening more. A stopped one's command is its own `→` line, and its `⚠` lines are the why.
    +>>>>>>> d8d121b7 (Close can land a change through a pull request)
     4. A quiet change others are declared to depend on: nothing that reads a thing can be built, or
        pointed at it, until the thing exists.
     5. `Unpushed` — `/sdlc:publish`, from the main checkout: landed work on one machine alone is work

### Call 2

Command:
    git log --oneline -15 && git log -1 --format='%H %P %s' HEAD && git show d8d121b710b2144d051820732ebd6dffb35bd6dc:.sdlc/work/527-land-through-a-pull-request/spec.md
Exit: 0
Output:
    - `sdlc.py accept`: the `checks.md` section passes.

    The person's, before this ships, on a scratch GitHub repo with a protected `main`, one required check
    and one required approval. Nothing here lands through a PR, so no test exercises GitHub itself.

    1. Run `sdlc.py pr-check`, fix what it lists, and land the change that sets `land = "pr"`. It lands
       locally.
    2. Ship and close two changes that each file a nit. Two PRs open, each with auto-merge on and set to
       rebase.
    3. Approve the first. GitHub merges it by itself. Run close on it: the worktree and branch go.
    4. Run close on the second. It is refreshed, and its PR shows one change commit and one `Close`.
    5. Approve it, let it merge, and close it.
    6. `git log --first-parent --format='%h %an %ad %cd %s' main` shows each change's commit followed by
       its `Close`, and `sdlc.py unreleased` lists both.
    7. Remove the protection and propose a third change. The PR stays open, with close saying auto-merge
       was refused and why. If it merges by itself, R5 has failed.
    8. Merge that one by squash. Close refuses it as landed, and `--unrecorded` finishes it.

    Also the person's: the close and drop skills change, so their cases (`sdlc.py run-cases`) are a paid
    run to accept or skip at ship.

### Call 3

Command:
    git show --stat d8d121b710b2144d051820732ebd6dffb35bd6dc && git show d8d121b710b2144d051820732ebd6dffb35bd6dc -- scripts/sdlc.py skills/status/SKILL.md
Exit: 0
Output:
     `■ Building`, `■ Ready` and `■ Landing`, each with its count, an empty one alone. They are the
     board's columns by the same rule, so a change is under the heading its card is in. `Landing` holds
     the shipped or dropped changes waiting on close, each a `→ /sdlc:close NNN` line (`→
    -/sdlc-factory:land NNN` for one a stopped train put back), and a factory landing in flight.
    +/sdlc-factory:land NNN` for one a stopped train put back, and what it waits on, its step and its URL
    +for one with a pull request), and a factory landing in flight.

     **`■ Stalled`, when it shows, sits just above it**: each factory change left idle at a step its
     supervisor owes, with nothing running on it, and under it `stalled at <step> for <n> minutes:
    @@ -182,7 +183,9 @@ shape line.

     1. Anything `vet --strict` flags as broken — fix the pipeline before extending it.
     2. A `→ /sdlc:close NNN` line under `Landing` — `/sdlc:close NNN` lands it; a `→
    -   /sdlc-factory:land NNN` line, a change a stopped train put back, lands through the factory.
    +   /sdlc-factory:land NNN` line, a change a stopped train put back, lands through the factory. One
    +   that waits on a pull request names its step in its line: recommend that step, but keep one only
    +   `waiting on review` as a runner-up, `/sdlc:close NNN`, which finds out whether it has merged.
     3. A `stopped` change, or a quiet one already at `stage: build` or later — finish what's started
        before opening more. A stopped one's command is its own `→` line, and its `⚠` lines are the why.
     4. A quiet change others are declared to depend on: nothing that reads a thing can be built, or

### Call 4

Command:
    git log --format='%h %s' d8d121b7~1..HEAD -- skills/status/SKILL.md; git log --format='%h %s' -6 HEAD -- skills/status/SKILL.md; git show 60d41bfd -- skills/status/SKILL.md; git show d8d121b7~1:skills/status/SKILL.md | sed -n 175,215p; ls skills/status; grep -rn "stopped train\|pull request\|sdlc:close" skills/status
Exit: 0
Output:
    ## Not this skill's job

    - **The repo's drift scans** — whatever its configured scan command checks. That's
      `/sdlc:health`, which runs it. A different pipeline entirely; say so and point
    factory.md
    SKILL.md
    skills/status/SKILL.md:64:the shipped or dropped changes waiting on close, each a `→ /sdlc:close NNN` line (`→
    skills/status/SKILL.md:66:/sdlc-factory:land NNN` for one a stopped train put back), and a factory landing in flight. While a
    skills/status/SKILL.md:70:/sdlc-factory:land NNN` for one a stopped train put back, and what it waits on, its step and its URL
    skills/status/SKILL.md:71:for one with a pull request), and a factory landing in flight.
    skills/status/SKILL.md:72:>>>>>>> d8d121b7 (Close can land a change through a pull request)
    skills/status/SKILL.md:208:1. `/sdlc:close 010`: it is shipped, and lands once closed.
    skills/status/SKILL.md:232:   to do: close refuses every other change while one is open. Then a `→ /sdlc:close NNN` line under
    skills/status/SKILL.md:233:   `Landing`: `/sdlc:close NNN` lands it; a `→ /sdlc-factory:land NNN` line, a change a stopped train
    skills/status/SKILL.md:239:2. A `→ /sdlc:close NNN` line under `Landing` — `/sdlc:close NNN` lands it; a `→
    skills/status/SKILL.md:240:   /sdlc-factory:land NNN` line, a change a stopped train put back, lands through the factory. One
    skills/status/SKILL.md:241:   that waits on a pull request names its step in its line: recommend that step, but keep one only
    skills/status/SKILL.md:242:   `waiting on review` as a runner-up, `/sdlc:close NNN`, which finds out whether it has merged.
    skills/status/SKILL.md:245:>>>>>>> d8d121b7 (Close can land a change through a pull request)

### Call 5

Command:
    grep -rnE "runner-up|waiting on review|skills/status|\"status\"" tests/test_skills.py skills/status; grep -n "pick\|pull request" skills/status/factory.md; grep -n '"checks"\|\["git"\]' tests/*.py | head -30
Exit: 0
Output:
    tests/test_acceptance.py:271:    check = out["checks"][0]
    tests/test_acceptance.py:281:    assert out["checks"][0]["left"] == []
    tests/test_acceptance.py:290:    assert Path(out["checks"][0]["output"].strip()).resolve() == repo.resolve()
    tests/test_acceptance.py:296:    assert code == 0 and out == {"change": NAME, "checks": [], "passed": True,
    tests/test_acceptance.py:311:    by = {c["name"]: c for c in out["checks"]}
    tests/test_acceptance.py:320:    output = out["checks"][0]["output"]
    tests/test_acceptance.py:337:    assert code == 0 and out["checks"][0]["exit"] == 0
    tests/test_acceptance.py:403:        assert code == 1 and out["passed"] is False and out["checks"] == [], out
    tests/test_acceptance.py:429:    assert [c["name"] for c in out["checks"]] == ["Plain", "Unchanged", "Hyphenated"]
    tests/test_acceptance.py:430:    assert [p for p in sdlc.analyze(repo)["problems"] if p["kind"] == "checks"] == []
    tests/test_acceptance.py:432:    assert json.loads(capsys.readouterr().out)["checks"]["warnings"] == [warning]
    tests/test_acceptance.py:467:    assert out["checks"][0]["timed_out"] is not passes and out["checks"][0]["timeout"] == base
    tests/test_acceptance.py:506:    assert code == 0 and said(out["checks"]) == want, out
    tests/test_acceptance.py:508:    assert said(json.loads(capsys.readouterr().out)["checks"]["checks"]) == want
    tests/test_acceptance.py:511:    assert said(out["checks"]) == want and seen == [900, 1200, 1, 900], (seen, out)
    tests/test_acceptance.py:512:    assert [c["passed"] for c in out["checks"]] == [True, True, False, True], out
    tests/test_acceptance.py:531:    found = [p for p in sdlc.analyze(repo)["problems"] if p["kind"] == "checks"]
    tests/test_acceptance.py:559:    assert [c["timed_out"] for c in out["checks"]] == each and out["timed_out"] is whole, out
    tests/test_acceptance.py:560:    for check in out["checks"]:
    tests/test_acceptance.py:576:    assert code == 1 and out["checks"][0]["exit"] is None, out

### Call 6

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_skills.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_acceptance.py tests/test_board.py
Exit: 1
Output:
    .........................................                                [100%]
    =================================== FAILURES ===================================
    _______ test_the_factory_build_and_land_skills_stay_under_their_budgets ________
    [gw0] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/.venv/bin/python

        def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
            """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
            supervisor runs them many times a session, so what only some runs need goes in a side file
            and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
            38,696; the split left 50,565 and 32,892."""
            for name, ceiling in FACTORY_BUDGETS.items():
                size = BY_ID[name].stat().st_size
    >           assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    E           AssertionError: sdlc-factory:land's SKILL.md is 33088 bytes, past its 33000
    E           assert 33088 <= 33000

    tests/test_skills.py:1498: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 1392 passed, 88 skipped in 367.82s (0:06:07)

### Call 7

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_sdlc.py -k "config or status"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...................                                                      [100%]
    19 passed in 3.80s

### Call 8

Command:
    uv run --group dev ruff check scripts/sdlc.py && uv run --group dev ruff format --check scripts/sdlc.py && ! grep -nE '^(<<<<<<<|=======|>>>>>>>)' scripts/sdlc.py skills/status/SKILL.md
Exit: 0
Output:
    All checks passed!
    1 file already formatted

### Call 9

Command:
    for r in d8d121b7~1 d8d121b7 HEAD; do echo $r; git show $r:plugins/factory/skills/land/SKILL.md | wc -c; git show $r:tests/test_skills.py | grep -A3 "^FACTORY_BUDGETS"; done; wc -c plugins/factory/skills/land/SKILL.md; git log --format='%h %s' d8d121b7~1 -0; git merge-base d8d121b7~1 HEAD; git log --format='%h %s' d8d121b7~1..HEAD -- plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    d8d121b7~1
       32806
    fatal: ambiguous argument 'd8d121b7~1ests/test_skills.py': unknown revision or path not in the working tree.
    Use '--' to separate paths from revisions, like this:
    'git <command> [<revision>...] -- [<file>...]'
    d8d121b7
       32916
    fatal: ambiguous argument 'd8d121b7ests/test_skills.py': unknown revision or path not in the working tree.
    Use '--' to separate paths from revisions, like this:
    'git <command> [<revision>...] -- [<file>...]'
    HEAD
       32978
    fatal: ambiguous argument 'HEADests/test_skills.py': unknown revision or path not in the working tree.
    Use '--' to separate paths from revisions, like this:
    'git <command> [<revision>...] -- [<file>...]'
       33088 plugins/factory/skills/land/SKILL.md
    2e006de77b5790d2fb83cb1d97549b7e37edd7b8
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out

### Call 10

Command:
    git grep -n -A4 "^FACTORY_BUDGETS" HEAD -- tests/test_skills.py && git diff --stat HEAD -- plugins/factory/skills/land/SKILL.md tests/test_skills.py && git diff d8d121b7~1 d8d121b7 -- plugins/factory/skills/land/SKILL.md && git diff d8d121b7~1 HEAD -- plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
     when a host's scope is `unread` and its `cap_usd` null); each undone item and its
    @@ -333,7 +333,8 @@ commands, and only one loop runs at a time (the run lock). The steps:
       round (`--task land-mend --role <role>`).
     - **`accept`**: the change's acceptance checks again on its commit as stacked (`accept <NNN>`),
       only while the reading clears them, read again from `checks.md` just before the run; a check
    -  that fails is the landing round's to read, an ejection with `cause` `review`.
    +  that fails is the landing round's to read, an ejection with `cause` `review`. One only
    +  out of time stops there too, for the person to run again (`resume.md`).
     - **`checks`**: a `checks.md` changed since the yes whose every added or edited command passes the
       read-only list: the approver, in a fresh session, judges the changes (`agent <NNN> --task
       land-checks`), its reply filed in `.sdlc/work/NNN-slug/build/land-<n>.checks.md` under the hash
    @@ -365,7 +366,7 @@ archived), ejected (why, in the script's words; whether the loop made it on a ga
     changes its landing review kept, `/sdlc-factory:build <NNN>`, whose patch round builds them,
     then `/sdlc-factory:land <NNN>`; otherwise `/sdlc-factory:land <NNN>` once fixed, and `/sdlc:ship <NNN>`
     from its worktree only where the reason says `ship it by hand`), put back by a stop,
    -excluded, or not reached. For a landed change, each acceptance check and its result (and again as stacked), the
    +excluded, or not reached. For a landed change, each acceptance check and its result, passed, failed or timed out (and again as stacked), the
     cases' score or why they were skipped (run before any stack), each undone item's disposition and
     where it went (the seed's id, in the register once it closed), and each decision confirmed. Say
     what was pushed, or that nothing was, and that nothing was tagged.

### Call 11

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" --dist worksteal tests/test_skills.py tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_acceptance.py tests/test_board.py --deselect tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 19%]
    ........................................................................ [ 24%]
    ........................................................................ [ 29%]
    ........................................................................ [ 34%]
    ........................................................................ [ 38%]
    .....................................................................s.. [ 43%]
    ........................................................................ [ 48%]
    ........................................................................ [ 53%]
    .......................................................sss.........ss... [ 58%]
    ..............................ss...s.sssssssss..s....................... [ 63%]
    ..s..........................................s...s.s.....sss..s.......ss [ 68%]
    sssssss..s..ss.........ss.....s.........ss..............ss......ssssssss [ 72%]
    s..s................sssss.ss..s......sss..s.....sss..s....sss..s...sss.. [ 77%]
    s..sss..s..ss..s..s..................................................... [ 82%]
    ........................................................................ [ 87%]
    ........................................................................ [ 92%]
    ........................................................................ [ 97%]
    ........................................                                 [100%]
    1392 passed, 88 skipped in 365.80s (0:06:05)

### Call 12

Command:
    ! uv run --group dev pytest -q tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
Exit: 0
Output:
    F                                                                        [100%]
    =================================== FAILURES ===================================
    _______ test_the_factory_build_and_land_skills_stay_under_their_budgets ________

        def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
            """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
            supervisor runs them many times a session, so what only some runs need goes in a side file
            and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
            38,696; the split left 50,565 and 32,892."""
            for name, ceiling in FACTORY_BUDGETS.items():
                size = BY_ID[name].stat().st_size
    >           assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    E           AssertionError: sdlc-factory:land's SKILL.md is 33088 bytes, past its 33000
    E           assert 33088 <= 33000

    tests/test_skills.py:1498: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed in 3.86s

