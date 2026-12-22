# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9403336d-18f9-4d41-90a0-810a2f2d3c58
Task: patch

### Call 1

Command:
    grep -n "400\|Architecture\|architecture" tests/test_feature_map.py tests/test_*.py | sort -u | head -40; cat .sdlc/work/534-release-through-a-pull-request/decisions.md; ls .sdlc/work/534-release-through-a-pull-request .sdlc/work/534-release-through-a-pull-request/build; cat .sdlc/work/534-release-through-a-pull-request/checks.md
Exit: 0
Output:
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs say release lands this way

    R22: each is a line of prose or a table's row, which nothing but an edit of the doc takes away.

    ```sh
    set -e
    flat() { tr -s '[:space:]' ' '; }
    part() { awk -v h="$2" 'index($0, h) == 1 {on = 1; next} on && /^##* / {exit} on' "$1" | flat; }
    if flat < docs/REFERENCE.md | grep -qF 'A release still pushes the base branch'; then exit 1; fi
    part docs/REFERENCE.md '## Releases' | grep -qF 'sdlc-release'
    part docs/REFERENCE.md '### Landing through a pull request' | grep -qF 'A release goes the same way'
    rule=$(flat < AGENTS.md | sed 's/.*\*\*Only the named steps push\*\*//; s/Ship never pushes\..*//')
    for name in _push _push_change _push_tags _propose_release _drop_release_branch; do
      printf '%s' "$rule" | grep -qF "\`$name()\`"
    done
    grep -qE '^\| `RELEASE_LIFECYCLE` \|' docs/CONTRIBUTING.md
    ```

### Call 2

Command:
    awk '/^## /{if(n)print n, c; n=$0; c=0; next}{c++}END{print n,c}' AGENTS.md; grep -n "" AGENTS.md | sed -n '55,300p'
Exit: 0
Output:
    281:an uncommitted register edit, and `drop` a held entry. `sdlc.py` only reads nits, and the skills
    282:write them. Release, publish and measuring never read the register
    283:(`test_release_publish_and_measuring_never_read_the_register`). Entries, bugs, nits and their
    284:ranking: REFERENCE.md, *`.sdlc/work/` and worktrees*.
    285:
    286:**Intake: `recorded_issues()`.** Each issue the repo records has exactly one record (an entry's
    287:`Issue:` line, a change's `closes:` line, or an `Sdlc-Triaged:` trailer), and `recorded_issues()`
    288:is the one reader of all three and decides what each issue shows; the tracker only sets it. The
    289:record is always committed before the issue is told, so a rerun finishes a run that stopped and
    290:nothing is filed twice. REFERENCE.md, *`.sdlc/work/` and worktrees* (Issues people file).
    291:
    292:**Metrics: `scripts/metrics.py`.** Close's `measure` step writes a change's numbers as `Sdlc-*`
    293:trailers on its `Close` commit: numbers and names only. The event list and trailer format are a
    294:contract (the module's docstring): extend them, never redefine. Measuring never refuses: a
    295:failure is `Sdlc-Coverage: none: <reason>`. A change's own numbers are printed only with
    296:`--metrics` (`_lean()`), and every summary is built from the full records first. REFERENCE.md,
    297:*Metrics*.
    298:
    299:**Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/setup.json` each time setup
    300:writes, and `drift` compares three ways (the default now, the recorded hash, the host's text), so

### Call 3

Command:
    sed -n 365,400p tests/test_feature_map.py; grep -rn "AGENTS" tests/*.py | grep -v "^tests/test_setup\|tmp_path" | head -50; sed -n 1,140p scripts/closing.py
Exit: 0
Output:
    _lock, _unlock = (_msvcrt_lock, _msvcrt_unlock) if os.name == "nt" else (_flock_lock, _flock_unlock)


    def _lock_path(home: Path) -> Path:
        """The file `_main_lock()` locks: `sdlc.lock` in the git common dir, which every worktree
        shares and no tree or `git status` shows, or `.sdlc/lock` outside git. A file, since Windows
        won't open a directory to lock it. The common dir is `sdlc.git_common_dir()`'s, the one
        reader (413)."""
        common = sdlc.git_common_dir(home)
        return common / "sdlc.lock" if common else sdlc.main_root(home) / ".sdlc" / "lock"


    # How deep each thread holds each lock file: only the outermost hold takes the OS lock, so a
    # hold can nest (`_close_commit()` inside close's) and never waits on itself, while another thread
    # or process still waits. A close handed off (`_handoff()`) tells its child the parent holds it,
    # through `LOCK_HELD_ENV`, naming the lock file; the child takes none for that file until its
    # `Close` commit is made, when, asked by `LOCK_RELEASE_ENV`, it stops counting the hold and says
    # so (`_hand_back()`), and the parent lets its own OS lock go. A hold inherited is kept apart
    # (`_inherited()`), so a process never asks a child to end a hold it didn't take itself.
    _LOCK_DEPTH = threading.local()

### Call 4

Command:
    sed -n 1,140p scripts/board.py; echo =======RETRO; sed -n 1,150p scripts/retro.py
Exit: 0
Output:
            "shows",
        },
        {
            # `simplicity.subtraction.rules` counts the rules at each end (430 R9); stops are counted
            # apart, and nothing joins the two.
            "signal": "the rule behind each stop",
            "needs": "a record naming the rule each refusal, ask or required field applied",
        },
        {
            # `start` words each refusal inline, and its run records none of them by name.
            "signal": "`start`'s refusals",
            "needs": "a name for each refusal `start` can give, recorded when it fires",
        },
    ]


    def _load_indicators():
        """`scripts/indicators.py`, the architecture pass's counts, by path like `metrics.py`: beside
        this file, since it loads before `sdlc` is bound."""
        spec = importlib.util.spec_from_file_location(

### Call 5

Command:
    grep -n "^#\+ " docs/REFERENCE.md docs/CONTRIBUTING.md; grep -n "hosts.local\|sdlc.py hosts\|sdlc.py harness\|harness_figures\|hosts --fetch\|land_deploy\|sdlc-release.json\|repo_id\|DEPLOY_LOCK\|autopilot-ranking\|run lock\|held.md\|seeds/<lead>" docs/REFERENCE.md docs/CONTRIBUTING.md plugins/factory/README.md | cut -c1-220
Exit: 0
Output:
    docs/REFERENCE.md:2505:writes nothing and exits 1. A bare run reaches no model. `sdlc.py harness --probe` adds one paid
    docs/REFERENCE.md:2515:`{"state": "unmeasured", "why": "no snapshot: run sdlc.py harness"}`. Otherwise it gives `newest`
    docs/CONTRIBUTING.md:123:subprocesses, the run lock passed by `TRAIN_RUN_ENV`, `_sdlc()` through `uv run --script`, a
    docs/CONTRIBUTING.md:325:The repos on your machine that use the plugin are evidence too. List them in `.sdlc/hosts.local`
    docs/CONTRIBUTING.md:332:says `unmeasured`. `sdlc.py hosts` prints each listed repo's state and path, with where it was
    docs/CONTRIBUTING.md:336:run as `sdlc.py hosts --fetch`, each read repo's remote-tracking base: one `git fetch` of the base
    plugins/factory/README.md:80:--approves build --run <digest>`, which sets `depends_on:` in place and writes `runs/held.md`
    plugins/factory/README.md:227:  why and the way on. When the base branch names `[commands] land_deploy`, each change's
    plugins/factory/README.md:234:  deploy that exits with a code the base branch's `[commands] land_deploy_handover` lists is
    plugins/factory/README.md:242:  a change whose own `.sdlc/config.toml` sets, changes or removes `land_deploy`,
    plugins/factory/README.md:243:  `land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
    plugins/factory/README.md:255:  in flight, and one loop runs at a time, under a run lock in the git common dir. **The landing
    plugins/factory/README.md:1127:  runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; for a hold
    plugins/factory/README.md:1523:and writes it to `.sdlc/reports/autopilot-ranking.md` in the main checkout (ignored by the
    plugins/factory/README.md:1646:under the run lock, and `--cancel`), each change's landing (`land`, `resolve --onto`,
    plugins/factory/README.md:1684:overlap's measure) and the hold (`runs/held.md`, `hold`, `hold --release` and `hold --wait`) live
    plugins/factory/README.md:1741:train's run lock is refused to a second `--run`, `--begin`, `--eject` and `--stop` while held.
    plugins/factory/README.md:1782:- **The train's run lock**, for the board and `status` (`train_run_held()`); the train state
    plugins/factory/README.md:1790:- **Autopilot's state and run lock in the git common dir** (`AUTOPILOT_STATE`,
    plugins/factory/README.md:1793:- **A seed group's private folder**, `.sdlc/reports/seeds/<lead>/`, for the board's seed cards

### Call 6

Command:
    sed -n 2470,2525p docs/REFERENCE.md; echo; echo ==CONTRIB; sed -n 322,341p docs/CONTRIBUTING.md; echo ==REL; sed -n 1905,1967p docs/REFERENCE.md; echo ==DEPLOY; sed -n 158,215p docs/REFERENCE.md
Exit: 0
Output:
    Exit 0 removes the entry, and close reports `deploy: {state: done}`. Either way the change has
    landed and close exits 0. A deploy past thirty minutes is killed with its whole process group,
    never its shell alone, and is stopped. A host's `SDLC-OWED:` lines are no longer read; they show as printed, like any other line.

    Close never retries a deploy, a rerun of close included: a deploy has effects outside the repo.
    Close writes `started` just before it starts the command, and a rerun runs the deploy only when
    it takes the lock itself and finds the entry `deploying` with no `started`. An entry with
    `started` and its lock free is a close that ended mid-deploy: the rerun records it as stopped,
    with why, and runs nothing, since it may have run. A rerun beside a close still running it runs
    nothing and writes nothing. An entry in any other state, which only an earlier plugin wrote, is
    read as it was written: close never runs it, it refuses every other close as any state does,
    `status` and the board show it among what needs you, and `sdlc.py deployed <NNN>` removes it.

    While any entry is there for another change, in any state, a running one included, close
    refuses the next change (and `--check` says so), with the entry's line, which says only what
    happened. `status` shows a running deploy under Landing, with its command and since when, and
    every other entry under Needs you, a stopped or waiting one followed by its kept lines, stdout's
    then stderr's. A waiting one's line says `<change>'s deploy is waiting on you (exit <n>):`, then
    the person's command, else its last line. Once the person has done what a stopped deploy's output

### Call 7

Command:
    grep -n "def read_host\|def fetch_host\|def hosts_figures\|def harness_figures\|def cmd_harness\|def cmd_hosts" scripts/*.py; grep -n -A14 "def fetch_host\|def cmd_harness\|def cmd_hosts\|def read_host\|def hosts_figures\|def harness_figures" scripts/retro.py scripts/sdlc.py | head -120; grep -rn '"AGENTS.md"' tests/*.py | cut -c1-170; sed -n 590,615p tests/test_modules.py; sed -n 1498,1520p tests/test_factory_seed.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_seed_commands_are_documented() -> None:
        """R16: AGENTS.md names the seed draft folder among the writes before a WAIT, and the factory
        README names both commands and the folder."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
        assert ".sdlc/reports/seeds/" in agents and "open-seed" in agents
        for word in ("`seed`", "`open-seed`", ".sdlc/reports/seeds/"):
            assert word in readme, word
        factory_paragraph = agents.split("**The factory: `plugins/factory/`.**", 1)[1].split("\n\n")[0]
        for word in ("worktree_setup", "open-seed"):
            assert word in factory_paragraph, f"285 R14: {word}"
        assert "/sdlc-factory:build <register id> …" in agents
        assert not factory.re.search(r"worktree_setup`, goes through", readme), "285 R14"
        reference = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        setup = next(ln for ln in reference.splitlines() if ln.startswith("worktree_setup ="))
        assert "/sdlc-factory:build" in setup, setup


    # ---------------------------------------------------------------- 294: a seed that waits

### Call 8

Command:
    grep -n "gate\b.*test\|hand gate\|sdlc.py gate" docs/REFERENCE.md | cut -c1-200 | head -30; grep -n -A22 "^def seen_stage\|^def hand_gate\|^def needs_of\|^def cmd_gate\|^def column" scripts/sdlc.py | head -150; ls <path-to-clone>/.claude/worktrees | grep -E "53[3-7]"
Exit: 0
Output:
    8398-    when neither says more, and always for a factory run, whose stage line the factory moves
    8399-    itself."""
    8400-    stage = entry["stage"]
    8401-    # A Tier 2 at `plan` has no spec yet: what it touches isn't its build.
    8402-    moving = ("plan", "design", "build") if entry["tier"] == 1 else ("design", "build")
    8403-    if entry["mode"] != "manual" or stage not in moving:
    8404-        return None
    8405-    gate = entry.get("gate") or {}
    8406-    red = gate.get("current") and gate.get("verdict") == "FAIL"
    8407-    green = gate.get("current") and gate.get("verdict") == "PASS"
    8408-    if not red and ((folder / "findings.md").is_file() or green):
    8409-        return "ready"
    8410-    if stage == "build":
    8411-        return None
    8412-    own = (f"{work_rel(home)}/", *(f".sdlc/{name}" for name in STATE_FILES))
    8413-    paths = touched_paths(entry, folder, home, trunk)
    534-release-through-a-pull-request
    535-checkout-from-remote
    536-pr-state-on-board-and-status
    537-review-a-teammates-pull-request

### Call 9

Command:
    cd .. && for n in 535-checkout-from-remote 536-pr-state-on-board-and-status 537-review-a-teammates-pull-request; do echo "=== $n"; awk '/^## Architecture/{o=1} /^## Invariants/{o=0} o' $n/AGENTS.md | wc -l; diff 534-release-through-a-pull-request/AGENTS.md $n/AGENTS.md; done; cd 534-release-through-a-pull-request; cp AGENTS.md "$TMPDIR/534-agents-before.md"; cp docs/REFERENCE.md "$TMPDIR/534-reference-before.md"
Exit: 0
Output:
    <   writes as their `preview` (cut past 40 lines to its approving part, naming where the rest is;
    ---
    >   answers, publish's and review-pr's `no` first, only a chosen yes approves), its yes options
    >   carrying what the yes writes as their `preview` (cut past 40 lines to its approving part, naming
    >   where the rest is;
    472,479c477,481
    <   `_push()`, never forced, is called only by `cmd_publish`, and through `_push_plan()` by
    <   `cmd_close`, `cmd_release` and, for the tags of a release its pull request landed, release's
    <   `_push_tags()`, so each pushes only when `git.push` names it, behind the question it already
    <   asks. `_push_change()`, the one forced push, is called only where the repo lands through a pull
    <   request: by close's `_propose()`, for the change's own branch alone, and by release's
    <   `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which the second
    <   deletes. Each names in its lease the exact commit expected there, and the base branch is always
    <   refused. Ship never pushes.
    ---
    >   `_push()`, never forced, is called only by `cmd_publish`, and by `cmd_close` and `cmd_release`
    >   through `_push_plan()`, so each pushes only when `git.push` names it, behind the question it
    >   already asks. `_push_change()`, the one forced push, is called only by close's `_propose()`, for
    >   a change that lands through a pull request: its own branch alone, with a lease naming the exact
    >   commit expected there. Ship never pushes.

### Call 10

Command:
    sed -n 360,380p tests/test_factory_docs.py; sed -n 895,905p tests/test_modules.py; sed -n 1085,1110p tests/test_modules.py; sed -n 2735,2790p tests/test_modules.py; sed -n 2190,2215p tests/test_skills.py; sed -n 2340,2365p tests/test_skills.py; grep -n "def deploy_running" -A8 scripts/*.py; grep -n "def train_run_held" -A14 scripts/sdlc.py; grep -n "def _step_deploy" -A25 scripts/closing.py
Exit: 0
Output:
    1861-
    1862-    def stopped(why: str, **more) -> dict:
    1863-        return {"state": "stopped", "exit": None, "command": command, "why": why, **more}
    1864-
    1865-    if c.unrecorded:
    1866-        # No entry to keep: the report alone says it never ran (488 R4).
    1867-        report["deploy"] = stopped("the deploy record couldn't be written")
    1868-        return
    1869-    if c.unheld:
    1870-        # Its entry was written stopped with its `Close` commit (R5).
    1871-        report["deploy"] = stopped("its lock couldn't be taken")
    1872-        return
    1873-    if not _hold_deploy(c):
    1874-        report["deploy"] = {**plan, "ran": False, "why": "its deploy is running in another close"}
    1875-        return
    1876-    # Read only once the lock is this close's (R6): an outcome is written before a lock goes.
    1877-    entry = sdlc.deploy_record(c.main).get(c.branch)
    1878-    if not entry or entry.get("state") != "deploying":
    1879-        # Done, or stopped, in an earlier close: never run again.
    1880-        report["deploy"] = {**plan, "ran": False, "why": "its record holds no deploy to run"}

### Call 11

Command:
    cat > "$TMPDIR/534-trim.py" <<'EOF'
    from pathlib import Path
    import textwrap

    def sub(path, start, end, new, wrap=True):
        p = Path(path)
        t = p.read_text(encoding="utf-8")
        assert t.count(start) == 1, (start, t.count(start))
        i = t.index(start)
        j = t.index(end, i) + len(end)
        if wrap:
            new = textwrap.fill(" ".join(new.split()), 100, break_long_words=False, break_on_hyphens=False)
        p.write_text(t[:i] + new + t[j:], encoding="utf-8", newline="\n")

    A = "AGENTS.md"
    # Closing: from the refused push to the paragraph's end.
    sub(A, "step stopped. A refused push is `push_failed`", "`DEPLOY_LIFECYCLE`'s `closes`).", """
    step stopped. A refused push is `push_failed` and a failed cleanup `cleanup_failed`, never a failed
    close: the change has landed. The `Close` commit removes the folder and, in the same commit, files
    and retires the change's register entries (`_close_commit()`, `register_plan()`), so its first
    parent is still the change's commit. Close holds `_main_lock()` from its merge to that commit
    (reentrant within a thread, `_lock_depth()`; a handoff inherits it through `LOCK_HELD_ENV` until the
    child's `Close` commit, when the child, asked by `LOCK_RELEASE_ENV`, says so and the parent lets go,
    `_hand_back()`), so no `File` commit comes between the two, and refuses a branch carrying another
    change's commits (`_carries_others()`), which a stopped train leaves. The host's `close_cleanup` is
    read from the base branch's config as it was before the merge (`_config_at()`), so a change can't
    turn on its own, and it is the one thing close deletes beyond the change's own folder, worktree and
    branch, only behind the question's yes. The host's `land_deploy`, read the same way, is the one host
    command close runs for a landed change (`_step_deploy()`), once, after the push and before the
    cleanup, never retried, nothing read into what it prints but a handover exit's one `command` line:
    `stopped` is a report key, never a failed close. Its record, `DEPLOY_RECORD` in the git common dir,
    holds it `deploying`, `stopped` or `waiting` until it is done or the person's `deployed`, and a
    rerun runs it only holding `DEPLOY_LOCK`, held for the deploy's life, with no `started`. Close
    refuses another change while the record holds one (`_open_deploys()`, by `DEPLOY_LIFECYCLE`'s
    `closes`). REFERENCE.md, *Configuration*.""")
    # Releasing: this change's own lines, the pointer last.
    sub(A, "path kept for good (whatever reads what history holds) is not a shim.", "asks first (`_release_agreed()`).", """
    path kept for good (whatever reads what history holds) is not a shim. Where the base branch's `[git]
    land` is `"pr"`, or a release is already proposed, `cmd_release()` hands it to
    `closing._release_pr()` (534), which pushes `sdlc-release` alone and, by
    `run_records.release_state()`, waits, makes the commit again or tags what GitHub merged: only a
    commit the remote's base branch holds, merged as it was proposed. A run on another plan than the one
    `RELEASE_RECORD` says a yes covered asks first (`_release_agreed()`). REFERENCE.md, *Releases*.""")
    # Retrospectives: the hosts and the harness.
    sub(A, "checked against the code by `tests/test_feature_map.py`.", "*Retrospectives* and *The product doc*.", """
    checked against the code by `tests/test_feature_map.py`. In the plugin's own repo alone, with a
    gitignored `.sdlc/hosts.local`, it also reads the listed host repos' history, by git reads alone
    (`read_host()`), into `hosts`: counts and fixed words only, never a host's name or path, and never
    pooled with this repo's figures. The person alone runs `sdlc.py hosts`, which prints paths, to the
    terminal, and whose `--fetch` is the one write to a host, its remote-tracking base alone, and
    `sdlc.py harness`, which writes only its ignored snapshot and makes a paid call only with `--probe`:
    neither is in `READ_ONLY` or `ALLOW_RULES`. `scripts/retro.py`'s docstring; CONTRIBUTING.md, *How a
    change is made here*; REFERENCE.md, *Retrospectives* and *The product doc*.""")
    # The board: the page, the register, the seed cards, the repo id and the train's card.
    sub(A, "`scripts/run_records.py`, as `status`, the hand gate,", "worktrees* (The board).", """
    `scripts/run_records.py`, as `status`, the hand gate, close and the factory itself do, and the page
    builds every node with `textContent`, never from a string of HTML. Its register is one `next_up()`
    call, as `status` makes it, reshaped and never ranked again (`register()`), and a seed group the
    factory drafts is a card, never a change, so it enters neither `column()` nor `needs_of()`
    (`seed_drafts()`). A second `board` calls a port's board its own only when their `repo_id`s match
    (`cmd_board()`), and a train card says it runs unattended only while another process holds the
    train's run lock, opened read-only and never created (`train_run_held()`, which `status` asks too).
    Its docstring; REFERENCE.md, *`.sdlc/work/` and worktrees* (The board).""")
    R = "docs/REFERENCE.md"
    sub(R, "- `deploying`, from the `Close` commit, written under the same lock, until the command returns,",
        "with its `command` and when (`at`).",
        "- `deploying`, from the `Close` commit, written under the main lock close holds for that commit,\n"
        "  until the command returns, with its `command` and when (`at`).", wrap=False)
    EOF
    uv run --quiet --group dev python "$TMPDIR/534-trim.py" && awk '/^## Architecture/{o=1} /^## Invariants/{o=0} o' AGENTS.md | wc -l; diff "$TMPDIR/534-agents-before.md" AGENTS.md; diff "$TMPDIR/534-reference-before.md" docs/REFERENCE.md; sed -n '/^- `deploying`/,/^- `stopped`/p' docs/REFERENCE.md
Exit: 0
Output:
    > factory drafts is a card, never a change, so it enters neither `column()` nor `needs_of()`
    > (`seed_drafts()`). A second `board` calls a port's board its own only when their `repo_id`s match
    > (`cmd_board()`), and a train card says it runs unattended only while another process holds the
    > train's run lock, opened read-only and never created (`train_run_held()`, which `status` asks too).
    > Its docstring; REFERENCE.md, *`.sdlc/work/` and worktrees* (The board).
    176,177c176,177
    < - `deploying`, from the `Close` commit, written under the same lock, until the command returns,
    <   with its `command` and when (`at`). Through a pull request the `Close` commit is made when the
    ---
    > - `deploying`, from the `Close` commit, written under the main lock close holds for that commit,
    >   until the command returns, with its `command` and when (`at`). Through a pull request the `Close` commit is made when the
    - `deploying`, from the `Close` commit, written under the main lock close holds for that commit,
      until the command returns, with its `command` and when (`at`). Through a pull request the `Close` commit is made when the
      change is proposed, and the record only once it has merged, by the close that finishes it
      (`record landing`). Close holds a lock of its own for the deploy's whole life,
      `sdlc-deploy.<NNN-slug>.lock` in the git common dir. `status` and the board try it read-only,
      never creating it: held is a deploy still running; free, with no outcome written, is a close
      that stopped before its deploy finished, and the way on is to rerun `/sdlc:close <NNN>`. No
      clock decides which.
    - `stopped`: it ended any way but exit 0, or never ran. It keeps its `command`, its `exit` (null

### Call 12

Command:
    cat > "$TMPDIR/534-trim2.py" <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("AGENTS.md"); t = p.read_text(encoding="utf-8")
    old = """(reentrant within a thread, `_lock_depth()`; a handoff inherits it through `LOCK_HELD_ENV` until the
    child's `Close` commit, when the child, asked by `LOCK_RELEASE_ENV`, says so and the parent lets go,
    `_hand_back()`)"""
    assert t.count(old) == 1
    t = t.replace(old, "(reentrant within a thread; a handoff inherits it until the child's `Close` commit, `_hand_back()`)")
    old = "`closes`). REFERENCE.md, *Configuration*.\nIn this repo, close"
    assert t.count(old) == 1
    t = t.replace(old, "`closes`): REFERENCE.md, *Configuration*. In this repo, close")
    i = t.index("**Closing: `cmd_close()`,**"); j = t.index("\n\n", i)
    t = t[:i] + textwrap.fill(" ".join(t[i:j].split()), 100, break_long_words=False, break_on_hyphens=False) + t[j:]
    p.write_text(t, encoding="utf-8", newline="\n")
    r = Path("docs/REFERENCE.md"); t = r.read_text(encoding="utf-8")
    i = t.index("- `deploying`, from the `Close` commit"); j = t.index("\n- `stopped`", i)
    t = t[:i] + textwrap.fill(" ".join(t[i:j].split()), 100, subsequent_indent="  ", break_long_words=False, break_on_hyphens=False) + t[j:]
    r.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --quiet --group dev python "$TMPDIR/534-trim2.py"; awk '/^## Architecture/{o=1} /^## Invariants/{o=0} o' AGENTS.md | wc -l; awk '/^\*\*Closing/{o=1} /^\*\*Landing through/{o=0} o' AGENTS.md; diff "$TMPDIR/534-reference-before.md" docs/REFERENCE.md; grep -rn "_lock_depth\|LOCK_HELD_ENV\|LOCK_RELEASE_ENV" tests/test_modules.py docs | cut -c1-160
Exit: 0
Output:
    < - `deploying`, from the `Close` commit, written under the same lock, until the command returns,
    <   with its `command` and when (`at`). Through a pull request the `Close` commit is made when the
    <   change is proposed, and the record only once it has merged, by the close that finishes it
    <   (`record landing`). Close holds a lock of its own for the deploy's whole life,
    ---
    > - `deploying`, from the `Close` commit, written under the main lock close holds for that commit,
    >   until the command returns, with its `command` and when (`at`). Through a pull request the `Close`
    >   commit is made when the change is proposed, and the record only once it has merged, by the close
    >   that finishes it (`record landing`). Close holds a lock of its own for the deploy's whole life,
    181,183c181,183
    <   never creating it: held is a deploy still running; free, with no outcome written, is a close
    <   that stopped before its deploy finished, and the way on is to rerun `/sdlc:close <NNN>`. No
    <   clock decides which.
    ---
    >   never creating it: held is a deploy still running; free, with no outcome written, is a close that
    >   stopped before its deploy finished, and the way on is to rerun `/sdlc:close <NNN>`. No clock
    >   decides which.
    tests/test_modules.py:49:    "LOCK_HELD_ENV",
    tests/test_modules.py:50:    "LOCK_RELEASE_ENV",
    tests/test_modules.py:54:    "_lock_depth",

### Call 13

Command:
    cat > "$TMPDIR/534-trim3.py" <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("AGENTS.md"); t = p.read_text(encoding="utf-8")
    i = t.index("CONTRIBUTING.md, *The lifecycle tables*. A file with two"); j = t.index("\n\n", i)
    t = t[:i] + textwrap.fill(" ".join(t[i:j].split()), 100, break_long_words=False, break_on_hyphens=False) + t[j:]
    p.write_text(t, encoding="utf-8", newline="\n")
    # No name or word lost outside the four trimmed paragraphs: list each backticked name that left the map.
    import re, os
    old = Path(os.environ["TMPDIR"], "534-agents-before.md").read_text(encoding="utf-8")
    span = lambda s: set(re.findall(r"`([^`]+)`", " ".join(s.split())))
    print(sorted(span(old) - span(t)))
    EOF
    uv run --quiet --group dev python "$TMPDIR/534-trim3.py"; awk '/^## Architecture/{o=1} /^## Invariants/{o=0} o' AGENTS.md | wc -l; sed -n 100,106p AGENTS.md; grep -n "AGENTS" .sdlc/work/534-release-through-a-pull-request/plan.md .sdlc/work/534-release-through-a-pull-request/notes.md; for w in 'hosts_figures' '_lock_depth()' 'LOCK_HELD_ENV' 'LOCK_RELEASE_ENV' 'land_deploy_handover' 'deploy_running()' 'fetch_host()' 'harness_figures()' 'cmd_harness()' '.sdlc/reports/seeds/' '/state.json'; do echo "$w: $(grep -lF -- "$w" docs/REFERENCE.md docs/CONTRIBUTING.md scripts/*.py | tr '\n' ' ')"; done
Exit: 0
Output:
         386
    guards are declared. A guard a table names is read from it, never listed again inline; a command
    with none there (`mark-spec`, `write-spec`, `tell`) still compares the stage itself:
    CONTRIBUTING.md, *The lifecycle tables*. A file with two or more lines starting with `<` is an
    unfilled scaffold. Frontmatter values (`id`, `depends_on:`, issue fields) are read as text
    (`frontmatter_list()`), never through YAML, which reads `012` as octal 10 and `1.10` as 1.1.

    **`.sdlc/work/` is committed, one folder per branch.** A change's folder lives on its branch, in
    .sdlc/work/534-release-through-a-pull-request/plan.md:52:  `AGENTS.md`, and the docstring of `closing.py`.
    hosts_figures: scripts/retro.py
    _lock_depth(): scripts/closing.py
    LOCK_HELD_ENV: scripts/closing.py
    LOCK_RELEASE_ENV: scripts/closing.py
    land_deploy_handover: docs/REFERENCE.md scripts/closing.py scripts/sdlc.py
    deploy_running(): scripts/sdlc.py
    fetch_host(): scripts/retro.py
    harness_figures():
    cmd_harness():
    .sdlc/reports/seeds/: docs/REFERENCE.md scripts/board.py scripts/run_records.py
    /state.json: docs/REFERENCE.md scripts/board.py

### Call 14

Command:
    sed -n 40,56p .sdlc/work/534-release-through-a-pull-request/plan.md
Exit: 0
Output:
      `skills/publish/SKILL.md` (one clause: a base past the tag).

    **Tests**

    - `tests/test_release_pull_request.py` (new), `tests/test_release_lifecycle.py` (new).
    - `tests/test_skills.py`: the push guards and R18. `tests/test_modules.py`: registrations, one of
      them in `KEPT_APART`: `holding.py` has a `release_state()` of its own, of another meaning.
      `tests/test_proposal_lifecycle.py`: `release_state()` in `PASSES_ON`.

    **Docs**

    - `docs/REFERENCE.md`, `docs/PROCESS.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md`, `README.md`,
      `AGENTS.md`, and the docstring of `closing.py`.
    - `checks.md` (new): R22.

    ## Work order

### Call 15

Command:
    cat .sdlc/work/534-release-through-a-pull-request/build/patch-1.ask.md | head -60
Exit: 0
Output:
    DIRECTION: R2
    BASE-TREE: 1370b1d1c02aae45ac502269956d55ef32b5a3dc

### Call 16

Command:
    uv run --group dev pytest -q -n 4 --dist worksteal tests/test_feature_map.py tests/test_modules.py tests/test_skills.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_host_cases.py tests/test_nothing_local.py tests/test_defaults.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 19%]
    ........................................................................ [ 26%]
    ........................................................................ [ 32%]
    ........................................................................ [ 39%]
    ........................................................................ [ 45%]
    ........................................................................ [ 52%]
    ........................................................................ [ 58%]
    ........................................................................ [ 65%]
    ........................................................................ [ 71%]
    ........................................................................ [ 78%]
    ........................................................................ [ 84%]
    ........................................................................ [ 91%]
    ........................................................................ [ 98%]
    ......................                                                   [100%]
    1102 passed in 65.19s (0:01:05)

### Call 17

Command:
    test "$(sed -n '/^## Architecture$/,/^## Invariants the tests enforce$/p' AGENTS.md | sed '$d' | wc -l)" -le 387
Exit: 0
Output:
    (Bash completed with no output)

### Call 18

Command:
    uv run --quiet --script scripts/sdlc.py accept 534
Exit: 0
Output:
      "checks": [
        {
          "name": "The docs say release lands this way",
          "command": "set -e\nflat() { tr -s '[:space:]' ' '; }\npart() { awk -v h=\"$2\" 'index($0, h) == 1 {on = 1; next} on && /^##* / {exit} on' \"$1\" | flat; }\nif flat < docs/REFERENCE.md | grep -qF 'A release still pushes the base branc
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "dc99970b6febddc28219b13f88a2009eebf42d79",
      "problems": [],
      "warnings": []
    }

