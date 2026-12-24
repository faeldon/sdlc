# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4b0ef838-8298-4e5d-96c5-a4456e93cb58
Task: review

### Call 1

Command:
    cd .sdlc/work/536-pr-state-on-board-and-status; ls -R . ; cat intent.md checks.md decisions.md; cat build/round-2.gate.md; cat reviews/round-1/behaviour.md; git -C ../../.. log --oneline -8
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 2

Command:
    cat .sdlc/work/536-pr-state-on-board-and-status/spec.md; git diff main...HEAD --stat; git status --short
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.9s, so the command didn't run

### Call 3

Command:
    cat .sdlc/work/536-pr-state-on-board-and-status/spec.md; git diff main...HEAD --stat; git status --short
Exit: 0
Output:
     M scripts/board.html
     M scripts/board.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/close/SKILL.md
     M skills/status/SKILL.md
     M tests/conftest.py
     M tests/in_process.py
     M tests/test_board.py
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_pull_request.py
     M tests/test_release_pull_request.py
     M tests/test_sdlc.py
     M tests/test_stage_lifecycle.py
     M tests/test_windows.py
     M tests/test_work_folder.py
    ?? .sdlc/work/536-pr-state-on-board-and-status/
    ?? scripts/pr_reading.py
    ?? tests/test_pr_reading.py

### Call 4

Command:
    cd .sdlc/work/536-pr-state-on-board-and-status; cat checks.md decisions.md; cat build/round-2.gate.md; cat reviews/round-1/behaviour.md
Exit: 0
Output:
    **End-to-end run.** The spec names no command to run by hand with a fake GitHub, so I wrote a scratch script. It builds a `land = "pr"` repo with a bare remote and the suite's fake `gh`, then runs `new`, `ship`, `close`, `status` and a real
    - **Proposed change:** `status` showed the expected words and link for in review, changes requested, behind with auto-merge off, and merged.
    - **Caching:** a second `status` within the interval made no extra `gh pr view` or listing, and close's record was unchanged.
    - **Failure:** with `gh` failing, the line kept close's words plus `(GitHub couldn't be read: boom)`, and `On the remote` gave the reason.
    - **Teammates:** `012-sort-drafts` showed with its state, checkout command and link. The fork's pull request and the branch that isn't a change's were left out.
    - **Board:** the first poll answered at once with `(not read yet)`, and a later poll showed the reading and `remote_changes`. The card stayed in Landing, only one change was counted, and no file under the repo changed.

    I didn't run the page's JavaScript in a browser; I read it in the diff. Real GitHub's answers, including `behind`, remain the person's check, as the spec's Verification says.

    **`checks.md`, *The docs say GitHub is read*:** I didn't run it. Reading the doc and skill diffs, I expect it to pass:
    - The required wording is in `docs/REFERENCE.md`, `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md` and both skills.
    - The three old phrases it forbids are gone from the changed passages.

    **Suite.** The gate record `build/round-1.gate.md` shows attempt 2 passing with round scope. I didn't run any tests myself.

    ## Evidence

    ```
    $ mkdir /tmp/b536.QCu1pL/run3 && uv run --quiet --group dev python /tmp/b536.QCu1pL/e2e.py "$PWD" /tmp/b536.QCu1pL/run3
    ```

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status; grep -n "at most once\|at most twice" -B2 -A4 docs/REFERENCE.md; git diff -- AGENTS.md docs/FEATURES.md docs/REFERENCE.md scripts/sdlc.py; ls -la /tmp/b536.QCu1pL; ls .sdlc/work/536-pr-state-on-board-and-status/reviews/*
Exit: 75
Output:
    536-pr-state-on-board-and-status: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status; grep -n "at most once\|at most twice" -B2 -A4 docs/REFERENCE.md; git diff -- AGENTS.md docs/FEATURES.md docs/REFERENCE.md scripts/sdlc.py; ls -la /tmp/b536.QCu1pL; ls .sdlc/work/536-pr-state-on-board-and-status/reviews/*
Exit: 0
Output:
    827-`git ls-remote --tags --refs` on the running manifest's `repository` (the newest `vX.Y.Z` tag) and
    828:one `claude plugin list --json`, at most once a day: the answer is cached in `sdlc-update.json` in
    829-the repo's git common dir, shared by its worktrees and in no checkout. The hook never updates,
    830-never blocks a session and exits 0 every time; it prints nothing offline (a failed check is cached
    831-too, and retried the next day), without `claude` on PATH, outside a git repo, when the install here
    832-is read from a folder, or when the plugin itself is a clone read in place, which is never told to
    diff --git a/AGENTS.md b/AGENTS.md
    index 1c421027..872c4c3b 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -66,13 +66,14 @@ answers to the guides, read block by block (`doc_units()`). REFERENCE.md, *The d
     *Templates*.

     **Modules loaded by path.** `retro.py`, `board.py`, `closing.py`, `updates.py`, `ci_reading.py`,
    -`upstream.py`, `pull_review.py`, `metrics.py`, `indicators.py`, `run_records.py` and the trackers
    -are loaded by path, never imported: `uv run --script` and the tests put different directories on
    -`sys.path`.
    +`upstream.py`, `pull_review.py`, `pr_reading.py`, `metrics.py`, `indicators.py`, `run_records.py`
    ...
    </persisted-output>

### Call 7

Command:
    ls -la /tmp/b536.QCu1pL; cat /tmp/b536.QCu1pL/e2e.py
Exit: 0
Output:
            return json.load(r)
    try:
        for _ in range(100):
            try:
                first = poll(); break
            except OSError:
                if b.poll() is not None:
                    print(b.stdout.read()); raise SystemExit("board ended")
                time.sleep(0.1)
        was = snap()
        def show(st):
            c = st["changes"][0]
            print(" card:", c["column"], c["needs"] if "needs" in c else None, c["proposal"])
            print(" remote:", st["remote_changes"], "| note:", st["remote_note"], "| changes:", len(st["changes"]))
        print("--- board first poll"); show(first)
        time.sleep(2)
        print("--- board later poll"); show(poll())
        print("board wrote nothing:", was == snap(), "cache exists:", cache.exists())
    finally:
        b.terminate(); b.wait(timeout=20)

### Call 8

Command:
    mkdir /tmp/b536.QCu1pL/run4 && uv run --quiet --group dev python /tmp/b536.QCu1pL/e2e.py "$PWD" /tmp/b536.QCu1pL/run4
Exit: 0
Output:
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: behind + auto off
        001  thing                        → in review, behind its base, auto-merge is off: /sdlc:close 001 brings it up to date  https://github.com/o/r/pull/1001
    ■ On the remote: 1
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: merged
        001  thing                        → merged: /sdlc:close 001 finishes it  https://github.com/o/r/pull/1001
    ■ On the remote: 1
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12
    --- status: gh fails
        001  thing                        → waiting on review: /sdlc:close 001 once it has merged (GitHub couldn't be read: boom)  https://github.com/o/r/pull/1001
    ■ On the remote: 0
        GitHub's open pull requests couldn't be read: boom
    --- board first poll
     card: landing [] {'said': 'waiting on review: /sdlc:close 001 once it has merged (not read yet)', 'url': 'https://github.com/o/r/pull/1001'}
     remote: [] | note: GitHub's open pull requests aren't read yet | changes: 1
    --- board later poll
     card: landing [] {'said': 'in review, auto-merge is off: once approved, Rebase and merge on GitHub, then /sdlc:close 001', 'url': 'https://github.com/o/r/pull/1001'}
     remote: [{'change': '012-sort-drafts', 'title': 'Sort <b>drafts</b>', 'said': 'approved by 1, checks passing', 'url': 'https://github.com/o/r/pull/12', 'command': 'sdlc.py checkout 012'}] | note: None | changes: 1
    board wrote nothing: True cache exists: False

### Call 9

Command:
    R=/tmp/b536.QCu1pL/run4; cd $R/repo && git switch -q -c 012-sort-drafts && mkdir -p .sdlc/work/012-sort-drafts && printf -- '---\nid: 012\nslug: sort-drafts\ntier: 1\nstage: build\n---\n\n# 012\n' > .sdlc/work/012-sort-drafts/intent.md && git add .sdlc/work/012-sort-drafts && git -c user.name=t -c user.email=t@example.com commit -qm wip && git push -q origin 012-sort-drafts && git switch -q main && git branch -qD 012-sort-drafts && git fetch -q origin && env PATH="$R/bin:$PATH" FAKE_GH_STATE="$R/gh.json" FAKE_GH_REMOTE="$R/github.com/o/r.git" uv run --quiet --script <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status/scripts/sdlc.py status
Exit: 0
Output:
    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 1
        001  thing                        → in review, auto-merge is off: once approved, Rebase and merge on GitHub, then /sdlc:close 001  https://github.com/o/r/pull/1001

    ■ On the remote: 1
        012-sort-drafts  approved by 1, checks passing → sdlc.py checkout 012  https://github.com/o/r/pull/12

    ■ Setup: no record of the plugin version that set this repo up (now 2.1.0)  /sdlc:setup

    ■ Problems: 0
        none ✅

    ■ Needs you: 0
        nothing
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/536-pr-state-on-board-and-status

### Call 10

Command:
    git diff -- docs/CONTRIBUTING.md skills/
Exit: 0
Output:
    +waits on: name the command when the person asks to go on with that change. A last line saying GitHub's
    +open pull requests couldn't be read, aren't read yet or were cut at a limit means some may be
    +missing: say so.

     **`■ Stalled`, when it shows, sits just above `■ Needs you`**: each factory change left idle at a
     step its supervisor owes, with nothing running on it, and under it `stalled at <step> for <n>
    @@ -233,9 +236,10 @@ flight gives no step, but for a landing under pick 2, the side file's among them
        to do: close refuses every other change while one is open. Then a `→ /sdlc:close NNN` line under
        `Landing`: `/sdlc:close NNN` lands it; a `→ /sdlc-factory:land NNN` line, a change a stopped train
        put back, lands through the factory. Never a line that says to wait for a patch round. One that
    -   waits on a pull request names its step in its line: give that step, but one only `waiting on
    -   review` goes after every other pick's step, as `/sdlc:close NNN`, which finds out whether it has
    -   merged.
    +   waits on a pull request says what GitHub says of it and names its step in its line: give that step,
    +   the person's. One whose step is `/sdlc:close NNN once it has merged` is a wait on GitHub, and goes
    +   after every other pick's step. `(GitHub couldn't be read: …)` or `(not read yet)` after a line
    +   means it is what close last saw: say so.
     3. Every change under `■ Needs you` or `■ Stalled`, though it was touched a moment ago, and a quiet
        one already at `stage: build` or later — finish what's started before opening more. Its command is
        the one its `needs you:`, `stalled at` or `→` line names, and its `⚠` lines are the why.

