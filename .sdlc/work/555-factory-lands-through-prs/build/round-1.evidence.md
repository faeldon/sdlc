# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 0fdc467f-cf86-478b-9aae-14773e098455
Task: build

### Call 1

Command:
    ls .sdlc/work/555-factory-lands-through-prs/ && cat .sdlc/work/555-factory-lands-through-prs/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    committed `.sdlc/config.toml`, and `land-check`, `land`, `land --close`, `train --begin` and
    autopilot's `--preview` and `--begin` all refuse with `PR_MODE`'s sentence: land each change by
    hand, `/sdlc:ship NNN`, then `/sdlc:close NNN`. `docs/REFERENCE.md`'s *Landing through a pull
    request*, *Its limits*, says the same: "The factory doesn't land this way."

    So a repo that built with the factory and then turns on pull requests (the common case the person
    named: a project that starts solo and later lands through GitHub) loses the landing on the day it
    switches. Every factory change then needs a session in its own worktree to ship it and another
    step to close it, each with its own question, where one `/sdlc-factory:land` question covered a
    whole batch; the train's stacking, its one gate at the tip, its bisection and its conflict resolver
    are all unused; and autopilot can't run there at all. Close already knows how to propose a change
    and finish it once GitHub merges it by rebase (`_close_pr()` in `scripts/closing.py`), so the
    factory is the only path left that can't.

    ## Outcome

    - Where the base branch's `[git] land` is `"pr"`, `/sdlc-factory:land` takes a batch behind its
      one question as it does today: each change is committed in its worktree through `sdlc.py ship`,
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/555-factory-lands-through-prs/intent.md
Exit: 0
Output:
      anything twice.
    - Autopilot never lands what a guard holds, and in this mode it lands nothing a person hasn't
      covered by its run's one yes.
    - With `land = "local"`, nothing changes.

    ## Open questions

    - ~~One pull request per change, stacked, or one change at a time?~~ Resolved: one at a time, in
      the train's order, each proposed onto the base once the one before has merged and been finished
      (spec R3, R6).
    - ~~Where does the train's gate run?~~ Resolved: once at the tip before anything is proposed, and
      again only when the base moved under the train by something other than its own merged change,
      counted against `[land] moves` (spec R5, R8, R13).
    - ~~How does the train wait for a merge?~~ Resolved: a bounded loop, every 60 seconds for up to an
      hour, then a `wait` stop a later `/sdlc-factory:land` resumes; `status` shows it, never finishes
      it (spec R10).
    - ~~What does autopilot do while a pull request waits?~~ Resolved: it goes on building, starts no
      second train, and leaves the waiting one for the person at its end (spec R20).
    - ~~What does the landing's question say it approves?~~ Resolved: proposing each change in order
      and finishing each once GitHub merges it, deploy and cleanup included (spec R3, R7).

### Call 3

Command:
    cat .sdlc/work/555-factory-lands-through-prs/spec.md
Exit: 0
Output:
    - **A copy of close's proposal path in the factory.** Ruled out by the intent. It would also split the record that keeps reruns safe.
    - **The factory refreshing a stale proposal itself, or fetching and fast-forwarding the base.** Moving the base, and what its fast-forward deletes from the main checkout, is close's alone, behind its own question. A refresh the factory made
    - **A loop that waits with no bound, or never waits.** With no bound, a session holds the run lock for days. Never waiting costs a solo repo one rerun per change for a merge GitHub makes alone, which falls short of the intent's O3.
    - **`status` finishing a waiting train.** `status` is read-only (`READ_ONLY`), and a finish runs a deploy.
    - **Removing the refusal alone (the subtraction).** The train closes by fast-forwarding the local base, which a repo landing through pull requests never moves by hand.
    - **No train in this mode, each change proposed by its own `/sdlc:close`.** That drops the tip's gate, bisection and the resolver: the stops the intent wants gone.
    - **New config keys for the wait.** Two constants, named in the README, are enough until a host asks.
    - **A `waiting` train state.** It is read from the members, so the train table stays as it is.

    ## Verification

    - `./check.sh`, green: ruff, the format check, pytest with the new `tests/test_land_pr.py`, and `claude plugin validate --strict`.
    - `uv run --group dev pytest tests/test_land_pr.py tests/test_train_lifecycle.py tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_pull_request.py -q -n auto --dist worksteal` passes.
    - The `checks.md` sections *The pull-request refusal is retired* and *The docs say the factory proposes through pull requests* pass under `factory.py accept`.
    - **The person's, in a scratch GitHub repo of their own** (it reaches GitHub, so it never runs unattended):
      1. Set `land = "pr"`, `sdlc.py pr-check` all `met` and auto-merge allowed.
      2. Build two small changes with the factory and run `/sdlc-factory:land`. Healthy: one question that says the changes are proposed, then the first pull request opens alone.
      3. Wait for GitHub to merge it. Healthy: the loop finishes it, then opens the second.
      4. After both merge, `git log --first-parent` on the base shows each change's commits and its `Close`, and `/sdlc:status` shows no train.
      5. Repeat once with auto-merge off. Healthy: the loop stops at `wait`, naming the pull request, and a second `/sdlc-factory:land` after a merge by hand finishes it.

### Call 4

Command:
    cat .sdlc/work/555-factory-lands-through-prs/plan.md; ls -R .sdlc/work/555-factory-lands-through-prs/runs; git status --short; git log --oneline -5; git log --oneline origin/main -1 2>/dev/null; git merge-base HEAD main
Exit: 0
Output:
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/train.py
     M scripts/board.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
     M tests/train_driver.py
    ?? .sdlc/work/555-factory-lands-through-prs/
    ?? tests/test_land_pr.py
    2dfe62a8 Close 567-remote-gate-holds-one-core
    50692b26 A round gate that runs on GitHub holds one core, not a gate's share
    9981ac1f Close 559-builder-check-counts-as-round-gate
    80149866 A builder's green whole check counts as its round's gate
    b643a9c5 Close 554-retro-setup-drop-through-pr
    c49cfedc Close 573-evidence-record-keeps-the-tail
    2dfe62a80f3a61c7df5c7b6841ff0a79481f8abe

### Call 5

Command:
    R=.sdlc/work/555-factory-lands-through-prs/runs; cat $R/step.md $R/owed.md $R/held.md; cat $R/builder.sessions; tail -5 $R/session-start.jsonl; git diff --stat; wc -l tests/test_land_pr.py; ls .sdlc/work/555-factory-lands-through-prs/
Exit: 0
Output:
    {"session": "c9763741-06ce-434a-a213-4a36fa290256", "role": "builder", "model": "opus", "effort": "high", "model_from": "config"}
    {"session": "0fdc467f-cf86-478b-9aae-14773e098455", "role": "builder", "model": "opus", "effort": "high", "model_from": "config"}
     plugins/factory/scripts/autopilot.py | 108 +++++++++--
     plugins/factory/scripts/landing.py   | 367 +++++++++++++++++++++++++++++++----
     plugins/factory/scripts/train.py     | 108 +++++++++--
     scripts/board.py                     |  24 +++
     scripts/run_records.py               |  25 ++-
     scripts/sdlc.py                      |  10 +-
     tests/test_autopilot.py              |  13 +-
     tests/test_land.py                   |  31 ---
     tests/test_modules.py                |   4 +-
     tests/test_train.py                  |   9 +-
     tests/test_train_lifecycle.py        |  75 +++++--
     tests/train_driver.py                |   4 +
     12 files changed, 642 insertions(+), 136 deletions(-)
         884 tests/test_land_pr.py
    intent.md
    plan.md
    runs
    spec.md

### Call 6

Command:
    git diff plugins/factory/scripts/landing.py
Exit: 0
Output:
    +    k = int((mine.get("proposed") or {}).get("commits") or 0)
    +    on = factory._git(main, "rev-parse", f"{close}~{k + 1}") if k else None
    +    mine["landed"] = close
    +    live = [state["changes"][n] for n in factory.train.train_live(state)]
    +    if on and on == state["expected"] and (tip == close or register_only(main, close, tip, live)):
    +        if tip != close:
    +            state["register_moves"] = state.get("register_moves", 0) + 1
    +        state["expected"] = tip
    +        state["base_tip"] = mine["stacked"]
    +    else:
    +        state["moves"] += 1
    +        state["base_tip"] = state["expected"] = tip
    +        for name in factory.train.train_live(state):
    +            state["changes"][name]["stacked"] = None
    +    factory.train.write_train(main, state)
    +
    +
     def released_by(root: Path, closed: str, problems: list[str] | None = None) -> list[dict]:
         """The holds closing change `closed` released (303 R8), for `land --close`: each open change,
         by name, whose `runs/held.md` names `closed` and has no id still waiting (`dep_states()`),

### Call 7

Command:
    git diff plugins/factory/scripts/train.py scripts/run_records.py scripts/sdlc.py scripts/board.py
Exit: 0
Output:
             said = {key: (step or {}).get(key) for key in ("step", "after", "waits")}
             changes.append({**member, **said})
         running = train_run_held(home)
    -    first = next((c["change"] for c in changes if c["state"] == "live"), None)
    +    first = next((c["change"] for c in changes if c["state"] in ("proposed", "live")), None)
         command = f"/sdlc-factory:land {first.split('-')[0]}" if first and not running else None
         return {"changes": changes, "running": running, "command": command}

    @@ -5716,7 +5717,10 @@ def _train_lines(train: dict) -> list[str]:
         change, then whether a loop runs it and, with none, the command that does."""
         lines = []
         for i, c in enumerate(train["changes"], 1):
    -        if c["state"] != "live":
    +        if c["state"] == "proposed":
    +            # Its pull request, from the train's state alone (555 R19).
    +            said = f"waiting on #{c.get('number') or '?'}"
    +        elif c["state"] != "live":
                 said = {"landed": "landed", "ejected": "put back"}[c["state"]]
             elif not c["step"]:
                 said = "no step recorded"

### Call 8

Command:
    git diff plugins/factory/scripts/autopilot.py tests/
Exit: 0
Output:
         "landing._train_moved": "unstacks every live change once the base moved",
    +    "landing.finished": "records a merged change landed, unstacking the live ones if the base moved",
     }
     ASKED = {
         "read_train", "train_live", "train_names", "train_running", "train_run_held", "_train_order",
    diff --git a/tests/train_driver.py b/tests/train_driver.py
    index ef02ec52..84c3d148 100644
    --- a/tests/train_driver.py
    +++ b/tests/train_driver.py
    @@ -191,6 +191,10 @@ def drive_train(
                 code, done = _run(capsys, factory.landing.cmd_land_close, tree, num)
                 assert code == 0, done
                 assert not strict or "merge" in done.get("done", []) or done.get("state") == "moved"
    +        elif nxt == "wait":
    +            # A proposed change's pull request read once (555 R10): GitHub's merge is the test's.
    +            code, done = _run(capsys, factory.landing.cmd_land_close, tree, num)
    +            assert code == 0, done
             else:
                 raise AssertionError(f"the driver can't take the step {nxt!r}: {out}")
         raise AssertionError(f"the train didn't finish in {limit} steps: {readings[-1]}")

### Call 9

Command:
    grep -n "^def \|^@" tests/test_land_pr.py
Exit: 0
Output:
    485:def test_a_merged_change_is_finished_with_its_own_landed_line(
    508:def test_a_proposal_releases_no_hold(tmp_path, fake, remote, capsys) -> None:
    527:def test_nothing_is_proposed_before_the_gate(tmp_path, fake, remote, capsys) -> None:
    546:def test_a_repo_that_switches_to_pull_requests_mid_train(tmp_path, fake, remote, capsys) -> None:
    572:def _clocked(monkeypatch, on_pause=None) -> list[float]:
    589:def _reads(calls: list[list[str]], num: str = "001") -> int:
    593:def _proposed(root: Path, capsys, *slugs: str) -> list[Path]:
    602:def _run_train(root: Path, capsys) -> tuple[int, dict]:
    606:def _on_remote(bare: Path, branch: str) -> str:
    610:def test_the_loop_waits_then_stops_at_wait(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    651:def test_a_stale_proposal_is_never_pushed_again(
    673:def test_a_closed_pull_request_stops_the_train(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    693:def test_stop_leaves_a_proposed_change_proposed(tmp_path, fake, remote, capsys) -> None:
    719:def _kill_after_close(monkeypatch) -> None:
    733:def _kill_before_close_records(monkeypatch) -> None:
    746:def _kill_in_the_finish(monkeypatch) -> None:
    759:@pytest.mark.parametrize(
    762:def test_a_killed_train_proposes_once(tmp_path, fake, remote, capsys, monkeypatch, kill) -> None:
    794:def test_a_merge_onto_a_moved_base_gates_the_next_again(tmp_path, fake, remote, capsys) -> None:
    825:def test_autopilot_builds_on_while_a_proposal_waits(tmp_path, monkeypatch) -> None:

### Call 10

Command:
    echo $SDLC_CPUS; timeout 600 uv run --group dev pytest tests/test_land_pr.py tests/test_train_lifecycle.py -q -n ${SDLC_CPUS:-4} 2>&1 | tail -30
Exit: 0
Output:
    1
    bringing up nodes...
    bringing up nodes...

    ...................................................................      [100%]
    67 passed in 105.37s (0:01:45)

### Call 11

Command:
    git grep -n "pr_mode_refusal\|PR_MODE\|doesn't land this way\|lands nothing this way" ; sed -n 1,60p tests/test_land_pr.py
Exit: 0
Output:
    @pytest.fixture(autouse=True)
    def _in_process(monkeypatch, as_the_person) -> None:
        in_process.in_process(monkeypatch, factory, sdlc)


    @pytest.fixture(autouse=True)
    def _editor_fails(monkeypatch) -> None:
        """A rebase that lost its own `GIT_EDITOR=true` fails here rather than taking the shell's."""
        monkeypatch.setenv("GIT_EDITOR", "false")


    @pytest.fixture
    def fake(gh, tmp_path):
        """The fake `gh`, whose state a test reads by calling it and changes by `set`."""

        class Fake:
            def __call__(self) -> dict:
                return {"prs": [], **gh()}

### Call 12

Command:
    uv run --group dev pytest tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_modules.py -q -x -p no:randomly 2>&1 | tail -30
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bavw35os9. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-555-factory-lands-through-prs/0fdc467f-cf86-478b-9aae-14773e098455/tasks/bavw35o

### Call 13

Command:
    sed -n 195,215p AGENTS.md; echo ----; grep -n "Landing through a pull request\|Its limits" docs/REFERENCE.md; sed -n 480,530p docs/REFERENCE.md
Exit: 0
Output:
      still commit there, and no pull request carries them. Close and release list them:
      `/sdlc:publish` pushes them where the remote takes a push; where it doesn't, set them aside with
      `git branch <name> <base>`, then `git reset --keep <remote>/<base>`.
      Register entries set aside this way are out of the register until you bring them back.
    - **The factory doesn't land this way.** `/sdlc-factory:land` and autopilot refuse, and a change the
      factory built is shipped and closed by hand.
    - **GitHub can merge before close folds.** Auto-merge can stay on when somebody with write access
      pushes, so a teammate's commit can merge as it is, and close then refuses the shape. A rule that
      dismisses approvals on a new push (*Dismiss stale pull request approvals when new commits are
      pushed*) leaves time for close to run.
    - **The `Close` commit isn't signed,** nor is the change's own once close folds commits into it, so a
      base branch that requires signed commits won't take them.
    - **A change is numbered before it is proposed,** so two proposed at once can hold the same register
      id. The second is given the next free one, and close says which.

    ### Reviewing a teammate's pull request: `/sdlc:review-pr`

    Where the base branch's `[git] land` is `"pr"`, `/sdlc:review-pr <number or link>`, run from the
    main checkout, has ship's reviewers read a teammate's open pull request, and posts one review under
    your own `gh` login once you say yes. It needs the GitHub tracker and a remote that is the pull

### Call 14

Command:
    sed -n 352,480p docs/REFERENCE.md
Exit: 0
Output:
    repo's first setup has no `land` on its base branch yet, so it always commits there. After the one
    yes, `retro-commit` or `setup-commit` makes the commit a local run would, off the checkout, pushes it
    as a branch of its own, `sdlc-retro-<date>-<hex>` or `sdlc-setup-<hex>` (the hex is the commit's, so
    no two clones share one), and opens a pull request into the base branch with auto-merge by rebase.
    The files it wrote go back as the base branch has them, and `refs/sdlc/proposed/<branch>` keeps the
    commit. Each later run of the skill takes it one step on, and asks nothing while the subject, the
    base branch and the remote are the ones the yes named: on a base branch that moved it makes the
    commit again, keeping its message and author date, a retrospective's register by entry (its seeds
    appended, under the next free id where theirs was taken meanwhile, and its ranking set on the entries
    still there); it refuses a conflict, and never overwrites a commit somebody else pushed to its
    branch; once GitHub has merged it, it fast-forwards the local base branch and deletes the branch,
    committing nothing. One of each goes at a time. A closed one is begun afresh, its text kept at its
    ref. How far each got is in `sdlc-records.json` in the git common dir, and `/sdlc:status` says what
    it waits on.

    **A retrospective's window.** One proposed this way carries `Sdlc-Counted: <sha>`, the base commit
    its figures were counted to, and the next window starts there rather than at the merged commit, so
    what landed while it waited is counted next time. Where two merged retrospectives counted the same
    window, the next starts at the furthest either counted to. A teammate's still open bounds nothing
    until it merges: `retro-commit --check` lists it under `others`. One that lands while yours waits

### Call 15

Command:
    grep -n "pull request\|land = \|\"pr\"\|MERGE\|## \|sdlc-factory:land\`" plugins/factory/README.md | head -80
Exit: 0
Output:
    848:ESCALATE whose only reasons are answers to build (nothing open, no `## Reconsider the approach`),
    885:## Decisions that are yours
    1034:after the last item of `## Requirements`, `R<k>. <your words> (added by D<n>)`, `<k>` the next
    1074:## The agents
    1097:`## <part>` sections are the pieces the script picks and joins, one line each, and what varies is a
    1126:### Each agent's effort, and Fable on your word
    1144:recommends, naming why, when the approver wrote `## Reconsider the approach`, the rounds ran out,
    1158:## What it leaves in the change's folder
    1162:  build/round-<N>.md            the builder's reports, each ending with its ## Evidence
    1163:  build/round-<N>.evidence.md   what each builder session ran, from its own stream: a ## Run
    1293:                                and its ## Evidence; build/patch-<k>.evidence.md its record
    1360:All of it is committed with the change, at `/sdlc-factory:land` or `/sdlc:ship`, so history keeps
    1376:## Configuration: `.sdlc/factory.toml`
    1515:## Autopilot
    1564:the code it points at, and returns groups, each a `## <the risk it lowers for the goal>` heading
    1624:`/sdlc-factory:land` takes it for your landing, its hold a signal there, so the landing always asks;
    1645:### Why these defaults
    1672:## Mechanism
    1807:### What sdlc reads and writes of the factory's
    1867:## License

### Call 16

Command:
    sed -n 118,270p plugins/factory/README.md
Exit: 0
Output:
      (`What a close runs, as it sets it:` under the change), measured against where the
      change forked, so a key only the base moved is never its; a config that won't parse is the same
      signal, never an exclusion. The
      question then says your yes covers what its changes set taking effect, so such a batch never
      passes itself, and autopilot holds the change for you. A
      step that fails on git's lock (another git process holding `index.lock`) is tried again after a
      short wait, a few times, before it stops, and that stop names the lock and never ejects; rerun
      `/sdlc-factory:land` to go on past it. `train --cancel` stops the loop after the step
      in flight, and one loop runs at a time, under a run lock in the git common dir. **The landing
      never edits code.** A change ejected because its landing review kept changes is built again by
      a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
      never clear until a done patch round names them (an `unbuilt` signal). The same holds
      for an answer the build doesn't follow, a fix an earlier landing carried
      (`runs/land-fix-carried`), a running patch round, whose signal says to wait for it, and one that
      stopped. A train that ejects or stops a
      change puts it back at its commit as it was before the train, its landing records back in its
      folder; a done patch round on it is amended into that commit (`Patched (patch-<k>): …`) when
      the next train names `commit` for it, before the train records its pre-train commit, so a later
      put-back keeps it. A train state written before this held a fix the landing no longer makes:
      its reading stops, naming it, and `train --stop` carries it for a patch round. A

### Call 17

Command:
    sed -n 1515,1645p plugins/factory/README.md | grep -n "land\|pr\b\|pull" 
Exit: 0
Output:
    23:lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    24:waiting up to `wait` minutes for a change nearly ready when landing them together saves a run.
    29:`escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`, the approver's `- SHOWN:`
    30:notes landed as its call. A look and a reconsider line are yours alone: autopilot never answers
    80:`/sdlc:intent` writes, so its landing carries the `issue` signal and the issue is closed; one whose
    83:**What it holds**, unlanded, with nothing that depends on it built: a change touching the code
    84:the run runs, whatever `guards` says, where the plugin is read in place from the repo it lands
    86:`scripts/`, `agents/`, `prompts/` and `.claude-plugin/`), so no run lands, unseen, the code its
    93:outside a code fence), which answering would land unbuilt; a `verdicts` stop; one `land-check`
    97:skills' cases in scope, since neither runs unattended; one your `[land] probe` refuses or can't
    99:as `it sets what a close runs: only the person's yes lands it`; one with an `unbuilt` signal (an
    110:`/sdlc-factory:land` takes it for your landing, its hold a signal there, so the landing always asks;
    114:(`[autopilot.debt_weights]`), and change risk sums each landed change's signal kinds' weights
    115:(`[autopilot.risk_weights]`, from `land-check`'s `signal_kinds`), times `pushed` and `stacked`.
    117:flight is taken on to `stage: test` and left there unlanded; once the dollar cap or the hours are
    120:one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.
    125:each wave's plan and what waits, what landed, what is mid-build and where, what is held and why,
    128:fixed forward, by a revert or a new seed; autopilot never edits a landed change, and never runs

### Call 18

Command:
    sed -n 1534,1545p plugins/factory/README.md; echo ----; sed -n 1636,1645p plugins/factory/README.md
Exit: 0
Output:
    lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    waiting up to `wait` minutes for a change nearly ready when landing them together saves a run.

    **No WAIT stops it, and none of its calls is yours.** An open default is answered as its default,
    a blocking call with its raiser's first option (`answer --by autopilot`), each
    ticked `→ decided by autopilot:`, each in the change's `runs/autopilot.md` and the run's
    `escalations.md`, and each landing carries `Sdlc-Landed: by=autopilot`, the approver's `- SHOWN:`
    notes landed as its call. A look and a reconsider line are yours alone: autopilot never answers
    one, and holds a change with an open look (`a look only the person answers: D<n>`). `--by autopilot` is
    ----
    cancel, and writes `.sdlc/reports/autopilot/<started>/summary.md` beside `escalations.md`: how long
    it ran and what it cost, the register's count at the start and the end with what was filed and
    drained (and "The register grew faster than this run drained it" when more was filed), its goal,
    each wave's plan and what waits, what landed, what is mid-build and where, what is held and why,
    the seeds left for you as already fixed or wrong, every call it made, each budget and what spent
    it, and the risks to weigh. A call you disagree with is
    fixed forward, by a revert or a new seed; autopilot never edits a landed change, and never runs
    a session on Fable: `--begin` refuses while the base branch's `[models]` names it.

    ### Why these defaults

### Call 19

Command:
    tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-555-factory-lands-through-prs/0fdc467f-cf86-478b-9aae-14773e098455/tasks/bavw35os9.output
Exit: 0
Output:
    FAILED tests/test_land.py::test_a_person_step_is_never_an_acceptance_check - ...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 45 passed in 23.14s

    [exited with code 0]

### Call 20

Command:
    uv run --group dev pytest tests/test_land.py::test_a_person_step_is_never_an_acceptance_check -q -p no:randomly 2>&1 | grep -v "^ " | tail -30
Exit: 0
Output:
    F                                                                        [100%]
    =================================== FAILURES ===================================
    _______________ test_a_person_step_is_never_an_acceptance_check ________________

    tmp_path = PosixPath('<tmp>/pytest-of-<user>/pytest-421/test_a_person_step_is_never_an0')
    capsys = <_pytest.capture.CaptureFixture object at 0x107b248c0>

    >       assert set(factory.train.RUN_STEPS) == {
    E       AssertionError: assert {'accept', 'a...'commit', ...} == {'accept', 'a...'commit', ...}
    E
    E         Extra items in the left set:
    E         'wait'
    E         Use -v to get more diff

    tests/test_land.py:1583: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_person_step_is_never_an_acceptance_check - ...
    1 failed in 2.72s

### Call 21

Command:
    sed -n 1565,1600p tests/test_land.py
Exit: 0
Output:
        assert factory.landing._checks_now(folder, tree)[0] == []
        assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["details"]
        assert set(factory.train.RUN_STEPS) == {
            "commit", "stack", "resolve", "gate", "build", "eject", "accept", "checks", "review",
            "arbitrate", "mend", "close",
        }  # fmt: skip


    @needs_uv
    @pytest.mark.parametrize("check", [None, "true"], ids=["no-check", "check"])
    def test_land_check_words_an_ungated_question(tmp_path, capsys, check) -> None:
        """217 R7: `land-check` asks the ungated question only when the base branch names no
        `[commands] check`, read from the base branch, never the checkout."""
        root = _repo(tmp_path)
        if check:
            _config(root, f'[commands]\ncheck = "{check}"\n')
        tree = _ready(root, "lone", "lone's one")
        if not check:
            # The change's own copy names a check: it never stands in for the base branch's.
            (tree / ".sdlc").mkdir(exist_ok=True)

### Call 22

Command:
    uv run --group dev pytest tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py -q -p no:randomly 2>&1 | tail -30
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b27s0upfi. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-555-factory-lands-through-prs/0fdc467f-cf86-478b-9aae-14773e098455/tasks/b27s0up

### Call 23

Command:
    git grep -n -E "mend.*close.*stop|\`mend\`|live.*landed.*ejected|landed, ejected|\"ready\", \"landed\"|ready.*landed.*held|building.*ready.*landed" -- '*.md' 'plugins/factory/scripts/*.py' 'scripts/*.py' | grep -v "^.sdlc/work" | head -30
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4727:    """Write `runs/step.md` as a `mend` of `role` for round `rnd`, since now, as `agent --task
    plugins/factory/scripts/factory.py:4758:    awaiting the yes, and a stop whose way isn't `mend` once `runs/stopped.md` records that way
    plugins/factory/scripts/factory.py:4760:    other step, a `mend` stop and a stop not yet recorded among them, `supervisor`."""
    plugins/factory/scripts/factory.py:4936:    A stop names its `way` on (`WAYS`): `ship` when `HEAD` moved, `mend` when every problem is a
    plugins/factory/scripts/factory.py:4940:    all, with the roles that have a mend left in `mend`; when every such reply
    plugins/factory/scripts/factory.py:8430:# The role each task runs as; `review`, `mend` and `land-review` are told theirs.
    plugins/factory/scripts/factory.py:8790:    """Whether `mend` for `role` resumes that agent's own session to answer in its shape: a
    plugins/factory/scripts/factory.py:10361:    `target` its mend `mend` (its `runs/mended` line) answers (`evidence.never_ran_findings()`):
    plugins/factory/scripts/factory.py:10687:        why = "land-mend needs --role: one `land-verdicts` names in `mend`"
    plugins/factory/scripts/factory.py:10690:        why = "mend needs --role: one `verdicts` names in `mend`"
    plugins/factory/scripts/factory.py:10700:            why = "patch-mend needs --role: one `patch-verdicts` names in `mend`"
    plugins/factory/scripts/landing.py:3923:    when one asks for changes, `pass` when none is kept, `mend` when every problem is one the
    plugins/factory/scripts/landing.py:3926:    unread answers), with the roles in `mend`, each once a landing round (`land_mended()`),
    plugins/factory/scripts/patch_round.py:363:    no report; `mend` once (`patch_mended()`) for a report whose evidence fails, or a reviewer's
    plugins/factory/scripts/train.py:445:    `mend` (as `land-verdicts` names them, in `verdict`), `close` (`land <NNN> --close`), `stop`
    plugins/factory/scripts/train.py:1633:    "arbitrate", "mend", "reask", "close", "wait", "stop", "done",
    plugins/factory/skills/build/SKILL.md:455:     `way` is `mend` is the one kind this run can mend itself,** once for each role its `mend`
    plugins/factory/skills/build/patch-round.md:41:- `mend`: each role in `mend`, once a round, `agent <NNN> --task patch-mend --role <role>`.
    plugins/factory/skills/land/SKILL.md:76:of this skill ended before its train did. Then say so, with its `live`, `landed` and `ejected`
    plugins/factory/skills/land/SKILL.md:329:- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:

### Call 24

Command:
    sed -n 195,230p docs/PROCESS.md; echo ----; sed -n 435,460p plugins/factory/scripts/train.py; echo -----; grep -n "TRAIN_STEPS\|RUN_STEPS\|wait" tests/test_feature_map.py | head
Exit: 0
Output:
        with its `reason` and `cause`: `gate`, `review` or `refusal`, a refusal read again at its step
        once its worktree's print has changed, 400 R8), `accept`, `review`, `arbitrate` and
        `mend` (as `land-verdicts` names them, in `verdict`), `close` (`land <NNN> --close`), `stop`
        (`train --stop`, with its `reason`) or `done`.
        `--eject` puts the change at fault back at its pre-train commit, its records and the reason
        amended in (its kept resolution with them on a gate's fault, removed on any other, and an
        unmade fix a state from before 456 stored carried, `runs/land-fix-carried`, 400 R2, 456 R21),
        and the rest re-stack; `--stop` puts every change not landed back, each such fix carried the
        same way, and ends the train (R11).
        `--run` takes the steps itself until `done` or a stop (`_run_loop()`), holding the run lock;
        `--cancel` asks a running loop to stop after the step in flight. While a loop runs, `--run`,
        `--begin`, `--eject` and `--stop` refuse and the plain reading says `running`, writing
        nothing, but in the loop's own children (`TRAIN_RUN_ENV`). Each call keeps git's answers for
        itself alone (`factory.memo_call`, 310, 388 R1): each fact asked once, nothing kept past its
        return, and `--run`'s loop none at all (`factory.git_memo_off()`)."""
        return _train_command(root, begin, by, eject, stop, run, cancel, impacts)


    -----
    135:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:

### Call 25

Command:
    git grep -n "any_1\|stateDiagram\|def .*mermaid" -- tests scripts | head
Exit: 0
Output:
    tests/lifecycles.py:206:    """The table as Mermaid's `stateDiagram-v2`, no record its start and end: an arrow for each
    tests/lifecycles.py:225:    return "stateDiagram-v2\n" + "".join(f"    {line}\n" for line in lines)
    tests/test_lifecycles.py:125:        "stateDiagram-v2\n"
    tests/test_lifecycles.py:130:        '    state "lit, dim or under way" as any_1\n'
    tests/test_lifecycles.py:133:        "    any_1 --> broken: drop\n"

### Call 26

Command:
    sed -n 195,230p tests/lifecycles.py; git grep -n "mermaid(" tests | head
Exit: 0
Output:
        sources: dict[tuple, list] = {}
        for source, to, command in table["transitions"]:
            sources.setdefault((to, command), []).append(source)
        groups: dict[tuple, str] = {}
        arrows: dict[tuple[str, str], list[str]] = {}
        for (to, command), froms in sources.items():
            named = tuple(s for s in froms if s is not None)
            many = named if len(named) >= 3 else ()
            nodes = [_node(s) for s in froms if s not in many]
            if many:
                nodes.append(groups.setdefault(many, f"any_{len(groups) + 1}"))
            for node in nodes:
                arrows.setdefault((node, _node(to)), []).append(command)
        lines = [_node(s) if _node(s) == s else f'state "{s}" as {_node(s)}' for s in table["states"]]
        lines += [f'state "{", ".join(g[:-1])} or {g[-1]}" as {node}' for g, node in groups.items()]
        lines += [f"{a} --> {b}: {', '.join(by)}" for (a, b), by in arrows.items()]
        return "stateDiagram-v2\n" + "".join(f"    {line}\n" for line in lines)


    # ---------------------------------------------------------------- a repo built once

### Call 27

Command:
    git grep -n "diagram(" tests | head; cd tests && uv run --group dev python -c "
    import importlib.util,sys
    sys.path.insert(0,'.')
    import lifecycles
    spec=importlib.util.spec_from_file_location('rr','../scripts/run_records.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    print(lifecycles.diagram(m.MEMBER_LIFECYCLE))"
Exit: 0
Output:
    tests/lifecycles.py:205:def diagram(table: dict) -> str:
    tests/test_lifecycles.py:124:    assert lifecycles.diagram(table) == (
    tests/test_lifecycles.py:153:    wanted = f"```mermaid\n{lifecycles.diagram(TABLES[name])}```\n"
    stateDiagram-v2
        live
        proposed
        landed
        ejected
        state "live, proposed, landed or ejected" as any_1
        [*] --> live: train --begin
        [*] --> ejected: train --begin
        live --> landed: land --close
        proposed --> landed: land --close
        live --> proposed: land --close
        live --> ejected: train --eject
        any_1 --> [*]: train --stop
        landed --> [*]: train
        ejected --> [*]: train

### Call 28

Command:
    cd <path-to-clone>/.claude/worktrees/555-factory-lands-through-prs && sed -n 140,165p tests/test_lifecycles.py
Exit: 0
Output:
        declares, and only commands `sdlc.py` or `factory.py` registers with the flags it names."""
        scripts = [lifecycles.registered(sdlc), lifecycles.registered(factory)]
        assert lifecycles.malformed(TABLES[name], scripts) == []


    @pytest.mark.parametrize("name", sorted(TABLES))
    def test_every_table_is_drawn_in_the_process_doc(name) -> None:
        """R19: `docs/PROCESS.md`'s *Lifecycles* has each table's diagram, drawn from it, under text
        that says what puts it in each state. To change one, paste the diagram this prints."""
        text = (lifecycles.ROOT / "docs" / "PROCESS.md").read_text(encoding="utf-8")
        section = text.partition("\n## Lifecycles\n")[2].split("\n## ")[0]
        parts = [part for part in section.split("\n### ")[1:] if f"`{name}`" in part.splitlines()[0]]
        wanted = f"```mermaid\n{lifecycles.diagram(TABLES[name])}```\n"
        assert len(parts) == 1, f"give {name} one heading under ## Lifecycles, then:\n\n{wanted}"
        said, _, drawn = parts[0].partition("```mermaid\n")
        unsaid = [state for state in TABLES[name]["states"] if f"`{state}`" not in said]
        assert not unsaid, f"say what puts it in {unsaid}, above {name}'s diagram"
        assert "```mermaid\n" + drawn.partition("```\n")[0] + "```\n" == wanted, (
            f"docs/PROCESS.md's diagram of {name} should be:\n\n{wanted}"
        )

### Call 29

Command:
    git grep -n -i "pull request\|land = \"pr\"\|PR_MODE\|\"pr\"" -- plugins/factory/skills docs/PROCESS.md docs/FEATURES.md | head -20; wc -l plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/*.md plugins/factory/skills/autopilot/*.md
Exit: 0
Output:
    docs/FEATURES.md:225:- **`Sdlc-Counted`**: on a retrospective proposed through a pull request, the base commit its figures were counted to, which the next retrospective's window starts from, so what landed while it waited is counted next ti
    docs/PROCESS.md:56:  wclose -.->|git.land is pr| proposed["a pull request, waiting on review<br/>GitHub merges it by rebase; a later close finishes the change"]
    docs/PROCESS.md:76:  wrelease -.->|git.land is pr| prrelease["a pull request, waiting on review<br/>GitHub merges it by rebase; a later release tags the merged commit"]
    docs/PROCESS.md:99:  pull["a teammate's pull request, where changes land through them"] --> reviewpr
    docs/PROCESS.md:132:only while it waits on a pull request that hasn't merged.
    docs/PROCESS.md:204:its pull request is open where the base branch lands through pull requests, `landed` once it is on
    docs/PROCESS.md:250:### A change's pull request: `PROPOSAL_LIFECYCLE`
    docs/PROCESS.md:252:Where the base branch's `[git] land` is `"pr"`, the change's entry in close's record, what GitHub
    docs/PROCESS.md:253:says of its pull request, and whether anything moved since close last pushed. It is `proposed` while
    docs/PROCESS.md:278:### A release's pull request: `RELEASE_LIFECYCLE`
    docs/PROCESS.md:280:Where the base branch's `[git] land` is `"pr"`, release's own record, what GitHub says of its pull
    docs/PROCESS.md:305:### A retrospective's pull request: `RETRO_RECORD_LIFECYCLE`
    docs/PROCESS.md:307:Where the base branch's `[git] land` is `"pr"`, the record `retro-commit` keeps of the one
    docs/PROCESS.md:308:retrospective in flight, what GitHub says of its pull request, and whether anything moved since the
         394 plugins/factory/skills/land/SKILL.md
          33 plugins/factory/skills/land/cases.md
          91 plugins/factory/skills/land/resume.md
         394 plugins/factory/skills/land/SKILL.md
         212 plugins/factory/skills/autopilot/SKILL.md
        1124 total

### Call 30

Command:
    grep -n "sdlc-factory:land\`\*\*\|\*\*\`train\|\*\*\`autopilot\|landing train" docs/FEATURES.md | head; echo ----; sed -n 60,110p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    `dropped` reason or, for a `pre-existing:` item, the `bug` its approver proposed, with its
    `shown` line), `assumed` (each assumed decision, by `id`), `recover` (the `How to recover:`
    lines its commit will carry) and `nits` (each agent nit `carry` recorded to file, at most five a
    change, with its `title`, `text`, `theme`, `paths`, `cost`, `value`, `pass`, `role`, `round` and
    `shown` line), each empty when it has none, and `probe`, its host probe's signal, there only
    when it has one; `excluded`, the changes only
    `/sdlc:ship` can land, and why (an irreversible path with no `- RECOVER:` line in `decision.md`,
    or a bug proposed on a severity that isn't the process doc's, with no paths, or on an item that
    isn't `pre-existing:`); `over_limit`, those past `batch`; `question`, the batch's question in its
    short form, worded by the script, `details`, the full terms its yes approves, and `typed`, the
    answers the dialog leaves out; `shown`, what that question calls `as shown`, rendered by the script for the dialog
    (each change by its title, then its acceptance checks, `Person's steps`, cases, undone notes with their dispositions, assumed
    decisions, `How to recover:` lines, agents' nits to file, `Shown at landing:`, the approver's
    `- SHOWN:` notes, information it gives the person to see, which the yes records as seen and the
    commit carries under `Shown at landing:`, `Findings to read`, its `findings` part: each finding
    an agent raised (`- FINDING:`) still open in its ledger, by `id`, who raised it (`by`) and its
    `text`, which the yes records as seen (`→ decided: seen at landing`) and the commit carries under
    `Findings seen:`, and `Looks filed:`, each look the person answered `file
    as seed: …` or `file as bug: …` in `/sdlc-factory:decide`, with the entry it is held as);
    `changed`, what differs from each change's last landing question, item by item under its part's

### Call 31

Command:
    grep -n "close\b\|\`close\`\|stopped\|exit 0\|land --close\|## " plugins/factory/skills/land/SKILL.md | sed -n 1,80p
Exit: 0
Output:
    29:branch's gate runs once at the stack's tip, and the changes close in order, each by `sdlc.py
    30:close`'s fast-forward, so the base branch's first-parent line reads as a one-at-a-time landing.
    50:## Step 0 — The batch (mechanical, no confirmation needed)
    117:## Step 1 — Show it
    133:its `close_cleanup_runs` is true, its cleanup, as its close runs each (`Deploy after its close:`,
    134:`Cleanup after its close:`); its `commands`, each close key its own `.sdlc/config.toml` sets,
    135:changes or removes (`key`, its `base` value and the value it `lands` with, under `What a close
    152:review kept or a carried fix, until a done patch round names it, a stopped patch round,
    160:(`deploy`), the change's own config setting what a close runs (`commands`: `land_deploy`,
    171:## Step 2 — WAIT for explicit approval
    192:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when
    217:## Step 3 — The train, unattended
    286:  change's branch never edits the register: close files what `entries.md` holds, and retires the
    341:- **`close`**: `land <NNN> --close`, from the main checkout: its own commits rebased onto the base
    343:  in, and `sdlc.py close` merges, archives, removes its folder, worktree and branch, and pushes as
    348:**When Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a context summary
    355:`done: true` (go to Step 4) or `stopped`, with its `next`, `change`, `cause`, `reason` and
    359:## Step 4 — Report and stop
    382:## Out of scope
    384:- A change built by hand: `/sdlc:ship` and `/sdlc:close`.

### Call 32

Command:
    sed -n 17,32p plugins/factory/skills/land/SKILL.md; echo ....; sed -n 185,200p plugins/factory/skills/land/SKILL.md; echo ....; sed -n 217,240p plugins/factory/skills/land/SKILL.md; echo ....; sed -n 336,394p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    null): `/sdlc-factory:build NNN` asks. An approving hold whose `starts` is true: its run starts
    in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One
    whose `starts` is false: each of its `why`, and that `/sdlc-factory:build NNN` asks. When an
    item's `instructions` names a line, show its `id` and `words` with the released change before
    saying it may start. A `released_problem` is said
    as it is worded.

    ## Out of scope

    - A change built by hand: `/sdlc:ship` and `/sdlc:close`.
    - Running a check or a case from this skill's own rules, or by `sdlc.py` directly: only through
      `factory.py accept` and `cases`, behind the harness's prompt, or the loop's own `accept` of
      checks the yes covered or both the list and the approver cleared.
    - Wording a disposition, a confirmation or `How to recover:` the approver didn't propose: a change
      that needs another goes to `/sdlc:ship`.
    - `--force`, a merge that isn't a fast-forward, a stash, or resolving a conflict any way but by
      the train's landing agent, reviewed again.
    - A step the train's reading didn't name, a step the loop is taking, or a second train or
      loop while one is under way.
    - Writing or editing a review, a verification or a decision an agent didn't return.

### Call 33

Command:
    git grep -n "skills.*land.*SKILL.md\|land_question(" tests | grep -v "^tests/test_land_pr" | head -20
Exit: 0
Output:
    tests/test_factory_loop.py:2075:    land = (plugin / "skills" / "land" / "SKILL.md").read_text(encoding="utf-8")
    tests/test_holding.py:1331:    skill = (PLUGIN / "plugins/factory/skills/land/SKILL.md").read_text(encoding="utf-8")
    tests/test_land.py:1094:    plain = factory.landing.land_question([_entry("001-a")], "main")
    tests/test_land.py:1172:    alone = factory.landing.land_question([_entry("001-a", findings=OPEN_FOUND)], "main")
    tests/test_land.py:1174:    none = factory.landing.land_question([_entry("001-a", findings=[])], "main")
    tests/test_land.py:1175:    assert none == factory.landing.land_question([_entry("001-a")], "main")
    tests/test_land.py:1408:    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main")
    tests/test_land.py:1422:    moving = factory.landing.land_question([_entry("001-a")], "main", 5)
    tests/test_land.py:1426:    full = factory.landing.land_question(
    tests/test_land.py:1454:    only = factory.landing.land_question([_entry("001-a", checks=[check])], "main")
    tests/test_land.py:1457:    built = factory.landing.land_question([_entry("001-a", build=True), _entry("002-b")], "main")
    tests/test_land.py:1461:    cases_only = factory.landing.land_question([_entry("001-a", cases=cases)], "main")
    tests/test_land.py:1466:        accepted = factory.landing.land_question([_entry("001-a", cases={**cases, **seen})], "main")
    tests/test_land.py:1469:    notes = factory.landing.land_question(
    tests/test_land.py:1472:    decided = factory.landing.land_question(
    tests/test_land.py:1478:    ungated = factory.landing.land_question([_entry("001-a")], "main", gated=False)
    tests/test_land.py:1489:    assert factory.landing.land_question([_entry("001-a")], "main", gated=True) == (
    tests/test_land.py:1490:        factory.landing.land_question([_entry("001-a")], "main")
    tests/test_land.py:1502:        asked = factory.landing.land_question([_entry("001-a")], "main", 2, gated=gated)
    tests/test_land.py:1555:    asked = factory.landing.land_question(

### Call 34

Command:
    sed -n 1420,1450p tests/test_land.py
Exit: 0
Output:
                    cases=cases,
                    assumed=[{"id": "D1", "text": "t"}],
                    undone=[{"line": 1, "text": "t", "seed": "t"}],
                ),
            ],  # fmt: skip
            "trunk",
        )
        assert full == (
            "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
            "shown, or the one you give, its "
            "acceptance checks run as shown, and again as stacked, its skills' cases run as shown (at "
            "most $10), its undone notes carried "
            "or dropped and its assumed decisions confirmed as shown, with how to recover shown, "
            "committed, stacked in this order on trunk, gated once at the tip (a change alone on the "
            "base reusing its round gate where that passed on the tree that lands, running only "
            "what a round check left out; a red tip bisected, the change at fault left out with why "
            "and the rest landed; a conflict resolved by one landing agent and reviewed again), "
            "brought up to date as often as trunk moves while "
            "landing, up to 3 times (a move that touches only the register rebased as each "
            "change closes, never gated or reviewed again), and closed in order, pushed as git.push "

### Call 35

Command:
    cat plugins/factory/skills/land/resume.md
Exit: 0
Output:
      <NNN>`) as `SKILL.md`'s Step 3 and `cases.md` say, behind the harness's prompt; the cases never run again once run, since each
      run is paid.
    - anything else: the loop takes it.

    Then `train --run` with `run_in_background`, as `SKILL.md`'s Step 3 says.

    ## After a context summary

    **After a context summary, and before answering "what's next",** read the train again (Step 0's
    `train`) and the sweep: the loop's exit may have been summarised away. A train under way whose
    loop isn't running (`running` false) is resumed as above.

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py sweep
    ```

    It lists each change still at `stage: build`, never a landing's, and writes nothing. For each
    change it lists `stalled: true`, its build's supervisor owes the step it names: say so, and that
    `/sdlc-factory:build <NNN>` reads `verdicts` for it and takes the step `verdicts` names. This
    skill takes no build step.

### Call 36

Command:
    grep -n "lands the rest\|git.push\|pull request\|<goal>\|question" plugins/factory/skills/autopilot/SKILL.md | head -20
Exit: 0
Output:
    3:description: Start the factory's autopilot for while you're away — behind one approval of its goal and bounds (a goal from the direction doc, a register theme or your own, the seeds or themes, a dollar cap, hours, the highest tier), the s
    22:this skill's question, approves one bounded run toward one goal**, and nothing else: its goal, its
    101:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --preview --usd <usd> --hours <hours> --goal <goal> --themes <theme…> --seeds <id…> --level <tier>
    105:their own words single-quoted (`--goal '<goal>'`), each `'` in it written as `'\''`, so a `$`, a
    117:`land_auto`, `warnings`, the `question` to ask and `shown`, what its yes approves, which opens
    120:when any. A `goal` of null (no goal to propose; `question` is null too) means asking the person for
    121:one and running `--preview` again with it: there is no question to ask yet.
    135:fix it and run `--preview` again; while a needed ranking is missing or has a problem, `question`
    141:Ask `--preview`'s `question` literally, as printed; never word your own. Its form:
    143:> `Run autopilot toward <goal.arg> "<goal.title>" (<goal.source>) until $<usd> or <hours> hours are spent, review debt reaches <debt> or change risk <risk>, or you turn it off: it plans seeds from the register toward that goal within th
    145:When the base branch names `[commands] land_deploy`, `--preview`'s question adds `, each landed
    150:branch's `[commands] close_cleanup_runs` is true and it names `close_cleanup`, the question adds
    153:When `shown` holds a ranking, the question adds `, in the order of the ranking shown (the run's
    159:`--seeds`), rewrite the file with `Write` to match, run `--preview` again and ask its question
    162:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    172:different bounds are a new `--preview` and the question asked again.

### Call 37

Command:
    sed -n 141,160p plugins/factory/skills/autopilot/SKILL.md; grep -n "summary\|Step 3\|## " plugins/factory/skills/autopilot/SKILL.md | sed -n 1,40p
Exit: 0
Output:
    `change the ranking` approves nothing: ask the person, as plain text, what to change (a seed's
    place, its priority, or whether it is in the run at all; a seed out of the run is a new
    `--seeds`), rewrite the file with `Write` to match, run `--preview` again and ask its question
    again.
    3:description: Start the factory's autopilot for while you're away — behind one approval of its goal and bounds (a goal from the direction doc, a register theme or your own, the seeds or themes, a dollar cap, hours, the highest tier), the s
    12:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --summary)'
    67:`.sdlc/reports/autopilot/<started>/summary.md`: how long it ran and what it cost, its goal and its
    72:## Step 0 — The repo, and a run already under way (mechanical, no confirmation needed)
    76:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --summary
    81:`--summary` that refuses has no run to summarise; one that prints `running: true` means a run is
    82:under way: show its summary (what landed, what is in flight, what is held, the calls made, each
    92:## Step 1 — The bounds and the ranking (writes only the ranking)
    139:## Step 2 — WAIT for explicit approval
    174:## Step 3 — Begin, and start the loop
    199:stands and offers to stop it, and that its summary will be at
    200:`.sdlc/reports/autopilot/<id>/summary.md`. When the loop exits, read its JSON (`reason`, `goal`,
    202:`hours`, `summary`) and report it: why it ended, the goal, the ranking it ran under, what landed, what is held and why, each seed left
    204:faster than the run drained it, and where the summary and `escalations.md` are. Say plainly that every call in them was autopilot's, for the person to
    207:## Out of scope
    212:- Writing or editing the run's records, a change's ledger or its summary.

### Call 38

Command:
    sed -n 196,206p plugins/factory/skills/autopilot/SKILL.md; git grep -n "test_the_skill_quotes_the_preview_question" tests | head -2
Exit: 0
Output:
    ```

    Say that autopilot is running, its bounds, that `/sdlc-factory:autopilot` again shows where it
    stands and offers to stop it, and that its summary will be at
    `.sdlc/reports/autopilot/<id>/summary.md`. When the loop exits, read its JSON (`reason`, `goal`,
    `ranking`, `landed`, `in_flight`, `held`, `left`, `calls`, `debt`, `risk`, `register`, `usd`,
    `hours`, `summary`) and report it: why it ended, the goal, the ranking it ran under, what landed, what is held and why, each seed left
    for the person as already fixed or wrong, each budget against its limit, whether the register grew
    faster than the run drained it, and where the summary and `escalations.md` are. Say plainly that every call in them was autopilot's, for the person to
    review, and that a call they disagree with is fixed forward.

    tests/test_autopilot.py:3589:def test_the_skill_quotes_the_preview_question() -> None:

### Call 39

Command:
    sed -n 3589,3620p tests/test_autopilot.py
Exit: 0
Output:
        assert "--goal" in step1 and "alternatives" in step1
        assert "--goal <goal.arg>" in step3


    def test_the_skill_drafts_the_ranking_the_script_reads() -> None:
        """513 R16: Step 1 drafts the ranking over every candidate, each with its priority, its
        source and its why, and writes it with `Write` to the path the script reads, then previews
        again; Step 2's `change the ranking` approves nothing and asks again; Step 3 passes the hash."""
        text = SKILL.read_text(encoding="utf-8")
        flat = " ".join(text.split())
        step1 = flat.split("## Step 1")[1].split("## Step 2")[0]
        step2 = flat.split("## Step 2")[1].split("## Step 3")[0]
        step3 = flat.split("## Step 3")[1].split("## Out of scope")[0]
        assert f"`{ap.RANKING_FILE.as_posix()}`" in step1, "the path the script reads"
        for said in (
            "`ranking.needed`",
            "`ranking.path`",
            "`Write`",
            "every candidate",
            "`high`",

### Call 40

Command:
    grep -rn "def test_agents_md_architecture_stays_a_map" tests; grep -rn -A25 "def test_agents_md_architecture_stays_a_map" tests | grep -n "<=\|CAP\|len(" 
Exit: 0
Output:
    tests/test_feature_map.py:374:def test_agents_md_architecture_stays_a_map() -> None:
    16:tests/test_feature_map.py-389-    assert len(longest) <= MAP_BLOCK_LINES, (
    17:tests/test_feature_map.py-390-        f"{longest[0][:60]!r} runs to {len(longest)} lines, past {MAP_BLOCK_LINES}: move its detail"
    20:tests/test_feature_map.py-393-    assert len(section) <= MAP_LINES, f"Architecture runs to {len(section)} lines, past {MAP_LINES}"

### Call 41

Command:
    sed -n 360,395p tests/test_feature_map.py; grep -n "^MAP_" tests/test_feature_map.py; uv run --group dev python - <<'EOF'
    t=open("AGENTS.md").read()
    s=t.split("\n## Architecture\n")[1].split("\n## ")[0]
    lines=s.splitlines()
    print(len(lines))
    blocks=[];cur=[]
    for l in lines:
        if l.strip()=="":
            if cur: blocks.append(cur);cur=[]
        else: cur.append(l)
    if cur: blocks.append(cur)
    for b in sorted(blocks,key=len)[-5:]: print(len(b), b[0][:60])
    EOF
Exit: 0
Output:
                block.append(line)
            elif block:
                blocks.append(block)
                block = []
        longest = max(blocks, key=len)
        assert len(longest) <= MAP_BLOCK_LINES, (
            f"{longest[0][:60]!r} runs to {len(longest)} lines, past {MAP_BLOCK_LINES}: move its detail"
            " where its pointer leads"
        )
        assert len(section) <= MAP_LINES, f"Architecture runs to {len(section)} lines, past {MAP_LINES}"


    370:MAP_BLOCK_LINES = 30
    371:MAP_LINES = 400
    398
    23 **Retrospectives: `retro()`.** Read-only but for its report,
    25 **Landing through a pull request: `_close_pr()`,** where the
    25 **Updates: `cmd_update()` and the update hook.** The plugin'
    30 **Writes before a WAIT.** Ten, each a named exception to con
    30 **The factory: `plugins/factory/`.** `sdlc-factory`, optiona

### Call 42

Command:
    grep -n "commits nothing, its" AGENTS.md; sed -n 324,334p AGENTS.md
Exit: 0
Output:
    416:batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`)
    base branch and is never in `READ_ONLY`; its `--check`, run before setup's question, writes nothing,
    so it is no write before a WAIT. REFERENCE.md, *After an update*; `cmd_record()`, `cmd_readiness()`.

    **Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
    (`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, which runs
    `sdlc.py update --hook` at a session's `startup`. It only advises: one line or nothing, exit 0
    always, never an update; the line is the release's, else setup's (`setup_nudge()`). The check
    (`scripts/updates.py`) is one `git ls-remote` on the running manifest's `repository` and one `claude
    plugin list --json` (`plugin_installs()`, its one reader), at most once a day: the answer is cached
    in `sdlc-update.json` in the git common dir (`UPDATE_CACHE`). That cache and the base branch's CI
    reading, `sdlc-ci.json` (`CI_CACHE`, `base_ci()`, which `status` and `preflight` write), each

### Call 43

Command:
    sed -n 410,420p AGENTS.md
Exit: 0
Output:
    but the builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent`
    is the one place the factory runs `claude`, and `_run_check()` (`gate`, `check`) the one place it
    runs a host's command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]` commands and
    `land-check`'s `[land] probe`, whose `SDLC-PROBE:` line is a signal alone. Every child gets
    `child_env()`, built on `host_env()`, and every git call `git_env()`. `landing.py` is the one place
    it commits, through `sdlc`'s own `ship` and `close`, so a host's deploy runs only through close; a
    batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`)
    stopped between steps by `--cancel`. No agent edits an approved spec: `move`, `amend` and `rewrite`
    are its only edits, each fixed, on the person's answer; `tell` and `instruct` are the person's
    writes, refused in an agent's session. A gate, build or accept record is a verdict only while the
    records ledger vouches for it (`vouched()`). The landing's WAIT approves itself only when no change

### Call 44

Command:
    uv run --group dev python - <<'EOF'
    import textwrap
    lines=open("AGENTS.md").read().split("\n")
    i=lines.index("batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`)")
    j=i
    while lines[j].strip(): j+=1
    old=" ".join(lines[i:j])
    new=old.replace("batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`.",
     "batch lands as a train (`train.py`), which commits nothing and, where `land` is `\"pr\"`, proposes each change through close, one at a time (555), its `train --run` stopped between steps by `--cancel`.")
    assert new!=old
    w=textwrap.wrap(new,100,break_on_hyphens=False,break_long_words=False)
    print(j-i,len(w))
    start=i
    while lines[start-1].strip(): start-=1
    print("block",j-start,"->",(i-start)+len(w))
    for l in w: print(l)
    EOF
Exit: 0
Output:
    13 14
    block 30 -> 31
    batch lands as a train (`train.py`), which commits nothing and, where `land` is `"pr"`, proposes
    each change through close, one at a time (555), its `train --run` stopped between steps by
    `--cancel`. No agent edits an approved spec: `move`, `amend` and `rewrite` are its only edits, each
    fixed, on the person's answer; `tell` and `instruct` are the person's writes, refused in an agent's
    session. A gate, build or accept record is a verdict only while the records ledger vouches for it
    (`vouched()`). The landing's WAIT approves itself only when no change carries a risk signal,
    recorded as `Sdlc-Landed: by=auto`, never as the person's. Every heavy step holds its weight of
    `[machine] slots`, on locks in the git common dir, never `sdlc.lock`. The factory's one hook is
    `SessionStart` on `compact`, which prints the supervisor's `prompts/orienting.md` whole, then the
    open instruction lines (`instruct --hook`). The eval and the review write only under
    `.sdlc/reports/`, and never the register. `landing.py`, `train.py`, `patch_round.py`,
    `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py` and `run_state.py` are
    each loaded by path and bound to `factory.py`'s names, each one's docstring its rules, and the
    README's *Mechanism* names each; `STEPS` and the README's table bound every step.

### Call 45

Command:
    uv run --group dev python - <<'EOF'
    import textwrap
    p="AGENTS.md"
    lines=open(p).read().split("\n")
    i=lines.index("batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`)")
    j=i
    while lines[j].strip(): j+=1
    old=" ".join(lines[i:j])
    new=old.replace("batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`.",
     "batch lands as a train (`train.py`), which commits nothing and, where `land` is `\"pr\"`, proposes one change at a time through close, its `train --run` stopped between steps by `--cancel`.")
    w=textwrap.wrap(new,100,break_on_hyphens=False,break_long_words=False)
    print(j-i,len(w))
    if len(w)<=j-i:
        lines[i:j]=w
        open(p,"w",newline="\n").write("\n".join(lines))
        print("written")
    EOF
    git diff --stat AGENTS.md
Exit: 0
Output:
    13 14

### Call 46

Command:
    uv run --group dev python - <<'EOF'
    import textwrap
    p="AGENTS.md"
    lines=open(p).read().split("\n")
    i=lines.index("batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`)")
    j=i
    while lines[j].strip(): j+=1
    old=" ".join(lines[i:j])
    src="batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`."
    for cand in [
     "batch lands as a train (`train.py`), which commits nothing (where `land` is `\"pr\"`, it proposes each change through close in turn), its `train --run` stopped between steps by `--cancel`.",
     "batch lands as a train (`train.py`), which commits nothing, proposing each change in turn through close where `land` is `\"pr\"`, stopped between steps by `--cancel`.",
     "batch lands as a train (`train.py`), which commits nothing and proposes each change in turn through close where `land` is `\"pr\"`; `--cancel` stops its `train --run` between steps.",
    ]:
        new=old.replace(src,cand)
        w=textwrap.wrap(new,100,break_on_hyphens=False,break_long_words=False)
        print(len(w), cand[:70])
        if len(w)<=j-i:
            lines[i:j]=w
            open(p,"w",newline="\n").write("\n".join(lines))
            print("written"); break
    EOF
    git diff AGENTS.md | head -40
Exit: 0
Output:
    14 batch lands as a train (`train.py`), which commits nothing (where `lan
    14 batch lands as a train (`train.py`), which commits nothing, proposing
    14 batch lands as a train (`train.py`), which commits nothing and propose

### Call 47

Command:
    uv run --group dev python - <<'EOF'
    import textwrap
    p="AGENTS.md"
    lines=open(p).read().split("\n")
    i=lines.index("batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`)")
    s=i
    while lines[s-1].strip(): s-=1
    j=i
    while lines[j].strip(): j+=1
    old=" ".join(lines[s:j])
    src="batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`."
    cand="batch lands as a train (`train.py`), which commits nothing and proposes one change at a time through close where `land` is `\"pr\"`, its `train --run` stopped between steps by `--cancel`."
    new=old.replace(src,cand)
    w=textwrap.wrap(new,100,break_on_hyphens=False,break_long_words=False)
    print(j-s,len(w))
    if len(w)<=j-s:
        lines[s:j]=w
        open(p,"w",newline="\n").write("\n".join(lines))
        print("written")
    EOF
    git diff --stat AGENTS.md
Exit: 0
Output:
    30 31

### Call 48

Command:
    uv run --group dev python - <<'EOF'
    import textwrap
    p="AGENTS.md"
    lines=open(p).read().split("\n")
    i=lines.index("batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`)")
    s=i
    while lines[s-1].strip(): s-=1
    j=i
    while lines[j].strip(): j+=1
    old=" ".join(lines[s:j])
    src="batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`."
    for cand in [
     "batch lands as a train (`train.py`), which commits nothing and, where `land` is `\"pr\"`, proposes each change in turn through close, `--cancel` stopping `train --run` between steps.",
     "batch lands as a train (`train.py`), which commits nothing and, with `land = \"pr\"`, proposes each in turn through close; `--cancel` stops `train --run` between steps.",
    ]:
        new=old.replace(src,cand)
        w=textwrap.wrap(new,100,break_on_hyphens=False,break_long_words=False)
        print(len(w))
        if len(w)<=j-s:
            lines[s:j]=w
            open(p,"w",newline="\n").write("\n".join(lines))
            print("written"); break
    EOF
    git diff AGENTS.md
Exit: 0
Output:
    31
    31

### Call 49

Command:
    uv run --group dev python - <<'EOF'
    import textwrap
    lines=open("AGENTS.md").read().split("\n")
    i=lines.index("batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`)")
    s=i
    while lines[s-1].strip(): s-=1
    j=i
    while lines[j].strip(): j+=1
    old=" ".join(lines[s:j])
    w=textwrap.wrap(old,100,break_on_hyphens=False,break_long_words=False)
    print(j-s,len(w),len(old), sum(len(l) for l in lines[s:j]))
    print(len(w[-1]))
    EOF
Exit: 0
Output:
    30 30 2922 2893
    96

### Call 50

Command:
    sed -n 400,412p AGENTS.md
Exit: 0
Output:
    and `factory.py`'s docstring describe it. `sdlc`'s cached copy carries the folder but never loads it
    (`test_sdlc_loads_nothing_from_plugins`), and knows only whether it is enabled, from Claude Code's
    settings files (`factory_enabled()`, `config`'s `factory`, nothing run), for intent's `yes, for the
    factory`, the hand gate and `status`'s `■ Factory: enabled` (its skill's `factory.md`). `factory.py`
    never imports `sdlc.py`, nor `sdlc` runs `factory.py`: each reads the other's files with copies of
    its parsing, pinned by tests, and the factory README's *What sdlc reads and writes of the factory's*
    lists all `sdlc` touches. A run's records are the exception, read in `scripts/run_records.py` alone,
    which both scripts load, the factory through `sdlc_path()`, so every factory command needs the
    `sdlc` of its own version beside it. Agents that judge have no Write; only the builder and the
    resolver edit (the resolver only the files a train conflict names), no agent commits, and no agent
    but the builder runs `checks.md` (`test_no_agent_but_the_builder_runs_checks`). `factory.py agent`
    is the one place the factory runs `claude`, and `_run_check()` (`gate`, `check`) the one place it
    runs a host's command, but for `open-seed`'s `worktree_setup`, `shots`' `[ui]` commands and

### Call 51

Command:
    uv run --group dev python - <<'EOF'
    import textwrap
    p="AGENTS.md"
    lines=open(p).read().split("\n")
    i=lines.index("batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`)")
    s=i
    while lines[s-1].strip(): s-=1
    j=i
    while lines[j].strip(): j+=1
    old=" ".join(lines[s:j])
    new=old.replace("batch lands as a train (`train.py`), which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`) stopped",
     "batch lands as a train (`train.py`), which commits nothing and proposes where `land` is `\"pr\"`, its `train --run` stopped")
    new=new.replace("`.sdlc/reports/`, and never the register.","`.sdlc/reports/`, never the register.")
    w=textwrap.wrap(new,100,break_on_hyphens=False,break_long_words=False)
    print(len(w))
    if len(w)<=j-s:
        lines[s:j]=w
        open(p,"w",newline="\n").write("\n".join(lines))
        print("written")
    EOF
Exit: 0
Output:
    30
    written

### Call 52

Command:
    uv run --group dev python - <<'EOF'
    import textwrap
    p="AGENTS.md"
    lines=open(p).read().split("\n")
    s=next(n for n,l in enumerate(lines) if l.startswith("**Landing through a pull request: `_close_pr()`,**"))
    j=s
    while lines[j].strip(): j+=1
    old=" ".join(lines[s:j])
    src="The factory lands nothing this way (`pr_mode_refusal()`)."
    assert src in old
    new=old.replace(src,"A factory train proposes this way too, one change at a time, each through `sdlc.py close` and its `--check`, waiting at its `wait` step and never writing in a proposed change's worktree (`landing._pr_propose()`, `_pr_waiting()`, 555).")
    w=textwrap.wrap(new,100,break_on_hyphens=False,break_long_words=False)
    print(j-s,len(w))
    lines[s:j]=w
    open(p,"w",newline="\n").write("\n".join(lines))
    EOF
    git diff AGENTS.md; uv run --group dev pytest -q tests/test_feature_map.py -k "agents_md" -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    -carries a risk signal, recorded as `Sdlc-Landed: by=auto`, never as the person's. Every heavy step
    -holds its weight of `[machine] slots`, on locks in the git common dir, never `sdlc.lock`. The
    -factory's one hook is `SessionStart` on `compact`, which prints the supervisor's
    +batch lands as a train (`train.py`), which commits nothing and proposes where `land` is `"pr"`, its
    +`train --run` stopped between steps by `--cancel`. No agent edits an approved spec: `move`, `amend`
    +and `rewrite` are its only edits, each fixed, on the person's answer; `tell` and `instruct` are the
    +person's writes, refused in an agent's session. A gate, build or accept record is a verdict only
    +while the records ledger vouches for it (`vouched()`). The landing's WAIT approves itself only when
    +no change carries a risk signal, recorded as `Sdlc-Landed: by=auto`, never as the person's. Every
    +heavy step holds its weight of `[machine] slots`, on locks in the git common dir, never `sdlc.lock`.
    +The factory's one hook is `SessionStart` on `compact`, which prints the supervisor's
     `prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`). The eval and the
    -review write only under `.sdlc/reports/`, and never the register. `landing.py`, `train.py`,
    +review write only under `.sdlc/reports/`, never the register. `landing.py`, `train.py`,
     `patch_round.py`, `autopilot.py`, `evidence.py`, `parking.py`, `holding.py`, `machine_pool.py` and
     `run_state.py` are each loaded by path and bound to `factory.py`'s names, each one's docstring its
     rules, and the README's *Mechanism* names each; `STEPS` and the README's table bound every step.
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    1 failed, 1 passed, 13 deselected in 0.05s

### Call 53

Command:
    uv run --group dev python - <<'EOF'
    import textwrap
    p="AGENTS.md"
    lines=open(p).read().split("\n")
    s=next(n for n,l in enumerate(lines) if l.startswith("**Landing through a pull request: `_close_pr()`,**"))
    j=s
    while lines[j].strip(): j+=1
    old=" ".join(lines[s:j])
    src="A factory train proposes this way too, one change at a time, each through `sdlc.py close` and its `--check`, waiting at its `wait` step and never writing in a proposed change's worktree (`landing._pr_propose()`, `_pr_waiting()`, 555)."
    new=old.replace(src,"A factory train proposes this way too, one change at a time through `sdlc.py close`, waiting at `wait` (`landing._pr_propose()`, `_pr_waiting()`).")
    w=textwrap.wrap(new,100,break_on_hyphens=False,break_long_words=False)
    print(j-s,len(w))
    lines[s:j]=w
    open(p,"w",newline="\n").write("\n".join(lines))
    EOF
    git diff AGENTS.md | head -16; uv run --group dev pytest -q tests/test_feature_map.py -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
    27 26
    diff --git a/AGENTS.md b/AGENTS.md
    index 05a69462..e614c650 100644
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -209,8 +209,9 @@ back from the `Close` (`_change_base()`), whose author date is the proposal's da
     One yes covers the later runs unless what it named changed: the script words the question and says
     `asks` (`_covered()`, `_question()`), and a run records or runs only the deploy and cleanup a yes
     named (`_agreed()`, by the key `--approved` carries). It never finishes over commits the pull
    -request merged without (`_unmerged()`). The factory lands nothing this way (`pr_mode_refusal()`).
    -REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.
    +request merged without (`_unmerged()`). A factory train proposes this way too, one change at a time
    +through `sdlc.py close`, waiting at `wait` (`landing._pr_propose()`, `_pr_waiting()`). REFERENCE.md,
    +*Landing through a pull request*; `closing.py`'s docstring.

     **Dropping.** `/sdlc:drop` writes the reason; `sdlc.py drop` stamps `stage: dropped` and commits the
     folder on its branch (`cmd_drop()`); close records it on `main` as a `Drop NNN-slug` merge that
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    1 failed, 14 passed in 2.01s

### Call 54

Command:
    uv run --group dev pytest -q tests/test_feature_map.py::test_agents_md_architecture_stays_a_map -p no:randomly 2>&1 | grep -E "Error|runs to" | head -3; git show HEAD:AGENTS.md | uv run --group dev python -c "
    import sys;l=sys.stdin.read().splitlines();print(l.index('## Invariants the tests enforce')-l.index('## Architecture'))"
Exit: 0
Output:
            blank lines runs past 30 lines, and the section runs to at most 400: a rule's detail goes where
                f"{longest[0][:60]!r} runs to {len(longest)} lines, past {MAP_BLOCK_LINES}: move its detail"
    >       assert len(section) <= MAP_LINES, f"Architecture runs to {len(section)} lines, past {MAP_LINES}"
    400

### Call 55

Command:
    uv run --group dev python - <<'EOF'
    import textwrap
    p="AGENTS.md"
    lines=open(p).read().split("\n")
    s=next(n for n,l in enumerate(lines) if l.startswith("**Landing through a pull request: `_close_pr()`,**"))
    j=s
    while lines[j].strip(): j+=1
    old=" ".join(lines[s:j])
    src="A factory train proposes this way too, one change at a time through `sdlc.py close`, waiting at `wait` (`landing._pr_propose()`, `_pr_waiting()`)."
    for cand in ["A factory train proposes this way, one change at a time (`landing._pr_propose()`).",
                 "A factory train proposes this way, one at a time (`landing._pr_propose()`)."]:
        new=old.replace(src,cand)
        w=textwrap.wrap(new,100,break_on_hyphens=False,break_long_words=False)
        print(len(w))
        if len(w)<=25:
            lines[s:j]=w
            open(p,"w",newline="\n").write("\n".join(lines)); print("written"); break
    EOF
    uv run --group dev pytest -q tests/test_feature_map.py -p no:randomly 2>&1 | tail -1
Exit: 0
Output:
    25
    written
    15 passed in 1.37s

### Call 56

Command:
    tail -15 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-555-factory-lands-through-prs/0fdc467f-cf86-478b-9aae-14773e098455/tasks/b27s0upfi.output
Exit: 0
Output:
    (Bash completed with no output)

### Call 57

Command:
    for f in landing train autopilot; do echo "== $f"; uv run --group dev python - "$f" <<'EOF'
    import ast,sys
    p=f"plugins/factory/scripts/{sys.argv[1]}.py"
    d=ast.get_docstring(ast.parse(open(p).read()))
    print(len(d.splitlines()))
    for n,l in enumerate(d.splitlines()):
        if any(k in l for k in ("pr\"","pull request","fast-forward","close","land =","527")): print(n,l)
    EOF
    done
Exit: 0
Output:
    == landing
    48
    3 `cmd_land_close()`, which moves a change's branch onto the base past the `Close` commits before
    32 What it keeps: it commits only through `sdlc.py`'s own `ship` and `close` of the factory's own
    33 version (`factory.sdlc_path()`); a branch moves only by `resolve --onto`, `land --close`,
    34 `train --eject` and `--stop`, each printing its undo, `land --close` here and the rest in
    43 --close` runs it through `sdlc`'s close, which runs it once after the change lands (448). Here it
    45 passes itself, the question's clause and `shown`'s line, and the loop's stop after a close whose
    47 with each close's deploy in the exit JSON's `deploys`.
    == train
    45
    13 before it in `land-check`'s order by `resolve --onto`, and the changes are closed in order by
    14 `land --close`.
    27 The branches move only by `resolve --onto`, `land --close`, `--eject` and `--stop`, each printing
    30 `sdlc.py`'s own `ship` and `close`, reached as `factory.landing.<name>`; `resolve --continue`
    == autopilot
    27

### Call 58

Command:
    sed -n 1,50p plugins/factory/scripts/landing.py; echo =====; sed -n 1,48p plugins/factory/scripts/train.py
Exit: 0
Output:
    its undo; `--stop` puts every change not landed back the same way. Nothing here commits: the
    commit, and every amend, is `landing.py`'s, the factory's one place that commits, through
    `sdlc.py`'s own `ship` and `close`, reached as `factory.landing.<name>`; `resolve --continue`
    replays a change's own commits onto its new base, as `git rebase` does.

    The loop: `train --run` takes the steps `train` names, each through the command the land skill
    ran, a subprocess of `factory.FACTORY_SCRIPT`, never this file, which has no path of its own; it
    runs `RUN_STEPS` and no other command, holds `TRAIN_RUN_LOCK` in the git common dir for its whole
    life, tells its children by `TRAIN_RUN_ENV`, ejects only a gate's fault (`RUN_EJECTS`) and stops at
    every step that is the person's (`RUN_STOPS`), and `--cancel` stops it between steps.

    The line between here, `landing.py` and `factory.py` is a rule `tests/test_modules.py` holds: a
    function lives here when it is the train's named entry or only code here calls it; one both halves
    call stays in `landing.py` and is reached through the binding. `factory.py` loads this file by path
    and binds `factory` here to a live view of its own names right after, so a test's stand-in on
    `factory.train.<name>` reaches every caller; `factory` is unbound while this file loads, so
    nothing evaluated at load may read it.
    """

    from __future__ import annotations

### Call 59

Command:
    sed -n 1,30p plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    The loop is this script, never an agent. Each judgment goes to a fresh agent session with no
    Write, through `factory.py agent` (the planner's `wave`, the intent-writer's `intent`, the build's
    own agents), and the script files the reply. Every step is a subprocess of `factory.py`, run with
    `factory.AUTOPILOT_RUN_ENV` naming the lock, the one way `--by autopilot` is accepted (R2), and
    only the commands `AUTOPILOT_STEPS` names, through `run_step()`, which the tests stand in for. It
    answers an escalated default as its default and a blocking line with its raiser's first option,
    always as `→ decided by autopilot:`, never the person's (R5, R17), and never a look or the
    reconsider line, the person's choices (465 R12); it holds what it
    must not land (`hold_causes()`, R19); and it counts two budgets the script computes from signals it
    already detects, never a model (`review_debt()`, `change_risk()`, R24–R26).

    The line between here and `factory.py` is the rule `tests/test_modules.py` holds for `landing.py`:
    a function lives here when it is the command or its run's named state, or only code here calls
    it; `factory.py` keeps what other modules read (the lock, `autopilot_running()`, `answer`, the
    agent's change-less tasks). `factory.py` loads this file by path and binds `factory` here to a live
    view of its own names, as it does `landing.py`; `factory` is unbound while this file loads, so
    nothing evaluated at load may read it, and this file has no path of its own.
    """

    from __future__ import annotations

### Call 60

Command:
    uv run --quiet --script scripts/sdlc.py accept 555 2>&1 | tail -20
Exit: 0
Output:
        },
        {
          "name": "The docs say the factory proposes through pull requests",
          "command": "! git grep -n -E \"The factory doesn't land this way|The factory lands nothing this way\" -- docs AGENTS.md plugins/factory/README.md &&\ntr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '**A factory landing.**' &&\ntr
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
      "base": "2dfe62a80f3a61c7df5c7b6841ff0a79481f8abe",
      "problems": [],
      "warnings": []
    }

### Call 61

Command:
    tail -15 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-555-factory-lands-through-prs/0fdc467f-cf86-478b-9aae-14773e098455/tasks/b27s0upfi.output
Exit: 0
Output:
    (Bash completed with no output)

### Call 62

Command:
    for i in $(seq 120); do grep -qE "passed|failed|error" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-555-factory-lands-through-prs/0fdc467f-cf86-478b-9aae-14773e098455/tasks/b27s0upfi.output && break; sleep 10; done; tail -15 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-555-factory-lands-through-prs/0fdc467f-cf86-478b-9aae-14773e098455/tasks/b27s0upfi.output
Exit: 0
Output:
            38,696; the split left 50,565 and 32,892."""
            for name, ceiling in FACTORY_BUDGETS.items():
                size = BY_ID[name].stat().st_size
    >           assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    E           AssertionError: sdlc-factory:land's SKILL.md is 34573 bytes, past its 33000
    E           assert 34573 <= 33000

    tests/test_skills.py:1758: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names
    FAILED tests/test_skills.py::test_every_gate_offers_two_to_four_answers[sdlc-factory:land]
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    3 failed, 1747 passed, 1 skipped in 670.56s (0:11:10)

    [exited with code 0]

### Call 63

Command:
    git show HEAD:plugins/factory/skills/land/SKILL.md | wc -c; wc -c plugins/factory/skills/land/SKILL.md; grep -n "FACTORY_BUDGETS = " -A6 tests/test_skills.py; grep -B5 -A30 "test_the_train_driver_takes_every_step_a_reading_names\b" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-555-factory-lands-through-prs/0fdc467f-cf86-478b-9aae-14773e098455/tasks/b27s0upfi.output | grep -E "^E|assert" | head; grep -A40 "test_every_gate_offers_two_to_four_answers.sdlc-factory:land. _" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-555-factory-lands-through-prs/0fdc467f-cf86-478b-9aae-14773e098455/tasks/b27s0upfi.output | grep -E "^E" | head
Exit: 0
Output:
       32954
       34573 plugins/factory/skills/land/SKILL.md
    1748:FACTORY_BUDGETS = {"sdlc-factory:build": 31_500, "sdlc-factory:land": 33_000}
    1749-
    1750-
    1751-def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    1752-    """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
    1753-    supervisor runs them many times a session, so what only some runs need goes in a side file
    1754-    and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
    E           AssertionError: sdlc-factory:land's SKILL.md is 34573 bytes, past its 33000
    E           assert 34573 <= 33000

### Call 64

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names -p no:randomly 2>&1 | grep -E "^E|^>" | head; grep -n "def test_the_train_driver_takes_every_step_a_reading_names" -A22 tests/test_train.py
Exit: 0
Output:
    2941-    the shared test driver (by a branch of `drive_train()`'s own, read from its source) and the
    2942-    loop (`RUN_STEPS`, a stop in `RUN_STOPS`, or `done`) take each; no test file keeps a driver
    2943-    of its own."""
    2944-    emitted = set(re.findall(r'done\(\s*"(\w+)"', inspect.getsource(factory.train._train_reading)))
    2945-    for steps in (factory.train._train_gate, factory.train._train_build):
    2946-        emitted |= set(re.findall(r'"next": "(\w+)"', inspect.getsource(steps)))
    2947-    emitted |= {"checks"}  # `checks_clearance()`'s `step`, named through `done()`
    2948-    verdicts = inspect.getsource(factory.landing.land_verdict)
    2949-    emitted |= set(re.findall(r'out\["next"\](?:, out\["\w+"\])? = \(?\s*"(\w+)"', verdicts))
    2950-    emitted |= {"eject", "stop"}  # `ejecting()` and `stopping()`
    2951-    emitted.discard("pass")  # a passing round goes on to the next change, never a step
    2952-    assert {"commit", "stack", "gate", "build", "review", "close", "done"} <= emitted
    2953-    assert emitted <= set(factory.train.TRAIN_STEPS), emitted - set(factory.train.TRAIN_STEPS)
    2954-    # The driver's own branches, read from its source: `nxt == "<step>"` and `nxt in (…)`.
    2955-    driver = inspect.getsource(drive_train)
    2956-    taken = set(re.findall(r'\bnxt == "(\w+)"', driver))
    2957-    for group in re.findall(r"\bnxt in \(([^)]*)\)", driver):
    2958-        taken |= set(re.findall(r'"(\w+)"', group))
    2959-    assert set(factory.train.TRAIN_STEPS) <= taken, set(factory.train.TRAIN_STEPS) - taken
    2960-    covered = set(factory.train.RUN_STEPS) | set(factory.train.RUN_STOPS) | {"done"}

### Call 65

Command:
    uv run --group dev pytest -q tests/test_train.py::test_the_train_driver_takes_every_step_a_reading_names -p no:randomly 2>&1 | tail -5; grep -n "test_the_train_driver_takes_every_step" -B2 -A60 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-555-factory-lands-through-prs/0fdc467f-cf86-478b-9aae-14773e098455/tasks/b27s0upfi.output | grep -E "Error|assert " | head
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.10s
    25-tests/test_skills.py:1758: AssertionError

### Call 66

Command:
    git diff plugins/factory/skills/land/SKILL.md; grep -n "resume.md\|cases.md" plugins/factory/skills/land/SKILL.md | head
Exit: 0
Output:
    +- **`wait`**: `land <NNN> --close` again, for a change waiting on its pull request: it reads it
    +  once through `close --check`, writing nothing in its worktree, and once GitHub has merged it,
    +  `sdlc.py close <NNN>` finishes it. The loop reads it once a minute for up to an hour, then stops
    +  at `wait` with exit 0 (`resume.md`).

     **When Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a context summary
     has happened,** read `resume.md`: it says where the loop stops, and how a rerun resumes the train.

    -**When the harness says the loop has exited**, read its JSON: `landed`, `live`, `moves`,
    +**When the harness says the loop has exited**, read its JSON: `landed`, `proposed` (each change
    +waiting on its pull request, with its `number` and `url`), `live`, `moves`,
     `gates`, `ungated` (why no gate ran, when the base branch names no `[commands] check`; null
     otherwise), `ejected` (each with its `reason` and `cause`), the `undos` of the ejections it made (one
     whose record couldn't be written with its `problems`: say each), and either
    78:(`resume.md`); a second train is refused while one is under way. A reading with `running: true` is
    141:**When a change in the batch has `cases` with a `scope` or an `unread`,** read `cases.md` before the
    238:  `noted`, the run `cases.md` names.
    347:  out of time stops there too, for the person to run again (`resume.md`).
    364:  at `wait` with exit 0 (`resume.md`).
    367:has happened,** read `resume.md`: it says where the loop stops, and how a rerun resumes the train.

### Call 67

Command:
    wc -c plugins/factory/skills/land/SKILL.md; uv run --group dev pytest -q tests/test_skills.py tests/test_factory_loop.py -k "land or skill or side" -p no:randomly 2>&1 | tail -8
Exit: 0
Output:
       33056 plugins/factory/skills/land/SKILL.md
    >           assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    E           AssertionError: sdlc-factory:land's SKILL.md is 33056 bytes, past its 33000
    E           assert 33056 <= 33000

    tests/test_skills.py:1758: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 657 passed, 226 deselected in 14.19s

### Call 68

Command:
    sed -n 2065,2090p tests/test_factory_loop.py; git grep -n "TRAIN_STEPS" tests | grep -i skill
Exit: 0
Output:
        """250 R12: the builder's prompt, the factory README and the land skill name the line."""
        plugin = ROOT / "plugins" / "factory"
        builder = (plugin / "agents" / "builder.md").read_text(encoding="utf-8")
        assert "- PERSON:" in builder and "- UNTESTABLE:" in builder
        assert "- PERSON:" in (plugin / "README.md").read_text(encoding="utf-8")
        land = (plugin / "skills" / "land" / "SKILL.md").read_text(encoding="utf-8")
        assert "`person`" in land and "Person's steps" in land
        build = (plugin / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")
        assert "person's steps" in build


    # ---------------------------------------------------------------- an escalation it can read (246)


    def _approved_once(root: Path, decision: str) -> Path:
        """Round 1 built and reviewed clean, and the approver's `decision` on it."""
        _round(root, 1)
        folder = root / ".sdlc" / "work" / NAME
        (folder / "decision.md").write_text(decision, encoding="utf-8")
        return folder

### Call 69

Command:
    wc -c plugins/factory/skills/land/SKILL.md; uv run --group dev pytest -q tests/test_skills.py -p no:randomly 2>&1 | tail -3
Exit: 0
Output:
       32968 plugins/factory/skills/land/SKILL.md
    ........................................................................ [ 90%]
    ................................................................         [100%]
    640 passed in 12.34s

### Call 70

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_an_unmet_prerequisite_refuses_before_the_question" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: {'batch': [{'change': '001-aa', 'worktree': '<tmp>/pytest-of-jafael...worktrees/001-aa', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit':
    E       assert (0 == 1)
    E       AssertionError: {'batch': [{'change': '001-aa', 'worktree': '<tmp>/pytest-of-jafael...worktrees/001-aa', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit':
    E       assert (0 == 1)
    2 failed in 2.53s

### Call 71

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_an_unmet_prerequisite_refuses_before_the_question" "tests/test_land_pr.py::test_the_question_says_each_change_is_proposed" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0x7cc55b2300>('Propose 2 changes in this order, 001-a, 002-b, ')
    E        +    where <built-in method startswith of str object at 0x7cc55b2300> = "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as shown, or the one you give, co...ed); the plugin never merges a pull re
    1 failed, 2 passed in 2.04s

### Call 72

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_the_question_says_each_change_is_proposed" "tests/test_land_pr.py::test_a_local_train_runs_close_alone" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: [['close', '001', '--check'], ['close', '001'], ['close', '002', '--check'], ['close', '002']]
    E       assert [['close', '0...lose', '002']] == [['close', '0...lose', '002']]
    E
    E         At index 0 diff: ['close', '001', '--check'] != ['close', '001']

### Call 73

Command:
    grep -n "_train_gate\|# [0-9]\. \|return done(\"close\"" plugins/factory/scripts/train.py | sed -n 1,30p
Exit: 0
Output:
    725:    # 0. A change proposed through its pull request waits on it, before anything else moves (555
    748:    # 1. Every change committed, in order, each in its worktree.
    780:    # 2. Each stacked on the one before it. A fix a state from before 456 stored is never made: the
    804:    # 3. The gate, once at the tip; a red tip bisected. Then the build, once at the tip, when a
    806:    gate = _train_gate(main, cfg, state, trees) or _train_build(main, state, trees)
    820:    # 4. Each moved change's landing round, as `land-verdicts` reads it.
    841:    # 5. Closed in order.
    842:    return done("close", train_live(state)[0])
    874:    bisected prefix's (`_train_gate()`, `_train_build()`), so every change in that prefix is at
    911:def _train_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:

### Call 74

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_local_train_runs_close_alone" "tests/test_land_pr.py::test_nothing_is_proposed_before_the_gate" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    2 passed in 7.11s

### Call 75

Command:
    sed -n 800,845p plugins/factory/scripts/train.py
Exit: 0
Output:
                continue
            verdict = factory.landing.land_verdict(tree, folder, cfg, n)
            if verdict["next"] == "pass":
                continue
            if verdict["next"] == "stop":
                # Only checks out of time, alone in the round: running them again may land it (529 R12).
                only = verdict["timed_out"] if len(verdict["problems"]) == 1 else None
                late = {"timed_out": only} if only else {}
                return ejecting(name, "; ".join(verdict["problems"]), "review", **late)
            if verdict["next"] == "accept":
                # Run again as stacked: by the loop itself only while cleared (185 R2–R8).
                cleared = factory.landing.checks_clearance(tree, folder, state["changes"][name])
                shown = {"clear": cleared["clear"], "why": cleared["why"]}
                return done(cleared["step"], name, verdict=verdict, checks=shown)
            return done(verdict["next"], name, verdict=verdict)
        # 5. Closed in order.
        return done("close", train_live(state)[0])


    def _train_waits(state: dict, trees: dict[str, Path], name: str) -> None:

### Call 76

Command:
    uv run --group dev pytest -q -s -p no:randomly "tests/test_land_pr.py::test_nothing_is_proposed_before_the_gate" 2>&1 | grep DEBUG
Exit: 0
Output:
    DEBUG [('commit', 0), ('commit', 0), ('stack', 0), ('gate', 0), ('eject', 0), ('close', 0)] None

### Call 77

Command:
    grep -n "_train_gate(\|def ejecting\|\"gate\")" plugins/factory/scripts/train.py plugins/factory/scripts/landing.py | head
Exit: 0
Output:
    plugins/factory/scripts/train.py:719:    def ejecting(name: str, why: str, cause: str, **more) -> int:
    plugins/factory/scripts/train.py:806:    gate = None and (_train_gate(main, cfg, state, trees) or _train_build(main, state, trees))
    plugins/factory/scripts/train.py:816:            return ejecting(gate["change"], gate["reason"], "gate")
    plugins/factory/scripts/train.py:874:    bisected prefix's (`_train_gate()`, `_train_build()`), so every change in that prefix is at
    plugins/factory/scripts/train.py:911:def _train_gate(main: Path, cfg: dict, state: dict, trees: dict[str, Path]) -> dict | None:

### Call 78

Command:
    sed -n 911,935p plugins/factory/scripts/train.py
Exit: 0
Output:
        in `check`'s place. Each reuse settles a prefix, so the loop ends. A folder the leak scan
        refuses (`leak_lines()`, 484 D6) is never reused: its `gate` is named, and is red. A prefix
        the reuse rules leave to run, below a red tip, names in `bisect` the `bisect_check` that
        `gate --land` runs there in `check`'s place, when `bisect_for()` gives one (564 R3)."""

        def bisecting(step: dict) -> dict:
            if cut := bisect_for(trees[step["change"]], state, step["change"]):
                step["bisect"] = cut[0]
            return step

        for _ in range(len(train_live(state)) + 1):
            step = _named_gate(main, cfg, state, trees)
            if step is None or step["next"] != "gate":
                return step
            name = step["change"]
            found = reusable_gate(state, name)
            if found is None:
                return bisecting(step)
            tree = trees[name]
            if found["scope"] == "full" and leak_lines(tree, tree / factory.work_rel(tree) / name):

### Call 79

Command:
    sed -n 712,724p plugins/factory/scripts/train.py
Exit: 0
Output:
            return factory.emit(out)

        def stopping(why: str) -> int:
            state["stop_reason"] = why
            out["problems"].append(why)
            return done("stop", reason=why)

        def ejecting(name: str, why: str, cause: str, **more) -> int:
            """The change at fault, and why (R16): `gate`, the first red prefix's last change;
            `review`, a landing round that stops; `refusal`, a landing command's own."""
            state["changes"][name].update(fault=why, fault_cause=cause)
            return done("eject", name, reason=why, cause=cause, **more)

### Call 80

Command:
    grep -n "def _named_gate" -A45 plugins/factory/scripts/train.py | grep -n "PASS\|FAIL\|red\|eject" | head
Exit: 0
Output:
    3:949-    attempt on the stack as it stands), `gate` at a bisected prefix, `eject` of the change at
    4:950-    fault (the last of the first red prefix), or `stop` when the first change is ejected twice
    5:951-    in a row, the base's own check being the likelier fault. The green prefix `g` and red prefix
    8:954-    its `bisects` names the tip's red as it is now (`_tip_red()`): it never settles a tip, and a
    9:955-    pass told of one red never settles another after an ejection. A bisect's red next to a green
    10:956-    ejects as any red does, its reason naming `bisect_check` (R8)."""
    20:966-    tip_red = _tip_red(state)
    21:967-    bound = _red_said(tip_red) if tip_red else None
    29:975-                continue  # a bisect's verdict below this tip's red alone (564 R7)
    31:977-    green = max([0, *(p for p, g in verdicts.items() if g["verdict"] == "PASS")])

### Call 81

Command:
    sed -n 966,1000p plugins/factory/scripts/train.py
Exit: 0
Output:
            if green == m and covers(verdicts[m]):
                return None
            return {"next": "gate", "change": live[m - 1], "prefix": m, "of": m}
        if red == green + 1:
            fault = live[red - 1]
            g = verdicts[red]
            by = " by bisect_check" if g.get("scope") == "bisect" else ""
            reason = (f"the gate failed on the stack up to {fault}{by} (exit {g['exit']}), in "
                      f"{g['file']}")  # fmt: skip
            last = state["ejections"][-1:]
            if red == 1 and last and last[0].get("first") and last[0]["change"] != fault:
                return {
                    "next": "stop",
                    "reason": (
                        f"the first change is at fault twice in a row ({last[0]['change']}, then "
                        f"{fault}): {base}'s own check is the likelier fault; {reason}"
                    ),
                }
            return {"next": "eject", "change": fault, "reason": reason, "prefix": red}
        p = (green + red) // 2

### Call 82

Command:
    uv run --group dev pytest -q -s -p no:randomly "tests/test_land_pr.py::test_nothing_is_proposed_before_the_gate" 2>&1 | grep -E "DEBUG|^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: the train didn't finish in 80 steps: {'under_way': True, 'next': 'gate', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-447/test_nothing_is_propos
    1 failed in 10.72s

### Call 83

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_nothing_is_proposed_before_the_gate" "tests/test_land_pr.py::test_a_train_proposes_one_change_at_a_time" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    2 passed in 9.48s

### Call 84

Command:
    grep -n "\"asks\"" scripts/closing.py | head; grep -n "def _covered" -A30 scripts/closing.py | head -45
Exit: 0
Output:
    3590-
    3591-def _check_pr(c: _Close) -> int:
    3592-    """`--check` for a change that lands through a pull request: every refusal the run would give
    3593-    that can be read without fetching the base branch, then its question, whether it needs asking
    3594-    (`asks`), and the question's preview."""
    3595-    report, table = c.report, sdlc.run_records.PROPOSAL_LIFECYCLE
    3596-    if c.state == "closed":
    3597-        report["asks"] = False
    3598-        return _say_closed(c)
    3599-    proposing = c.state is None or c.state in table["refreshes"]
    3600-    again = not _shipped_again(c)
    3601-    if proposing:
    3602-        report["refusals"] += _proposal_refusals(c)
    3603-        step = "again" if c.state else "propose"
    3604-        names = ["commit", "push branch", "pull request"]
    3605-        if c.fold:
    3606-            step, names = "fold" if again else "fold again", ["fold", *names]
    3607-            report["fold"] = {"tip": c.fold["tip"], "commits": [
    3608-                {k: v for k, v in f.items() if k != "email"} for f in c.fold["commits"]
    3609-            ]}  # fmt: skip

### Call 85

Command:
    grep -n "def train_live" -A8 plugins/factory/scripts/train.py
Exit: 0
Output:
    248:def train_live(state: dict) -> list[str]:
    249-    """The changes still in the train, in its order: neither ejected nor landed."""
    250-    member_state = factory.run_records.member_state
    251-    return [n for n in state["order"] if member_state(state, n) == "live"]
    252-
    253-
    254-def train_onto(state: dict, name: str) -> str | None:
    255-    """What change `name` stacks on: the stacked commit of the live change before it, or, first
    256-    in the train as it stands, `base_tip` (the base's tip at the start, the last landed change's

### Call 86

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_train_proposes_one_change_at_a_time" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'under_way': True, 'next': 'close', 'change': '002-bb', 'worktree': '<tmp>/pytest-of-<user>/pytest-449/test_a_train_proposes_one_chan0/host/.claude/worktrees/002
    E       assert ('close', '002-bb') == ('wait', '001-aa')
    E
    E         At index 0 diff: 'close' != 'wait'

### Call 87

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_train_proposes_one_change_at_a_time" "tests/test_land_pr.py::test_another_deploy_than_the_yes_stops_before_the_proposal" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'change': '001-aa', 'state': 'proposed', 'pr': {'number': 1001, 'url': 'https://github.com/o/r/pull/1001', 'auto_merge': True, 'why': None}, 'next': "GitHub merges it once the repo's rules pass; then /sdlc:close 001
    E       assert (0 == 1)
    1 failed, 1 passed in 7.89s

### Call 88

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_another_deploy_than_the_yes_stops_before_the_proposal" "tests/test_land_pr.py::test_a_remote_base_that_moved_stops_the_proposal" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'change': '001-aa', 'state': 'proposed', 'pr': {'number': 1001, 'url': 'https://github.com/o/r/pull/1001', 'auto_merge': True, 'why': None}, 'next': "GitHub merges it once the repo's rules pass; then /sdlc:close 001
    E       assert (0 == 1)
    1 failed, 1 passed in 4.44s

### Call 89

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_remote_base_that_moved_stops_the_proposal" "tests/test_land_pr.py::test_a_proposed_change_is_never_written_to" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    2 passed in 7.61s

### Call 90

Command:
    grep -n "def _amend_record\|def _record_land" -A6 plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py | head -24; cat .sdlc/work/555-factory-lands-through-prs/runs/.gitignore 2>/dev/null; git check-ignore -v .sdlc/work/555-factory-lands-through-prs/runs/land-step.md
Exit: 1
Output:
    plugins/factory/scripts/landing.py:3081:def _amend_record(
    plugins/factory/scripts/landing.py-3082-    root: Path, folder: Path, also: list[str] = (), message: str | None = None
    plugins/factory/scripts/landing.py-3083-) -> str | None:
    plugins/factory/scripts/landing.py-3084-    """The landing's own record (its gate, its review, a resolved conflict's marker, the run's
    plugins/factory/scripts/landing.py-3085-    costs), written after the change's commit, amended into that commit, so the change lands as
    plugins/factory/scripts/landing.py-3086-    one commit, and `sdlc.py base` and `close` find the worktree clean. Why not, or None: anything
    plugins/factory/scripts/landing.py-3087-    dirty outside the change's folder is not the landing's, and is refused, but the paths `also`
    plugins/factory/scripts/factory.py:4840:def _record_land(
    plugins/factory/scripts/factory.py-4841-    root: Path, folder: Path, step: str, problems: list[str] = (), waits: str | None = None
    plugins/factory/scripts/factory.py-4842-) -> None:
    plugins/factory/scripts/factory.py-4843-    """Write `runs/land-step.md` for landing step `step`, keeping `SINCE:` while the step and
    plugins/factory/scripts/factory.py-4844-    round hold (the reviewers started together share one start); a `stop` or an `eject` records
    plugins/factory/scripts/factory.py-4845-    the step it stopped after, the one the record named, and `problems`; a change a train names
    plugins/factory/scripts/factory.py-4846-    carries its place, `TRAIN: k of n`, and the train's moves; a `wait` what it waits on

### Call 91

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_proposed_change_is_never_written_to" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: assert ('M .sdlc/work...d-times.jsonl' == ''
    E
    E             + M .sdlc/work/001-aa/runs/land-step.md
    E             +  M .sdlc/work/001-aa/runs/land-times.jsonl)

### Call 92

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_proposed_change_is_never_written_to" "tests/test_land_pr.py::test_the_loop_waits_then_stops_at_wait" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
            close's `--check`, and stops at `wait`, exit 0, naming it, once `MERGE_WAIT` has passed; a
    E       AssertionError: ([30.0, 30.0, 30.0, 30.0, 30.0, 30.0], [['close', '001', '--check'], ['close', '001', '--check'], ['close', '001', '--check'], ['close', '001', '--check'], ['close', '001', '--check'], ['close', '001', '--check'], ..
    E       assert ([30.0, 30.0, ...0, 30.0, 30.0] == [60, 60, 60]
    E

### Call 93

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_the_loop_waits_then_stops_at_wait" "tests/test_land_pr.py::test_a_stale_proposal_is_never_pushed_again" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: {'change': '001-aa', 'pr': {'number': 1001, 'url': 'https://github.com/o/r/pull/1001'}, 'refusals': ['close has no pul...ain recorded as #1001'], 'way_on': '/sdlc:close 001 by hand, or train --stop, which leaves
    E           assert (1 == 0)
    1 failed, 1 passed in 7.38s

### Call 94

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_stale_proposal_is_never_pushed_again" "tests/test_land_pr.py::test_a_merged_change_is_finished_with_its_own_landed_line" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Output:
    E       AssertionError: {'state': 'stopped', 'reason': "001-aa's worktree is gone while it waits on #1002, and main has no Close 001-aa: /sdlc...', 'head': '69dd912d0095'}], 'left_proposed': [{'change': '001-aa', 'number': 1002, 'way_on': '
    E       assert (None == 'done')
    E        +  where None = <built-in method get of dict object at 0x10b87cf80>('next')
    E        +    where <built-in method get of dict object at 0x10b87cf80> = {'state': 'stopped', 'reason': "001-aa's worktree is gone while it waits on #1002, and main has no Close 001-aa: /sdlc...', 'head': '69dd912d0095'}], 'left_proposed':
    E       AssertionError: {'state': 'stopped', 'reason': "001-aa's worktree is gone while it waits on #1002, and main has no Close 001-aa: /sdlc...', 'head': '767949faf7c9'}], 'left_proposed': [{'change': '001-aa', 'number': 1002, 'way_on': '
    E       assert (None == 'done')

### Call 95

Command:
    git diff plugins/factory/scripts/landing.py | grep -n "live =" ; uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_merged_change_is_finished_with_its_own_landed_line" "tests/test_land_pr.py::test_a_merge_onto_a_moved_base_gates_the_next_again" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    478:+    live = [state["changes"][n] for n in factory.train.train_live(state)]
    E       AssertionError: {'base': 'main', 'by': 'person', 'order': ['001-aa', '002-bb'], 'changes': {'001-aa': {'worktree': '/private/var/folde...', 'on': '466e4ca73c64d04e1b151771ed6e7077fc6488e1', 'stacked': '44bdb8a8b6f60dc228ab2aa2954c67
    E       assert (0 == 1)
    1 failed, 3 passed in 21.79s

### Call 96

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_merge_onto_a_moved_base_gates_the_next_again" "tests/test_land_pr.py::test_a_closed_pull_request_stops_the_train" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'next': 'wait', 'change': '001-aa', 'cause': None, 'reason': 'close has no pull request for 001-aa, which the train recorded as #1002', ...}
    E       assert ('/sdlc:drop 001' in '/sdlc:close 001 by hand, or train --stop, which leaves a proposed change as it is')
    1 failed, 1 passed in 8.78s

### Call 97

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_closed_pull_request_stops_the_train" "tests/test_land_pr.py::test_stop_leaves_a_proposed_change_proposed" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'state': 'stopped', 'reason': 'the train was stopped', 'put_back': [{'change': '002-bb', 'undo': 'git reset --keep 96b270fb86580a16d9f00211d59d3c68e684779a', 'head': 'd31b8ca14431'}], 'left_proposed': [], ...}
    E       assert (0 == 0 and [] == [{'change': '...c:close 001'}]
    E
    E         Right contains one more item: {'change': '001-aa', 'number': 1002, 'way_on': '/sdlc:close 001'}

### Call 98

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_stop_leaves_a_proposed_change_proposed" "tests/test_land_pr.py::test_a_killed_train_proposes_once" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
    4 passed in 14.54s

### Call 99

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_killed_train_proposes_once" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
    3 passed in 11.02s

### Call 100

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_killed_train_proposes_once" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: {'state': 'stopped', 'reason': "001-aa's worktree is gone while it waits on #1001, and main has no Close 001-aa: /sdlc...01 by hand", 'put_back': [], 'left_proposed': [{'change': '001-aa', 'number': 1001, 'way_on': '
    E       assert None == 'done'
    E        +  where None = <built-in method get of dict object at 0x10b829380>('next')
    E        +    where <built-in method get of dict object at 0x10b829380> = {'state': 'stopped', 'reason': "001-aa's worktree is gone while it waits on #1001, and main has no Close 001-aa: /sdlc...01 by hand", 'put_back': [], 'left_proposed':
    E       AssertionError: {'state': 'stopped', 'reason': "001-aa's worktree is gone while it waits on #1001, and main has no Close 001-aa: /sdlc...01 by hand", 'put_back': [], 'left_proposed': [{'change': '001-aa', 'number': 1001, 'way_on': '
    E       assert None == 'done'
    E        +  where None = <built-in method get of dict object at 0x10b9ecf80>('next')
    E        +    where <built-in method get of dict object at 0x10b9ecf80> = {'state': 'stopped', 'reason': "001-aa's worktree is gone while it waits on #1001, and main has no Close 001-aa: /sdlc...01 by hand", 'put_back': [], 'left_proposed':

### Call 101

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_killed_train_proposes_once" "tests/test_land_pr.py::test_a_repo_that_switches_to_pull_requests_mid_train" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    4 passed in 14.48s

### Call 102

Command:
    grep -n 'base = factory._base(root)' plugins/factory/scripts/landing.py | head -3; sed -n 1261,1270p plugins/factory/scripts/landing.py
Exit: 0
Output:
    182:    base = factory._base(root)
    329:        base = factory._base(root)
    1174:    base = factory._base(root)
    CLOSE_KEYS = (
        ("commands", "land_deploy"), ("commands", "land_deploy_handover"),
        ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
        ("archive", "target"), ("archive", "command"), ("git", "push"), ("git", "land"),
        ("release", "remote"),
    )  # fmt: skip


    def through_pr(root: Path) -> bool:
        """Whether the base branch's committed config says `[git] land = "pr"` (555): read at the

### Call 103

Command:
    sed -n 1270,1282p plugins/factory/scripts/landing.py
Exit: 0
Output:
        """Whether the base branch's committed config says `[git] land = "pr"` (555): read at the
        branch, as close reads it, so neither the main checkout's own edit nor a change decides it; a
        config that won't parse is every other reading's to say. A change's own close may still go
        the other way (R17): `land --close` follows close's report."""
        base = factory._base(root)
        text = factory._git(root, "show", f"{base}:{factory.SDLC_CONFIG.as_posix()}") if base else None
        try:
            git = tomllib.loads(text or "").get("git")
        except tomllib.TOMLDecodeError:
            return False
        return isinstance(git, dict) and git.get("land") == "pr"

### Call 104

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_repo_that_switches_to_pull_requests_mid_train" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    1 passed in 4.95s

### Call 105

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_repo_that_switches_to_pull_requests_mid_train" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'change': '001-aa', 'refusals': ['lc-Review: test changes=0 requests=0",
    E               "Sdlc-Happy: intent=unknown build=unk...da878"
    E             ]
    E           }

### Call 106

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_repo_that_switches_to_pull_requests_mid_train" 2>&1 | tail -1; uv run --group dev pytest -q -p no:randomly tests/test_train_lifecycle.py 2>&1 | grep -E "^FAILED|passed|failed" | head -8
Exit: 0
Output:
    1 passed in 4.57s
    FAILED tests/test_train_lifecycle.py::test_a_changes_state_is_read_from_the_trains_file[proposed]
    FAILED tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[proposed]
    3 failed, 40 passed in 19.09s

### Call 107

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_train_lifecycle.py "tests/test_land_pr.py::test_status_and_the_board_show_a_change_waiting_on_its_pull_request" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: ["sdlc._train_lines in proposed says 'waiting', its cell 'waiting on #7'"]
    E       assert not ["sdlc._train_lines in proposed says 'waiting', its cell 'waiting on #7'"]
    E       AssertionError: ['    1. 001-aa  waiting', '    2. 002-bb  no step recorded', '    no loop runs it: /sdlc-factory:land 001']
    E       assert '    1. 001-aa  waiting on #7' in ['    1. 001-aa  waiting', '    2. 002-bb  no step recorded', '    no loop runs it: /sdlc-factory:land 001']
    FAILED tests/test_train_lifecycle.py::test_every_reader_of_a_changes_state_says_what_its_cell_does[proposed]

### Call 108

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_status_and_the_board_show_a_change_waiting_on_its_pull_request" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'change': '001-aa', 'id': '001', 'slug': 'aa', 'title': '001 — aa', ...}
    E       assert None == 'waiting on #7'
    E        +  where None = <built-in method get of dict object at 0x10bcd6680>('wait')

### Call 109

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_status_and_the_board_show_a_change_waiting_on_its_pull_request" "tests/test_land_pr.py::test_autopilot_builds_on_while_a_proposal_waits" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: ([['land-check', '001'], ['train', '--begin', '001', '--by', 'autopilot'], ['train', '--run'], ['train', '--stop']], {... 'wait', 'change': '001-aa', 'waiting': True, 'reason': '#7 waits', ...}}, 'said': ''}], 'kinds
    E       assert (['train', '--stop'] not in [['land-check', '001'], ['train', '--begin', '001', '--by', 'autopilot'], ['train', '--run'], ['train', '--stop']])
    1 failed, 1 passed in 2.24s

### Call 110

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_autopilot_builds_on_while_a_proposal_waits" "tests/test_land_pr.py::test_a_proposal_releases_no_hold" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    2 passed in 4.65s

### Call 111

Command:
    grep -n "^def released_by" -A30 plugins/factory/scripts/landing.py | grep -n "dep_states\|waiting\|if " | head
Exit: 0
Output:
    3:3662-    by name, whose `runs/held.md` names `closed` and has no id still waiting (`dep_states()`),
    8:3667-    supervisor waiting on the hold, or the person, starts it."""
    11:3670-    if problems is not None:
    17:3676-        if base is None or t["stage"] == "dropped" or record is None:
    19:3678-        if not any(factory.names_change(closed, i) for i in record["on"]):
    21:3680-        states = factory.holding.dep_states(root, base, record["on"], name)
    22:3681-        if any(s == "waits" for _, s, _ in states):
    27:3686-        if approves:

### Call 112

Command:
    sed -n 3680,3683p plugins/factory/scripts/landing.py
Exit: 0
Output:
            states = factory.holding.dep_states(root, base, record["on"], name)
            if any(s == "waits" for _, s, _ in states):
                continue
            approves = factory.run_records.held_approves(folder)

### Call 113

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_land_pr.py::test_a_proposal_releases_no_hold" 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'change': '001-aa', 'state': 'proposed', 'pr': {'number': 1002, 'url': 'https://github.com/o/r/pull/1002', 'auto_merge': True, 'why': None}, 'released': [{'change': '002-cc', 'approves': None, 'instructions': []}],
    E       assert (0 == 0 and 'proposed' == 'proposed'
    E

### Call 114

Command:
    git diff HEAD --stat; git diff | grep -nE "BROKEN|or True|and False|if False|HEAD:\{|MERGE_EVERY / 2|= \[\]:|live =\[" ; uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -2
Exit: 1
Output:
    759 |     "sdlc.print_status": "prints `_train_lines()`",
    760 |     "landing._close_guards": "the checks `_land_close_step()` makes before a close, its cells",
    761 |     "landing._close_here": "records a live change landed by its local close, for `_land_close_step()`",
        |                                                                                                     ^^^
    762 |     "landing._pr_first": "refuses a proposal unless the change is live and next, for "
    763 |     "`_land_close_step()`",
        |

    E501 Line too long (101 > 100)
       --> tests/test_train_lifecycle.py:783:101
        |
    781 |     "train._run_end": "the loop's exit JSON: who landed, who is live, who was ejected",
    782 |     "landing._train_moved": "unstacks every live change once the base moved",
    783 |     "landing.finished": "records a merged change landed, unstacking the live ones if the base moved",
        |                                                                                                     ^
    784 | }
    785 | ASKED = {
        |

    Found 2 errors.

### Call 115

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . 2>&1 | tail -3
Exit: 0
Output:
    All checks passed!
    483 files already formatted

### Call 116

Command:
    git grep -n -E "\`ready\`.*\`landed\`.*\`held\`|building.*ready.*landed|\`stack\`.*\`gate\`.*\`close\`|commit.*stack.*resolve.*gate.*close" -- '*.md' | grep -v "^.sdlc/work" | head
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills'
    plugins/factory/skills/land/SKILL.md:192:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as

### Call 117

Command:
    git grep -n "MERGE_EVERY\|MERGE_WAIT" -- '*.md' | grep -v "^.sdlc/work"; uv run --quiet --script scripts/sdlc.py drift 2>&1 | tail -3
Exit: 0
Output:
    plugins/factory/README.md:218:  --check` every `MERGE_EVERY` (60) seconds for up to `MERGE_WAIT` (3600), writing nothing in its
    plugins/factory/README.md:1558:with its pull request, the run builds on, reads the train again at most once in `MERGE_EVERY` and
        }
      }
    }

### Call 118

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 555 2>&1 | tail -25
Exit: 0
Output:
                "def asked(home):\n    return deploy_record(home)\n"
                "def shown(a):\n    return a['deploys']\n"
                "def deploy_of(d):\n    return d.get('state')\n"
                "def other(d):\n    return d.get('state')\n"
            )
            assert lifecycles.found_in("m", sample, _reads) == {"m.asked", "m.shown", "m.deploy_of"}
            left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
    >       assert not left, left
    E       AssertionError: ['autopilot.train_ran reads the state: list it', 'landing._approved reads the state: list it', 'autopilot.land_batch is listed and reads it no more']
    E       assert not ['autopilot.train_ran reads the state: list it', 'landing._approved reads the state: list it', 'autopilot.land_batch is listed and reads it no more']

    tests/test_deploy_lifecycle.py:365: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_deploy_lifecycle.py::test_no_reader_of_the_state_is_left_out - AssertionError: ['autopilot.train_ran reads the state: list it', 'landing._approved reads the state: list it', 'autopilot.land_batch is listed and reads it no
    assert not ['autopilot.train_ran reads the state: list it', 'landing._approved reads the state: list it', 'autopilot.land_batch is listed and reads it no more']
    1 failed, 2445 passed, 120 skipped in 166.56s (0:02:46)
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_deploy_lifecycle.py::test_no_reader_of_the_state_is_left_out - AssertionError: ['autopilot.train_ran reads the state: list it', 'landing._approved reads the state: list it', 'autopilot.land_batch is listed and reads it no
    Remote gate red (red at gate (2): pytest): run 51790579180

### Call 119

Command:
    grep -n "autopilot.land_batch\|^READERS\|^PASSES_ON\|def _reads" -A3 tests/test_deploy_lifecycle.py | head -40
Exit: 0
Output:
    248:READERS = {
    249-    "run_records.deploy_state": (lambda root, state, capsys: _state(root, OTHER), {
    250-        None: None, "running": "running", "deploying": "deploying", "stopped": "stopped",
    251-        "waiting": "waiting",
    --
    300:PASSES_ON = {
    301-    "sdlc._write_deploy_record": "the one writer: reads the record to keep its other entries",
    302-    "sdlc.cli_status": "puts `deploys_of()` in what `print_status()` and `--json` show",
    303-    "board.state": "puts `deploys_of()` in `/state.json`, for the page",
    --
    317:    "autopilot.land_batch": "hands a train's `deploys` to `deploy_stop()`",
    318-}
    319-ASKED = {
    320-    "deploy_record", "deploy_running", "deploy_state", "deploys_of", "deploy_line", "_open_deploys",
    --
    324:def _reads(module: str, fn: ast.AST) -> bool:
    325-    """Whether a function reads a deploy's state: it calls one of the readers `ASKED` names, takes
    326-    a `deploy` or `deploys` key, or is named for a deploy and takes a `state`."""
    327-    keys = lifecycles.keys_read(fn)

### Call 120

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_deploy_lifecycle.py 2>&1 | tail -2
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 72.68s (0:01:12)

### Call 121

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 555 2>&1 | tail -8
Exit: 0
Output:
      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

## Run 2

Session: 0fdc467f-cf86-478b-9aae-14773e098455
Task: mend
Replaced: 26a4cc4427bf1509

### Call 1

Command:
    uv run --group dev pytest tests/test_land_pr.py tests/test_train_lifecycle.py -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ...................................................................      [100%]
    67 passed in 191.73s (0:03:11)

### Call 2

Command:
    uv run --group dev pytest -q tests/test_feature_map.py -p no:randomly
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 1.46s

### Call 3

Command:
    uv run --group dev pytest -q tests/test_skills.py -p no:randomly
Exit: 0
Output:
    ........................................................................ [ 11%]
    ........................................................................ [ 22%]
    ........................................................................ [ 33%]
    ........................................................................ [ 45%]
    ........................................................................ [ 56%]
    ........................................................................ [ 67%]
    ........................................................................ [ 78%]
    ........................................................................ [ 90%]
    ................................................................         [100%]
    640 passed in 57.13s

### Call 4

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_deploy_lifecycle.py
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 7.78s

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py accept 555
Exit: 0
Output:
        },
        {
          "name": "The docs say the factory proposes through pull requests",
          "command": "! git grep -n -E \"The factory doesn't land this way|The factory lands nothing this way\" -- docs AGENTS.md plugins/factory/README.md &&\ntr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '**A factory landing.**' &&\ntr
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
      "base": "2dfe62a80f3a61c7df5c7b6841ff0a79481f8abe",
      "problems": [],
      "warnings": []
    }

### Call 6

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 7

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    488 files already formatted

### Call 8

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 555
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/555-factory-lands-through-prs/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

