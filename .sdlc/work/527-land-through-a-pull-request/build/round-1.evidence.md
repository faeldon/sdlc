# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bac9e863-4928-4763-83b8-0ff2107c6d07
Task: build

### Call 1

Command:
    cd .sdlc/work/527-land-through-a-pull-request && ls -la . && cat intent.md spec.md; cat plan.md; cat decisions.md entries.md notes.md 2>/dev/null; git log --oneline -5; git status --short
Exit: 0
Output:
    ## Problem

    `/sdlc:close` lands a change one way only: it fast-forwards the local base branch to the change's
    commit, makes the `Close NNN-slug` commit on it, and pushes the base branch when `git.push` names
    close (`cmd_close()` and `_push()` in `scripts/closing.py`). A team that reviews through pull
    requests can't use that. Its base branch is protected, so the push is refused, and it wants a
    teammate's approval and its own CI on a PR before anything reaches the base branch. Today such a
    team has to land by hand outside the plugin: it pushes the branch, opens a PR, merges it on GitHub,
    and then has no `Close` commit on the base branch's first-parent line. `closed_changes()`, release,
    retro and metrics all read that line, so the change is lost to all of them.

    The register entry (2026-12-21-6, first filed as 2026-10-24-6) asked for "an opt-in way of landing,
    not a default". The design discussion of 2026-12-22 settled its shape, and the notes beside this
    intent hold the reasoning. The person asked for this first phase to ship alone, "carefully so we
    don't introduce a lot of rework", and to be built supervised, never by autopilot.

    ## Outcome

    ...
    </persisted-output>

### Call 2

Command:
    wc -l scripts/*.py scripts/trackers/*.py plugins/factory/scripts/*.py skills/*/SKILL.md docs/*.md tests/*.py | tail -150; cat scripts/closing.py | head -150
Exit: 0
Output:
    (eval):1: no matches found: scripts/*.py
    cat: scripts/closing.py: No such file or directory

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request && sed -n 40,400p .sdlc/work/527-land-through-a-pull-request/intent.md
Exit: 0
Output:
    ## Open questions

    - ~~Which step reads the PR's state for status and the board without a network call: a record in
      the git common dir that close writes, as the deploy record is?~~ Resolved: yes, a record in the
      git common dir, `sdlc-proposals.json`, written by close and read by status and the board (spec
      R26, Design *The record*).
    - ~~What does close do with a merged PR whose shape is wrong (a squash or merge commit slipped
      through)? Does it refuse with a way on, or record it as unmeasured?~~ Resolved: it refuses to
      call it landed and says release, retro and metrics won't count it; `close NNN --unrecorded`
      finishes the tidying (spec R20).
    - ~~How does `proposal()` report a PR whose auto-merge GitHub refused (a repo setting, or a check
      that can never pass), and what does close then tell the person?~~ Resolved: `auto_merge: false`
      with GitHub's reason; close reports it and says to use *Rebase and merge* on GitHub, and only
      reports the checks' state (spec R5, R15).
    - ~~Do the PR lifecycle's states (none, proposed, stale, merged, closed) and guards fit 523's tables
      as they land, or does this change add a table of its own?~~ Resolved: one more table in 523's
      shape, `PROPOSAL_LIFECYCLE`, and one new row in the stage table (spec R27).
    - ~~How is the real trial on a scratch GitHub repo written into Verification, as a check only a
      person runs?~~ Resolved: as eight steps in Verification, marked as the person's.

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request && cat .sdlc/work/527-land-through-a-pull-request/plan.md; ls -R .sdlc/work/527-land-through-a-pull-request/runs .sdlc/reports 2>/dev/null | head -40; cat .sdlc/reports/notes.md; git log --oneline -5; git status --short; wc -l scripts/*.py scripts/trackers/*.py plugins/factory/scripts/*.py skills/*/*.md docs/*.md
Exit: 0
Output:
          73 skills/ship/conflict.md
          27 skills/ship/docs.md
          59 skills/ship/factory.md
          31 skills/ship/fresh.md
          13 skills/ship/recover.md
          21 skills/ship/security.md
         488 skills/ship/SKILL.md
          34 skills/ship/ui.md
          36 skills/ship/undone.md
         186 skills/spec/SKILL.md
         218 skills/status/SKILL.md
         237 skills/triage/SKILL.md
          99 skills/uninstall/SKILL.md
          91 skills/update/SKILL.md
         453 docs/CONTRIBUTING.md
         243 docs/FEATURES.md
         101 docs/PROCESS.md
        2886 docs/REFERENCE.md
         492 docs/RETRO-SCORECARD.md
       70332 total

### Call 5

Command:
    sed -n 1,520p scripts/closing.py
Exit: 0
Output:
        machine's `pool` and `memory` (359 R13), from its branch (`run_records.idle_waits()`), and
        `asked`, each dialog naming the change, as `_ready_split()` reads it."""
        waits = sdlc.run_records.idle_waits(*_branch_files(main, branch, folder), ready)
        timed = {"decide": waits["decide"], "asked": _asked(events), "pool": waits["pool"],
                 "memory": waits["memory"]}  # fmt: skip
        return sdlc.metrics.idle_split(first, ready, intervals, timed, waits["gate"], waits["slot"])


    def _lead_line(
        main: Path,
        branch: str,
        folder: str,
        text: str,
        factory: bool,
        events: list[dict],
        errors: list[str] | None = None,
        trunk: str | None = None,
    ) -> tuple[str | None, str | None]:
        """The `Sdlc-Lead` line for a landing change, or None and the word `Sdlc-Coverage` gains
        instead (`lead=none`, `lead=bad-opened`, `lead=failed`), or the line and `idle_split=failed`

### Call 6

Command:
    sed -n 520,1000p scripts/closing.py
Exit: 0
Output:
                sdlc._git(main, "checkout", "-q", "--", folder)
                if wrote and work is None:
                    register.unlink(missing_ok=True)
                elif wrote:
                    register.write_text(work, encoding="utf-8", newline="\n")
                why = err.decode("utf-8", "replace") if isinstance(err, bytes) else err
                return f"git {step} failed: {why.strip()}"

            steps: list[list[str]] = []
            if staged:
                made = git("hash-object", "-w", "--stdin", "--path", reg,
                           data=plan["text"].encode("utf-8"))  # fmt: skip
                blob = made.stdout.decode("utf-8").strip()
                if made.returncode or not blob:
                    return undo("hash-object", made.stderr or made.stdout)
                steps.append(["update-index", "--add", "--cacheinfo", f"100644,{blob},{reg}"])
            steps += [
                ["rm", "-r", "-q", folder],
                [
                    "commit", "-q", "-m", f"Close {branch}",

### Call 7

Command:
    sed -n 1000,1500p scripts/closing.py
Exit: 0
Output:
            sdlc._git(main, "update-ref", start, tip)
        # The cleanup's config is the base branch's before the merge: the start ref's once there is
        # one, main's own while nothing has landed, and none to go by after. A drop lands nothing.
        if kind == "dropped" or (
            not landed and not sdlc._git(main, "rev-parse", "--verify", "-q", start)
        ):
            at = cfg
        else:
            at = sdlc._config_at(main, start)
        if wipe := _cleanup_plan(at, cfg, branch.split("-")[0]):
            report["cleanup"] = c.wipe = wipe
        # The deploy's config is the same `at`: a change never turns on its own (448 R3).
        if kind == "shipped" and (deploy := _deploy_plan(at, cfg, branch.split("-")[0])):
            report["deploy"] = c.deploy = deploy
        # What the fast-forward deletes from the main checkout, for the question to name: a file the
        # change stopped tracking goes from disk there too, whatever the ignore rules now say.
        if kind == "shipped" and not landed:
            report["deletes"] = _ff_deletions(main, tree, trunk, branch)
        # A check writes no start ref, so it previews from where the close would write it.
        preview = tip if c.check_only and not landed else None

### Call 8

Command:
    sed -n 1500,1980p scripts/closing.py
Exit: 0
Output:
        )  # fmt: skip
        if made.returncode == 0:
            return None
        return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"


    def _push_plan(home: Path, cfg: dict, point: str) -> dict:
        """Whether `point` (close or release) pushes, and what: `on`, the remote and branch, and the
        commits and issues `_unpushed()` reads, or `off_because` when `git.push` doesn't name it or
        there's no remote. A missing tracking ref leaves `unpushed` None: the push still goes."""
        remote = cfg["release"]["remote"]
        plan: dict = {"on": False, "remote": remote, "branch": cfg["git"]["base"]}
        if point not in cfg["git"]["push"]:
            plan["off_because"] = f"git.push doesn't name {point}"
        elif sdlc._git(home, "remote", "get-url", remote) is None:
            plan["off_because"] = f"no remote {remote!r}: set release.remote"
        else:
            plan["on"] = True
            plan["unpushed"] = sdlc._unpushed(home, cfg)
        return plan

### Call 9

Command:
    ls tests | head -150; ls tests/lifecycles.py; grep -n "LIFECYCLE" -r scripts/*.py plugins/factory/scripts/*.py | head -40
Exit: 0
Output:
    test_short_questions.py
    test_skills.py
    test_spawn_git.py
    test_stalled.py
    test_status.py
    test_suite_shape.py
    test_supervisor.py
    test_surface.py
    test_train.py
    test_unrun.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py
    ls: tests/lifecycles.py: No such file or directory
    scripts/run_records.py:1322:PATCH_LIFECYCLE = {
    plugins/factory/scripts/landing.py:1513:    one never passes itself: a newest patch round in a state `run_records.PATCH_LIFECYCLE` doesn't
    plugins/factory/scripts/landing.py:1534:    if state and state["state"] not in factory.run_records.PATCH_LIFECYCLE["lands"]:

### Call 10

Command:
    M=<path-to-clone>; git worktree list; git branch -a | grep -n 52; git log --oneline main -8; echo; git log main --oneline --grep=523 | head; ls $M/.claude/worktrees/523*/ 2>/dev/null | head; for d in $M/.claude/worktrees/523*; do git -C $d status --short | head -20; git -C $d log --oneline -3; ls $d/.sdlc/work/<523>*; sed -n 1,16p $d/.sdlc/work/<523>*/intent.md; done; grep -n "523\|PROCESS" -r docs/PROCESS.md .sdlc/work/inbox.md | head -20
Exit: 0
Output:
    runs
    spec.md
    ---
    id: 523
    slug: lifecycle-tables
    tier: 2
    impact:
    stage: build
    created: 2026-12-22
    opened: 2026-12-21T23:09Z
    updated: 2026-12-22
    idea: 2026-12-22-7
    depends_on: [519]
    serves: [O6]
    origin: self
    ---

    # 523 — The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests
    .sdlc/work/inbox.md:17:Each lifecycle in the plugin has a reader that works its state out of the change's records (`patch_state()` for a patch round, the deploy record's `deploying`, `stopped` and `waiting`, the train's reading, `STAGES` fo
    .sdlc/work/inbox.md:46:pre-existing: scripts/board.html:1940: `paintDeploy()` writes to `$("d-needs")`, but the markup's id is `d-yours` (line 523), so clicking a deploy card throws. This is the same bug as the builder's D2 and the unticked

### Call 11

Command:
    grep -n "523" .sdlc/work/527-land-through-a-pull-request/spec.md .sdlc/work/527-land-through-a-pull-request/runs/spec-*.md; cat .sdlc/work/527-land-through-a-pull-request/runs/spec-questions.md | head -150; cat docs/PROCESS.md
Exit: 0
Output:
    flowchart TD
      history["history since the last Retrospective commit: Close and Drop commits, releases, trailers"] --> retro
      retro["/sdlc:retro<br/>calls: config, retro, next-entry, retro-commit<br/>five passes: cost, architecture, process, product, direction"]
      retro --> insights["retro --insights<br/>one sdlc:insight agent per synthesis question, all at once"]
      insights --> wretro["WAIT: /sdlc:retro"]
      wretro --> written["writes: the direction doc, the product doc's outcomes, seeds, the insights draft and the experience draft, the report with its Insights and Experience; one Retrospective commit, never the drafts"]
      health["/sdlc:health<br/>calls: config, vet<br/>tiers each finding"] --> idea
      idea["/sdlc:idea<br/>calls: config, status, next-entry, inbox-commit"] --> widea["WAIT: /sdlc:idea"]
      bug["/sdlc:bug<br/>calls: config, bugs, next-entry, inbox-commit"] --> wbug["WAIT: /sdlc:bug"]
      triage["/sdlc:triage<br/>calls: config, intake, bugs, next-entry, inbox-commit, mark-triaged, needs-info, sync"] --> wtriage["WAIT: /sdlc:triage"]
      feval["/sdlc-factory:eval<br/>calls: config, escapes, score, report-dir<br/>replays reviewers on escaped bugs"] --> wfeval["WAIT: /sdlc-factory:eval"]
      freview["/sdlc-factory:review<br/>calls: config, slice, report-dir<br/>reviews code no change touched"] --> wfreview["WAIT: /sdlc-factory:review"]
      written --> seeds["inbox.md: seeds"]
      widea --> seeds
      wbug --> seeds
      wtriage --> seeds
      wfreview --> seeds
      wfeval --> report["writes: a report under .sdlc/reports/"]
      seeds --> next["the next /sdlc:intent, or /sdlc-factory:build with the factory on"]
    ```

### Call 12

Command:
    D=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; cat $D/tests/lifecycles.py; git -C $D diff scripts/run_records.py scripts/closing.py scripts/sdlc.py docs/PROCESS.md
Exit: 0
Output:
    BY_HAND = "by hand"
    # A table's keys that are no guard.
    SHAPE = ("states", "transitions", "stays")


    def tables(records) -> dict[str, dict]:
        """Every lifecycle table module `records` declares, by name, found by its suffix."""
        return {name: value for name, value in vars(records).items() if name.endswith("_LIFECYCLE")}


    def states(table: dict) -> tuple[str | None, ...]:
        """Every state a fixture is built in: no record, then each the table declares."""
        return (None, *table["states"])


    def commands(table: dict) -> list[str]:
        """The commands the table's transitions name, `by hand` aside, in the table's order."""
        named = (by for _, _, by in table["transitions"] if by != BY_HAND)
    ...
    </persisted-output>

### Call 13

Command:
    D=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; cat $D/tests/test_deploy_lifecycle.py; sed -n 1,140p $D/tests/test_lifecycles.py; ls $D/.sdlc/work/<523>*/{build,reviews,runs}; git -C $D diff --stat
Exit: 0
Output:
    spec-questions.md
    spec-writer.sessions
    step.md
     AGENTS.md                              |  16 +++-
     README.md                              |   3 +-
     docs/CONTRIBUTING.md                   |  49 ++++++++---
     docs/PROCESS.md                        | 134 +++++++++++++++++++++++++++++-
     plugins/factory/README.md              |  13 +--
     plugins/factory/scripts/factory.py     |  83 ++++++++++++++-----
     plugins/factory/scripts/landing.py     |   9 ++-
     plugins/factory/scripts/parking.py     |   3 +-
     plugins/factory/scripts/patch_round.py |   8 +-
     plugins/factory/scripts/train.py       |  10 +--
     scripts/closing.py                     |  21 ++---
     scripts/run_records.py                 | 143 +++++++++++++++++++++++++++++++++
     scripts/sdlc.py                        |  68 +++++++++-------
     tests/test_factory_agent.py            |   4 +-
     tests/test_factory_seed.py             |   3 +-
     tests/test_patch_lifecycle.py          | 114 +++++++++-----------------
     16 files changed, 513 insertions(+), 168 deletions(-)

### Call 14

Command:
    cat scripts/trackers/github.py
Exit: 0
Output:
    import subprocess
    from pathlib import Path

    ARCHIVE_LABEL = "sdlc"
    DESCRIPTION = "A change tracked by the sdlc plugin"
    # Archived on the local base branch, open until its Close commit reaches the default branch. Never
    # one of the labels `_reconcile()` manages, so nothing removes it.
    LANDED = "landed"
    # An issue triage has recorded, as an inbox entry, on a change's `closes:` line, or as a verdict
    # that closed it; and one waiting on its author for more detail. Neither is ever managed by sync.
    TRIAGED = "triaged"
    NEEDS_INFO = "needs-info"
    NEEDS_INFO_MARKER = "<!-- sdlc:needs-info -->"
    # One colour per group, so a list of issues reads by group at a glance.
    COLOURS = {
        ARCHIVE_LABEL: "C5DEF5", "tier": "5319E7", "stage": "FBCA04", "impact": "D93F0B",
        LANDED: "0E8A16", TRIAGED: "BFD4F2", NEEDS_INFO: "D876E3",
    }  # fmt: skip
    ...
    </persisted-output>

### Call 15

Command:
    cat scripts/trackers/command.py; grep -n "gh\b" tests/conftest.py | head -80; wc -l tests/conftest.py tests/test_push.py tests/test_deploy.py tests/test_cleanup.py tests/test_archive.py
Exit: 0
Output:
    21:# call through as given. It replaces `Popen.__init__` on the class, so it reaches every subclass and
    57:    `git` on the call's `PATH` and `close_fds=False`; any other call goes through as given."""
    297:# GitHub, as a fake `gh` on PATH that keeps its issues in a JSON file, so the tests that
    333:    # A comment as gh gives it: who wrote it and when, the clock one tick per comment.
    340:    # The fields in gh's shapes: objects and connections, not what the state keeps.
    365:    # The workflow runs the state holds, as `gh run list --json` gives them; the tracker keeps
    394:              "To request it, run:  gh auth refresh -s read:project", file=sys.stderr)
    460:        # As gh gives it: a GraphQL connection, not a list.
    463:    # And the fields in gh's shapes: objects, not the names the state keeps.
    477:def gh(tmp_path: Path, monkeypatch):
    478:    """The fake gh on PATH; returns a reader for its state."""
    481:    (bin_dir / "gh").write_text(FAKE_GH, encoding="utf-8", newline="\n")
    482:    (bin_dir / "gh").chmod(0o755)
    483:    state = tmp_path / "gh.json"
         559 tests/conftest.py
         372 tests/test_push.py
         947 tests/test_deploy.py
         222 tests/test_cleanup.py
        3529 tests/test_archive.py
        5629 total

### Call 16

Command:
    sed -n 45,330p scripts/trackers/github.py
Exit: 0
Output:
            if out.returncode != 0:
                return None, out.stderr.strip() or "gh issue list failed"
            try:
                return json.loads(out.stdout or "[]"), None
            except json.JSONDecodeError:
                return None, "gh issue list didn't parse"

        @staticmethod
        def _names(issue: dict) -> set[str]:
            return {lb.get("name") or "" for lb in issue.get("labels") or []}

        @staticmethod
        def _replied(issue: dict) -> bool:
            """Whether the issue's author has commented since the newest comment asking for detail.
            With no such comment, the label was set by hand, and the issue is read as answered."""
            author = (issue.get("author") or {}).get("login")
            comments = issue.get("comments") or []
            asked = [k for k, c in enumerate(comments) if NEEDS_INFO_MARKER in (c.get("body") or "")]
            if not asked:
                return True

### Call 17

Command:
    sed -n 330,902p scripts/trackers/github.py
Exit: 0
Output:
                    seen = self._view(str(n), "number,state")
                    if seen is None:
                        err = f"gh issue view failed on #{n}"
                    elif seen.get("state") == "CLOSED":
                        err = None
                    else:
                        made = self._gh(
                            "issue", "close", str(n), "--reason", "completed",
                            "--comment", texts.get("fixed", ""),
                        )  # fmt: skip
                        err = (
                            made.stderr.strip() or "gh issue close failed" if made.returncode else None
                        )
                if err:
                    self.closes_errors.append(f"#{n}: {err}")
            self.closes = "\n".join(lines) or None


    def make(home: Path, cfg: dict) -> Tracker:
        return Tracker(home, cfg)

### Call 18

Command:
    sed -n 1,20p tests/conftest.py; sed -n 90,559p tests/conftest.py
Exit: 0
Output:
        print(json.dumps({"type": "result", "is_error": code != 0, "result": reply, **figures}))
    sys.exit(code)
    """


    @pytest.fixture
    def claude(tmp_path: Path, monkeypatch):
        """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir()
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        log = tmp_path / "claude.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
        monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
        return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 19

Command:
    cat tests/test_push.py; sed -n 1,150p tests/test_deploy.py
Exit: 0
Output:
        assert checked["deploy"] == {"command": f'sh "{tmp_path}/deploy.sh" 001'}
        assert "deploy (--check)" in checked["skipped"] and _log(tmp_path) == []
        code, out = _close(root, capsys, monkeypatch)
        assert code == 0, out
        assert out["deploy"] == {"state": "done"}
        assert out["done"][-3:] == ["push", "deploy", "cleanup"]
        [ran, cleaned] = _log(tmp_path)
        word, number, where = ran.split(" ", 2)
        assert (word, number) == ("deploy", "001") and cleaned == "cleanup"
        assert Path(where).resolve() == root.resolve()
        seen = json.loads((tmp_path / "seen-001").read_text(encoding="utf-8"))
        assert seen[branch]["state"] == "deploying"
        assert _record(root) == {}


    def test_a_change_cannot_turn_on_its_own_deploy(tmp_path, capsys, monkeypatch) -> None:
        """R3: the key the change itself brings counts from the next close, never its own."""
        root = _repo(tmp_path, "")
        _shipped(root, "first", config=_script(tmp_path, ""))
        code, out = _close(root, capsys, monkeypatch)

### Call 20

Command:
    D=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; sed -n 45,400p $D/tests/lifecycles.py
Exit: 0
Output:
        lines += [f"{a} --> {b}: {', '.join(by)}" for (a, b), by in arrows.items()]
        return "stateDiagram-v2\n" + "".join(f"    {line}\n" for line in lines)


    # ---------------------------------------------------------------- a repo built once


    def copy_repo(made: Path, where: Path) -> Path:
        """A copy at `where` of the repo at `made`, its linked worktrees inside it, each worktree's two
        pointers (its `.git` file, and its `gitdir` in the git dir) set to the copy: a lifecycle's repo
        is built once for its file, and each case takes a copy."""
        shutil.copytree(made, where, symlinks=True)
        links = [*(where / ".git" / "worktrees").glob("*/gitdir")]
        links += (where / ".claude" / "worktrees").glob("*/.git")
        for link in links:
            text = link.read_text(encoding="utf-8")
            for old in {str(made), str(made.resolve())}:
                text = text.replace(old + "/", f"{where.resolve()}/")
            link.write_text(text, encoding="utf-8", newline="\n")
        return where

### Call 21

Command:
    D=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; git -C $D diff scripts/run_records.py scripts/closing.py docs/PROCESS.md
Exit: 0
Output:
    +    "lands": ("test", "shipped"),
    +    "closes": ("shipped", "dropped"),
    +}  # fmt: skip
    +
    +
    +def starts_from(table: dict, command: str) -> tuple[str | None, ...]:
    +    """The states `command` may run in by lifecycle `table`, in its order: each it moves from, and
    +    each its `stays` says it leaves as it is."""
    +    moves = {source for source, _, by in table["transitions"] if by == command}
    +    stays = {state for state, by in table.get("stays", ()) if by == command}
    +    return tuple(s for s in (None, *table["states"]) if s in moves | stays)
    +
    +
    +def moves_to(table: dict, source: str | None, command: str) -> tuple[str | None, ...]:
    +    """The states `command` may move `source` to by lifecycle `table`, in its order."""
    +    to = {to for at, to, by in table["transitions"] if (at, by) == (source, command)}
    +    return tuple(s for s in (None, *table["states"]) if s in to)


     def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:

### Call 22

Command:
    D=<path-to-clone>/.claude/worktrees/523-lifecycle-tables; git -C $D diff scripts/sdlc.py; sed -n 140,400p $D/tests/test_lifecycles.py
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

### Call 23

Command:
    grep -nE "^(def|class|[A-Z_]+ ?=|[A-Z_]+: )" scripts/sdlc.py | awk -F: '{print $1": "$2}' | cut -c1-110
Exit: 0
Output:
    13842: def changed_paths(root
    13863: def cmd_context(root
    13892: def cli_context(root
    13896: def _context_report(root
    13942: def _print_units(rel
    13968: def _not_due(due
    13978: STATUS_WIDTH = 100
    13981: def _cut(text
    13989: STATUS_STATES = (
    13993: STATUS_TILDE = "    ~ = scaffolded from the template, not written yet"
    13996: def _by_state(a
    14013: def _change_lines(rec
    14072: def culprit_line(reading
    14086: def _close_line(rec
    14100: def print_status(a
    14350: def _alive(a
    14357: def _stalled_changes(root
    14386: def cli_status(root
    14554: def cli_vet(root
    14564: def main() -> int

### Call 24

Command:
    grep -n "closed_changes\|_close_times\|%cI\|%ct\|%cs\|_change_base\|BASE_KEY\|deploy_record\|deploys_of\|deploy_line" scripts/*.py plugins/factory/scripts/*.py | grep -v "^scripts/sdlc.py:.*def "
Exit: 0
Output:
    scripts/sdlc.py:4955:            entry = deploy_record(home).get(name)
    scripts/sdlc.py:4966:        shown["said"] = deploy_line(name, entry, train, running)
    scripts/sdlc.py:4978:        found = [k for k in deploy_record(main) if names_change(k, ident)]
    scripts/sdlc.py:4988:        entry = deploy_record(main)[found[0]]
    scripts/sdlc.py:4989:        if err := _write_deploy_record(main, found[0], None):
    scripts/sdlc.py:6954:    out = _git(checkout, "log", "-1", "--format=%ct", span)
    scripts/sdlc.py:7015:    branch: close would put it on the base's first-parent line, which `closed_changes()` walks.
    scripts/sdlc.py:8614:BASE_KEY = "Sdlc-Base"
    scripts/sdlc.py:8811:    fmt = "--format=%h%x00%p%x00%cs%x00%cI%x00%s"
    scripts/sdlc.py:8846:    fmt = "--format=%h%x00%P%x00%cs%x00%cI%x00%s"
    scripts/sdlc.py:8891:    from where it started (`_change_base()`) to its own commit, or, with no start, its own commit
    scripts/sdlc.py:8893:    base = _change_base(home, rec["name"], rec["sha"], rec.get("close_sha"))
    scripts/sdlc.py:8908:    changes = closed_changes(home, since, trunk, read)
    scripts/sdlc.py:9696:    out = _git(home, "log", "--format=%h%x02%s%x02%ct%x02%b%x03", f"{ref}..{trunk}") or ""
    scripts/sdlc.py:10452:        history = closed_changes(home, None, trunk)
    scripts/sdlc.py:10670:            walked.append(closed_changes(home, None, cfg["git"]["base"]))
    scripts/sdlc.py:14411:                          "deploys": deploys_of(home)}))  # fmt: skip
    scripts/sdlc.py:14414:    a["deploys"] = deploys_of(home)
    plugins/factory/scripts/factory.py:13359:        log = _git(root, "log", "--format=%x00%ct", "--name-only", "HEAD") or ""
    plugins/factory/scripts/train.py:1716:    `deploy_line()` says it (488 R13, R14): `stopped (exit <n>)`, or with no exit its `why`

### Call 25

Command:
    sed -n 82,152p scripts/sdlc.py; sed -n 246,470p scripts/sdlc.py; sed -n 600,985p scripts/sdlc.py
Exit: 0
Output:
        return register


    def _parser(description: str, required: bool) -> argparse.ArgumentParser:
        """The script's parser, one subparser a registered command, in `HELP_ORDER` then the rest: the
        one place a parser is built."""
        ap = argparse.ArgumentParser(description=description)
        sub = ap.add_subparsers(dest="cmd", required=required)
        for name in [*HELP_ORDER, *(n for n in COMMANDS if n not in HELP_ORDER)]:
            entry = COMMANDS[name]
            p = sub.add_parser(name, help=entry.about)
            for spec in entry.specs:
                if spec[0] == "group":
                    group = p.add_mutually_exclusive_group(required=spec[1])
                    for _, names, kwargs in spec[2]:
                        group.add_argument(*names, **kwargs)
                else:
    ...
    </persisted-output>

### Call 26

Command:
    sed -n 4818,5005p scripts/sdlc.py; sed -n 6544,6935p scripts/sdlc.py
Exit: 0
Output:
                      f"--grep=^{CLOSE_PREFIX}{branch}$")  # fmt: skip
        if closed is None or closed:
            return False
        tip = f"refs/heads/{branch}"
        out = _git(
            home, "show", "-s", "--format=%B%x00", tip, f"{tip}:{work_rel(home)}/{branch}/intent.md"
        )
        if out is None:
            return False
        body, _, intent = out.partition("\0")
        return run_records.landed_tip(body, intent)


    def behind_trunk(main: Path, branch: str, trunk: str | None) -> int | None:
        """How many of the base branch's commits `branch` lacks; None when either isn't a local
        branch. 0 is close's precondition, the base an ancestor of the branch, so a fast-forward is
        possible. Status shows anything else, and ship stops on it, before the gate and the review run
        on a base that close would refuse."""
        if not trunk:
            return None

### Call 27

Command:
    sed -n 7100,7470p scripts/sdlc.py
Exit: 0
Output:
                "--continue", dest="cont", action="store_true",
                help="go on once the conflicted files hold no markers",
            ),
            arg("--abort", action="store_true", help="put the worktree back where resolve found it"),
        ),
        arg("--shipping", action="store_true", help=SHIPPING_HELP),
    )  # fmt: skip
    def cli_resolve(root: Path, home: Path, args) -> int:
        mode = "continue" if args.cont else "abort" if args.abort else "start"
        if args.shipping:
            _mark_shipping(root, args.id, "rebase")
        return cmd_resolve(root, args.id, mode)


    # What a stop needs from the person, by its way, in their words, not the factory's: an imperative
    # like every other need, with no comma, since `status` joins a change's needs with one.
    FACTORY_STOP_NEEDS = {
        "ship": "review an agent's commit",
        "mend": "rerun to ask an agent again",
        "rerun": "fix its cause and rerun",

### Call 28

Command:
    sed -n 7786,8285p scripts/sdlc.py
Exit: 0
Output:
            spec = importlib.util.spec_from_file_location(
                f"sdlc_tracker_{name}", TRACKER_DIR / f"{name}.py"
            )
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            _TRACKERS[name] = mod
        return mod


    def archive_unavailable(home: Path, cfg: dict) -> str | None:
        """Why close can't archive here, or None when it can. Reads no network."""
        target = cfg["archive"]["target"]
        if target == "none":
            return "archive.target is none"
        if target not in ARCHIVE_TARGETS:
            return f"archive.target {target!r} isn't one of {'|'.join(ARCHIVE_TARGETS)}"
        return tracker(home, cfg).unavailable()


    def _history_highest(home: Path) -> int:

### Call 29

Command:
    sed -n 8285,8545p scripts/sdlc.py; sed -n 8597,8660p scripts/sdlc.py; sed -n 8747,8935p scripts/sdlc.py; sed -n 9142,9190p scripts/sdlc.py; sed -n 9640,9945p scripts/sdlc.py; sed -n 9993,10160p scripts/sdlc.py
Exit: 0
Output:
        inside = fenced = False
        for line in text.splitlines():
            if FENCE_RE.match(line):
                fenced = not fenced
            if not fenced and line.startswith("## "):
                if inside:
                    break
                inside = line[3:].strip().lower() == heading.lower()
                continue
            if inside:
                out.append(line)
        return "\n".join(out).strip()


    BULLET_RE = re.compile(r"^- \*\*(.+?)\*\*")


    def doc_units(text: str) -> list[tuple[str, str]]:
    ...
    </persisted-output>

### Call 30

Command:
    sed -n 246,470p scripts/sdlc.py
Exit: 0
Output:
    # Every key that holds true or false.
    BOOL_KEYS = ("transcripts", "attribution", "close_cleanup_runs")
    # The steps `git.push` may name.
    PUSH_POINTS = ("close", "release")
    # A `[cases]` table naming one command of its two, which reads as none (313 R2).
    CASES_HALF = "cases.scope and cases.run go together: neither is read"
    # What one `[[release.unit]]` may hold, each key's kind: a list of paths, or a string. The strings
    # but `name` are the ones it takes from `[release]` when it leaves them out (`UNIT_INHERITS`).
    UNIT_KEYS = {
        "name": str, "paths": list, "version_files": list, "tag": str, "changelog": str,
        "after_bump": str, "prepare": str, "publish": str,
    }  # fmt: skip
    UNIT_INHERITS = ("tag", "changelog", "after_bump", "prepare", "publish")
    UNIT_NAME_RE = re.compile(r"^[A-Za-z0-9._-]+$")
    # The placeholders a unit's tag may hold, and the versions R3's overlap check renders each at.
    TAG_FIELDS = ("version", "name")
    TAG_SAMPLES = ("0.0.0", "10.20.30")


    def _unit_config(value: object) -> tuple[list[dict], list[str]]:

### Call 31

Command:
    sed -n 605,985p scripts/sdlc.py
Exit: 0
Output:
            "warnings": warnings,
        }
        print(json.dumps(out, indent=2, ensure_ascii=False))
        return 0 if parsed else 1


    @command("config", "the host's .sdlc/config.toml, resolved, as JSON; writes nothing")
    def cli_config(root: Path, home: Path, args) -> int:
        return cmd_config(root)


    def repo_root() -> Path:
        """The git repo containing the current directory.

        `git rev-parse` rather than walking up looking for a marker file: the host repo decides its own
        layout, and this plugin shouldn't assert that some file must exist at the root to be found.
        """
        try:
            out = subprocess.run(
                ["git", "rev-parse", "--show-toplevel"],

### Call 32

Command:
    sed -n 8336,8545p scripts/sdlc.py;  sed -n 8597,8620p scripts/sdlc.py; sed -n 8747,8935p scripts/sdlc.py; sed -n 9142,9190p scripts/sdlc.py
Exit: 0
Output:
        out = _git(home, "ls-files", "--others", "--exclude-standard", "-z") or ""
        return {p for p in out.split("\0") if p}


    def _put_back(home: Path, paths: list[str]) -> None:
        """Put these paths back as HEAD has them: unstaged, and their HEAD text checked out. A path
        HEAD lacks is left untracked, never deleted, and kept out of the checkout, whose whole
        pathspec git refuses over one path it can't match."""
        if not paths:
            return
        _git(home, "reset", "-q", "HEAD", "--", *paths)
        out = _git(home, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *paths) or ""
        if known := [p for p in out.split("\0") if p]:
            _git(home, "checkout", "-q", "--", *known)


    def _lean(records: list[dict], metrics: bool) -> list[dict]:
        """Each change as printed: without the `metrics` its `Close` commit's trailers hold, which no
        skill reads one change at a time, unless `metrics` asks for them. Only what is printed loses
        them: every aggregate is built from the full records first."""

### Call 33

Command:
    sed -n 9640,9945p scripts/sdlc.py; sed -n 9993,10160p scripts/sdlc.py
Exit: 0
Output:
        "draft rendered into the report",
    )
    def cli_retro_commit(root: Path, home: Path, args) -> int:
        return retro.cmd_retro_commit(root)


    @command(
        "board",
        "serve the dashboard of every open change on 127.0.0.1; writes nothing",
        arg("--port", type=int, default=5170),
    )
    def cli_board(root: Path, home: Path, args) -> int:
        return _load_board().cmd_board(root, args.port)


    def first_paragraph(body: str, heading: str) -> str:
        """The first paragraph under `## <heading>`, on one line; "" when there is none."""
        lines: list[str] = []
        inside = False
        for line in body.splitlines():

### Call 34

Command:
    sed -n 1300,1345p scripts/run_records.py; sed -n 13978,14420p scripts/sdlc.py
Exit: 0
Output:
            # them, which build's seed path and `/sdlc:intent <id>` read.
            # And the person's open instructions about the queue (434 R8).
            alive = _alive(a, ready_to_close(root) + held_by_rebase(home))
            lines, _ = instructions(home, cfg["git"]["base"], alive)
            # And each open change with its `stalled` (435 R11), `stalled_of()`'s, or null.
            print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"],
                                          "seeds": found["seeds"], "startable": found["startable"]},
                              "direction": direction_open(home, cfg),
                              "outcomes": outcomes, "instructions": lines,
                              "changes": _stalled_changes(root, home, a),
                              "deploys": deploys_of(home)}))  # fmt: skip
            return 0
        a["ready"] = ready_to_close(root) + held_by_rebase(home)
        a["deploys"] = deploys_of(home)
        # Unconfigured, status shows only a count, so the intents behind it aren't read.
        cfg = load_config(home)[0]
        a["trunk"] = cfg["git"]["base"]
        # A problem here, not in `analyze()`: every change refuses to start without a base branch,
        # but `vet --strict` refuses on any problem, and a repo whose `main` has no commit yet has
        # none to name.

### Call 35

Command:
    sed -n 14420,14588p scripts/sdlc.py; cat skills/close/SKILL.md
Exit: 0
Output:
    old skill text calling the new script can break a run partway; `agents`, the factory's, named, the
    same as skills; `settings`, the shared `.claude/settings.json`, read when a session starts, so
    `/reload-plugins` in each open session when its `enabledPlugins` moved, and a new session for
    any other setting that must take effect now, between stages as for skills; `hosts`, the files named, which reach a host only through `/sdlc:setup` there, and
    `status` there won't nudge until the version moves; `unknown`, its reason, and that the human
    reads the change's diff to see which of these apply. Say nothing about it when the report has
    none.

    Be explicit about what was pushed (or that nothing was), and that nothing was tagged.

    ## Out of scope

    - `git push` from this skill, tags, pull requests. Never: the script's own push step is the only
      one, and only when `git.push` names close.
    - `--force`, `git branch -D`, `ExitWorktree` with `remove`.
    - Running `commands.close_cleanup` from this skill's bash, or deleting anything other than the
      change's own folder, which only `sdlc.py close` removes, in a commit, once the change is on
      `main`. The cleanup is run by `sdlc.py close` behind the yes that named it, or by the human.
    - Starting a drop: writing its reason and committing it is `/sdlc:drop`, which has the `Edit`
      this skill doesn't.

### Call 36

Command:
    sed -n 1,260p scripts/board.py
Exit: 0
Output:
            return datetime(day.year, day.month, day.day, tzinfo=UTC).timestamp(), "created"


    def register(root: Path, home: Path, cfg: dict) -> dict:
        """The register as `status` ranks it (287): one `next_up()` call on the open changes `status`
        passes it, reshaped and never re-ranked. `count` is its `startable` (455 R2: the ready ideas
        and bugs and the open nits no open change or seed draft takes, never a waiting seed),
        `groups` its `all`, in order, each nit row given the `ready` group, so the drawer still lists
        every open entry, and `next` its first item, or None. A register that won't read is a
        `problem`, never a 500."""
        try:
            a = sdlc.analyze(root)
            found = sdlc.next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
        except Exception as e:
            return {"problem": f"the register couldn't be read: {e}"}
        # Every nit row is ready, as `status` counts nits under `READY_RULES` (450 R3): copied, so
        # `next_up()`'s own rows are never changed, and in its order.
        groups = [
            {**g, "items": [{**r, "group": "ready"} if r["kind"] == "nit" else {**r}
                            for r in g["items"]]}

### Call 37

Command:
    grep -n "sdlc:close\|def next_action\|def yours\|def _entry\|def _on_board\|def _issue_base\|close_at\|put_back" scripts/board.py scripts/board.html | head -60; grep -n "^def next_action" -A95 scripts/board.py; grep -n "^def _entry" -A175 scripts/board.py
Exit: 0
Output:
    620-        if landing.get("kind") == "land" and landing.get("stopped")
    621-        else None
    622-    )
    623-    # A hold (291) at `plan` or `design`: what it waits on is set once every card is read.
    624-    entry["held"] = (
    625-        read(sdlc.run_records.HELD.as_posix(),
    626-             lambda: sdlc.run_records.held(folder), None)
    627-        if rec["stage"] in ("plan", "design")
    628-        else None
    629-    )  # fmt: skip
    630-    # When the hold was made (455 R7), for how long it has waited.
    631-    entry["held_since"] = sdlc.run_records.held_since(folder) if entry["held"] else None
    632-    # A run upgraded to Tier 2 (401): at `plan`, its factory run drafts the spec, never a hand.
    633-    entry["upgraded"] = rec["stage"] == "plan" and sdlc.run_records.upgraded(folder)
    634-    # What an approving hold approves (303), so its next step names the approved run.
    635-    entry["held_approves"] = sdlc.run_records.held_approves(folder) if entry["held"] else None
    636-    entry["problems"] = problems
    637-    entry["spec_filled"] = "spec.md" in entry["artifacts"] and "spec.md" not in entry["unfilled"]
    638-    # A step its supervisor owes, with nothing running on it (435 R11), as `status` reads it.
    639-    if entry["mode"] == "factory":

### Call 38

Command:
    grep -n "close_at\|close_date\|elapsed\b\|\"elapsed\"" scripts/retro.py scripts/sdlc.py scripts/metrics.py plugins/factory/scripts/*.py scripts/indicators.py| head -120
Exit: 0
Output:
    scripts/retro.py:6204:    """Per way, how many changes carry their totals, and their median stops and elapsed."""
    scripts/retro.py:6212:               for k in ("stops", "elapsed")},
    scripts/retro.py:6342:    window = _pool([c for c in closed if after(c["close_at"])],
    scripts/retro.py:6406:        [k, g["changes"], g["median"]["stops"], _hm(g["median"]["elapsed"])]
    scripts/retro.py:6411:            ["Tier and way", "Changes", "Median stops", "Median elapsed"], rows))  # fmt: skip
    scripts/sdlc.py:8806:    `close_date`); `sha` is the change's own commit. The release loop reads it from the last tag,
    scripts/sdlc.py:8815:        close_sha, parent, close_date, close_at, subject = (line.split("\x00") + [""] * 4)[:5]
    scripts/sdlc.py:8832:                {**rec, "close_sha": close_sha, "close_date": close_date, "close_at": close_at}
    scripts/sdlc.py:9086:    dates = sorted(c["close_date"] for c in changes if c.get("close_date"))
    scripts/sdlc.py:10462:                             "change": closed["name"], "date": closed["close_date"]})  # fmt: skip
    scripts/sdlc.py:10477:                             "change": shipped["name"], "date": shipped["close_date"]})  # fmt: skip
    scripts/metrics.py:1237:        "elapsed": 0.0,
    scripts/metrics.py:1478:        stages[seg["stage"]]["elapsed"] += (seg["end"] - seg["start"]).total_seconds()
    scripts/metrics.py:1517:        "elapsed": sum(s["elapsed"] for s in stages.values()),
    scripts/metrics.py:1571:    """What history alone gives when the transcripts can't be read: elapsed time, the way of
    scripts/metrics.py:1575:        "elapsed": elapsed_seconds,
    scripts/metrics.py:1779:        "elapsed": _minutes(s["elapsed"]),
    scripts/metrics.py:1868:    clocks = ("elapsed", "agent", "response", "away", "blocked")
    scripts/metrics.py:1879:            "elapsed": _minutes(s["elapsed"]),
    scripts/indicators.py:718:    in days. `touched` is `[(change, close_date, paths)]` in close order; a path `skip` names, or

### Call 39

Command:
    sed -n 1,190p scripts/metrics.py; grep -n "def parse_trailers" -A75 scripts/metrics.py; grep -n "BASE_KEY\|Sdlc-Base\|Sdlc-ByHand\|by_hand" scripts/metrics.py | head -30
Exit: 0
Output:
    2326-            out["by_hand"] = [] if stages == "none" else stages.split(",")
    2327-        elif key == "review" and name:
    2328-            out.setdefault("reviews", {})[name] = fields
    2329-        elif key in ("fixes", "retired", "triaged") and name:
    2330-            out.setdefault(key, {})[name] = fields
    2331-        elif key == "machine":
    2332-            # The class is a hash, kept as written: `01234567` read as an int is another class.
    2333-            raw = [w.partition("=")[2] for w in words if w.startswith("class=")]
    2334-            out[key] = {**fields, **({"class": raw[-1]} if raw else {})}
    2335-        else:
    2336-            out[key] = fields
    2337-    return out if found else None
    58:`by_hand(events)` names, in `STAGES` order, each stage a step ran under no skill that runs it
    59:(`BY_HAND_OPENERS`), written as `Sdlc-ByHand: stages=<s>,<s>` (`stages=none` with none) whenever
    60:the transcripts were read, and read back as `by_hand`, a list; a `Close` commit without it was
    325:# that stage run by hand (`by_hand()`). `/sdlc:drop` runs `close` to record a drop.
    1035:def by_hand(events: list[dict]) -> list[str]:
    1924:    if "by_hand" in summary and not str(summary.get("coverage", "")).startswith("none"):
    1925:        lines.append(f"Sdlc-ByHand: stages={','.join(summary['by_hand']) or 'none'}")
    2326:            out["by_hand"] = [] if stages == "none" else stages.split(",")

### Call 40

Command:
    grep -n "CLOSE_KEYS\|\"--preview\"\|land_blocks\|closing_config\|\"git\"\]\|\"push\"\]" plugins/factory/scripts/*.py | head -60; grep -n "^def " plugins/factory/scripts/landing.py plugins/factory/scripts/train.py plugins/factory/scripts/autopilot.py | cut -c1-150
Exit: 0
Output:
    plugins/factory/scripts/landing.py:840:    """What the batch's question calls `as shown`, each change's block of `land_blocks()` one blank
    plugins/factory/scripts/landing.py:842:    return "\n\n".join(land_blocks(batch))
    plugins/factory/scripts/landing.py:845:def land_blocks(batch: list[dict]) -> list[str]:
    plugins/factory/scripts/landing.py:925:# The single lines `land_blocks()` writes with no head above them, by label: each is an item of its
    plugins/factory/scripts/landing.py:935:    """One change's block of `land_blocks()` as `(head, item)` pairs, in order (510 R4): a `  - `
    plugins/factory/scripts/landing.py:1248:CLOSE_KEYS = (
    plugins/factory/scripts/landing.py:1315:    for section, key in CLOSE_KEYS:
    plugins/factory/scripts/landing.py:1981:    names, blocks = [c["change"] for c in batch], land_blocks(batch)
    plugins/factory/scripts/landing.py:127:def _amend_plain(why: str, ident: str) -> str:
    plugins/factory/scripts/landing.py:144:def _land_refused(root: Path, folder: Path, out: dict, why: str, plain: str | None = None) -> int:
    plugins/factory/scripts/landing.py:159:def forged_records(root: Path, folder: Path) -> list[str]:
    plugins/factory/scripts/landing.py:168:def _land_gate_state(root: Path, folder: Path, n: int, settled: bool = False) -> dict | None:
    plugins/factory/scripts/landing.py:196:def land_mended(folder: Path, n: int) -> set[str]:
    plugins/factory/scripts/landing.py:207:def land_reasked(folder: Path, n: int) -> set[str]:
    plugins/factory/scripts/landing.py:218:def cases_failures(record: dict | None) -> dict[str, list[str]]:
    plugins/factory/scripts/landing.py:232:def _case_record(root: Path, note: dict) -> dict | None:
    plugins/factory/scripts/landing.py:250:def _case_failures(root: Path, note: dict) -> list[dict]:
    plugins/factory/scripts/landing.py:257:def _case_inconclusive(root: Path, note: dict) -> bool:
    ...
    </persisted-output>

### Call 41

Command:
    cd plugins/factory/scripts; grep -n "^def cmd_land\b\|^def cmd_land_check\|^def cmd_train\|^def cmd_land\|^def begin\|^def preview\|^def cmd_autopilot\|^def _begin\|^def land_check\|def run_begin\|cmd_autopilot\|cmd_train\|cmd_land" landing.py train.py autopilot.py factory.py; sed -n 1235,1345p landing.py
Exit: 0
Output:
    def autopilot_holds(folder: Path) -> list[str]:
        """Why autopilot held change `folder`, each hold its record holds, oldest first."""
        try:
            text = (folder / "runs" / "autopilot.md").read_text(encoding="utf-8", errors="replace")
        except OSError:
            return []
        return AUTOPILOT_HELD_RE.findall(text)


    # The host's landing probe (365): the base branch's `[land] probe`, run by `land-check` for each
    # change from a fresh checkout of the base branch, read-only and offline by the host's contract,
    # as `sdlc.py` runs `[cases] scope` (325). Its answer is its last non-empty stdout line on exit 0.
    PROBE_TIMEOUT = 60
    PROBE_RE = re.compile(r"^SDLC-PROBE: (pass|refuse: (.*\S))\s*$")
    PROBE_LINES = "SDLC-PROBE: pass or SDLC-PROBE: refuse: <reason>"
    NO_PROBE_CHECKOUT = "the base branch's [land] probe names no {checkout}"
    # How long a timed-out probe's output is waited for once its process group is killed: a copy of
    # `sdlc.py`'s, pinned by a test with the functions below.
    CASE_KILL_GRACE = 2

### Call 42

Command:
    grep -n "def command\|COMMANDS\[" plugins/factory/scripts/factory.py | head; grep -n '^@command' -A3 plugins/factory/scripts/factory.py | grep -n '"land\|"train\|"autopilot' ; grep -n "^def cli_land\|^def cli_train\|^def cli_autopilot\|^def cli_land_check" -A45 plugins/factory/scripts/factory.py | head -260
Exit: 0
Output:
    13654-    """Run the parsed command, as `main()` does once it has the checkout (435): a step in
    13655-    `BUSY_STEPS` about a change holds its busy lock for its whole run (`_busy()`), so every real
    13656-    process does, the supervisor's, a train's and autopilot's children alike, and a test calling
    13657-    a `cmd_*` in-process takes none; and a command in `OWED_WRITERS`, or `verdicts --record`,
    13658-    writes the owed record as it ends, refused or failed included (`_record_owed()`), before the
    13659-    lock is let go, so no reading finds the lock free and the record older than the step."""
    13660-    ident = getattr(args, "id", None)
    13661-    about = isinstance(ident, str) and bool(ident) and not ENTRY_ID_RE.match(ident)
    13662-    owes = args.cmd in OWED_WRITERS or (args.cmd == "verdicts" and getattr(args, "record", False))
    13663-    with _busy(root, ident) if about and args.cmd in BUSY_STEPS else nullcontext():
    13664-        try:
    13665-            return COMMANDS[args.cmd].run(root, args)
    13666-        finally:
    13667-            if about and owes:
    13668-                by = [args.cmd, getattr(args, "task", None), getattr(args, "role", None)]
    13669-                _record_owed(root, ident, " ".join(w for w in by if w))
    13670-
    13671-
    13672-if __name__ == "__main__":
    13673-    sys.exit(main())

### Call 43

Command:
    cd <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request; F=plugins/factory/scripts; sed -n 1893,2010p $F/landing.py; sed -n 2714,2790p $F/landing.py; sed -n 3151,3200p $F/landing.py; sed -n 394,520p $F/train.py
Exit: 0
Output:
        for r in picked:
            tree = Path(r["worktree"])
            folder = tree / factory.work_rel(tree) / r["change"]
            before[r["change"]] = factory.land_round(folder)
            # What the person's yes covered of its acceptance checks (185 R1): the file's hash, and
            # each check as the parser that runs them reads it. Where preflight can't be read, this
            # records `checks: []` beside the hash, which is safe: every check then counts as changed.
            sha = factory.landing.checks_sha(folder)
            # And the findings its question listed (479 R7): only those does `land --by person` tick.
            saw = [f["id"] for f in factory.landing.open_findings(factory.read_ledger(folder))]
            approved[r["change"]] = {
                "checks_sha": sha,
                "checks": factory.landing._checks_now(folder, tree)[0] if sha else [],
                "findings": saw,
            }
        state = {
            "base": base, "by": by, "order": [r["change"] for r in picked],
            "changes": {
                r["change"]: {"worktree": r["worktree"], "pre": None, "on": None, "stacked": None,
                              "stacking": None, "landed": None, "ejected": None, "failed": None,

### Call 44

Command:
    F=plugins/factory/scripts; sed -n 2071,2288p $F/autopilot.py; grep -n "^def _base\b\|^def _config_text\|^def base_config\|^def _sdlc_config\|SDLC_CONFIG" $F/factory.py | head -30
Exit: 0
Output:
            (where / AUTOPILOT_CANCEL).write_text("cancel\n", encoding="utf-8", newline="\n")
            return factory.emit({"state": "cancelling", "after": "the steps in flight"})
        state = read_state(main)
        if mode == "summary":
            if state is None:
                return factory.emit({"refusals": ["no autopilot run to summarise"]}, 1)
            with autopilot_lock(main) as held:
                return factory.emit({"running": not held, **summary(main, state)})
        with autopilot_lock(main) as held:
            if not held:
                return factory.emit({"refusals": [UNDER_WAY]}, 1)
            if state is None:
                return factory.emit({"refusals": ["no autopilot run: --begin it first"]}, 1)
            return run_loop(main)
    1484:SDLC_CONFIG = Path(".sdlc") / "config.toml"
    1487:def _base(root: Path) -> str | None:
    1498:        data = tomllib.loads((main_checkout(root) / SDLC_CONFIG).read_text(encoding="utf-8"))
    1513:        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    1530:        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")
    1619:        data = tomllib.loads(_git(root, "show", f"{base}:{SDLC_CONFIG.as_posix()}") or "")

### Call 45

Command:
    sed -n 2368,2420p scripts/retro.py; sed -n 565,600p scripts/retro.py; sed -n 3875,4010p scripts/retro.py; grep -n "^def render_report\|^def _render\|^def report\b\|^def .*section" scripts/retro.py | head -60
Exit: 0
Output:
        "sdlc-factory:land": "supervised",
        "sdlc-factory:review": "outside",
    }

    # A command's registration, read from a script's text: `@command("name"` or `@command(` with the
    # name on the next line. `factory.py` is never imported; the copy is pinned to both registries.
    COMMAND_RE = re.compile(r'@command\(\s*"([a-z][a-z0-9-]*)"')
    # A plugin script's command in a skill's bash, `…/scripts/sdlc.py" ship 179`.
    SCRIPT_CALL_RE = re.compile(r"scripts/(sdlc\.py|factory\.py)['\"]?\s+([a-z][a-z0-9-]*)")
    # A plugin script's call as `Sdlc-Tool` names it (`metrics._prompt_name()`), through either shell
    # (330): `Bash:sdlc.py:vet` and `PowerShell:sdlc.py:vet` are the same command.
    TOOL_CALL_RE = re.compile(r"^(?:Bash|PowerShell):(sdlc\.py|factory\.py):([a-z][a-z0-9-]*)$")
    FACTORY_DIR = "plugins/factory"
    # The skills' cases' commands, like ship's branch for them (`OWN_REPO_BRANCHES`): a surface lists
    # them only in a repo with a suite, `sdlc.has_cases()`.
    OWN_REPO_COMMANDS = ("cases", "run-cases")
    OUTSIDE_WHY = "runs outside a change's sessions"
    NO_CALLER_WHY = "no skill runs it"
    UNRECORDED_WHY = "no change recorded it"
    3505:def render_report(

### Call 46

Command:
    grep -n "push" tests/test_skills.py | head -60; grep -n "def test_only_the_named_steps_push" -B5 -A75 tests/test_skills.py; cat skills/drop/SKILL.md; cat tests/test_modules.py
Exit: 0
Output:
    694:    planted = closing + '\ndef _other(home):\n    _git(home, "push", "origin", "x")\n'
    698:def test_only_the_named_steps_push() -> None:
    699:    """The production gate: no skill pushes, and the script pushes in one function, `_push()`,
    700:    called by publish behind its own approval, and by close and release only when `git.push`
    701:    names them, behind the question each already asks. Ship never pushes."""
    703:        rules = [r for r in _bash_rules(skill) if "push" in r]
    704:        pushes = [c for c in _block_commands(_skill_text(skill)) if "git push" in c]
    705:        assert not rules and not pushes, f"{_id(skill)} pushes: {rules or pushes}"
    708:    # The core's code, retro's and closing's halves included, so a push added there counts as
    712:    body = _function(_defining(sources, "_push"), "_push")
    713:    git_push = GIT_PUSH
    714:    assert len(git_push.findall(source)) == len(git_push.findall(body)) == 1, "a push outside"
    715:    call = next(line for line in body.splitlines() if git_push.search(line))
    727:    # Close pushes in its own `push` step (172), which only its run of the steps calls, once
    728:    # `_close_preview()` has read `git.push` through `_push_plan()`.
    729:    callers = callers_of("_push")
    730:    assert callers == {"cmd_publish", "_step_push", "cmd_release"}, callers
    731:    assert callers_of("_step_push") == {"_run_close_steps"}
    ...
    </persisted-output>

### Call 47

Command:
    sed -n 640,745p tests/test_skills.py; cat skills/drop/SKILL.md
Exit: 0
Output:
       ```

       - Exit 0: mirrored, recorded in the `Drop` commit, worktree removed, branch deleted.
       - Exit 3: recorded, but the worktree was kept because this process runs inside it. Finish with
         `/sdlc:close NNN` from a session in the main checkout.
       - Exit 1: a step refused. Report `done` and `skipped` exactly as printed. The drop is already
         committed on the branch, so a rerun is `/sdlc:close NNN`, which picks up where it stopped.

    ## Step 5 — Report and stop

    Report the stage it reached, what `done` lists, where it was mirrored (`archive.location`) or why
    it wasn't, and where the session is now. Be explicit that nothing was pushed and nothing was
    forced.

    ## Out of scope

    - A shipped change: `/sdlc:close`.
    - `git push`, `--force`, `git branch -D`, `ExitWorktree` with `remove`.
    - Committing or discarding work outside the change's folder. The human decides what to keep.
    - Writing anything in the intent but the `## Dropped` section.

### Call 48

Command:
    sed -n 1,330p tests/test_modules.py
Exit: 0
Output:
        # 475: a gate's park, removed at an attempt that isn't busy, never an agent's.
        "drop_gate_park",
        "cmd_ready", "ready",
    }  # fmt: skip

    # 338 R1: what a change waits on, the overlap measure, the hold's record and question, and its
    # release and command.
    HOLDING_NAMES = {
        "waits_on", "dep_states", "_change_trees", "change_texts",
        "named_paths", "named_symbols", "symbol_spans", "_md_spans", "_string_after", "_code_spans",
        "_hunks", "overlap_of", "_names_span", "_tracked",
        "held_record", "held_question", "wait_text", "_measure_text",
        "wait_lines", "held_lines",
        "release_state", "spend_hold", "hold_release", "_pause", "hold_wait", "cmd_hold",
        "set_depends", "_id_key",
    }  # fmt: skip

    # 338 R3: the hold's neighbours that stay in `factory.py`, each called from outside the seam.
    HOLD_STAYS = {
        "cli_hold", "depends_ids", "cmd_start", "_start_out", "run_digest", "build_preview",

### Call 49

Command:
    sed -n 1,110p tests/test_adoption.py; cat tests/intents.py; git --version; cat check.sh; sed -n 150,260p tests/test_archive.py
Exit: 0
Output:
        code, out = _close(root, capsys, "1")
        assert code == 0, out
        assert out["done"] == [
            "merge", "verify", "measure", "archive", "remove folder", "remove worktree", "delete branch"
        ]  # fmt: skip
        [issue] = gh()["issues"]
        # Archived but open: GitHub closes it when the Close commit reaches the default branch.
        assert issue["state"] == "OPEN" and {"name": "landed"} in issue["labels"]
        assert not [c for c in gh()["calls"] if c[:2] == ["issue", "close"]]
        assert "<!-- sdlc:001-thing -->" in issue["body"] and f"`{sha}`" in issue["body"]
        assert "<b>intent.md</b>" in issue["body"] and "<b>notes.md</b>" in issue["body"]
        assert "id: 001" not in issue["body"], "frontmatter is in the table, not pasted"
        assert out["archive"]["location"] == issue["url"]
        assert out["archive"]["closes"] == "Closes #1" and "closed_because" not in out["archive"]
        assert not _on_main(root, name)
        body = _git(root, "log", "-1", "--format=%b", "main")
        assert issue["url"] in body and "\nCloses #1\n" in body


    def test_the_closing_line_leaves_the_trailers_as_they_were(tmp_path, gh, capsys) -> None:

### Call 50

Command:
    sed -n 1174,1300p scripts/sdlc.py; sed -n 2859,2895p scripts/sdlc.py; sed -n 4633,4646p scripts/sdlc.py; sed -n 7004,7100p scripts/sdlc.py
Exit: 75
Output:
    527-land-through-a-pull-request: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 51

Command:
    sed -n 2099,2200p scripts/sdlc.py; sed -n 6232,6420p scripts/sdlc.py; grep -n "REACHED\b" -r scripts plugins tests docs skills | head -20
Exit: 75
Output:
    527-land-through-a-pull-request: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 52

Command:
    sed -n 330,620p tests/test_modules.py; sed -n 11775,11800p scripts/sdlc.py; sed -n 5641,5695p scripts/sdlc.py; grep -n "READ_ONLY = " -A8 scripts/sdlc.py; sed -n 136,146p scripts/sdlc.py
Exit: 75
Output:
    527-land-through-a-pull-request: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 53

Command:
    sed -n 3505,3590p scripts/retro.py; cat templates/retro.md; sed -n 6090,6130p scripts/retro.py; sed -n 6195,6230p scripts/retro.py; grep -n "def base_deploy" -A25 plugins/factory/scripts/landing.py; grep -n "def base_cleanup" -A16 plugins/factory/scripts/landing.py; sed -n 1484,1540p plugins/factory/scripts/factory.py
Exit: 75
Output:
    527-land-through-a-pull-request: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 54

Command:
    sed -n 1174,1300p scripts/sdlc.py; sed -n 2859,2895p scripts/sdlc.py; sed -n 4633,4646p scripts/sdlc.py; sed -n 7004,7100p scripts/sdlc.py; echo =======; sed -n 2099,2200p scripts/sdlc.py; grep -n "REACHED\b" -r scripts plugins tests docs skills | head -20
Exit: 0
Output:
        by_pass = {p: [e for e in entries if e.get("by") == p] for p in SHIP_PASSES}
        shown = [f"{p.removeprefix('ship-')}:{len(found)}" for p, found in by_pass.items() if found]
        words.append("passes=" + (",".join(shown) or "0"))
        wrong = sum(e["disposition"] == "wrong" for found in by_pass.values() for e in found)
        words.append(f"passes_wrong={wrong}")
        return "Sdlc-Findings: " + " ".join(words)


    def _age_days(rec: dict, today: date) -> int | None:
        try:
    scripts/sdlc.py:2618:            if reached and reached not in REACHED:
    scripts/sdlc.py:2623:                        "detail": f"dropped_at must be one of {'|'.join(REACHED)}, got {reached!r}",
    scripts/sdlc.py:6697:REACHED = (*(s for s in STAGES if s not in ("shipped", "dropped")), "unknown")
    scripts/sdlc.py:6740:        if stage in REACHED:
    scripts/sdlc.py:6776:        reached = stage if stage in REACHED else "unknown"
    scripts/sdlc.py:6777:    elif reached not in REACHED:
    scripts/retro.py:6083:    names["reached"] = set(sdlc.REACHED)
    tests/uv_run.py:14:UNREACHED = re.compile(r"error: (request failed after|failed to fetch|failed to download)", re.I)
    tests/uv_run.py:41:    if ran.returncode == 0 or not UNREACHED.match(ran.stderr):
    tests/fixtures/evidence-327-behaviour.evidence.md:102:        if ran.returncode == 0 or not UNREACHED.match(ran.stderr):

### Call 55

Command:
    sed -n 6232,6540p scripts/sdlc.py; echo ======; sed -n 2600,2640p scripts/sdlc.py; sed -n 11782,11798p scripts/sdlc.py; grep -n "READ_ONLY = " -A8 scripts/sdlc.py; sed -n 136,146p scripts/sdlc.py; sed -n 330,420p tests/test_modules.py
Exit: 0
Output:
    PAIRS = [
        pytest.param(
            SDLC_PY,
            CLOSING_PY,
            "closing",
            "sdlc",
            CLOSING_NAMES,
            _beside("closing"),
            id="closing",
        ),
        pytest.param(
            SDLC_PY, UPDATES_PY, "updates", "sdlc", UPDATES_NAMES, _beside("updates"), id="updates"
        ),
        pytest.param(
            SDLC_PY,
            CI_READING_PY,
            "ci_reading",
            "sdlc",
            CI_READING_NAMES,
            _beside("ci_reading"),

### Call 56

Command:
    sed -n 3505,3570p scripts/retro.py; cat templates/retro.md; sed -n 6095,6125p scripts/retro.py; grep -n "def base_deploy" -A22 plugins/factory/scripts/landing.py; sed -n 1484,1545p plugins/factory/scripts/factory.py; sed -n 420,640p tests/test_modules.py
Exit: 0
Output:
        assert not long, f"over 100 lines: {long}"


    def test_the_landing_lives_in_landing() -> None:
        """R2, by its own name."""
        test_the_named_code_lives_in_its_module(FACTORY_PY, LANDING_PY, LANDING_NAMES)


    def test_the_train_lives_in_train() -> None:
        """500 R2: every train name is `train.py`'s, and neither `landing.py` nor `factory.py`
        defines one."""
        test_the_named_code_lives_in_its_module(FACTORY_PY, TRAIN_PY, TRAIN_NAMES)
        in_landing = TRAIN_NAMES & _defined(_tree(LANDING_PY))
        assert not in_landing, f"landing.py still defines {sorted(in_landing)}"


    def test_the_patch_round_lives_in_patch_round() -> None:
        """500 R4: every patch-round name is `patch_round.py`'s, and neither `factory.py` nor
        `landing.py` defines one."""
        test_the_named_code_lives_in_its_module(FACTORY_PY, PATCH_PY, PATCH_NAMES)

### Call 57

Command:
    git log --oneline -3; git log --oneline -8 main; git status --short; cat .sdlc/work/527-land-through-a-pull-request/spec.md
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

### Call 58

Command:
    cat .sdlc/work/527-land-through-a-pull-request/plan.md; cat .sdlc/work/527-land-through-a-pull-request/intent.md; ls .sdlc/work/527-land-through-a-pull-request/ .sdlc/reports; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
      call it landed and says release, retro and metrics won't count it; `close NNN --unrecorded`
      finishes the tidying (spec R20).
    - ~~How does `proposal()` report a PR whose auto-merge GitHub refused (a repo setting, or a check
      that can never pass), and what does close then tell the person?~~ Resolved: `auto_merge: false`
      with GitHub's reason; close reports it and says to use *Rebase and merge* on GitHub, and only
      reports the checks' state (spec R5, R15).
    - ~~Do the PR lifecycle's states (none, proposed, stale, merged, closed) and guards fit 523's tables
      as they land, or does this change add a table of its own?~~ Resolved: one more table in 523's
      shape, `PROPOSAL_LIFECYCLE`, and one new row in the stage table (spec R27).
    - ~~How is the real trial on a scratch GitHub repo written into Verification, as a check only a
      person runs?~~ Resolved: as eight steps in Verification, marked as the person's.
    .sdlc/reports:
    notes.md

    .sdlc/work/527-land-through-a-pull-request/:
    intent.md
    plan.md
    runs
    spec.md
    cpus=1

### Call 59

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/work/527-land-through-a-pull-request/plan.md")
    p.write_text('''---
    id: 527
    slug: land-through-a-pull-request
    kind: plan
    created: 2026-12-22
    updated: 2026-12-22
    ---

    # 527 — Close can land a change through a pull request · plan

    > Written by the builder after reading the code the spec names, and kept true to what was built.
    > Read by the reviewers, beside spec.md.

    ## Files to change

    Code:

    - `scripts/sdlc.py`: `CONFIG_KEYS["git"]["land"]`, its warning in `load_config()`, and its line in
      `cmd_config()` only when it isn't `local`. The record's readers beside `deploy_record()`
      (`proposals()`, `proposal_of()`, `proposal_line()`), the readers `status` and the board share.
      `cmd_drop()` takes a shipped change with an unmerged proposal. `closed_changes()` gives
      `measured_at`; `_change_base()` counts from `commits=`. `cli_close` gains `--unrecorded`, and
      `pr-check` is a new command. Reused: `_config_at()`, `_replace_json()`, `git_env()`,
      `_remote_sha()`, `next_entry_ids()`, `findings_entries()`, `_preview_cut()`, `tracker()`.
    - `scripts/closing.py`: the PR mode, as steps on `_Close`: the refusals, the fetch, `Close` commit
      through a temporary index, `_push_change()`, propose, wait, refresh, finish, `--unrecorded`, and
      the drop of a proposed change. Reused: `_close_refusals()`, `_output_refusals()`,
      `register_plan()`, `measure_change()`, `_step_*`, `_hold_deploy()`, `_handoff()`. `_close_commit()`
      gives up its message building to a function both share.
    - `scripts/run_records.py`: `PROPOSAL_LIFECYCLE` and `proposal_state()`.
    - `scripts/trackers/github.py`: `propose()` and `proposal()`. `command.py` is not edited: it lacks
      both, which is what R6 tests.
    - `scripts/retro.py`, `templates/retro.md` untouched: the PR block is added to `{{speed}}`'s text only
      when a change in the window landed through one. Spans end at `measured_at`.
    - `scripts/board.py`, `scripts/board.html`: the Landing line and the PR's link.
    - `scripts/metrics.py`: the docstring's contract gains `Sdlc-LandedVia`.
    - `plugins/factory/scripts/`: `landing.py` (`CLOSE_KEYS`, `pr_mode_refusal()`, `land-check`, `land`),
      `train.py` (`--begin`), `autopilot.py` (`--preview`, `--begin`).

    Tests: `tests/test_pull_request.py` (new), `tests/conftest.py` (the fake `gh`'s `pr` commands and
    GraphQL), `tests/test_skills.py` (the push guards, the question's source), `tests/test_modules.py`
    (closing's names), `tests/test_land.py`, `tests/test_train.py`, `tests/test_autopilot.py`.

    Docs: `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `AGENTS.md`, `docs/FEATURES.md`,
    `docs/PROCESS.md`, `skills/close/SKILL.md`, `skills/close/pull-request.md` (new),
    `skills/drop/SKILL.md`, `closing.py`'s docstring, the factory's README, and `checks.md`.

    ## Work order

    Each slice ends with its own tests green and local mode as it was.

    1. **The key** (R1, R3's reading): `git.land`, its warning, `config`'s line; close reads it from the
       base branch's commit and refuses another value. Local mode is untouched (R2).
    2. **The tracker** (R4, R5): the fake `gh`, then `propose()` and `proposal()`.
    3. **Propose** (R6 to R14): the refusals, the fetch, the `Close` commit on a temporary index, the
       leased push, the PR, the record, and a rerun from each stop.
    4. **Wait, refresh, land** (R15 to R22): one run per state, `--check`'s question and `asks`,
       `--unrecorded`, the drop.
    5. **The readers** (R23 to R27): `measured_at`, `_change_base()`, retro, `status`, the board, the
       lifecycle table.
    6. **The factory, `pr-check`, the skill and the docs** (R28 to R31).

    **Waits on change 523.** R27's harness (`tests/lifecycles.py`), `STAGE_LIFECYCLE` and the
    *Lifecycles* section of `docs/PROCESS.md` are 523's, which hasn't landed. `PROPOSAL_LIFECYCLE` and
    `proposal_state()` are built in its shape and tested directly; the rest of R27 is raised as a
    decision.

    ## How the hard parts work

    - **Which way a close goes.** A recorded proposal decides first, then `land` in the base branch's
      committed config. A change that turns the key on lands locally, since the base didn't hold it.
    - **The commit without a checkout.** `read-tree` of the change's tip into a temporary index, the
      folder's paths dropped, the register's new blob added, `write-tree`, `commit-tree`.
    - **Held ids that clash (R11)** are renumbered in the held text before `register_plan()` reads it, in
      one pass, so `register_plan()` and its local refusal don't change.
    - **Shipped again, or only a moved base (R16).** The recorded change's patch and message against the
      branch's: the same means the base moved alone, so the first `Close`'s measured trailers and author
      date are kept. It is read from the commits, so a stop in between can't confuse it.
    - **The shape (R18).** The subject, one parent each, the count, the PR's head, and each tree against
      `git merge-tree --write-tree` replayed on the merged parent.
    - **`asks` (R22)** is false only for a recorded PR whose approved deploy and cleanup are the ones the
      run would use, with the change not shipped again.

    ## Tests

    In `tests/test_pull_request.py` unless named: one or more tests per requirement, each named for it
    in its docstring. R2 is also the five unedited suites. R12 and R30 are in `tests/test_skills.py`,
    R28 in `tests/test_land.py`, `tests/test_train.py` and `tests/test_autopilot.py`. R31 is
    `checks.md`. GitHub itself is only exercised by the person's trial in the spec's Verification.

    ## Rollback

    `git revert` covers the code. It doesn't cover a host already in PR mode: set `land` back to
    `local`, and finish or drop each proposed change with this version first, since an older one can't
    read `sdlc-proposals.json`. Left behind in the git common dir are that file and
    `refs/sdlc/proposed/*`, harmless and removed with `git update-ref -d`. Remote branches and PRs stay
    on GitHub until the person closes them.
    ''')
    EOF
    sed -n 1,130p scripts/closing.py; grep -n "^def \|^class \|^[A-Z_]* = " scripts/closing.py
Exit: 0
Output:
    1599:def _step_verify(c: _Close) -> str | None:
    1617:def _step_measure(c: _Close) -> str | None:
    1632:def _step_archive(c: _Close) -> str | None:
    1648:def _step_remove_folder(c: _Close) -> str | None:
    1674:def _hold_deploy(c: _Close) -> bool:
    1698:def _let_deploy_go(c: _Close) -> None:
    1715:def _step_tell_issues(c: _Close) -> None:
    1728:def _step_record(c: _Close) -> str | None:
    1737:def _step_remove_worktree(c: _Close) -> str | None:
    1741:def _step_delete_branch(c: _Close) -> str | None:
    1760:def _step_push(c: _Close) -> None:
    1773:def _step_deploy(c: _Close) -> None:
    1836:def _run_deploy(main: Path, command: str, handover=()) -> dict:
    1860:def _said(captured: bytes | str | None) -> str:
    1868:def _step_cleanup(c: _Close) -> None:
    1891:def _reaches(main: Path, branch: str, start: str | None = None) -> dict | None:
    1908:def _ff_deletions(main: Path, tree: Path, trunk: str, branch: str) -> dict:
    1940:def _merged_scripts(main: Path, before: str | None, trunk: str) -> bool:
    1953:def _push(home: Path, remote: str, ref: str) -> str | None:
    1967:def _push_plan(home: Path, cfg: dict, point: str) -> dict:

### Call 60

Command:
    sed -n 606,712p scripts/sdlc.py; sed -n 876,960p scripts/sdlc.py; sed -n 250,262p scripts/sdlc.py; grep -n '"git"' scripts/sdlc.py | head -40
Exit: 0
Output:
    4010:        ["git", "-C", str(checkout), "hash-object", "--stdin-paths"],
    4588:        trunk = load_config(home)[0]["git"]["base"]
    5059:    trunk = load_config(home)[0]["git"]["base"]
    5646:    return _host_cases(home, load_config(home)[0]["git"]["base"]) is not None
    5661:            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True,
    5833:        trunk = load_config(home)[0]["git"]["base"]
    5855:        trunk = load_config(home)[0]["git"]["base"]
    6008:    trunk = load_config(home)[0]["git"]["base"]
    6718:        ["git", "-C", str(tree), "status", "--porcelain", "-z", "--untracked-files=all"],
    7039:    git_cfg = load_config(main)[0]["git"]
    7175:            ["git", "-C", str(tree), "diff", "--name-only", "--diff-filter=U", "-z"],
    7190:            ["git", "-C", str(tree), "diff", "--name-only", "-z"],
    7204:            ["git", "-C", str(tree), "status", "--porcelain", "-z"],
    7249:        ["git", "-C", str(tree), "hash-object", "-w", "--stdin"],
    7264:        return subprocess.run(["git", "-C", str(tree), *args],
    7309:    git_cfg = load_config(main)[0]["git"]
    7594:            ["git", "-C", str(root), *args], input=text, capture_output=True,
    7673:                    ["git", "-C", str(checkout), "cat-file", "blob", blobs[p]],
    8187:        trunk = load_config(main_root(root))[0]["git"]["base"]
    8476:        "base": cfg["git"]["base"],

### Call 61

Command:
    sed -n 378,402p scripts/sdlc.py; sed -n 865,1014p scripts/closing.py; sed -n 1101,1116p scripts/closing.py;  sed -n 1169,1335p scripts/closing.py
Exit: 0
Output:
        _close_preview(c)
        steps = _close_steps(c)
        if check_only:
            names = [name for name, _ in steps] + (["push"] if c.plan["on"] else [])
            names += ["deploy"] if c.deploy else []
            names += ["cleanup"] if c.wipe and c.wipe["runs"] else []
            c.report["skipped"] = [f"{name} (--check)" for name in names]
            return _emit(c.report, 0)
        # Every way out lets the deploy's lock go, a stop at `remove worktree` and a raise included
        # (488 R5): a crashed close then reads as one, never as a deploy still running.
        try:
            return _run_close_steps(c, steps)
        finally:
            _let_deploy_go(c)


    def _emit(report: dict, code: int) -> int:
        """Print close's report, its keys in the order the steps wrote them, and return `code`."""
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return code

### Call 62

Command:
    sed -n 1336,1790p scripts/closing.py
Exit: 0
Output:
    def _step_deploy(c: _Close) -> None:
        # Never a refusal, like the push and the cleanup: the change has landed. It runs at most once
        # per close, a rerun included (448 R5, R8; 488 R6): only while this close holds its lock, its
        # entry is `deploying` and no close has started it.
        plan, report = c.deploy, c.report
        command = plan["command"]

        def stopped(why: str, **more) -> dict:
            return {"state": "stopped", "exit": None, "command": command, "why": why, **more}

        if c.unrecorded:
            # No entry to keep: the report alone says it never ran (488 R4).
            report["deploy"] = stopped("the deploy record couldn't be written")
            return
        if c.unheld:
            # Its entry was written stopped with its `Close` commit (R5).
            report["deploy"] = stopped("its lock couldn't be taken")
            return

### Call 63

Command:
    sed -n 1868,1980p scripts/closing.py; sed -n 216,284p scripts/closing.py; sed -n 324,342p scripts/closing.py; sed -n 1015,1097p scripts/closing.py
Exit: 0
Output:
            child.stderr.close()
        child.stdout.close()
        try:
            out = json.loads("".join(printed))
        except ValueError:
            out = None
        if isinstance(out, dict):
            out.setdefault("ran", RAN[ran])  # the innermost close says what ran it
            print(json.dumps(out, indent=2, ensure_ascii=False))
            return code
        why = said[-1].strip() if said else f"exited {code}"
        if ran == "home":
            report["refusals"].append(f"main's sdlc.py didn't run: {why}")
        else:
            number = str(report.get("change") or "").split("-")[0]
            report["refusals"].append(
                f"merged code didn't run: {why}; main is merged, rerun /sdlc:close {number}"
            )
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 1

### Call 64

Command:
    sed -n 1,140p tests/test_push.py; grep -n "FAKE_GH" -A190 tests/conftest.py
Exit: 0
Output:
    540-    print(json.dumps({"type": "result", "is_error": code != 0, "result": reply, **figures}))
    541-sys.exit(code)
    542-"""
    543-
    544-
    545-@pytest.fixture
    546-def claude(tmp_path: Path, monkeypatch):
    547-    """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
    548-    bin_dir = tmp_path / "claude-bin"
    549-    bin_dir.mkdir()
    550-    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    551-    (bin_dir / "claude").chmod(0o755)
    552-    log = tmp_path / "claude.jsonl"
    553-    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    554-    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    555-    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
    556-    monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
    557-    monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
    558-    monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
    559-    return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 65

Command:
    grep -n "    def \|^def \|^class " scripts/trackers/github.py; sed -n 1,75p scripts/trackers/github.py; grep -n "def _gh" -A32 scripts/trackers/github.py; grep -n "def unavailable" -A28 scripts/trackers/github.py; grep -n "    def archive" -A75 scripts/trackers/github.py; grep -n "def _landing" -A28 scripts/trackers/github.py;  grep -n "def _default_branch" -A18 scripts/trackers/github.py
Exit: 0
Output:
    821-    def archive(self, change: dict) -> tuple[str | None, str | None]:
    177:    def _default_branch(self) -> tuple[str | None, str | None]:
    178-        """(the repo's GitHub default branch, None), or (None, why)."""
    179-        seen = self._gh("repo", "view", "--json", "defaultBranchRef")
    180-        try:
    181-            name = json.loads(seen.stdout)["defaultBranchRef"]["name"]
    182-        except (ValueError, KeyError, TypeError):
    183-            name = None
    184-        if seen.returncode != 0 or not name:
    185-            return None, seen.stderr.strip() or "gh repo view gave no default branch"
    186-        return name, None
    187-
    188-    def _change_issue(self, change: dict) -> dict | None:
    189-        """The issue /sdlc:intent opened for this change: the issue of its number, labelled, and
    190-        marked for this slug when it was opened. An unrelated issue that happens to share its
    191-        number is never touched."""
    192-        issue = self._view(str(int(change["id"])))
    193-        if not issue or not self._labelled(issue):
    194-            return None
    195-        body = issue.get("body") or ""

### Call 66

Command:
    sed -n 7004,7135p scripts/sdlc.py; sed -n 2859,2895p scripts/sdlc.py; sed -n 8253,8290p scripts/sdlc.py; sed -n 8400,8560p scripts/sdlc.py
Exit: 0
Output:
    # host's command. Close and release push too when `git.push` names them, behind their questions.

    # One `version` line per version file: JSON's `"version": "1.2.0",`, TOML's `version = "1.2.0"`
    # or Python's `__version__ = "1.2.0"`. Not `target-version = ...` or `my__version__ = ...`: the
    # key must open the line.
    VERSION_RE = re.compile(
        r'^([ \t]*(?:"?version"?|__version__)[ \t]*[:=][ \t]*")([^"\n]+)(".*)$', re.M
    )
    SEMVER_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")
    # Seconds before `release.after_bump` or `release.prepare` is stopped: a lock refresh or a build
    # may resolve over the network.
    AFTER_BUMP_TIMEOUT = 600
    # Where release keeps what `release.prepare` printed, on the tag, for publish's approval to show:
    # a ref of its own, since publish reads its `sdlc` note for the word `published`. Its last lines.
    PREPARED_REF = "sdlc-prepared"
    PREPARED_LINES = 40
    PREPARED_CHARS = 4000


    def _host_command(

### Call 67

Command:
    sed -n 797,852p scripts/closing.py; sed -n 4633,4660p scripts/sdlc.py; sed -n 4835,4910p scripts/sdlc.py; sed -n 9640,9670p scripts/sdlc.py; sed -n 6623,6865p scripts/sdlc.py; grep -n "def _findings_from_text" -A12 scripts/sdlc.py
Exit: 0
Output:
            return None


    def _shipped(folder: Path) -> bool:
        return _stage(folder) == "shipped"


    2099:def _findings_from_text(text: str) -> tuple[list[dict], list[str]]:
    2100-    """findings.md's entries and problems from its text: the one parser, for a file on disk
    2101-    (`findings_entries()`) and one read from history (`_review_at()`)."""
    2102-    entries: list[dict] = []
    2103-    problems: list[str] = []
    2104-    sections: list[tuple[str, dict]] = []
    2105-    fenced = evidence = False
    2106-    for line in text.splitlines():
    2107-        if FENCE_RE.match(line):
    2108-            fenced = not fenced
    2109-            continue
    2110-        if fenced:
    2111-            continue

### Call 68

Command:
    cat skills/close/SKILL.md; cat skills/drop/SKILL.md | head -80; sed -n 10080,10110p scripts/sdlc.py
Exit: 0
Output:
    @command(
        "retro",
        "what the retrospective counts since the last one, as JSON; writes nothing",
        arg("--metrics", action="store_true", help=METRICS_HELP),
        arg("--report", action="store_true", help="the report retro-commit would write, as Markdown"),
        arg(
            "--insights",
            action="store_true",
            help="each synthesis question with its pillar's figures, as JSON; runs no host command",
        ),
    )
    def cli_retro(root: Path, home: Path, args) -> int:
        return retro.cmd_retro(root, args.metrics, args.report, args.insights)


    @command(
        "hosts",
        "the host repos the retrospective reads, from the plugin's own repo's host list, with their "

### Call 69

Command:
    cat > tests/test_pull_request.py <<'EOF'
    """Close landing a change through a pull request (527): `[git] land = "pr"`. The remote is a bare
    repository on disk whose path names github.com, as the GitHub tracker asks of a remote, and `gh` is
    `tests/conftest.py`'s fake, which merges a pull request in that repository the way GitHub does."""

    from __future__ import annotations

    import ast
    import importlib.util
    import json
    import re
    import subprocess
    from pathlib import Path

    import intents
    import pytest

    ROOT = Path(__file__).resolve().parents[1]


    def _load():
        spec = importlib.util.spec_from_file_location("sdlc_pr", ROOT / "scripts" / "sdlc.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load()

    GITHUB = '[archive]\ntarget = "github"\n'
    PR = GITHUB + '[git]\nland = "pr"\n'


    def _git(root: Path, *args: str) -> str:
        out = subprocess.run(
            ["git", "-C", str(root), *args], capture_output=True, text=True, check=True
        )
        return out.stdout.strip()


    def _repo(tmp_path: Path, config: str = PR, remote: bool = True) -> Path:
        """A repo that ignores its change worktrees, with `origin` a bare repo holding its `main`."""
        root = tmp_path / "repo"
        (root / ".sdlc" / "work").mkdir(parents=True)
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
        (root / ".sdlc" / "work" / "inbox.md").write_text("# Register\n", encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        if remote:
            bare = _bare(tmp_path)
            bare.parent.mkdir(parents=True)
            _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
            _git(root, "remote", "add", "origin", str(bare))
            _git(root, "push", "-q", "origin", "main")
        return root


    def _bare(tmp_path: Path) -> Path:
        return tmp_path / "github.com" / "o" / "r.git"


    # ---------------------------------------------------------------- phase 1: the key


    def _config(root: Path, capsys) -> dict:
        capsys.readouterr()
        sdlc.cmd_config(root)
        return json.loads(capsys.readouterr().out)


    @pytest.mark.parametrize("value", [None, "local"])
    def test_a_local_land_leaves_config_s_output_as_it_was(tmp_path, capsys, value) -> None:
        """R1: unset or `local`, `config` says nothing of the key and warns of nothing."""
        root = _repo(tmp_path, f'[git]\nland = "{value}"\n' if value else "", remote=False)
        out = _config(root, capsys)
        assert "land" not in out["git"]
        assert not [w for w in out["warnings"] if "git.land" in w]
        assert sdlc.load_config(root)[0]["git"]["land"] == "local"


    def test_config_names_pr_mode(tmp_path, capsys) -> None:
        """R1: `pr` is printed and is no warning."""
        out = _config(_repo(tmp_path, '[git]\nland = "pr"\n', remote=False), capsys)
        assert out["git"]["land"] == "pr"
        assert not [w for w in out["warnings"] if "git.land" in w]


    @pytest.mark.parametrize("value, shown", [('"squash"', "squash"), ("true", "True")])
    def test_another_land_is_a_warning(tmp_path, capsys, value, shown) -> None:
        """R1: any other value, a string or not, is a warning that names it."""
        out = _config(_repo(tmp_path, f"[git]\nland = {value}\n", remote=False), capsys)
        assert [w for w in out["warnings"] if "git.land must be local or pr" in w and shown in w]
    EOF
    uv run --group dev pytest tests/test_pull_request.py -q 2>&1 | tail -8
Exit: 0
Output:
    tests/test_pull_request.py:93: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_a_local_land_leaves_config_s_output_as_it_was[None]
    FAILED tests/test_pull_request.py::test_a_local_land_leaves_config_s_output_as_it_was[local]
    FAILED tests/test_pull_request.py::test_config_names_pr_mode - KeyError: 'land'
    FAILED tests/test_pull_request.py::test_another_land_is_a_warning["squash"-squash]
    FAILED tests/test_pull_request.py::test_another_land_is_a_warning[true-True]
    5 failed in 0.83s

### Call 70

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("scripts/sdlc.py"); s=p.read_text(encoding="utf-8")
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a)
        s=s.replace(a,b)
    r('''        # none elsewhere (`_resolve_docs`); `[]` leaves every push to /sdlc:publish.
            "push": None,
    ''','''        # none elsewhere (`_resolve_docs`); `[]` leaves every push to /sdlc:publish.
            "push": None,
            # How close lands a change (527), one of `LAND_MODES`: `local` fast-forwards the base
            # branch here; `pr` opens a pull request GitHub merges by rebase. Read by close from the
            # base branch's commit, so a change can't choose its own way in.
            "land": "local",
    ''')
    r('''            elif key in BOOL_KEYS:
                    if isinstance(value, bool):
    ''','''            elif (section, key) == ("git", "land"):
                    # Kept even when wrong, so close refuses the value by name and never guesses.
                    cfg[section][key] = str(value)
                    if value not in LAND_MODES:
                        warnings.append(f"git.land must be {' or '.join(LAND_MODES)}, got {value!s}")
                elif key in BOOL_KEYS:
                    if isinstance(value, bool):
    ''')
    r('''        "git": cfg["git"],
    ''','''        # `land` only once it isn't the default, so a host that never set it sees nothing new.
            "git": {k: v for k, v in cfg["git"].items() if (k, v) != ("land", LAND_MODES[0])},
    ''')
    import re
    i=s.index("PUSH_POINTS = ")
    j=s.index("\n",i)+1
    s=s[:j]+'# How close lands a change, `[git] land`: here, or through a pull request (527).\nLAND_MODES = ("local", "pr")\n'+s[j:]
    p.write_text(s,encoding="utf-8")
    EOF
    grep -n "PUSH_POINTS = " -B4 -A5 scripts/sdlc.py; uv run --group dev pytest tests/test_pull_request.py -q 2>&1 | tail -5
Exit: 0
Output:
    454-INT_MIN = {"idle_minutes": 1}
    455-# Every key that holds true or false.
    456-BOOL_KEYS = ("transcripts", "attribution", "close_cleanup_runs")
    457-# The steps `git.push` may name.
    458:PUSH_POINTS = ("close", "release")
    459-# How close lands a change, `[git] land`: here, or through a pull request (527).
    460-LAND_MODES = ("local", "pr")
    461-# A `[cases]` table naming one command of its two, which reads as none (313 R2).
    462-CASES_HALF = "cases.scope and cases.run go together: neither is read"
    463-# What one `[[release.unit]]` may hold, each key's kind: a list of paths, or a string. The strings
    .....                                                                    [100%]
    5 passed in 5.44s

### Call 71

Command:
    export PATH=/opt/homebrew/bin:$PATH; gh --version; gh pr view --json 2>&1 | tr '\n' ' '; echo; gh pr list --json 2>&1 | tr '\n' ' ' | head -c 900; echo; gh pr edit --help | head -40; gh pr create --help | grep -n -- "--head\|--body-file\|--base\|--dry" ; sed -n 154,176p scripts/trackers/github.py; grep -n "tracker" docs/CONTRIBUTING.md | head -30
Exit: 0
Output:
        @staticmethod
        def _labelled(issue: dict, name: str = ARCHIVE_LABEL) -> bool:
            return name in {lb.get("name") for lb in issue.get("labels") or []}

    350:| `scripts/ci_reading.py` | CI on the base branch's tip, read through the tracker and cached, loaded by `sdlc.py` like `closing.py`; its docstring is the contract |
    352:| `scripts/trackers/` | one module per tracker, loaded by path only when `archive.target` names it |
    373:## Writing a tracker
    375:A tracker is `scripts/trackers/<name>.py`; adding the file makes `archive.target = "<name>"`
    393:  caches the reading in `sdlc-ci.json` in the git common dir (`CI_CACHE`). A tracker without it
    396:A tracker that reads the issues people file has `intake()`. The commands that read or mark issues
    397:go through `_intake_tracker()`, which refuses a tracker without it: `intake` (`intake()`,
    401:whenever the tracker has `mark()`, with or without `intake()`, calling `mark()`, `open_marks()`,
    403:the tracker has it. Core says what the repo records about each issue
    404:(`recorded_issues()`); these only read the tracker or set what core says, and each that writes
    426:  (`withdraw_issues()`), only when the tracker also has `open_marks()`. A full marking pass
    428:  branch hasn't pushed closes it (`unmark_withdrawn()`), only when the tracker also has
    430:  `closes:` issues are the tracker's own to let go, in `archive()`, with core's text;
    443:values: mirror these exactly, and never touch one that isn't there). A tracker never imports
    445:PEP 723 dependencies, nothing more. Core never calls `gh`: every call lives in the tracker. Drive

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/conftest.py"); s=p.read_text(encoding="utf-8")
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a)
        s=s.replace(a,b)
    r('''if args[0] == "api":
        # Lists from the state''','''if args[:2] == ["api", "graphql"]:
        # What the repo allows (527), and auto-merge turned on, each as GitHub answers it.
        asked = " ".join(args)
        if "autoMergeAllowed" in asked:
            if pr_fails("settings"):
                done(1)
            allowed = {"rebaseMergeAllowed": True, "squashMergeAllowed": False,
                       "mergeCommitAllowed": False, "autoMergeAllowed": True}
            done(out=json.dumps({"data": {"repository": {**allowed, **st.get("allows", {})}}}))
        if "enablePullRequestAutoMerge" in asked:
            refused = st.get("auto_refused")
            if refused:
                print(f"gh: {refused}", file=sys.stderr)
                done(1, out=json.dumps({"data": None, "errors": [{"message": refused}]}))
            one = next(p for p in st["prs"] if f"id={p['id']}" in args)
            one["autoMergeRequest"] = {"mergeMethod": "REBASE" if "REBASE" in asked else "?"}
            done(out="{}")
    if args[0] == "api" and "/pulls/" in args[-3] + args[-1] + args[1]:
        done(2)
    if args[0] == "api":
        # Lists from the state''')
    r('''if args[:2] == ["issue", "comment"]:''','''if args[0] == "pr":
        prs = st.setdefault("prs", [])
        if pr_fails(args[1]):
            done(1)
        if args[1] == "list":
            want = args[args.index("--head") + 1]
            done(out=json.dumps([
                pr_shape(p) for p in prs if p["headRefName"] == want and p["state"] == "OPEN"
            ]))
        if args[1] == "create":
            n = top() + len(prs) + 1000
            head = args[args.index("--head") + 1]
            if any(p["headRefName"] == head and p["state"] == "OPEN" for p in prs):
                print(f"a pull request for branch {head} already exists", file=sys.stderr)
                done(1)
            url = f"https://github.com/o/r/pull/{n}"
            prs.append({
                "number": n, "id": f"PR_{n}", "url": url, "state": "OPEN", "headRefName": head,
                "baseRefName": args[args.index("--base") + 1], "isCrossRepository": False,
                "title": args[args.index("--title") + 1], "body": sys.stdin.read(),
                "headRefOid": None, "mergeCommit": None, "latestReviews": [], "comments": [],
                "statusCheckRollup": [], "mergeable": "MERGEABLE", "autoMergeRequest": None,
            })
            done(out=url)
        one = next((p for p in prs if str(p["number"]) == args[2]), None) or next(
            (p for p in reversed(prs) if p["headRefName"] == args[2]), None)
        if one is None:
            print("no pull requests found", file=sys.stderr)
            done(1)
        if args[1] == "view":
            done(out=json.dumps(pr_shape(one)))
        if args[1] == "edit":
            one["body"] = sys.stdin.read()
            one["title"] = args[args.index("--title") + 1]
            done(out=one["url"])
        if args[1] == "close":
            one["state"] = "CLOSED"
            one["comments"].append(args[args.index("--comment") + 1])
            done()
    if args[:2] == ["issue", "comment"]:''')
    r('''if args[0] == "api" and "/pulls/" in args[-3] + args[-1] + args[1]:
        done(2)
    ''','')
    r('''if fail and args[:2] == ["issue", fail]:''','''def pr_fails(what):
        # FAKE_GH_FAIL_PR names the pull request call that fails, as the network or GitHub would.
        if what in os.environ.get("FAKE_GH_FAIL_PR", "").split(","):
            print("boom", file=sys.stderr)
            return True
        return False


    def pr_shape(p):
        # An open pull request's head is the branch as the remote holds it now.
        bare = os.environ.get("FAKE_GH_REMOTE")
        if bare and p["state"] == "OPEN":
            import subprocess
            seen = subprocess.run(
                ["git", "-C", bare, "rev-parse", "--verify", "-q", "refs/heads/" + p["headRefName"]],
                capture_output=True, text=True)
            p["headRefOid"] = seen.stdout.strip() or p["headRefOid"]
        return p


    if fail and args[:2] == ["issue", fail]:''')
    r('''    monkeypatch.delenv("FAKE_GH_SLEEP", raising=False)
    ''','''    monkeypatch.delenv("FAKE_GH_SLEEP", raising=False)
        monkeypatch.delenv("FAKE_GH_FAIL_PR", raising=False)
        monkeypatch.delenv("FAKE_GH_REMOTE", raising=False)
    ''')
    p.write_text(s,encoding="utf-8")

    p=Path("tests/test_pull_request.py"); s=p.read_text(encoding="utf-8")
    s+='''

    # ---------------------------------------------------------------- phase 2: the tracker


    @pytest.fixture
    def fake(gh, tmp_path):
        """The fake `gh`, whose state a test reads by calling it and changes by `set`."""

        class Fake:
            def __call__(self) -> dict:
                return {"prs": [], **gh()}

            def set(self, **more) -> None:
                state = {**self(), **more}
                (tmp_path / "gh.json").write_text(json.dumps(state), encoding="utf-8")

            def pr(self, number: int, **more) -> None:
                prs = [{**p, **(more if p["number"] == number else {})} for p in self()["prs"]]
                self.set(prs=prs)

            def ran(self, *start: str) -> list[list[str]]:
                return [c for c in self()["calls"] if c[: len(start)] == list(start)]

        return Fake()


    def _tracker(home: Path):
        return sdlc._tracker_module("github").make(home, {"archive": {"target": "github"}})


    CHANGE = {"branch": "001-thing", "base": "main", "title": "A thing", "body": "Why.\\n", "sha": "a"}


    def _never_merges(state: dict) -> None:
        """R5: no call this plugin makes merges a pull request or reviews one."""
        bad = [c for c in state["calls"] if c[:2] in (["pr", "merge"], ["pr", "review"])]
        assert not bad, bad


    def test_propose_opens_a_pull_request_with_auto_merge_by_rebase(tmp_path, fake) -> None:
        """R4, R5: one PR from the branch into the base, auto-merge on with REBASE."""
        out = _tracker(tmp_path).propose(CHANGE)
        (pr,) = fake()["prs"]
        assert (pr["headRefName"], pr["baseRefName"]) == ("001-thing", "main")
        assert (pr["title"], pr["body"]) == ("A thing", "Why.\\n")
        assert pr["autoMergeRequest"] == {"mergeMethod": "REBASE"}
        assert out == {"number": pr["number"], "url": pr["url"], "auto_merge": True, "why": None,
                       "error": None}  # fmt: skip
        _never_merges(fake())


    def test_a_second_propose_updates_the_one_open(tmp_path, fake) -> None:
        """R4: the same branch never gets a second PR, and a None title leaves its text alone."""
        first = _tracker(tmp_path).propose(CHANGE)
        again = _tracker(tmp_path).propose({**CHANGE, "title": "Renamed", "body": "New.\\n"})
        kept = _tracker(tmp_path).propose({**CHANGE, "title": None, "body": None})
        (pr,) = fake()["prs"]
        assert first["number"] == again["number"] == kept["number"] == pr["number"]
        assert (pr["title"], pr["body"]) == ("Renamed", "New.\\n")
        _never_merges(fake())


    def test_a_fork_s_pull_request_is_never_ours(tmp_path, fake) -> None:
        """R4: a PR from a fork's branch of the same name isn't updated."""
        _tracker(tmp_path).propose(CHANGE)
        theirs = fake()["prs"][0]["number"]
        fake.pr(theirs, isCrossRepository=True)
        out = _tracker(tmp_path).propose({**CHANGE, "withdraw": "dropped"})
        assert out["number"] is None and fake()["prs"][0]["state"] == "OPEN"


    def test_propose_withdraws(tmp_path, fake) -> None:
        """R4: `withdraw` closes the open PR with the reason, opens none, and is safe to repeat."""
        _tracker(tmp_path).propose(CHANGE)
        out = _tracker(tmp_path).propose({**CHANGE, "withdraw": "The problem went away."})
        again = _tracker(tmp_path).propose({**CHANGE, "withdraw": "The problem went away."})
        (pr,) = fake()["prs"]
        assert pr["state"] == "CLOSED" and pr["comments"] == ["The problem went away."]
        assert out["error"] is None and again["error"] is None
        _never_merges(fake())


    @pytest.mark.parametrize("call", ["list", "create"])
    def test_a_failed_propose_says_why(tmp_path, fake, monkeypatch, call) -> None:
        """R4: a call GitHub refuses is `error`, never a raise."""
        monkeypatch.setenv("FAKE_GH_FAIL_PR", call)
        out = _tracker(tmp_path).propose(CHANGE)
        assert out["number"] is None and "boom" in out["error"]


    def test_a_refused_auto_merge_still_proposes(tmp_path, fake) -> None:
        """R5: GitHub's refusal is `why`, and the PR is still proposed."""
        fake.set(auto_refused="Pull request is in clean status")
        out = _tracker(tmp_path).propose(CHANGE)
        assert out["error"] is None and out["number"]
        assert out["auto_merge"] is False and "clean status" in out["why"]
        _never_merges(fake())


    @pytest.mark.parametrize("state", ["OPEN", "MERGED", "CLOSED"])
    def test_proposal_reads_one_back(tmp_path, fake, state) -> None:
        """R4: a PR read back in each state, with its approvals and its checks."""
        n = _tracker(tmp_path).propose(CHANGE)["number"]
        fake.pr(
            n,
            state=state,
            headRefOid="abc",
            mergeCommit={"oid": "def"} if state == "MERGED" else None,
            latestReviews=[{"state": "APPROVED"}, {"state": "COMMENTED"}],
            statusCheckRollup=[{"status": "COMPLETED", "conclusion": "SUCCESS"}],
        )
        for ref in (n, "001-thing"):
            out = _tracker(tmp_path).proposal(ref)
            assert out["state"] == state.lower() and out["number"] == n and out["head"] == "abc"
            assert out["sha"] == ("def" if state == "MERGED" else None)
            assert (out["approvals"], out["checks"]) == (1, "passing")
            assert (out["mergeable"], out["auto_merge"], out["why"]) == ("mergeable", True, None)
        _never_merges(fake())


    @pytest.mark.parametrize(
        "rollup, said",
        [
            ([], "none"),
            ([{"status": "IN_PROGRESS", "conclusion": ""}], "pending"),
            ([{"state": "PENDING"}, {"state": "SUCCESS"}], "pending"),
            ([{"state": "FAILURE"}, {"status": "QUEUED"}], "failing"),
            ([{"status": "COMPLETED", "conclusion": "SKIPPED"}, {"state": "SUCCESS"}], "passing"),
        ],
    )
    def test_the_checks_state(tmp_path, fake, rollup, said) -> None:
        """R4: a check run and a commit status are read alike."""
        n = _tracker(tmp_path).propose(CHANGE)["number"]
        fake.pr(n, statusCheckRollup=rollup)
        assert _tracker(tmp_path).proposal(n)["checks"] == said


    def test_an_unreadable_pull_request_is_unknown(tmp_path, fake, monkeypatch) -> None:
        """R4: never closed or merged, and it says why."""
        n = _tracker(tmp_path).propose(CHANGE)["number"]
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
        out = _tracker(tmp_path).proposal(n)
        assert out["state"] == "unknown" and "boom" in out["why"]


    def test_proposal_of_none_says_what_the_repo_allows(tmp_path, fake, monkeypatch) -> None:
        """R4: the repo's merge settings, or `unknown` with why."""
        fake.set(allows={"squashMergeAllowed": True})
        out = _tracker(tmp_path).proposal(None)
        assert out == {"rebase": True, "squash": True, "merge": False, "auto_merge": True, "why": None}
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "settings")
        out = _tracker(tmp_path).proposal(None)
        assert out["rebase"] is None and "boom" in out["why"]


    def test_the_plugin_never_names_a_merge_or_a_review() -> None:
        """R5, R6: no script calls `gh pr merge` or `gh pr review`, and none but the GitHub tracker
        calls `gh` at all."""
        calls: dict[str, list[list[str]]] = {}
        for path in [*(ROOT / "scripts").rglob("*.py"), *(ROOT / "plugins").rglob("scripts/*.py")]:
            for node in ast.walk(ast.parse(path.read_text(encoding="utf-8"))):
                words = getattr(node, "elts", None) or getattr(node, "args", None)
                if isinstance(words, list) and words:
                    said = [w.value for w in words[:2] if isinstance(w, ast.Constant)]
                    calls.setdefault(path.name, []).append(said)
        for name, said in calls.items():
            assert ["pr", "merge"] not in said and ["pr", "review"] not in said, name
            if name != "github.py":
                assert not [s for s in said if s[:1] == ["gh"]], f"{name} calls gh"
    '''
    p.write_text(s,encoding="utf-8")
    EOF
    uv run --group dev pytest tests/test_pull_request.py -q 2>&1 | tail -30
Exit: 0
Output:
    tests/test_pull_request.py:243: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_propose_opens_a_pull_request_with_auto_merge_by_rebase
    FAILED tests/test_pull_request.py::test_a_second_propose_updates_the_one_open
    FAILED tests/test_pull_request.py::test_a_fork_s_pull_request_is_never_ours
    FAILED tests/test_pull_request.py::test_propose_withdraws - AttributeError: '...
    FAILED tests/test_pull_request.py::test_a_failed_propose_says_why[list] - Att...
    FAILED tests/test_pull_request.py::test_a_failed_propose_says_why[create] - A...
    FAILED tests/test_pull_request.py::test_a_refused_auto_merge_still_proposes
    FAILED tests/test_pull_request.py::test_proposal_reads_one_back[OPEN] - Attri...
    FAILED tests/test_pull_request.py::test_proposal_reads_one_back[MERGED] - Att...
    FAILED tests/test_pull_request.py::test_proposal_reads_one_back[CLOSED] - Att...
    FAILED tests/test_pull_request.py::test_the_checks_state[rollup0-none] - Attr...
    FAILED tests/test_pull_request.py::test_the_checks_state[rollup1-pending] - A...
    FAILED tests/test_pull_request.py::test_the_checks_state[rollup2-pending] - A...
    FAILED tests/test_pull_request.py::test_the_checks_state[rollup3-failing] - A...
    FAILED tests/test_pull_request.py::test_the_checks_state[rollup4-passing] - A...
    FAILED tests/test_pull_request.py::test_an_unreadable_pull_request_is_unknown
    FAILED tests/test_pull_request.py::test_proposal_of_none_says_what_the_repo_allows
    17 failed, 6 passed in 2.55s

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("scripts/trackers/github.py"); s=p.read_text(encoding="utf-8")
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a)
        s=s.replace(a,b)
    r('''def ci_state(runs: list[dict])''','''# A pull request as `proposal()` reads it (527).
    PR_FIELDS = (
        "number,url,state,headRefOid,mergeCommit,latestReviews,statusCheckRollup,mergeable,"
        "autoMergeRequest"
    )
    # What the repo allows, each `proposal(None)` key by GitHub's name for it.
    ALLOWS = {
        "rebase": "rebaseMergeAllowed", "squash": "squashMergeAllowed",
        "merge": "mergeCommitAllowed", "auto_merge": "autoMergeAllowed",
    }  # fmt: skip
    ALLOWS_QUERY = (
        "query($owner: String!, $name: String!) { repository(owner: $owner, name: $name) { "
        + " ".join(ALLOWS.values())
        + " } }"
    )
    # Auto-merge by rebase, asked for by the mutation and never by `gh`'s own merge command, which
    # merges at once a pull request nothing blocks. The mutation refuses such a one instead.
    AUTO_MERGE = (
        "mutation($id: ID!) { enablePullRequestAutoMerge(input: "
        "{pullRequestId: $id, mergeMethod: REBASE}) { clientMutationId } }"
    )
    # A check's or a commit status's words that are not a pass: still going, and failed.
    PR_PENDING = ("PENDING", "EXPECTED")
    PR_PASSED = ("SUCCESS", "NEUTRAL", "SKIPPED")


    def checks_state(rollup: list[dict]) -> str:
        """A pull request's checks in one word, `failing`, `pending`, `passing` or `none`, from
        GitHub's rollup, where a check run says `status` and `conclusion` and a commit status says
        `state`. Pure, so it is tested on every platform."""
        said = []
        for one in rollup:
            if one.get("state"):
                said.append(one["state"])
            else:
                said.append(one.get("conclusion") if one.get("status") == "COMPLETED" else "PENDING")
        if not said:
            return "none"
        if any(s not in (*PR_PENDING, *PR_PASSED) for s in said):
            return "failing"
        return "pending" if any(s in PR_PENDING for s in said) else "passing"


    def ci_state(runs: list[dict])''')
    r('''    def readiness(self) -> list[tuple[str, str, str]]:''','''    def proposal(self, ref: int | str | None) -> dict:
            """The pull request `ref` (its number, or its branch) as GitHub has it now: `{number, url,
            state, head, sha, approvals, checks, mergeable, auto_merge, why}`. `state` is `open`,
            `merged`, `closed` or, whenever it can't be read, `unknown` with `why`; `head` is the
            branch's tip and `sha` the commit it merged as; `auto_merge` is on only by rebase. With
            `ref` None, what the repo allows instead: `{rebase, squash, merge, auto_merge, why}`, each
            None when it can't be read."""
            if ref is None:
                return self._allows()
            seen = self._gh("pr", "view", str(ref), "--json", PR_FIELDS)
            try:
                pr = json.loads(seen.stdout) if seen.returncode == 0 else None
            except json.JSONDecodeError:
                pr = None
            state = str((pr or {}).get("state") or "").lower()
            if not isinstance(pr, dict) or state not in ("open", "merged", "closed"):
                why = seen.stderr.strip() or f"gh pr view gave no state for {ref}"
                return {"number": None, "url": None, "state": "unknown", "head": None, "sha": None,
                        "approvals": None, "checks": None, "mergeable": None, "auto_merge": None,
                        "why": why}  # fmt: skip
            auto = (pr.get("autoMergeRequest") or {}).get("mergeMethod")
            return {
                "number": pr["number"],
                "url": pr["url"],
                "state": state,
                "head": pr.get("headRefOid"),
                "sha": (pr.get("mergeCommit") or {}).get("oid"),
                "approvals": sum(r.get("state") == "APPROVED" for r in pr.get("latestReviews") or []),
                "checks": checks_state(pr.get("statusCheckRollup") or []),
                "mergeable": str(pr.get("mergeable") or "unknown").lower(),
                "auto_merge": auto == "REBASE",
                "why": f"auto-merge is on with {auto}, not REBASE" if auto not in (None, "REBASE")
                else None,
            }  # fmt: skip

        def _allows(self) -> dict:
            # `gh` fills `{owner}` and `{repo}` in from the checkout's own remote.
            seen = self._gh(
                "api", "graphql", "-F", "owner={owner}", "-F", "name={repo}",
                "-f", f"query={ALLOWS_QUERY}",
            )  # fmt: skip
            try:
                repo = json.loads(seen.stdout)["data"]["repository"]
                return {**{key: repo[name] for key, name in ALLOWS.items()}, "why": None}
            except (ValueError, KeyError, TypeError):
                why = seen.stderr.strip() or "GitHub didn't say what the repo allows"
                return {**dict.fromkeys(ALLOWS), "why": why}

        def propose(self, change: dict) -> dict:
            """Open a pull request from the pushed `change["branch"]` into `change["base"]`, or bring
            the one already open from it up to date, then turn on auto-merge by rebase:
            `{number, url, auto_merge, why, error}`. `why` is GitHub's reason when auto-merge stays
            off, which is never a failure; `error` why there is no pull request. A None `title` leaves
            an open one's text as it is. With `withdraw`, a reason, it closes the open one with that
            comment instead, and having none is fine. It never merges, approves or reviews."""
            out = {"number": None, "url": None, "auto_merge": False, "why": None, "error": None}
            branch, base = change["branch"], change["base"]
            listed = self._gh(
                "pr", "list", "--head", branch, "--state", "open", "--json",
                "number,url,id,isCrossRepository,baseRefName,autoMergeRequest",
            )  # fmt: skip
            try:
                found = json.loads(listed.stdout) if listed.returncode == 0 else None
            except json.JSONDecodeError:
                found = None
            if found is None:
                return {**out, "error": f"gh pr list failed: {listed.stderr.strip()}"}
            # A fork can hold a branch of the same name: only this repo's own is the change's.
            pr = next((p for p in found if not p.get("isCrossRepository")), None)
            if change.get("withdraw"):
                if pr is None:
                    return out
                made = self._gh("pr", "close", str(pr["number"]), "--comment", change["withdraw"])
                err = f"gh pr close failed: {made.stderr.strip()}" if made.returncode else None
                return {**out, "number": pr["number"], "url": pr["url"], "error": err}
            text = ["--title", change["title"] or "", "--body-file", "-"]
            if pr is None:
                made = self._gh("pr", "create", "--head", branch, "--base", base, *text,
                                stdin=change["body"])  # fmt: skip
                if made.returncode != 0:
                    return {**out, "error": f"gh pr create failed: {made.stderr.strip()}"}
                out["url"] = _url(made)
                seen = self._gh("pr", "view", out["url"].rsplit("/", 1)[-1], "--json",
                                "number,url,id,autoMergeRequest")  # fmt: skip
                try:
                    pr = json.loads(seen.stdout) if seen.returncode == 0 else {}
                except json.JSONDecodeError:
                    pr = {}
                number = out["url"].rsplit("/", 1)[-1]
                pr = {"number": int(number) if number.isdigit() else None, "url": out["url"], **pr}
            elif change["title"] is not None or pr.get("baseRefName") != base:
                moved = ["--base", base] if pr.get("baseRefName") != base else []
                said = text if change["title"] is not None else []
                made = self._gh("pr", "edit", str(pr["number"]), *moved, *said, stdin=change["body"])
                if made.returncode != 0:
                    return {**out, "number": pr["number"], "url": pr["url"],
                            "error": f"gh pr edit failed: {made.stderr.strip()}"}  # fmt: skip
            on, why = self._auto_merge(pr)
            return {**out, "number": pr["number"], "url": pr["url"], "auto_merge": on, "why": why}

        def _auto_merge(self, pr: dict) -> tuple[bool, str | None]:
            """Turn on auto-merge by rebase for `pr`, unless it is on already: (on, why not)."""
            if (pr.get("autoMergeRequest") or {}).get("mergeMethod") == "REBASE":
                return True, None
            if not pr.get("id"):
                return False, "GitHub gave no id for the pull request"
            made = self._gh("api", "graphql", "-f", f"id={pr['id']}", "-f", f"query={AUTO_MERGE}")
            if made.returncode == 0:
                return True, None
            return False, made.stderr.strip() or "GitHub refused auto-merge"

        def readiness(self) -> list[tuple[str, str, str]]:''')
    p.write_text(s,encoding="utf-8")
    EOF
    uv run --group dev pytest tests/test_pull_request.py -q 2>&1 | tail -30
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed in 5.74s

### Call 74

Command:
    cd ../523-lifecycle-tables && git status --short | head -20; git log --oneline -2; grep -n "LIFECYCLE" -r scripts tests/lifecycles.py | head -20; grep -n "^DEPLOY_LIFECYCLE" -B12 -A45 scripts/run_records.py; sed -n 1,80p tests/lifecycles.py; cd - >/dev/null; pwd
Exit: 0
Output:
                    taken |= set(each[1])
            found[name] = taken
        return found


    def malformed(table: dict, scripts: list[dict[str, set[str]]]) -> list[str]:
        """Each transition, guard or `stays` pair that names a state the table doesn't declare, and
        each command no one of `scripts` (`registered()`) has with the flags it names."""
        known, problems = states(table), []
        if None in table["states"]:
            problems.append("None is no record, never a state")

        def real(command: str) -> bool:
            name, *flags = command.split()
            return command == BY_HAND or any(set(flags) <= s[name] for s in scripts if name in s)

        for source, to, command in table["transitions"]:
            said = f"{source} to {to} by {command}"
            problems += [f"{said}: no state {s}" for s in (source, to) if s not in known]
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request

### Call 75

Command:
    sed -n 1300,1345p scripts/run_records.py; grep -n "^def git_env" -A28 scripts/sdlc.py; grep -n "^def _git_err\|^def _git(" -A14 scripts/sdlc.py; grep -n "^BASE_REF\|^BASE_KEY\|^TITLE_ID_RE\|^ISSUE_LIMIT\|^FENCE_RE\|^DIR_RE" scripts/sdlc.py; sed -n 1,60p tests/intents.py; grep -n "CLOSING_NAMES = " -A28 tests/test_modules.py; sed -n 642,760p tests/test_modules.py
Exit: 0
Output:
        return out


    def _git_verb(argv: list[ast.expr]) -> str | None:
        """The first literal word of a git argv that is neither `git` nor an option, skipping the
        value `-C` or `-c` takes: the git command it runs."""
        skip = False
        for node in argv:
            if skip:
                skip = False
                continue
            if not (isinstance(node, ast.Constant) and isinstance(node.value, str)):
                continue
            if node.value == "git":
                continue
            if node.value.startswith("-"):
                skip = node.value in ("-C", "-c")
                continue
            return node.value
        return None

### Call 76

Command:
    sed -n 2111,2175p scripts/sdlc.py; grep -n "def behind_trunk" -A22 scripts/sdlc.py; grep -n "def _shown" -A6 scripts/sdlc.py; grep -n "def _checked_now" -A6 scripts/sdlc.py; sed -n 1790,1835p scripts/closing.py; sed -n 640,740p tests/test_skills.py
Exit: 0
Output:
                name
                for text in sources
                for name in re.findall(r"\ndef (\w+)\(", text)
                if name != callee and call.search(_function(text, name).replace(f"def {callee}(", ""))
            }

        # Close pushes in its own `push` step (172), which only its run of the steps calls, once
        # `_close_preview()` has read `git.push` through `_push_plan()`.
        callers = callers_of("_push")
        assert callers == {"cmd_publish", "_step_push", "cmd_release"}, callers
        assert callers_of("_step_push") == {"_run_close_steps"}
        for name in ("_close_preview", "cmd_release"):
            text = _defining(sources, name)
            assert "_push_plan(" in _function(text, name), f"{name} pushes without git.push"


    @pytest.mark.parametrize("name", ["sdlc:release", "sdlc:retro"])
    def test_release_and_retro_read_no_change_s_measured_numbers(name: str) -> None:
        """R6: the scripts leave each change's `metrics` out of what these skills read; retro reads
        the medians instead. A skill asking for `--metrics` would read them all back."""

### Call 77

Command:
    sed -n 445,470p scripts/trackers/github.py; grep -n "def _change_issue" -A14 scripts/trackers/github.py; grep -n "def titles" -A10 scripts/trackers/github.py; grep -n "def _nudge" -A12 scripts/sdlc.py; grep -n "def _change_base" -A30 scripts/sdlc.py; sed -n 280,330p tests/test_modules.py; grep -n "should have stayed\|should move" -B25 tests/test_modules.py | sed -n 1,80p
Exit: 0
Output:
    1117-def test_the_line_between_script_and_module_holds(
    1118-    script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
    1119-) -> None:
    1120-    """R3: a function moves when it is a named entry or only moved code calls it. One the script
    1121:    reaches in the module that isn't named should have stayed; one in the script that only the
    1122-    module calls should have moved."""
    1123-    script_tree, module_tree = _tree(script), _tree(module)
    1124-    module_functions = set(_functions(module_tree))
    1125-    stayed = sorted((_reached(script_tree, modvar) & module_functions) - names)
    1126-    assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
    1127-    called_by_module = _reached(module_tree, binding)
    1128-    called_beside = set().union(*(_reached(_tree(p), binding) for p in siblings))
    1129-    should_move = []
    1130-    for name, node in _functions(script_tree).items():
    1131-        if name not in called_by_module or name in called_beside:
    1132-            continue
    1133-        rest = [n for n in script_tree.body if n is not node]
    1134-        if not any(name in _named(n) for n in rest):
    1135-            should_move.append(name)
    1136:    assert not should_move, f"only {module.name} calls these; they should move: {should_move}"

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    # ---- run_records
    p=Path("scripts/run_records.py"); s=p.read_text(encoding="utf-8")
    a='''def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:'''
    assert s.count(a)==1
    s=s.replace(a,'''# A change landing through a pull request (527), in the same shape. Its record is its entry in
    # `sdlc.py`'s `PROPOSALS`; `stale` is a proposal another change's landing, or a new ship of this one,
    # left behind. `None` is no pull request yet, so a first run that stopped before one is run again.
    # `by hand` is a move no command of the plugin makes. `refreshes` holds the states close pushes
    # again from, `finishes` the ones it tidies up from.
    PROPOSAL_LIFECYCLE = {
        "states": ("proposed", "stale", "merged", "closed"),
        "transitions": (
            (None, "proposed", "close"),
            ("proposed", "stale", "by hand"),  # another change landed, or this one was shipped again
            ("stale", "proposed", "close"),
            ("proposed", "merged", "by hand"),  # on GitHub, as each of these four
            ("stale", "merged", "by hand"),
            ("proposed", "closed", "by hand"),
            ("stale", "closed", "by hand"),
            ("closed", "proposed", "by hand"),
            ("merged", None, "close"),
            ("proposed", None, "close"),  # these three of a dropped change
            ("stale", None, "close"),
            ("closed", None, "close"),
        ),
        "refreshes": ("stale",),
        "finishes": ("merged",),
    }


    def proposal_state(entry: dict | None, answer: str | None, moved: bool) -> str | None:
        """A proposed change's state, one of `PROPOSAL_LIFECYCLE`'s, from its `entry` in the record
        (None with none), the tracker's `answer` for its pull request (`open`, `merged`, `closed`, or
        anything else for one not read now, when the record's last reading stands), and whether the
        base, the change or an unfinished push `moved` it on from what was proposed. An answer that
        couldn't be read never makes a change merged or closed. Pure: the caller reads all three."""
        if not entry or entry.get("number") is None:
            return None
        if answer not in ("open", "merged", "closed"):
            answer = (entry.get("seen") or {}).get("state")
        if answer in ("merged", "closed"):
            return answer
        return "stale" if moved else "proposed"


    '''+a)
    p.write_text(s,encoding="utf-8")

    # ---- github: owns, and a PR's landing
    p=Path("scripts/trackers/github.py"); s=p.read_text(encoding="utf-8")
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a)
        s=s.replace(a,b)
    r('''    def propose(self, change: dict) -> dict:''','''    def owns(self, change: dict) -> str | None:
            """Why issue `change["id"]` isn't the one this change was numbered from, or None when it
            is: a pull request that says `Closes #N` for a number that came from anywhere else would
            close somebody's issue as it merged. Reads the network."""
            if self._change_issue(change):
                return None
            return f"no issue #{int(change['id'])} labelled {ARCHIVE_LABEL} and marked for it"

        def propose(self, change: dict) -> dict:''')
    r('''        if change.get("stage") == "dropped":
                return False
            branch, why''','''        if change.get("stage") == "dropped":
                return False
            if change.get("pull_request"):
                # Its `Close` commit is on the base branch already: GitHub closed the issue as the
                # pull request merged, and close closes one it left open.
                self.closed_because = "its pull request has merged"
                return False
            branch, why''')
    p.write_text(s,encoding="utf-8")

    # ---- sdlc: the record
    p=Path("scripts/sdlc.py"); s=p.read_text(encoding="utf-8")
    r('''def deploy_ended(entry: dict) -> str:''','''# Each change landing through a pull request (527), by change folder name, in the git common dir:
    # `number` and `url`, the pull request; `commit`, `commits` and `base`, the change's tip, how many
    # commits it has and the base commit it sits on; `close`, its `Close` commit, and `pushed`, the sha
    # last pushed to its branch; `told`, the change's commit whose text the pull request shows;
    # `seen`, the tracker's last answer and when; `approved`, the deploy and cleanup commands the yes
    # covered; `landed`, the merged `Close`, once close began to finish it. Written by close alone,
    # under `_main_lock()`, and gone with the change's branch; `status` and the board only read it.
    PROPOSALS = "sdlc-proposals.json"
    # The commit close last pushed for a change, kept from git's own pruning while the branch here
    # stays at the change's commit.
    PROPOSED_REF = "refs/sdlc/proposed/"


    def proposals(home: Path) -> dict[str, dict]:
        """Every proposed change's entry, by change folder name; {} when there is none or the file
        won't read. Writes nothing."""
        where = git_common_dir(home)
        try:
            data = json.loads((where / PROPOSALS).read_text(encoding="utf-8")) if where else {}
        except (OSError, ValueError):
            return {}
        if not isinstance(data, dict):
            return {}
        return {k: v for k, v in data.items() if isinstance(v, dict)}


    def deploy_ended(entry: dict) -> str:''')
    p.write_text(s,encoding="utf-8")

    # ---- closing: the shared halves
    p=Path("scripts/closing.py"); s=p.read_text(encoding="utf-8")
    r('''def _close_commit(
        main: Path,''','''def _close_message(
        branch: str, said: str, closes: str | None, trailers: list[str] | None
    ) -> list[str]:
        """A `Close` commit's message as `-m` arguments, one a paragraph: the subject every reader of
        the base branch's line looks for, where the artifacts are (`said`) with `closes` under it, and
        the trailers last, where git reads them. The one shape, whichever way the change lands."""
        return [
            "-m", f"Close {branch}",
            "-m", said + (f"\\n{closes}" if closes else ""),
            *(["-m", "\\n".join(trailers)] if trailers else []),
        ]  # fmt: skip


    def _close_commit(
        main: Path,''')
    r('''            [
                    "commit", "-q", "-m", f"Close {branch}",
                    "-m", said + (f"\\n{closes}" if closes else ""),
                    *(["-m", "\\n".join(trailers)] if trailers else []),
                ],
    ''','''            ["commit", "-q", *_close_message(branch, said, closes, trailers)],
    ''')
    r('''        self.captured: list[str] = []  # the measure step's trailers
    ''','''        self.captured: list[str] = []  # the measure step's trailers
            # Landing through a pull request (527), each set by `_close_pr()` and its steps.
            self.entry: dict | None = None  # the change's entry in `sdlc.PROPOSALS`
            self.tidy = False  # `--unrecorded`: finish a change merged in the wrong shape
            self.answer: dict | None = None  # the tracker's reading of the pull request
            self.state: str | None = None  # `run_records.proposal_state()`'s
            self.remote = ""  # `release.remote`
            self.tip: str | None = None  # the base branch's commit on the remote
            self.remote_branch: str | None = None  # the change's branch on the remote
            self.shown: dict = {}  # the deploy and cleanup plans `--check` could show
    ''')
    # cmd_close
    r('''def cmd_close(root: Path, ident: str | None, check_only: bool = False) -> int:
    ''','''def cmd_close(
        root: Path, ident: str | None, check_only: bool = False, unrecorded: bool = False
    ) -> int:
    ''')
    r('''    way leaves one stacked) is refused before anything is written: its fast-forward would put the
        other change on the base branch with no `Close`."""
    ''','''    way leaves one stacked) is refused before anything is written: its fast-forward would put the
        other change on the base branch with no `Close`.

        With `[git] land = "pr"` on the base branch, or a change already proposed, it goes through a
        pull request instead (`_close_pr()`); `unrecorded` is that way's `--unrecorded`."""
    ''')
    r('''        argv = [*([ident] if ident else []), *(["--check"] if check_only else [])]
    ''','''        argv = [*([ident] if ident else []), *(["--check"] if check_only else [])]
            argv += ["--unrecorded"] if unrecorded else []
    ''')
    r('''    if not c.branch or _close_refusals(c):
            return _emit(c.report, 1)
        _close_preview(c)
        steps = _close_steps(c)
        if check_only:
    ''','''    c.tidy = unrecorded
        if not c.branch:
            return _emit(c.report, 1)
        return _close_pr(c) if _through_pr(c) else _close_here(c)


    def _close_here(c: _Close) -> int:
        """Close the change in this checkout, or with `--check` say what that would do: `cmd_close()`'s
        steps, for a local landing and for every drop."""
        if _close_refusals(c):
            return _emit(c.report, 1)
        _close_preview(c)
        steps = _close_steps(c)
        if c.check_only:
    ''')
    # split refusals
    r('''    main, tree, branch, folder, kind = c.main, c.tree, c.branch, c.folder, c.kind
        report = c.report
        if kind not in ("shipped", "dropped"):
    ''','''    main, branch, kind = c.main, c.branch, c.kind
        report = c.report
        if _checkout_refusals(c):
            return True
        trunk = c.trunk
        # Merged already is a rerun's state, not a refusal.
        c.landed = landed = sdlc._git(main, "merge-base", "--is-ancestor", branch, trunk) is not None
        if kind == "dropped":
            # A dropped change is recorded whatever the base has done since: nothing of it lands.
            if landed and not _drop_commit(main, branch, trunk):
    @@REST@@
    def _checkout_refusals(c: _Close) -> bool:
        """The refusals every close shares, whichever way the change lands: not shipped or dropped
        with its reason, a worktree or main checkout not clean, or not on the base branch. True when
        the base branch can't be used at all, so nothing else can be checked. Sets `c.trunk`."""
        main, tree, branch, folder, kind = c.main, c.tree, c.branch, c.folder, c.kind
        report = c.report
        if kind not in ("shipped", "dropped"):
    ''')
    i=s.index("@@REST@@\n")
    # the tail of the old _checkout part runs to the landed line; rest after it belongs above
    j=s.index('''    # Merged already is a rerun's state, not a refusal.
        c.landed = landed =''', i)
    k=s.index('''        if landed and not _drop_commit(main, branch, trunk):
    ''', j)+len('''        if landed and not _drop_commit(main, branch, trunk):
    ''')
    e=s.index("def _output_refusals(c: _Close)")
    rest=s[k:e]
    s=s[:i]+rest+s[i+len("@@REST@@\n"):j]+"    return False\n\n\n"+s[e:]
    # deploying entry shared
    r('''    if err is None and tracked and c.deploy:
            # This run made the `Close` commit: the deploy is `deploying` from now, inside the same
            # hold of `_main_lock()`, so a close that stops before it ends still leaves it seen (448
            # R8), and under its own lock, held until its outcome is written (488 R5).
            entry = {"state": "deploying", "command": c.deploy["command"], "at": sdlc._checked_now()}
            if not _hold_deploy(c):
                c.unheld = True
                entry = {"state": "stopped", "command": c.deploy["command"], "exit": None,
                         "why": "its lock couldn't be taken", "at": entry["at"]}  # fmt: skip
            c.unrecorded = sdlc._write_deploy_record(c.main, c.branch, entry)
            if c.unrecorded:
                c.report["deploy_record_failed"] = c.unrecorded
        return err
    ''','''    if err is None and tracked and c.deploy:
            _open_deploy(c)
        return err


    def _open_deploy(c: _Close) -> None:
        # This run landed the change: the deploy is `deploying` from now, inside the same hold of
        # `_main_lock()`, so a close that stops before it ends still leaves it seen (448 R8), and
        # under its own lock, held until its outcome is written (488 R5).
        entry = {"state": "deploying", "command": c.deploy["command"], "at": sdlc._checked_now()}
        if not _hold_deploy(c):
            c.unheld = True
            entry = {"state": "stopped", "command": c.deploy["command"], "exit": None,
                     "why": "its lock couldn't be taken", "at": entry["at"]}  # fmt: skip
        c.unrecorded = sdlc._write_deploy_record(c.main, c.branch, entry)
        if c.unrecorded:
            c.report["deploy_record_failed"] = c.unrecorded
    ''')
    p.write_text(s,encoding="utf-8")
    EOF
    git diff scripts/closing.py | sed -n 60,330p
Exit: 0
Output:
         return err


    +def _open_deploy(c: _Close) -> None:
    +    # This run landed the change: the deploy is `deploying` from now, inside the same hold of
    +    # `_main_lock()`, so a close that stops before it ends still leaves it seen (448 R8), and
    +    # under its own lock, held until its outcome is written (488 R5).
    +    entry = {"state": "deploying", "command": c.deploy["command"], "at": sdlc._checked_now()}
    +    if not _hold_deploy(c):
    +        c.unheld = True
    +        entry = {"state": "stopped", "command": c.deploy["command"], "exit": None,
    +                 "why": "its lock couldn't be taken", "at": entry["at"]}  # fmt: skip
    +    c.unrecorded = sdlc._write_deploy_record(c.main, c.branch, entry)
    +    if c.unrecorded:
    +        c.report["deploy_record_failed"] = c.unrecorded
    +
    +
     def _hold_deploy(c: _Close) -> bool:
         """Take the change's deploy lock (`sdlc.DEPLOY_LOCK` in the git common dir) without waiting,
         and keep its descriptor on `c` until `_let_deploy_go()`: True when held, now or already;

### Call 79

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("scripts/closing.py"); s=p.read_text(encoding="utf-8")
    def r(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a)
        s=s.replace(a,b)
    r("_open_deploy(c)","_note_deploying(c)")
    r("def _note_deploying(c) -> None:","") if "def _note_deploying(c) -> None:" in s else None
    s=s.replace("def _open_deploy(c: _Close) -> None:","def _note_deploying(c: _Close) -> None:")
    r('''            if name == "remove folder":
                    hold.close()''','''            if name in ("remove folder", "record landing"):
                    hold.close()''')
    r('''                return _handoff(main, [branch], "merged", report, release=hold.close)''',
    '''                argv = [branch, *(["--unrecorded"] if c.tidy else [])]
                    return _handoff(main, argv, "merged", report, release=hold.close)''')
    r('''    # What the tracker says about closing its issue''','''    # What the tracker says about closing its issue''')
    r('''    change = sdlc._tracker_change(c.main, c.folder, c.sha)
    ''','''    change = sdlc._tracker_change(c.main, c.folder, c.sha)
        # Its `Close` commit is on the remote already, so no push is coming to close its issues.
        change["pull_request"] = c.state == "merged"
    ''')
    r('''    # A resolution's refs (`cmd_resolve()`) go with the branch, the work they kept landed.
    ''','''    if err is None and c.entry is not None:
            _forget_proposal(c)
        # A resolution's refs (`cmd_resolve()`) go with the branch, the work they kept landed.
    ''')
    s+='''

    # ---------------------------------------------------------------- landing through a pull request
    #
    # `[git] land = "pr"` (527). The change's branch here stays at the change's own commit while it
    # waits, so everything that reads its folder still finds it; its `Close` commit is on the remote
    # branch alone, built without a checkout, and `sdlc.PROPOSED_REF` keeps it. Close pushes that branch
    # and no other, never merges or approves, and tidies up only once GitHub has merged the two commits
    # by rebase, one after the other, on the base branch.

    LANDED_VIA = "Sdlc-LandedVia"
    # The trailers a new `Close` for a moved base works out again; every other one is the first's, whose
    # numbers were measured when the change was proposed.
    REMADE = ("Sdlc-Base", "Sdlc-Fixes", "Sdlc-Origin", LANDED_VIA)


    def _through_pr(c: _Close) -> bool:
        """Whether this close goes through a pull request: a change already proposed always does,
        whatever the key says now; else `[git] land` as the base branch held it before this change,
        read from its commit, so a change that turns the key on still lands here. A value close doesn't
        know, or `--unrecorded` with nothing proposed, is a refusal, and says so by going this way."""
        main, branch, trunk = c.main, c.branch, c.cfg["git"]["base"]
        c.entry = sdlc.proposals(main).get(branch)
        if c.entry is not None:
            return True
        if c.tidy:
            c.report["refusals"].append(
                f"--unrecorded: {branch} has no pull request recorded, so close it without the flag"
            )
            return True
        if c.kind != "shipped" or sdlc.trunk_refusal(main, trunk, c.cfg["git"]["base_source"]):
            return False
        landed = sdlc._git(main, "merge-base", "--is-ancestor", branch, trunk) is not None
        at = sdlc._config_at(main, sdlc.BASE_REF + branch if landed else trunk)
        land = at["git"]["land"] if at else "local"
        if land == "local":
            return False
        if land not in sdlc.LAND_MODES:
            c.report["refusals"].append(
                f"[git] land is {land!r} on {trunk}, and close knows only "
                f"{' and '.join(sdlc.LAND_MODES)}: set one, commit it, and close again"
            )
        elif landed:
            c.report["refusals"].append(
                f"{branch} is already on {trunk} with no pull request recorded, so there is nothing "
                'to propose: set [git] land = "local" on it to record the change here'
            )
        return True


    def _close_pr(c: _Close) -> int:
        """Take the change one step further through its pull request, or with `--check` say what that
        step is and ask its question, writing nothing, not even a fetch.

        One run: refuse what this checkout or the tracker can't do, read the pull request, fetch the
        base branch, and act on `run_records.proposal_state()`: none or `stale` proposes the change
        (`_propose()`), `proposed` waits (`_wait()`), `merged` finishes (`_finish()`), `closed` says the
        two ways on (`_say_closed()`). A dropped change withdraws its pull request first
        (`_close_dropped()`). Every stop is safe to run again: the record says how far it got, and the
        remote and GitHub are read before they are written."""
        if c.report["refusals"]:
            return _emit(c.report, 1)
        if c.kind == "dropped":
            return _close_dropped(c)
        if not _checkout_refusals(c):
            c.report["refusals"] += _tracker_refusals(c)
        if c.report["refusals"] or (why := _read_proposal(c)):
            return _refuse(c, *([] if c.report["refusals"] else [why]))
        # What `--check` could show, read before the fetch: a deploy or a cleanup this run finds after
        # it that no question named is refused, and the next question names it.
        c.shown = _plans(c)
        if why := _read_base(c):
            return _refuse(c, why)
        entry = c.entry or {}
        commit = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}")
        moved = (c.tip, commit) != (entry.get("base"), entry.get("commit")) or _unfinished(entry)
        said = (c.answer or {}).get("state")
        c.state = sdlc.run_records.proposal_state(c.entry, said, moved)
        c.report.update(state=c.state, land="pr")
        if c.answer:
            c.report["pr"] = {k: v for k, v in c.answer.items() if k not in ("state", "head", "sha")}
        if c.tidy and c.state != "merged":
            return _refuse(c, f"--unrecorded: {c.branch}'s pull request is {c.state}, not merged")
        if c.check_only:
            return _check_pr(c)
        table = sdlc.run_records.PROPOSAL_LIFECYCLE
        if c.state is None or c.state in table["refreshes"]:
            return _propose(c)
        if c.state in table["finishes"]:
            return _finish(c)
        return _wait(c) if c.state == "proposed" else _say_closed(c)


    def _refuse(c: _Close, *why: str) -> int:
        """Close's report with each `why` refused, and exit 1."""
        c.report["refusals"] += why
        return _emit(c.report, 1)


    def _unfinished(entry: dict) -> bool:
        """Whether a proposal's last run stopped before its branch was pushed or its text sent."""
        return (entry.get("pushed"), entry.get("told")) != (entry.get("close"), entry.get("commit"))


    def _number(c: _Close) -> str:
        return c.branch.split("-")[0]


    # ------------------------------------------------ what it reads


    def _tracker_refusals(c: _Close) -> list[str]:
        """What this repo lacks for a pull request, read here alone: a tracker with both methods, the
        change's number from it, and a remote. Sets `c.remote`."""
        c.remote = c.cfg["release"]["remote"]
        target = c.cfg["archive"]["target"]
        found = sdlc.tracker(c.main, c.cfg)
        if not (hasattr(found, "propose") and hasattr(found, "proposal")):
            return [f'[git] land = "pr" needs a tracker that opens pull requests, and '
                    f"archive.target {target!r} doesn't: set it to github, or land to local"]  # fmt: skip
        if c.unavailable:
            return [f"no pull request can be opened from here: {c.unavailable}"]
        if sdlc.ids_mode(c.main, c.cfg) != "github":
            return ['[git] land = "pr" needs changes numbered by GitHub\\'s issues, which its pull '
                    f"request closes, and archive.target {target!r} doesn't number them"]  # fmt: skip
        if sdlc._git(c.main, "remote", "get-url", c.remote) is None:
            return [f"no remote {c.remote!r} to push {c.branch} to: set release.remote"]
        return []


    def _ask_remote(main: Path, *args: str) -> subprocess.CompletedProcess:
        """A git command that reads the remote. Like `_push()`, it never asks: no terminal prompt and
        stdin closed, so a remote that wants a password fails at once."""
        return subprocess.run(
            ["git", "-C", str(main), *args], capture_output=True, encoding="utf-8", errors="replace",
            stdin=subprocess.DEVNULL, env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),
        )  # fmt: skip


    def _remote_tip(c: _Close, branch: str) -> tuple[str | None, str | None]:
        """(the commit `branch` is at on the remote, or None with no such branch; why it can't be
        read)."""
        made = _ask_remote(c.main, "ls-remote", c.remote, f"refs/heads/{branch}")
        if made.returncode != 0:
            return None, f"couldn't read {branch} on {c.remote}: {made.stderr.strip()}"
        return (made.stdout.split() or [None])[0], None


    def _held_here(main: Path, *shas: str | None) -> bool:
        """Whether every one of `shas` is a commit this repo holds: `--check` never fetches one."""
        return all(s and sdlc._git(main, "cat-file", "-e", f"{s}^{{commit}}") is not None
                   for s in shas)  # fmt: skip


    def _read_proposal(c: _Close) -> str | None:
        """Read the change's pull request into `c.answer`: why it can't be, or None. Once close has
        begun to finish the change the record's own reading stands. A first run that stopped between
        opening the pull request and recording it finds it by the branch, and takes it as its own only
        when its head is the commit close pushed."""
        entry = c.entry or {}
        if entry.get("landed"):
            c.answer = dict(entry.get("seen") or {})
            return None
        ref = entry.get("number") or (c.branch if entry.get("pushed") else None)
        if ref is None:
            return None
        answer = sdlc.tracker(c.main, c.cfg).proposal(ref)
        if entry.get("number") is None:
            if answer["state"] == "unknown" or answer["head"] != entry["pushed"]:
                return None
            c.entry = {**entry, "number": answer["number"], "url": answer["url"]}
        elif answer["state"] == "unknown":
            return (
                f"couldn't read pull request #{ref}: {answer['why']}. Nothing was changed; close again "
                "once it can be read"
            )
        c.answer = answer
        return None


    def _read_base(c: _Close) -> str | None:
        """Set `c.tip`, the base branch's commit on the remote: why it can't be read, or None. A close
        fetches it into the remote-tracking ref; `--check` only asks."""
        if c.check_only:
            c.tip, why = _remote_tip(c, c.trunk)
            return why or (None if c.tip else f"{c.remote} has no {c.trunk}")
        ref = f"refs/remotes/{c.remote}/{c.trunk}"
        made = _ask_remote(c.main, "fetch", "-q", c.remote, f"+refs/heads/{c.trunk}:{ref}")
        if made.returncode != 0:
            return f"couldn't fetch {c.trunk} from {c.remote}: {made.stderr.strip()}"
        c.tip = sdlc._git(c.main, "rev-parse", "--verify", "-q", ref)
        return None if c.tip else f"{c.remote} has no {c.trunk}"


    def _landed_on(c: _Close) -> str | None:
        """The base branch's commit the merged change sits on, or None while this repo doesn't hold
        it: the one before the change's first commit, or before the one commit a wrong merge made."""
        sha = (c.answer or {}).get("sha")
        if not _held_here(c.main, sha):
            return None
        ours = sdlc._git(c.main, "show", "-s", "--format=%s", sha) == f"Close {c.branch}"
        back = int((c.entry or {}).get("commits") or 1) + 1 if ours else 1
        return sdlc._git(c.main, "rev-parse", "--verify", "-q", f"{sha}~{back}")


    def _plans(c: _Close) -> dict:
        """The deploy and the cleanup this change's landing runs, `{deploy, cleanup}`, each its plan
        or None, from the config on the base branch as it was before the change: where it merged, or,
        until it has, the newest base branch this repo holds."""
        merged = (c.answer or {}).get("state") == "merged"
        held = c.tip if _held_here(c.main, c.tip) else c.trunk
        at = sdlc._config_at(c.main, (_landed_on(c) if merged else None) or held)
        return {
            "deploy": _deploy_plan(at, c.cfg, _number(c)),
            "cleanup": _cleanup_plan(at, c.cfg, _number(c)),
        }


    def _commands(plans: dict) -> dict:
        """The commands `_plans()` runs, `{deploy, cleanup}`, each None when none runs: what a yes to
        the question covers, kept in the record's `approved`."""
        wipe = plans["cleanup"]
        return {
            "deploy": plans["deploy"]["command"] if plans["deploy"] else None,
            "cleanup": wipe["command"] if wipe and wipe["runs"] else None,
        }


    # ------------------------------------------------ what it refuses


    def _local_ahead(c: _Close) -> list[str]:
        """The refusal for commits the local base branch has and the remote lacks, listed with the
        ways on: close moves the base branch only to the remote's, and a pull request carries one
        change. Never a rebase, which would replay a `Drop` merge as the code it dropped."""
        since = c.tip if _held_here(c.main, c.tip) else f"refs/remotes/{c.remote}/{c.trunk}"
        ahead = (sdlc._git(c.main, "log", "--format=%h %s", f"{since}..{c.trunk}") or "").splitlines()
        if not ahead:
            return []
        return [
            f"{c.trunk} has {len(ahead)} commit{'s' if len(ahead) > 1 else ''} {c.remote} lacks, "
            f"which no pull request carries: {'; '.join(ahead)}. If {c.remote} accepts a push of "
            f"{c.trunk}, run /sdlc:publish. If it refuses one, or has moved too, set them aside, then "
            f"move {c.trunk} back: `git branch <name> {c.trunk}`, then `git reset --keep "
            f"{c.remote}/{c.trunk}`"
        ]


    def _foreign_commits(c: _Close) -> list[str]:
        """The refusal for a commit on the change's remote branch that close didn't push, listed; it
        also sets `c.remote_branch`, the one commit the push's lease names."""
        entry = c.entry or {}
        c.remote_branch, why = _remote_tip(c, c.branch)
        if why:
            return [why]
        sha = c.remote_branch
        if sha is None or sha in (entry.get("close"), entry.get("pushed")):
            return []
        if not c.check_only and not _held_here(c.main, sha):
            _ask_remote(c.main, "fetch", "-q", c.remote, f"refs/heads/{c.branch}")
        listed = ""
        if _held_here(c.main, sha):
            known = [s for s in (entry.get("pushed"), c.tip) if _held_here(c.main, s)]
            listed = sdlc._git(c.main, "log", "--format=%h %an: %s", sha, "--not", *known) or ""
        said = "; ".join(listed.splitlines()) or sha
        back = (f"git push --force-with-lease={c.branch}:{sha} {c.remote} "
                f"{entry['pushed']}:refs/heads/{c.branch}" if entry.get("pushed")
                else f"git push --force-with-lease={c.branch}:{sha} {c.remote} "
                f":refs/heads/{c.branch}")  # fmt: skip
        return [
            f"{c.branch} on {c.remote} holds commits close didn't push, which it never overwrites: "
            f"{said}. Bring what you want to keep into {c.tree} and ship it again, then take them off "
            f"{c.remote} yourself with `{back}`, and close again"
        ]


    def _proposal_refusals(c: _Close) -> list[str]:
        """Everything that stops the change from being proposed or brought up to date, read before any
        commit or push."""
        found = _local_ahead(c) + _foreign_commits(c)
        mirror = sdlc.tracker(c.main, c.cfg)
        allows = mirror.proposal(None)
        if allows["rebase"] is None:
            found.append(f"couldn't read how {c.remote} merges a pull request: {allows['why']}")
        elif not allows["rebase"]:
            found.append(
                "the repo doesn't allow rebase merging, the one way that keeps the change's commit and "
                'its `Close` apart: turn on "Allow rebase merging" in its settings on GitHub'
            )
        if c.entry is None and hasattr(mirror, "owns"):
            # Its number would close somebody else's issue as the pull request merged.
            change = {"id": _number(c), "name": c.branch, "slug": c.branch.partition("-")[2]}
            if why := mirror.owns(change):
                found.append(f"{c.branch} wasn't numbered from a GitHub issue ({why}): close it with "
                             '[git] land = "local"')  # fmt: skip
        found += _open_deploys(c)
        if others := _carries_others(c.main, c.branch, c.trunk):
            found.append(f"{c.branch} carries another change's commits ({', '.join(others)}): put it "
                         "back on its own before proposing it")  # fmt: skip
        found += _output_refusals(c)
        plan, renamed = _pr_register(c, c.tip if _held_here(c.main, c.tip) else c.trunk)
        c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
        if renamed:
            c.report["renumbered"] = renamed
        return found + [f"register: {r}" for r in plan["refusals"]]


    # ------------------------------------------------ the `Close` commit


    def _git_bytes(main: Path, *args: str, data: bytes | None = None, env: dict | None = None):
        """A git command whose blobs go in and come out as bytes, so no newline is translated."""
        return subprocess.run(
            ["git", "-C", str(main), *args], input=data, capture_output=True, env=sdlc.git_env(env)
        )


    def _pr_register(c: _Close, at: str) -> tuple[dict, dict[str, str]]:
        """`register_plan()` for the change on the register commit `at` holds, and the held entries it
        filed under another id, `{old: new}`: two proposals can each hold an id the other lands first,
        so one the register gives to another entry takes its day's next free one instead of a refusal,
        and what the change's own held entries say of it follows."""
        main, rel = c.main, sdlc.work_rel(c.main)
        shown = _git_bytes(main, "show", f"{at}:{rel}/{sdlc.INBOX}")
        register = shown.stdout.decode("utf-8") if shown.returncode == 0 else ""
        intent = sdlc._git(main, "show", f"{c.branch}:{rel}/{c.branch}/intent.md") or ""
        text = sdlc._git(main, "show", f"{c.branch}:{rel}/{c.branch}/{sdlc.ENTRIES}") or ""
        held = sdlc.held_entries(text)
        # What is left once the change's own are retired, since one of those ids may be filed again.
        lines = register_plan(register, intent, {**held, "ids": []})["text"].splitlines(keepends=True)
        spans = sdlc._entry_spans(lines)
        renamed: dict[str, str] = {}
        for i in held["ids"]:
            if i not in spans:
                continue
            s, e = spans[i]
            if "".join(lines[s:e]).rstrip("\\n") + "\\n" == held["chunks"].get(i, ""):
                continue  # this very entry, filed by an earlier run
            day = i.rsplit("-", 1)[0]
            taken = sum(old.rsplit("-", 1)[0] == day for old in renamed)
            renamed[i] = sdlc.next_entry_ids(main, day, taken + 1)[-1]
        if renamed:
            # One pass, so an id just given is never taken for one to replace.
            olds = re.compile(rf"(?<![\\w-])(?:{'|'.join(map(re.escape, renamed))})(?![\\w-])")
            chunks = {renamed.get(i, i): olds.sub(lambda m: renamed[m.group()], chunk)
                      for i, chunk in held["chunks"].items()}  # fmt: skip
            held = {**held, "ids": [renamed.get(i, i) for i in held["ids"]], "chunks": chunks}
        return register_plan(register, intent, held), renamed


    def _pr_tree(main: Path, commit: str, folder: str, reg: str, text: str) -> tuple[str, str | None]:
        """(the tree of `commit` without `folder` and with the register `reg` reading `text`, why not):
        built in an index of its own, so no checkout and no other session's index is touched."""
        with tempfile.TemporaryDirectory(prefix="sdlc-close-") as tmp:
            env = {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
            listed = _git_bytes(main, "ls-tree", "-r", "-z", "--name-only", commit, "--", folder)
            blob = _git_bytes(main, "hash-object", "-w", "--stdin", data=text.encode("utf-8"))
            sha = blob.stdout.decode("utf-8").strip()
            steps: list[tuple[list[str], bytes | None]] = [(["read-tree", commit], None)]
            steps.append((["update-index", "--force-remove", "-z", "--stdin"], listed.stdout))
            if text:
                steps.append((["update-index", "--add", "--cacheinfo", f"100644,{sha},{reg}"], None))
            steps.append((["write-tree"], None))
            made = blob
            for args, data in steps:
                made = _git_bytes(main, *args, data=data, env=env) if not made.returncode else made
            if made.returncode or listed.returncode:
                said = (listed if listed.returncode else made).stderr.decode("utf-8", "replace")
                return "", f"building its `Close` commit's files failed: {said.strip()}"
            return made.stdout.decode("utf-8").strip(), None


    def _kept_trailers(main: Path, close: str) -> list[str]:
        """An earlier `Close` commit's measured trailers, as it says them: every one of them but
        `REMADE`."""
        lines = (sdlc._git(main, "show", "-s", "--format=%B", close) or "").splitlines()
        return [
            line for line in lines
            if line.startswith("Sdlc-") and line.partition(":")[0] not in REMADE
        ]  # fmt: skip


    def _pr_commit(c: _Close, commit: str, again: bool) -> tuple[dict, str | None]:
        """(the record's `{commit, commits, base, close}` for the change at `commit` on `c.tip`, why
        not). Its `Close` commit is made on `commit` with the message, the register edits and the
        trailers a local close writes, and a last trailer saying how many commits to count back past.
        With `again`, only the base moved: the numbers and the author date stay the first `Close`'s, the
        day the change was proposed. One a stopped run already made for the same two commits is used."""
        main, branch, entry = c.main, c.branch, c.entry or {}
        count = sdlc._git(main, "rev-list", "--count", f"{c.tip}..{commit}") or "0"
        made = {"commit": commit, "commits": int(count), "base": c.tip}
        if all(entry.get(k) == v for k, v in made.items()) and _held_here(main, entry.get("close")):
            return {**made, "close": entry["close"]}, None
        folder = f"{sdlc.work_rel(main)}/{branch}"
        reg = f"{sdlc.work_rel(main)}/{sdlc.INBOX}"
        plan, renamed = _pr_register(c, commit)
        if plan["refusals"]:
            return {}, "; ".join(plan["refusals"])
        c.report["register"] = {k: plan[k] for k in ("file", "retire", "gone")}
        if renamed:
            c.report["renumbered"] = renamed
        tree, why = _pr_tree(main, commit, folder, reg, plan["text"])
        if why:
            return {}, why
        dated = {}
        if again:
            c.captured[:] = _kept_trailers(main, entry["close"])
            dated = {"GIT_AUTHOR_DATE": sdlc._git(main, "show", "-s", "--format=%aI", entry["close"])}
        else:
            _step_measure(c)
        fixes = fix_trailers(main, branch)
        if fixes:
            c.report["fixes"] = fixes
        trailers = [*c.captured, f"{sdlc.BASE_KEY}: {c.tip}", *fixes, *origin_trailer(main, branch),
                    f"{LANDED_VIA}: way=pr commits={count}"]  # fmt: skip
        # Never a sha: GitHub gives every commit it rebases a new one.
        said = "Its artifacts are in the commit before it."
        for old, new in renamed.items():
            said += f"\\nFiled {old} as {new}: the register had given {old} to another entry."
        message = _close_message(branch, said, None, trailers)
        done = _git_bytes(main, "commit-tree", tree, "-p", commit, *message, env=dated)
        if done.returncode:
            return {}, f"git commit-tree failed: {done.stderr.decode('utf-8', 'replace').strip()}"
        return {**made, "close": done.stdout.decode("utf-8").strip()}, None


    def _same_change(main: Path, old: tuple[str, str], new: tuple[str, str]) -> bool:
        """Whether two `(base, tip)` spans hold the same change: the same commits, by author, date and
        message, with the same lines added and removed. A rebase onto a moved base keeps all of that;
        shipping again changes some of it. Read from the commits, so a close that stopped between its
        rebase and its record still knows. A span that can't be read is another change, never the same."""

        def told(span: tuple[str, str]) -> str | None:
            log = sdlc._git(
                main, "log", "--reverse", "--no-color", "--no-ext-diff", "--no-textconv", "--no-renames",
                "--binary", "--full-index", "-p", "-U0", "--format=%an%n%ae%n%aI%n%B", "..".join(span),
            )  # fmt: skip
            # Where a hunk sits and which blob it came from move with the base; what it says doesn't.
            return log and re.sub(r"^(?:@@ .*|index [0-9a-f]+\\.\\.[0-9a-f]+.*)$", "", log, flags=re.M)

        first = told(old)
        return first is not None and first != "" and first == told(new)


    def _shipped_again(c: _Close) -> bool:
        """Whether the change's branch holds another change than the one proposed: it was shipped
        again since, or was never proposed."""
        entry = c.entry or {}
        if not entry.get("commit"):
            return True
        tip = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}") or ""
        if tip == entry["commit"]:
            return False
        if not _held_here(c.main, entry["commit"], entry["base"]):
            return True
        since = sdlc._git(c.main, "merge-base", tip, c.tip) if _held_here(c.main, c.tip) else None
        since = since or sdlc._git(c.main, "merge-base", tip, c.trunk) or ""
        return not _same_change(c.main, (entry["base"], entry["commit"]), (since, tip))


    # ------------------------------------------------ the pull request's text


    def _pr_text(c: _Close) -> tuple[str, str]:
        """The pull request's (title, body), from the change's own commit: the issues it closes first,
        where no unclosed fence or comment below can hide them, then the intent, then what ship's
        review found. Cut by line at GitHub's limit, naming the folder that holds the rest."""
        main, branch = c.main, c.branch
        folder = f"{sdlc.work_rel(main)}/{branch}"
        text = sdlc._git(main, "show", f"{branch}:{folder}/intent.md") or ""
        intent = sdlc._body_of(text).strip()
        heading = next((ln[2:] for ln in intent.splitlines() if ln.startswith("# ")), branch)
        title = sdlc.TITLE_ID_RE.sub("", heading.strip()) or branch
        issues = [int(_number(c)), *(int(n) for n in sdlc.frontmatter_list(text, "closes") or []
                                     if n.isdigit())]  # fmt: skip
        closes = "\\n".join(f"Closes #{n}" for n in dict.fromkeys(issues))
        intent = re.sub(rf"\\A# {re.escape(heading)}\\n+", "", intent)
        found = sdlc._git(main, "show", f"{branch}:{folder}/{sdlc.FINDINGS}")
        entries = sdlc._findings_from_text(found)[0] if found else []
        listed = [f"- {e['id']} ({e['rank']}, {e['pass']}): {e['title']} — {e['disposition']}"
                  for e in entries]  # fmt: skip
        review = "\\n".join(listed) or "No findings recorded."
        return title, _fitted(f"{closes}\\n\\n{intent}\\n\\n## Review\\n\\n{review}\\n", folder)


    def _fitted(body: str, folder: str) -> str:
        """`body` whole, or its lines up to GitHub's limit, any fence left open closed, and a line
        naming `folder`, which holds the rest."""
        if len(body) <= sdlc.ISSUE_LIMIT:
            return body
        closing = f"\\n\\n*Too long for GitHub: the rest is in `{folder}/` on this branch.*\\n"
        kept: list[str] = []
        room, fence = sdlc.ISSUE_LIMIT - len(closing) - 8, None
        for line in body.splitlines():
            # One line can be over the limit by itself.
            if len(line) + 1 > room:
                kept += [line[:room]] if not kept else []
                break
            room -= len(line) + 1
            kept.append(line)
            if mark := sdlc.FENCE_RE.match(line):
                fence = None if fence else mark.group(1)
        return "\\n".join([*kept, *([fence] if fence else [])]) + closing


    # ------------------------------------------------ proposing, and bringing one up to date


    def _push_change(
        main: Path, remote: str, branch: str, sha: str, expected: str | None, trunk: str
    ) -> str | None:
        """Push the change's own commit `sha` to its own branch on the remote; why not, or None. The
        plugin's only forced push, and only this far: with a lease naming the exact commit expected
        there (`expected`, None for no branch yet), so a commit anyone else pushed since is refused and
        never lost, and never the base branch or a branch that isn't a change's. Like `_push()`, it
        never asks for a password."""
        if branch == trunk or not sdlc.DIR_RE.match(branch):
            return f"{branch} isn't a change's own branch: close pushes nothing else this way"
        ref = f"refs/heads/{branch}"
        made = subprocess.run(
            ["git", "-C", str(main), "push", "-q", f"--force-with-lease={ref}:{expected or ''}",
             remote, f"{sha}:{ref}"],
            capture_output=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL,
            env=sdlc.git_env({"GIT_TERMINAL_PROMPT": "0"}),
        )  # fmt: skip
        if made.returncode == 0:
            return None
        return made.stderr.strip() or made.stdout.strip() or f"exited {made.returncode}"


    def _save(c: _Close, **more) -> str | None:
        """Set the change's entry in `sdlc.PROPOSALS`, `c.entry` with `more` laid on: why not, or
        None. Under `_main_lock()`, by temp file and replace, so no reader sees half of it and no two
        closes lose each other's."""
        common = sdlc.git_common_dir(c.main)
        c.entry = {**(c.entry or {}), **more}
        if common is None:
            return "no git common dir to keep the proposal in"
        try:
            with _main_lock(c.main):
                data = {**sdlc.proposals(c.main), c.branch: c.entry}
                sdlc._replace_json(common, common / sdlc.PROPOSALS, data)
        except OSError as e:
            return f"the proposal couldn't be recorded: {e}"
        return None


    def _forget_proposal(c: _Close) -> None:
        """Take the change's entry out of `sdlc.PROPOSALS`, its file with the last one, and its ref: a
        failure is said, never refused, since the change is over. A change merged in the wrong shape
        keeps its ref, the one place left that holds its artifacts."""
        common = sdlc.git_common_dir(c.main)
        try:
            with _main_lock(c.main):
                data = {k: v for k, v in sdlc.proposals(c.main).items() if k != c.branch}
                if data:
                    sdlc._replace_json(common, common / sdlc.PROPOSALS, data)
                elif common:
                    (common / sdlc.PROPOSALS).unlink(missing_ok=True)
        except OSError as e:
            c.report["proposal_left"] = f"its record couldn't be removed: {e}"
        ref = sdlc.PROPOSED_REF + c.branch
        if c.tidy:
            c.report["artifacts_kept"] = ref
        elif sdlc._git(c.main, "rev-parse", "--verify", "-q", ref):
            sdlc._git(c.main, "update-ref", "-d", ref)


    def _seen(answer: dict, **more) -> dict:
        """The tracker's `answer` as the record keeps it, with when it was read."""
        return {**answer, "at": sdlc._checked_now(), **more}


    def _move_base(c: _Close) -> str | None:
        """Fast-forward the local base branch to the remote's: why not, or None. Under the lock, as
        every write to it."""
        with _main_lock(c.main):
            if sdlc._git(c.main, "rev-parse", c.trunk) == c.tip:
                return None
            return sdlc._git_err(c.main, "merge", "--ff-only", "-q", c.tip)


    def _rebased(c: _Close) -> tuple[str, str | None]:
        """(the change's commit on top of the base branch, why not): rebased in its own worktree when
        the base has moved, as `cmd_base()` does it, and put back when it conflicts or when nothing of
        it is left to propose."""
        before = sdlc._git(c.tree, "rev-parse", "HEAD") or ""
        if sdlc._git(c.main, "merge-base", "--is-ancestor", c.tip, before) is not None:
            return before, None
        if err := sdlc._git_err(c.tree, "rebase", "-q", c.tip):
            sdlc._git_err(c.tree, "rebase", "--abort")
            if c.entry:
                _save(c, seen={**(c.entry.get("seen") or {}), "problem": "conflict"})
            return "", (
                f"rebasing {c.branch} onto {c.trunk} conflicts, so it was aborted and nothing was "
                f"pushed: {err}. Run /sdlc:ship {_number(c)} to resolve it, then /sdlc:close "
                f"{_number(c)} again"
            )
        after = sdlc._git(c.tree, "rev-parse", "HEAD") or ""
        if sdlc._git(c.main, "rev-list", "--count", f"{c.tip}..{after}") in (None, "0"):
            sdlc._git_err(c.tree, "reset", "--keep", before)
            return "", (
                f"every change {c.branch} makes is on {c.trunk} already, so there is nothing to "
                "propose; its branch was put back"
            )
        return after, None


    def _propose(c: _Close) -> int:
        """Push the change with its `Close` commit and open its pull request, or, when the base moved or
        it was shipped again, bring both up to date: the base branch fast-forwarded, the change
        rebased onto it, a new `Close` made, the branch pushed with its lease, then GitHub told. The
        record is written before the push and after each step past it, so a rerun picks up from any
        stop; the lock is held for the writes here, never across the push."""
        main, report = c.main, c.report
        if refusals := _proposal_refusals(c):
            return _refuse(c, *refusals)
        again = not _shipped_again(c)
        before = sdlc._git(main, "rev-parse", c.trunk)
        if err := _move_base(c):
            return _refuse(c, f"{c.trunk} couldn't be fast-forwarded to {c.remote}'s: {err}")
        if c.own_repo and _merged_scripts(main, before, c.trunk):
            return _handoff(main, [c.branch], "merged", report)
        with _main_lock(main):
            if err := _make_proposal(c, again):
                return _refuse(c, err)
        entry = c.entry
        if c.remote_branch != entry["close"]:
            err = _push_change(
                main, c.remote, c.branch, entry["close"], c.remote_branch, c.trunk
            )  # fmt: skip
            if err:
                arrived = _foreign_commits(c)
                return _refuse(c, f"pushing {c.branch} failed: {err}. Nothing is lost: close again "
                                  "once the cause is fixed", *arrived)  # fmt: skip
            report["done"].append("push branch")
        if err := _save(c, pushed=entry["close"]):
            return _refuse(c, err)
        return _tell_github(c)


    def _make_proposal(c: _Close, again: bool) -> str | None:
        """The change's commit on the base branch, its `Close` commit and the record of both, under
        `_main_lock()`: why not, or None."""
        # Read again under the lock: another close may have landed one since the refusals did.
        if held := _open_deploys(c):
            return "; ".join(held)
        old = (c.entry or {}).get("commit")
        commit, why = _rebased(c)
        if why:
            return why
        if err := _step_verify(c):
            return err
        sdlc._git(c.main, "update-ref", sdlc.BASE_REF + c.branch, c.tip)
        made, why = _pr_commit(c, commit, again)
        if why:
            return f"its Close commit wasn't made: {why}"
        if err := sdlc._git_err(c.main, "update-ref", sdlc.PROPOSED_REF + c.branch, made["close"]):
            return f"its Close commit couldn't be kept: {err}"
        told = (c.entry or {}).get("told")
        seen = {k: v for k, v in ((c.entry or {}).get("seen") or {}).items() if k != "problem"}
        c.report["done"].append("commit")
        # The text the pull request shows is still this change's when only its base moved.
        return _save(c, **made, approved=_commands(c.shown), seen=seen,
                     told=commit if again and told == old else told)  # fmt: skip


    def _tell_github(c: _Close) -> int:
        """Open or update the pull request for the branch just pushed, and record it: exit 0 once it is
        proposed, auto-merge or not."""
        entry, report = c.entry, c.report
        title, body = _pr_text(c)
        fresh = entry.get("told") != entry["commit"]
        said = sdlc.tracker(c.main, c.cfg).propose({
            "branch": c.branch, "base": c.trunk, "sha": entry["close"],
            "title": title if fresh else None, "body": body if fresh else None,
        })  # fmt: skip
        if said["error"]:
            return _refuse(c, f"{c.branch} is pushed, but its pull request isn't up to date: "
                              f"{said['error']}. Nothing is lost: close again")  # fmt: skip
        seen = {"state": "open", "head": entry["close"], "sha": None, "url": said["url"],
                "number": said["number"], "auto_merge": said["auto_merge"], "why": said["why"]}  # fmt: skip
        err = _save(c, number=said["number"], url=said["url"], told=entry["commit"], seen=_seen(seen))
        if err:
            return _refuse(c, err)
        report["done"].append("pull request")
        report.update(state="proposed", pr={**report.get("pr", {}), **{
            k: said[k] for k in ("number", "url", "auto_merge", "why")}})  # fmt: skip
        _say_next(c)
        return _emit(report, 0)


    BY_HAND_MERGE = "once it is approved and its checks pass, press *Rebase and merge* on GitHub"


    def _say_next(c: _Close) -> None:
        """What moves a proposed change on, in the report: GitHub by itself, or the person."""
        number = _number(c)
        if c.report["pr"].get("auto_merge"):
            c.report["next"] = f"GitHub merges it once the repo's rules pass; then /sdlc:close {number}"
        else:
            c.report["next"] = f"auto-merge is off: {BY_HAND_MERGE}, then /sdlc:close {number}"


    def _wait(c: _Close) -> int:
        """Say how the pull request stands, turning auto-merge on when it is off: never a failed close,
        since nothing here waits on close."""
        if why := _foreign_commits(c):
            return _refuse(c, *why)
        answer = dict(c.answer)
        if not answer["auto_merge"]:
            said = sdlc.tracker(c.main, c.cfg).propose({
                "branch": c.branch, "base": c.trunk, "sha": c.entry["close"], "title": None,
                "body": None,
            })  # fmt: skip
            answer.update(auto_merge=said["auto_merge"], why=said["error"] or said["why"])
            c.report["pr"].update(auto_merge=answer["auto_merge"], why=answer["why"])
        if err := _save(c, seen=_seen(answer), approved=_commands(c.shown)):
            return _refuse(c, err)
        _say_next(c)
        return _emit(c.report, 0)


    def _say_closed(c: _Close) -> int:
        """A pull request closed unmerged is the person's call: the two ways on, and nothing done."""
        if not c.check_only and (err := _save(c, seen=_seen(c.answer))):
            return _refuse(c, err)
        number, pr = _number(c), c.answer["number"]
        c.report["next"] = (
            f"#{pr} was closed without merging: /sdlc:drop {number} ends the change, or reopen #{pr} "
            f"on GitHub and /sdlc:close {number} again"
        )
        return _emit(c.report, 0)


    # ------------------------------------------------ once it has merged


    def _replayed(main: Path, commit: str, base: str, onto: str) -> tuple[str | None, str | None]:
        """(the tree `commit`, made on `base`, gives when it lands on `onto`, why git can't say): its
        own when the two are one, else git's merge of the two, which is what a rebase merge makes."""
        if base == onto:
            return sdlc._git(main, "rev-parse", f"{commit}^{{tree}}"), None
        made = _git_bytes(main, "merge-tree", "--write-tree", f"--merge-base={base}", onto, commit)
        if made.returncode not in (0, 1):
            said = made.stderr.decode("utf-8", "replace").strip().splitlines()[:1]
            return None, f"git merge-tree --write-tree, from git 2.40, failed: {''.join(said)}"
        tree = made.stdout.decode("utf-8", "replace").split("\\n", 1)[0].split("\\0", 1)[0]
        return (tree if made.returncode == 0 else None), None


    def _merged_shape(c: _Close, trees: bool = True) -> str | None:
        """What is wrong with how the change merged, or None: the base branch's own line must hold the
        change's commits and then its `Close`, each with one parent, the pull request's head must be
        the commit close pushed, and each merged commit's files the ones it proposed. Only then do
        release, the retrospective and the metrics find it. `trees` False leaves the files out, since
        working them out writes to git's object store."""
        main, entry, sha = c.main, c.entry, c.answer.get("sha")
        pr, count = f"#{entry['number']}", int(entry["commits"])
        if not _held_here(main, sha):
            return f"GitHub says {pr} merged as {sha}, which {c.remote}'s {c.trunk} doesn't hold"
        subject = sdlc._git(main, "show", "-s", "--format=%s", sha)
        rows = [row.split() for row in (sdlc._git(
            main, "rev-list", "--first-parent", "--parents", "-n", str(count + 1), sha
        ) or "").splitlines()]  # fmt: skip
        if len(rows[0]) > 2:
            return f"{pr} was merged with a merge commit ({sha[:10]} {subject!r})"
        if subject != f"Close {c.branch}":
            return f"{pr} was squashed into one commit ({sha[:10]} {subject!r})"
        if len(rows) != count + 1 or any(len(row) != 2 for row in rows):
            return f"{pr} merged without {c.branch}'s {count} commit(s) right before its Close"
        if c.answer["head"] != entry["pushed"]:
            return (f"{pr} merged with {c.answer['head'][:10]} as its head, not "
                    f"{entry['pushed'][:10]}, the commit close pushed")  # fmt: skip
        if sha not in (sdlc._git(main, "rev-list", "--first-parent", f"{sha}^..{c.tip}") or ""):
            return f"{sha[:10]} isn't on {c.trunk}'s own line"
        ours = (sdlc._git(main, "rev-list", "--reverse", f"{entry['base']}..{entry['close']}") or "")
        for mine, row in zip(ours.split(), reversed(rows), strict=True) if trees else ():
            tree, why = _replayed(main, mine, entry["base"], rows[-1][1])
            if why:
                return why
            if tree != sdlc._git(main, "rev-parse", f"{row[0]}^{{tree}}"):
                return f"{row[0][:10]} on {c.trunk} doesn't hold the files {mine[:10]} proposed"
        return None


    UNCOUNTED = "so release, the retrospective and the metrics won't count the change"


    def _finish(c: _Close) -> int:
        """Tidy up a change GitHub has merged: bring the base branch here to the remote's, check the
        shape it merged in, put the change's branch on its merged commit, then mirror it, open its
        deploy, and remove its worktree and branch as a local close does. It commits nothing, pushes
        nothing and forces nothing, and a rerun picks up where a stop left it."""
        if refusals := _local_ahead(c) + ([] if c.entry.get("landed") else _open_deploys(c)):
            return _refuse(c, *refusals)
        now = _plans(c)
        if _commands(now) != _commands(c.shown):
            return _refuse(
                c,
                f"{c.trunk} came with another deploy or cleanup than the last question named: close "
                "again, and it asks with the new one",
            )
        c.deploy, c.wipe = now["deploy"], now["cleanup"]
        c.report.update({k: v for k, v in now.items() if v})
        c.plan = {"on": False, "remote": c.remote, "branch": c.trunk,
                  "off_because": "GitHub has it already"}  # fmt: skip
        c.report["push"] = c.plan
        c.start = sdlc.BASE_REF + c.branch
        c.sha = sdlc._git(c.main, "rev-parse", "--short", c.branch) or "?"
        try:
            return _run_close_steps(c, _finish_steps(c))
        finally:
            _let_deploy_go(c)


    def _finish_steps(c: _Close) -> list[tuple[str, object]]:
        return [
            ("merge", _step_take_base),
            ("verify", _step_unrecorded if c.tidy else _step_shape),
            ("archive", _step_archive),
            ("record landing", _step_record_landing),
            ("remove worktree", _step_remove_worktree),
            ("delete branch", _step_delete_branch),
        ]


    def _step_take_base(c: _Close) -> str | None:
        if not c.entry.get("landed") and (held := _open_deploys(c)):
            return "; ".join(held)
        return _move_base(c)


    def _step_shape(c: _Close) -> str | None:
        number = _number(c)
        if why := _merged_shape(c):
            _save(c, seen=_seen(c.answer, problem="shape"))
            return (
                f"{why}, {UNCOUNTED}. Nothing here was removed. `sdlc.py close {number} --unrecorded` "
                "archives it and removes its worktree and branch, and says so on nothing else"
            )
        # The branch goes to the commits that landed, whose folder is the same: `branch -d` then finds
        # it on the base branch, and nothing is forced.
        commit = f"{c.answer['sha']}^"
        if err := sdlc._git_err(c.tree, "reset", "-q", "--keep", commit):
            return f"{c.branch} couldn't be moved to its merged commit: {err}"
        sdlc._git(c.main, "update-ref", c.start, _landed_on(c) or c.tip)
        c.sha = sdlc._git(c.main, "rev-parse", "--short", commit) or "?"
        return _step_verify(c)


    def _step_unrecorded(c: _Close) -> str | None:
        entry, sha = c.entry, c.answer.get("sha")
        if _merged_shape(c) is None:
            return f"it merged as it was proposed, so nothing is lost: /sdlc:close {_number(c)} alone"
        parent = _landed_on(c)
        if parent is None:
            return f"{sha} isn't here to compare with what was proposed"
        tree, why = _replayed(c.main, entry["close"], entry["base"], parent)
        if why:
            return why
        if tree != sdlc._git(c.main, "rev-parse", f"{sha}^{{tree}}"):
            return (
                f"what merged isn't what close proposed: read `git diff {entry['pushed'][:10]} "
                f"{sha[:10]}`, keep what you need, then remove {c.tree} and {c.branch} by hand"
            )
        c.report["unrecorded"] = f"its commits aren't on {c.trunk}'s line, {UNCOUNTED}"
        return None


    def _step_record_landing(c: _Close) -> str | None:
        # In the lock's one hold, the deploy first: a rerun that finds `landed` never writes it again,
        # and one that finds only the deploy's entry leaves that as it is (448 R8).
        if c.entry.get("landed"):
            return None
        if c.deploy and c.branch not in sdlc.deploy_record(c.main):
            _note_deploying(c)
        return _save(c, landed=c.answer["sha"], seen=_seen(c.answer))


    def _close_dropped(c: _Close) -> int:
        """Close a dropped change that has a pull request: withdraw it, with the drop's reason, then
        record the drop as `_close_here()` does. A merged one landed, so it is no drop."""
        c.unavailable or _read_proposal(c)  # an unreadable one is said below, with the rest
        entry = c.entry or {}
        said = (c.answer or {}).get("state") or ("unknown" if entry.get("number") else None)
        if c.unavailable or said == "unknown":
            why = c.unavailable or "GitHub couldn't be read"
            return _refuse(c, f"{c.branch}'s pull request can't be withdrawn: {why}. Close again")
        if said == "merged":
            return _refuse(c, f"#{entry['number']} merged, so {c.branch} landed and isn't a drop: undo "
                              f"it with `git reset --keep {entry['commit'][:10]}` in {c.tree}, then "
                              f"/sdlc:close {_number(c)}")  # fmt: skip
        c.state = said
        c.report.update(state=sdlc.run_records.proposal_state(entry, said, False), land="pr")
        if c.check_only:
            c.report.update(asks=True, question=_question(c, "drop"))
        elif said != "closed" and _checkout_refusals(c) is False and not c.report["refusals"]:
            text = (c.folder / "intent.md").read_text(encoding="utf-8")
            reason = sdlc.first_paragraph(sdlc._body_of(text), sdlc.DROPPED)
            gone = sdlc.tracker(c.main, c.cfg).propose({
                "branch": c.branch, "base": c.trunk, "title": None, "body": None,
                "sha": entry.get("close"), "withdraw": f"{c.branch} was dropped: {reason}",
            })  # fmt: skip
            if gone["error"]:
                return _refuse(c, f"its pull request wasn't withdrawn: {gone['error']}. Close again")
            c.report["done"].append("withdraw pull request")
        c.report["refusals"] = []  # `_close_here()` finds every one again
        return _close_here(c)


    # ------------------------------------------------ the question


    def _question(c: _Close, kind: str) -> str:
        """The question close's WAIT asks for this run, word for word: everything the run does, and,
        while the change isn't merged, everything a later run does without asking again."""
        b, base, remote, n = c.branch, c.trunk or c.cfg["git"]["base"], c.remote, _number(c)
        pr = f"#{(c.entry or {}).get('number')}"
        tidy = "archive it to its GitHub issue, remove its worktree and delete its branch"
        later = (
            f"then, on a later /sdlc:close {n}, bring that branch up to date with a leased push if "
            f"{base} has moved, or, once merged, fast-forward {base}, {tidy}"
        )
        asked = {
            "propose": (
                f'Propose {b}: push its branch with its "Close {b}" commit to {remote} and open a pull '
                f"request into {base}, which GitHub merges by rebase once its rules pass; {later}"
            ),
            "again": (
                f"Propose {b} again: push what was shipped since to its branch on {remote} with a "
                f"lease and update {pr}, which GitHub merges by rebase once its rules pass; {later}"
            ),
            "wait": f"Keep {b} waiting on {pr}; {later}",
            "finish": f"Finish {b}, merged as {pr}: fast-forward {base} to {remote}'s, {tidy}",
            "unrecorded": (
                f'Finish {b} without its record: {pr} merged without its own "Close {b}" commit, '
                f"{UNCOUNTED}. Fast-forward {base} to {remote}'s, {tidy}"
            ),
            "drop": (
                f"Close dropped {b}: withdraw {pr if pr != '#None' else 'any pull request it has'}, "
                f"archive it to its GitHub issue and close it as not planned, record a "
                f'"Drop {b}" commit on {base} that changes no files, then remove its worktree and '
                "delete its branch"
            ),
        }[kind]
        if kind == "drop":
            push = _push_plan(c.main, c.cfg, "close")
            asked += f", then push {base} to {push['remote']}" if push["on"] else ""
            wipe = _cleanup_plan(c.cfg, c.cfg, n)
            ran = {"deploy": None, "cleanup": wipe["command"] if wipe and wipe["runs"] else None}
        else:
            ran = _commands(c.shown)
        if ran["deploy"]:
            asked += f", then run its deploy {ran['deploy']} from the main checkout"
        if ran["cleanup"]:
            asked += f", then run {ran['cleanup']}"
        return f"{asked}? (yes / no)"


    def _covered(c: _Close, again: bool) -> bool:
        """Whether the yes that proposed the change covers this run whole: the same change, with the
        deploy and the cleanup that yes named. `--unrecorded` is always a question of its own."""
        entry = c.entry or {}
        return (
            not c.tidy
            and sdlc.proposals(c.main).get(c.branch, {}).get("number") is not None
            and entry.get("approved") == _commands(c.shown)
            and (again or c.state != "stale")
        )


    def _check_pr(c: _Close) -> int:
        """`--check` for a change that lands through a pull request: every refusal the run would give
        that can be read without a fetch, then its question, whether it needs asking (`asks`), and the
        question's preview."""
        report, table = c.report, sdlc.run_records.PROPOSAL_LIFECYCLE
        if c.state == "closed":
            report["asks"] = False
            return _say_closed(c)
        proposing = c.state is None or c.state in table["refreshes"]
        again = not _shipped_again(c)
        if proposing:
            report["refusals"] += _proposal_refusals(c)
            kind = "again" if c.state else "propose"
            names = ["commit", "push branch", "pull request"]
        elif c.state == "proposed":
            report["refusals"] += _foreign_commits(c)
            kind, names = "wait", []
            _say_next(c)
        else:
            report["refusals"] += _local_ahead(c)
            report["refusals"] += [] if c.entry.get("landed") else _open_deploys(c)
            held = _held_here(c.main, c.tip, c.answer.get("sha"))
            wrong = _merged_shape(c, trees=False) if held else None
            if wrong and not c.tidy:
                report["refusals"].append(f"{wrong}, {UNCOUNTED}. `sdlc.py close {_number(c)} "
                                          "--unrecorded` finishes it")  # fmt: skip
            kind = "unrecorded" if c.tidy else "finish"
            names = [name for name, _ in _finish_steps(c)]
        ran = _commands(c.shown)
        if not proposing and c.state != "proposed":
            names += [name for name, command in ran.items() if command]
        report.update({k: v for k, v in c.shown.items() if v})
        report["skipped"] = [f"{name} (--check)" for name in names]
        if report["refusals"]:
            return _emit(report, 1)
        lines = []
        if proposing:
            title, body = _pr_text(c)
            report["pr"] = {**report.get("pr", {}), "title": title, "body": body}
            lines = [title, "", *body.splitlines()]
        if c.state != "proposed" and sdlc._git(c.main, "rev-parse", c.trunk) != c.tip:
            lines = [*_base_moves(c), *([""] if lines else []), *lines]
        report["asks"] = not _covered(c, again)
        if report["asks"]:
            report["question"] = _question(c, kind)
            report["preview"] = sdlc._preview_cut("\\n".join(lines) or report.get("next", ""), None)
        return _emit(report, 0)


    def _base_moves(c: _Close) -> list[str]:
        """What bringing the local base branch to the remote's does here, for the preview: that it
        moves, and each file the move deletes from the main checkout's disk."""
        if not _held_here(c.main, c.tip):
            c.report["deletes"] = {"unknown": f"{c.remote}'s {c.trunk} isn't fetched yet"}
            return [f"{c.trunk} moves to {c.remote}'s {c.tip[:10]}, not fetched yet, so what that "
                    "deletes from the main checkout can't be listed."]  # fmt: skip
        c.report["deletes"] = gone = _ff_deletions(c.main, c.tree, c.trunk, c.tip)
        said = [f"{c.trunk} moves to {c.remote}'s {c.tip[:10]}."]
        for key, why in (("ignored", "now ignored"), ("other", "removed")):
            said += [f"Deleted from the main checkout ({why}): {p}" for p in gone.get(key, [])]
        return said
    '''
    r("import subprocess\nimport sys\nimport threading\n","import subprocess\nimport sys\nimport tempfile\nimport threading\n")
    p.write_text(s,encoding="utf-8")
    p=Path("scripts/sdlc.py"); s=p.read_text(encoding="utf-8")
    r('''    arg("--check", action="store_true", help="preconditions only, write nothing"),
    )
    def cli_close(root: Path, home: Path, args) -> int:
        return closing.cmd_close(root, args.id, args.check)
    ''','''    arg("--check", action="store_true", help="preconditions only, write nothing"),
        arg(
            "--unrecorded",
            action="store_true",
            help="finish a change its pull request merged in another shape, which nothing counts",
        ),
    )
    def cli_close(root: Path, home: Path, args) -> int:
        return closing.cmd_close(root, args.id, args.check, args.unrecorded)
    ''')
    p.write_text(s,encoding="utf-8")
    EOF
    uv run --group dev ruff format scripts tests/test_pull_request.py tests/conftest.py; uv run --group dev ruff check scripts tests/test_pull_request.py; uv run --group dev pytest -q tests/test_push.py tests/test_adoption.py tests/test_archive.py tests/test_deploy.py tests/test_cleanup.py tests/test_modules.py 2>&1 | tail -15
Exit: 0
Output:
       |

    Found 7 errors.
    [*] 2 fixable with `--fix`.
    E         Omitting 16 identical items, use -vv to show
    E         Left contains 3 more items:
    E         {('closing.py', '_ask_remote'): [('git_env', "{'GIT_TERMINAL_PROMPT': '0'}"),
    E                                          ('run',
    E                                           "sdlc.git_env({'GIT_TERMINAL_PROMPT': "
    E                                           "'0'})")],...
    E
    E         ...Full output truncated (7 lines hidden), use '-vv' to show

    tests/test_modules.py:1747: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]
    FAILED tests/test_modules.py::test_each_git_call_keeps_its_overrides - Assert...
    FAILED tests/test_modules.py::test_each_override_is_passed_where_it_is_set - ...
    3 failed, 491 passed in 251.61s (0:04:11)
    [This command modified 2 files you've previously read: scripts/sdlc.py, scripts/closing.py. Call Read before editing.]

### Call 80

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "line_between_script or overrides or override_is" -vv 2>&1 | grep -E "^E" | head -60; grep -n "GIT_TERMINAL_PROMPT" tests/test_modules.py; sed -n 1655,1700p tests/test_modules.py
Exit: 0
Output:
    def _passed(fn: ast.FunctionDef) -> list[tuple[str, ast.expr]]:
        """`GIT_PASSED`'s rows in `fn`, nested functions included, each with its expression."""
        rows = []
        for node in ast.walk(fn):
            if not isinstance(node, ast.Call):
                continue
            name = getattr(node.func, "id", None) or getattr(node.func, "attr", None)
            env = next((k.value for k in node.keywords if k.arg == "env"), None)
            if name in GIT_PASSED_AT and len(node.args) > GIT_PASSED_AT[name]:
                env = node.args[GIT_PASSED_AT[name]]
            if name == "git_env" and node.args:
                env = node.args[0]
            if name == "run":
                # Only a git call with overrides: `git_env(<something>)`, never a bare `git_env()`.
                called = getattr(env, "func", None)
                if (getattr(called, "id", None) or getattr(called, "attr", None)) != "git_env":
                    continue
                if not (env.args or env.keywords):
                    continue

### Call 81

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("scripts/closing.py",[
    ('''                f"archive.target {target!r} doesn't: set it to github, or land to local"]  # fmt: skip
    ''','''                f"archive.target {target!r} doesn't: set that to github, or land to local"
                    ]  # fmt: skip
    '''),
    ('''    rebase and its record still knows. A span that can't be read is another change, never the same."""
    ''','''    rebase and its record still knows. A span that can't be read is another change, never this."""
    '''),
    ('''            main, "log", "--reverse", "--no-color", "--no-ext-diff", "--no-textconv", "--no-renames",
                "--binary", "--full-index", "-p", "-U0", "--format=%an%n%ae%n%aI%n%B", "..".join(span),
    ''','''            main, "log", "--reverse", "--no-color", "--no-ext-diff", "--no-textconv",
                "--no-renames", "--binary", "--full-index", "-p", "-U0",
                "--format=%an%n%ae%n%aI%n%B", "..".join(span),
    '''),
    ('''            "number": said["number"], "auto_merge": said["auto_merge"], "why": said["why"]}  # fmt: skip
    ''','''            "number": said["number"], "auto_merge": said["auto_merge"],
                "why": said["why"]}  # fmt: skip
    '''),
    ('''        dated = {"GIT_AUTHOR_DATE": sdlc._git(main, "show", "-s", "--format=%aI", entry["close"])}
    ''','''        proposed = sdlc._git(main, "show", "-s", "--format=%aI", entry["close"]) or ""
            dated = {"GIT_AUTHOR_DATE": proposed}
    '''),
    ])
    edit("scripts/run_records.py",[('''# `sdlc.py`'s `PROPOSALS`; `stale` is a proposal another change's landing, or a new ship of this one,
    # left behind.''','''# `sdlc.py`'s `PROPOSALS`; `stale` is a proposal another change's landing, or a new ship of this
    # one, left behind.''')])
    edit("tests/test_modules.py",[
    ('''    ("closing.py", "_push"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
    ''','''    ("closing.py", "_push"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
        # 527: a pull request's own reads and its one push, and its `Close` commit made off any index.
        ("closing.py", "_ask_remote"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
        ("closing.py", "_push_change"): ["{'GIT_TERMINAL_PROMPT': '0'}"],
        ("closing.py", "_pr_tree"): ["{'GIT_INDEX_FILE': str(Path(tmp) / 'index')}"],
        ("closing.py", "_pr_commit"): ["{'GIT_AUTHOR_DATE': proposed}"],
    '''),
    ('''    ("closing.py", "_push"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    ''','''    ("closing.py", "_push"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
        ("closing.py", "_ask_remote"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
        ("closing.py", "_push_change"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    '''),
    ])
    EOF
    sed -n 1580,1612p tests/test_modules.py; sed -n 1650,1662p tests/test_modules.py; sed -n 1722,1760p tests/test_modules.py
Exit: 0
Output:
                    bound = [
                        ast.unparse(n.value)
                        for n in ast.walk(fn)
                        if isinstance(n, ast.Assign)
                        and [ast.unparse(t) for t in n.targets] == [var]
                        and isinstance(n.value, ast.Dict)
                    ]
                    if var in params:
                        ok = fn.name in GIT_FORWARDERS | {"_git_env"} and not stores
                    else:
                        ok = len(stores) == 1 and bound and bound[0] in GIT_OVERRIDES.get(key, [])
                    if not ok or len(uses) - len(stores) != given:
                        loose.append(f"{path.name} {fn.name}: {var}")
        assert passed == {k: sorted(v) for k, v in GIT_PASSED.items()}, passed
        assert not loose, f"these pass an override that isn't bound once and only passed: {loose}"


    def test_one_env_builder() -> None:
        """293 R8: `child_env()` is the one builder of a host command's or agent's environment:
        `factory.py` defines it, and neither it nor a bound module defines `share_env` or

### Call 82

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("tests/test_modules.py",[
    ('''GIT_FORWARDERS = {"_git_env", "_go_on", "_git_run", "_rebase_settling"}
    ''','''GIT_FORWARDERS = {"_git_env", "_go_on", "_git_run", "_git_bytes", "_rebase_settling"}
    '''),
    ('''    ("closing.py", "_push_change"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
    ''','''    ("closing.py", "_push_change"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"],
        ("closing.py", "_git_bytes"): ["sdlc.git_env(env)"],
    '''),
    ('''    ("closing.py", "_push"): [
            ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
            ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
        ],
    ''','''    ("closing.py", "_push"): [
            ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
            ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
        ],
        ("closing.py", "_ask_remote"): [
            ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
            ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
        ],
        ("closing.py", "_push_change"): [
            ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
            ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
        ],
        ("closing.py", "_git_bytes"): [("git_env", "env"), ("run", "sdlc.git_env(env)")],
        ("closing.py", "_pr_tree"): [("_git_bytes", "env")],
        ("closing.py", "_pr_commit"): [("_git_bytes", "dated")],
    '''),
    ])
    # phase 3 tests
    p=Path("tests/test_pull_request.py"); s=p.read_text(encoding="utf-8")
    s+='''

    # ---------------------------------------------------------------- phase 3: proposing


    ENTRY = """## [{id}] {title} [nit]

    A nit held to close.

    Found in: 000-earlier
    """


    @pytest.fixture
    def remote(tmp_path, monkeypatch) -> Path:
        """The bare repo the fake `gh` reads an open pull request's head from."""
        monkeypatch.setenv("FAKE_GH_REMOTE", str(_bare(tmp_path)))
        return _bare(tmp_path)


    def _shipped(root: Path, slug: str = "thing", held: str = "", closes: str = "") -> tuple[Path, str]:
        """A change opened in its worktree, shipped and committed there, as /sdlc:ship leaves it, with
        `held` in its entries.md and `closes` on its intent."""
        assert sdlc.cmd_new(root, slug, 1, None, worktree=True) == 0
        branch = next(b for _, b in sdlc.worktrees(root) if b.endswith(f"-{slug}"))
        tree = root / ".claude" / "worktrees" / branch
        folder = tree / ".sdlc" / "work" / branch
        text = intents.written((folder / "intent.md").read_text(encoding="utf-8"))
        text = text.replace("impact:\\n", "impact: none\\n", 1)
        if closes:
            text = text.replace("origin:", f"closes: {closes}\\norigin:", 1)
        (folder / "intent.md").write_text(text, encoding="utf-8")
        if held:
            (folder / "entries.md").write_text(f"# Entries\\n\\n{held}", encoding="utf-8")
        assert sdlc.cmd_ship(root, branch[:3]) == 0
        (tree / f"{slug}.txt").write_text("the change\\n", encoding="utf-8")
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", f"ship {branch}")
        return tree, branch


    def _close(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
        monkeypatch.chdir(root)
        capsys.readouterr()
        code = sdlc.closing.cmd_close(root, ident, **flags)
        return code, json.loads(capsys.readouterr().out)


    def _refs(repo: Path) -> str:
        return _git(repo, "for-each-ref", "--format=%(refname) %(objectname)")


    def _record(root: Path) -> dict:
        path = root / ".git" / "sdlc-proposals.json"
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


    def _line(repo: Path, ref: str) -> list[str]:
        return _git(repo, "log", "--first-parent", "--format=%s", ref).splitlines()


    def test_the_first_run_proposes_the_change(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R7: the change's commit then its `Close` on its own remote branch, the folder gone, the
        register edited, the base branch where it was, one PR with auto-merge, and the record."""
        root = _repo(tmp_path)
        _, branch = _shipped(root, held=ENTRY.format(id="2026-12-01-1", title="Held"))
        before, tip = _git(remote, "rev-parse", "main"), _git(root, "rev-parse", branch)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed", out
        assert _line(remote, branch) == [f"Close {branch}", f"ship {branch}", "init"]
        assert _git(remote, "rev-parse", "main") == before == _git(root, "rev-parse", "main")
        files = _git(remote, "ls-tree", "-r", "--name-only", branch).splitlines()
        assert "thing.txt" in files and not [f for f in files if branch in f]
        register = _git(remote, "show", f"{branch}:.sdlc/work/inbox.md")
        assert register.startswith("# Register") and "[2026-12-01-1] Held" in register
        (pr,) = fake()["prs"]
        assert out["pr"]["url"] == pr["url"] and pr["autoMergeRequest"] == {"mergeMethod": "REBASE"}
        # The branch here stays at the change's own commit, so its folder is still found.
        assert _git(root, "rev-parse", branch) == tip
        entry = _record(root)[branch]
        assert entry["number"] == pr["number"] and entry["commit"] == tip and entry["commits"] == 1
        assert entry["pushed"] == entry["close"] == _git(remote, "rev-parse", branch)
        assert _git(root, "rev-parse", f"refs/sdlc/proposed/{branch}") == entry["close"]
        assert _git(root, "status", "--porcelain") == ""


    def test_its_close_commit_says_what_a_local_one_does(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R8: every trailer a local close writes for the same change, then how it lands and how many
        commits it has; and never a sha in its body, which GitHub rewrites."""
        root = _repo(tmp_path)
        _, branch = _shipped(root)
        _close(root, "001", capsys, monkeypatch)
        message = _git(remote, "show", "-s", "--format=%B", branch)
        local = tmp_path / "local"
        local.mkdir()
        twin = _repo(local, GITHUB + "[git]\\npush = []\\n")
        fake.set(issues=[], prs=[])
        _shipped(twin)
        code, _ = _close(twin, "001", capsys, monkeypatch)
        ours = _git(twin, "show", "-s", "--format=%B", "main")
        assert code == 0

        def keys(text: str) -> list[str]:
            return [ln.partition(":")[0] for ln in text.splitlines() if ln.startswith("Sdlc-")]

        assert keys(message) == [*keys(ours), "Sdlc-LandedVia"]
        read = sdlc.metrics.parse_trailers(message)
        assert read["landedvia"] == {"way": "pr", "commits": 1}
        assert read["base"] == _git(root, "rev-parse", "main")
        body = message.split("Sdlc-")[0]
        assert "in the commit before it" in body and _git(root, "rev-parse", "--short", branch) not in body


    def test_the_pull_request_says_what_check_showed(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R9: the text sent is the text `--check` printed: the issues it closes, the intent, and the
        review's findings, naming no agent."""
        root = _repo(tmp_path)
        fake.set(issues=[])
        tree, branch = _shipped(root, closes="41, 42")
        found = tree / ".sdlc" / "work" / branch / "findings.md"
        found.write_text(
            "# Findings\\n\\n## F1. [should-fix] [quality] The name misleads\\n\\nEvidence: a.py:1\\n"
            "Class: only here\\nDisposition: fixed\\n",
            encoding="utf-8",
        )
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "--amend", "--no-edit")
        _, shown = _close(root, "001", capsys, monkeypatch, check_only=True)
        code, _ = _close(root, "001", capsys, monkeypatch)
        (pr,) = fake()["prs"]
        assert code == 0 and (pr["title"], pr["body"]) == (shown["pr"]["title"], shown["pr"]["body"])
        assert pr["title"] and not pr["title"].startswith("001")
        assert pr["body"].splitlines()[:3] == ["Closes #1", "Closes #41", "Closes #42"]
        assert "## Problem" in pr["body"] and "F1 (" in pr["body"] and "fixed" in pr["body"]
        said = (pr["title"] + pr["body"] + _git(remote, "log", "--format=%B", branch)).lower()
        assert "claude" not in said and "co-authored" not in said and "generated with" not in said


    def test_a_body_over_github_s_limit_is_cut(tmp_path) -> None:
        """R9: cut by line under the limit, an open fence closed, naming the folder with the rest."""
        body = "Closes #1\\n\\n```\\n" + "a long line of code\\n" * 5000
        cut = sdlc.closing._fitted(body, ".sdlc/work/001-thing")
        assert len(cut) <= sdlc.ISSUE_LIMIT < len(body)
        assert cut.startswith("Closes #1\\n") and "`.sdlc/work/001-thing/`" in cut
        assert cut.count("```") == 2
        assert sdlc.closing._fitted("short\\n", "x") == "short\\n"


    def _refused(root, capsys, monkeypatch, fake, *said: str) -> dict:
        """R10: a run refuses with each of `said`, and neither the remote nor the record changed."""
        bare = root.parent / "github.com" / "o" / "r.git"
        before = _refs(bare) if bare.exists() else ""
        for flags in ({"check_only": True}, {}):
            code, out = _close(root, "001", capsys, monkeypatch, **flags)
            told = " ".join(out["refusals"])
            assert code == 1 and all(s in told for s in said), (flags, out)
        assert (_refs(bare) if bare.exists() else "") == before
        assert _record(root) == {} and fake()["prs"] == []
        return out


    def test_a_tracker_with_no_pull_requests_is_named(tmp_path, fake, capsys, monkeypatch) -> None:
        """R6: the `command` tracker has neither method: refused before any write, by name."""
        config = \'[archive]\\ntarget = "command"\\ncommand = "true"\\n[git]\\nland = "pr"\\n\'
        root = _repo(tmp_path, config)
        _shipped(root)
        _refused(root, capsys, monkeypatch, fake, "'command'", "opens pull requests")


    def test_numbers_from_elsewhere_are_refused(tmp_path, fake, capsys, monkeypatch) -> None:
        """R10: a tracker that doesn't number changes, and a change numbered before GitHub did, whose
        `Closes #1` would close somebody else's issue."""
        root = _repo(tmp_path)
        _shipped(root)
        with monkeypatch.context() as m:
            m.setattr(sdlc._tracker_module("github").Tracker, "numbers", False)
            _refused(root, capsys, monkeypatch, fake, "numbered by GitHub")
        (issue,) = fake()["issues"]
        fake.set(issues=[{**issue, "body": "Somebody else's.", "labels": []}])
        _refused(root, capsys, monkeypatch, fake, "wasn't numbered from a GitHub issue")


    def test_no_remote_is_refused(tmp_path, fake, capsys, monkeypatch) -> None:
        """R10: `release.remote` names no remote here."""
        root = _repo(tmp_path, PR + \'[release]\\nremote = "upstream"\\n\')
        _shipped(root)
        _refused(root, capsys, monkeypatch, fake, "no remote 'upstream'")


    def test_a_repo_without_rebase_merge_is_refused(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R10: the repo's settings, and settings that can't be read, never guessed."""
        root = _repo(tmp_path)
        _shipped(root)
        fake.set(allows={"rebaseMergeAllowed": False})
        _refused(root, capsys, monkeypatch, fake, "Allow rebase merging")
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "settings")
        _refused(root, capsys, monkeypatch, fake, "couldn't read how origin merges")


    def test_commits_only_the_local_base_has_are_refused(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R10: each is listed, with both ways on, and never a rebase."""
        root = _repo(tmp_path)
        _shipped(root)
        _git(root, "commit", "-q", "--allow-empty", "-m", "File 2026-12-01-1")
        out = _refused(root, capsys, monkeypatch, fake, "File 2026-12-01-1", "/sdlc:publish",
                       "git reset --keep origin/main")  # fmt: skip
        assert "rebase" not in " ".join(out["refusals"])


    def test_another_change_s_open_deploy_is_refused(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R10: a deploy still open holds every landing."""
        root = _repo(tmp_path)
        _shipped(root)
        sdlc._write_deploy_record(root, "000-earlier", {"state": "stopped", "command": "x", "exit": 1})
        _refused(root, capsys, monkeypatch, fake, "000-earlier")


    def test_the_refusals_a_local_close_has_still_hold(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R10: a dirty worktree and main checkout, another change's commits, a missing artifact and a
        register that can't be written."""
        root = _repo(tmp_path)
        tree, branch = _shipped(root)
        (tree / "stray.txt").write_text("x\\n", encoding="utf-8")
        (root / ".gitignore").write_text(".claude/worktrees/\\nmore\\n", encoding="utf-8")
        _refused(root, capsys, monkeypatch, fake, "uncommitted or untracked", "uncommitted changes")
        (tree / "stray.txt").unlink()
        _git(root, "checkout", "-q", "--", ".gitignore")
        folder = tree / ".sdlc" / "work"
        (folder / "002-other").mkdir()
        (folder / "002-other" / "intent.md").write_text("x\\n", encoding="utf-8")
        (folder / branch / "entries.md").write_text("not an entry\\n", encoding="utf-8")
        intent = folder / branch / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("origin: self\\n", ""))
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "more")
        _refused(root, capsys, monkeypatch, fake, "carries another change's commits (002-other)",
                 "register:", "origin")  # fmt: skip


    def test_an_unshipped_change_is_refused(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R10: not shipped."""
        root = _repo(tmp_path)
        assert sdlc.cmd_new(root, "thing", 1, None, worktree=True) == 0
        _refused(root, capsys, monkeypatch, fake, "isn't shipped")
    '''
    p.write_text(s,encoding="utf-8")
    EOF
    uv run --group dev ruff format -q tests scripts; uv run --group dev ruff check scripts tests | tail -20; uv run --group dev pytest -q tests/test_pull_request.py 2>&1 | tail -80
Exit: 0
Output:
            )
            _git(tree, "add", "-A")
            _git(tree, "commit", "-q", "--amend", "--no-edit")
            _, shown = _close(root, "001", capsys, monkeypatch, check_only=True)
            code, _ = _close(root, "001", capsys, monkeypatch)
            (pr,) = fake()["prs"]
            assert code == 0 and (pr["title"], pr["body"]) == (shown["pr"]["title"], shown["pr"]["body"])
            assert pr["title"] and not pr["title"].startswith("001")
    >       assert pr["body"].splitlines()[:3] == ["Closes #1", "Closes #41", "Closes #42"]
    E       AssertionError: assert ['Closes #1',...dlc:spec` at'] == ['Closes #1',... 'Closes #42']
    E
    E         At index 1 diff: '' != 'Closes #41'
    E         Use -v to get more diff

    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:402: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_the_first_run_proposes_the_change - A...
    FAILED tests/test_pull_request.py::test_the_pull_request_says_what_check_showed
    2 failed, 33 passed in 17.25s
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 83

Command:
    sed -n 1,25p templates/intent.md; tail -12 .sdlc/work/inbox.md; grep -n "^HEADING_ENTRY\|def _heading_entry" -A14 scripts/sdlc.py | head -40; tail -14 <(uv run --group dev ruff check tests scripts)
Exit: 0
Output:
    2272-
    2273-def refs_in(text: str) -> list[str]:
    2274-    """The entries an `After:` or `Groups:` line names, in order: each quoted title, and each id
    2275-    written bare."""
    2276-    return [m.group(1) or m.group(2) for m in REF_RE.finditer(text)]
    2277-
    10 | import re
       |        ^^
    11 | import subprocess
    12 | from pathlib import Path
       |
    help: Remove unused import: `re`
       |
    9  | import json
       - import re
    10 | import subprocess
       |

    Found 2 errors.
    [*] 1 fixable with `--fix`.

### Call 84

Command:
    grep -n '"closes"' scripts/sdlc.py | head; grep -n "^def frontmatter_list" -A25 scripts/sdlc.py; grep -n "^ENTRY_RE" -A5 scripts/sdlc.py; grep -n "def closes_of\|def _closes" -A14 scripts/sdlc.py; uv run --group dev ruff check tests scripts | grep -- "-->" 
Exit: 0
Output:
    197-OLD_HEADING_RE = re.compile(r"^##\s*\[\d{4}-\d{2}-\d{2}(?:-\d+)?\]\s*\[[^\]]+\]\s*(.+)$")
    198-# The facts an entry holds as body lines, `Key: value`, read as text, the first of each kept. A
    199-# seed that waits on others has `After: "Some title", "Another"`, the titles quoted as a
    12161:def _closes_report(root: Path, path: Path) -> dict:
    12162-    """The issues change `path`'s `closes:` line names, with titles where the tracker answers,
    12163-    for `closes` and `preflight`."""
    12164-    home = main_root(root)
    12165-    cfg = load_config(home)[0]
    12166-    numbers = load_change(path, home).get("closes") or []
    12167-    out: dict = {"change": path.name, "closes": [{"number": n} for n in numbers]}
    12168-    found, why = _intake_tracker(home, cfg)
    12169-    if numbers and found is not None:
    12170-        out["closes"] = found.titles(numbers)
    12171-    elif numbers:
    12172-        out["unavailable"] = why
    12173-    return out
    12174-
    12175-
        --> scripts/run_records.py:1337:101
      --> tests/test_pull_request.py:10:8

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("tests/test_pull_request.py",[
    ('ENTRY = """## [{id}] {title} [nit]\n','ENTRY = """## [{id}] [nit] {title}\n'),
    ('"[2026-12-01-1] Held" in register','"[2026-12-01-1] [nit] Held" in register'),
    ('_shipped(root, closes="41, 42")','_shipped(root, closes="[41, 42]")'),
    ('''    assert "## Problem" in pr["body"]''','''    assert "Stage 1:" not in pr["body"], "the template's note is for the file's readers"
        assert "## Problem" in pr["body"]'''),
    ('import json\nimport re\n','import json\n'),
    ])
    edit("scripts/closing.py",[('''    intent = re.sub(rf"\\A# {re.escape(heading)}\\n+", "", intent)
    ''','''    # Without the heading, which is the title, and the template's note under it on the file itself.
        intent = re.sub(rf"\\A# {re.escape(heading)}\\n+(?:>.*\\n)*\\n*", "", intent)
    ''')])
    EOF
    sed -n 1335,1342p scripts/run_records.py
    uv run --group dev pytest -q tests/test_pull_request.py 2>&1 | tail -30
Exit: 0
Output:
                "Class: only here\nDisposition: fixed\n",
                encoding="utf-8",
            )
            _git(tree, "add", "-A")
            _git(tree, "commit", "-q", "--amend", "--no-edit")
            _, shown = _close(root, "001", capsys, monkeypatch, check_only=True)
            code, _ = _close(root, "001", capsys, monkeypatch)
            (pr,) = fake()["prs"]
            assert code == 0 and (pr["title"], pr["body"]) == (shown["pr"]["title"], shown["pr"]["body"])
            assert pr["title"] and not pr["title"].startswith("001")
            assert pr["body"].splitlines()[:3] == ["Closes #1", "Closes #41", "Closes #42"]
            assert "Stage 1:" not in pr["body"], "the template's note is for the file's readers"
    >       assert "## Problem" in pr["body"] and "F1 (" in pr["body"] and "fixed" in pr["body"]
    E       AssertionError: assert ('## Problem' in 'Closes #1\nCloses #41\nCloses #42\n\n## Problem\n\nWritten.\n\n## Outcome\n\nWritten.\n\n## Adds or removes\n\nWritte...raints\n\nWritten.\n\n## Open questions\n\nWritten.\n\n## Approach\n\nW

    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:403: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_pull_request.py::test_the_first_run_proposes_the_change - A...
    FAILED tests/test_pull_request.py::test_the_pull_request_says_what_check_showed
    2 failed, 33 passed in 18.28s

### Call 86

Command:
    grep -n "^FINDING_RANKS\|^FINDING_PASSES\|^FINDING_RE\|^DISPOSITIONS" -A6 scripts/sdlc.py; uv run --group dev pytest -q tests/test_pull_request.py -k first_run 2>&1 | grep "^E"; grep -n "def entry_problems" -A40 scripts/sdlc.py | grep -n "nit" 
Exit: 0
Output:
    1982:FINDING_RE = re.compile(r"^##\s+F(\d+)\.\s*\[([^\]]+)\]\s*\[([^\]]+)\]\s*(.+)$")
    1983:FINDING_RANKS = {"important": "important", "nit": "nit", "pre-existing": "preexisting"}
    1984:FINDING_PASSES = ("correctness", "contract", "cost", "context")
    1985-DISMISSALS = ("wrong", "intentional", "minor")
    1986-# `fix` is proposed for fixing before the commit, with a `Fix:` line saying the change; like `open`
    1987-# it can't be committed, so the trailer counts only the dispositions a landed change can hold.
    1988-COUNTED = ("fixed", "recorded", *DISMISSALS)
    1989:DISPOSITIONS = ("open", "fix", *COUNTED)
    1990-FINDING_KEYS = ("Evidence", "Class", "Disposition", "Reason", "By", "Fix")
    1991-# A deep diff's findings.md says, in its note, whether the fresh-context review ran.
    1992-FRESH_RE = re.compile(r"^>?\s*Fresh review:\s*(ran|skipped)\b,?\s*(.*)$")
    1993-# And, in this plugin's repo, whether a diff that reaches a skill with cases ran them.
    1994-CASES_RE = re.compile(r"^>?\s*Skill evals:\s*(ran|skipped)\b,?\s*(.*)$")
    1995-# And, for each of ship's passes that applies (`_passes_report()`), whether it ran: `ui` is said
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...t be one of med|low, got None: /sdlc:ship Step 4 — Present findings and the draft commit (Raise
    E       assert (1 == 0)
    2:2539-    """What's wrong with each of `entries`, by id, read by the readers `vet`, `nits` and `bugs`
    3:2540-    use (`_nit_problems()`, `_bug_problems()`, `priority_problems()`, `entry_issues()`), an id
    12:2549-        found = _nit_problems(e) if kind == "nit" else []

### Call 87

Command:
    grep -n "def _nit_problems" -A28 scripts/sdlc.py; grep -n "\[nit\]" -A8 .sdlc/work/inbox.md | head -14
Exit: 0
Output:
    2393-    """A nit's path is one of `paths`, or a folder holding one."""
    2394-    return any(p == q or q.startswith(p.rstrip("/") + "/") for p in nit["paths"] for q in paths)
    2395-
    2396-
    2397-def nits_summary(nits: list[dict], today: date) -> dict:
    2398-    """What retro weighs: how many are open, and per theme how many and how old the oldest is."""
    22:## [2026-12-22-8] [nit] the status skill should say a put-back change's Landing line is a wait while its patch round runs
    23-
    24-Left undone by 519-patch-round-lifecycle, filed as a nit when it landed: `skills/status/SKILL.md` still says a put-back change's Landing line is always `→ /sdlc-factory:land NNN`; while a patch round runs it is now the wait for that roun
    25-See .sdlc/work/519-patch-round-lifecycle/notes.md in its commit.
    26-
    27-Theme: docs
    28-Paths: skills/status/SKILL.md
    29-Cost: S
    30-Value: med
    --
    33:## [2026-12-22-9] [nit] the "… more" line gives only a count, so a cut seed the supervisor `judged` in scope, rather than the person `named`, isn't flagged in the dialog; say how many of the cut ones are judged, e.g.
    34-
    35-Raised by the security review of 520-autopilot-ranking-file-safe, round 1: plugins/factory/scripts/autopilot.py:551: the "… more" line gives only a count, so a cut seed the supervisor `judged` in scope, rather than the person `named`, is
    36-

### Call 88

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("scripts/run_records.py",[('''# `sdlc.py`'s `PROPOSALS`; `stale` is a proposal another change's landing, or a new ship of this
    # one, left behind. `None` is no pull request yet, so a first run that stopped before one is run again.
    ''','''# `sdlc.py`'s `PROPOSALS`; `stale` is a proposal another change's landing, or a new ship of this
    # one, left behind. `None` is no pull request yet, so a first run that stopped before one starts over.
    '''.replace("before one starts over","before that runs again"))])
    edit("tests/test_pull_request.py",[
    ('''A nit held to close.

    Found in: 000-earlier
    """''','''A nit held to close.

    Theme: docs
    Paths: docs/a.md
    Cost: S
    Value: low
    Raised by: 000-earlier (correctness)
    """'''),
    ("## F1. [should-fix] [quality] The name misleads","## F1. [nit] [correctness] The name misleads"),
    ])
    p=Path("tests/test_pull_request.py"); s=p.read_text(encoding="utf-8")
    s+='''

    def _teammate(tmp_path: Path, bare: Path, name: str = "theirs") -> Path:
        """Another clone of the remote, whose commits are somebody else's."""
        clone = tmp_path / name
        _git(tmp_path, "clone", "-q", str(bare), str(clone))
        return clone


    def _push_theirs(clone: Path, branch: str, files: dict[str, str], subject: str) -> str:
        """A commit of the teammate's on `branch`, pushed; its sha."""
        _git(clone, "fetch", "-q", "origin")
        _git(clone, "checkout", "-q", "-B", "work", f"origin/{branch}")
        for name, text in files.items():
            (clone / name).parent.mkdir(parents=True, exist_ok=True)
            (clone / name).write_text(text, encoding="utf-8")
        _git(clone, "add", "-A")
        _git(clone, "commit", "-q", "-m", subject)
        _git(clone, "push", "-q", "origin", f"work:{branch}")
        return _git(clone, "rev-parse", "work")


    def test_a_held_id_the_base_gives_away_is_filed_under_the_next(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R11: a teammate landed `-1` and `-3` first, so this change's own `-1` takes the day's next
        free id, its other entry's mention of it follows, and the report and the commit say both ids. A
        local close still refuses the clash."""
        root = _repo(tmp_path)
        first = ENTRY.format(id="2026-12-01-1", title="Mine")
        second = ENTRY.format(id="2026-12-01-2", title="After it").replace(
            "A nit held to close.", "Follows 2026-12-01-1, not 2026-12-01-10."
        )
        _, branch = _shipped(root, held=first + "\\n" + second)
        theirs = "".join(ENTRY.format(id=f"2026-12-01-{n}", title="Theirs") + "\\n" for n in (1, 3))
        clone = _teammate(tmp_path, remote)
        _push_theirs(clone, "main", {".sdlc/work/inbox.md": f"# Register\\n\\n{theirs}"}, "File")
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["renumbered"] == {"2026-12-01-1": "2026-12-01-4"}, out
        register = _git(remote, "show", f"{branch}:.sdlc/work/inbox.md")
        heads = [ln for ln in register.splitlines() if ln.startswith("## ")]
        assert heads == [
            "## [2026-12-01-1] [nit] Theirs",
            "## [2026-12-01-3] [nit] Theirs",
            "## [2026-12-01-4] [nit] Mine",
            "## [2026-12-01-2] [nit] After it",
        ]
        assert "Follows 2026-12-01-4, not 2026-12-01-10." in register
        message = _git(remote, "show", "-s", "--format=%B", branch)
        assert "Filed 2026-12-01-1 as 2026-12-01-4" in message
        held = sdlc.held_entries(first)
        plan = sdlc.closing.register_plan(f"# Register\\n\\n{theirs}", "", held)
        assert plan["refusals"] and "give the held entry a new id" in plan["refusals"][0]


    def test_two_clashes_take_two_ids(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R11: each clash gets an id of its own."""
        root = _repo(tmp_path)
        held = "\\n".join(ENTRY.format(id=f"2026-12-01-{n}", title=f"Mine {n}") for n in (1, 2))
        _shipped(root, held=held)
        theirs = "".join(ENTRY.format(id=f"2026-12-01-{n}", title="Theirs") + "\\n" for n in (1, 2))
        clone = _teammate(tmp_path, remote)
        _push_theirs(clone, "main", {".sdlc/work/inbox.md": f"# Register\\n\\n{theirs}"}, "File")
        _, out = _close(root, "001", capsys, monkeypatch)
        assert out["renumbered"] == {"2026-12-01-1": "2026-12-01-3", "2026-12-01-2": "2026-12-01-4"}


    def test_the_forced_push_reaches_a_change_s_own_branch_only(tmp_path) -> None:
        """R12: the base branch and a name that isn't a change's are refused before git runs, and a
        lease that names another commit, or none where there is one, is refused by the remote."""
        root = _repo(tmp_path)
        head = _git(root, "rev-parse", "main")
        push = sdlc.closing._push_change
        _git(root, "commit", "-q", "--allow-empty", "-m", "next")
        new = _git(root, "rev-parse", "main")
        for name in ("main", "feature", "HEAD", "001_thing"):
            assert "isn't a change's own branch" in push(root, "origin", name, new, None, "main")
        assert "own branch" in push(root, "origin", "001-main", new, None, "001-main")
        assert push(root, "origin", "001-thing", head, None, "main") is None
        assert push(root, "origin", "001-thing", new, None, "main") is not None
        assert push(root, "origin", "001-thing", new, new, "main") is not None
        assert _git(_bare(tmp_path), "rev-parse", "001-thing") == head
        assert push(root, "origin", "001-thing", new, head, "main") is None
        assert _refs(_bare(tmp_path)).splitlines() == [
            f"refs/heads/001-thing {new}",
            f"refs/heads/main {head}",
        ]


    def test_a_commit_close_didn_t_push_is_never_overwritten(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R13: found before the push, on a branch never proposed and on one waiting, it is listed, and
        nothing is pushed."""
        root = _repo(tmp_path)
        _, branch = _shipped(root)
        clone = _teammate(tmp_path, remote)
        _git(clone, "push", "-q", "origin", f"origin/main:refs/heads/{branch}")
        theirs = _push_theirs(clone, branch, {"fix.txt": "x\\n"}, "Their fixup")
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "Their fixup" in " ".join(out["refusals"])
        assert _git(remote, "rev-parse", branch) == theirs and _record(root) == {}
        _git(clone, "push", "-q", "origin", f":{branch}")
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        theirs = _push_theirs(clone, branch, {"fix.txt": "x\\n"}, "A second fixup")
        for flags in ({"check_only": True}, {}):
            code, out = _close(root, "001", capsys, monkeypatch, **flags)
            assert code == 1 and "never overwrites" in " ".join(out["refusals"])
        assert "A second fixup" in " ".join(out["refusals"])
        assert _git(remote, "rev-parse", branch) == theirs


    def test_a_commit_that_arrives_before_the_push_is_refused_by_the_lease(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R13: one pushed between the read and the push: the lease refuses it, and it is listed."""
        root = _repo(tmp_path)
        _, branch = _shipped(root)
        clone = _teammate(tmp_path, remote)
        push, theirs = sdlc.closing._push_change, []

        def late(*args):
            _git(clone, "push", "-q", "origin", f"origin/main:refs/heads/{branch}")
            theirs.append(_push_theirs(clone, branch, {"fix.txt": "x\\n"}, "Just in time"))
            return push(*args)

        monkeypatch.setattr(sdlc.closing, "_push_change", late)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "Just in time" in " ".join(out["refusals"]), out
        assert _git(remote, "rev-parse", branch) == theirs[0] and fake()["prs"] == []


    class Stopped(Exception):
        """A close killed part way."""


    @pytest.mark.parametrize("stop", ["_push_change", "_tell_github", "_save"])
    @pytest.mark.parametrize("before", [True, False])
    def test_a_rerun_resumes_from_any_stop(
        tmp_path, fake, remote, capsys, monkeypatch, stop, before
    ) -> None:
        """R14: a close killed before or after the commit's record, the push, and the pull request
        leaves, once run again, one PR, one `Close` commit and one filed entry."""
        root = _repo(tmp_path)
        _, branch = _shipped(root, held=ENTRY.format(id="2026-12-01-1", title="Held"))
        whole = getattr(sdlc.closing, stop)

        def killed(*args, **more):
            if not before:
                whole(*args, **more)
            raise Stopped

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, stop, killed)
            with pytest.raises(Stopped):
                _close(root, "001", capsys, monkeypatch)
        _once(root, remote, branch, fake, _close(root, "001", capsys, monkeypatch))


    def _once(root: Path, remote: Path, branch: str, fake, ran: tuple[int, dict]) -> None:
        code, out = ran
        assert code == 0 and out["state"] == "proposed", out
        assert len([p for p in fake()["prs"] if p["state"] == "OPEN"]) == len(fake()["prs"]) == 1
        assert _line(remote, branch).count(f"Close {branch}") == 1
        register = _git(remote, "show", f"{branch}:.sdlc/work/inbox.md")
        assert register.count("[2026-12-01-1]") == 1
        entry = _record(root)[branch]
        assert entry["number"] == fake()["prs"][0]["number"]
        assert entry["pushed"] == entry["close"] == _git(remote, "rev-parse", branch)


    def test_a_rerun_after_the_pull_request_went_unrecorded(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R14: stopped after GitHub opened the PR and before the record held its number."""
        root = _repo(tmp_path)
        _, branch = _shipped(root, held=ENTRY.format(id="2026-12-01-1", title="Held"))
        save = sdlc.closing._save

        def killed(c, **more):
            if "number" in more:
                raise Stopped
            return save(c, **more)

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, "_save", killed)
            with pytest.raises(Stopped):
                _close(root, "001", capsys, monkeypatch)
        assert "number" not in _record(root)[branch] and len(fake()["prs"]) == 1
        _once(root, remote, branch, fake, _close(root, "001", capsys, monkeypatch))


    @pytest.mark.parametrize("what", ["push", "list", "create"])
    def test_a_failed_push_or_call_is_reported_and_loses_nothing(
        tmp_path, fake, remote, capsys, monkeypatch, what
    ) -> None:
        """R14: exit 1, saying what was done, and a rerun once it works finishes the job."""
        root = _repo(tmp_path)
        _, branch = _shipped(root, held=ENTRY.format(id="2026-12-01-1", title="Held"))
        hook = remote / "hooks" / "pre-receive"
        with monkeypatch.context() as m:
            if what == "push":
                hook.write_text("#!/bin/sh\\necho no thanks >&2\\nexit 1\\n", encoding="utf-8")
                hook.chmod(0o755)
            else:
                m.setenv("FAKE_GH_FAIL_PR", what)
            code, out = _close(root, "001", capsys, monkeypatch)
        said = " ".join(out["refusals"])
        assert code == 1 and "Nothing is lost" in said, out
        assert ("no thanks" if what == "push" else "boom") in said
        assert out["done"] == (["commit"] if what == "push" else ["commit", "push branch"])
        hook.unlink(missing_ok=True)
        _once(root, remote, branch, fake, _close(root, "001", capsys, monkeypatch))
    '''
    p.write_text(s,encoding="utf-8")
    EOF
    uv run --group dev ruff format -q tests scripts; uv run --group dev ruff check scripts tests | tail -20; uv run --group dev pytest -q tests/test_pull_request.py 2>&1 | grep -v "^  \|^$" | tail -80
Exit: 0
Output:
    E501 Line too long (102 > 100)
        --> scripts/run_records.py:1337:101
         |
    1335 | # A change landing through a pull request (527), in the same shape. Its record is its entry in
    1336 | # `sdlc.py`'s `PROPOSALS`; `stale` is a proposal another change's landing, or a new ship of this
    1337 | # one, left behind. `None` is no pull request yet, so a first run that stopped before that runs again.
         |                                                                                                     ^^
    1338 | # `by hand` is a move no command of the plugin makes. `refreshes` holds the states close pushes
    1339 | # again from, `finishes` the ones it tidies up from.
         |

    Found 1 error.
    ..................................................                       [100%]
    50 passed in 38.33s

### Call 89

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("scripts/run_records.py"); s=p.read_text(encoding="utf-8")
    a='''# one, left behind. `None` is no pull request yet, so a first run that stopped before that runs again.
    '''
    assert a in s
    s=s.replace(a,'''# one, left behind. `None` is no pull request yet, so a stopped first run is simply run again.
    ''')
    p.write_text(s,encoding="utf-8")
    p=Path("tests/test_pull_request.py"); s=p.read_text(encoding="utf-8")
    s=s.replace("import json\nimport subprocess\n","import json\nimport os\nimport subprocess\n")
    s+='''

    # ---------------------------------------------------------------- phase 4: waiting to landed


    def _merge(tmp_path: Path, bare: Path, fake, branch: str, how: str = "rebase") -> str:
        """Merge `branch`'s pull request into the remote's main as GitHub does, each commit made again
        under its own committer and clock; the commit GitHub names as the merge."""
        clone = tmp_path / "github"
        if not clone.exists():
            _git(tmp_path, "clone", "-q", str(bare), str(clone))
        _git(clone, "fetch", "-q", "origin")
        _git(clone, "checkout", "-q", "-B", "main", "origin/main")
        env = {**os.environ, "GIT_COMMITTER_NAME": "GitHub", "GIT_COMMITTER_EMAIL": "g@example.com",
               "GIT_COMMITTER_DATE": "2027-01-05T09:00:00+00:00"}  # fmt: skip

        def run(*args: str) -> None:
            subprocess.run(["git", "-C", str(clone), *args], check=True, env=env, capture_output=True)

        head = _git(clone, "rev-parse", f"origin/{branch}")
        if how == "rebase":
            for sha in _git(clone, "rev-list", "--reverse", f"main..{head}").splitlines():
                run("cherry-pick", "--allow-empty", sha)
        elif how == "squash":
            run("merge", "--squash", "-q", head)
            run("commit", "-q", "-m", f"{branch} (#1)")
        else:
            run("merge", "-q", "--no-ff", "-m", f"Merge {branch}", head)
        _git(clone, "push", "-q", "origin", "main")
        sha = _git(clone, "rev-parse", "main")
        prs = fake()["prs"]
        pr = next(p for p in prs if p["headRefName"] == branch and p["state"] == "OPEN")
        fake.pr(pr["number"], state="MERGED", headRefOid=head, mergeCommit={"oid": sha})
        # `Closes #N` in its body, as GitHub acts on it.
        issues = fake()["issues"]
        for issue in issues:
            if f"Closes #{issue['number']}\\n" in pr["body"]:
                issue["state"] = "CLOSED"
        fake.set(issues=issues)
        return sha


    def _proposed(root, capsys, monkeypatch, slug: str = "thing", **more) -> tuple[Path, str]:
        """A change shipped and proposed."""
        tree, branch = _shipped(root, slug, **more)
        code, out = _close(root, branch[:3], capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed", out
        return tree, branch


    def test_an_open_pull_request_waits(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R15: exit 0, `proposed`, with the approvals, the checks and auto-merge said and nothing
        refused; nothing is pushed or committed."""
        root = _repo(tmp_path)
        _, branch = _proposed(root, capsys, monkeypatch)
        n = fake()["prs"][0]["number"]
        fake.pr(n, latestReviews=[{"state": "APPROVED"}], statusCheckRollup=[{"state": "FAILURE"}])
        before = _refs(remote), _refs(root)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed" and out["refusals"] == [], out
        assert (out["pr"]["approvals"], out["pr"]["checks"], out["pr"]["auto_merge"]) == (
            1, "failing", True,
        )  # fmt: skip
        assert (_refs(remote), _refs(root)) == before
        assert _record(root)[branch]["seen"]["checks"] == "failing"


    def test_auto_merge_left_off_is_tried_once_then_said(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R15: a refusal is GitHub's reason and the button to press, never a failed close; once GitHub
        allows it, the next run turns it on."""
        root = _repo(tmp_path)
        fake.set(auto_refused="Auto merge is not allowed")
        _proposed(root, capsys, monkeypatch)
        calls = len(fake.ran("api", "graphql"))
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["refusals"] == [] and out["state"] == "proposed", out
        assert "not allowed" in out["pr"]["why"] and "Rebase and merge" in out["next"]
        assert len(fake.ran("api", "graphql")) == calls + 1, "one try a run"
        fake.set(auto_refused=None)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["pr"]["auto_merge"] is True and "Rebase and merge" not in out["next"]
        _never_merges(fake())


    def test_an_unreadable_pull_request_stops_the_run(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R4, R15: never guessed merged or closed: exit 1 and nothing changed."""
        root = _repo(tmp_path)
        _proposed(root, capsys, monkeypatch)
        before = _record(root)
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "view")
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "couldn't read pull request" in out["refusals"][0]
        assert _record(root) == before


    def test_a_second_change_is_refreshed_after_the_first_merges(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R16: two PRs each filing an entry: the second, brought up to date, holds both, on the new
        base, one change commit and one `Close`, its trailers and its author date the first ones."""
        root = _repo(tmp_path)
        _, one = _proposed(root, capsys, monkeypatch, "one",
                           held=ENTRY.format(id="2026-12-01-1", title="One"))  # fmt: skip
        _, two = _proposed(root, capsys, monkeypatch, "two",
                           held=ENTRY.format(id="2026-12-01-2", title="Two"))  # fmt: skip
        old = _git(remote, "show", "-s", "--format=%aI%n%B", two)
        texts = [(p["title"], p["body"]) for p in fake()["prs"]]
        _merge(tmp_path, remote, fake, one)
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        code, out = _close(root, "002", capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed", out
        assert _line(remote, two) == [f"Close {two}", f"ship {two}", f"Close {one}", f"ship {one}",
                                      "init"]  # fmt: skip
        register = _git(remote, "show", f"{two}:.sdlc/work/inbox.md")
        assert "One" in register and "Two" in register
        new = _git(remote, "show", "-s", "--format=%aI%n%B", two)
        base = _git(remote, "rev-parse", "main")
        was = _git(remote, "rev-parse", "main~2")
        assert new == old.replace(f"Sdlc-Base: {was}", f"Sdlc-Base: {base}") != old
        assert [(p["title"], p["body"]) for p in fake()["prs"]] == texts
        assert len(fake()["prs"]) == 2


    def test_a_refresh_keeps_the_author_date(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R16: the day it was proposed, not the day its base moved."""
        root = _repo(tmp_path)
        with monkeypatch.context() as m:
            m.setenv("GIT_AUTHOR_DATE", "2026-12-01T10:00:00+00:00")
            _, branch = _proposed(root, capsys, monkeypatch)
        _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\\n"}, "Theirs")
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        assert _git(remote, "show", "-s", "--format=%aI", branch).startswith("2026-12-01T10:00:00")
        assert _line(remote, branch)[2] == "Theirs"


    def test_a_change_shipped_again_is_measured_and_told_again(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R16: another ship of a proposed change pushes it with the lease, and the PR's text and the
        `Close` commit's date are the new one's."""
        root = _repo(tmp_path)
        with monkeypatch.context() as m:
            m.setenv("GIT_AUTHOR_DATE", "2026-12-01T10:00:00+00:00")
            tree, branch = _proposed(root, capsys, monkeypatch)
        intent = tree / ".sdlc" / "work" / branch / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8") + "\\nA second thought.\\n")
        (tree / "thing.txt").write_text("the change, better\\n", encoding="utf-8")
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "more of it")
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed", out
        (pr,) = fake()["prs"]
        assert "A second thought." in pr["body"]
        assert _line(remote, branch) == [f"Close {branch}", "more of it", f"ship {branch}", "init"]
        assert not _git(remote, "show", "-s", "--format=%aI", branch).startswith("2026-12-01")
        message = _git(remote, "show", "-s", "--format=%B", branch)
        assert "Sdlc-LandedVia: way=pr commits=2" in message


    def test_a_refresh_that_stopped_before_its_push_is_finished(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R14, R16: killed once the new `Close` was recorded, the next run pushes it."""
        root = _repo(tmp_path)
        _, branch = _proposed(root, capsys, monkeypatch, held=ENTRY.format(id="2026-12-01-1", title="H"))
        _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\\n"}, "Theirs")

        def killed(*args):
            raise Stopped

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, "_push_change", killed)
            with pytest.raises(Stopped):
                _close(root, "001", capsys, monkeypatch)
        assert _git(remote, "rev-parse", branch) != _record(root)[branch]["close"]
        _once(root, remote, branch, fake, _close(root, "001", capsys, monkeypatch))
        assert "Theirs" in _line(remote, branch)


    def test_a_rebase_that_conflicts_changes_nothing(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R17: aborted: the branch, the remote and the PR as they were, `/sdlc:ship` named; once it is
        shipped again on the new base, the same PR is updated."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        _push_theirs(_teammate(tmp_path, remote), "main", {"thing.txt": "theirs\\n"}, "Theirs")
        tip, before, prs = _git(root, "rev-parse", branch), _refs(remote), fake()["prs"]
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "/sdlc:ship 001" in out["refusals"][0], out
        assert (_git(root, "rev-parse", branch), _refs(remote), fake()["prs"]) == (tip, before, prs)
        assert _git(tree, "status", "--porcelain") == "" and not sdlc._rebasing(tree)
        assert _record(root)[branch]["seen"]["problem"] == "conflict"
        # What ship's `base` and `resolve` leave: the change on the new base, its conflict settled.
        subprocess.run(["git", "-C", str(tree), "rebase", "-q", "main"], capture_output=True)
        (tree / "thing.txt").write_text("theirs\\nand the change\\n", encoding="utf-8")
        _git(tree, "add", "-A")
        subprocess.run(["git", "-C", str(tree), "rebase", "--continue"], check=True,
                       env={**os.environ, "GIT_EDITOR": "true"}, capture_output=True)  # fmt: skip
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed", out
        assert len(fake()["prs"]) == 1 and "problem" not in _record(root)[branch]["seen"]
        assert _git(remote, "show", f"{branch}:thing.txt") == "theirs\\nand the change"


    @pytest.mark.parametrize("moved", [False, True])
    def test_a_merged_change_is_finished(
        tmp_path, fake, remote, capsys, monkeypatch, moved
    ) -> None:
        """R18, R19: merged onto the same base, or cleanly onto one that moved: the base branch here is
        the remote's, the change's commits then its `Close`, its worktree, branch, record and refs gone,
        its issue archived though GitHub closed it, and nothing committed or pushed."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch, held=ENTRY.format(id="2026-12-01-1", title="H"))
        if moved:
            _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\\n"}, "Theirs")
        sha = _merge(tmp_path, remote, fake, branch)
        before = _refs(remote)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["state"] == "merged", out
        assert out["done"] == ["merge", "verify", "archive", "record landing", "remove worktree",
                               "delete branch"]  # fmt: skip
        assert _git(root, "rev-parse", "main") == sha == _git(remote, "rev-parse", "main")
        assert _line(root, "main")[:2] == [f"Close {branch}", f"ship {branch}"]
        assert not tree.exists() and branch not in _git(root, "branch", "--list")
        assert _refs(remote) == before and _record(root) == {}
        assert "refs/sdlc/" not in _refs(root)
        (issue,) = fake()["issues"]
        assert issue["state"] == "CLOSED" and "stage: shipped" in issue["body"]
        assert out["archive"]["location"] == issue["url"]
        changes = sdlc.closed_changes(root, None)
        assert [c["name"] for c in changes] == [branch]


    def test_two_commits_and_a_moved_base(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R18: each of the change's commits is checked against its own."""
        root = _repo(tmp_path)
        tree, branch = _shipped(root)
        (tree / "more.txt").write_text("x\\n", encoding="utf-8")
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "more")
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\\n"}, "Theirs")
        _merge(tmp_path, remote, fake, branch)
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        assert _line(root, "main")[:4] == [f"Close {branch}", "more", f"ship {branch}", "Theirs"]


    def test_a_merge_that_isn_t_what_was_proposed_is_refused(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R18: the head GitHub merged must be the one close pushed, and each tree the proposed one."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        _merge(tmp_path, remote, fake, branch)
        n, good = fake()["prs"][0]["number"], fake()["prs"][0]["headRefOid"]
        fake.pr(n, headRefOid=_git(root, "rev-parse", "main"))
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "the commit close pushed" in " ".join(out["refusals"]), out
        fake.pr(n, headRefOid=good)
        # The right subjects and counts over another file: the trees alone tell.
        clone = _teammate(tmp_path, remote)
        _git(clone, "checkout", "-q", "-B", "work", "origin/main~2")
        for sha in (_git(clone, "rev-parse", "origin/main~1"), _git(clone, "rev-parse", "origin/main")):
            _git(clone, "cherry-pick", "-n", sha)
            (clone / "extra.txt").write_text(sha, encoding="utf-8")
            _git(clone, "add", "-A")
            _git(clone, "commit", "-q", "-C", sha)
        _git(clone, "push", "-q", "--force", "origin", "work:main")
        _git(root, "reset", "-q", "--keep", "HEAD~2")
        fake.pr(n, mergeCommit={"oid": _git(clone, "rev-parse", "work")})
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "doesn't hold the files" in " ".join(out["refusals"]), out
        assert tree.exists() and branch in _git(root, "branch", "--list")


    DEPLOY = PR + \'[commands]\\nland_deploy = "echo {id} >> deployed"\\n\'
    CLEAN = \'close_cleanup = "echo {id} >> cleaned"\\nclose_cleanup_runs = true\\n\'


    def test_the_deploy_and_the_cleanup_run_once_after_the_merge(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R19: neither runs at the proposal; both run as a local close runs them once it merged."""
        root = _repo(tmp_path, DEPLOY + CLEAN)
        _, branch = _proposed(root, capsys, monkeypatch)
        assert not (root / "deployed").exists() and not (root / "cleaned").exists()
        _merge(tmp_path, remote, fake, branch)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["done"][-2:] == ["deploy", "cleanup"], out
        assert (root / "deployed").read_text() == (root / "cleaned").read_text() == "001\\n"
        assert sdlc.deploy_record(root) == {}


    FINISHING = ["_step_take_base", "_step_shape", "_step_archive", "_step_record_landing",
                 "_step_remove_worktree", "_note_deploying"]  # fmt: skip


    @pytest.mark.parametrize("stop", FINISHING)
    @pytest.mark.parametrize("before", [True, False])
    def test_a_finish_stopped_at_any_step_runs_the_deploy_once(
        tmp_path, fake, remote, capsys, monkeypatch, stop, before
    ) -> None:
        """R19: killed before or after each step, the rerun finishes and the deploy ran once."""
        if (stop, before) == ("_step_remove_worktree", False):
            pytest.skip("with its worktree gone there is no change left to find, as a local close")
        root = _repo(tmp_path, DEPLOY)
        _, branch = _proposed(root, capsys, monkeypatch)
        _merge(tmp_path, remote, fake, branch)
        whole = getattr(sdlc.closing, stop)

        def killed(*args):
            if not before:
                whole(*args)
            raise Stopped

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, stop, killed)
            with pytest.raises(Stopped):
                _close(root, "001", capsys, monkeypatch)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["done"][-1] == "deploy", out
        assert (root / "deployed").read_text() == "001\\n"
        assert _record(root) == {} and sdlc.deploy_record(root) == {}


    def test_nothing_that_finishes_is_forced(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R19: no git command of the finishing run forces, resets hard, pushes or commits."""
        root = _repo(tmp_path)
        _, branch = _proposed(root, capsys, monkeypatch)
        _merge(tmp_path, remote, fake, branch)
        ran, run = [], subprocess.run

        def seen(args, *rest, **more):
            if isinstance(args, list) and args[:1] == ["git"]:
                ran.append(args[3:])
            return run(args, *rest, **more)

        monkeypatch.setattr(subprocess, "run", seen)
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        bad = [a for a in ran if a[0] in ("push", "commit", "commit-tree", "stash", "rebase")
               or {"--force", "-f", "-D", "--hard"} & set(a)]  # fmt: skip
        assert not bad and ["branch", "-d", branch] in ran, bad


    @pytest.mark.parametrize("how, said", [("squash", "squashed"), ("merge", "merge commit")])
    def test_a_wrong_merge_is_refused_then_finished_unrecorded(
        tmp_path, fake, remote, capsys, monkeypatch, how, said
    ) -> None:
        """R20: named, with what won't count it, and nothing local gone; `--unrecorded` then tidies up
        with no commit on the base branch, keeping the change's artifacts at its ref."""
        root = _repo(tmp_path, DEPLOY)
        tree, branch = _proposed(root, capsys, monkeypatch)
        sha = _merge(tmp_path, remote, fake, branch, how)
        code, out = _close(root, "001", capsys, monkeypatch)
        why = " ".join(out["refusals"])
        assert code == 1 and said in why and "won't count" in why and "--unrecorded" in why, out
        assert tree.exists() and branch in _git(root, "branch", "--list")
        assert _record(root)[branch]["seen"]["problem"] == "shape"
        code, out = _close(root, "001", capsys, monkeypatch, unrecorded=True)
        assert code == 0 and "won't count" in out["unrecorded"], out
        assert _git(root, "rev-parse", "main") == sha == _git(remote, "rev-parse", "main")
        assert not tree.exists() and branch not in _git(root, "branch", "--list")
        assert _record(root) == {} and (root / "deployed").read_text() == "001\\n"
        kept = _git(root, "show", f"{out['artifacts_kept']}^:.sdlc/work/{branch}/intent.md")
        assert "stage: shipped" in kept


    def test_unrecorded_is_refused_when_it_would_lose_something(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R20: with nothing proposed, while it waits, on the right shape, and on a merged tree that
        isn't what was proposed."""
        root = _repo(tmp_path)
        tree, branch = _shipped(root)

        def refused(said: str) -> None:
            code, out = _close(root, "001", capsys, monkeypatch, unrecorded=True)
            assert code == 1 and said in " ".join(out["refusals"]), out
            assert tree.exists() and branch in _git(root, "branch", "--list")

        refused("no pull request recorded")
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        refused("not merged")
        main = _git(remote, "rev-parse", "main")
        _merge(tmp_path, remote, fake, branch)
        refused("merged as it was proposed")
        _git(root, "reset", "-q", "--keep", main)
        _git(remote, "update-ref", "refs/heads/main", main)
        n = fake()["prs"][0]["number"]
        fake.pr(n, state="OPEN")
        _merge(tmp_path, remote, fake, branch, "squash")
        clone = _teammate(tmp_path, remote)
        (clone / "extra.txt").write_text("x\\n", encoding="utf-8")
        _git(clone, "add", "-A")
        _git(clone, "commit", "-q", "--amend", "--no-edit")
        _git(clone, "push", "-q", "--force", "origin", "main")
        fake.pr(n, mergeCommit={"oid": _git(clone, "rev-parse", "main")})
        refused("isn't what close proposed")


    def test_a_closed_pull_request_names_both_ways_on(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R21: exit 0, `closed`, nothing done; reopened, it waits again."""
        root = _repo(tmp_path)
        tree, _ = _proposed(root, capsys, monkeypatch)
        n = fake()["prs"][0]["number"]
        fake.pr(n, state="CLOSED")
        for flags in ({"check_only": True}, {}):
            code, out = _close(root, "001", capsys, monkeypatch, **flags)
            assert code == 0 and out["state"] == "closed" and out["refusals"] == [], out
            assert "/sdlc:drop 001" in out["next"] and "reopen" in out["next"]
        assert tree.exists()
        fake.pr(n, state="OPEN")
        assert _close(root, "001", capsys, monkeypatch)[1]["state"] == "proposed"


    def _dropped(root: Path, tree: Path, branch: str, capsys) -> tuple[int, dict]:
        intent = tree / ".sdlc" / "work" / branch / "intent.md"
        if "## Dropped" not in intent.read_text(encoding="utf-8"):
            with intent.open("a", encoding="utf-8") as f:
                f.write("\\n## Dropped\\n\\nThe problem went away.\\n")
        capsys.readouterr()
        code = sdlc.cmd_drop(root, branch[:3])
        return code, json.loads(capsys.readouterr().out)


    @pytest.mark.parametrize("state", ["OPEN", "CLOSED"])
    def test_a_proposed_change_can_be_dropped(
        tmp_path, fake, remote, capsys, monkeypatch, state
    ) -> None:
        """R21: shipped and never merged: closing the drop withdraws an open PR with the reason, then
        records `Drop NNN-slug` as today, leaving the remote's branch."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        n = fake()["prs"][0]["number"]
        fake.pr(n, state=state)
        code, out = _dropped(root, tree, branch, capsys)
        assert code == 0 and out["reached"] == "shipped", out
        _, shown = _close(root, "001", capsys, monkeypatch, check_only=True)
        assert shown["asks"] is True and f"withdraw #{n}" in shown["question"], shown
        assert fake()["prs"][0]["state"] == state
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0, out
        assert fake()["prs"][0]["state"] == "CLOSED"
        said = fake()["prs"][0]["comments"]
        assert ["The problem went away." in c for c in said] == ([True] if state == "OPEN" else [])
        assert _line(root, "main")[0] == f"Drop {branch}"
        assert not tree.exists() and _record(root) == {} and "refs/sdlc/" not in _refs(root)
        assert branch in _refs(remote)
        (dropped,) = sdlc.dropped_changes(root, None)
        assert dropped["name"] == branch


    def test_a_merged_or_unproposed_change_is_never_dropped(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R21: `drop` refuses a shipped change with no PR, one whose PR merged, and one it can't
        read; and a drop whose PR merged since is refused at its close."""
        root = _repo(tmp_path)
        tree, branch = _shipped(root)
        code, out = _dropped(root, tree, branch, capsys)
        assert code == 1 and "is shipped" in " ".join(out["refusals"])
        _git(tree, "checkout", "-q", "--", ".")
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        with monkeypatch.context() as m:
            m.setenv("FAKE_GH_FAIL_PR", "view")
            code, out = _dropped(root, tree, branch, capsys)
            assert code == 1 and "couldn't be read" in " ".join(out["refusals"])
        n = fake()["prs"][0]["number"]
        fake.pr(n, state="MERGED")
        code, out = _dropped(root, tree, branch, capsys)
        assert code == 1 and "merged" in " ".join(out["refusals"])
        fake.pr(n, state="OPEN")
        assert _dropped(root, tree, branch, capsys)[0] == 0
        fake.pr(n, state="MERGED")
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "isn't a drop" in " ".join(out["refusals"])
        assert tree.exists()
    '''
    p.write_text(s,encoding="utf-8")
    EOF
    uv run --group dev ruff format -q tests scripts; uv run --group dev ruff check scripts tests | tail -20; uv run --group dev pytest -q tests/test_pull_request.py -k "wait or auto_merge_left or stops_the or refresh or shipped_again or conflicts or merged_change or two_commits or isn_t_what or deploy or finish or forced or wrong_merge or unrecorded or closed_pull or drop" 2>&1 | grep -E "^E  |^FAILED|passed|failed|Error" | head -90
Exit: 0
Output:
    E         hint: Disable this message with "git config set advice.forceDeleteBranch false"'], ...}
    E       assert (1 == 0)
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:1106: AssertionError
    E       AssertionError: {'change': '001-thing', 'reached': 'unknown', 'paths': ['.sdlc/work/001-thing/intent.md'], 'refusals': ['001-thing is shipped: close it with /sdlc:close'], ...}
    E       assert (1 == 0)
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:1185: AssertionError
    E       AssertionError: {'change': '001-thing', 'reached': 'unknown', 'paths': ['.sdlc/work/001-thing/intent.md'], 'refusals': ['001-thing is shipped: close it with /sdlc:close'], ...}
    E       assert (1 == 0)
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:1185: AssertionError
    E           assert (1 == 1 and "couldn't be read" in '001-thing is shipped: close it with /sdlc:close')
    E            +  where '001-thing is shipped: close it with /sdlc:close' = <built-in method join of str object at 0x105342530>(['001-thing is shipped: close it with /sdlc:close'])
    E            +    where <built-in method join of str object at 0x105342530> = ' '.join
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:1215: AssertionError
    FAILED tests/test_pull_request.py::test_a_merged_change_is_finished[False] - ...
    FAILED tests/test_pull_request.py::test_a_merged_change_is_finished[True] - A...
    FAILED tests/test_pull_request.py::test_a_wrong_merge_is_refused_then_finished_unrecorded[squash-squashed]
    FAILED tests/test_pull_request.py::test_a_proposed_change_can_be_dropped[OPEN]
    FAILED tests/test_pull_request.py::test_a_proposed_change_can_be_dropped[CLOSED]
    FAILED tests/test_pull_request.py::test_a_merged_or_unproposed_change_is_never_dropped
    6 failed, 29 passed, 1 skipped, 47 deselected in 63.90s (0:01:03)

### Call 90

Command:
    grep -n "REACHED\|dropped_at" scripts/*.py scripts/*.html plugins/factory/scripts/*.py | grep -v "^scripts/closing" | head -30; grep -rn "dropped_at\|REACHED" tests/*.py docs guide skills defaults templates | head -30
Exit: 0
Output:
    tests/test_archive.py:1292:    assert "dropped_at: test" in intent.read_text()
    tests/test_output_checks.py:374:    dropped = dropped.replace("origin: self\n", "dropped_at: build\n")
    tests/test_retro.py:263:        "since", "changes", "dropped", "dropped_at_counts", "problems", "rework",
    tests/test_retro.py:451:    ).replace("stage: shipped\n", f"stage: dropped\ndropped_at: {at}\n", 1)
    tests/test_retro.py:481:    assert first["dropped_at"] == "build" and first["reason"] == "Nobody needed it."
    tests/test_retro.py:483:    assert out["dropped_at_counts"] == {"build": 1, "plan": 1}
    tests/test_retro_hosts.py:137:    text = INTENT.format(id=nid, slug=slug, tier=2, stage="dropped", extra=f"dropped_at: {at}\n",
    tests/test_retro_hosts.py:438:    assert w["dropped_at"] == {"build": 1}
    tests/test_retro_hosts.py:801:    "Quality": {"escapes", "dropped_at"},
    tests/test_sdlc.py:437:    text = _fm(tier=2, stage="dropped", dropped_at="build") + "\n## Dropped\n\nNot needed.\n"
    tests/test_sdlc.py:444:    _change(tmp_path, "001-x", _fm(stage="dropped", dropped_at="lunch"))
    tests/test_sdlc.py:449:        (".sdlc/work/001-x", "dropped_at"),
    tests/test_sdlc.py:460:        "---\nid: 015\nslug: x\nstage: dropped\nupdated: 2026-10-24\ndropped_at: build\nidea:\n"
    tests/test_sdlc.py:464:    assert again.count("dropped_at:") == 1
    tests/uv_run.py:14:UNREACHED = re.compile(r"error: (request failed after|failed to fetch|failed to download)", re.I)
    tests/uv_run.py:41:    if ran.returncode == 0 or not UNREACHED.match(ran.stderr):
    guide/process.md:176:dropped_at:        # stamped by /sdlc:drop: the stage a dropped change reached
    guide/process.md:406:`sdlc.py drop` stamps `stage: dropped` and `dropped_at:` (the stage it reached) and commits the
    skills/drop/SKILL.md:97:   It stamps `stage: dropped` and `dropped_at:`, and commits the folder. Exit 1: report its
    skills/retro/SKILL.md:70:  (closed and dropped, `by_way`, `tiers`, `dropped_at`, `escapes`, `prompts`, `metrics`), `busiest`

### Call 91

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("scripts/sdlc.py",[
    ('''# says how far it got: one of these.
    DROPPED = "Dropped"
    REACHED = (*(s for s in STAGES if s not in ("shipped", "dropped")), "unknown")
    ''','''# says how far it got: one of these. `shipped` only of one whose pull request never merged (527).
    DROPPED = "Dropped"
    REACHED = (*(s for s in STAGES if s != "dropped"), "unknown")
    '''),
    ('''def cmd_drop(root: Path, ident: str | None, check_only: bool = False) -> int:
    ''','''def _undroppable(home: Path, name: str) -> str | None:
        """Why the shipped change `name` can't be dropped, or None: one that lands here has landed or
        is about to, while one waiting on a pull request (527) can still be given up. GitHub is asked
        now, since a pull request merges without a word here: merged or unreadable is a refusal, never
        a guess."""
        entry = proposals(home).get(name)
        if entry is None:
            return f"{name} is shipped: close it with /sdlc:close"
        ref = entry.get("number") or (name if entry.get("pushed") else None)
        found = tracker(home, load_config(home)[0]) if ref else None
        if ref is None:
            return None
        answer = found.proposal(ref) if hasattr(found, "proposal") else {"why": "no GitHub tracker"}
        state = answer.get("state", "unknown")
        if entry.get("number") is None and (state == "unknown" or answer["head"] != entry["pushed"]):
            return None  # pushed, and no pull request opened yet
        if state == "merged":
            return f"{name} landed: its pull request #{answer['number']} merged. Close it: /sdlc:close"
        if state == "unknown":
            return (
                f"{name}'s pull request #{ref} couldn't be read, and one that merged can't be "
                f"dropped: {answer['why']}. Drop it again once it can be"
            )
        return None


    def cmd_drop(root: Path, ident: str | None, check_only: bool = False) -> int:
    '''),
    ('''    without it, and refused while anything else in the worktree is uncommitted, which is the
        human's to commit or discard."""
    ''','''    without it, and refused while anything else in the worktree is uncommitted, which is the
        human's to commit or discard. A shipped change is refused too, unless it waits on a pull
        request that never merged (`_undroppable()`)."""
    '''),
    ('''    if stage == "shipped":
            report["refusals"].append(f"{name} is shipped: close it with /sdlc:close")
        if _git(tree''','''    if stage == "shipped" and (why := _undroppable(main_root(root), name)):
            report["refusals"].append(why)
        if _git(tree'''),
    ])
    edit("scripts/closing.py",[
    ('''    main, branch, start, report = c.main, c.branch, c.start, c.report
        err = sdlc._git_err(main, "branch", "-d", branch)
    ''','''    main, branch, start, report = c.main, c.branch, c.start, c.report
        if c.tidy and sdlc._git(main, "merge-base", "--is-ancestor", branch, c.trunk) is None:
            # A squash holds none of the change's own commits, so `branch -d` would refuse them as
            # unmerged: the branch goes to the commit that carries their files, checked at `verify`.
            sdlc._git(main, "update-ref", f"refs/heads/{branch}", c.answer["sha"], c.entry["commit"])
        err = sdlc._git_err(main, "branch", "-d", branch)
    '''),
    ])
    edit("tests/test_pull_request.py",[('''issue["state"] == "CLOSED" and "stage: shipped" in issue["body"]''','''issue["state"] == "CLOSED" and "| shipped |" in issue["body"]''')])
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "merged_change or wrong_merge or unrecorded or drop" 2>&1 | grep -E "^E  |^FAILED|passed|failed|Error" | head -60
Exit: 0
Output:
    E       TypeError: closed_changes() missing 1 required positional argument: 'trunk'
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:976: TypeError
    E       TypeError: closed_changes() missing 1 required positional argument: 'trunk'
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:976: TypeError
    E       TypeError: dropped_changes() missing 1 required positional argument: 'trunk'
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:1197: TypeError
    E       TypeError: dropped_changes() missing 1 required positional argument: 'trunk'
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:1197: TypeError
    FAILED tests/test_pull_request.py::test_a_merged_change_is_finished[False] - ...
    FAILED tests/test_pull_request.py::test_a_merged_change_is_finished[True] - T...
    FAILED tests/test_pull_request.py::test_a_proposed_change_can_be_dropped[OPEN]
    FAILED tests/test_pull_request.py::test_a_proposed_change_can_be_dropped[CLOSED]
    4 failed, 5 passed, 74 deselected in 17.43s

### Call 92

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_pull_request.py"); s=p.read_text(encoding="utf-8")
    s=s.replace("sdlc.closed_changes(root, None)",'sdlc.closed_changes(root, None, "main")').replace("sdlc.dropped_changes(root, None)",'sdlc.dropped_changes(root, None, "main")')
    marker="\n\n# ---------------------------------------------------------------- phase 2: the tracker\n"
    assert s.count(marker)==1
    s+='''

    def _state(root: Path) -> tuple:
        """Everything a close could write here: refs, objects, the record, a fetch, the trees."""
        fetched = root / ".git" / "FETCH_HEAD"
        return (_refs(root), _git(root, "count-objects", "-v"), _record(root),
                fetched.exists() and fetched.stat().st_mtime_ns, _git(root, "worktree", "list"),
                _git(root, "status", "--porcelain"), sdlc.deploy_record(root))  # fmt: skip


    def test_check_writes_nothing_and_asks_only_what_no_yes_covers(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R22: through each state, `--check` leaves the repo, the remote and GitHub as they were, and
        `asks` is false only for the runs the first yes named."""
        root = _repo(tmp_path, DEPLOY + CLEAN)

        def check(**flags) -> dict:
            before = _state(root), _refs(remote), fake()["prs"], fake()["issues"]
            code, out = _close(root, "001", capsys, monkeypatch, check_only=True, **flags)
            assert code == 0, out
            assert (_state(root), _refs(remote), fake()["prs"], fake()["issues"]) == before
            return out

        tree, branch = _shipped(root)
        first = check()
        assert first["state"] is None and first["asks"] is True
        ran = ("then run its deploy echo 001 >> deployed from the main checkout, "
               "then run echo 001 >> cleaned? (yes / no)")  # fmt: skip
        assert first["question"].startswith(
            f'Propose {branch}: push its branch with its "Close {branch}" commit to origin and open a '
            "pull request into main, which GitHub merges by rebase once its rules pass; then, on a "
            "later /sdlc:close 001, bring that branch up to date with a leased push if main has "
            "moved, or, once merged, fast-forward main, archive it to its GitHub issue, remove its "
            "worktree and delete its branch, "
        )
        assert first["question"].endswith(ran)
        assert first["preview"].startswith(first["pr"]["title"] + "\\n\\nCloses #1")
        assert len(first["preview"].splitlines()) <= sdlc.PREVIEW_LINES + 1
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        waiting = check()
        assert (waiting["state"], waiting["asks"]) == ("proposed", False) and "question" not in waiting
        _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\\n"}, "Theirs")
        stale = check()
        assert (stale["state"], stale["asks"]) == ("stale", False)
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        (tree / "thing.txt").write_text("better\\n", encoding="utf-8")
        _git(tree, "commit", "-q", "-am", "better")
        again = check()
        assert again["asks"] is True and again["question"].startswith(f"Propose {branch} again: ")
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        assert check()["asks"] is False
        _merge(tmp_path, remote, fake, branch)
        merged = check()
        assert (merged["state"], merged["asks"]) == ("merged", False)
        assert "deploy (--check)" in merged["skipped"] and "cleanup (--check)" in merged["skipped"]
        asked = check(unrecorded=True)
        assert asked["asks"] is True and "without its record" in asked["question"]


    def test_a_changed_deploy_is_asked_again(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R22: a deploy or cleanup the first yes didn't name is a new question, even one that came
        with the base branch under the merged change: the run that finds it runs nothing."""
        root = _repo(tmp_path, DEPLOY)
        _, branch = _proposed(root, capsys, monkeypatch)
        clone = _teammate(tmp_path, remote)
        new = DEPLOY.replace(">> deployed", ">> elsewhere")
        _push_theirs(clone, "main", {".sdlc/config.toml": new}, "Move the deploy")
        _merge(tmp_path, remote, fake, branch)
        _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
        assert out["asks"] is False, "nothing fetched says otherwise yet"
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "another deploy or cleanup" in out["refusals"][0] and out["done"] == []
        _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
        assert out["asks"] is True and "echo 001 >> elsewhere" in out["question"], out
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        assert (root / "elsewhere").exists() and not (root / "deployed").exists()
    '''
    one='''

    def _spied(monkeypatch) -> list[list[str]]:
        """Every git command run from here on, without its `git -C <path>`."""
        ran, run = [], subprocess.run

        def seen(args, *rest, **more):
            if isinstance(args, list) and args[:1] == ["git"]:
                ran.append(args[3:])
            return run(args, *rest, **more)

        monkeypatch.setattr(subprocess, "run", seen)
        return ran


    @pytest.mark.parametrize("land", ["", '[git]\\nland = "local"\\n'])
    def test_a_local_close_stays_local(tmp_path, fake, remote, capsys, monkeypatch, land) -> None:
        """R2: with the key unset or `local`, close fetches nothing, reads no pull request and writes
        no record, and says nothing of one."""
        root = _repo(tmp_path, GITHUB + land)
        _, branch = _shipped(root)
        ran = _spied(monkeypatch)
        for flags in ({"check_only": True}, {}):
            code, out = _close(root, "001", capsys, monkeypatch, **flags)
            assert code == 0 and not {"state", "asks", "question", "pr", "land"} & set(out), out
        assert not [a for a in ran if a[0] in ("fetch", "ls-remote", "merge-tree", "commit-tree")]
        assert _line(root, "main")[0] == f"Close {branch}" and not fake.ran("pr")
        assert not (root / ".git" / "sdlc-proposals.json").exists()


    def test_an_unknown_land_is_refused_by_name(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R1: close never guesses at another value."""
        root = _repo(tmp_path, GITHUB + '[git]\\nland = "squash"\\n')
        tree, _ = _shipped(root)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "'squash'" in out["refusals"][0] and tree.exists()


    def test_the_change_that_turns_it_on_lands_here(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R3: `land` is the base branch's from before the merge, whatever the change or the main
        checkout's file says: the change that sets `pr` lands locally, and the next is proposed."""
        root = _repo(tmp_path, GITHUB)
        tree, first = _shipped(root, "first")
        (tree / ".sdlc" / "config.toml").write_text(PR, encoding="utf-8")
        _git(tree, "commit", "-q", "-am", "land through a pull request")
        code, _ = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and _line(root, "main")[0] == f"Close {first}" and not fake.ran("pr")
        _, second = _shipped(root, "second")
        code, out = _close(root, "002", capsys, monkeypatch)
        assert code == 0 and out["state"] == "proposed", out
        assert _line(root, "main")[0] == f"Close {first}"


    def test_a_local_close_that_stopped_past_its_merge_stays_local(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R3: a rerun reads the base as it was before the merge, not the config the merge brought."""
        root = _repo(tmp_path, GITHUB)
        tree, branch = _shipped(root)
        (tree / ".sdlc" / "config.toml").write_text(PR, encoding="utf-8")
        _git(tree, "commit", "-q", "-am", "land through a pull request")

        def killed(*args):
            raise Stopped

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, "_step_verify", killed)
            with pytest.raises(Stopped):
                _close(root, "001", capsys, monkeypatch)
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        assert _line(root, "main")[0] == f"Close {branch}" and not fake.ran("pr")


    def test_a_proposed_change_finishes_after_the_key_goes_back(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R3: its record decides, not the key."""
        root = _repo(tmp_path)
        _, branch = _proposed(root, capsys, monkeypatch)
        sha = _merge(tmp_path, remote, fake, branch)
        clone = _teammate(tmp_path, remote)
        _push_theirs(clone, "main", {".sdlc/config.toml": GITHUB}, "Back to local")
        _git(root, "pull", "-q", "--ff-only", "origin", "main")
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["state"] == "merged", out
        assert sha in _git(root, "rev-list", "main") and _line(root, "main")[0] == "Back to local"
    '''
    s=s.replace(marker,one+marker)
    # reuse the spy
    s=s.replace('''    ran, run = [], subprocess.run

        def seen(args, *rest, **more):
            if isinstance(args, list) and args[:1] == ["git"]:
                ran.append(args[3:])
            return run(args, *rest, **more)

        monkeypatch.setattr(subprocess, "run", seen)
        assert _close''','''    ran = _spied(monkeypatch)
        assert _close''')
    p.write_text(s,encoding="utf-8")
    EOF
    uv run --group dev ruff format -q tests scripts; uv run --group dev ruff check scripts tests | tail -20; uv run --group dev pytest -q tests/test_pull_request.py -k "local or unknown_land or turns_it or goes_back or check_writes or changed_deploy or merged_change or drop or forced" 2>&1 | grep -E "^E  |^FAILED|passed|failed|Error" | head -60
Exit: 0
Output:
    All checks passed!
    20 passed, 71 deselected in 31.60s

### Call 93

Command:
    grep -n "^def closed_changes" -A75 scripts/sdlc.py; grep -n "close_at" scripts/*.py | grep -v "^scripts/sdlc.py:88[0-9][0-9]"; grep -n "_change_base(" scripts/*.py; sed -n 2370,2400p scripts/retro.py
Exit: 0
Output:
        # A change's span ends at its `Close` commit and starts `elapsed` minutes before it; its
        # concurrency is the most spans open at once while it was, its own included.
        spans = []
        for c in measured:
            end = datetime.fromisoformat(c["close_at"]) if c.get("close_at") else None
            if end:
                spans.append((end - timedelta(minutes=totals(c)["elapsed"]), end, c))
        at_once = []
        for start, end, c in spans:
            points = sorted(s for s, _, _ in spans if start <= s <= end) or [start]
            most = max(sum(1 for s, e, _ in spans if s <= p <= e) for p in [start, *points])
            at_once.append((most, c))
        counts = [n for n, _ in at_once]
        out["wip"] = {
            "spans": len(at_once),
            "median": statistics.median(counts) if counts else None,
            "max": max(counts, default=None),
        }
        rows: dict[str, list[dict]] = {"1": [], "2": [], "3+": []}
        for n, c in at_once:

### Call 94

Command:
    sed -n 14205,14330p scripts/sdlc.py; grep -n "def column" -A50 scripts/sdlc.py; grep -n "def next_action" -A30 scripts/board.py; sed -n 1360,1400p scripts/board.py; sed -n 464,530p scripts/board.py; grep -n "def by_way" -A40 scripts/retro.py; grep -n '"speed":' -B2 -A14 scripts/retro.py; grep -n '^def report_figures' -A60 scripts/retro.py
Exit: 0
Output:
    3916-    process = process_views(
    3917-        changes, dropped, rework, questions, bugs, since, today, previous, splits
    3918-    )
    3919-    ways = by_way(changes, process["lead"], cost.pop("_landed"), bugs, since, today)
    3920-    shown = _surface(home, cfg, changes, since) if surface else None
    3921-    last = _last_rows(home, since)
    3922-    harness, harness_problems = harness_figures(home)
    3923-    card = scorecard(
    3924-        process, autonomy, ways, cost, workarounds, shown if sdlc._own_repo(home) else None,
    3925-        last["scorecard"],
    3926-    )  # fmt: skip
    3927-    return {
    3928-        "since": since, "changes": changes, "dropped": dropped, "bases": bases, "rows": rows,
    3929-        "paths": paths, "diffs": diffs, "rework": rework, "questions": questions, "bugs": bugs,
    3930-        "previous": previous, "value": value, "process": process,
    3931-        "metrics": metrics_summary(changes, cfg["metrics"]["stop_allowance"]),
    3932-        "cost": cost, "by_way": ways, "autonomy": autonomy, "spec": spec,
    3933-        "pipeline": pipeline, "workarounds": workarounds, "subtraction": subtraction,
    3934-        "spend": _spend(home, cfg, changes, diffs), "surface": shown, "scorecard": card,
    3935-        "experience_last": last["experience"],

### Call 95

Command:
    grep -n '"speed"' scripts/retro.py; sed -n 3618,3700p scripts/retro.py; grep -n '^def retro(' -A5 scripts/retro.py; grep -n '"pipeline":\|"by_way":' scripts/retro.py; sed -n 14126,14204p scripts/sdlc.py; sed -n 14470,14545p scripts/sdlc.py; grep -n "issue" scripts/board.html | head -20; grep -n "def _median" -A8 scripts/retro.py
Exit: 0
Output:
                "now": a["now"],
            }  # fmt: skip
            # A landing in flight, and a record that won't read, as the board reads them.
    361:/* The issue's button, in Raw's style (457 R14). */
    362:.d-issue {
    366:.d-head a.d-issue { color: var(--ink); }
    367:.d-issue:hover, .d-issue:focus-visible { border-color: var(--accent); outline: none; }
    1080:// foot; and, when the change has a GitHub issue, a button that opens it in a new tab, its number
    1090:    link: c.issue ? h("a", { class: "d-issue", href: c.issue, target: "_blank", rel: "noopener noreferrer" },
    1091:      icon("github", "GitHub"), `GitHub issue #${parseInt(c.id, 10)}`) : null,
    1277:    ...(r.issues || []).map((n) => `Issue: #${n}`),
    2410:def _median(values: list):
    2411-    """The median of `values`, None with none."""
    2412-    return statistics.median(values) if values else None
    2413-
    2414-
    2415-def _no_way(way: str) -> dict:
    2416-    """Why a figure of one way is null when the window closed no change built that way: the one
    2417-    reason the escape rate and the lead time by way both give."""
    2418-    return {f"no {way} change in the window": 0}

### Call 96

Command:
    grep -n "^def put_back" -A24 scripts/sdlc.py; sed -n 14560,14640p scripts/sdlc.py; grep -n "put_back" scripts/*.py | head -30; sed -n 5140,5175p scripts/retro.py; sed -n 1080,1100p scripts/board.html; grep -n "next" scripts/board.html | sed -n 1,25p; sed -n 1395,1402p scripts/board.py; grep -n "def _pipeline_speed_text" -A6 scripts/retro.py
Exit: 0
Output:
    1304:    ? h("div", { class: "next-box" },
    1305:      h("p", {}, "Next up, as status ranks it: ", h("strong", {}, next.id ? `${next.id} ${next.title}` : next.title)),
    1306:      copyable(next.command))
    1307:    : h("p", {}, "Nothing ready to start next."));
    1315:      h("ul", {}, g.shown.map((r) => seedRow(r, next))),
            return f"{step} for {what}, then /sdlc:ship, or /sdlc-factory:land with the others ready"
        if stage == "test" and (restart := [n for n in entry.get("needs") or []
                                            if n.startswith("restart it: ")]):  # fmt: skip
            # The approach to reconsider, answered with a restart (465 R9): its build offers it.
            return f"{restart[0].removeprefix('restart it: ')} restarts it from its spec"
        if stage == "test" and entry.get("unbuilt"):
            # Answers the build doesn't follow (456 R6): a patch round builds them first.
            return f"/sdlc-factory:build {entry['id']} builds them, then /sdlc-factory:land"
    3000:def _pipeline_speed_text(pipeline: dict | None, window: dict) -> str:
    3001-    """Speed's pipeline part: the gates' seconds and slot waits (the round checks' apart, 321),
    3002-    this window's and the last's, and the landing's gates, ejections, bisections, base moves,
    3003-    accept stops and conflicts, each with its `n`; with no factory change, a sentence saying so
    3004-    (`_no_factory_text()`)."""
    3005-    if pipeline is None:
    3006-        return ""

### Call 97

Command:
    sed -n 1040,1079p scripts/board.html; grep -n "\.link" scripts/board.html; grep -n "next_action(" scripts/board.py; grep -n "def _step_of\|\"action\"\|\"row\"" scripts/board.py; sed -n 700,790p scripts/board.py; grep -n "d-issue\|issue" tests/test_board*.py | head
Exit: 0
Output:
                    ids = []
            words = "Escalated · " + " · ".join(parts)
        elif unbuilt:
            state, icon, words, covered = "unbuilt", "wrench", UNBUILT_ROW, unbuilt
        elif column == "ready" and entry.get("answered"):
            state, icon, words = "answered", "flag-check", "Escalated, answered · land it"
        elif column == "ready" and entry.get("mode") == "factory" and entry.get("decision") == "READY":
            state, icon, words = "approved", "check", "Approved · land it"
        elif column == "stalled" and stall:
            state, words = "stalled", f"Stalled at {stall['step']} for {idle}"
    tests/test_board.py:155:    assert one["undone"] == ["say why a draft closes"] and one["issue"] is None
    tests/test_board.py:565:def test_a_change_s_issue_link_is_built_from_the_remote_only_when_github_numbers_it(
    tests/test_board.py:570:    assert board._issue_base(repo, cfg) is None, "local numbering has no issue to link"
    tests/test_board.py:572:    assert board._issue_base(repo, cfg) == "https://github.com/someone/drafts/issues/"
    tests/test_board.py:574:        _cards(repo)["002-draft-history"]["issue"] == "https://github.com/someone/drafts/issues/2"
    tests/test_board.py:5278:    known = {**SEED_ROWS[2], "priority": 2, "issues": [12], "after": ["Name the draft helper"]}
    tests/test_board.py:7104:     "theme": "drafts", "age_days": 3, "issues": [], "after": [], "group": "ready",
    tests/test_board.py:7107:     "theme": "drafts", "age_days": 1, "issues": [], "after": [], "group": "decide",
    tests/test_board.py:7110:     "age_days": 5, "issues": [], "after": [], "group": "ready",
    tests/test_board.py:7113:     "theme": "drafts", "age_days": 2, "issues": [], "after": [], "group": "ready",

### Call 98

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    p=Path("tests/test_pull_request.py"); s=p.read_text(encoding="utf-8")
    s=s.replace("import subprocess\nfrom pathlib import Path\n","import subprocess\nfrom datetime import date\nfrom pathlib import Path\n",1)
    s+='''

    # ---------------------------------------------------------------- phase 5: the readers


    def _landed_after_review(tmp_path, fake, remote, capsys, monkeypatch) -> tuple[Path, str]:
        """A change proposed on 2027-01-03 and merged by GitHub on 2027-01-05, on a base another change
        moved in between, and closed."""
        root = _repo(tmp_path)
        with monkeypatch.context() as m:
            m.setenv("GIT_AUTHOR_DATE", "2027-01-03T09:00:00+00:00")
            _, branch = _proposed(root, capsys, monkeypatch)
        _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\\n"}, "Theirs")
        _merge(tmp_path, remote, fake, branch)
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        return root, branch


    def test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R23: with a two-day review, the landing's date is GitHub's merge, `measured_at` the
        proposal's, and the retrospective's span ends there."""
        root, branch = _landed_after_review(tmp_path, fake, remote, capsys, monkeypatch)
        (rec,) = sdlc.closed_changes(root, None, "main")
        assert rec["name"] == branch and rec["close_date"] == "2027-01-05"
        assert rec["close_at"].startswith("2027-01-05T09:00:00")
        assert rec["measured_at"].startswith("2027-01-03T09:00:00")
        # Two changes built one after the other, the first landing two days after it was proposed: a
        # span that ended at the landing would cover the second's.
        second = {**rec, "close_at": "2027-01-05T09:30:00+00:00",
                  "measured_at": "2027-01-05T09:30:00+00:00"}  # fmt: skip
        totals = {"elapsed": 60, "agent": 1, "response": 1, "away": 1}
        rows = [{**r, "metrics": {**r["metrics"], "coverage": "full", "totals": totals}}
                for r in (rec, second)]  # fmt: skip
        assert _wip(rows)["max"] == 1
        assert _wip([{**r, "measured_at": r["close_at"]} for r in rows])["max"] == 2


    def _wip(changes: list[dict]) -> dict:
        process = sdlc.retro.process_views(
            changes, [], {"links": [], "reworked": 0, "per_change": 0}, [], {}, None, date(2027, 1, 6),
            None, {},
        )  # fmt: skip
        return process["wip"]


    def test_a_change_s_paths_leave_out_the_base_it_landed_on(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R24: counted back from `commits=`: what landed under it while it waited isn't its own."""
        root, branch = _landed_after_review(tmp_path, fake, remote, capsys, monkeypatch)
        (rec,) = sdlc.closed_changes(root, None, "main")
        base = sdlc._change_base(root, branch, rec["sha"], rec["close_sha"])
        assert _git(root, "show", "-s", "--format=%s", base) == "Theirs"
        paths = sdlc.change_paths(root, rec)
        assert "thing.txt" in paths and "theirs.txt" not in paths


    def test_the_retrospective_counts_the_review_wait(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R25: how many landed through a PR and their median wait, approvals and rounds `unmeasured`,
        in a window that has one."""
        root, _ = _landed_after_review(tmp_path, fake, remote, capsys, monkeypatch)
        cfg = sdlc.load_config(root)[0]
        out = sdlc.retro.retro(root, cfg, date(2027, 1, 6))
        assert out["pull_requests"] == {
            "landed": 1, "review_wait_hours": 48.0, "approvals": "unmeasured", "rounds": "unmeasured",
        }  # fmt: skip
        monkeypatch.chdir(root)
        capsys.readouterr()
        sdlc.retro.cmd_retro(root, False, True)
        report = capsys.readouterr().out
        assert "Landed through a pull request: 1" in report and "48.0 hours" in report


    def test_a_window_with_no_pull_request_says_nothing_of_them(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R25: no key and no line."""
        root = _repo(tmp_path, GITHUB + "[git]\\npush = []\\n")
        _shipped(root)
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date.today())
        assert len(out["changes"]) == 1 and "pull_requests" not in out
        capsys.readouterr()
        sdlc.retro.cmd_retro(root, False, True)
        assert "pull request" not in capsys.readouterr().out


    def _said(root: Path, capsys, monkeypatch) -> tuple[str, dict]:
        """The change's line under `status`'s Landing, and its card on the board."""
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        capsys.readouterr()
        sdlc.main()
        shown = capsys.readouterr().out.split("■ Landing: 1")[1].split("■")[0]
        (card,) = [c for c in sdlc.board.state(root)["changes"] if c["id"] == "001"]
        return shown, card


    def test_status_and_the_board_say_what_a_proposed_change_waits_on(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R26: under Landing, from the record alone, no call to the tracker for it: waiting, then each
        reading close left behind with its own next step."""
        root = _repo(tmp_path)
        _, branch = _proposed(root, capsys, monkeypatch)
        url = fake()["prs"][0]["url"]
        calls = len(fake.ran("pr"))
        record = root / ".git" / "sdlc-proposals.json"
        entry = _record(root)[branch]
        for seen, words, step in (
            ({}, "waiting on review", None),
            ({"state": "closed"}, "pull request closed", "/sdlc:drop 001"),
            ({"problem": "conflict"}, "conflicts with", "/sdlc:ship 001"),
            ({"state": "merged", "problem": "shape"}, "won't count it", "close 001 --unrecorded"),
            ({"state": "merged"}, "merged", "/sdlc:close 001"),
        ):
            said = {**entry, "seen": {**entry["seen"], **seen}}
            record.write_text(json.dumps({branch: said}), encoding="utf-8")
            shown, card = _said(root, capsys, monkeypatch)
            assert words in shown and url in shown and (step is None or step in shown), shown
            assert card["column"] == "landing" and words in card["proposal"]["said"], card
            assert card["proposal"]["url"] == url and (step is None or step in card["next"])
            assert card["next"] == card["proposal"]["said"]
        assert len(fake.ran("pr")) == calls


    def test_a_local_close_is_shown_as_before(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """R26: a shipped change with no proposal still says `/sdlc:close`, in either mode."""
        for config in (GITHUB, PR):
            home = tmp_path / str(len(config))
            home.mkdir()
            fake.set(issues=[])
            root = _repo(home, config)
            _shipped(root)
            shown, card = _said(root, capsys, monkeypatch)
            assert shown.split() == ["001", "thing", "→", "/sdlc:close", "001"]
            assert card["next"] == "/sdlc:close 001" and card["proposal"] is None


    # ---------------------------------------------------------------- the lifecycle's table


    def test_the_proposal_table_names_only_its_own_states() -> None:
        """R27: every move is between declared states, by a real command or by hand, each state can be
        reached and left, and the guards name states."""
        table = sdlc.run_records.PROPOSAL_LIFECYCLE
        known = {None, *table["states"]}
        assert None not in table["states"]
        for source, to, by in table["transitions"]:
            assert {source, to} <= known and (by == "by hand" or by in sdlc.COMMANDS)
        assert {t for _, t, _ in table["transitions"]} == known
        assert {s for s, _, _ in table["transitions"]} == known
        assert table["refreshes"] == ("stale",) and table["finishes"] == ("merged",)


    @pytest.mark.parametrize(
        "entry, answer, moved, state",
        [
            (None, "open", False, None),
            ({"close": "a"}, None, True, None),
            ({"number": 1}, "open", False, "proposed"),
            ({"number": 1}, "open", True, "stale"),
            ({"number": 1}, "merged", True, "merged"),
            ({"number": 1}, "closed", False, "closed"),
            ({"number": 1}, "unknown", False, "proposed"),
            ({"number": 1, "seen": {"state": "closed"}}, "open", False, "proposed"),
            ({"number": 1, "seen": {"state": "closed"}}, None, False, "closed"),
            ({"number": 1, "seen": {"state": "merged"}}, "unknown", False, "merged"),
        ],
    )
    def test_the_proposal_s_state(entry, answer, moved, state) -> None:
        """R27: the pure reader, over every state, a reopened PR and an answer that wasn't read."""
        assert sdlc.run_records.proposal_state(entry, answer, moved) == state
    '''
    p.write_text(s,encoding="utf-8")
    EOF
    uv run --group dev ruff format -q tests; uv run --group dev ruff check tests | tail; uv run --group dev pytest -q tests/test_pull_request.py -k "dated_by or paths_leave or retrospective or no_pull_request_says or status_and or shown_as_before or proposal_table or proposal_s_state" 2>&1 | grep -E "^E  |^FAILED|passed|failed|Error" | cut -c1-300 | head -60
Exit: 0
Output:
    All checks passed!
    E       KeyError: 'measured_at'
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:1412: KeyError
    E       AssertionError: assert 'init' == 'Theirs'
    E
    E         - Theirs
    E         + init
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:1439: AssertionError
    E       KeyError: 'pull_requests'
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:1452: KeyError
    E       AttributeError: module 'sdlc_pr' has no attribute 'board'
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:1483: AttributeError
    E       AttributeError: module 'sdlc_pr' has no attribute 'board'
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/tests/test_pull_request.py:1483: AttributeError
    FAILED tests/test_pull_request.py::test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal
    FAILED tests/test_pull_request.py::test_a_change_s_paths_leave_out_the_base_it_landed_on
    FAILED tests/test_pull_request.py::test_the_retrospective_counts_the_review_wait
    FAILED tests/test_pull_request.py::test_status_and_the_board_say_what_a_proposed_change_waits_on
    FAILED tests/test_pull_request.py::test_a_local_close_is_shown_as_before - At...
    5 failed, 12 passed, 91 deselected in 11.92s

### Call 99

Command:
    grep -n "board = \|_load_board\|board\.py" scripts/sdlc.py | head; sed -n 1,60p tests/test_board.py | grep -n "load\|board" ; sed -n 1875,1890p scripts/board.html; grep -n "d-links" scripts/board.html | head; sed -n 1101,1135p scripts/board.html; sed -n 6102,6125p scripts/retro.py; grep -n "^def process_views" -A12 scripts/retro.py; sed -n 640,656p scripts/board.py; grep -n "Sdlc-Base" -B3 -A8 scripts/metrics.py | head -60
Exit: 0
Output:
    2287-    None with none; the rest count every change. No figure combines them into one."""
    2288-
    2289-    def median(values: list) -> float | None:
            entry["now"] = datetime.fromtimestamp(now, UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
        fields = read(
            sdlc.run_records.OWED.as_posix(),
            lambda: (stall or sdlc._stall_reading(home))(folder, entry),
            {"owed": None, "live": None, "autopilot_held": False},
        )
        entry.update(fields)
        entry["stalled"] = sdlc.stalled_of(entry)
        # What it needs from the person, by the rules `status` reads too, and whether an escalation
        # is answered: read from its files on every request, never stamped.
        entry["needs"] = sdlc.needs_of(entry)
        entry["answered"] = sdlc.answered(entry)
        entry.update(unbuilt_row(entry))
        entry["next"] = next_action(entry)
        entry["column"] = sdlc.column(entry)
        # Its one row of what it waits on (457), read last, from what is set above.
        entry["yours"] = yours(entry)

### Call 100

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("scripts/sdlc.py",[
    ('''    one, and its parent, the change's own commit, holds the intent. First parent only: close
        fast-forwards, so the base's own line is every change in order. `read=False` skips the
        intents, for a count. Each record adds the `Close` commit's sha and date (`close_sha`,
        `close_date`); `sha` is the change's own commit.''','''    one, and its parent, the change's own commit, holds the intent. First parent only: close
        fast-forwards, and a pull request merges by rebase (527), so the base's own line is every
        change in order. `read=False` skips the intents, for a count. Each record adds the `Close`
        commit's sha and date (`close_sha`, `close_date`), and `measured_at`, its author date, when
        close counted the numbers on it: the same moment as a local landing, and the proposal's, not
        GitHub's merge, for one through a pull request; `sha` is the change's own commit.'''),
    ('''    fmt = "--format=%h%x00%p%x00%cs%x00%cI%x00%s"
        log = _git(home, "log", "--first-parent", "--reverse", fmt, span) or ""
        found = []
        for line in log.splitlines():
            close_sha, parent, close_date, close_at, subject = (line.split("\\x00") + [""] * 4)[:5]
    ''','''    fmt = "--format=%h%x00%p%x00%cs%x00%cI%x00%aI%x00%s"
        log = _git(home, "log", "--first-parent", "--reverse", fmt, span) or ""
        found = []
        for line in log.splitlines():
            close_sha, parent, close_date, close_at, measured_at, subject = (
                line.split("\\x00") + [""] * 5
            )[:6]
    '''),
    ('''                {**rec, "close_sha": close_sha, "close_date": close_date, "close_at": close_at}
    ''','''                {**rec, "close_sha": close_sha, "close_date": close_date, "close_at": close_at,
                     "measured_at": measured_at}
    '''),
    ('''    misses any commit the change made before its folder; `rev` is the change's own commit once
        its branch is gone, as retro reads it. None when nothing says."""
    ''','''    misses any commit the change made before its folder; `rev` is the change's own commit once
        its branch is gone, as retro reads it. One landed through a pull request (527) is counted back
        from its `Close` by its own `commits=`: GitHub may have put it on a newer base than the one its
        `Sdlc-Base:` line names, whose changes aren't its own. None when nothing says."""
    '''),
    ('''    for ref in (said.get("base"), BASE_REF + branch):
    ''','''    via = said.get("landedvia") or {}
        if via.get("way") == "pr" and isinstance(via.get("commits"), int):
            if sha := _git(main, "rev-parse", "--verify", "-q", f"{close}~{via['commits'] + 1}"):
                return sha
        for ref in (said.get("base"), BASE_REF + branch):
    '''),
    ('''def deploy_ended(entry: dict) -> str:''','''def proposal_said(change: str, entry: dict | None, behind: int | None = None) -> dict | None:
        """What a shipped change waiting on its pull request waits on, for `status` and the board, from
        its record alone: `{said, url}`, the words with the next step in them when there is one, and the
        pull request's link; None with no record. It is what close last saw, never what GitHub says
        now, so a merge shows only as the wait it was until close reads it."""
        if entry is None:
            return None
        number, seen, url = change.split("-")[0], entry.get("seen") or {}, entry.get("url")
        state = run_records.proposal_state(entry, None, False)
        again = f"/sdlc:close {number}"
        if state is None:
            said = f"its pull request isn't open yet: {again}"
        elif seen.get("problem") == "shape":
            said = (
                "merged in a shape that won't count it: "
                f"`sdlc.py close {number} --unrecorded` finishes it"
            )
        elif state == "merged":
            said = f"merged: {again} finishes it"
        elif state == "closed":
            said = f"pull request closed: /sdlc:drop {number} ends it, or reopen it, then {again}"
        elif seen.get("problem") == "conflict" or seen.get("mergeable") == "conflicting":
            said = f"conflicts with the base branch: /sdlc:ship {number}, then {again}"
        elif behind:
            said = f"waiting on review, behind by {behind}: {again} brings it up to date"
        else:
            said = "waiting on review"
        return {"said": said, "url": url}


    def deploy_ended(entry: dict) -> str:'''),
    ('''    runs on a put-back one, the wait for it in place of both (`patching_step()`, 519)."""
    ''','''    runs on a put-back one, the wait for it in place of both (`patching_step()`, 519). One waiting
        on a pull request says so instead, with its link (`proposal_said()`, 527)."""
    '''),
    ('''    mark = "  (dropped)" if rec.get("kind") == "dropped" else ""
        if not mark''','''    if waits := rec.get("proposal"):
            return f"    {rec['id']}  {rec['slug']:<28} → {waits['said']}  {waits['url'] or ''}".rstrip()
        mark = "  (dropped)" if rec.get("kind") == "dropped" else ""
        if not mark'''),
    ('''    for rec in a["ready"]:
            # A shipped change whose landing stopped''','''    proposed = proposals(home)
        for rec in a["ready"]:
            # One waiting on its pull request (527), from close's record: nothing asks GitHub here.
            entry = proposed.get(rec["branch"]) if rec["kind"] == "shipped" else None
            rec["proposal"] = proposal_said(rec["branch"], entry, rec.get("behind"))
            # A shipped change whose landing stopped'''),
    ])
    edit("scripts/board.py",[
    ('''    # When it was opened (455 R9), for its foot and its wait.
    ''','''    # What it waits on through a pull request (527), as `status` says it, from close's record.
        entry["proposal"] = read(
            "its proposal",
            lambda: sdlc.proposal_said(name, sdlc.proposals(home).get(name), entry["behind"])
            if rec["stage"] == "shipped" else None,
            None,
        )  # fmt: skip
        # When it was opened (455 R9), for its foot and its wait.
    '''),
    ('''    if stage in CLOSED:
            return (
                f"/sdlc-factory''','''    if stage in CLOSED and entry.get("proposal"):
            # Waiting on its pull request (527): what close last saw, and the step past it if any.
            return entry["proposal"]["said"]
        if stage in CLOSED:
            return (
                f"/sdlc-factory'''),
    ('''    under way, shipped or dropped, a factory stop, a decision
    ''','''    under way, a pull request it waits on (527), shipped or dropped, a factory stop, a decision
    '''),
    ])
    edit("scripts/board.html",[
    ('''  $("d-links").replaceChildren(...(head.link ? [head.link] : []));
    ''','''  $("d-links").replaceChildren(...head.links);
    '''),
    ('''    link: c.issue ? h("a", { class: "d-issue", href: c.issue, target: "_blank", rel: "noopener noreferrer" },
          icon("github", "GitHub"), `GitHub issue #${parseInt(c.id, 10)}`) : null,
    ''','''    links: [
          c.issue ? h("a", { class: "d-issue", href: c.issue, target: "_blank", rel: "noopener noreferrer" },
            icon("github", "GitHub"), `GitHub issue #${parseInt(c.id, 10)}`) : null,
          // The pull request it waits on (527), only as a link GitHub gave: never another scheme.
          c.proposal && /^https:\\/\\//.test(c.proposal.url || "") ? h("a", { class: "d-issue", href: c.proposal.url,
            target: "_blank", rel: "noopener noreferrer" }, icon("github", "GitHub"), "Pull request") : null,
        ].filter(Boolean),
    '''),
    ('''    c.shipping ? h("div", { class: "meta" }, `shipping: ${c.shipping.step}`) : null,
    ''','''    c.shipping ? h("div", { class: "meta" }, `shipping: ${c.shipping.step}`) : null,
        // What it waits on through a pull request (527), its link in the drawer.
        c.proposal ? h("div", { class: "meta" }, c.proposal.said) : null,
    '''),
    ])
    edit("scripts/retro.py",[
    ('''        end = datetime.fromisoformat(c["close_at"]) if c.get("close_at") else None
    ''','''        # When its numbers were counted: days before it landed, for one a pull request held (527).
            at = c.get("measured_at") or c.get("close_at")
            end = datetime.fromisoformat(at) if at else None
    '''),
    ('''def _median(values: list):
    ''','''def pull_requests(changes: list[dict]) -> dict | None:
        """How the window's changes that landed through a pull request (527) did, None with none:
        `landed`, how many; `review_wait_hours`, the median time from the proposal (the `Close`
        commit's author date) to GitHub's merge (its committer date); and what no commit records, each
        `unmeasured`, never 0. Pure."""
        waits = [
            (datetime.fromisoformat(c["close_at"]) - datetime.fromisoformat(c["measured_at"]))
            for c in changes
            if ((c.get("metrics") or {}).get("landedvia") or {}).get("way") == "pr"
        ]
        if not waits:
            return None
        hours = round(_median([w.total_seconds() / 3600 for w in waits]), 1)
        return {"landed": len(waits), "review_wait_hours": hours, "approvals": "unmeasured",
                "rounds": "unmeasured"}  # fmt: skip


    def _pull_text(pulls: dict | None) -> str:
        """Speed's line on the changes a pull request landed; "" with none in the window."""
        if not pulls:
            return ""
        return (
            f"Landed through a pull request: {pulls['landed']}, waiting a median "
            f"{pulls['review_wait_hours']} hours from the proposal to the merge. Approvals and review "
            "rounds are unmeasured: no commit records them."
        )


    def _median(values: list):
    '''),
    ('''            _pipeline_speed_text(pipeline, w),
            ]  # fmt: skip
    ''','''            _pipeline_speed_text(pipeline, w), _pull_text(figures.get("pull_requests")),
            ]  # fmt: skip
    '''),
    ('''        "cost": cost, "by_way": ways, "autonomy": autonomy, "spec": spec,
    ''','''        "cost": cost, "by_way": ways, "autonomy": autonomy, "spec": spec,
            "pull_requests": pull_requests(changes),
    '''),
    ('''        "by_way": f["by_way"],
            "report"''','''        "by_way": f["by_way"],
            # Only where one landed that way, so a repo that never proposes one reads as before.
            **({"pull_requests": f["pull_requests"]} if f["pull_requests"] else {}),
            "report"'''),
    ])
    edit("tests/test_pull_request.py",[
    ("    (card,) = [c for c in sdlc.board.state(root)","    (card,) = [c for c in board.state(root)"),
    ("sdlc = _load()\n","sdlc = _load()\nboard = sdlc._load_board()\n"),
    ])
    EOF
    uv run --group dev ruff format -q scripts tests; uv run --group dev ruff check scripts tests | tail; uv run --group dev pytest -q tests/test_pull_request.py -k "dated_by or paths_leave or retrospective or no_pull_request_says or status_and or shown_as_before or proposal_table or proposal_s_state" 2>&1 | grep -E "^E  |^FAILED|passed|failed|Error" | cut -c1-300 | head -60; grep -n "Sdlc-Landed\|Sdlc-Base" -r scripts/metrics.py docs/*.md | head
Exit: 0
Output:
    8910 |     the retrospective from its own boundary. No base branch, no changes."""
    8911 |     if not trunk:
         |

    Found 2 errors.
    E       TypeError: string indices must be integers, not 'str'
    <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/scripts/retro.py:2332: TypeError
    FAILED tests/test_pull_request.py::test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal
    1 failed, 16 passed, 91 deselected in 13.59s
    docs/FEATURES.md:73:- **`landed`**: committed on the base branch: a change's own commit, then its `Close` commit. Specified: `docs/REFERENCE.md`. Depends on: `change`, `Sdlc-Landed`.
    docs/FEATURES.md:115:- **`/sdlc-factory:land`**: lands a batch of ready changes as one train: each shipped and closed in order, the gate run at the tip. Overlaps: `command:ship` (unevaluated), `command:steward` (unevaluated). Specified: `pl
    docs/FEATURES.md:116:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans
    docs/FEATURES.md:217:- **`Sdlc-Base`**: where the change's branch started, so its size is all of its commits. Specified: `scripts/sdlc.py`. Depends on: `change`.
    docs/FEATURES.md:219:- **`Sdlc-Landed`**: who gave a factory landing its approval: the person, the WAIT itself (`by=auto`, which keeps its name), or the factory's autopilot (`by=autopilot`), three values never read as one another. Specified
    scripts/metrics.py:195:A change `/sdlc-factory:land` landed may say on its `Sdlc-Landed` how many paths changed after its
    scripts/metrics.py:209:`Sdlc-Landed: by=<who>` has three values, each kept apart from the others: `person`, whose yes
    scripts/metrics.py:1509:    # Landed by `/sdlc-factory:land` (`Sdlc-Landed` on its commit): one gate stood for ship's and
    scripts/metrics.py:1930:# How a landing was gated, `Sdlc-Landed`'s `gate=` (484 R11): the factory's `landing.GATE_KINDS`,
    scripts/metrics.py:2244:    """`unreviewed=` from the branch tip's `Sdlc-Landed` set on `summary`'s totals, as a count or
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 101

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    s=Path("scripts/sdlc.py").read_text()
    i=s.index("    GitHub's merge, for one through a pull request; `sha` is"); j=s.index('    if not trunk:\n        return []\n    span',i)
    print(s[i:j])
    new='''    GitHub's merge, for one through a pull request; `sha` is the change's own commit. The release
        loop reads it from the last tag, the retrospective from its own boundary. No base branch, no
        changes."""
    '''
    s=s[:i]+new+s[j:]
    Path("scripts/sdlc.py").write_text(s,encoding="utf-8")
    edit("tests/test_pull_request.py",[('changes, [], {"links": [], "reworked": 0, "per_change": 0}, [], {}, None, date(2027, 1, 6),','changes, [], [], [], {}, None, date(2027, 1, 6),')]) if 'changes, [], {"links": []' in Path("tests/test_pull_request.py").read_text() else None
    EOF
    uv run --group dev ruff check scripts tests | grep -A3 -- "-->"; grep -n "def _wip" -A18 tests/test_pull_request.py; sed -n 190,216p scripts/metrics.py; grep -n "def cmd_land_check" -A60 plugins/factory/scripts/landing.py | head -110; grep -n "^CLOSE_KEYS" -B8 -A12 plugins/factory/scripts/landing.py; grep -rn "CLOSE_KEYS" tests | head
Exit: 0
Output:
    1242-# The close keys (452): what decides the host commands `sdlc.py close` runs for a landed change,
    1243-# its deploy and cleanup (read from the base branch before its merge) and its archive, push and
    1244-# the remote it pushes to (read from the main checkout as it starts; `release.remote`, D2), or how
    1245-# its deploy's exit is read (`land_deploy_handover`, read with the deploy, 522), so an earlier
    1246-# change in a batch sets them for a later close. Copies of `sdlc.py`'s `CONFIG_KEYS`
    1247-# names, pinned by a test.
    1248:CLOSE_KEYS = (
    1249-    ("commands", "land_deploy"), ("commands", "land_deploy_handover"),
    1250-    ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
    1251-    ("archive", "target"), ("archive", "command"), ("git", "push"), ("release", "remote"),
    1252-)  # fmt: skip
    1253-CLOSE_UNSET = "unset"
    1254-CLOSE_SAID = "sets what a close runs: "
    1255-
    1256-
    1257-# The Unicode categories a close key's value shows escaped: format characters, line and paragraph
    1258-# separators, and controls, of which `json.dumps` escapes only those below U+0020 (456 R25).
    1259-CLOSE_HIDDEN = ("Cc", "Cf", "Zl", "Zp")
    1260-
    tests/test_modules.py:1260:    keys = factory.landing.CLOSE_KEYS

### Call 102

Command:
    grep -n "^def _land_step\|^def cmd_land\b\|^def cmd_land(" -A55 plugins/factory/scripts/landing.py | head -150; grep -n "^def _land_close_step" -A40 plugins/factory/scripts/landing.py; grep -n "^def _train_begin" -A40 plugins/factory/scripts/train.py; grep -n "^def preview" -A50 plugins/factory/scripts/autopilot.py; grep -n "^def begin_refusals" -A40 plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    2219-        refusals.append("the bounds need a dollar cap (--usd)")
    2220-    if not bounds["hours"] or bounds["hours"] <= 0:
    2221-        refusals.append("the bounds need hours (--hours)")
    2222-    if bounds["level"] not in LEVELS:
    2223-        refusals.append(f"--level is one of {', '.join(map(str, LEVELS))}")
    2224-    state = read_state(main)
    2225-    if state is not None and not state.get("ended"):
    2226-        refusals.append("an autopilot run is under way: --run resumes it, or --cancel ends it")
    2227-    return refusals
    2228-
    2229-
    2230-def cmd_autopilot(
    2231-    root: Path, mode: str, seeds: list[str] | None = None, themes: list[str] | None = None,
    2232-    usd: float | None = None, hours: float | None = None, level: int | None = None,
    2233-    goal: str | None = None, ranking: str | None = None,
    2234-) -> int:  # fmt: skip
    2235-    """`autopilot --preview|--begin|--run|--cancel|--summary`: the one WAIT's words, the run's
    2236-    state fixed after the yes, the loop under its lock, its off switch, and what it did.
    2237-    `ranking` is `--begin`'s `--ranking`, the hash of the ranking the preview showed (513)."""
    2238-    main = _main(root)

### Call 103

Command:
    python3 - <<'EOF'
    from pathlib import Path
    s=Path("scripts/sdlc.py").read_text()
    a='''    if via.get("way") == "pr" and isinstance(via.get("commits"), int):
            if sha := _git(main, "rev-parse", "--verify", "-q", f"{close}~{via['commits'] + 1}"):
                return sha
    '''
    assert a in s
    s=s.replace(a,'''    count = via.get("commits") if via.get("way") == "pr" else None
        past = f"{close}~{count + 1}" if isinstance(count, int) else None
        if past and (sha := _git(main, "rev-parse", "--verify", "-q", past)):
            return sha
    ''')
    Path("scripts/sdlc.py").write_text(s,encoding="utf-8")
    EOF
    sed -n 1235,1290p tests/test_modules.py; grep -n "land_deploy" tests/test_land.py | head -8; grep -n "land_deploy" tests/test_train.py tests/test_autopilot.py| head; grep -n "^def \(_repo\|repo\|ready\|_ready\|_land_check\|land_check\|_check\|_begin\|_preview\|_host\)" tests/test_land.py tests/test_train.py tests/test_autopilot.py; grep -n "refusals" plugins/factory/skills/land/*.md plugins/factory/skills/autopilot/*.md | head
Exit: 0
Output:
    7437:        {"commands": {"land_deploy": hidden}}, "commands", "land_deploy"
    7452:        {"commands": {"land_deploy": "make\x7fdeploy\x85 {id}\tthen"}}, "commands", "land_deploy"
    7460:    """452 R1, R6: a change whose own config sets `land_deploy` and `git.push` carries one
    tests/test_train.py:327:        f"[commands]\nland_deploy = 'sh \"{deploy.as_posix()}\"'\n"
    tests/test_autopilot.py:4059:    """448 R14: with the base branch's `land_deploy` set, the question names the command its yes
    tests/test_autopilot.py:4065:    _on_main(root, "[commands]\nland_deploy = '! make deploy {id}'\n", "config.toml")
    tests/test_autopilot.py:4223:    both = asked(cleanup + "close_cleanup_runs = true\nland_deploy = 'make deploy {id}'\n")
    tests/test_autopilot.py:4233:    said = 'sets what a close runs: commands.land_deploy: unset → "make deploy {id}"'
    tests/test_autopilot.py:4236:         "commands": [{"key": "commands.land_deploy", "base": "unset",
    tests/test_land.py:435:def _repo(tmp_path: Path) -> Path:
    tests/test_land.py:446:def _ready(
    tests/test_land.py:6582:def _checked_alone(tmp_path: Path, monkeypatch) -> tuple[Path, Path]:
    tests/test_train.py:805:def _repo(tmp_path: Path, check: str | None = None) -> Path:
    tests/test_train.py:823:def _ready(
    tests/test_train.py:947:def _begin(root: Path, capsys, by: str = "auto", *idents: str) -> dict:
    tests/test_train.py:4033:def _checks(tree: Path, *checks: tuple[str, str]) -> Path:
    tests/test_autopilot.py:1269:def _repo(tmp_path: Path, toml: str = ENABLED) -> Path:
    tests/test_autopilot.py:1404:def _begin(root: Path, capsys, usd: float = 50.0, **kw) -> dict:
    plugins/factory/skills/land/SKILL.md:191:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as
    plugins/factory/skills/autopilot/SKILL.md:189:refuses, show its refusals and stop.** Otherwise it writes the run's state in the git common dir,

### Call 104

Command:
    sed -n 7360,7414p tests/test_land.py; sed -n 7456,7490p tests/test_land.py; sed -n 940,975p tests/test_train.py; sed -n 4040,4080p tests/test_autopilot.py; sed -n 1404,1425p tests/test_autopilot.py; grep -n "asking_refusal" -A16 plugins/factory/scripts/landing.py | head -30; sed -n 100,135p plugins/factory/skills/land/SKILL.md; grep -n "def _close_stopped" -A14 plugins/factory/scripts/landing.py; grep -n "LANDING_NAMES = " -A4 tests/test_modules.py
Exit: 0
Output:
    3115:def _close_stopped(root: Path, folder: Path, why: str, plain: str | None = None) -> int:
    3116-    """A stop at the landing's close: recorded, the plain line (what failed and what to do, for the
    3117-    board) over the raw `why`, then amended in with the round it stopped on, as `_amend_record()`
    3118-    takes the rest, so the person's `/sdlc:ship` finds the worktree clean and `sdlc.py base` can
    3119-    rebase it. Nothing has landed yet, so the commit is still the branch's own; an amend that
    3120-    can't be made leaves the record uncommitted, as before."""
    3121-    factory._record_land(root, folder, "stop", [plain, why] if plain and plain != why else [why])
    3122-    _amend_record(root, folder)
    3123-    return factory.emit({"refusals": [why]}, 1)
    3124-
    3125-
    3126-def _train_followed(root: Path, state: dict, tip: str) -> None:
    3127-    """A move of the register alone (`register_only()`), followed without a re-stack: the train
    3128-    expects the new tip, and counts the move apart from `moves` (270 R2, R3)."""
    3129-    state["expected"] = tip
    137:LANDING_NAMES = {
    138-    "cmd_land",
    139-    "cmd_land_close",
    140-    "cmd_land_check",
    141-    "_train_moved",

### Call 105

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("tests/test_modules.py",[
    ("    assert len(keys) == 8 and len(set(keys)) == 8, keys\n","    assert len(keys) == 9 and len(set(keys)) == 9 and (\"git\", \"land\") in keys, keys\n"),
    ])
    p=Path("tests/test_land.py"); s=p.read_text(encoding="utf-8")
    s+='''

    # ---------------------------------------------------------------- landing through a pull request (527)


    def _pr_mode(root: Path) -> None:
        """Commit `[git] land = "pr"` on the base branch."""
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text('[git]\\nland = "pr"\\n', encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "land through a pull request")


    @pytest.mark.parametrize("step", ["land-check", "land", "land --close"])
    def test_the_factory_never_lands_in_pr_mode(tmp_path, capsys, step) -> None:
        """527 R28: each refuses before any write, naming the two steps that land a change by hand; a
        `pr` only the main checkout's own file holds changes nothing."""
        root = _repo(tmp_path)
        tree = _ready(root, "one", "one's")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text('[git]\\nland = "pr"\\n', encoding="utf-8")
        assert factory.landing.pr_mode_refusal(root, ["001"]) is None
        _pr_mode(root)
        before = _git(tree, "status", "--porcelain"), _git(root, "for-each-ref")
        call = {
            "land-check": (factory.landing.cmd_land_check, root, []),
            "land": (factory.landing.cmd_land, tree, "001", "person"),
            "land --close": (factory.landing.cmd_land_close, tree, "001"),
        }[step]
        code, out = _run(capsys, *call)
        assert code == 1 and len(out["refusals"]) == 1, out
        assert "/sdlc:ship 001, then /sdlc:close 001" in out["refusals"][0]
        assert "batch" not in out
        assert (_git(tree, "status", "--porcelain"), _git(root, "for-each-ref")) == before


    @needs_uv
    def test_a_change_that_turns_pr_mode_on_is_named_at_its_landing(tmp_path, capsys) -> None:
        """527 R28: `git.land` is a close key, so the landing's question says who sets it."""
        root = _repo(tmp_path)
        tree = _ready(root, "sets", "sets'")
        _sets(tree, '[git]\\nland = "pr"\\n')
        _, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        (entry,) = out["batch"]
        assert entry["commands"] == [{"key": "git.land", "base": "unset", "lands": '"pr"'}]
        assert out["clear"] is False and "git.land" in out["shown"]
    '''
    p.write_text(s,encoding="utf-8")
    p=Path("tests/test_train.py"); s=p.read_text(encoding="utf-8")
    s+='''

    def test_no_train_begins_in_pr_mode(tmp_path, capsys) -> None:
        """527 R28: with `[git] land = "pr"` on the base branch, `train --begin` refuses before it
        writes its state, naming the steps by hand."""
        root = _repo(tmp_path)
        _ready(root, "one", "a.txt", "one's\\n")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text('[git]\\nland = "pr"\\n', encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "land through a pull request")
        code, out = _run(capsys, factory.train.cmd_train, root, begin=["001"], by="auto")
        assert code == 1 and "/sdlc:ship 001, then /sdlc:close 001" in out["refusals"][0], out
        assert factory.read_train(root) is None
    '''
    p.write_text(s,encoding="utf-8")
    p=Path("tests/test_autopilot.py"); s=p.read_text(encoding="utf-8")
    s+='''

    @pytest.mark.parametrize("mode", ["preview", "begin"])
    def test_autopilot_never_runs_in_pr_mode(tmp_path, capsys, fake_sdlc, no_env, mode) -> None:
        """527 R28: with `[git] land = "pr"` on the base branch, neither asks nor writes a run."""
        root = _change(tmp_path)
        _on_main(root, ENABLED)
        _on_main(root, '[git]\\nland = "pr"\\n', "config.toml")
        code, out = _run(capsys, ap.cmd_autopilot, root, mode, None, ["drafts"], 20.0, 6.0, 1)
        assert code == 1 and "/sdlc:ship NNN, then /sdlc:close NNN" in " ".join(out["refusals"]), out
        assert out.get("question") is None and ap.read_state(root) is None
    '''
    p.write_text(s,encoding="utf-8")
    EOF
    sed -n 823,860p tests/test_train.py
    uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py -k "pr_mode or train_begins_in" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-200
Exit: 0
Output:
        )
    E       AttributeError: module 'factory_landing' has no attribute 'pr_mode_refusal'
    E       AttributeError: module 'factory_landing' has no attribute 'pr_mode_refusal'
    E       AttributeError: module 'factory_landing' has no attribute 'pr_mode_refusal'
    E       KeyError: 'commands'
    E       KeyError: "one's\n"
    E       AssertionError: {'goal': {'source': 'register', 'arg': 'theme:drafts', 'title': 'the drafts theme', 'serves': [], ...}, 'alternatives'...rafts'], 'usd': 20.0, 'hours': 6.0, ...}, 'config': {'e
    E       assert (0 == 1)
    E       AssertionError: {'refusals': ['the bounds need a goal (--goal), the one --preview named'], 'warnings': []}
    E       assert (1 == 1 and '/sdlc:ship NNN, then /sdlc:close NNN' in 'the bounds need a goal (--goal), the one --preview named')
    E        +  where 'the bounds need a goal (--goal), the one --preview named' = <built-in method join of str object at 0x1014e2530>(['the bounds need a goal (--goal), the one --preview named'])
    E        +    where <built-in method join of str object at 0x1014e2530> = ' '.join
    FAILED tests/test_land.py::test_the_factory_never_lands_in_pr_mode[land-check]
    FAILED tests/test_land.py::test_the_factory_never_lands_in_pr_mode[land] - At...
    FAILED tests/test_land.py::test_the_factory_never_lands_in_pr_mode[land --close]
    FAILED tests/test_land.py::test_a_change_that_turns_pr_mode_on_is_named_at_its_landing
    FAILED tests/test_train.py::test_no_train_begins_in_pr_mode - KeyError: "one'...
    FAILED tests/test_autopilot.py::test_autopilot_never_runs_in_pr_mode[preview]
    FAILED tests/test_autopilot.py::test_autopilot_never_runs_in_pr_mode[begin]
    7 failed, 831 deselected in 4.00s

### Call 106

Command:
    cd plugins/factory/scripts && grep -n "^def _base\|^def _git\b\|^def _git(\|SDLC_CONFIG\b.*=\|^import tomllib\|^def asking_refusal\|^def by_refusal" factory.py landing.py train.py autopilot.py; sed -n 1235,1300p landing.py; echo ------; sed -n 1893,1935p landing.py; echo -----; sed -n 2727,2775p landing.py; echo -----; sed -n 3165,3215p landing.py; echo ----; sed -n 460,500p train.py; echo; grep -n "^def preview\|^def begin_refusals" autopilot.py; sed -n 2118,2165p autopilot.py; echo ----; sed -n 2198,2240p autopilot.py
Exit: 0
Output:
            refusals.append("the bounds need hours (--hours)")
        if bounds["level"] not in LEVELS:
            refusals.append(f"--level is one of {', '.join(map(str, LEVELS))}")
        state = read_state(main)
        if state is not None and not state.get("ended"):
            refusals.append("an autopilot run is under way: --run resumes it, or --cancel ends it")
        return refusals


    def cmd_autopilot(
        root: Path, mode: str, seeds: list[str] | None = None, themes: list[str] | None = None,
        usd: float | None = None, hours: float | None = None, level: int | None = None,
        goal: str | None = None, ranking: str | None = None,
    ) -> int:  # fmt: skip
        """`autopilot --preview|--begin|--run|--cancel|--summary`: the one WAIT's words, the run's
        state fixed after the yes, the loop under its lock, its off switch, and what it did.
        `ranking` is `--begin`'s `--ranking`, the hash of the ranking the preview showed (513)."""
        main = _main(root)
        if mode == "preview":
            out = preview(main, bounds_of(seeds, themes, usd, hours, level), goal)

### Call 107

Command:
    sed -n 940,975p tests/test_train.py; grep -n "^def _begin\|^def _change\|^def _on_main" -A22 tests/test_autopilot.py | head -90; git status --short
Exit: 0
Output:
    1421-def _loop(root: Path, capsys) -> tuple[int, dict]:
    1422-    return _run(capsys, ap.cmd_autopilot, root, "run")
    1423-
    1424-
    1425-def test_autopilot_end_to_end(tmp_path, capsys, monkeypatch) -> None:
    1426-    """The spec's dry run: two seeds, the second depending on the first, both opened; the second
     M scripts/board.html
     M scripts/board.py
     M scripts/closing.py
     M scripts/retro.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M tests/conftest.py
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_train.py
    ?? .sdlc/work/527-land-through-a-pull-request/
    ?? tests/test_pull_request.py

### Call 108

Command:
    cd <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request && python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    F="plugins/factory/scripts/"
    edit(F+"landing.py",[
    ('''("git", "push"), ("release", "remote"),
    )  # fmt: skip''','''("git", "push"), ("git", "land"),
        ("release", "remote"),
    )  # fmt: skip'''),
    ('''# its deploy's exit is read (`land_deploy_handover`, read with the deploy, 522), so an earlier
    ''','''# its deploy's exit is read (`land_deploy_handover`, read with the deploy, 522), or whether a
    # change lands through a pull request at all (`git.land`, 527), so an earlier
    '''),
    ('''CLOSE_UNSET = "unset"
    ''','''
    # The factory gates and lands on the local base branch, which a pull request's merge moves on the
    # remote instead, so it never lands where the base branch asks for one (527 R28).
    PR_MODE = (
        "the base branch's .sdlc/config.toml sets [git] land = \\"pr\\", and the factory only lands on "
        "the local base branch: land each change by hand, {by_hand}"
    )


    def pr_mode_refusal(root: Path, idents: list[str]) -> str | None:
        """Why the factory lands nothing in this repo, or None: the base branch's committed config
        says `[git] land = "pr"` (527 R28). Read at the branch, as close reads it, so neither the main
        checkout's own edit nor a change decides it; a config that won't parse is every other reading's
        to say. `idents` are the changes named in the steps by hand."""
        base = factory._base(root)
        text = factory._git(root, "show", f"{base}:{factory.SDLC_CONFIG.as_posix()}") if base else None
        try:
            git = tomllib.loads(text or "").get("git")
        except tomllib.TOMLDecodeError:
            return None
        if not isinstance(git, dict) or git.get("land") != "pr":
            return None
        steps = [f"/sdlc:ship {i}, then /sdlc:close {i}" for i in idents or ["NNN"]]
        return PR_MODE.format(by_hand="; ".join(steps))


    CLOSE_UNSET = "unset"
    '''),
    ('''        return factory.emit({"refusals": [why]}, 1)
        cfg, warnings = factory.load_config(root)
        picked = [
            r
            for r in factory.parking.ready(root)
            if not idents or any(factory.names_change(r["change"], i) for i in idents)
        ]
    ''','''        return factory.emit({"refusals": [why]}, 1)
        cfg, warnings = factory.load_config(root)
        picked = [
            r
            for r in factory.parking.ready(root)
            if not idents or any(factory.names_change(r["change"], i) for i in idents)
        ]
        if why := pr_mode_refusal(root, [r["change"].split("-")[0] for r in picked]):
            return factory.emit({"refusals": [why]}, 1)
    '''),
    ('''    out["change"] = folder.name
        nits: list[str] = []
        ready_ = _land_readiness(root, folder, by)
    ''','''    out["change"] = folder.name
        if why := pr_mode_refusal(root, [folder.name.split("-")[0]]):
            return factory.emit({**out, "refusals": [why]}, 1)
        nits: list[str] = []
        ready_ = _land_readiness(root, folder, by)
    '''),
    ('''    # Before the amend, so the step is in the commit close merges.
        factory._record_land(root, folder, "close")
    ''','''    if why := pr_mode_refusal(root, [folder.name.split("-")[0]]):
            return factory.emit({"refusals": [why]}, 1)
        # Before the amend, so the step is in the commit close merges.
        factory._record_land(root, folder, "close")
    '''),
    ])
    edit(F+"train.py",[('''    if (state := factory.read_train(main)) is not None:
            live = ", ".join(train_live(state)) or "nothing left"
            why = (f"a train is under way''','''    if why := factory.landing.pr_mode_refusal(main, idents):
            return factory.emit({"refusals": [why]}, 1)
        if (state := factory.read_train(main)) is not None:
            live = ", ".join(train_live(state)) or "nothing left"
            why = (f"a train is under way''')])
    edit(F+"autopilot.py",[('''    cfg, warnings = autopilot_config(main)
        items, direction, why = status_read(main)
    ''','''    cfg, warnings = autopilot_config(main)
        if why := factory.landing.pr_mode_refusal(main, []):
            return {"refusals": [why], "warnings": warnings}
        items, direction, why = status_read(main)
    '''),('''    refusals = []
        if not cfg["enabled"]:
    ''','''    refusals = []
        if why := factory.landing.pr_mode_refusal(main, []):
            refusals.append(why)
        if not cfg["enabled"]:
    ''')])
    edit("tests/test_train.py",[('''    root = _repo(tmp_path)
        _ready(root, "one", "a.txt", "one's\\n")
        (root''','''    root, _ = _three(tmp_path, n=1)
        (root'''),('''begin=["001"], by="auto")
        assert code == 1 and "/sdlc:ship 001''','''begin=["001"], by="auto")
        assert code == 1 and "/sdlc:ship 001''')])
    EOF
    grep -n 'mode == "begin"' -A12 plugins/factory/scripts/autopilot.py; grep -n "def _three" -A18 tests/test_train.py; grep -n "def test_.*close_key\|\"kind\"\|\"key\": \"git.push\"" tests/test_land.py | head -20; grep -n "def _ready(" -A12 tests/test_land.py; grep -n "def _sets" -A14 tests/test_land.py
Exit: 0
Output:
    454-    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    455-    folder = tree / ".sdlc" / "work" / tree.name
    456-    intent = intents.write(folder / "intent.md")
    457-    intent.write_text(
    458-        intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test"), encoding="utf-8"
    7424:def _sets(tree: Path, text: str) -> None:
    7425-    """The change's own `.sdlc/config.toml`, uncommitted as at `stage: test`, and its last review
    7426-    round's snapshot taken again, so the edit is no `unreviewed` signal."""
    7427-    (tree / ".sdlc" / "config.toml").write_text(text, encoding="utf-8", newline="\n")
    7428-    _resnap(tree)
    7429-
    7430-
    7431-def test_a_close_value_escapes_hidden_characters() -> None:
    7432-    """453: a close key's value shows each Unicode format, line or paragraph separator character
    7433-    as its escape, so the question names what close runs; other values render as `json.dumps`
    7434-    does, non-ASCII letters raw."""
    7435-    hidden = "make \u202edeploy\u200b {id}\u2028make other \U000e0001"
    7436-    got = factory.landing._close_value(
    7437-        {"commands": {"land_deploy": hidden}}, "commands", "land_deploy"
    7438-    )

### Call 109

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_modules.py -k "pr_mode or train_begins_in or modules" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
Exit: 0
Output:
    _________________ test_each_override_is_passed_where_it_is_set _________________
        def test_each_override_is_passed_where_it_is_set() -> None:
            or another dict fails here. A name passed is either the function's parameter (a wrapper in
            where it is passed, so nothing empties or edits it between."""
            passed, loose = {}, []
                    key, rows = (path.name, fn.name), _passed(fn)
                    passed[key] = sorted((name, ast.unparse(env)) for name, env in rows)
    >       assert passed == {k: sorted(v) for k, v in GIT_PASSED.items()}, passed
    E       AssertionError: {('closing.py', '_push'): [('git_env', "{'GIT_TERMINAL_PROMPT': '0'}"), ('run', "sdlc.git_env({'GIT_TERMINAL_PROMPT': ...sh_change'): [('git_env', "{'GIT_TERMINAL_PROMPT': '0'}"), ('run', "sdlc.git_env({'GIT_TERMINAL
    E       assert {('closing.py...'0'})")], ...} == {('sdlc.py', ... 'env')], ...}
    E
    E         Omitting 19 identical items, use -vv to show
    E         Right contains 2 more items:
    E         {('closing.py', '_pr_commit'): [('_git_bytes', 'dated')],
    E          ('closing.py', '_pr_tree'): [('_git_bytes', 'env')]}
    E         Use -v to get more diff
    FAILED tests/test_modules.py::test_each_override_is_passed_where_it_is_set - ...
    1 failed, 186 passed, 831 deselected in 29.42s

### Call 110

Command:
    grep -n "_git_bytes" scripts/closing.py tests/test_modules.py; grep -n "^def _git_bytes" -A22 scripts/closing.py; grep -n "^def _passed" -A30 tests/test_modules.py; grep -n "^GIT_FORWARDERS" -B4 -A14 tests/test_modules.py; git diff tests/test_modules.py
Exit: 0
Output:
     def test_each_git_call_keeps_its_overrides() -> None:
    @@ -1653,6 +1661,17 @@ GIT_PASSED = {
             ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
             ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
         ],
    +    ("closing.py", "_ask_remote"): [
    +        ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
    +        ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
    +    ],
    +    ("closing.py", "_push_change"): [
    +        ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
    +        ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),
    +    ],
    +    ("closing.py", "_git_bytes"): [("git_env", "env"), ("run", "sdlc.git_env(env)")],
    +    ("closing.py", "_pr_tree"): [("_git_bytes", "env")],
    +    ("closing.py", "_pr_commit"): [("_git_bytes", "dated")],
         ("updates.py", "latest_release"): [
             ("git_env", "{'GIT_TERMINAL_PROMPT': '0'}"),
             ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0'})"),

### Call 111

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_modules.py"); s=p.read_text()
    a='elif name not in {*GIT_PASSED_AT, "_git_run", "git_env"}:'
    assert s.count(a)==1
    s=s.replace(a,'elif name not in {*GIT_PASSED_AT, "_git_run", "_git_bytes", "git_env"}:')
    p.write_text(s)
    EOF
    uv run --group dev ruff check scripts plugins tests; uv run --group dev ruff format --check scripts plugins tests
    uv run --group dev pytest -q tests/test_modules.py tests/test_pull_request.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
Exit: 0
Output:
         -     "the base branch's .sdlc/config.toml sets [git] land = \"pr\", and the factory only lands on "
    1259 +     'the base branch\'s .sdlc/config.toml sets [git] land = "pr", and the factory only lands on '
    1260 |     "the local base branch: land each change by hand, {by_hand}"
         |

    1 file would be reformatted, 254 files already formatted
    _________________ test_each_override_is_passed_where_it_is_set _________________
        def test_each_override_is_passed_where_it_is_set() -> None:
            or another dict fails here. A name passed is either the function's parameter (a wrapper in
            where it is passed, so nothing empties or edits it between."""
            passed, loose = {}, []
                    key, rows = (path.name, fn.name), _passed(fn)
                    passed[key] = sorted((name, ast.unparse(env)) for name, env in rows)
            assert passed == {k: sorted(v) for k, v in GIT_PASSED.items()}, passed
    >       assert not loose, f"these pass an override that isn't bound once and only passed: {loose}"
    E       AssertionError: these pass an override that isn't bound once and only passed: ['closing.py _pr_commit: dated']
    E       assert not ['closing.py _pr_commit: dated']
    FAILED tests/test_modules.py::test_each_override_is_passed_where_it_is_set - ...
    1 failed, 286 passed, 1 skipped in 158.00s (0:02:37)
    [This command modified 1 file you've previously read: tests/test_modules.py. Call Read before editing.]

### Call 112

Command:
    sed -n 640,745p tests/test_skills.py; cat skills/close/SKILL.md; cat skills/drop/SKILL.md
Exit: 0
Output:
       ```

       - Exit 0: mirrored, recorded in the `Drop` commit, worktree removed, branch deleted.
       - Exit 3: recorded, but the worktree was kept because this process runs inside it. Finish with
         `/sdlc:close NNN` from a session in the main checkout.
       - Exit 1: a step refused. Report `done` and `skipped` exactly as printed. The drop is already
         committed on the branch, so a rerun is `/sdlc:close NNN`, which picks up where it stopped.

    ## Step 5 — Report and stop

    Report the stage it reached, what `done` lists, where it was mirrored (`archive.location`) or why
    it wasn't, and where the session is now. Be explicit that nothing was pushed and nothing was
    forced.

    ## Out of scope

    - A shipped change: `/sdlc:close`.
    - `git push`, `--force`, `git branch -D`, `ExitWorktree` with `remove`.
    - Committing or discarding work outside the change's folder. The human decides what to keep.
    - Writing anything in the intent but the `## Dropped` section.

### Call 113

Command:
    cat .sdlc/work/527-land-through-a-pull-request/spec.md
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

### Call 114

Command:
    sed -n 2425,2480p scripts/closing.py; grep -n "^def _question" -A130 scripts/closing.py; sed -n 1,60p scripts/closing.py; ls skills/*/ | head -60
Exit: 0
Output:
    cases.md
    closes.md
    conflict.md
    docs.md
    factory.md
    fresh.md
    recover.md
    security.md
    SKILL.md
    ui.md
    undone.md

    skills/spec/:
    SKILL.md

    skills/status/:
    SKILL.md

    skills/triage/:
    SKILL.md

### Call 115

Command:
    sed -n 1727,1790p tests/test_modules.py; grep -n '"state"\] = \|out\[' scripts/closing.py | sed -n 1,200p | awk -F: '$1>2100'; git -C . worktree list | grep -n 523; git log --oneline -3 main; git -C . branch --list '523*'
Exit: 0
Output:
            old = {"share_env", "agent_env"} & _defined(_tree(path))
            assert not old, f"{path.name} still defines {sorted(old)}"


    # 163: the factory's records, read in core through one pure module.
    RECORDS_PY = ROOT / "scripts" / "run_records.py"
    BOARD_PY = ROOT / "scripts" / "board.py"
    RETRO_PY = ROOT / "scripts" / "retro.py"

    # R3: every copy of the factory's record parsing, in the module.
    RECORD_NAMES = {
        # regexes
        "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
        "KEPT_RE", "DROPPED_RE", "STOPPED_RE", "NEXT_RE", "PROBLEM_RE", "STEP_RE", "AFTER_RE",
        "ROUND_RE", "UPGRADED_FILE_RE", "LIMIT_RE", "REVIEWERS_RE", "SINCE_RE", "STUCK_RE",
    2:<path-to-clone>/.claude/worktrees/523-lifecycle-tables              0557a75b [523-lifecycle-tables]
    0475d744 Close 526-ranking-cut-says-judged
    b1bf2322 The autopilot ranking's "… more" line says how many cut seeds the supervisor judged in scope
    919eb5df Close 525-deploy-drawer-opens
    + 523-lifecycle-tables

### Call 116

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("scripts/closing.py",[('''    dated = {}
        if again:
            c.captured[:] = _kept_trailers(main, entry["close"])
            proposed = sdlc._git(main, "show", "-s", "--format=%aI", entry["close"]) or ""
            dated = {"GIT_AUTHOR_DATE": proposed}
        else:
            _step_measure(c)
    ''','''    proposed = ""  # git reads an empty date as now
        if again:
            c.captured[:] = _kept_trailers(main, entry["close"])
            proposed = sdlc._git(main, "show", "-s", "--format=%aI", entry["close"]) or ""
        else:
            _step_measure(c)
        dated = {"GIT_AUTHOR_DATE": proposed}
    ''')])
    edit("tests/test_land.py",[("# ---------------------------------------------------------------- landing through a pull request (527)","# ------------------------------------------------------- landing through a pull request (527)")])
    EOF
    uv run --group dev ruff format scripts plugins tests; uv run --group dev ruff check scripts plugins tests
    uv run --group dev pytest -q tests/test_modules.py tests/test_pull_request.py -k "override or again or moved or proposed or refresh" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
    grep -n "READ_ONLY =\|HELP_ORDER\|\"deployed\"\|'deployed'\|def cmd_deployed\|def cli_deployed" scripts/sdlc.py; grep -n "ALLOW_RULES" scripts/sdlc.py | head; grep -n "def _allows" -B2 -A45 scripts/trackers/github.py; grep -n "def available" -A25 scripts/trackers/github.py
Exit: 0
Output:
    248-        an open one's text as it is. With `withdraw`, a reason, it closes the open one with that
    249-        comment instead, and having none is fine. It never merges, approves or reviews."""
    250-        out = {"number": None, "url": None, "auto_merge": False, "why": None, "error": None}
    251-        branch, base = change["branch"], change["base"]
    252-        listed = self._gh(
    253-            "pr", "list", "--head", branch, "--state", "open", "--json",
    254-            "number,url,id,isCrossRepository,baseRefName,autoMergeRequest",
    255-        )  # fmt: skip
    256-        try:
    257-            found = json.loads(listed.stdout) if listed.returncode == 0 else None
    258-        except json.JSONDecodeError:
    259-            found = None
    260-        if found is None:
    261-            return {**out, "error": f"gh pr list failed: {listed.stderr.strip()}"}
    262-        # A fork can hold a branch of the same name: only this repo's own is the change's.
    263-        pr = next((p for p in found if not p.get("isCrossRepository")), None)
    264-        if change.get("withdraw"):
    265-            if pr is None:
    266-                return out
    267-            made = self._gh("pr", "close", str(pr["number"]), "--comment", change["withdraw"])

### Call 117

Command:
    grep -n "^def _tracker_refusals" -A45 scripts/closing.py; grep -n "^def _proposal_refusals" -A50 scripts/closing.py; grep -n "^def _local_ahead" -A30 scripts/closing.py; grep -n "^def _ask_remote" -A40 scripts/closing.py;  grep -n "^def _open_deploys" -A35 scripts/closing.py; grep -n "^def _unfinished" -A25 scripts/closing.py
Exit: 0
Output:
    2145-    return c.branch.split("-")[0]
    2146-
    2147-
    2148-# ------------------------------------------------ what it reads
    2149-
    2150-
    2151-def _tracker_refusals(c: _Close) -> list[str]:
    2152-    """What this repo lacks for a pull request, read here alone: a tracker with both methods, the
    2153-    change's number from it, and a remote. Sets `c.remote`."""
    2154-    c.remote = c.cfg["release"]["remote"]
    2155-    target = c.cfg["archive"]["target"]
    2156-    found = sdlc.tracker(c.main, c.cfg)
    2157-    if not (hasattr(found, "propose") and hasattr(found, "proposal")):
    2158-        return [f'[git] land = "pr" needs a tracker that opens pull requests, and '
    2159-                f"archive.target {target!r} doesn't: set that to github, or land to local"
    2160-                ]  # fmt: skip
    2161-    if c.unavailable:
    2162-        return [f"no pull request can be opened from here: {c.unavailable}"]
    2163-    if sdlc.ids_mode(c.main, c.cfg) != "github":
    2164-        return ['[git] land = "pr" needs changes numbered by GitHub\'s issues, which its pull '

### Call 118

Command:
    grep -n "GIT_AUTHOR_DATE" tests/test_pull_request.py; grep -n "def test_a_refresh_keeps_the_autho" -A32 tests/test_pull_request.py; sed -n 130,150p scripts/sdlc.py; sed -n 5039,5085p scripts/sdlc.py; sed -n 12545,12560p scripts/sdlc.py; grep -n "def unavailable" -A25 scripts/trackers/github.py; sed -n 1,75p tests/test_pull_request.py; grep -n "^def \|^class " tests/test_pull_request.py | sed -n 1,60p
Exit: 0
Output:
    534:def test_numbers_from_elsewhere_are_refused(tmp_path, fake, capsys, monkeypatch) -> None:
    547:def test_no_remote_is_refused(tmp_path, fake, capsys, monkeypatch) -> None:
    554:def test_a_repo_without_rebase_merge_is_refused(
    566:def test_commits_only_the_local_base_has_are_refused(
    578:def test_another_change_s_open_deploy_is_refused(
    588:def test_the_refusals_a_local_close_has_still_hold(
    612:def test_an_unshipped_change_is_refused(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    619:def _teammate(tmp_path: Path, bare: Path, name: str = "theirs") -> Path:
    626:def _push_theirs(clone: Path, branch: str, files: dict[str, str], subject: str) -> str:
    639:def test_a_held_id_the_base_gives_away_is_filed_under_the_next(
    672:def test_two_clashes_take_two_ids(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    684:def test_the_forced_push_reaches_a_change_s_own_branch_only(tmp_path) -> None:
    706:def test_a_commit_close_didn_t_push_is_never_overwritten(
    729:def test_a_commit_that_arrives_before_the_push_is_refused_by_the_lease(
    749:class Stopped(Exception):
    755:def test_a_rerun_resumes_from_any_stop(
    776:def _once(root: Path, remote: Path, branch: str, fake, ran: tuple[int, dict]) -> None:
    788:def test_a_rerun_after_the_pull_request_went_unrecorded(
    810:def test_a_failed_push_or_call_is_reported_and_loses_nothing(
    835:def _merge(tmp_path: Path, bare: Path, fake, branch: str, how: str = "rebase") -> str:

### Call 119

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("scripts/closing.py",[('''    proposed = ""  # git reads an empty date as now
        if again:
            c.captured[:] = _kept_trailers(main, entry["close"])
            proposed = sdlc._git(main, "show", "-s", "--format=%aI", entry["close"]) or ""
        else:
            _step_measure(c)
        dated = {"GIT_AUTHOR_DATE": proposed}
    ''','''    if again:
            c.captured[:] = _kept_trailers(main, entry["close"])
        else:
            _step_measure(c)
    '''),('''    done = _git_bytes(main, "commit-tree", tree, "-p", commit, *message, env=dated)
    ''','''    args = ["commit-tree", tree, "-p", commit, *message]
        if again:
            proposed = sdlc._git(main, "show", "-s", "--format=%aI", entry["close"]) or ""
            dated = {"GIT_AUTHOR_DATE": proposed}
            done = _git_bytes(main, *args, env=dated)
        else:
            done = _git_bytes(main, *args)
    ''')])
    EOF
    uv run --group dev pytest -q tests/test_modules.py tests/test_pull_request.py -k "override or again or moved or proposed or refresh" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
    sed -n 185,215p tests/test_pull_request.py; sed -n 365,415p tests/test_pull_request.py;  grep -n "auth" tests/conftest.py | head; grep -n "def _emit" -A8 scripts/closing.py; grep -n "def trunk_refusal" -A14 scripts/sdlc.py; grep -n "def deploy_line" -A4 scripts/sdlc.py; grep -n "def _config_at" -A12 scripts/closing.py; tail -60 tests/test_pull_request.py; grep -n "midway\|part way\|half" scripts/closing.py | head -20
Exit: 0
Output:
    @pytest.mark.parametrize(
        "entry, answer, moved, state",
        [
            (None, "open", False, None),
            ({"close": "a"}, None, True, None),
            ({"number": 1}, "open", False, "proposed"),
            ({"number": 1}, "open", True, "stale"),
            ({"number": 1}, "merged", True, "merged"),
            ({"number": 1}, "closed", False, "closed"),
            ({"number": 1}, "unknown", False, "proposed"),
            ({"number": 1, "seen": {"state": "closed"}}, "open", False, "proposed"),
            ({"number": 1, "seen": {"state": "closed"}}, None, False, "closed"),
            ({"number": 1, "seen": {"state": "merged"}}, "unknown", False, "merged"),
        ],
    )
    def test_the_proposal_s_state(entry, answer, moved, state) -> None:
        """R27: the pure reader, over every state, a reopened PR and an answer that wasn't read."""
        assert sdlc.run_records.proposal_state(entry, answer, moved) == state
    2579:    None. Under `_main_lock()`, by temp file and replace, so no reader sees half of it and no two

### Call 120

Command:
    grep -n "CLOSING_NAMES" -A40 tests/test_modules.py | head -90; grep -n "def test_proposal_of_none" -A10 tests/test_pull_request.py; grep -n "graphql" -B2 -A28 tests/conftest.py | head -80; grep -n "GIT_PUSH\|MERGE_TREE\|2, 40\|2\.40" scripts/*.py; grep -n "^def ids_mode" -A25 scripts/sdlc.py; grep -n "^def closed_changes" -A6 scripts/sdlc.py; grep -n "^def deploy_record" -A3 scripts/sdlc.py; sed -n 566,600p tests/test_pull_request.py; grep -n "ALLOWS = " -A5 scripts/trackers/github.py;  sed -n 880,960p docs/CONTRIBUTING.md | head -5; grep -n "Writing a tracker" docs/CONTRIBUTING.md; grep -n "git.push\|\[git\]" docs/REFERENCE.md docs/FEATURES.md README.md docs/PROCESS.md plugins/factory/README.md | cut -c1-160
Exit: 0
Output:
        _git(root, "checkout", "-q", "--", ".gitignore")
        folder = tree / ".sdlc" / "work"
    60:ALLOWS = {
    61-    "rebase": "rebaseMergeAllowed", "squash": "squashMergeAllowed",
    62-    "merge": "mergeCommitAllowed", "auto_merge": "autoMergeAllowed",
    63-}  # fmt: skip
    64-ALLOWS_QUERY = (
    65-    "query($owner: String!, $name: String!) { repository(owner: $owner, name: $name) { "
    373:## Writing a tracker
    docs/REFERENCE.md:67:remote = "origin"                           # the default: where publish, and close and release by `[git] push`, push main and the tag
    docs/REFERENCE.md:96:[git]
    docs/REFERENCE.md:152:`archive.command`, `git.push` and `release.remote`, where it pushes) carries a `commands` signal
    docs/REFERENCE.md:297:### The base branch: `[git] base`
    docs/REFERENCE.md:1540:  default branch, by close's own push (`[git] push`, on by default with GitHub), `/sdlc:publish`, a
    docs/REFERENCE.md:1983:(`load_config()` included, so `git.base` and `git.push` are read by every command that loads the
    docs/REFERENCE.md:2650:(`Bash:git:push`, `PowerShell:git:push`, `Bash:sdlc.py:accept`, `Edit`), never an argument or a
    README.md:33:include pushing `main` (`[git] push` in `.sdlc/config.toml`, `[]` to leave it to
    README.md:91:`origin/HEAD` names) and writes it as `[git] base` when it isn't `main`; wherever these docs
    plugins/factory/README.md:240:  `archive.target`, `archive.command`, `git.push` or `release.remote` (where a close pushes) carries
    plugins/factory/README.md:720:  close counts each by its own name (`Bash:git:push`, `PowerShell:git:push`). A verdict or

### Call 121

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("tests/conftest.py",[('''        if pr_fails("settings"):
                done(1)
    ''','''        if pr_fails("settings"):
                done(1)
            if os.environ.get("FAKE_GH_SIGNED_OUT"):
                print("To get started with GitHub CLI, please run:  gh auth login", file=sys.stderr)
                done(4)
    ''')])
    edit("tests/test_pull_request.py",[('''    assert out == {"rebase": True, "squash": True, "merge": False, "auto_merge": True, "why": None}
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "settings")
        out = _tracker(tmp_path).proposal(None)
        assert out["rebase"] is None and "boom" in out["why"]
    ''','''    allows = {"rebase": True, "squash": True, "merge": False, "auto_merge": True}
        assert out == {**allows, "signed_in": True, "why": None}
        with monkeypatch.context() as m:
            m.setenv("FAKE_GH_FAIL_PR", "settings")
            out = _tracker(tmp_path).proposal(None)
        assert out["rebase"] is None and out["signed_in"] is None and "boom" in out["why"]
        monkeypatch.setenv("FAKE_GH_SIGNED_OUT", "1")
        out = _tracker(tmp_path).proposal(None)
        assert out["rebase"] is None and out["signed_in"] is False and "gh auth login" in out["why"]
    ''')])
    p=Path("tests/test_pull_request.py"); s=p.read_text(encoding="utf-8")
    s+='''

    # ---------------------------------------------------------------- phase 6: the prerequisites

    REQUIRED = ["tracker", "numbers", "remote", "gh signed in", "rebase merging", "git 2.40",
                "base branch", "closes", "deploys"]  # fmt: skip
    ADVICE = ["auto-merge", "squash merging off", "merge commits off", "land_deploy"]


    def _pr_check(root: Path, capsys) -> tuple[int, dict, dict]:
        """`pr-check`'s exit, its report, and each line of it by name."""
        capsys.readouterr()
        code = sdlc.closing.cmd_pr_check(root)
        out = json.loads(capsys.readouterr().out)
        return code, out, {p["name"]: p for p in out["prerequisites"] + out["advice"]}


    def test_pr_check_on_a_repo_that_is_ready(tmp_path, fake, remote, capsys) -> None:
        """R29: every line of Design's list, all met, exit 0, with nothing changed here or there."""
        root = _repo(tmp_path, GITHUB)
        before = _refs(root), _refs(remote), _git(root, "status", "--porcelain"), fake()["prs"]
        code, out, _ = _pr_check(root, capsys)
        assert code == 0 and out["land"] == "local"
        assert [p["name"] for p in out["prerequisites"]] == REQUIRED
        assert [p["name"] for p in out["advice"]] == ADVICE
        assert {p["state"] for p in out["prerequisites"] + out["advice"]} == {"met"}, out
        assert not any("do" in p for p in out["prerequisites"] + out["advice"])
        after = _refs(root), _refs(remote), _git(root, "status", "--porcelain"), fake()["prs"]
        assert after == before and not _record(root)
        assert {tuple(c[:2]) for c in fake()["calls"]} == {("api", "graphql")}
        assert "pr-check" in sdlc.COMMANDS and "pr-check" not in sdlc.READ_ONLY


    def _half_closed(root: Path) -> None:
        _, branch = _shipped(root)
        _git(root, "merge", "-q", "--ff-only", branch)
        _git(root, "push", "-q", "origin", "main")


    def _open_deploy(root: Path) -> None:
        sdlc._write_deploy_record(root, "000-earlier", {"state": "stopped", "command": "x", "exit": 1})


    def _behind_theirs(root: Path) -> None:
        _push_theirs(_teammate(root.parent, _bare(root.parent)), "main", {"a.txt": "x\\n"}, "Theirs")


    @pytest.mark.parametrize(
        "name, broken, do",
        [
            ("tracker", lambda r, f, m: _set_config(r, '[archive]\\ntarget = "none"\\n'), "github"),
            ("numbers", lambda r, f, m: _set_config(r, '[archive]\\ntarget = "none"\\n'), "github"),
            ("remote", lambda r, f, m: _git(r, "remote", "rename", "origin", "up"), "release.remote"),
            ("gh signed in", lambda r, f, m: m.setenv("FAKE_GH_SIGNED_OUT", "1"), "gh auth login"),
            ("rebase merging", lambda r, f, m: f.set(allows={"rebaseMergeAllowed": False}), "GitHub"),
            ("git 2.40", lambda r, f, m: m.setattr(sdlc.closing, "GIT_NEEDED", (99, 0)), "git"),
            ("base branch", lambda r, f, m: _git(r, "commit", "-q", "--allow-empty", "-m", "mine"),
             "/sdlc:publish"),
            ("base branch", lambda r, f, m: _behind_theirs(r), "git pull --ff-only"),
            ("closes", lambda r, f, m: _half_closed(r), "/sdlc:close 001"),
            ("deploys", lambda r, f, m: _open_deploy(r), "sdlc.py deployed 000"),
        ],
    )  # fmt: skip
    def test_pr_check_names_each_prerequisite_unmet(
        tmp_path, fake, remote, capsys, monkeypatch, name, broken, do
    ) -> None:
        """R29: each on its own, with what to do, and exit 1."""
        root = _repo(tmp_path, GITHUB)
        broken(root, fake, monkeypatch)
        code, out, by_name = _pr_check(root, capsys)
        assert code == 1 and by_name[name]["state"] == "unmet", out
        assert do in by_name[name]["do"], by_name[name]
        # What stands on the broken one is unknown, never met on nothing.
        assert not [p for p in out["prerequisites"] if p["state"] != "met" and not p["do"]]


    def _set_config(root: Path, text: str) -> None:
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")


    def test_pr_check_s_advice_never_fails_it(tmp_path, fake, remote, capsys) -> None:
        """R29: what only helps is said and changes no exit; a deploy the repo names may be right, so
        it is `unknown`."""
        root = _repo(tmp_path, GITHUB + '[commands]\\nland_deploy = "true"\\n')
        fake.set(allows={"autoMergeAllowed": False, "squashMergeAllowed": True,
                         "mergeCommitAllowed": True})  # fmt: skip
        code, _, by_name = _pr_check(root, capsys)
        assert code == 0
        assert [by_name[n]["state"] for n in ADVICE] == ["unmet"] * 3 + ["unknown"]
        assert "land_deploy" in by_name["land_deploy"]["do"]


    def test_pr_check_says_what_it_couldn_t_read(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R29: a GitHub that didn't answer is `unknown`, which fails nothing by itself."""
        root = _repo(tmp_path, GITHUB)
        monkeypatch.setenv("FAKE_GH_FAIL_PR", "settings")
        code, _, by_name = _pr_check(root, capsys)
        assert code == 0 and by_name["rebase merging"]["state"] == "unknown"
        assert by_name["gh signed in"]["state"] == "unknown" and "boom" in by_name["auto-merge"]["do"]
    '''
    p.write_text(s,encoding="utf-8")
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "pr_check or of_none" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-160
Exit: 0
Output:
    E       AttributeError: module 'sdlc_closing' has no attribute 'cmd_pr_check'
    E       AttributeError: module 'sdlc_closing' has no attribute 'cmd_pr_check'
    E       AttributeError: module 'sdlc_closing' has no attribute 'cmd_pr_check'
    E       AttributeError: module 'sdlc_closing' has no attribute 'cmd_pr_check'
    E       AttributeError: module 'sdlc_closing' has no attribute 'cmd_pr_check'
    FAILED tests/test_pull_request.py::test_proposal_of_none_says_what_the_repo_allows
    FAILED tests/test_pull_request.py::test_pr_check_on_a_repo_that_is_ready - At...
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[tracker-<lambda>-github]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[numbers-<lambda>-github]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[remote-<lambda>-release.remote]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[gh signed in-<lambda>-gh auth login]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[rebase merging-<lambda>-GitHub]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[git 2.40-<lambda>-git]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[base branch-<lambda>-/sdlc:publish]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[base branch-<lambda>-git pull --ff-only]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[closes-<lambda>-/sdlc:close 001]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[deploys-<lambda>-sdlc.py deployed 000]
    FAILED tests/test_pull_request.py::test_pr_check_s_advice_never_fails_it - At...
    FAILED tests/test_pull_request.py::test_pr_check_says_what_it_couldn_t_read
    14 failed, 107 deselected in 3.93s

### Call 122

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("scripts/trackers/github.py",[('''            return {**{key: repo[name] for key, name in ALLOWS.items()}, "why": None}
            except (ValueError, KeyError, TypeError):
                why = seen.stderr.strip() or "GitHub didn't say what the repo allows"
                return {**dict.fromkeys(ALLOWS), "why": why}
    ''','''            allows = {key: repo[name] for key, name in ALLOWS.items()}
                return {**allows, "signed_in": True, "why": None}
            except (ValueError, KeyError, TypeError):
                why = seen.stderr.strip() or "GitHub didn't say what the repo allows"
                # `gh` asks for a sign-in by exit 4, or in its answer to a token GitHub refused.
                out = seen.returncode == 4 or "gh auth login" in why
                return {**dict.fromkeys(ALLOWS), "signed_in": False if out else None, "why": why}
    ''')])
    p=Path("scripts/closing.py"); s=p.read_text(encoding="utf-8").rstrip("\n")+'''


    # ------------------------------------------------ what a repo needs first

    GIT_NEEDED = (2, 40)  # `git merge-tree --write-tree --merge-base`, which the shape check runs


    def _found(name: str, state: bool | None, do: str) -> dict:
        """One line of `pr-check`: `met`, `unmet` or, when it can't be told, `unknown`, with what to do
        unless it is met."""
        said = {True: "met", False: "unmet", None: "unknown"}[state]
        return {"name": name, "state": said, **({} if state else {"do": do})}


    def _part_closed(main: Path, trunk: str) -> list[str]:
        """The changes a stopped close left part way: landed on the base branch with their folder still
        in its tree, or closed there with their worktree still here."""
        work = f"{trunk}:{sdlc.work_rel(main)}"
        held = (sdlc._git(main, "ls-tree", "--name-only", work) or "").splitlines()
        subjects = (sdlc._git(main, "log", "--first-parent", "--format=%s", trunk) or "").splitlines()
        left = [b for _, b in sdlc.worktrees(main) if b and f"Close {b}" in set(subjects)]
        return sorted({*(n for n in held if sdlc.DIR_RE.match(n)), *left})


    def _base_line(main: Path, trunk: str, remote: str) -> dict:
        """Whether the local base branch is where the remote's is, by `ls-remote`: nothing is
        fetched."""
        name = "base branch"
        made = _ask_remote(main, "ls-remote", remote, f"refs/heads/{trunk}")
        if made.returncode != 0:
            return _found(name, None, f"{remote} couldn't be read: {made.stderr.strip()}")
        theirs, ours = (made.stdout.split() or [""])[0], sdlc._git(main, "rev-parse", trunk)
        if theirs == ours:
            return _found(name, True, "")
        since = theirs if _held_here(main, theirs) else f"refs/remotes/{remote}/{trunk}"
        ahead = (sdlc._git(main, "log", "--format=%h %s", f"{since}..{trunk}") or "").splitlines()
        if ahead:
            return _found(name, False, f"{trunk} has commits {remote} lacks ({'; '.join(ahead)}): "
                          "push them with /sdlc:publish, or set them aside on a branch")  # fmt: skip
        return _found(name, False, f"{trunk} is behind {remote}'s: run `git pull --ff-only` on it")


    def cmd_pr_check(root: Path) -> int:
        """What a repo needs before `[git] land = "pr"` (527 R29), each `met`, `unmet` or `unknown`
        with what to do; then `advice`, what only helps. It reads the remote and GitHub, and changes
        nothing in either or here. Exit 1 when a prerequisite is unmet, whatever the advice says."""
        main = sdlc.main_root(root)
        cfg, _ = sdlc.load_config(main)
        trunk, remote, target = cfg["git"]["base"], cfg["release"]["remote"], cfg["archive"]["target"]
        found = sdlc.tracker(main, cfg)
        opens = hasattr(found, "propose") and hasattr(found, "proposal")
        away = found.unavailable() if opens else None
        allows = found.proposal(None) if opens and not away else {}
        why = allows.get("why") or away or f"archive.target {target!r} opens no pull requests"
        unread = f"GitHub couldn't be read: {why}"
        here = sdlc._git(main, "remote", "get-url", remote) is not None
        ours = re.search(r"(\\d+)\\.(\\d+)", sdlc._git(main, "version") or "")
        needed = ".".join(map(str, GIT_NEEDED))
        based = sdlc.trunk_refusal(main, trunk)
        part = _part_closed(main, trunk) if not based else []
        open_ = [sdlc.deploy_line(name, entry, running=sdlc.deploy_running(main, name))
                 for name, entry in sorted(sdlc.deploy_record(main).items())]  # fmt: skip
        signed = allows.get("signed_in")
        if based:
            base = _found("base branch", False, based)
        elif here:
            base = _base_line(main, trunk, remote)
        else:
            base = _found("base branch", None, f"there is no remote {remote!r} to compare it with")
        required = [
            _found("tracker", opens and not away,
                   away or f'set [archive] target = "github": {target!r} opens no pull requests'),
            _found("numbers", sdlc.ids_mode(main, cfg) == "github",
                   'number changes by GitHub\\'s issues: set [archive] target = "github"'),
            _found("remote", here, f"add a remote named {remote!r}, or set release.remote"),
            _found("gh signed in", signed, "run `gh auth login`" if signed is False else unread),
            _found("rebase merging", allows.get("rebase"),
                   'turn on "Allow rebase merging" in the repo\\'s settings on GitHub'
                   if allows.get("rebase") is False else unread),
            _found(f"git {needed}", bool(ours) and tuple(map(int, ours.groups())) >= GIT_NEEDED,
                   f"update git to {needed} or later"),
            base,
            _found("closes", not part, "finish each change part way through a close: "
                   + ", ".join(f"/sdlc:close {n.split('-')[0]}" for n in part)),
            _found("deploys", not open_, "; ".join(open_)),
        ]  # fmt: skip
        settings = "in the repo's settings on GitHub"
        advice = [
            _found("auto-merge", allows.get("auto_merge"), unread if allows.get("auto_merge") is None
                   else f'turn on "Allow auto-merge" {settings}, or merge each pull request by hand '
                   "with Rebase and merge"),
        ]  # fmt: skip
        for key, name in (("squash", "squash merging off"), ("merge", "merge commits off")):
            off = None if allows.get(key) is None else not allows[key]
            advice.append(_found(name, off, unread if off is None else f"turn it off {settings}: a "
                                 "change merged that way is counted by no release or retro"))  # fmt: skip
        deploys = cfg["commands"]["land_deploy"]
        advice.append(_found("land_deploy", None if deploys else True, "if your CI deploys when a pull "
                             "request merges, unset commands.land_deploy, which close runs as "
                             "well"))  # fmt: skip
        _emit({"land": cfg["git"]["land"], "prerequisites": required, "advice": advice}, 0)
        return 1 if any(p["state"] == "unmet" for p in required) else 0
    '''
    p.write_text(s,encoding="utf-8")
    edit("scripts/sdlc.py",[('''    "close", "deployed", "sync",''','''    "close", "deployed", "pr-check", "sync",'''),
    ('''def cli_deployed(root: Path, home: Path, args) -> int:
        return cmd_deployed(root, args.id)
    ''','''def cli_deployed(root: Path, home: Path, args) -> int:
        return cmd_deployed(root, args.id)


    @command(
        "pr-check",
        "what this repo needs before [git] land = \\"pr\\", each met, unmet or unknown with what to do; "
        "reads the remote and GitHub and changes nothing; exit 1 when one is unmet",
    )
    def cli_pr_check(root: Path, home: Path, args) -> int:
        return closing.cmd_pr_check(root)
    ''')])
    EOF
    uv run --group dev ruff format scripts tests; uv run --group dev ruff check scripts tests
    uv run --group dev pytest -q tests/test_pull_request.py -k "pr_check or of_none" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
Exit: 0
Output:
    E       ValueError: too many values to unpack (expected 2, got 3)
    E       ValueError: too many values to unpack (expected 2, got 3)
    E       ValueError: too many values to unpack (expected 2, got 3)
    E       ValueError: too many values to unpack (expected 2, got 3)
    E       ValueError: too many values to unpack (expected 2, got 3)
    E       ValueError: too many values to unpack (expected 2, got 3)
    FAILED tests/test_pull_request.py::test_pr_check_on_a_repo_that_is_ready - Va...
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[tracker-<lambda>-github]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[numbers-<lambda>-github]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[remote-<lambda>-release.remote]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[gh signed in-<lambda>-gh auth login]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[rebase merging-<lambda>-GitHub]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[git 2.40-<lambda>-git]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[base branch-<lambda>-/sdlc:publish]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[base branch-<lambda>-git pull --ff-only]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[closes-<lambda>-/sdlc:close 001]
    FAILED tests/test_pull_request.py::test_pr_check_names_each_prerequisite_unmet[deploys-<lambda>-sdlc.py deployed 000]
    FAILED tests/test_pull_request.py::test_pr_check_s_advice_never_fails_it - Va...
    FAILED tests/test_pull_request.py::test_pr_check_says_what_it_couldn_t_read
    13 failed, 1 passed, 107 deselected in 3.88s

### Call 123

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p=Path("scripts/closing.py"); s=p.read_text()
    i=s.index("def cmd_pr_check"); h,t=s[:i],s[i:]
    t=t.replace("cfg, _ = sdlc.load_config(main)","cfg, _, _ = sdlc.load_config(main)")
    a=t.index('    settings = "in the repo'); b=t.index('    _emit({"land"')
    t=t[:a]+'''    settings = "in the repo's settings on GitHub"
        auto = f'turn on "Allow auto-merge" {settings}, or merge each one by hand (Rebase and merge)'
        off = f"turn it off {settings}: no release or retro counts a change merged that way"
        twice = "if your CI deploys when a pull request merges, unset commands.land_deploy: close runs it"
        ways = {k: None if allows.get(k) is None else not allows[k] for k in ("squash", "merge")}
        advice = [
            _found("auto-merge", allows.get("auto_merge"), auto if allows.get("signed_in") else unread),
            _found("squash merging off", ways["squash"], unread if ways["squash"] is None else off),
            _found("merge commits off", ways["merge"], unread if ways["merge"] is None else off),
            _found("land_deploy", None if cfg["commands"]["land_deploy"] else True, twice),
        ]
    '''+t[b:]
    t=t.replace('''        _found(f"git {needed}", bool''','''        _found("git", bool''')
    p.write_text(h+t)
    p=Path("tests/test_pull_request.py"); s=p.read_text()
    assert s.count('"git 2.40"')==2
    s=s.replace('"rebase merging", "git 2.40",','"rebase merging", "git",').replace('("git 2.40", lambda','("git", lambda').replace('(99, 0)), "git"),','(99, 0)), "update git to 99.0"),')
    p.write_text(s)
    EOF
    uv run --group dev ruff format scripts tests; uv run --group dev ruff check scripts tests
    uv run --group dev pytest -q tests/test_pull_request.py -k "pr_check or of_none" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-460
Exit: 0
Output:
    1 file reformatted, 193 files left unchanged
    E501 Line too long (102 > 100)
        --> tests/test_pull_request.py:1623:101
         |
    1621 |         ("gh signed in", lambda r, f, m: m.setenv("FAKE_GH_SIGNED_OUT", "1"), "gh auth login"),
    1622 |         ("rebase merging", lambda r, f, m: f.set(allows={"rebaseMergeAllowed": False}), "GitHub"),
    1623 |         ("git", lambda r, f, m: m.setattr(sdlc.closing, "GIT_NEEDED", (99, 0)), "update git to 99.0"),
         |                                                                                                     ^^
    1624 |         ("base branch", lambda r, f, m: _git(r, "commit", "-q", "--allow-empty", "-m", "mine"),
    1625 |          "/sdlc:publish"),
         |

    Found 1 error.
    14 passed, 107 deselected in 5.37s

### Call 124

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_pull_request.py"); s=p.read_text()
    s=s.replace('"update git to 99.0"),','"99.0 or later"),')
    p.write_text(s)
    EOF
    uv run --group dev ruff check tests; grep -n "^def _push_change" -A45 scripts/closing.py; grep -n "_push_change(" scripts/closing.py; grep -n "force" scripts/closing.py scripts/sdlc.py scripts/retro.py | head -30; grep -n "SHIP_BRANCHES\|preview" skills/ship/SKILL.md | head -20; head -20 skills/ship/recover.md; grep -n "def _skill_text" -A14 tests/test_skills.py; grep -n "Out of scope\|pull request" tests/test_skills.py | head
Exit: 0
Output:
    49-
    50-
    51-def _splice(text: str, at: str, piece: str) -> str:
    52-    """`piece` put in `text` right before `at`, which `text` holds once."""
    53-    assert text.count(at) == 1, at
    54-    return text.replace(at, piece.rstrip("\n") + "\n\n" + at)
    55-
    56-
    57-def _land_as_run() -> str:
    58-    """The land skill as a run reads it (508), its body with each side file spliced back where its
    59-    text stood: `cases.md`'s Step 1 before *With `clear` true* and its Step 3 after the `accept`
    555:    step6 = step6.split("## Out of scope", 1)[0]
    902:    out_of_scope = " ".join(text.split("## Out of scope")[1].split())
    932:    step4 = release.split("## Step 4")[1].split("## Out of scope")[0]
    1133:    assert '"keep"' in land and "-D" not in post.content.split("## Out of scope")[0]
    1279:    assert "Should Claude's attribution appear in this repo's commits and pull requests?" in setup
    2150:    step4 = " ".join(land.split("## Step 4")[1].split("## Out of scope")[0].split())
    2435:    out = text.split("## Out of scope")[1]
    2463:    step7 = " ".join(text.split("## Step 7")[1].split("## Out of scope")[0].split())
    2468:    out = " ".join(text.split("## Out of scope")[1].split())

### Call 125

Command:
    grep -n '"next"\|report\["' scripts/closing.py | awk -F: '$1>2100'; grep -n "^def _say_next" -A48 scripts/closing.py; grep -n "^def _say_closed" -A20 scripts/closing.py; grep -n "^def _close_dropped" -A50 scripts/closing.py; grep -n "def _undroppable" -A25 scripts/sdlc.py
Exit: 0
Output:
    6828-    if entry is None:
    6829-        return f"{name} is shipped: close it with /sdlc:close"
    6830-    ref = entry.get("number") or (name if entry.get("pushed") else None)
    6831-    found = tracker(home, load_config(home)[0]) if ref else None
    6832-    if ref is None:
    6833-        return None
    6834-    answer = found.proposal(ref) if hasattr(found, "proposal") else {"why": "no GitHub tracker"}
    6835-    state = answer.get("state", "unknown")
    6836-    if entry.get("number") is None and (state == "unknown" or answer["head"] != entry["pushed"]):
    6837-        return None  # pushed, and no pull request opened yet
    6838-    if state == "merged":
    6839-        return f"{name} landed: its pull request #{answer['number']} merged. Close it: /sdlc:close"
    6840-    if state == "unknown":
    6841-        return (
    6842-            f"{name}'s pull request #{ref} couldn't be read, and one that merged can't be "
    6843-            f"dropped: {answer['why']}. Drop it again once it can be"
    6844-        )
    6845-    return None
    6846-
    6847-

### Call 126

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("tests/test_skills.py",[
    ('''def test_the_push_guard_reaches_closing_py() -> None:
        """153 R8: `_push()` lives in `closing.py`; the guard reads it, and a second push planted
        there is one more than the one."""
        closing = (ROOT / "scripts" / "closing.py").read_text(encoding="utf-8")
        assert "closing.py" in CORE_SOURCES and len(GIT_PUSH.findall(closing)) == 1
        planted = closing + '\\ndef _other(home):\\n    _git(home, "push", "origin", "x")\\n'
        assert len(GIT_PUSH.findall(planted)) == 2
    ''','''# The one forced push's lease (527 R12): the exact commit expected on the change's own branch, or
    # `''`, git's word for no branch there yet.
    LEASE = "f\\"--force-with-lease={ref}:{expected or ''}\\""


    def _push_faults(sources: list[str]) -> list[str]:
        """What is wrong with the core's pushes: more than `_push()`'s, unforced, and
        `_push_change()`'s, forced only by a lease that names a commit; or another caller of that."""
        faults = []
        plain = _function(_defining(sources, "_push"), "_push")
        leased = _function(_defining(sources, "_push_change"), "_push_change")
        found = [len(GIT_PUSH.findall(text)) for text in ("\\n".join(sources), plain, leased)]
        if found != [2, 1, 1]:
            faults.append(f"pushes in the core, in _push() and in _push_change(): {found}")
        call = next((line for line in plain.splitlines() if GIT_PUSH.search(line)), "")
        if "force" in call or '"-f"' in call:
            faults.append(f"_push() forces: {call.strip()}")
        flags = re.findall(r"""f?["']-(?:-force[^"'\\n]*|f)["'].*""", leased)
        if len(flags) != 1 or not flags[0].startswith(LEASE):
            faults.append(f"_push_change() forces without its lease: {flags}")
        if callers := _callers_of(sources, "_push_change") - {"_propose"}:
            faults.append(f"_push_change() is called by {sorted(callers)}")
        return faults


    def _callers_of(sources: list[str], callee: str) -> set[str]:
        call = re.compile(rf"(?<!\\w){callee}\\(")
        return {
            name
            for text in sources
            for name in re.findall(r"\\ndef (\\w+)\\(", text)
            if name != callee and call.search(_function(text, name).replace(f"def {callee}(", ""))
        }


    @pytest.mark.parametrize(
        "said, planted",
        [
            ("pushes in the core", ("\\ndef _say_next(", '\\ndef _other(home):\\n    '
                                    '_git(home, "push", "origin", "x")\\n\\n\\ndef _say_next(')),
            ("without its lease", (LEASE, '"--force"')),
            ("without its lease", (LEASE, 'f"--force-with-lease={ref}"')),
            ("without its lease", (LEASE, '"--force-with-lease"')),
            ("without its lease", (LEASE, LEASE + ', "-f"')),
            ("_push() forces", ('_git_run(home, "push"', '_git_run(home, "push", "--force"')),
            ("is called by", ("\\ndef _wait(c: _Close) -> int:\\n",
                              "\\ndef _wait(c: _Close) -> int:\\n    _push_change()\\n")),
        ],
    )  # fmt: skip
    def test_the_push_guard_reaches_closing_py(said, planted) -> None:
        """153 R8, 527 R12: both pushes live in `closing.py`; the guard reads it, and fails on a third
        push planted there, a bare force, a lease that names no commit, `_push()` gaining a force, or
        another caller of the forced one."""
        assert "closing.py" in CORE_SOURCES and _push_faults(_core_sources()) == []
        closing = (ROOT / "scripts" / "closing.py").read_text(encoding="utf-8")
        assert closing.count(planted[0]) == 1, planted[0]
        faults = _push_faults([closing.replace(*planted)])
        assert len(faults) == 1 and said in faults[0], faults
    '''),
    ('''    """The production gate: no skill pushes, and the script pushes in one function, `_push()`,
        called by publish behind its own approval, and by close and release only when `git.push`
        names them, behind the question each already asks. Ship never pushes."""
    ''','''    """The production gate: no skill pushes, and the script pushes in two functions. `_push()`,
        never forced, is called by publish behind its own approval, and by close and release only when
        `git.push` names them, behind the question each already asks. `_push_change()` (527), leased,
        of the change's own branch, is called by close alone, when the change lands through a pull
        request. Ship never pushes."""
    '''),
    ('''    source = "\\n".join(sources)
        body = _function(_defining(sources, "_push"), "_push")
        git_push = GIT_PUSH
        assert len(git_push.findall(source)) == len(git_push.findall(body)) == 1, "a push outside"
        call = next(line for line in body.splitlines() if git_push.search(line))
        assert "force" not in call and '"-f"' not in call, call

        def callers_of(callee: str) -> set[str]:
            call = re.compile(rf"(?<!\\w){callee}\\(")
            return {
                name
                for text in sources
                for name in re.findall(r"\\ndef (\\w+)\\(", text)
                if name != callee and call.search(_function(text, name).replace(f"def {callee}(", ""))
            }

    ''','''    assert _push_faults(sources) == []
        assert _callers_of(sources, "_push_change") == {"_propose"}
        assert _callers_of(sources, "_propose") == {"_close_pr"}
        assert _callers_of(sources, "_close_pr") == {"cmd_close"}

    '''),
    ('''    callers = callers_of("_push")
    ''','''    callers = _callers_of(sources, "_push")
    '''),
    ('''    assert callers_of("_step_push") == {''','''    assert _callers_of(sources, "_step_push") == {'''),
    ])
    EOF
    grep -n "^def _push(" -A28 scripts/closing.py; grep -n "_propose(\|_close_pr(" scripts/closing.py; sed -n 6750,6822p scripts/sdlc.py
    uv run --group dev ruff format tests; uv run --group dev ruff check tests; uv run --group dev pytest -q tests/test_skills.py -k push 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-300
Exit: 0
Output:
    def _undroppable(home: Path, name: str) -> str | None:
    182 files left unchanged
    All checks passed!
    E       AssertionError: []
    E       assert (0 == 1)
    E        +  where 0 = len([])
    E       AssertionError: _git_run(home, "push"
    E       assert 0 == 1
    E        +  where 0 = <built-in method count of str object at 0x7b6b64000>('_git_run(home, "push"')
    E        +    where <built-in method count of str object at 0x7b6b64000> = '"""closing — close, the push and the main lock, apart from `sdlc.py` so a review can name them.\n\nWhat lives here is...prerequisites": required, "advice": advice},
    E       AssertionError: assert {'_carries_ot..., 'cmd_close'} == {'cmd_close'}
    E
    E         Extra items in the left set:
    E         '_carries_others'
    E         Use -v to get more diff
    FAILED tests/test_skills.py::test_the_push_guard_reaches_closing_py[without its lease-planted4]
    FAILED tests/test_skills.py::test_the_push_guard_reaches_closing_py[_push() forces-planted5]
    FAILED tests/test_skills.py::test_only_the_named_steps_push - AssertionError:...
    3 failed, 5 passed, 555 deselected in 7.01s
    [This command modified 1 file you've previously read: tests/test_skills.py. Call Read before editing.]

### Call 127

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    s=Path("tests/test_skills.py").read_text()
    i=s.index('    flags = re.findall(r"""'); j=s.index('    if callers := _callers_of(sources, "_push_change")')
    s=s[:i]+'''    if leased.count(LEASE) != 1 or re.search(r"""["']-(-force|f["'])""", leased.replace(LEASE, "")):
            faults.append("_push_change() forces without its lease")
    '''+s[j:]
    s=s.replace("""('_git_run(home, "push"', '_git_run(home, "push", "--force"')""","""('"push", "-q", remote, ref]', '"push", "-q", "--force", remote, ref]')""")
    Path("tests/test_skills.py").write_text(s)
    edit("scripts/closing.py",[("        # Landing through a pull request (527), each set by `_close_pr()` and its steps.","        # Landing through a pull request (527), each set by that way's own steps.")])
    EOF
    uv run --group dev ruff format tests; uv run --group dev ruff check tests; uv run --group dev pytest -q tests/test_skills.py -k push 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-300
    grep -n "^def cmd_drop" -A75 scripts/sdlc.py; grep -n "_dropped(\|def test_.*drop" tests/test_pull_request.py
Exit: 0
Output:
    6913-    stamped, unplaced = stamp_dropped(text, date.today().isoformat(), reached)
    6914-    if unplaced:
    6915-        report["refusals"].append(f"{rel}/intent.md: couldn't find {', '.join(unplaced)}")
    6916-        return emit(1)
    6917-    if stamped != text:
    6918-        (path / "intent.md").write_text(stamped, encoding="utf-8", newline="\n")
    6919-        report["done"].append("stamp")
    6920-    adds = [rel, *(p for p in owned if (tree / p).exists())]
    6921-    for args in (["add", "--", *adds], ["commit", "-q", "-m", f"Record why {name} was dropped"]):
    6922-        if args[0] == "commit" and _git(tree, "diff", "--cached", "--quiet") is not None:
    6923-            break  # committed by an earlier run
    1252:def _dropped(root: Path, tree: Path, branch: str, capsys) -> tuple[int, dict]:
    1263:def test_a_proposed_change_can_be_dropped(
    1272:    code, out = _dropped(root, tree, branch, capsys)
    1289:def test_a_merged_or_unproposed_change_is_never_dropped(
    1296:    code, out = _dropped(root, tree, branch, capsys)
    1302:        code, out = _dropped(root, tree, branch, capsys)
    1306:    code, out = _dropped(root, tree, branch, capsys)
    1309:    assert _dropped(root, tree, branch, capsys)[0] == 0
    [This command modified 1 file you've previously read: tests/test_skills.py. Call Read before editing.]

### Call 128

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("scripts/closing.py",[('''    """A git command that reads the remote. Like `_push()`, it never asks:''','''    """A git command that reads the remote. As a push does, it never asks:'''),
    ('''never the base branch or a branch that isn't a change's. Like `_push()`, it
        never asks for a password."""''','''never the base branch or a branch that isn't a change's. It never asks for a
        password either."""''')])
    EOF
    sed -n 1250,1290p tests/test_pull_request.py
Exit: 0
Output:
        fake.pr(n, state=state)
        code, out = _dropped(root, tree, branch, capsys)
        assert code == 0 and out["reached"] == "shipped", out
        _, shown = _close(root, "001", capsys, monkeypatch, check_only=True)
        assert shown["asks"] is True and f"withdraw #{n}" in shown["question"], shown
        assert fake()["prs"][0]["state"] == state
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0, out
        assert fake()["prs"][0]["state"] == "CLOSED"
        said = fake()["prs"][0]["comments"]
        assert ["The problem went away." in c for c in said] == ([True] if state == "OPEN" else [])
        assert _line(root, "main")[0] == f"Drop {branch}"
        assert not tree.exists() and _record(root) == {} and "refs/sdlc/" not in _refs(root)
        assert branch in _refs(remote)
        (dropped,) = sdlc.dropped_changes(root, None, "main")
        assert dropped["name"] == branch


    def test_a_merged_or_unproposed_change_is_never_dropped(
        tmp_path, fake, remote, capsys, monkeypatch

### Call 129

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("tests/test_pull_request.py",[('''    assert code == 0 and out["reached"] == "shipped", out
        _, shown''','''    assert code == 0 and out["reached"] == "shipped", out
        assert out["pull_request"] == fake()["prs"][0]["url"]
        _, shown''')])
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k can_be_dropped 2>&1 | grep -E "^E  |passed|failed" | head -5
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("scripts/sdlc.py"); s=p.read_text()
    a='''    if stage == "shipped" and (why := _undroppable(main_root(root), name)):
            report["refusals"].append(why)
    '''
    assert s.count(a)==1
    s=s.replace(a,'''    if stage == "shipped" and (why := _undroppable(main_root(root), name)):
            report["refusals"].append(why)
        elif stage == "shipped" and (url := proposals(main_root(root))[name].get("url")):
            report["pull_request"] = url
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_pull_request.py -k "dropped" 2>&1 | grep -E "^E  |passed|failed" | head -5
    grep -n "recover.md\|undone.md\|cases.md" skills/ship/SKILL.md; grep -n "insights.md" skills/retro/SKILL.md; grep -n "side file\|_side_files" tests/test_skills.py | head -20; grep -n "test_every_wait_names_its_preview" -A45 tests/test_skills.py; grep -n "sdlc:close" tests/test_skills.py | head -20
Exit: 0
Output:
    377-        ["duplicate", "not-a-bug", "wontfix", "cant-reproduce"],
    378-        ["superseded", "declined", "stale"],
    379-    ),
    380-}
    381-RETIRE_FLAG = "--retire <id> <reason> [why]"
    382-RETIRE_WORDS = f"`{RETIRE_FLAG}` retires that entry straight away"
    383-# Each skill's whole sentence, its tail the question that skill's bare id asks.
    384-RETIRE_SENTENCE = {
    385-    "sdlc:idea": f"{RETIRE_WORDS}, with no edit-or-retire question",
    386-    "sdlc:bug": f"{RETIRE_WORDS}, with no retire-or-retag question",
    387-}
    388-RETIRE_QUESTION = 'Remove <id> from .sdlc/work/inbox.md as <reason> and commit it as "Retire <id>"?'
    389-
    390-
    391-@pytest.mark.portable
    392-@pytest.mark.parametrize("name", sorted(RETIRE_REASONS))
    149:    "sdlc:close": [
    321:    "sdlc:close": ["the commit", "`deletes`", "`push.unpushed.ahead`", "`cleanup`"],
    641:    assert "/sdlc:close" in ship
    1154:        if _id(skill) not in ("sdlc:close", "sdlc:drop"):

### Call 130

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("tests/test_skills.py",[('''def _function(source: str, name: str) -> str:
    ''','''CLOSE_QUESTION = (
        '> `Close NNN-slug: fast-forward <git.base> to it, archive it to <where>, commit the removal of '
        '.sdlc/work/NNN-slug/ as "Close NNN-slug", then remove its worktree and delete its branch? '
        "(yes / no)`"
    )


    def test_a_pull_request_s_question_is_the_script_s() -> None:
        """527 R30: under close's one WAIT heading, a run that lands through a pull request asks what
        `close --check` worded, whole, and is skipped only on the script's `asks: false`; the skill
        words none of it. A local close's question is as it was."""
        text = (ROOT / "skills" / "close" / "SKILL.md").read_text(encoding="utf-8")
        side = (ROOT / "skills" / "close" / "pull-request.md").read_text(encoding="utf-8")
        assert len(re.findall(r"^#+ .*WAIT", text + side, re.M)) == 1
        wait = " ".join(text.split("## Step 2")[1].split("## Step 3")[0].split())
        assert CLOSE_QUESTION in wait
        assert "When the JSON's `land` is `pr`, ask its `question` instead, word for word" in wait
        assert "its `preview` as the `preview`" in wait
        assert "Only when its `asks` is `false` is there nothing to ask" in wait
        # Worded once, by the script: every kind it asks, none of them in the skill.
        body = _function((ROOT / "scripts" / "closing.py").read_text(encoding="utf-8"), "_question")
        for start in ("Propose {b}:", "Propose {b} again:", "Keep {b} waiting", "Finish {b}, merged"):
            assert start in body
            assert start.replace("{b}", "NNN-slug") not in text + side
        assert "`question`" in side and "`asks`" in side


    def _function(source: str, name: str) -> str:
    ''')])
    p=Path("skills/close/SKILL.md"); s=p.read_text()
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a)
        s=s.replace(a,b)
    r("when commands.close_cleanup_runs says close runs it, or hand it to the human. Use after","when commands.close_cleanup_runs says close runs it, or hand it to the human. Where git.land is pr, open a pull request instead, bring it up to date, and finish the change once GitHub has merged it. Use after")
    r('''**Everything it runs refuses rather than forces.**''','''**A repo can land through pull requests instead.** With `[git] land = "pr"` on the base branch,
    `main` moves only on GitHub: close pushes the change's branch with its `Close` commit and opens a
    pull request, and a later run, once GitHub has merged it, does the rest. The JSON says so with
    `land: "pr"`, and `pull-request.md`, beside this file, says what each step does then. The plugin
    never merges or approves one.

    **Everything it runs refuses rather than forces.**''')
    r('''`config`'s `git.base` is the branch close lands on,''','''**With `land` `pr` in the JSON, read `pull-request.md` now**, whatever `config` says: the script
    reads the base branch and the change's own record, and a change proposed before the key went back
    to `local` still finishes that way. Without `land` in it, this file is all of it.

    `config`'s `git.base` is the branch close lands on,''')
    r('''Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order, labelled as written, `header` the skill's name, and the commit `main` moves''','''When the JSON's `land` is `pr`, ask its `question` instead, word for word, with its `preview` as the
    `preview` of each yes option: the script words it from what that run and the ones after it do. Only
    when its `asks` is `false` is there nothing to ask, since an earlier yes covers the run: say so, and
    go on to Step 3.

    Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order, labelled as written, `header` the skill's name, and the commit `main` moves''')
    r('''- `git push` from this skill, tags, pull requests. Never: the script's own push step is the only
      one, and only when `git.push` names close.''','''- `git push` from this skill, or tags. Never: the script's own push steps are the only ones, the
      base branch's when `git.push` names close, and the change's own branch when it lands through a
      pull request.
    - Merging, approving or reviewing a pull request, or changing a setting on GitHub: a person's.''')
    p.write_text(s)
    Path("skills/close/pull-request.md").write_text('''# Close — through a pull request

    `close --check`'s JSON names this way with `land: "pr"`. The base branch moves only on GitHub, so a
    change takes more than one run of close: the first proposes it, a later one finishes it once GitHub
    has merged it, and any between say how it stands or bring it up to date. Everything `SKILL.md` says
    holds but for what is here.

    ## Step 0

    `state` is where the change stands: `null` (nothing proposed yet), `proposed`, `stale` (the base
    branch moved, or the change was shipped again), `merged` or `closed`. `pr` is the pull request:
    `number` and `url`, `approvals`, `checks`, whether `auto_merge` is on and `why` it isn't, and, when
    this run sends them, its `title` and `body` as they will be sent. `question`, `preview` and `asks`
    are Step 2's. `--check` writes and fetches nothing, so `deletes.unknown` can say that the base
    branch's new commits aren't here to read yet.

    A refusal here is said and stopped on as any other is. Three have a way on of their own:

    - **Commits only the local base branch has.** No pull request carries them, so close stops until
      they are on the remote or set aside. The refusal lists them and gives both ways. Never rebase
      them: a `Drop` merge replayed puts the dropped change's code on the base branch.
    - **A commit on the change's branch on the remote that close didn't push.** Somebody else's work:
      the refusal lists it. The human decides, and nothing overwrites it.
    - **Merged by squash, or with a merge commit.** The change is on the base branch, but no release,
      retro or metric will count it. Say that plainly, then run Step 0 again with `--unrecorded` when
      the human wants it finished all the same:

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --unrecorded --check
      ```

    ## Step 1

    Show the state, the pull request's `url` when it has one, its approvals and checks, and what
    `skipped` lists: the steps this run would take. When the run sends the pull request's text, show its
    `title` and `body` whole, since the team reads them.

    ## Step 2

    The script's `question` covers this run and the ones after it on the same change: once it is
    answered yes, bringing the branch up to date and finishing the change ask nothing more. `asks` is
    `true` again when something it named has changed: the change was shipped again, the deploy or the
    cleanup command is another, or it is finished `--unrecorded`. A drop always asks.

    ## Step 3

    `ExitWorktree` first only when `skipped` lists `remove worktree`: a change that is only proposed
    keeps its worktree, and the session can stay in it. Then run close as `SKILL.md` says, or, for a yes
    to the `--unrecorded` question:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --unrecorded
    ```

    - Exit 0 with `state` `proposed`: the pull request is open and waiting. That is no failure, and the
      change hasn't landed.
    - Exit 0 with `state` `closed`: somebody closed it unmerged. `next` gives the two ways on, and which
      is the human's to say.
    - Exit 0 with `remove worktree` in `done`: merged, checked and finished.
    - Exit 1: a step refused, with `done` saying what was. A rerun goes on from there and opens no second
      pull request. A rebase that conflicts leaves the branch, the remote and the pull request as they
      were: `/sdlc:ship NNN` resolves it, then close again.

    ## Step 4

    For a change that is waiting, report its `url`, its approvals and checks, and `next` as printed. With
    `auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and merge*,
    never squash or a merge commit. With `renumbered`, name each register entry filed under another id,
    the old and the new. Say that the worktree and branch stay until it has merged.

    For one that is finished, report as `SKILL.md` says, and that nothing was pushed: GitHub moved the
    base branch. With `unrecorded`, repeat what won't be counted, and that `artifacts_kept` names the
    ref that still holds its folder. With `proposal_left`, say its record is still there and why.
    ''')
    p=Path("skills/drop/SKILL.md"); s=p.read_text()
    r('''Not for a shipped change (that's /sdlc:close),''','''Not for a shipped change (that's /sdlc:close), unless it waits on a pull request that hasn't merged, which this withdraws,''')
    r('''Any other refusal stands: a shipped
    change goes to `/sdlc:close`, and uncommitted work''','''Any other refusal stands: a shipped
    change goes to `/sdlc:close`, unless it was proposed through a pull request (`[git] land = "pr"`)
    that never merged, which `drop --check` then names as `pull_request`; and uncommitted work''')
    r('''Show the human: the change, the stage it reached, the section, the paths''','''Show the human: the change, the stage it reached, its `pull_request` when it has one, the section,
    the paths''')
    r('''`<where>` is `its GitHub issue` or the host's command. When `archive.kept_because` is set, leave out `archive''','''When `drop --check` gives `pull_request`, put `withdraw <pull_request> if it is still open, ` before
    `record a "Drop NNN-slug" commit`: close closes it on GitHub with the reason as a comment, and the
    branch pushed for it stays on the remote.

    `<where>` is `its GitHub issue` or the host's command. When `archive.kept_because` is set, leave out `archive''')
    r('''- Exit 0: mirrored, recorded in the `Drop` commit, worktree removed, branch deleted.''','''- Exit 0: mirrored, recorded in the `Drop` commit, worktree removed, branch deleted; its pull
         request closed first, with `withdraw pull request` in `done`.''')
    r('''it wasn't, and where the session is now. Be explicit''','''it wasn't, its pull request withdrawn if it was, and where the session is now. Be explicit''')
    r('''- A shipped change: `/sdlc:close`.''','''- A shipped change: `/sdlc:close`, unless its pull request never merged. One that merged landed.''')
    p.write_text(s)
    EOF
    git diff --stat -- skills; uv run --group dev ruff format tests; uv run --group dev pytest -q tests/test_skills.py tests/test_output_checks.py tests/test_feature_map.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-300
Exit: 0
Output:
     skills/close/SKILL.md | 23 ++++++++++++++++++++---
     skills/drop/SKILL.md  | 19 +++++++++++++------
     2 files changed, 33 insertions(+), 9 deletions(-)
    1 file reformatted, 181 files left unchanged
    E       AssertionError: assert ['Sdlc-LandedVia'] == []
    E
    E         Left contains one more item: 'Sdlc-LandedVia'
    E         Use -v to get more diff
    FAILED tests/test_feature_map.py::test_every_fixed_term_has_an_entry - Assert...
    1 failed, 621 passed in 12.75s
    [This command modified 3 files you've previously read: skills/drop/SKILL.md, tests/test_skills.py, skills/close/SKILL.md. Call Read before editing.]

### Call 131

Command:
    sed -n 2086,2136p scripts/closing.py; grep -n "def cli_close" -B22 -A8 scripts/sdlc.py; ls evals | head -40; ls evals/cases 2>/dev/null | grep -i "close\|drop"
Exit: 0
Output:
    12243:def cli_closes(root: Path, home: Path, args) -> int:
    12244-    return cmd_closes(root, args.id)
    12245-
    12246-
    12247-def _closes_report(root: Path, path: Path) -> dict:
    12248-    """The issues change `path`'s `closes:` line names, with titles where the tracker answers,
    12249-    for `closes` and `preflight`."""
    12250-    home = main_root(root)
    12251-    cfg = load_config(home)[0]
    close
    fixtures
    idea
    intent
    intent-product
    scaffold.sh
    setup
    ship
    ship-behaviour
    ship-open-finding
    spec

### Call 132

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("scripts/closing.py"); s=p.read_text()
    a='''    remote and GitHub are read before they are written."""
        if c.report["refusals"]:
    '''
    assert s.count(a)==1
    s=s.replace(a,'''    remote and GitHub are read before they are written."""
        c.report["land"] = "pr"  # said on a refusal too, so the skill knows which way this is
        if c.report["refusals"]:
    ''')
    assert s.count('c.report.update(state=c.state, land="pr")')==1
    s=s.replace('c.report.update(state=c.state, land="pr")','c.report["state"] = c.state')
    a='c.report.update(state=sdlc.run_records.proposal_state(entry, said, False), land="pr")'
    assert s.count(a)==1
    s=s.replace(a,'c.report["state"] = sdlc.run_records.proposal_state(entry, said, False)')
    p.write_text(s)
    EOF
    sed -n 90,160p docs/REFERENCE.md; sed -n 295,325p docs/REFERENCE.md; sed -n 373,470p docs/CONTRIBUTING.md; sed -n 185,222p scripts/metrics.py; grep -n "^## \|^### " docs/REFERENCE.md | sed -n 1,90p
Exit: 0
Output:
    from the operating system's accounting, `getrusage(RUSAGE_CHILDREN)`. `Sdlc-Use: <step> runs=<n>
    22:## Configuration: `.sdlc/config.toml`
    223:### Your own skills' cases: `[cases]`
    258:### Risky paths: `[review]`
    297:### The base branch: `[git] base`
    342:### Whether the factory is enabled: `config`'s `factory`
    359:### The environment a host's command gets
    376:### The machine's share: `SDLC_CPUS`
    451:### A host resource the check waits on: the factory's `[park]`
    489:## The docs
    584:## Templates: `.sdlc/templates/`
    618:## After an update: refresh, reset, uninstall
    777:## `.sdlc/work/` and worktrees
    1499:## Numbering
    1524:## Trackers
    1582:## The project doc
    1611:## The product doc
    1659:## Releases
    1802:## Retrospectives
    2472:## Metrics

### Call 133

Command:
    grep -n "git\.push\|sdlc.py deployed\|\`deployed\`\|Sdlc-Base\|Sdlc-Deploy\|sdlc-deploy\|DEPLOY_RECORD" docs/*.md README.md plugins/factory/README.md guide/*.md defaults/*.md templates/*.md scripts/metrics.py | cut -c1-220; grep -n "dropped_at" -r guide defaults docs templates | cut -c1-200; grep -n "one git push\|only push\|git push" docs/*.md README.md plugins/factory/README.md | cut -c1-200
Exit: 0
Output:
    docs/FEATURES.md:58:- **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retri
    docs/FEATURES.md:217:- **`Sdlc-Base`**: where the change's branch started, so its size is all of its commits. Specified: `scripts/sdlc.py`. Depends on: `change`.
    docs/REFERENCE.md:152:`archive.command`, `git.push` and `release.remote`, where it pushes) carries a `commands` signal
    docs/REFERENCE.md:167:`sdlc-deploy.json` in the git common dir (state like the caches, in no checkout), holds facts in
    docs/REFERENCE.md:172:  `sdlc-deploy.<NNN-slug>.lock` in the git common dir. `status` and the board try it read-only,
    docs/REFERENCE.md:200:`status` and the board show it among what needs you, and `sdlc.py deployed <NNN>` removes it.
    docs/REFERENCE.md:208:says, or the step a waiting one handed them, `sdlc.py deployed <NNN>`, their word that it is
    docs/REFERENCE.md:1983:(`load_config()` included, so `git.base` and `git.push` are read by every command that loads the
    docs/REFERENCE.md:2876:Where a change started is recorded as `Sdlc-Base: <sha>`: the base branch's tip just before close
    plugins/factory/README.md:229:  what its output says, then `sdlc.py deployed <NNN>`, then `/sdlc-factory:land` again. A
    plugins/factory/README.md:240:  `archive.target`, `archive.command`, `git.push` or `release.remote` (where a close pushes) carries
    guide/process.md:176:dropped_at:        # stamped by /sdlc:drop: the stage a dropped change reached
    guide/process.md:406:`sdlc.py drop` stamps `stage: dropped` and `dropped_at:` (the stage it reached) and commits the

### Call 134

Command:
    sed -n 1,62p docs/FEATURES.md | cut -c1-520; grep -n "\`git\.\|\`deployed\|Sdlc-Base\|sdlc-deploy" docs/FEATURES.md | cut -c1-300; grep -n "close" docs/PROCESS.md | cut -c1-220 | head -40; sed -n 1535,1545p docs/REFERENCE.md; sed -n 2870,2885p docs/REFERENCE.md; sed -n 160,222p docs/REFERENCE.md; grep -n "Sdlc-Base" scripts/*.py | head; sed -n 235,245p plugins/factory/README.md
Exit: 0
Output:
    or more than one, is refused rather than guessed at.

    A `[docs]` path under `.sdlc/work/` is read like any other, from the checkout `config` runs in.

    scripts/closing.py:2053:REMADE = ("Sdlc-Base", "Sdlc-Fixes", "Sdlc-Origin", LANDED_VIA)
    scripts/retro.py:6138:    roles' names, `Sdlc-Origin`, `Sdlc-Base`, reasons and problems never pass."""
    scripts/sdlc.py:8196:    commit `close` names says on its `Sdlc-Base:` line, or as close keeps it in `BASE_REF` between
    scripts/sdlc.py:8201:    `Sdlc-Base:` line names, whose changes aren't its own. None when nothing says."""
    scripts/sdlc.py:8727:BASE_KEY = "Sdlc-Base"
      branch's `close_cleanup_runs` true, the question's details and what it shows name the cleanup each close
      runs as its last step too (`Cleanup after its close:`), beside the deploy and never a signal.
      Since a close reads what it runs from the config an earlier change in the batch already landed,
      a change whose own `.sdlc/config.toml` sets, changes or removes `land_deploy`,
      `land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
      `archive.target`, `archive.command`, `git.push` or `release.remote` (where a close pushes) carries
      a `commands` signal naming each key with its value on the base and once it lands
      (`What a close runs, as it sets it:` under the change), measured against where the
      change forked, so a key only the base moved is never its; a config that won't parse is the same
      signal, never an exclusion. The
      question then says your yes covers what its changes set taking effect, so such a batch never

### Call 135

Command:
    sed -n 1,80p tests/test_feature_map.py; grep -n "^def test" tests/test_feature_map.py; sed -n 25,40p README.md; grep -n "Projects-only\|protected" README.md docs/REFERENCE.md | head
Exit: 0
Output:
    374:def test_agents_md_architecture_stays_a_map() -> None:
    412:def test_docs_spell_each_constant_as_the_code_does() -> None:
    433:def test_tell_and_amend_are_on_both_maps() -> None:
    444:def test_instruct_is_on_both_maps() -> None:
    | `/sdlc:release` | when `/sdlc:status` says Release due: the version they add up to, committed and tagged |
    | `/sdlc:publish` | after release, or when status says Unpushed: push `main` (and the tag), then run your publish command |
    | `/sdlc:retro` | after a few releases: look back across them and set the direction |
    | `/sdlc:uninstall` | when a repo stops using the plugin: remove what setup wrote, once nothing is open |
    | `/sdlc:update` | when a session says a release is out: this repo's update steps, run behind one yes |

    Every skill that writes shows you exactly what it will write and asks a literal yes/no question
    first. Nothing is pushed without one of those yeses: in a GitHub repo, close's and release's
    include pushing `main` (`[git] push` in `.sdlc/config.toml`, `[]` to leave it to
    `/sdlc:publish`), and `/sdlc:status` says when landed work isn't on the remote yet.

    ## Install

    You need [Claude Code](https://claude.com/claude-code), git, and
    [`uv`](https://docs.astral.sh/uv/): every skill runs the plugin's script through
    `uv run --script`, which brings its own dependencies, so your repo needs no Python setup of its

### Call 136

Command:
    sed -n 363,432p tests/test_feature_map.py; wc -w AGENTS.md; sed -n 1550,1581p docs/REFERENCE.md; sed -n 326,341p docs/REFERENCE.md; sed -n 205,225p docs/FEATURES.md | cut -c1-260; grep -n "never pushes\|only when .git.push\|never forced" README.md docs/*.md guide/*.md plugins/factory/README.md defaults/*.md| cut -c1-200; sed -n 36,75p docs/PROCESS.md; grep -n "bugs --introduced\|squash" docs/REFERENCE.md | head
Exit: 0
Output:
    ## The release loop

    `/sdlc:status` says a release is due from the changes closed since the last tag. The two WAITs
    keep what can be undone (the tag) apart from what can't (the push). With `[[release.unit]]`, the
    loop runs once per unit, from the changes whose diff touches its paths, and one release commit and
    its one question carry every unit, with a tag for each.

    ```mermaid
    flowchart TD
      landed["changes landed since the last tag, each with its impact"] --> release
      release["/sdlc:release<br/>calls: config, unreleased, release<br/>proposes the version from the highest impact"]
      release --> wrelease["WAIT: /sdlc:release"]
      wrelease --> tagged["writes: the version files, the changelog, a Release commit and its tag"]
      tagged --> publish["/sdlc:publish<br/>calls: config, publish"]
      publish --> wpublish["WAIT: /sdlc:publish"]
      wpublish --> users["pushes the base branch and the tag, never forced; runs the host's publish command"]
    ```

    784:rewritten, so release, retro and `bugs --introduced` read only `.sdlc/work/` from then on;
    2878:branch. Retro's sizes, the rework `final` counts and `bugs --introduced` measure a change from

### Call 137

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("docs/REFERENCE.md",[
    ('''push = ["close", "release"]                 # optional: the steps''','''land = "local"                              # the default: close lands on the local base branch; "pr" = through a pull request
    push = ["close", "release"]                 # optional: the steps'''),
    ('''`archive.command`, `git.push` and `release.remote`, where it pushes) carries a `commands` signal
    at the factory's landing instead,''','''`archive.command`, `git.push` and `release.remote`, where it pushes, and `git.land`, whether it
    lands here at all) carries a `commands` signal at the factory's landing instead,'''),
    ('''### Whether the factory is enabled: `config`'s `factory`
    ''','''### Landing through a pull request: `[git] land`

    Unset or `"local"`, `/sdlc:close` fast-forwards the local base branch to a change, and `[git] push`
    says whether that reaches the remote. With `"pr"`, for a base branch that takes no push and wants a
    review, close opens a pull request instead, and the base branch moves only when GitHub merges it:

    1. **The first run proposes the change.** It brings the local base branch to the remote's, rebases
       the change if that moved, makes the `Close NNN-slug` commit on top of it, pushes both as the
       change's own branch and opens a pull request from the change's intent, ship's findings and a
       `Closes #N` for each issue. It turns on GitHub's auto-merge, by rebase, and stops there: the
       worktree, the branch and the folder stay, since the change hasn't landed.
    2. **GitHub merges it** once the rules you set there pass. The plugin never merges, approves or
       reviews a pull request. Where GitHub refuses auto-merge, close gives its reason, and a person
       uses *Rebase and merge*.
    3. **A later run goes on from where it stands.** Still open, it says how: approvals, checks,
       auto-merge. With the base branch moved, or the change shipped again, it rebases the change, makes
       its `Close` commit anew and updates the same pull request. Merged, it checks what landed, brings
       the local base branch up to it, archives the change, runs its deploy and cleanup, and removes the
       worktree and the branch. It makes no commit then, and pushes nothing. Closed unmerged, it names
       the two ways on: `/sdlc:drop`, which withdraws a pull request still open, or reopening it.

    One yes covers all of that for the change. Close asks again only when what it named has changed: the
    change was shipped again, or the deploy or cleanup command is another. `/sdlc:status` and the board
    show a proposed change under Landing as `waiting on review`, with its URL, from what close last saw.
    They never ask GitHub, so run close to find out whether it merged.

    Close reads `land` from the base branch, as it reads the deploy, so the change that sets it lands
    the old way and the next one is proposed. A change already proposed finishes through its pull
    request even after the key goes back to `local`. What close keeps between its runs is
    `sdlc-proposals.json` in the git common dir and the ref `refs/sdlc/proposed/<NNN-slug>`, both gone
    with the change.

    **The push.** Close pushes the change's own branch, and nothing else, with a lease that names the
    exact commit it expects there: a commit somebody else pushed is refused, listed and never
    overwritten. `[git] push` doesn't govern it. The branch stays on the remote after the merge unless
    the repo deletes merged branches itself.

    **What GitHub must keep.** A release, the retrospective and the metrics all count a change by its
    own commits followed by its `Close` on the base branch's first-parent line, which only a rebase
    merge keeps. A pull request merged by squash or with a merge commit has landed, but nothing counts
    it: close refuses it, says so, and `close <NNN> --unrecorded` then finishes the tidying without a
    record. The `Close` commit carries `Sdlc-LandedVia: way=pr commits=<n>`; its author date is the day
    the change was proposed, where its measured time ends, and its committer date the day it landed. The
    retrospective reports how many changes landed this way and their median wait between the two.

    **To switch,** run `sdlc.py pr-check`, which changes nothing and lists each of these as `met`,
    `unmet` or `unknown`, with what to do:

    - the GitHub tracker, changes numbered by its issues, a remote, and `gh` signed in;
    - *Allow rebase merging* on in the repo's settings;
    - git 2.40 or later;
    - the local base branch where the remote's is, no change part way through a close, and no open
      deploy.

    It advises, and never fails on, auto-merge allowed, squash merging and merge commits turned off, and
    `commands.land_deploy` unset where your CI deploys on a merge. Then land an ordinary change that sets
    `land = "pr"`.

    **Its limits:**

    - **Commits only the local base branch has stop it.** `/sdlc:idea`, `/sdlc:bug`, `/sdlc:triage`,
      setup, a retrospective, a release and a `Drop` still commit there, and no pull request carries
      them. Close lists them: `/sdlc:publish` pushes them where the remote takes a push; where it
      doesn't, set them aside with `git branch <name> <base>`, then `git reset --keep <remote>/<base>`.
      Register entries set aside this way are out of the register until you bring them back.
    - **A release still pushes the base branch,** which a protected one refuses.
    - **The factory doesn't land this way.** `/sdlc-factory:land` and autopilot refuse, and a change the
      factory built is shipped and closed by hand.
    - **A teammate's commits on the change's branch** aren't taken up: close stops on them.
    - **The `Close` commit isn't signed,** so a base branch that requires signed commits won't take it.
    - **A change is numbered before it is proposed,** so two proposed at once can hold the same register
      id. The second is given the next free one, and close says which.

    ### Whether the factory is enabled: `config`'s `factory`
    '''),
    ('''it, so a commit the change made before its folder is counted.''','''it, so a commit the change made before its folder is counted. One that landed through a pull request
    is measured from its commits as they landed, counted back from its `Close` by `Sdlc-LandedVia`'s
    `commits=`, since GitHub gives each a new sha on a base that may have moved.'''),
    ])
    edit("docs/CONTRIBUTING.md",[('''A tracker that reads the issues people file has `intake()`.''','''A tracker whose host has pull requests also has these, all optional. `[git] land = "pr"` needs the
    first two, and close refuses a tracker without them by name:

    - `propose(change)`: open a pull request from the pushed `change["branch"]` into `change["base"]`
      with `title` and `body`, or bring the one already open from that branch up to date, then have the
      host merge it by rebase once its own rules pass: `{number, url, auto_merge, why, error}`. `why` is
      the host's reason when it won't merge by itself, never a failure; `error` why there is no pull
      request. A None `title` leaves an open one's text alone. With `withdraw`, a reason, it closes the
      open one with that comment. It never merges, approves or reviews, and never opens a second;
    - `proposal(ref)`: one pull request read by number or branch: `{number, url, state, head, sha,
      approvals, checks, mergeable, auto_merge, why}`, `state` being `open`, `merged`, `closed` or
      `unknown`, which is what an unreadable one is, always with a `why`. With `ref` None, what the repo
      allows: `{rebase, squash, merge, auto_merge, signed_in, why}`, each None when it couldn't be read;
    - `owns(change)`: why the issue with the change's number isn't the one it was numbered from, or
      None: a pull request that says `Closes #N` closes it as it merges. Read before a first proposal.

    A tracker that reads the issues people file has `intake()`.''')])
    edit("docs/FEATURES.md",[('''- **`WAIT`**: the one step''','''- **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` commit and opened the pull request, GitHub merges it by rebase under the team's rules, and a later close finishes it. `sdlc.py pr-check` lists what a repo needs first. Never landed until it has merged. Specified: `docs/REFERENCE.md`. Depends on: `change`, `/sdlc:close`.
    - **`WAIT`**: the one step'''),
    ('''- **`Sdlc-Findings`**: ship's''','''- **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed; none on a local close. Specified: `docs/REFERENCE.md`. Depends on: `proposed change`.
    - **`Sdlc-Findings`**: ship's''')])
    edit("docs/PROCESS.md",[('''  wclose --> landed
    ''','''  wclose --> landed
      wclose -.->|git.land is pr| proposed["a pull request, waiting on review<br/>GitHub merges it by rebase; a later close finishes the change"]
      proposed --> landed
    ''')])
    edit("scripts/metrics.py",[('''`Sdlc-Landed: by=<who>` has three values,''','''A change that landed through a pull request (527) says so on its `Close` commit, the last line of
    it: `Sdlc-LandedVia: way=pr commits=<n>`, `n` the change's own commits, those before the `Close` on
    the base's first-parent line, so a reader counts back past them rather than trust a sha GitHub
    rewrote. That commit's author date is when the change was proposed, where its spans end, and its
    committer date when it landed. A line without it, every local close, landed here. Written by
    `closing.py`, not a function here, and read back as the dict `landedvia`.

    `Sdlc-Landed: by=<who>` has three values,''')])
    edit("scripts/closing.py",[
    ('''`_push()` with `_push_plan()`. This
    repo lists''','''`_push()` with `_push_plan()`. Landing through a pull request (527, `[git] land = "pr"`) is here too,
    from `_through_pr()` down: `cmd_close()` hands such a change to `_close_pr()`, which proposes it
    (`_propose()`), waits on it, or finishes it once GitHub merged it (`_finish()`, whose steps are
    `_finish_steps()`). A local close runs none of it, and `cmd_pr_check()` says what a repo needs first.
    This repo lists'''),
    ('''What it keeps: `_push()` is the core's one git push, never forced, called only by `cmd_publish`,
    and by `cmd_close` and `cmd_release` through `_push_plan()`; close holds''','''What it keeps: the core pushes in two functions. `_push()` is never forced, called only by
    `cmd_publish`, and by `cmd_close` and `cmd_release` through `_push_plan()`. `_push_change()` is
    the one forced push, called only by `_propose()`: a change's own branch, never the base's, with a
    lease naming the exact commit expected there. While a change waits on its pull request, its `Close`
    commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local branch, whose
    folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop is safe to
    rerun, and close never merges, approves or rebases on GitHub. Close holds'''),
    ])
    edit("plugins/factory/README.md",[('''`archive.target`, `archive.command`, `git.push` or `release.remote` (where a close pushes) carries
    ''','''`archive.target`, `archive.command`, `git.push`, `release.remote` (where a close pushes) or
      `git.land` (whether a close lands here at all) carries
    ''')])
    edit("README.md",[('''`/sdlc:publish`), and `/sdlc:status` says when landed work isn't on the remote yet.
    ''','''`/sdlc:publish`), and `/sdlc:status` says when landed work isn't on the remote yet. Where the base
    branch takes changes only by pull request, `[git] land = "pr"` has close open one instead
    ([Landing through a pull request](docs/REFERENCE.md#landing-through-a-pull-request-git-land)).
    ''')])
    EOF
    grep -n "The plugin's only push" scripts/closing.py; grep -n "refuse\b" plugins/factory/README.md | head -5; grep -n "^## \|^### " plugins/factory/README.md | head -40; grep -n "docs/REFERENCE.md#" README.md | head -4; grep -n "landedvia" scripts/*.py; grep -n "def _step_measure\|def parse_trailers" scripts/*.py
Exit: 0
Output:
    338:## Rounds that converge
    745:### The loop's states
    778:### The patch round
    830:## Decisions that are yours
    1007:## The agents
    1059:### Each agent's effort, and Fable on your word
    1091:## What it leaves in the change's folder
    1305:## Configuration: `.sdlc/factory.toml`
    1444:## Autopilot
    1571:### Why these defaults
    1598:## Mechanism
    1730:### What sdlc reads and writes of the factory's
    1781:## License
    36:([Landing through a pull request](docs/REFERENCE.md#landing-through-a-pull-request-git-land)).
    233:[After an update](docs/REFERENCE.md#after-an-update-refresh-reset-uninstall).
    scripts/metrics.py:214:`closing.py`, not a function here, and read back as the dict `landedvia`.
    scripts/retro.py:2420:        if ((c.get("metrics") or {}).get("landedvia") or {}).get("way") == "pr"
    scripts/sdlc.py:8205:    via = said.get("landedvia") or {}
    scripts/closing.py:1672:def _step_measure(c: _Close) -> str | None:
    scripts/metrics.py:2290:def parse_trailers(body: str | None) -> dict | None:

### Call 138

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("scripts/closing.py",[('''The plugin's only push, called by publish, and by close and
        release when `git.push` names them.''','''The plugin's only push of the base branch and tags, called by
        publish, and by close and release when `git.push` names them.''')])
    edit("AGENTS.md",[
    ('''**Dropping.** `/sdlc:drop`''','''**Landing through a pull request: `_close_pr()`,** where the base branch's `[git] land` is `"pr"`
    (`_through_pr()`, read as the deploy is). A first run of close pushes the change's own branch with
    its `Close` commit and opens a pull request through the tracker's `propose()`; a later one, by
    `run_records.proposal_state()`, waits, brings the branch up to date, or finishes it once GitHub
    merged it by rebase, checking the shape and committing and pushing nothing. The plugin never merges
    or approves one. While it waits, the `Close` commit is only on the remote branch and under
    `PROPOSED_REF`, never on the local branch, whose folder every reader needs. The record,
    `PROPOSALS` in the git common dir, says how far close got; `status` and the board read it alone,
    never the tracker (`proposal_said()`). `Sdlc-LandedVia` says how many commits to count back from
    the `Close` (`_change_base()`), whose author date is the proposal's day (`measured_at`). One yes
    covers the later runs unless what it named changed: the script words the question and says `asks`
    (`_covered()`, `_question()`). The factory lands nothing this way (`pr_mode_refusal()`).
    REFERENCE.md, *Landing through a pull request*; `closing.py`'s docstring.

    **Dropping.** `/sdlc:drop`'''),
    ('''that keeps `main`'s tree (`_drop_record()`). `closed_changes()`''','''that keeps `main`'s tree (`_drop_record()`). A shipped change is dropped only while its pull request
    hasn't merged (`_undroppable()`), which close withdraws first. `closed_changes()`'''),
    ('''skill has a `push` rule or runs `git push`; the core's one git push is in `closing.py`'s
      `_push()`, never forced, called only by `cmd_publish`, and by `cmd_close` and `cmd_release`
      through `_push_plan()`, so each pushes only when `git.push` names it, behind the question it
      already asks. Ship never pushes.''','''skill has a `push` rule or runs `git push`; the core's two git pushes are in `closing.py`.
      `_push()`, never forced, is called only by `cmd_publish`, and by `cmd_close` and `cmd_release`
      through `_push_plan()`, so each pushes only when `git.push` names it, behind the question it
      already asks. `_push_change()`, the one forced push, is called only by close's `_propose()`, for
      a change that lands through a pull request: its own branch alone, with a lease naming the exact
      commit expected there. Ship never pushes.'''),
    ])
    EOF
    sed -n 740,778p plugins/factory/README.md; sed -n 205,216p plugins/factory/README.md; sed -n 1448,1470p plugins/factory/README.md
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py tests/test_defaults.py tests/test_modules.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-300
Exit: 0
Output:
    outcomes, else the writer's, else `none`), the seed's `origin:`, its number in the heading and
    `opened_by: autopilot`; and
    lands what is ready as a train (`land-check`, `train --begin --by autopilot`, `train --run`),
    waiting up to `wait` minutes for a change nearly ready when landing them together saves a run.

    **No WAIT stops it, and none of its calls is yours.** An open default is answered as its default,
    a blocking call with its raiser's first option (`answer --by autopilot`), each
    E       assert [196] == []
    E
    E         Left contains one more item: 196
    E         Use -v to get more diff
    E       AssertionError: this repo's setup has drifted from defaults/; for each `record` line, bring .sdlc/ in step with defaults/, then run `uv run --quiet --script scripts/sdlc.py record` from this checkout
    E           git.land (new): record
    E       assert not ['git.land (new): record']
    E       AssertionError: sdlc.py calls these in closing.py; they should stay: ['cmd_pr_check']
    E       assert not ['cmd_pr_check']
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    FAILED tests/test_defaults.py::test_this_repos_setup_record_is_current - Asse...
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]
    3 failed, 329 passed in 28.25s

### Call 139

Command:
    sed -n 196p AGENTS.md; python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("tests/test_modules.py",[('''    "cmd_close",
        "_close_commit",
    ''','''    "cmd_close",
        "cmd_pr_check",
        "_close_commit",
    ''')])
    EOF
    sed -n 188,206p AGENTS.md; sed -n 170,186p plugins/factory/README.md; uv run --quiet --script scripts/sdlc.py record; git status --short; git diff .sdlc/setup.json
Exit: 0
Output:
     M tests/test_autopilot.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/527-land-through-a-pull-request/
    ?? skills/close/pull-request.md
    ?? tests/test_pull_request.py
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index d5bad766..f7492db1 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -31,6 +31,7 @@
         "docs.reviewed",
         "git.attribution",
         "git.base",
    +    "git.land",
         "git.nudge_after_changes",
         "git.push",
         "metrics.idle_minutes",

### Call 140

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("AGENTS.md",[('''hasn't merged (`_undroppable()`), which close withdraws first. `closed_changes()`, and so release, never sees a
    dropped change; `dropped_changes()` gives them to `retro`.''','''hasn't merged (`_undroppable()`), which close withdraws first. `closed_changes()`, and so release,
    never sees a dropped change; `dropped_changes()` gives them to `retro`.''')])
    edit("plugins/factory/README.md",[('''- **`/sdlc-factory:land [NNN…]`**, from the main checkout: the ready
    ''','''- **`/sdlc-factory:land [NNN…]`**, from the main checkout, never where the base branch's
      `.sdlc/config.toml` says `[git] land = "pr"`: a train lands on the local base branch, so there
      `land-check`, `land`, `train --begin` and autopilot each refuse, and a built change goes through
      `/sdlc:ship NNN`, then `/sdlc:close NNN`. It lands the ready
    ''')])
    Path(".sdlc/work/527-land-through-a-pull-request/checks.md").write_text('''# Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
    > it. `sdlc.py` reads each section's name and that block, nothing else.

    ## the docs describe landing through a pull request

    Each doc says its own part of it (R31), and nothing but an edit to that doc takes it out.

    ```sh
    set -e
    has() { tr -s '[:space:]' ' ' < "$1" | grep -qF -- "$2" || { echo "$1 lacks: $2"; exit 1; }; }
    has docs/REFERENCE.md '### Landing through a pull request: `[git] land`'
    has docs/REFERENCE.md 'sdlc.py pr-check'
    has docs/REFERENCE.md '**Its limits:**'
    has docs/REFERENCE.md '--unrecorded'
    has docs/CONTRIBUTING.md '`propose(change)`'
    has docs/CONTRIBUTING.md '`proposal(ref)`'
    has AGENTS.md '`_push_change()`, the one forced push'
    has AGENTS.md '`PROPOSALS`'
    has AGENTS.md '**Landing through a pull request'
    has docs/FEATURES.md '**`proposed change`**'
    has docs/FEATURES.md '**`Sdlc-LandedVia`**'
    has skills/close/SKILL.md '`pull-request.md`'
    has skills/drop/SKILL.md '`pull_request`'
    has scripts/closing.py '`_push_change()` is the one forced push'
    ```

    ## a local close's tests are unedited

    R2 asks that these five files pass as they were, which the suite shows; that this change left them
    alone is only its own diff's to say.

    ```sh
    git diff --quiet "$SDLC_BASE" -- tests/test_push.py tests/test_adoption.py tests/test_archive.py tests/test_deploy.py tests/test_cleanup.py
    ```
    ''')
    import os
    n=Path(".sdlc/work/527-land-through-a-pull-request/notes.md"); print(n.exists() and n.read_text())
    EOF
    ls .sdlc/work/527-land-through-a-pull-request/; git merge-base HEAD main
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept --help | head -20
Exit: 0
Output:
    False
    checks.md
    intent.md
    plan.md
    runs
    spec.md
    e273175e5def790364c62bcee6fa8d151706fa0e
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 141

Command:
    uv run --group dev ruff format scripts plugins tests; uv run --group dev ruff check scripts plugins tests; SDLC_CPUS=1 uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 527
Exit: 1
Output:
         |
    2020 | def _push(home: Path, remote: str, ref: str) -> str | None:
    2021 |     """Push one ref; why not, or None. The plugin's only push of the base branch and tags, called by
    2022 |     publish, and by close and release when `git.push` names them. Never --force: a remote that has moved refuses, and that
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^
    2023 |     refusal is the answer. It never asks: no terminal prompt for credentials and stdin closed, so a
    2024 |     remote that wants a password fails at once and is reported, rather than waiting on nobody."""
         |

    E501 Line too long (101 > 100)
       --> tests/test_skills.py:671:101
        |
    670 | CLOSE_QUESTION = (
    671 |     "> `Close NNN-slug: fast-forward <git.base> to it, archive it to <where>, commit the removal of "
        |                                                                                                     ^
    672 |     '.sdlc/work/NNN-slug/ as "Close NNN-slug", then remove its worktree and delete its branch? '
    673 |     "(yes / no)`"
        |

    Found 5 errors.

### Call 142

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    p=Path("scripts/closing.py"); s=p.read_text()
    i=s.index("What lives here is where"); j=s.index("The line between here")
    para=" ".join(s[i:j].split())
    s=s[:i]+textwrap.fill(para,97,break_long_words=False,break_on_hyphens=False)+"\n\n"+s[j:]
    a=s.index('    """Push one ref; why not'); b=s.index('    made = subprocess.run(',a)
    para=" ".join(s[a:b].split())
    s=s[:a]+textwrap.fill(para,97,initial_indent="    ",subsequent_indent="    ",break_long_words=False,break_on_hyphens=False)+"\n"+s[b:]
    p.write_text(s)
    p=Path("tests/test_skills.py"); s=p.read_text()
    s=s.replace('''archive it to <where>, commit the removal of "
        '.sdlc/work''','''archive it to <where>, commit the removal "
        'of .sdlc/work''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format scripts plugins tests; uv run --group dev ruff check scripts plugins tests; sed -n 1,20p scripts/closing.py
Exit: 0
Output:
    What lives here is where a mistake costs a host its work or its history: `cmd_close()` (the
    merge, the `Close` commit, the register's entries filed and retired in it, the measure step's
    trailers, the cleanup, the handoff to the merged script), run as named steps (`_step_merge()` …
    `_step_cleanup()`, each taking the `_Close` that holds what they share, listed by
    `_close_steps()` and run under the lock by `_run_close_steps()`), `_main_lock()` and its family
    (`_lock_path()`, `_lock_depth()`, `_inherit_lock()`, `LOCK_HELD_ENV`, `LOCK_RELEASE_ENV`,
    `_hand_back()`), and `_push()` with `_push_plan()`. Landing through a pull request (527, `[git]
    land = "pr"`) is here too, from `_through_pr()` down: `cmd_close()` hands such a change to
    `_close_pr()`, which proposes it (`_propose()`), waits on it, or finishes it once GitHub merged
    it (`_finish()`, whose steps are `_finish_steps()`). A local close runs none of it, and
    `cmd_pr_check()` says what a repo needs first. This repo lists the file in `[review] sensitive`,
    read from the base branch, so a change touching it is reviewed at full depth with the security
    reviewer, while a change elsewhere in `sdlc.py` can stay light.

    The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives
    here when it is one of close's, the push's or the lock's named entries, or when only code here
    calls it; anything `sdlc.py` (or `retro.py`, `board.py`) also calls stays there. A constant moves
    only when it is named or its whole commented block moves, so a family of pinned copies never
    [This command modified 1 file you've previously read: tests/test_skills.py. Call Read before editing.]

### Call 143

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 527 2>&1 | tail -90
Exit: 0
Output:
        def test_the_source_guards_reach_closing_py() -> None:
            """153 R8: close moved out of `sdlc.py`; the guards above read `closing.py` too, so moving
            the code didn't move it out of their reach. The spec's other two plants sit beside the
            guards they test: a literal `work/` in `test_work_folder.py`'s
            `test_the_work_path_guard_reaches_closing_py`, and a second push in `test_skills.py`'s
            `test_the_push_guard_reaches_closing_py`."""
            closing = CORE[2].read_text(encoding="utf-8")
            assert CORE[2].name == "closing.py"
    >       assert not _main_refs(closing) and not _gh_calls(closing)
    E       assert (not [] and not ['Closes #'])
    E        +  where [] = _main_refs('"""closing — close, the push and the main lock, apart from `sdlc.py` so a review can name them.\n\nWhat lives here is...prerequisites": required, "advice": advice}, 0)\n    return 1 if any(p["state"] == "u
    E        +  and   ['Closes #'] = _gh_calls('"""closing — close, the push and the main lock, apart from `sdlc.py` so a review can name them.\n\nWhat lives here is...prerequisites": required, "advice": advice}, 0)\n    return 1 if any(p["stat

    tests/test_sdlc.py:2030: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_drawer_links_its_github_issue - KeyError...
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
    FAILED tests/test_sdlc.py::test_core_never_calls_gh_itself[closing.py] - Asse...
    FAILED tests/test_sdlc.py::test_the_source_guards_reach_closing_py - assert (...
    4 failed, 7912 passed, 109 skipped, 1 xfailed in 474.62s (0:07:54)

### Call 144

Command:
    grep -n "Closes #" scripts/*.py scripts/trackers/*.py; grep -n "def _gh_calls" -A25 tests/test_sdlc.py; grep -n "^def _pr_text" -A55 scripts/closing.py; git diff scripts/board.html; sed -n 7595,7625p tests/test_board.py; grep -n "links" tests/test_pull_request.py tests/test_board.py | head; grep -n "def test_a_body_over" -A9 tests/test_pull_request.py
Exit: 0
Output:
    tests/test_board.py:648:        return  # no symlinks without privileges on Windows: the rest has been checked
    tests/test_board.py:1426:    links point to the band; the page asks no width to decide it."""
    tests/test_board.py:1450:    links = [
    tests/test_board.py:1454:    assert links == [
    tests/test_board.py:1459:    ], links  # fmt: skip
    tests/test_board.py:2959:    links = {_text(a): a["attrs"] for a in _nodes(tree, "a")}
    tests/test_board.py:2960:    assert links["the spec"]["data-path"] == "spec.md", "a file of the change opens in the drawer"
    tests/test_board.py:2961:    assert links["the site"] == {
    tests/test_board.py:2966:    assert "nothing" not in links and "nothing" in _text(tree), "a file it lacks is text"
    tests/test_board.py:3002:    assert not _nodes(tree, "a"), "every one of those links is refused"
    508:def test_a_body_over_github_s_limit_is_cut(tmp_path) -> None:
    509-    """R9: cut by line under the limit, an open fence closed, naming the folder with the rest."""
    510-    body = "Closes #1\n\n```\n" + "a long line of code\n" * 5000
    511-    cut = sdlc.closing._fitted(body, ".sdlc/work/001-thing")
    512-    assert len(cut) <= sdlc.ISSUE_LIMIT < len(body)
    513-    assert cut.startswith("Closes #1\n") and "`.sdlc/work/001-thing/`" in cut
    514-    assert cut.count("```") == 2
    515-    assert sdlc.closing._fitted("short\n", "x") == "short\n"
    516-
    517-

### Call 145

Command:
    sed -n 978,992p scripts/trackers/github.py; sed -n 1030,1056p scripts/trackers/github.py; python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("scripts/closing.py",[('''    closes = "\\n".join(f"Closes #{n}" for n in dict.fromkeys(issues))
    ''','''    mirror = sdlc.tracker(main, c.cfg)
        closes = mirror.closing(list(dict.fromkeys(issues))) if hasattr(mirror, "closing") else ""
    '''),('''_fitted(f"{closes}\\n\\n{intent}\\n\\n## Review\\n\\n{review}\\n", folder)''','''_fitted(f"{closes}\\n\\n{intent}\\n\\n## Review\\n\\n{review}\\n".lstrip(), folder)''')])
    edit("scripts/trackers/github.py",[('''    def propose(self, change: dict) -> dict:
    ''','''    def closing(self, numbers: list[int]) -> str:
            """The lines that have GitHub close each of these issues as the pull request whose text
            holds them merges."""
            return "\\n".join(f"Closes #{n}" for n in numbers)

        def propose(self, change: dict) -> dict:
    ''')])
    edit("docs/CONTRIBUTING.md",[('''- `owns(change)`: why the issue''','''- `closing(numbers)`: the lines that close those issues as the pull request holding them merges,
      since the keyword is the host's: core puts them at the top of its text. Reads no network;
    - `owns(change)`: why the issue''')])
    edit("scripts/board.html",[('''    links: [
          c.issue ? h("a", { class: "d-issue", href: c.issue, target: "_blank", rel: "noopener noreferrer" },
            icon("github", "GitHub"), `GitHub issue #${parseInt(c.id, 10)}`) : null,
          // The pull request it waits on (527), only as a link GitHub gave: never another scheme.
          c.proposal && /^https:\\/\\//.test(c.proposal.url || "") ? h("a", { class: "d-issue", href: c.proposal.url,
            target: "_blank", rel: "noopener noreferrer" }, icon("github", "GitHub"), "Pull request") : null,
        ].filter(Boolean),
    ''','''    link: c.issue ? h("a", { class: "d-issue", href: c.issue, target: "_blank", rel: "noopener noreferrer" },
          icon("github", "GitHub"), `GitHub issue #${parseInt(c.id, 10)}`) : null,
        // The pull request it waits on (527), only as a link GitHub gave: never another scheme.
        pull: c.proposal && /^https:\\/\\//.test(c.proposal.url || "") ? h("a", { class: "d-issue", href: c.proposal.url,
          target: "_blank", rel: "noopener noreferrer" }, icon("github", "GitHub"), "Pull request") : null,
    '''),('''$("d-links").replaceChildren(...head.links);''','''$("d-links").replaceChildren(...[head.link, head.pull].filter(Boolean));''')])
    edit("tests/test_pull_request.py",[("def test_a_body_over_github_s_limit_is_cut(tmp_path) -> None:","def test_a_body_over_github_s_limit_is_cut() -> None:")])
    s=Path("tests/test_board.py").read_text()
    a='''        assert _text(link) == f"GitHub issue #{n}" and _labels(link) == ["GitHub"]
    '''
    assert s.count(a)==1
    s=s.replace(a,a+'''

    @needs_node
    def test_the_drawer_links_a_waiting_change_s_pull_request() -> None:
        """527 R26: a change waiting on its pull request links it, beside its issue and in the same
        way; one with none, or with an address that isn't https, has no link, and the card says what
        it waits on."""
        said = {"said": "waiting on review", "url": "https://github.com/octo/drafts/pull/15"}
        cards = [{**CARD, "proposal": said}, {**CARD, "proposal": None},
                 {**CARD, "proposal": {**said, "url": "javascript:alert(1)"}}]  # fmt: skip
        got = [g["pull"] for g in _run_cards("input.map(drawerHead)", cards)]
        assert got[1:] == [None, None]
        assert got[0]["tag"] == "a" and got[0]["attrs"] == {
            "class": "d-issue", "href": said["url"], "target": "_blank", "rel": "noopener noreferrer",
        }  # fmt: skip
        assert _text(got[0]) == "Pull request"
        shown = [_text(node) for node in _run_cards("input.map(card)", cards)]
        assert ["waiting on review" in text for text in shown] == [True, False, True]
    ''')
    Path("tests/test_board.py").write_text(s)
    EOF
    uv run --group dev ruff format scripts tests; uv run --group dev ruff check scripts tests
    uv run --group dev pytest -q tests/test_board.py tests/test_suite_shape.py tests/test_pull_request.py tests/test_sdlc.py -k "drawer or fixture or gh_itself or guards or pull_request" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-300
Exit: 0
Output:
            lines = [own] if own else []
            self.closes_errors = []
            texts = change.get("texts") or {}
            dropped = change.get("stage") == "dropped"
            for n in change.get("closes") or []:
                if dropped:
                    err = self.unmark(
                        n, texts.get("dropped", ""), f"<!-- sdlc:drop:{change['name']} -->"
                    )
                elif land:
                    lines.append(f"Closes #{n}")
                    continue
                else:
                    seen = self._view(str(n), "number,state")
                    if seen is None:
                        err = f"gh issue view failed on #{n}"
                    elif seen.get("state") == "CLOSED":
    194 files left unchanged
    All checks passed!
    145 passed, 1 skipped, 1047 deselected, 1 xfailed in 147.94s (0:02:27)

### Call 146

Command:
    sed -n 2058,2098p scripts/closing.py; echo ...; sed -n 2205,2290p scripts/closing.py; echo ...; sed -n 2376,2425p scripts/closing.py; echo; sed -n 2486,2520p scripts/closing.py
Exit: 0
Output:
        """Whether the change's branch holds another change than the one proposed: it was shipped
        again since, or was never proposed."""
        entry = c.entry or {}
        if not entry.get("commit"):
            return True
        tip = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}") or ""
        if tip == entry["commit"]:
            return False
        if not _held_here(c.main, entry["commit"], entry["base"]):
            return True
        since = sdlc._git(c.main, "merge-base", tip, c.tip) if _held_here(c.main, c.tip) else None
        since = since or sdlc._git(c.main, "merge-base", tip, c.trunk) or ""
        return not _same_change(c.main, (entry["base"], entry["commit"]), (since, tip))


    # ------------------------------------------------ the pull request's text


    def _pr_text(c: _Close) -> tuple[str, str]:
        """The pull request's (title, body), from the change's own commit: the issues it closes first,

### Call 147

Command:
    sed -n 2610,2760p scripts/closing.py; echo ....; sed -n 2800,2945p scripts/closing.py
Exit: 0
Output:
        return None


    def _step_record_landing(c: _Close) -> str | None:
        # In the lock's one hold, the deploy first: a rerun that finds `landed` never writes it again,
        # and one that finds only the deploy's entry leaves that as it is (448 R8).
        if c.entry.get("landed"):
            return None
        if c.deploy and c.branch not in sdlc.deploy_record(c.main):
            _note_deploying(c)
        return _save(c, landed=c.answer["sha"], seen=_seen(c.answer))


    def _close_dropped(c: _Close) -> int:
        """Close a dropped change that has a pull request: withdraw it, with the drop's reason, then
        record the drop as `_close_here()` does. A merged one landed, so it is no drop."""
        c.unavailable or _read_proposal(c)  # an unreadable one is said below, with the rest
        entry = c.entry or {}
        said = (c.answer or {}).get("state") or ("unknown" if entry.get("number") else None)
        if c.unavailable or said == "unknown":

### Call 148

Command:
    grep -n "^def test\|^    \"\"\"R\|\"\"\"R[0-9]" tests/test_pull_request.py; git diff scripts/run_records.py scripts/retro.py scripts/sdlc.py | grep "^[+-]" | cut -c1-140; sed -n 243,330p scripts/trackers/github.py
Exit: 0
Output:
    113:    """R2: with the key unset or `local`, close fetches nothing, reads no pull request and writes
    126:def test_an_unknown_land_is_refused_by_name(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    127:    """R1: close never guesses at another value."""
    134:def test_the_change_that_turns_it_on_lands_here(
    137:    """R3: `land` is the base branch's from before the merge, whatever the change or the main
    151:def test_a_local_close_that_stopped_past_its_merge_stays_local(
    154:    """R3: a rerun reads the base as it was before the merge, not the config the merge brought."""
    171:def test_a_proposed_change_finishes_after_the_key_goes_back(
    174:    """R3: its record decides, not the key."""
    219:    """R5: no call this plugin makes merges a pull request or reviews one."""
    224:def test_propose_opens_a_pull_request_with_auto_merge_by_rebase(tmp_path, fake) -> None:
    225:    """R4, R5: one PR from the branch into the base, auto-merge on with REBASE."""
    236:def test_a_second_propose_updates_the_one_open(tmp_path, fake) -> None:
    237:    """R4: the same branch never gets a second PR, and a None title leaves its text alone."""
    247:def test_a_fork_s_pull_request_is_never_ours(tmp_path, fake) -> None:
    248:    """R4: a PR from a fork's branch of the same name isn't updated."""
    256:def test_propose_withdraws(tmp_path, fake) -> None:
    257:    """R4: `withdraw` closes the open PR with the reason, opens none, and is safe to repeat."""
    ...
    </persisted-output>

### Call 149

Command:
    F=<home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-527-land-through-a-pull-request/bac9e863-4928-4763-83b8-0ff2107c6d07/tool-results/bkqy165oc.txt; grep "def test" $F | sed 's/(.*//' | sed -n 20,130p; git diff scripts/run_records.py scripts/retro.py scripts/sdlc.py | grep "^+" | cut -c1-130 | head -330
Exit: 0
Output:
    +                    "close_date": close_date,
    +                    "close_at": close_at,
    +                    "measured_at": measured_at,
    +                }
    +    arg(
    +        "--unrecorded",
    +        action="store_true",
    +        help="finish a change its pull request merged in another shape, which nothing counts",
    +    ),
    +    return closing.cmd_close(root, args.id, args.check, args.unrecorded)
    +    runs on a put-back one, the wait for it in place of both (`patching_step()`, 519). One waiting
    +    on a pull request says so instead, with its link (`proposal_said()`, 527)."""
    +    if waits := rec.get("proposal"):
    +        return (
    +            f"    {rec['id']}  {rec['slug']:<28} → {waits['said']}  {waits['url'] or ''}".rstrip()
    +        )
    +    proposed = proposals(home)
    +        # One waiting on its pull request (527), from close's record: nothing asks GitHub here.
    +        entry = proposed.get(rec["branch"]) if rec["kind"] == "shipped" else None
    +        rec["proposal"] = proposal_said(rec["branch"], entry, rec.get("behind"))

### Call 150

Command:
    sed -n 262,345p scripts/trackers/github.py
Exit: 0
Output:
            up as the edit that needed it."""
            for name in sorted(names):
                group = name.split(":", 1)[0]
                args = ["label", "create", name, "--color", COLOURS.get(group, "EDEDED")]
                what = DESCRIPTION if name == ARCHIVE_LABEL else f"sdlc {group}"
                args += ["--description", what]
                self._gh(*args)

        def _view(
            self, ref: str, fields: str = "number,url,state,title,body,comments,labels"
        ) -> dict | None:
            seen = self._gh("issue", "view", ref, "--json", fields)
            try:
                return json.loads(seen.stdout) if seen.returncode == 0 else None
            except json.JSONDecodeError:
                return None

        @staticmethod
        def _labelled(issue: dict, name: str = ARCHIVE_LABEL) -> bool:
            return name in {lb.get("name") for lb in issue.get("labels") or []}

### Call 151

Command:
    S=$(mktemp -d /tmp/pr527-proof.XXXX); echo $S; rsync -a --exclude .git --exclude .venv --exclude .claude/worktrees --exclude __pycache__ ./ $S/repo/
    cat > $S/prove.py <<'EOF'
    """Break one line at a time in a scratch copy, and see the named test go red, then green again."""
    import re, subprocess, sys
    from pathlib import Path
    root, py = Path(sys.argv[1]), sys.argv[2]
    only = set(sys.argv[3:])
    C, S, G, R, T = "scripts/closing.py", "scripts/sdlc.py", "scripts/trackers/github.py", "scripts/run_records.py", "scripts/retro.py"
    F = "plugins/factory/scripts/"
    P = "tests/test_pull_request.py"
    B = [
     ("R1", S, 'if (k, v) != ("land", LAND_MODES[0])}', 'if k}', P, "a_local_land_leaves_config"),
     ("R1b", C, "if land not in sdlc.LAND_MODES:", "if False:", P, "an_unknown_land_is_refused"),
     ("R1c", S, "if value not in LAND_MODES:", "if False:", P, "another_land_is_a_warning"),
     ("R2", C, '    if land == "local":\n        return False\n', '', P, "a_local_close_stays_local"),
     ("R3", C, "at = sdlc._config_at(main, sdlc.BASE_REF + branch if landed else trunk)", "at = sdlc._config_at(main, branch)", P, "the_change_that_turns_it_on"),
     ("R3b", C, "    if c.entry is not None:\n        return True\n    if c.tidy", "    if c.tidy", P, "finishes_after_the_key_goes_back"),
     ("R4", G, 'pr = next((p for p in found if not p.get("isCrossRepository")), None)', "pr = None", P, "a_second_propose_updates"),
     ("R4b", G, 'if change.get("withdraw"):', "if False:", P, "propose_withdraws"),
     ("R5", "scripts/trackers/github.py", 'made = self._gh("api", "graphql", "-f", f"id={pr[\'id\']}", "-f", f"query={AUTO_MERGE}")', 'made = self._gh("pr", "merge", "--auto", "--rebase", pr["url"])', P, "never_names_a_merge or with_auto_merge_by_rebase"),
     ("R6", C, 'if not (hasattr(found, "propose") and hasattr(found, "proposal")):', "if False:", P, "a_tracker_with_no_pull_requests"),
     ("R7", C, 'steps.append((["update-index", "--force-remove", "-z", "--stdin"], listed.stdout))', "pass", P, "the_first_run_proposes"),
     ("R8", C, 'f"{LANDED_VIA}: way=pr commits={count}"]', 'f"{LANDED_VIA}: way=pr commits=9"]', P, "its_close_commit_says"),
     ("R9", C, '"title": title if fresh else None, "body": body if fresh else None,', '"title": title, "body": body + "more",', P, "says_what_check_showed"),
     ("R9b", C, "if len(body) <= sdlc.ISSUE_LIMIT:", "if True:", P, "a_body_over_github"),
     ("R10 numbers", C, 'if sdlc.ids_mode(c.main, c.cfg) != "github":', "if False:", P, "numbers_from_elsewhere"),
     ("R10 owns", C, 'if c.entry is None and hasattr(mirror, "owns"):', "if False:", P, "numbers_from_elsewhere"),
     ("R10 remote", C, 'if sdlc._git(c.main, "remote", "get-url", c.remote) is None:', "if False:", P, "no_remote_is_refused"),
     ("R10 rebase", C, 'elif not allows["rebase"]:', "elif False:", P, "a_repo_without_rebase_merge"),
     ("R10 ahead", C, "found = _local_ahead(c) + _foreign_commits(c)", "found = _foreign_commits(c)", P, "commits_only_the_local_base"),
     ("R10 deploy", C, "    found += _open_deploys(c)\n    if others", "    if others", P, "another_change_s_open_deploy"),
     ("R10 local", C, "    if not _checkout_refusals(c):\n        c.report", "    if True:\n        c.report", P, "the_refusals_a_local_close_has"),
     ("R11", C, "renamed[i] = sdlc.next_entry_ids(main, day, taken + 1)[-1]", "pass", P, "a_held_id_the_base_gives_away"),
     ("R11b", C, "olds.sub(lambda m: renamed[m.group()], chunk)", "chunk", P, "a_held_id_the_base_gives_away"),
     ("R12", C, "if branch == trunk or not sdlc.DIR_RE.match(branch):", "if False:", P, "the_forced_push_reaches"),
     ("R12b", C, "f\"--force-with-lease={ref}:{expected or ''}\"", '"--force"', "tests/test_skills.py", "only_the_named_steps_push"),
     ("R13", C, "    if refusals := _proposal_refusals(c):\n        return _refuse(c, *refusals)\n", "    _proposal_refusals(c)\n", P, "a_commit_close_didn_t_push"),
     ("R13b", C, "f\"--force-with-lease={ref}:{expected or ''}\"", '"--force"', P, "a_commit_that_arrives_before"),
     ("R14", C, "    if all(entry.get(k) == v for k, v in made.items())", "    if False and all(entry.get(k) == v for k, v in made.items())", P, "a_rerun_resumes_from_any_stop"),
     ("R14b", C, 'ref = entry.get("number") or (c.branch if entry.get("pushed") else None)', 'ref = entry.get("number")', P, "went_unrecorded"),
     ("R15", C, 'if not answer["auto_merge"]:', "if False:", P, "auto_merge_left_off"),
     ("R15b", C, "    _say_next(c)\n    return _emit(c.report, 0)\n\n\ndef _say_closed", "    _say_next(c)\n    return _emit(c.report, 1)\n\n\ndef _say_closed", P, "an_open_pull_request_waits"),
     ("R16", R, 'return "stale" if moved else "proposed"', 'return "proposed"', P, "a_second_change_is_refreshed"),
     ("R16b", C, 'dated = {"GIT_AUTHOR_DATE": proposed}', "dated = {}", P, "a_refresh_keeps_the_author_date"),
     ("R17", C, '        sdlc._git_err(c.tree, "rebase", "--abort")\n', "", P, "a_rebase_that_conflicts"),
     ("R18", C, "    if why := _merged_shape(c):\n", "    if why := None:\n", P, "a_merge_that_isn_t_what_was_proposed"),
     ("R18b", C, "    if base == onto:\n        return", "    if True:\n        return", P, "two_commits_and_a_moved_base"),
     ("R19", C, '    if err := sdlc._git_err(c.tree, "reset", "-q", "--keep", commit):', '    if err := None:', P, "a_merged_change_is_finished"),
     ("R19b", C, "    return _save(c, landed=c.answer[\"sha\"], seen=_seen(c.answer))", "    return None", P, "a_finish_stopped_at_any_step"),
     ("R20", C, '    if subject != f"Close {c.branch}":\n        return', '    if False:\n        return', P, "a_wrong_merge_is_refused"),
     ("R20b", C, "    if _merged_shape(c) is None:\n", "    if False:\n", P, "unrecorded_is_refused"),
     ("R21", S, "    if entry is None:\n        return f\"{name} is shipped", "    if True:\n        return f\"{name} is shipped", P, "a_proposed_change_can_be_dropped"),
     ("R21b", S, '    if state == "merged":\n        return f"{name} landed', '    if False:\n        return f"{name} landed', P, "a_merged_or_unproposed"),
     ("R21c", C, "return _wait(c) if c.state == \"proposed\" else _say_closed(c)", "return _wait(c)", P, "a_closed_pull_request_names"),
     ("R22", C, "        c.tip, why = _remote_tip(c, c.trunk)\n", "        c.tip, why = _remote_tip(c, c.trunk)\n        _ask_remote(c.main, 'fetch', '-q', c.remote)\n", P, "check_writes_nothing"),
     ("R22b", C, '        and entry.get("approved") == _commands(c.shown)\n', "", P, "a_changed_deploy_is_asked_again"),
     ("R23", T, 'at = c.get("measured_at") or c.get("close_at")', 'at = c.get("close_at")', P, "is_dated_by_its_landing"),
     ("R24", S, "    if past and (sha :=", "    if False and (sha :=", P, "a_change_s_paths_leave_out"),
     ("R25", T, "    if not waits:\n        return None\n    hours = round", "    if not waits:\n        waits = [timedelta()]\n    hours = round", P, "a_window_with_no_pull_request"),
     ("R25b", T, 'datetime.fromisoformat(c["close_at"]) - datetime.fromisoformat(c["measured_at"])', 'datetime.fromisoformat(c["close_at"]) - datetime.fromisoformat(c["close_at"])', P, "counts_the_review_wait"),
     ("R26", S, 'proposal_said(rec["branch"], entry, rec.get("behind"))', "None", P, "status_and_the_board_say"),
     ("R27", R, 'if answer in ("merged", "closed"):', 'if answer == "merged":', P, "the_proposal_s_state"),
     ("R28", F+"landing.py", 'git.get("land") != "pr":', 'True:', "tests/test_land.py", "never_lands_in_pr_mode"),
     ("R28b", F+"landing.py", '("git", "land"),', "", "tests/test_land.py", "turns_pr_mode_on"),
     ("R28c", F+"train.py", "if why := factory.landing.pr_mode_refusal(main, idents):", "if why := None:", "tests/test_train.py", "begins_in_pr_mode"),
     ("R28d", F+"autopilot.py", "    if why := factory.landing.pr_mode_refusal(main, []):\n        return", "    if why := None:\n        return", "tests/test_autopilot.py", "never_runs_in_pr_mode and preview"),
     ("R28e", F+"autopilot.py", "    if why := factory.landing.pr_mode_refusal(main, []):\n        refusals", "    if why := None:\n        refusals", "tests/test_autopilot.py", "never_runs_in_pr_mode and begin"),
     ("R29", C, 'said = {True: "met", False: "unmet", None: "unknown"}[state]', 'said = {True: "met", False: "met", None: "unknown"}[state]', P, "names_each_prerequisite_unmet"),
     ("R30", "skills/close/SKILL.md", "Only\nwhen its `asks` is `false` is there nothing to ask", "There is nothing to ask", "tests/test_skills.py", "a_pull_request_s_question"),
    ]
    def run(test, k):
        out = subprocess.run([py, "-m", "pytest", "-q", "-p", "no:cacheprovider", test, "-k", k], cwd=root, capture_output=True, text=True)
        text = out.stdout + out.stderr
        err = [l for l in text.splitlines() if l.startswith("E  ")]
        last = [l for l in text.splitlines() if re.search(r"\d+ (passed|failed)|no tests|error", l)][-1:]
        return out.returncode, last, err[:1]
    for req, rel, old, new, test, k in B:
        if only and req not in only: continue
        path = root / rel
        was = path.read_text(encoding="utf-8")
        if was.count(old) != 1:
            print(req, "NOT FOUND", was.count(old), flush=True); continue
        path.write_text(was.replace(old, new), encoding="utf-8")
        red = run(test, k)
        path.write_text(was, encoding="utf-8")
        print(req, "| red" if red[0] == 1 else "| SURVIVED", red[1], red[2][:1] and red[2][0][:170], flush=True)
    EOF
    echo $S > /tmp/pr527-dir; $PWD/.venv/bin/python $S/prove.py $S/repo $PWD/.venv/bin/python 2>&1 | tee $S/out.txt
Exit: 75
Output:
    527-land-through-a-pull-request: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 152

Command:
    cat /tmp/pr527-dir 2>/dev/null; ls -d /tmp/pr527-proof.* 2>/dev/null; type uv pytest python3 | head; env | grep -i sdlc
Exit: 0
Output:
    (eval):1: no matches found: /tmp/pr527-proof.*
    uv is <home>/.local/bin/uv
    pytest is /opt/homebrew/anaconda3/bin/pytest
    python3 is /opt/homebrew/anaconda3/bin/python3
    CLAUDE_CODE_AGENT=sdlc-factory:builder
    CLAUDE_CODE_CHILD_NOTES_DIR=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-527-land-through-a-pull-request/bac9e863-4928-4763-83b8-0ff2107c6d07/started
    PWD=<path-to-clone>/.claude/worktrees/527-land-through-a-pull-request
    SDLC_CPUS=1
    SDLC_MACHINE_HELD=1
    SDLC_FACTORY_AGENT_SESSION=1
    OLDPWD=<path-to-clone>/.claude/worktrees/527-land-through-a-pull-request

### Call 153

Command:
    S=$(mktemp -d /tmp/pr527-proof.XXXX); echo $S > /tmp/pr527-dir; rsync -a --exclude .git --exclude .venv --exclude .claude/worktrees --exclude __pycache__ ./ $S/repo/; ls $S/repo | head -30
    cat > $S/prove.py <<'EOF'
    """Break one line at a time in a scratch copy, and see the named test go red."""
    import re, subprocess, sys
    from pathlib import Path
    root, py = Path(sys.argv[1]), sys.argv[2]
    only = set(sys.argv[3:])
    C, S, G, R, T = "scripts/closing.py", "scripts/sdlc.py", "scripts/trackers/github.py", "scripts/run_records.py", "scripts/retro.py"
    F = "plugins/factory/scripts/"
    P = "tests/test_pull_request.py"
    B = [
     ("R1", S, 'if (k, v) != ("land", LAND_MODES[0])}', 'if k}', P, "a_local_land_leaves_config"),
     ("R1b", C, "if land not in sdlc.LAND_MODES:", "if False:", P, "an_unknown_land_is_refused"),
     ("R1c", S, "if value not in LAND_MODES:", "if False:", P, "another_land_is_a_warning"),
     ("R2", C, '    if land == "local":\n        return False\n', '', P, "a_local_close_stays_local"),
     ("R3", C, "at = sdlc._config_at(main, sdlc.BASE_REF + branch if landed else trunk)", "at = sdlc._config_at(main, branch)", P, "the_change_that_turns_it_on"),
     ("R3b", C, "    if c.entry is not None:\n        return True\n    if c.tidy", "    if c.tidy", P, "finishes_after_the_key_goes_back"),
     ("R4", G, 'pr = next((p for p in found if not p.get("isCrossRepository")), None)', "pr = None", P, "a_second_propose_updates"),
     ("R4b", G, 'if change.get("withdraw"):', "if False:", P, "propose_withdraws"),
     ("R5", G, 'made = self._gh("api", "graphql", "-f", f"id={pr[\'id\']}", "-f", f"query={AUTO_MERGE}")', 'made = self._gh("pr", "merge", "--auto", "--rebase", pr["url"])', P, "never_names_a_merge or with_auto_merge_by_rebase"),
     ("R6", C, 'if not (hasattr(found, "propose") and hasattr(found, "proposal")):', "if False:", P, "a_tracker_with_no_pull_requests"),
     ("R7", C, 'steps.append((["update-index", "--force-remove", "-z", "--stdin"], listed.stdout))', "pass", P, "the_first_run_proposes"),
     ("R8", C, 'f"{LANDED_VIA}: way=pr commits={count}"]', 'f"{LANDED_VIA}: way=pr commits=9"]', P, "its_close_commit_says"),
     ("R9", C, '"title": title if fresh else None, "body": body if fresh else None,', '"title": title, "body": body + "more",', P, "says_what_check_showed"),
     ("R9b", C, "if len(body) <= sdlc.ISSUE_LIMIT:", "if True:", P, "a_body_over_github"),
     ("R10 numbers", C, 'if sdlc.ids_mode(c.main, c.cfg) != "github":', "if False:", P, "numbers_from_elsewhere"),
     ("R10 owns", C, 'if c.entry is None and hasattr(mirror, "owns"):', "if False:", P, "numbers_from_elsewhere"),
     ("R10 remote", C, 'if sdlc._git(c.main, "remote", "get-url", c.remote) is None:', "if False:", P, "no_remote_is_refused"),
     ("R10 rebase", C, 'elif not allows["rebase"]:', "elif False:", P, "a_repo_without_rebase_merge"),
     ("R10 ahead", C, "found = _local_ahead(c) + _foreign_commits(c)", "found = _foreign_commits(c)", P, "commits_only_the_local_base"),
     ("R10 deploy", C, "    found += _open_deploys(c)\n    if others", "    if others", P, "another_change_s_open_deploy"),
     ("R10 local", C, "    if not _checkout_refusals(c):\n        c.report", "    if True:\n        c.report", P, "the_refusals_a_local_close_has"),
     ("R11", C, "renamed[i] = sdlc.next_entry_ids(main, day, taken + 1)[-1]", "pass", P, "a_held_id_the_base_gives_away"),
     ("R11b", C, "olds.sub(lambda m: renamed[m.group()], chunk)", "chunk", P, "a_held_id_the_base_gives_away"),
     ("R12", C, "if branch == trunk or not sdlc.DIR_RE.match(branch):", "if False:", P, "the_forced_push_reaches"),
     ("R12b", C, "f\"--force-with-lease={ref}:{expected or ''}\"", '"--force"', "tests/test_skills.py", "only_the_named_steps_push"),
     ("R13", C, "    if refusals := _proposal_refusals(c):\n        return _refuse(c, *refusals)\n", "    _proposal_refusals(c)\n", P, "a_commit_close_didn_t_push"),
     ("R13b", C, "f\"--force-with-lease={ref}:{expected or ''}\"", '"--force"', P, "a_commit_that_arrives_before"),
     ("R14", C, "    if all(entry.get(k) == v for k, v in made.items())", "    if False and all(entry.get(k) == v for k, v in made.items())", P, "a_rerun_resumes_from_any_stop"),
     ("R14b", C, 'ref = entry.get("number") or (c.branch if entry.get("pushed") else None)', 'ref = entry.get("number")', P, "went_unrecorded"),
     ("R15", C, 'if not answer["auto_merge"]:', "if False:", P, "auto_merge_left_off"),
     ("R15b", C, "    _say_next(c)\n    return _emit(c.report, 0)\n\n\ndef _say_closed", "    _say_next(c)\n    return _emit(c.report, 1)\n\n\ndef _say_closed", P, "an_open_pull_request_waits"),
     ("R16", R, 'return "stale" if moved else "proposed"', 'return "proposed"', P, "a_second_change_is_refreshed"),
     ("R16b", C, 'dated = {"GIT_AUTHOR_DATE": proposed}', "dated = {}", P, "a_refresh_keeps_the_author_date"),
     ("R17", C, '        sdlc._git_err(c.tree, "rebase", "--abort")\n', "", P, "a_rebase_that_conflicts"),
     ("R18", C, "    if why := _merged_shape(c):\n", "    if why := None:\n", P, "a_merge_that_isn_t_what_was_proposed"),
     ("R18b", C, "    if base == onto:\n        return", "    if True:\n        return", P, "two_commits_and_a_moved_base"),
     ("R19", C, '    if err := sdlc._git_err(c.tree, "reset", "-q", "--keep", commit):', '    if err := None:', P, "a_merged_change_is_finished"),
     ("R19b", C, "    return _save(c, landed=c.answer[\"sha\"], seen=_seen(c.answer))", "    return None", P, "a_finish_stopped_at_any_step"),
     ("R20", C, '    if subject != f"Close {c.branch}":\n        return', '    if False:\n        return', P, "a_wrong_merge_is_refused"),
     ("R20b", C, "    if _merged_shape(c) is None:\n", "    if False:\n", P, "unrecorded_is_refused"),
     ("R21", S, "    if entry is None:\n        return f\"{name} is shipped", "    if True:\n        return f\"{name} is shipped", P, "a_proposed_change_can_be_dropped"),
     ("R21b", S, '    if state == "merged":\n        return f"{name} landed', '    if False:\n        return f"{name} landed', P, "a_merged_or_unproposed"),
     ("R21c", C, "return _wait(c) if c.state == \"proposed\" else _say_closed(c)", "return _wait(c)", P, "a_closed_pull_request_names"),
     ("R22", C, "        c.tip, why = _remote_tip(c, c.trunk)\n", "        c.tip, why = _remote_tip(c, c.trunk)\n        _ask_remote(c.main, 'fetch', '-q', c.remote)\n", P, "check_writes_nothing"),
     ("R22b", C, '        and entry.get("approved") == _commands(c.shown)\n', "", P, "a_changed_deploy_is_asked_again"),
     ("R23", T, 'at = c.get("measured_at") or c.get("close_at")', 'at = c.get("close_at")', P, "is_dated_by_its_landing"),
     ("R24", S, "    if past and (sha :=", "    if False and (sha :=", P, "a_change_s_paths_leave_out"),
     ("R25", T, "    if not waits:\n        return None\n    hours = round", "    if not waits:\n        waits = [timedelta()]\n    hours = round", P, "a_window_with_no_pull_request"),
     ("R25b", T, 'datetime.fromisoformat(c["close_at"]) - datetime.fromisoformat(c["measured_at"])', 'datetime.fromisoformat(c["close_at"]) - datetime.fromisoformat(c["close_at"])', P, "counts_the_review_wait"),
     ("R26", S, 'proposal_said(rec["branch"], entry, rec.get("behind"))', "None", P, "status_and_the_board_say"),
     ("R27", R, 'if answer in ("merged", "closed"):', 'if answer == "merged":', P, "the_proposal_s_state"),
     ("R28", F+"landing.py", 'git.get("land") != "pr":', 'True:', "tests/test_land.py", "never_lands_in_pr_mode"),
     ("R28b", F+"landing.py", '("git", "land"),', "", "tests/test_land.py", "turns_pr_mode_on"),
     ("R28c", F+"train.py", "if why := factory.landing.pr_mode_refusal(main, idents):", "if why := None:", "tests/test_train.py", "begins_in_pr_mode"),
     ("R28d", F+"autopilot.py", "    if why := factory.landing.pr_mode_refusal(main, []):\n        return", "    if why := None:\n        return", "tests/test_autopilot.py", "never_runs_in_pr_mode and preview"),
     ("R28e", F+"autopilot.py", "    if why := factory.landing.pr_mode_refusal(main, []):\n        refusals", "    if why := None:\n        refusals", "tests/test_autopilot.py", "never_runs_in_pr_mode and begin"),
     ("R29", C, 'said = {True: "met", False: "unmet", None: "unknown"}[state]', 'said = {True: "met", False: "met", None: "unknown"}[state]', P, "names_each_prerequisite_unmet"),
     ("R30", "skills/close/SKILL.md", "Only\nwhen its `asks` is `false` is there nothing to ask", "There is nothing to ask", "tests/test_skills.py", "a_pull_request_s_question"),
    ]
    def run(test, k):
        out = subprocess.run([py, "-m", "pytest", "-q", "-p", "no:cacheprovider", test, "-k", k], cwd=root, capture_output=True, text=True)
        text = out.stdout + out.stderr
        err = [l for l in text.splitlines() if l.startswith("E  ")]
        last = [l for l in text.splitlines() if re.search(r"\d+ (passed|failed)|no tests|error", l)][-1:]
        return out.returncode, last, err[:1]
    for req, rel, old, new, test, k in B:
        if only and req not in only: continue
        path = root / rel
        was = path.read_text(encoding="utf-8")
        if was.count(old) != 1:
            print(req, "NOT FOUND", was.count(old), flush=True); continue
        path.write_text(was.replace(old, new), encoding="utf-8")
        red = run(test, k)
        path.write_text(was, encoding="utf-8")
        print(req, "| red" if red[0] == 1 else "| SURVIVED", red[1], red[2][:1] and red[2][0][:170], flush=True)
    EOF
    ls $S
Exit: 0
Output:
    agents
    AGENTS.md
    check.sh
    defaults
    docs
    evals
    guide
    hooks
    LICENSE
    NOTICE
    plugins
    pyproject.toml
    README.md
    scripts
    skills
    templates
    tests
    uv.lock
    prove.py
    repo

### Call 154

Command:
    S=$(cat /tmp/pr527-dir); .venv/bin/python $S/prove.py $S/repo $PWD/.venv/bin/python > $S/out.txt 2>&1; cat $S/out.txt
Exit: 0
Output:
    R20 | red ['1 failed, 1 passed, 119 deselected in 3.88s'] E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>.... `sdlc.py close 001 --un
    R20b | red ['1 failed, 120 deselected in 2.28s'] E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...efused_whe0/repo', 'archi
    R21 | red ['2 failed, 119 deselected in 2.87s'] E       AssertionError: {'change': '001-thing', 'reached': 'shipped', 'paths': ['.sdlc/work/001-thing/intent.md'], 'refusals': ['001-thing is shipped: close it with /sdlc
    R21b | red ['1 failed, 120 deselected in 1.62s'] E       assert (0 == 1)
    R21c | red ['1 failed, 120 deselected in 1.68s'] E           assert ('/sdlc:drop 001' in "GitHub merges it once the repo's rules pass; then /sdlc:close 001")
    R22 | red ['1 failed, 120 deselected in 1.06s'] E       AssertionError: assert (('refs/heads...'OPEN', ...}]) == (('refs/heads...'OPEN', ...}])
    R22b | red ['1 failed, 120 deselected in 2.20s'] E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...est-4425/test_a_changed_d
    R23 | red ['1 failed, 120 deselected in 2.36s'] E       assert 2 == 1
    R24 | red ['1 failed, 120 deselected in 2.47s'] E       AssertionError: assert 'init' == 'Theirs'
    R25 | red ['1 failed, 120 deselected in 2.97s'] E       AssertionError: assert (1 == 1 and 'pull_requests' not in {'since': None, 'today': '2026-12-22', 'changes': [{'id': '001', 'slug': 'thing', 'name': '001-thing', '
    R25b | red ['1 failed, 120 deselected in 3.47s'] E       AssertionError: assert {'landed': 1,... 'unmeasured'} == {'landed': 1,... 'unmeasured'}
    R26 | red ['1 failed, 120 deselected in 1.81s'] E           AssertionError:
    R27 | red ['2 failed, 8 passed, 111 deselected in 0.29s'] E       AssertionError: assert 'proposed' == 'closed'
    R28 | red ['3 failed, 320 deselected in 2.78s'] E       AssertionError: {'batch': [{'change': '001-one', 'worktree': '<tmp>/pytest-of-jafae...orktrees/001-one', 'decis
    R28b | red ['1 failed, 322 deselected in 0.80s'] E       KeyError: 'commands'
    R28c | red ['1 failed, 330 deselected in 0.93s'] E       AssertionError: {'state': 'begun', 'order': ['001-aa'], 'by': 'auto', 'base': 'main', ...}
    R28d | red ['1 failed, 183 deselected in 0.57s'] E       AssertionError: {'goal': {'source': 'register', 'arg': 'theme:drafts', 'title': 'the drafts theme', 'serves': [], ...}, 'alternatives'...rafts'], 'usd': 20.0, 'ho
    R28e | red ['1 failed, 183 deselected in 0.29s'] E       AssertionError: {'refusals': ['the bounds need a goal (--goal), the one --preview named'], 'warnings': []}
    R29 | red ['10 failed, 111 deselected in 4.01s'] E       AssertionError: {'land': 'local', 'prerequisites': [{'name': 'tracker', 'state': 'met', 'do': 'set [archive] target = "github": \'none...o': "GitHub couldn't be r
    R30 | SURVIVED ['1 error in 0.16s'] E   subprocess.CalledProcessError: Command '['git', '-C', '/private/tmp/pr527-proof.KL9i/repo', 'ls-files', '--cached', '--others', '--exclude-standard', '*.md']' returne

### Call 155

Command:
    sed -n 752,845p tests/test_pull_request.py; sed -n 1098,1180p tests/test_pull_request.py; grep -n "def _step_deploy" -A60 scripts/closing.py
Exit: 0
Output:
    1881-            now = sdlc.deploy_record(c.main).get(c.branch)
    1882-            if not now or now.get("state") != "deploying" or now.get("started"):
    1883-                why = "another close started its deploy"
    1884-                report["deploy"] = {**plan, "ran": False, "why": why}
    1885-                return
    1886-            started = {**now, "started": sdlc._checked_now()}
    1887-            if err := sdlc._write_deploy_record(c.main, c.branch, started):
    1888-                report["deploy_record_failed"] = err
    1889-                report["deploy"] = stopped("the deploy record couldn't be written")
    1890-                return
    1891-        outcome = _run_deploy(c.main, command, plan.get("handover", ()))
    1892-        if outcome["state"] != "done":
    1893-            outcome["command"] = command
    1894-    report["deploy"] = outcome
    1895-    if outcome["state"] == "done":
    1896-        report["done"].append("deploy")
    1897-    with _main_lock(c.main):
    1898-        kept = None if outcome["state"] == "done" else {**outcome, "at": sdlc._checked_now()}
    1899-        if err := sdlc._write_deploy_record(c.main, c.branch, kept):
    1900-            report["deploy_record_failed"] = err

### Call 156

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("tests/test_pull_request.py",[
    ('''    leaves, once run again, one PR, one `Close` commit and one filed entry."""
    ''','''    leaves, once run again, one PR, one `Close` commit and one filed entry; and a `Close` already
        made is the one that goes, never made and pushed a second time."""
    '''),
    ('''        m.setattr(sdlc.closing, stop, killed)
            with pytest.raises(Stopped):
                _close(root, "001", capsys, monkeypatch)
        _once(root, remote, branch, fake, _close(root, "001", capsys, monkeypatch))


    def _once(''','''        m.setattr(sdlc.closing, stop, killed)
            m.setenv("GIT_COMMITTER_DATE", "2026-12-01T10:00:00+00:00")  # the rerun's clock is later
            with pytest.raises(Stopped):
                _close(root, "001", capsys, monkeypatch)
        made = _record(root).get(branch, {}).get("close")
        _once(root, remote, branch, fake, _close(root, "001", capsys, monkeypatch))
        assert made in (None, _record(root)[branch]["close"])


    def _once('''),
    ('''def test_a_rerun_after_the_pull_request_went_unrecorded(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R14: stopped after GitHub opened the PR and before the record held its number."""
    ''','''@pytest.mark.parametrize("merged", [False, True])
    def test_a_rerun_after_the_pull_request_went_unrecorded(
        tmp_path, fake, remote, capsys, monkeypatch, merged
    ) -> None:
        """R14: stopped after GitHub opened the PR and before the record held its number, whether or
        not GitHub has merged it since: the rerun goes on with that PR, never a second."""
    '''),
    ('''    assert "number" not in _record(root)[branch] and len(fake()["prs"]) == 1
        _once(''','''    assert "number" not in _record(root)[branch] and len(fake()["prs"]) == 1
        if merged:
            _merge(tmp_path, remote, fake, branch)
            code, out = _close(root, "001", capsys, monkeypatch)
            assert code == 0 and "remove worktree" in out["done"] and len(fake()["prs"]) == 1, out
            return
        _once('''),
    ('''def test_nothing_that_finishes_is_forced(''','''def test_a_deploy_the_person_ended_is_never_opened_again(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R19: a finish stopped once it had opened the deploy, whose entry the person then took out
        with their word that it is done: the rerun tidies up and runs no deploy."""
        root = _repo(tmp_path, DEPLOY)
        _, branch = _proposed(root, capsys, monkeypatch)
        _merge(tmp_path, remote, fake, branch)

        def killed(c):
            raise Stopped

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, "_step_remove_worktree", killed)
            with pytest.raises(Stopped):
                _close(root, "001", capsys, monkeypatch)
        assert sdlc.cmd_deployed(root, "001") == 0
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and "delete branch" in out["done"], out
        assert out["deploy"]["ran"] is False and not (root / "deployed").exists()


    def test_nothing_that_finishes_is_forced('''),
    ])
    EOF
    uv run --group dev ruff format tests; uv run --group dev ruff check tests
    uv run --group dev pytest -q tests/test_pull_request.py -k "resumes or unrecorded or deploy" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-300
Exit: 0
Output:
    182 files left unchanged
    All checks passed!
    27 passed, 1 skipped, 95 deselected in 49.12s

### Call 157

Command:
    S=$(cat /tmp/pr527-dir); rsync -a --exclude .git --exclude .venv --exclude .claude/worktrees --exclude __pycache__ ./ $S/repo/ && git -C $S/repo init -q && git -C $S/repo add -A && .venv/bin/python $S/prove.py $S/repo $PWD/.venv/bin/python "R12b" "R14" "R14b" "R19b" "R30" > $S/out2.txt 2>&1; cat $S/out2.txt; for f in scripts plugins skills tests; do diff -rq -x __pycache__ -x .pytest_cache $f $S/repo/$f; done; echo same
Exit: 0
Output:
    R12b | red ['1 failed, 563 deselected in 0.90s'] E       AssertionError: assert ['_push_chang...ut its lease'] == []
    R14 | red ['4 failed, 2 passed, 117 deselected in 9.42s'] E       AssertionError: assert '12abce375d347769eff5e229ef01fb1d0e342138' in (None, 'e12e4b7d52f20cce362e92b0618ce2c6bae8190f')
    R14b | red ['1 failed, 1 passed, 121 deselected in 3.50s'] E           AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...ls': ['every change 0
    R19b | SURVIVED ['11 passed, 1 skipped, 111 deselected in 24.68s'] []
    R30 | red ['1 failed, 563 deselected in 0.22s'] E       AssertionError: assert 'Only when its `asks` is `false` is there nothing to ask' in '— WAIT for explicit approval Ask literally: > `Close NNN-slug: fast-forward <
    same

### Call 158

Command:
    S=$(cat /tmp/pr527-dir); python3 - $S/prove.py <<'EOF'
    import sys
    from pathlib import Path
    p=Path(sys.argv[1]); s=p.read_text(); assert s.count('P, "a_finish_stopped_at_any_step"')==1
    p.write_text(s.replace('P, "a_finish_stopped_at_any_step"','P, "a_deploy_the_person_ended"'))
    EOF
    .venv/bin/python $S/prove.py $S/repo $PWD/.venv/bin/python "R19b"; 
    cat .sdlc/work/527-land-through-a-pull-request/plan.md
Exit: 0
Output:
      date are kept. It is read from the commits, so a stop in between can't confuse it.
    - **The shape (R18).** The subject, one parent each, the count, the PR's head, and each tree against
      `git merge-tree --write-tree` replayed on the merged parent.
    - **`asks` (R22)** is false only for a recorded PR whose approved deploy and cleanup are the ones the
      run would use, with the change not shipped again.

    ## Tests

    In `tests/test_pull_request.py` unless named: one or more tests per requirement, each named for it
    in its docstring. R2 is also the five unedited suites. R12 and R30 are in `tests/test_skills.py`,
    R28 in `tests/test_land.py`, `tests/test_train.py` and `tests/test_autopilot.py`. R31 is
    `checks.md`. GitHub itself is only exercised by the person's trial in the spec's Verification.

    ## Rollback

    `git revert` covers the code. It doesn't cover a host already in PR mode: set `land` back to
    `local`, and finish or drop each proposed change with this version first, since an older one can't
    read `sdlc-proposals.json`. Left behind in the git common dir are that file and
    `refs/sdlc/proposed/*`, harmless and removed with `git update-ref -d`. Remote branches and PRs stay
    on GitHub until the person closes them.

### Call 159

Command:
    sed -n '/def test_auto_merge_left_off/,/^def test_an_unreadable/p' tests/test_pull_request.py; python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("tests/test_pull_request.py",[('''    assert out["deploy"]["ran"] is False and not (root / "deployed").exists()
    ''','''    assert not (root / "deployed").exists() and out["deploy"]["ran"] is False
    ''')])
    edit("tests/test_land.py",[('''    assert entry["commands"] == [{"key": "git.land",''','''    assert entry.get("commands") == [{"key": "git.land",''')])
    edit(".sdlc/work/527-land-through-a-pull-request/plan.md",[
    ('''  (`proposals()`, `proposal_of()`, `proposal_line()`), the readers `status` and the board share.
      `cmd_drop()` takes a shipped change with an unmerged proposal.''','''  (`proposals()`, and `proposal_said()`, the words `status` and the board share). `cmd_drop()`
      takes a shipped change with an unmerged proposal (`_undroppable()`), names it as `pull_request`,
      and `REACHED` gains `shipped`.'''),
    ('''`pr-check` is a new command. Reused:''','''`pr-check` is a new command, its body `closing.cmd_pr_check()`. Reused:'''),
    ('''- `scripts/trackers/github.py`: `propose()` and `proposal()`. `command.py` is not edited: it lacks
      both, which is what R6 tests.''','''- `scripts/trackers/github.py`: `propose()` and `proposal()`, and two optional methods the spec
      doesn't name: `owns()`, whether the change's number is its own GitHub issue, since the PR's
      `Closes #N` would otherwise close somebody else's, and `closing()`, the `Closes #N` lines, which a
      standing test keeps out of core. `command.py` is not edited: it lacks them, which R6 tests.'''),
    ('''- `scripts/metrics.py`: the docstring's''','''- `.sdlc/setup.json`: `sdlc.py record`, since the new key is setup drift here until it runs.
    - `scripts/metrics.py`: the docstring's'''),
    ('''`landing.py` (`CLOSE_KEYS`, `pr_mode_refusal()`, `land-check`, `land`),
    ''','''`landing.py` (`CLOSE_KEYS`, `pr_mode_refusal()`, `land-check`, `land`,
      `land --close`, so a train under way when the key turned on can't propose),
    '''),
    ('''(closing's names), `tests/test_land.py`,''','''(closing's names and its git environments), `tests/test_board.py` (the drawer's link),
    `tests/test_land.py`,'''),
    ('''## Tests
    ''','''- **What the PR's text shows.** The record keeps one field more than the spec's table, `told`, the
      change's commit whose text GitHub has, so a refresh stopped before it told GitHub is finished.
    - **A deploy or cleanup that changed with the fetch** is refused before the finish, so the next
      question names it: `--check` can't have shown what wasn't fetched.
    - **`--unrecorded` keeps `refs/sdlc/proposed/NNN-slug`**, reported as `artifacts_kept`: after a
      squash nothing else holds the change's folder.

    ## Tests
    '''),
    ('''R31 is
    `checks.md`.''','''R26's
    drawer link is in `tests/test_board.py`. R31 is `checks.md`, and so is that the five local suites
    were left unedited.'''),
    ])
    Path(".sdlc/work/527-land-through-a-pull-request/notes.md").write_text('''# Notes

    - [ ] The pull request's body is the intent, and GitHub reads its closing keywords there as in a
      commit: an intent whose prose says "fixes #12" closes that issue on the merge, whatever its
      `closes:` line says. Quoting such words in the body would stop it.
    - [ ] `sdlc.py pr-check` is a command a person runs. `/sdlc:setup` could offer it, and could say
      `[git] land` exists, once somebody has switched a repo with it.
    - [ ] The branch a change was proposed on stays on the remote after the merge unless the repo deletes
      merged branches itself. `pr-check` could advise that setting too.
    ''')
    EOF
    git log --oneline -3 main; git -C . log --oneline main -- tests/lifecycles.py | head
Exit: 0
Output:
        allows it, the next run turns it on."""
        root = _repo(tmp_path)
        fake.set(auto_refused="Auto merge is not allowed")
        _proposed(root, capsys, monkeypatch)
        calls = len(fake.ran("api", "graphql"))
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["refusals"] == [] and out["state"] == "proposed", out
        assert "not allowed" in out["pr"]["why"] and "Rebase and merge" in out["next"]
        assert len(fake.ran("api", "graphql")) == calls + 1, "one try a run"
        fake.set(auto_refused=None)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and out["pr"]["auto_merge"] is True and "Rebase and merge" not in out["next"]
        _never_merges(fake())


    def test_an_unreadable_pull_request_stops_the_run(
    856d6961 Close 523-lifecycle-tables
    6234b975 The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests
    0475d744 Close 526-ranking-cut-says-judged
    6234b975 The deploy, the train and a change's stages each declare their states, transitions and guards, held to them by tests

### Call 160

Command:
    git show main:tests/lifecycles.py | head -230; git show main --stat --format=%s 856d6961^ | head -40; git show main:scripts/run_records.py | grep -n "LIFECYCLE" ; git show main:scripts/run_records.py | grep -n "^STAGE_LIFECYCLE" -A45; grep -n "^def cmd_base" -A30 scripts/sdlc.py | head -50
Exit: 0
Output:
    7121-    branch: close would put it on the base's first-parent line, which `closed_changes()` walks.
    7122-
    7123-    A conflict it refuses is `resolvable` when `resolve` can take it on: ship then resolves it
    7124-    (`cmd_resolve()`) rather than stopping. The factory's landing reads the same refusal and
    7125-    resolves with its own `factory.py resolve`, so `base` never resolves anything itself."""
    7126-    trees = [(t, b) for t, b in worktrees(root) if DIR_RE.match(b)]
    7127-    if ident is None:
    7128-        here = _git(root, "branch", "--show-current") or ""
    7129-        ident = here if DIR_RE.match(here) else None
    7130-    found = [(t, b) for t, b in trees if names_change(b, ident)] if ident else []
    7131-    main = main_root(root)
    7132-    report: dict = {"change": ident, "branch": None, "behind": None, "action": "current",
    7133-                    "from": None, "to": None, "undo": None, "reason": None,
    7134-                    "resolvable": False}  # fmt: skip
    7135-
    7136-    def emit(code: int) -> int:
    7137-        print(json.dumps(report, indent=2, ensure_ascii=False))
    7138-        return code
    7139-
    7140-    if len(found) != 1 or found[0][0].resolve() == main.resolve():

### Call 161

Command:
    B=$(git merge-base HEAD main); git diff --name-only $B main | sort > /tmp/m.txt; { git diff --name-only; git ls-files --others --exclude-standard; } | sort > /tmp/o.txt; comm -12 /tmp/m.txt /tmp/o.txt; git ls-tree --name-only main tests/ | grep lifecycle; git show main:docs/PROCESS.md | grep -n "ifecycle" | head -20; git show main:tests/test_deploy_lifecycle.py 2>/dev/null | head -120
Exit: 0
Output:
    def _state(root: Path, change: str) -> str | None:
        entry = sdlc.deploy_record(root).get(change)
        return sdlc.run_records.deploy_state(entry, sdlc.deploy_running(root, change))


    def _out(capsys, fn, *args) -> tuple[int, dict]:
        capsys.readouterr()
        code = fn(*args)
        return code, json.loads(capsys.readouterr().out)


    # ---------------------------------------------------------------- the declaration (R3, R4)


    @pytest.mark.parametrize("state", STATES)
    def test_the_state_is_read_from_the_record_and_the_lock(tmp_path, state) -> None:
        """R3: a deploy put in a declared state by its record and its lock reads as that state."""
        subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
        with _at(tmp_path, OTHER, state):

### Call 162

Command:
    B=$(git merge-base HEAD main); D=$(mktemp -d /tmp/pr527-merge.XXXX); comm -12 /tmp/m.txt /tmp/o.txt | while read -r f; do n=$(echo $f | tr / _); git show $B:$f > $D/$n.base; git show main:$f > $D/$n.main; cp $f $D/$n.mine; c=$(git merge-file -p $D/$n.mine $D/$n.base $D/$n.main 2>/dev/null > $D/$n.out; echo $?); echo "$c $f"; done; sed -n 1,30p .sdlc/work/527-land-through-a-pull-request/intent.md; grep -n "523" .sdlc/work/527-land-through-a-pull-request/intent.md .sdlc/work/527-land-through-a-pull-request/spec.md | head; grep -n "<<<<<<<" -A25 $D/scripts_sdlc.py.out | head -90
Exit: 0
Output:
    # 527 — Close can land a change through a pull request

    > Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
    > Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

    ## Problem

    `/sdlc:close` lands a change one way only: it fast-forwards the local base branch to the change's
    commit, makes the `Close NNN-slug` commit on it, and pushes the base branch when `git.push` names
    close (`cmd_close()` and `_push()` in `scripts/closing.py`). A team that reviews through pull
    requests can't use that. Its base branch is protected, so the push is refused, and it wants a
    teammate's approval and its own CI on a PR before anything reaches the base branch. Today such a
    team has to land by hand outside the plugin: it pushes the branch, opens a PR, merges it on GitHub,
    and then has no `Close` commit on the base branch's first-parent line. `closed_changes()`, release,
    retro and metrics all read that line, so the change is lost to all of them.
    .sdlc/work/527-land-through-a-pull-request/intent.md:86:  lifecycle tables that open change 523 adds, for the PR's own lifecycle.
    .sdlc/work/527-land-through-a-pull-request/intent.md:122:- ~~Do the PR lifecycle's states (none, proposed, stale, merged, closed) and guards fit 523's tables
    .sdlc/work/527-land-through-a-pull-request/intent.md:123:  as they land, or does this change add a table of its own?~~ Resolved: one more table in 523's
    .sdlc/work/527-land-through-a-pull-request/spec.md:165:523 set. `tests/test_proposal_lifecycle.py` holds them to the code through `tests/lifecycles.py`, and
    .sdlc/work/527-land-through-a-pull-request/spec.md:243:`by hand` is 523's word for a move no command of the plugin makes. The guards are `refreshes`

### Call 163

Command:
    uv run --group dev ruff format scripts plugins tests; uv run --group dev ruff check scripts plugins tests; S=$(cat /tmp/pr527-dir); rsync -a --exclude .git --exclude .venv --exclude .claude/worktrees --exclude __pycache__ ./ $S/repo/; .venv/bin/python $S/prove.py $S/repo $PWD/.venv/bin/python R15 R19b R28b
Exit: 0
Output:
    255 files left unchanged
    All checks passed!
    R15 | red ['1 failed, 122 deselected in 1.74s'] E       TypeError: argument of type 'NoneType' is not a container or iterable
    R19b | red ['1 failed, 122 deselected in 2.48s'] E       AssertionError: assert (not True)
    R28b | red ['1 failed, 322 deselected in 1.40s'] E       assert None == [{'key': 'git.land', 'base': 'unset', 'lands': '"pr"'}]

### Call 164

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_pull_request.py"); s=p.read_text()
    a='''    assert "not allowed" in out["pr"]["why"] and'''
    assert s.count(a)==1
    p.write_text(s.replace(a,'''    assert "not allowed" in (out["pr"]["why"] or "") and'''))
    EOF
    S=$(cat /tmp/pr527-dir); cp tests/test_pull_request.py $S/repo/tests/; .venv/bin/python $S/prove.py $S/repo $PWD/.venv/bin/python R15
    git grep -n -i "one git push\|only git push\|only push\b\|one push\|never forced\|only forced" -- '*.md' scripts plugins skills agents guide | cut -c1-190
    echo ----; git grep -n "release.remote\`\|land_deploy_handover" -- docs README.md plugins scripts skills | grep -v "^scripts/sdlc.py\|test" | cut -c1-200
    echo ---; git grep -n "fast-forwards\? it\|close fast-forward\|shipped change is refused\|refuses a shipped\|Not for a shipped" -- docs README.md guide plugins scripts skills AGENTS.md | cut -c1-200; for f in scripts_closing.py plugins_factory_scripts_train.py; do grep -n "<<<<<<<" -A30 /tmp/pr527-merge.*/$f.out | cut -c1-150|head -40; done
Exit: 0
Output:
    483-               "its changes back")  # fmt: skip
    484-        return factory.emit({"refusals": [why]}, 1)
    485-    if by not in factory.BY_VALUES:
    486-        return factory.emit({"refusals": ["train --begin needs --by auto|person|autopilot"]}, 1)
    487-    base = factory._base(main)
    488-    if base is None:
    489-        return factory.emit(
    490-            {"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1
    491-        )
    492-    picked = [
    493-        r
    494-        for r in factory.parking.ready(main)
    495-        if any(factory.names_change(r["change"], i) for i in idents)
    496-    ]
    497-    unmatched = [i for i in idents if not any(factory.names_change(r["change"], i) for r in picked)]
    498-    if unmatched:
    499-        return factory.emit({"refusals": [f"not ready to land: {', '.join(unmatched)}"]}, 1)
    500-    given, why = _persons_impacts(picked, by, impacts or [])
    501-    if why:
    502-        return factory.emit({"refusals": [why]}, 1)

### Call 165

Command:
    sed -n 155,166p plugins/factory/skills/land/SKILL.md; sed -n 9783,9790p scripts/sdlc.py; git grep -n -i "sdlc:drop\|dropped change" -- docs/REFERENCE.md docs/CONTRIBUTING.md guide defaults README.md docs/FEATURES.md docs/PROCESS.md | cut -c1-230; git grep -n "land-check\` " -- plugins/factory/skills | head -5; sed -n 1,40p plugins/factory/skills/land/SKILL.md | cut -c1-300; grep -n "refusals" plugins/factory/skills/land/SKILL.md plugins/factory/skills/autopilot/SKILL.md | cut -c1-200; awk '/^\| Command|closes\?` \|/' README.md | head; sed -n '/^\* \|^| `\/sdlc:close/p' README.md | head -3
Exit: 0
Output:
    **Every step is `sdlc`'s own.** `factory.py` runs the `sdlc.py` of its own version, beside it (the
    clone's, or the marketplace cache's), for `ship` and `close`: the stamp, the staging, the merge,
    the archive, the push, each one the code `/sdlc:ship` and `/sdlc:close` run. It never copies
    them. The batch lands as a **train**: each change is committed in its worktree, stacked on the
    one before it in the batch's order (`factory.py resolve --onto`, its own rebase), the base
    branch's gate runs once at the stack's tip, and the changes close in order, each by `sdlc.py
    close`'s fast-forward, so the base branch's first-parent line reads as a one-at-a-time landing.
    `factory.py train` reads the train's state (in the git common dir, never in a tree) and names
    each next step; after the yes, `factory.py train --run` takes those steps itself, in order, and
    starts the landing's agents, until the batch is landed or a stop needs the person. Each change's commit carries `Sdlc-Landed: by=person`, or `by=auto` when the
    WAIT approved itself, and no `Sdlc-Findings`, so the retrospective never reads a factory review as
    the person's. What ship asks a person for beyond its review (the acceptance checks, the skills'
    cases, each undone note's disposition, each assumed decision, `How to recover:`) the landing's
    question shows and its yes approves: the approver proposed the dispositions and the recovery, and
    `factory.py` writes only what was approved. So does each nit its reviewers weighed to file
    (`{<theme> <cost> <value>}` on a `- NIT:` line): the script weighs, the yes files.

    plugins/factory/skills/land/SKILL.md:191:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as sh
    plugins/factory/skills/autopilot/SKILL.md:189:refuses, show its refusals and stop.** Otherwise it writes the run's state in the git common dir,

### Call 166

Command:
    sed -n 72,92p plugins/factory/skills/land/SKILL.md; grep -n "preview" plugins/factory/skills/autopilot/SKILL.md | cut -c1-220 | head; sed -n 402,412p guide/process.md
Exit: 0
Output:
    9:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --preview *)'
    96:their own words; with none, the preview proposes one), which seeds (by id) or themes it may take
    101:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py autopilot --preview --usd <usd> --hours <hours> --goal <goal> --themes <theme…> --seeds <id…> --level <tier>
    106:backtick or a `"` in it stays literal. `--preview` writes nothing but, when
    119:to propose; `question` is null too) means asking the person for one and running `--preview` again with it: there is no question to
    128:ignored by the `.gitignore` that `--preview` left there, one line per candidate in the shape
    132:reads one left by an earlier preview, write the file empty, which reads as no ranking. Then run
    133:`--preview` again with the same bounds. A `ranking.problems` line says what to fix in the file:
    134:fix it and run `--preview` again; while a needed ranking is missing or has a problem, `question`
    140:Ask `--preview`'s `question` literally, as printed; never word your own. Its form:
    ### Dropping a change → `/sdlc:drop`

    A change that won't ship is dropped, not deleted, at any stage. `/sdlc:drop`, from its worktree,
    asks why and writes the answer as a `## Dropped` section of its intent. Behind one approval,
    `sdlc.py drop` stamps `stage: dropped` and `dropped_at:` (the stage it reached) and commits the
    folder on its branch, and close finishes it: the issue is closed as not planned, and `main` gets
    a `Drop NNN-slug` commit, a merge that keeps `main`'s files (`git merge -s ours`), so the branch's
    commits stay reachable and `-d` can delete the branch. Nothing of the change lands, but its
    number stays spent, and the retrospective counts what didn't ship and how far it got. A drop
    that stops partway is finished with `/sdlc:close`.

### Call 167

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(path, pairs):
        p=Path(path); s=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s,encoding="utf-8")
    edit("plugins/factory/skills/land/SKILL.md",[
    ('''`train --cancel` stops it after the step in flight, and stop. `land-check` lists''','''`train --cancel` stops it after the step in flight, and stop. `land-check` answering only
    `refusals` is a stop too: say each, as when the base branch lands through pull requests (`[git] land
    = "pr"`), where each change goes through the steps by hand it names. Otherwise it lists'''),
    ('''`archive.command`, `git.push` or `release.remote`, each with''','''`archive.command`, `git.push`, `git.land` or `release.remote`, each with'''),
    ])
    edit("plugins/factory/skills/autopilot/SKILL.md",[('''`--preview` writes nothing but, when
    ''','''`--preview` answering only
    `refusals` is a stop: say each. It writes nothing but, when
    ''')])
    edit("scripts/sdlc.py",[('''so the merge can't conflict. Like the one push, it
        never asks''','''so the merge can't conflict. Like every push, it
        never asks''')])
    edit("guide/process.md",[('''that stops partway is finished with `/sdlc:close`.''','''that stops partway is finished with `/sdlc:close`. Where changes land through a pull request
    (`[git] land = "pr"`), a shipped change can be dropped until its pull request merges, and close
    withdraws the request first.''')])
    EOF
    sed -n 104,110p plugins/factory/skills/autopilot/SKILL.md
    uv run --quiet --script scripts/sdlc.py record; uv run --quiet --script scripts/sdlc.py drift | head -20
    SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py vet 527 | tail -5
    rm -rf /tmp/pr527-proof.* /tmp/pr527-merge.* /tmp/pr527-dir /tmp/m.txt /tmp/o.txt
    uv run --quiet --script scripts/sdlc.py checks 527 | head -30
Exit: 0
Output:
    usage: sdlc.py [-h]
                   {status,new,vet,ship,next,undone,bugs,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,deployed,pr-check,sync,look
    sdlc.py: error: unrecognized arguments: 527
    {
      "change": "527-land-through-a-pull-request",
      "path": "checks.md",
      "exists": true,
      "checks": [
        {
          "name": "the docs describe landing through a pull request",
          "command": "set -e\nhas() { tr -s '[:space:]' ' ' < \"$1\" | grep -qF -- \"$2\" || { echo \"$1 lacks: $2\"; exit 1; }; }\nhas docs/REFERENCE.md '### Landing through a pull request: `[git] land`'\nhas docs/REFERENCE.md 'sdlc.py pr-chec
        },
        {
          "name": "a local close's tests are unedited",
          "command": "git diff --quiet \"$SDLC_BASE\" -- tests/test_push.py tests/test_adoption.py tests/test_archive.py tests/test_deploy.py tests/test_cleanup.py"
        }
      ],
      "problems": [],
      "warnings": []
    }

### Call 168

Command:
    grep -n "^def cmd_accept" -A32 scripts/sdlc.py | head -50; uv run --quiet --script scripts/sdlc.py vet --help | head -12
Exit: 0
Output:
    3914-        return 1
    3915-    # The script's value over any inherited one, or none at all (R2).
    3916-    env = {k: v for k, v in os.environ.items() if k != BASE_ENV}
    3917-    if sha:
    3918-        env[BASE_ENV] = sha
    3919-    results = []
    3920-
    3921-    def text(out: str | bytes | None) -> str:
    3922-        # A timeout's partial output is bytes even in text mode.
    3923-        return out.decode("utf-8", "replace") if isinstance(out, bytes) else out or ""
    3924-
    3925-    for check in found["checks"]:
    3926-        # Per check, so one that leaves the tree changed fails alone.
    3927-        before = _status_lines(checkout)
    3928-        start = datetime.now(UTC)
    usage: sdlc.py vet [-h] [--strict]

    options:
      -h, --help  show this help message and exit
      --strict    exit 1 if any problem is found

### Call 169

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 527 2>&1 | tail -40
Exit: 0
Output:
    ...............s.....................                                    [100%]
    =================================== FAILURES ===================================
    _______ test_the_factory_build_and_land_skills_stay_under_their_budgets ________
    [gw5] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/.venv/bin/python

        def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
            """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
            supervisor runs them many times a session, so what only some runs need goes in a side file
            and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
            38,696; the split left 50,565 and 32,892."""
            for name, ceiling in FACTORY_BUDGETS.items():
                size = BY_ID[name].stat().st_size
    >           assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    E           AssertionError: sdlc-factory:land's SKILL.md is 33016 bytes, past its 33000
    E           assert 33016 <= 33000

    tests/test_skills.py:1497: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    1 failed, 7918 passed, 109 skipped, 1 xfailed in 477.72s (0:07:57)

### Call 170

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("plugins/factory/skills/land/SKILL.md"); s=p.read_text()
    a='''`land-check` answering only
    `refusals` is a stop too: say each, as when the base branch lands through pull requests (`[git] land
    = "pr"`), where each change goes through the steps by hand it names. Otherwise it lists'''
    assert s.count(a)==1
    s=s.replace(a,'''`land-check` answering only
    `refusals` (as where `[git] land` is `"pr"`) is a stop too: say each. Otherwise it lists''')
    p.write_text(s); print(len(s.encode()))
    EOF
Exit: 0
Output:
    32916

### Call 171

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py tests/test_nothing_local.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 32%]
    ........................................................................ [ 40%]
    ........................................................................ [ 48%]
    ........................................................................ [ 56%]
    ........................................................................ [ 64%]
    ........................................................................ [ 72%]
    ........................................................................ [ 80%]
    ........................................................................ [ 88%]
    ........................................................................ [ 96%]
    ................................                                         [100%]
    896 passed in 38.07s

### Call 172

Command:
    uv run --group dev pytest -q tests/test_pull_request.py
Exit: 0
Output:
    ........................................................................ [ 58%]
    ........s..........................................                      [100%]
    122 passed, 1 skipped in 146.64s (0:02:26)

### Call 173

Command:
    uv run --group dev pytest -q tests/test_push.py tests/test_adoption.py tests/test_archive.py tests/test_deploy.py tests/test_cleanup.py
Exit: 0
Output:
    ........................................................................ [ 22%]
    ........................................................................ [ 45%]
    ........................................................................ [ 68%]
    ........................................................................ [ 91%]
    ..........................                                               [100%]
    314 passed in 232.61s (0:03:52)

### Call 174

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py -k "pr_mode"
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 831 deselected in 3.04s

### Call 175

Command:
    uv run --group dev pytest -q tests/test_board.py -k drawer
Exit: 0
Output:
    ......x.....                                                             [100%]
    11 passed, 701 deselected, 1 xfailed in 4.08s

### Call 176

Command:
    uv run --quiet --script scripts/sdlc.py accept 527
Exit: 0
Output:
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        },
        {
          "name": "a local close's tests are unedited",
          "command": "git diff --quiet \"$SDLC_BASE\" -- tests/test_push.py tests/test_adoption.py tests/test_archive.py tests/test_deploy.py tests/test_cleanup.py",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "e273175e5def790364c62bcee6fa8d151706fa0e",
      "problems": [],
      "warnings": []
    }

### Call 177

Command:
    ! git grep -n -i "one git push\|core has one push\|plugin's only push,\|like the one push" -- README.md AGENTS.md docs guide skills plugins scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 178

Command:
    git grep -n "git\.land" -- README.md AGENTS.md docs plugins scripts skills
Exit: 0
Output:
    docs/PROCESS.md:53:  wclose -.->|git.land is pr| proposed["a pull request, waiting on review<br/>GitHub merges it by rebase; a later close finishes the change"]
    docs/REFERENCE.md:153:`archive.command`, `git.push` and `release.remote`, where it pushes, and `git.land`, whether it
    plugins/factory/README.md:244:  `git.land` (whether a close lands here at all) carries
    plugins/factory/scripts/landing.py:1246:# change lands through a pull request at all (`git.land`, 527), so an earlier
    plugins/factory/skills/land/SKILL.md:162:`archive.command`, `git.push`, `git.land` or `release.remote`, each with its base and landed values, or a
    scripts/sdlc.py:695:                    warnings.append(f"git.land must be {' or '.join(LAND_MODES)}, got {value!s}")
    skills/close/SKILL.md:3:description: Close a shipped change from the session you're in — bring the session back to the main checkout, fast-forward main to the change's branch, mirror its folder to the tracker (its GitHub issue by default),

### Call 179

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 180

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    447 files already formatted

### Call 181

Command:
    git status --short; git log --oneline -1; git stash list | head -3; ls /tmp | grep pr527
Exit: 0
Output:
     M scripts/board.py
     M scripts/closing.py
     M scripts/metrics.py
     M scripts/retro.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/close/SKILL.md
     M skills/drop/SKILL.md
     M tests/conftest.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/527-land-through-a-pull-request/
    ?? skills/close/pull-request.md
    ?? tests/test_pull_request.py
    e273175e File 2026-12-22-17

### Call 182

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("skills/close/SKILL.md"); s=p.read_text()
    a="and never for a push git.push doesn't name, tagging,"
    assert s.count(a)==1
    p.write_text(s.replace(a,"and never for any other push git.push doesn't name, tagging,"))
    EOF
    grep -n "Waits on change 523" -A5 .sdlc/work/527-land-through-a-pull-request/plan.md
    python3 - <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/work/527-land-through-a-pull-request/plan.md"); s=p.read_text()
    i=s.index("**Waits on change 523.**"); j=s.index("## How the hard parts work")
    s=s[:i]+'''**Not built yet: the rest of R27.** Its harness (`tests/lifecycles.py`), `STAGE_LIFECYCLE` and the
    *Lifecycles* section of `docs/PROCESS.md` are change 523's, which landed on `main` while this was
    being built, so this branch doesn't hold them. `PROPOSAL_LIFECYCLE` and `proposal_state()` are built
    in its shape and tested directly. Once the branch is up to date: `tests/test_proposal_lifecycle.py`,
    the diagram, and `STAGE_LIFECYCLE`'s `shipped` to `dropped` by `drop`. Two places need a hand merge,
    `_checkout_refusals()` in `closing.py` and `_train_begin()` in `train.py`, each now read from 523's
    tables on `main`.

    '''+s[j:]
    p.write_text(s)
    EOF
Exit: 0
Output:
    69:**Waits on change 523.** R27's harness (`tests/lifecycles.py`), `STAGE_LIFECYCLE` and the
    70-*Lifecycles* section of `docs/PROCESS.md` are 523's, which hasn't landed. `PROPOSAL_LIFECYCLE` and
    71-`proposal_state()` are built in its shape and tested directly; the rest of R27 is raised as a
    72-decision.
    73-
    74-## How the hard parts work

### Call 183

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py tests/test_nothing_local.py tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 32%]
    ........................................................................ [ 40%]
    ........................................................................ [ 48%]
    ........................................................................ [ 56%]
    ........................................................................ [ 64%]
    ........................................................................ [ 72%]
    ........................................................................ [ 80%]
    ........................................................................ [ 88%]
    ........................................................................ [ 96%]
    ................................                                         [100%]
    896 passed in 38.41s

## Run 2

Session: bac9e863-4928-4763-83b8-0ff2107c6d07
Task: decided

### Call 1

Command:
    cat .sdlc/work/527-land-through-a-pull-request/decisions.md; ls -R .sdlc/work/527-land-through-a-pull-request | head -40; git log --oneline -4; git status --short; git diff --stat | tail -3; git grep -n "<<<<<<<\|>>>>>>>" -- scripts plugins tests docs | head
Exit: 0
Output:
     M scripts/run_records.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/close/SKILL.md
     M skills/drop/SKILL.md
     M tests/conftest.py
     M tests/test_autopilot.py
     M tests/test_board.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_skills.py
     M tests/test_train.py
    ?? .sdlc/work/527-land-through-a-pull-request/
    ?? skills/close/pull-request.md
    ?? tests/test_pull_request.py
     tests/test_skills.py                      |  120 ++-
     tests/test_train.py                       |   13 +
     31 files changed, 2205 insertions(+), 137 deletions(-)
    tests/test_train.py:1806:    assert "<<<<<<<" in (second / "README.md").read_text(encoding="utf-8"), "nothing written"
    tests/test_train.py:1856:        assert "<<<<<<<" in (second / "README.md").read_text(encoding="utf-8"), "nothing written"

### Call 2

Command:
    cat tests/test_deploy_lifecycle.py | sed -n 118,420p; cat tests/test_lifecycles.py | head -150
Exit: 0
Output:
            "    [*] --> lit: press\n"
            "    lit --> under_way: press, turn\n"
            "    any_1 --> broken: drop\n"
            "    broken --> [*]: bin\n"
        )


    @pytest.mark.parametrize("name", sorted(TABLES))
    def test_every_table_is_well_formed(name) -> None:
        """R2: every table in `run_records.py`, found by its `_LIFECYCLE` suffix, names only states it
        declares, and only commands `sdlc.py` or `factory.py` registers with the flags it names."""
        scripts = [lifecycles.registered(sdlc), lifecycles.registered(factory)]
        assert lifecycles.malformed(TABLES[name], scripts) == []


    @pytest.mark.parametrize("name", sorted(TABLES))
    def test_every_table_is_drawn_in_the_process_doc(name) -> None:
        """R19: `docs/PROCESS.md`'s *Lifecycles* has each table's diagram, drawn from it, under text
        that says what puts it in each state. To change one, paste the diagram this prints."""
        text = (lifecycles.ROOT / "docs" / "PROCESS.md").read_text(encoding="utf-8")

### Call 3

Command:
    sed -n 1,400p tests/test_stage_lifecycle.py; grep -n "ifecycle" -A14 docs/CONTRIBUTING.md | head -90; sed -n 100,150p docs/PROCESS.md
Exit: 0
Output:
        build
        test
        ship
        shipped
        dropped
        state "plan, design or spike" as any_1
        state "plan, design, build, test or ship" as any_2
        state "plan, spike, design, build, test or ship" as any_3
        [*] --> plan: new
        plan --> design: stage, by hand
        spike --> design: stage, by hand
        any_1 --> build: stage, by hand
        build --> test: stage, by hand
        spike --> test: stage, by hand
        spike --> plan: stage, by hand
        test --> ship: by hand
        spike --> ship: by hand
        any_2 --> spike: by hand
        build --> plan: upgrade
        test --> build: restart

### Call 4

Command:
    cat .sdlc/work/527-land-through-a-pull-request/conflicts.md | head -80; grep -n "^def _close_refusals" -B45 -A45 scripts/closing.py; grep -n "^def _train_begin" -A22 plugins/factory/scripts/train.py; grep -n "^def _undroppable" -B2 -A5 scripts/sdlc.py; grep -n "STAGE_LIFECYCLE\|starts_from\|moves_to" scripts/*.py plugins/factory/scripts/*.py | grep -v "^scripts/run_records"
Exit: 0
Output:
    scripts/sdlc.py:187:SPEC_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_spec"]
    scripts/sdlc.py:2767:        if rec["stage"] not in run_records.STAGE_LIFECYCLE["closes"]:
    scripts/sdlc.py:2824:        "open": [r for r in changes if r["stage"] not in run_records.STAGE_LIFECYCLE["closes"]],
    scripts/sdlc.py:3146:UPGRADE_FROM = run_records.starts_from(run_records.STAGE_LIFECYCLE, "upgrade")
    plugins/factory/scripts/factory.py:395:    s for s in run_records.STAGE_LIFECYCLE["states"]
    plugins/factory/scripts/factory.py:396:    if any((to, by) == (s, "stage") for _, to, by in run_records.STAGE_LIFECYCLE["transitions"])
    plugins/factory/scripts/factory.py:401:STARTS = {"build": run_records.STAGE_LIFECYCLE["starts"]}
    plugins/factory/scripts/factory.py:2465:HOLDS = run_records.STAGE_LIFECYCLE["holds"]
    plugins/factory/scripts/factory.py:2626:    stages = run_records.STAGE_LIFECYCLE
    plugins/factory/scripts/factory.py:2627:    restarts = run_records.starts_from(stages, "restart")
    plugins/factory/scripts/factory.py:6992:    """Set change `ident`'s `stage:` line to `stage`, in place, by a move `STAGE_LIFECYCLE`
    plugins/factory/scripts/factory.py:7008:    may = run_records.moves_to(run_records.STAGE_LIFECYCLE, at, "stage")
    plugins/factory/scripts/factory.py:7165:    upgrades = run_records.starts_from(run_records.STAGE_LIFECYCLE, "upgrade")
    plugins/factory/scripts/factory.py:7865:    restarts = run_records.starts_from(run_records.STAGE_LIFECYCLE, "restart")
    plugins/factory/scripts/factory.py:10963:    stages = run_records.STAGE_LIFECYCLE
    plugins/factory/scripts/factory.py:10972:    if stage in run_records.starts_from(stages, "restart") and tier in (1, 2):
    plugins/factory/scripts/landing.py:2343:    prechecks = factory.run_records.STAGE_LIFECYCLE["prechecks"]
    plugins/factory/scripts/landing.py:2703:    lands = factory.run_records.STAGE_LIFECYCLE["lands"]
    plugins/factory/scripts/parking.py:399:        lands = factory.run_records.STAGE_LIFECYCLE["lands"]
    plugins/factory/scripts/patch_round.py:202:    if stage not in factory.run_records.STAGE_LIFECYCLE["patches"]:

### Call 5

Command:
    sed -n 400,900p tests/test_stage_lifecycle.py; uv run --group dev pytest -q tests/test_lifecycles.py tests/test_stage_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_patch_lifecycle.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-400
Exit: 0
Output:
    E             closed --> proposed: by hand
    E             any_1 --> [*]: close
    E         ```
    E
    E       assert 0 == 1
    E        +  where 0 = len([])
    E       AssertionError: closing._checkout_refusals reads the state: list it
    E         closing._close_pr reads the state: list it
    E         closing._question reads the state: list it
    E         closing._through_pr reads the state: list it
    E       assert not ['closing._checkout_refusals reads the state: list it', 'closing._close_pr reads the state: list it', 'closing._question reads the state: list it', 'closing._through_pr reads the state: list it']
    E       AssertionError: sdlc._reached_before names ('dropped',), its entry ('shipped', 'dropped')
    E       assert not ["sdlc._reached_before names ('dropped',), its entry ('shipped', 'dropped')"]
    E       AssertionError: ['closing._check_pr reads the state: list it', 'closing._commands reads the state: list it', 'closing._finish reads th...te: list it', 'closing._proposal_refusals reads the state: list it', 'closing._question reads t
    E       assert not ['closing._check_pr reads the state: list it', 'closing._commands reads the state: list it', 'closing._finish reads th...te: list it', 'closing._proposal_refusals reads the state: list it', 'closing._question reads the st
    FAILED tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc[PROPOSAL_LIFECYCLE]
    FAILED tests/test_stage_lifecycle.py::test_no_function_that_decides_by_a_stage_is_left_out
    FAILED tests/test_stage_lifecycle.py::test_a_function_names_the_stages_its_entry_says
    FAILED tests/test_deploy_lifecycle.py::test_no_reader_of_the_state_is_left_out
    4 failed, 127 passed in 169.21s (0:02:49)

### Call 6

Command:
    git grep -n "^from test_\|^import test_" -- tests | head; ls tests/*.py | grep -v test_; sed -n 1,60p tests/factory_helpers.py; grep -n "^def \|^@pytest.fixture\|^[A-Z_]* = " tests/test_pull_request.py | sed -n 1,200p; sed -n '/^def _merge/,/^def test_an_open/p' tests/test_pull_request.py; sed -n '/^def _teammate/,/^def test_a_held/p' tests/test_pull_request.py; grep -n "^def gh\b\|^def gh(" -B3 -A25 tests/conftest.py; grep -n "def copy_repo" -A25 tests/lifecycles.py
Exit: 75
Output:
    527-land-through-a-pull-request: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 7

Command:
    uv run --group dev pytest -q tests/test_deploy_lifecycle.py -k left_out -vv 2>&1 | grep "reads the state" | head; sed -n 900,1010p tests/test_stage_lifecycle.py; sed -n 150,330p docs/PROCESS.md; git diff main -- docs/CONTRIBUTING.md | grep "^[-+]" | head -5; grep -n "lifecycle" .sdlc/SDLC.md .sdlc/REVIEW.md docs/FEATURES.md AGENTS.md | cut -c1-200
Exit: 0
Output:
        running
        deploying
        stopped
        waiting
        state "deploying, stopped or waiting" as any_1
        [*] --> running: close
        deploying --> running: close
        [*] --> stopped: close
        running --> stopped: close
        running --> [*]: close
        running --> waiting: close
        running --> deploying: close
        any_1 --> [*]: deployed
    ```
    --- a/docs/CONTRIBUTING.md
    +++ b/docs/CONTRIBUTING.md
    +A tracker whose host has pull requests also has these, all optional. `[git] land = "pr"` needs the
    +first two, and close refuses a tracker without them by name:
    +
    AGENTS.md:101:CONTRIBUTING.md, *The lifecycle tables*. A file with two or more lines starting with `<` is an

### Call 8

Command:
    git grep -n "^from test_\|^import test_" -- tests | head; ls tests/*.py | grep -v test_; grep -n "^def \|^@pytest.fixture\|^[A-Z_]* = " tests/test_pull_request.py | grep -v "def test_"; sed -n '/^def _merge/,/^def test_an_open/p' tests/test_pull_request.py; sed -n '/^def _teammate/,/^def test_a_held/p' tests/test_pull_request.py
Exit: 0
Output:
        """Another clone of the remote, whose commits are somebody else's."""
        clone = tmp_path / name
        _git(tmp_path, "clone", "-q", str(bare), str(clone))
        return clone


    def _push_theirs(clone: Path, branch: str, files: dict[str, str], subject: str) -> str:
        """A commit of the teammate's on `branch`, pushed; its sha."""
        _git(clone, "fetch", "-q", "origin")
        _git(clone, "checkout", "-q", "-B", "work", f"origin/{branch}")
        for name, text in files.items():
            (clone / name).parent.mkdir(parents=True, exist_ok=True)
            (clone / name).write_text(text, encoding="utf-8")
        _git(clone, "add", "-A")
        _git(clone, "commit", "-q", "-m", subject)
        _git(clone, "push", "-q", "origin", f"work:{branch}")
        return _git(clone, "rev-parse", "work")


    def test_a_held_id_the_base_gives_away_is_filed_under_the_next(

### Call 9

Command:
    grep -n "def gh(" -B3 -A25 tests/conftest.py; grep -n "def copy_repo" -A25 tests/lifecycles.py; sed -n 1,50p tests/factory_helpers.py; tail -30 tests/conftest.py
Exit: 0
Output:
        print(json.dumps({"type": "result", "is_error": code != 0, "result": reply, **figures}))
    sys.exit(code)
    """


    @pytest.fixture
    def claude(tmp_path: Path, monkeypatch):
        """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir()
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        log = tmp_path / "claude.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
        monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
        return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 10

Command:
    cat > tests/test_proposal_lifecycle.py <<'EOF'
    """A change landing through a pull request (527): `run_records.PROPOSAL_LIFECYCLE` declares the
    states of its proposal, what moves it from one to the next and which of them close brings up to
    date or finishes, and these hold the code to it with the checks every lifecycle shares
    (`tests/lifecycles.py`). A state added there fails here until it is built in `_host()` and each
    reader in `READERS` has its cell. `test_pull_request.py` holds what each run of close says and
    writes; this holds which state it leaves, and what each reader makes of one."""

    from __future__ import annotations

    import ast
    import json
    from collections.abc import Callable
    from contextlib import suppress
    from pathlib import Path

    import lifecycles
    import pytest
    import test_pull_request as pr

    sdlc, closing = pr.sdlc, pr.sdlc.closing
    LIFECYCLE = sdlc.run_records.PROPOSAL_LIFECYCLE
    STATES = lifecycles.states(LIFECYCLE)
    NAME = "001-thing"
    fake = pr.fake  # its fake `gh`, whose state each case starts again


    @pytest.fixture
    def host(tmp_path, fake, capsys, monkeypatch) -> Callable[[str | None, str | None], Path]:
        """Build a repo of its own whose change 001 stands in a state, by a real proposal, a real push
        to its remote and what GitHub, the fake, says of the pull request."""

        def build(state: str | None, way: str | None = None) -> Path:
            where = tmp_path / f"{state}-{way}-{len(list(tmp_path.iterdir()))}"
            where.mkdir()
            bare = pr._bare(where)
            monkeypatch.setenv("FAKE_GH_REMOTE", str(bare))
            fake.set(prs=[], issues=[])
            root = pr._repo(where)
            if state is None:
                pr._shipped(root)
                return root
            tree, _ = pr._proposed(root, capsys, monkeypatch)
            if way == "dropped":
                assert pr._dropped(root, tree, NAME, capsys)[0] == 0
            if state == "stale" and way == "again":
                (tree / "thing.txt").write_text("the change, better\n", encoding="utf-8")
                pr._git(tree, "commit", "-q", "-a", "-m", "more of it")
            elif state == "stale":
                pr._push_theirs(pr._teammate(where, bare), "main", {"theirs.txt": "x\n"}, "Theirs")
            elif state == "merged":
                pr._merge(where, bare, fake, NAME, "squash" if way in WRONG else "rebase")
            elif state == "closed":
                fake.pr(fake()["prs"][0]["number"], state="CLOSED")
            else:
                assert state == "proposed", f"build {state!r} here"
            return root

        return build


    # How a merged change was merged when its record can't count it, and close run on it either way.
    WRONG = ("squash", "unrecorded")


    def _state(root: Path) -> str | None:
        """The change's state as close reads it: from its record, the tracker's answer now, and whether
        the remote's base and the change's own commit are the ones proposed (never the commit a drop
        adds, which proposes nothing)."""
        entry = sdlc.proposals(root).get(NAME)
        if entry is None:
            return None
        number = entry.get("number")
        said = sdlc.tracker(root, sdlc.load_config(root)[0]).proposal(number) if number else {}
        tree = root / ".claude" / "worktrees" / NAME
        dropped = tree.exists() and sdlc._stage(tree / ".sdlc" / "work" / NAME) == "dropped"
        at = sdlc._git(root, "rev-parse", f"{NAME}~1" if dropped else NAME)
        tip = pr._git(root, "ls-remote", "origin", "refs/heads/main").split()[0]
        moved = (tip, at) != (entry["base"], entry["commit"]) or closing._unfinished(entry)
        return sdlc.run_records.proposal_state(entry, said.get("state"), moved)


    # ---------------------------------------------------------------- the reader and the moves


    @pytest.mark.parametrize("state", STATES)
    def test_a_proposal_put_in_a_state_reads_as_it(host, state) -> None:
        """R27: each declared state, built from a real record, remote and pull request."""
        assert _state(host(state)) == state


    @pytest.mark.parametrize(
        "entry, answer, moved, state",
        [
            (None, "open", False, None),
            ({"close": "a"}, None, True, None),
            ({"number": 1}, "open", False, "proposed"),
            ({"number": 1}, "open", True, "stale"),
            ({"number": 1}, "merged", True, "merged"),
            ({"number": 1}, "closed", False, "closed"),
            ({"number": 1}, "unknown", False, "proposed"),
            ({"number": 1, "seen": {"state": "closed"}}, "open", False, "proposed"),
            ({"number": 1, "seen": {"state": "closed"}}, None, False, "closed"),
            ({"number": 1, "seen": {"state": "merged"}}, "unknown", False, "merged"),
        ],
    )
    @pytest.mark.portable
    def test_the_proposal_s_state(entry, answer, moved, state) -> None:
        """R27: the pure reader, over every state, a reopened PR and an answer that wasn't read."""
        assert sdlc.run_records.proposal_state(entry, answer, moved) == state


    def test_close_makes_its_declared_moves_and_no_other(host, capsys, monkeypatch) -> None:
        """R27: close, run on a change in each state, shipped or dropped, makes the declared moves
        alone, each write of the record on the way read as well as the end; every declared one is
        seen. A run that is refused, or that only says how the pull request stands, moves nothing."""
        ways = {
            ("proposed", "close"): ("shipped", "dropped"),
            ("stale", "close"): ("moved", "again", "dropped"),
            ("merged", "close"): ("shipped", "dropped", *WRONG),
            ("closed", "close"): ("shipped", "dropped"),
        }
        save, trail = closing._save, []

        def saving(c, **more) -> str | None:
            failed = save(c, **more)
            trail.append(_state(c.main))
            return failed

        def run(state: str | None, command: str, way: str | None) -> list[str | None]:
            assert command == "close"
            root = host(state, way)
            trail[:] = [_state(root)]
            with monkeypatch.context() as m:
                m.setattr(closing, "_save", saving)
                pr._close(root, "001", capsys, monkeypatch, unrecorded=way == "unrecorded")
            monkeypatch.chdir(lifecycles.ROOT)
            return [*trail, _state(root)]

        wrong = lifecycles.wrong_moves(LIFECYCLE, run, ways)
        assert not wrong, wrong


    # ---------------------------------------------------------------- what each state lets close do


    class Stepped(Exception):
        """The step close went on to, stopped before it does anything."""


    def _step(root: Path, state, capsys, monkeypatch) -> str | None:
        """The one of close's steps a run goes on to."""
        went: list[str] = []

        def stop(name: str) -> Callable:
            def stopped(c) -> int:
                went.append(name)
                raise Stepped

            return stopped

        with monkeypatch.context() as m, suppress(Stepped):
            for name in ("_propose", "_wait", "_finish", "_say_closed"):
                m.setattr(closing, name, stop(name))
            pr._close(root, "001", capsys, monkeypatch)
        return went[0] if went else None


    def test_close_goes_on_by_the_table_s_guards(host, capsys, monkeypatch) -> None:
        """R27: `refreshes` holds the states close pushes again from and `finishes` those it tidies up
        from, written out; a state added to either is taken there, so close holds no list of its
        own."""
        assert lifecycles.guards(LIFECYCLE) == {"refreshes": ("stale",), "finishes": ("merged",)}
        root = host("proposed")
        assert _step(root, "proposed", capsys, monkeypatch) == "_wait"
        for guard, step in (("refreshes", "_propose"), ("finishes", "_finish")):
            with monkeypatch.context() as m:
                m.setitem(LIFECYCLE, guard, (*LIFECYCLE[guard], "proposed"))
                assert _step(root, "proposed", capsys, monkeypatch) == step


    # ---------------------------------------------------------------- the readers


    def _said(root: Path, state, capsys, monkeypatch) -> str | None:
        """What `status` and the board say of it once close has seen it so."""
        entry = sdlc.proposals(root).get(NAME)
        if state in ("merged", "closed"):
            entry = {**entry, "seen": {**entry["seen"], "state": state}}
        said = sdlc.proposal_said(NAME, entry, 1 if state == "stale" else 0)
        return said and said["said"]


    def _droppable(root: Path, state, capsys, monkeypatch) -> bool:
        return sdlc._undroppable(root, NAME) is None


    def _by_record(root: Path, state, capsys, monkeypatch) -> bool:
        """Whether close still goes by a pull request once the key is back to `local`."""
        c = closing._close_target(root, root, "001", True, False)
        with monkeypatch.context() as m:
            m.setattr(sdlc, "_config_at", lambda *_: {"git": {"land": "local"}})
            return closing._through_pr(c)


    def _checked(root: Path, state, capsys, monkeypatch) -> tuple[bool, list[str]]:
        """Whether `--check` asks, and the steps it says the run would take."""
        code, out = pr._close(root, "001", capsys, monkeypatch, check_only=True)
        assert code == 0, out
        return out["asks"], [s.removesuffix(" (--check)") for s in out["skipped"]]


    def _covers(root: Path, state, capsys, monkeypatch) -> tuple[bool, bool]:
        """Whether the first yes covers a run on the change proposed, and on one shipped again."""
        c = closing._close_target(root, root, "001", True, False)
        c.entry, c.state = sdlc.proposals(root).get(NAME), state
        c.shown = {"deploy": None, "cleanup": None}
        return closing._covered(c, True), closing._covered(c, False)


    PROPOSING = ["commit", "push branch", "pull request"]
    FINISHING = [
        "merge", "verify", "archive", "record landing", "remove worktree", "delete branch",
    ]  # fmt: skip
    # What each function that decides by a proposal's state says of it in each: the function, as
    # `<module>.<name>`, how it is asked, and its answer by state.
    READERS = {
        "run_records.proposal_state": (
            lambda root, state, capsys, monkeypatch: _state(root),
            {state: state for state in (None, "proposed", "stale", "merged", "closed")}),
        "sdlc.proposal_said": (_said, {
            None: None, "proposed": "waiting on review",
            "stale": "waiting on review, behind by 1: /sdlc:close 001 brings it up to date",
            "merged": "merged: /sdlc:close 001 finishes it",
            "closed": "pull request closed: /sdlc:drop 001 ends it, or reopen it, then /sdlc:close 001",
        }),
        "sdlc._undroppable": (_droppable, {
            None: False, "proposed": True, "stale": True, "merged": False, "closed": True,
        }),
        "closing._through_pr": (_by_record, {
            None: False, "proposed": True, "stale": True, "merged": True, "closed": True,
        }),
        "closing._close_pr": (_step, {
            None: "_propose", "proposed": "_wait", "stale": "_propose", "merged": "_finish",
            "closed": "_say_closed",
        }),
        "closing._check_pr": (_checked, {
            None: (True, PROPOSING), "proposed": (False, []), "stale": (False, PROPOSING),
            "merged": (False, FINISHING), "closed": (False, []),
        }),
        "closing._covered": (_covers, {
            None: (False, False), "proposed": (True, True), "stale": (True, False),
            "merged": (True, True), "closed": (True, True),
        }),
    }  # fmt: skip
    # The functions that hand a proposal on, or write one, deciding nothing by its state, each why.
    PASSES_ON: dict[str, str] = {}
    ASKED = {"proposals", "proposal_state", "proposal_said", "_undroppable", "_through_pr"}


    def _reads(module: str, fn: ast.AST) -> bool:
        """Whether a function reads a proposal's state: it calls one of the readers `ASKED` names,
        takes a `proposal` key, or, in close, reads the state it works on (`c.state`)."""
        states = module == "closing" and any(
            isinstance(n, ast.Attribute) and n.attr == "state" and isinstance(n.ctx, ast.Load)
            for n in ast.walk(fn)
        )
        return bool(
            lifecycles.called(fn) & ASKED or "proposal" in lifecycles.keys_read(fn)
            or states or fn.name in ("proposal_state", "proposal_said")
        )  # fmt: skip


    @pytest.mark.portable
    def test_every_reader_has_a_cell_for_every_state() -> None:
        """R27: a state declared and left out of a reader is named."""
        gone = lifecycles.missing_cells(LIFECYCLE, READERS)
        assert not gone, "no cell for " + ", ".join(gone)


    @pytest.mark.parametrize("state", STATES)
    def test_every_reader_says_what_its_cell_does(host, capsys, monkeypatch, state) -> None:
        """R27: each reader, asked of a proposal in `state`, says its cell, and none of them writes."""
        root = host(state)
        before = pr._refs(root), json.dumps(pr._record(root))
        wrong = lifecycles.wrong_cells(
            READERS, state, lambda ask: ask(root, state, capsys, monkeypatch)
        )
        assert not wrong, "\n".join(wrong)
        assert (pr._refs(root), json.dumps(pr._record(root))) == before


    @pytest.mark.portable
    def test_no_reader_of_the_state_is_left_out() -> None:
        """R27: every function in the scripts that reads a proposal's state is listed, and none that no
        longer does. The finder is shown to catch a sample."""
        sample = (
            "def asked(home):\n    return proposals(home)\n"
            "def shown(rec):\n    return rec['proposal']\n"
            "def went(c):\n    return c.state == 'stale'\n"
            "def other(d):\n    return d.get('state')\n"
        )
        assert lifecycles.found_in("closing", sample, _reads) == {
            "closing.asked", "closing.shown", "closing.went",
        }  # fmt: skip
        left = lifecycles.unlisted(lifecycles.found_in_scripts(_reads), READERS, PASSES_ON)
        assert not left, "\n".join(left)
    EOF
    python3 - <<'EOF'
    import re
    from pathlib import Path
    p=Path("tests/test_pull_request.py"); s=p.read_text()
    i=s.index("# ---------------------------------------------------------------- the lifecycle's table"); j=s.index("# ---------------------------------------------------------------- phase 6: the prerequisites")
    s=s[:i]+s[j:]
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests; uv run --group dev ruff check tests
    uv run --group dev pytest -q tests/test_proposal_lifecycle.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-900
Exit: 0
Output:
    E       assert ('refs/heads/...pull/1001"}}') == ('refs/heads/...pull/1001"}}')
    E
    E         At index 0 diff: 'refs/heads/001-thing 5c111a31297c901007183cd18ce3556ad79f6e90\nrefs/heads/main b19e686e55592c3c99ce0e2d7f2bdfdc8b6a5925\nrefs/remotes/origin/001-thing d273359fb019f3bd2a82f86b416d9997f7ff4dfc\nrefs/remotes/origin
    E
    E         ...Full output truncated (2 lines hidden), use '-vv' to show
    E       AssertionError: board._entry reads the state: list it
    E         board.next_action reads the state: list it
    E         closing._close_dropped reads the state: list it
    E         closing._forget_proposal reads the state: list it
    E         closing._save reads the state: list it
    E         closing._step_archive reads the state: list it
    E         closing.cmd_close reads the state: list it
    E         sdlc._close_line reads the state: list it
    E         sdlc.cli_status reads the state: list it
    E         sdlc.cmd_drop reads the state: list it
    E       assert not ['board._entry reads the state: list it', 'board.next_action reads the state: list it', 'closing._close_dropped reads ...s the state: list it', 'closing._save reads the state: list it', 'closing._step_archive reads the st
    FAILED tests/test_proposal_lifecycle.py::test_every_reader_says_what_its_cell_does[stale]
    FAILED tests/test_proposal_lifecycle.py::test_every_reader_says_what_its_cell_does[merged]
    FAILED tests/test_proposal_lifecycle.py::test_no_reader_of_the_state_is_left_out
    3 failed, 21 passed in 74.62s (0:01:14)

### Call 11

Command:
    cat > /tmp/scan527.py <<'EOF'
    import sys
    sys.path[:0]=["tests"]
    import lifecycles, test_deploy_lifecycle as d, test_stage_lifecycle as s
    print("\n".join(lifecycles.unlisted(lifecycles.found_in_scripts(d._reads), d.READERS, d.PASSES_ON)))
    EOF
    uv run --group dev python /tmp/scan527.py; rm /tmp/scan527.py; git grep -n -i "five tables\|five lifecycle\|_LIFECYCLE\`" -- '*.md' | cut -c1-160
Exit: 0
Output:
    AGENTS.md:97:and the tables for a patch round (`PATCH_LIFECYCLE`), a train (`TRAIN_LIFECYCLE`, and
    AGENTS.md:98:`MEMBER_LIFECYCLE` for each change in it) and a deploy (`DEPLOY_LIFECYCLE`) are where their states,
    AGENTS.md:182:by `DEPLOY_LIFECYCLE`'s `closes`).
    AGENTS.md:402:which commits nothing, its `train --run` (`TRAIN_LIFECYCLE`) stopped between steps by `--cancel`.
    docs/CONTRIBUTING.md:223:Five tables in `scripts/run_records.py` declare what the plugin's records go through, each once,
    docs/CONTRIBUTING.md:228:| `STAGE_LIFECYCLE` | a change's, on its `stage:` line | the line itself | `tests/test_stage_lifecycle.py` |
    docs/CONTRIBUTING.md:229:| `PATCH_LIFECYCLE` | a patch round's | `patch_state()`, `patch_reading()` | `tests/test_patch_lifecycle.py` |
    docs/CONTRIBUTING.md:230:| `TRAIN_LIFECYCLE` | the landing train's | `train_state()` | `tests/test_train_lifecycle.py` |
    docs/CONTRIBUTING.md:231:| `MEMBER_LIFECYCLE` | one change's in the train | `member_state()` | `tests/test_train_lifecycle.py` |
    docs/CONTRIBUTING.md:232:| `DEPLOY_LIFECYCLE` | a landed change's deploy's | `deploy_state()` | `tests/test_deploy_lifecycle.py` |
    docs/CONTRIBUTING.md:259:A new table is found by its `_LIFECYCLE` name. `tests/lifecycles.py` holds what its test file
    docs/PROCESS.md:116:### A change's stages: `STAGE_LIFECYCLE`
    docs/PROCESS.md:157:### A patch round: `PATCH_LIFECYCLE`
    docs/PROCESS.md:175:### The landing train: `TRAIN_LIFECYCLE`
    docs/PROCESS.md:192:### A change in the train: `MEMBER_LIFECYCLE`
    docs/PROCESS.md:212:### A landed change's deploy: `DEPLOY_LIFECYCLE`
    plugins/factory/README.md:773:| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in; like every
    plugins/factory/README.md:1709:`factory.py`, but for its records' names and its lifecycle (`PATCH_LIFECYCLE`), read in
    plugins/factory/README.md:1710:`run_records.py`. The train's states and each change's in it (`TRAIN_LIFECYCLE`,
    plugins/factory/README.md:1711:`MEMBER_LIFECYCLE`) and a change's stages (`STAGE_LIFECYCLE`) are declared there too, and

### Call 12

Command:
    git status --short | head -50; cat > /tmp/show527.py <<'EOF'
    import ast,sys
    for spec in sys.argv[1:]:
        m,f=spec.split("."); p=f"scripts/{m}.py"; s=open(p).read()
        for n in ast.walk(ast.parse(s)):
            if isinstance(n,ast.FunctionDef) and n.name==f:
                seg=s.splitlines()[n.lineno-1:n.end_lineno]
                if len(seg)>95: seg=[l for l in seg if any(k in l for k in("propos","undropp","through_pr","c.state","land_via"))]
                print(f"=== {spec} {n.lineno}"); print("\n".join(seg))
    EOF
    python3 /tmp/show527.py board._entry board.next_action closing._close_dropped closing._forget_proposal closing._save closing._step_archive closing.cmd_close sdlc._close_line sdlc.cli_status sdlc.cmd_drop closing._check_pr closing._question closing._through_pr closing._close_pr sdlc._reached_before
Exit: 75
Output:
    527-land-through-a-pull-request: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 13

Command:
    sed -n 1,400p tests/test_stage_lifecycle.py | grep -n "PASSES_ON\|NAMES\|GUARDED\|ways\|_reached_before\|_close_refusals\|\"dropped\"\|\"shipped\"" ; grep -n "PASSES_ON" -A45 tests/test_deploy_lifecycle.py | head -90; grep -n "STAGE_LIFECYCLE = " -A45 scripts/run_records.py; sed -n 100,250p docs/PROCESS.md
Exit: 0
Output:
    `deploying` once that close ended before its deploy did, which running close again takes up.
    `stopped` is a deploy that failed, and `waiting` one handed to a person. While a deploy is in any of
    them, no other change closes.

    ```mermaid
    stateDiagram-v2
        running
        deploying
        stopped
        waiting
        state "deploying, stopped or waiting" as any_1
        [*] --> running: close
        deploying --> running: close
        [*] --> stopped: close
        running --> stopped: close
        running --> [*]: close
        running --> waiting: close
        running --> deploying: close
        any_1 --> [*]: deployed
    ```

### Call 14

Command:
    git status --short | head -50; cat > /tmp/show527.py <<'EOF'
    import ast,sys
    for spec in sys.argv[1:]:
        m,f=spec.split("."); p=f"scripts/{m}.py"; s=open(p).read()
        for n in ast.walk(ast.parse(s)):
            if isinstance(n,ast.FunctionDef) and n.name==f:
                seg=s.splitlines()[n.lineno-1:n.end_lineno]
                if len(seg)>95: seg=[l for l in seg if any(k in l for k in("propos","undropp","through_pr","c.state","land_via"))]
                print(f"=== {spec} {n.lineno}"); print("\n".join(seg))
    EOF
    python3 /tmp/show527.py board._entry board.next_action closing._close_dropped closing._forget_proposal closing._save closing._step_archive closing.cmd_close sdlc._close_line sdlc.cli_status sdlc.cmd_drop closing._check_pr closing._question closing._through_pr closing._close_pr sdlc._reached_before; rm /tmp/show527.py
Exit: 0
Output:
            c.report["pr"] = {k: v for k, v in c.answer.items() if k not in ("state", "head", "sha")}
        if c.tidy and c.state != "merged":
            return _refuse(c, f"--unrecorded: {c.branch}'s pull request is {c.state}, not merged")
        if c.check_only:
            return _check_pr(c)
        table = sdlc.run_records.PROPOSAL_LIFECYCLE
        if c.state is None or c.state in table["refreshes"]:
            return _propose(c)
        if c.state in table["finishes"]:
            return _finish(c)
        return _wait(c) if c.state == "proposed" else _say_closed(c)
    === sdlc._reached_before 6840
    def _reached_before(tree: Path, rel: str) -> str:
        """The stage an intent set to `dropped` by hand had got to: the newest commit of it on this
        branch that says something else, or `unknown`."""
        for sha in (_git(tree, "log", "--format=%h", "--", rel) or "").split():
            stage = (frontmatter_list(_git(tree, "show", f"{sha}:{rel}") or "", "stage") or [""])[0]
            if stage in REACHED:
                return stage
        return "unknown"

### Call 15

Command:
    sed -n 165,240p tests/test_stage_lifecycle.py; sed -n 340,376p tests/test_stage_lifecycle.py; grep -n "^NAMES" -A75 tests/test_stage_lifecycle.py
Exit: 0
Output:
    853-    return {n.targets[0].id: n.value for n in ast.walk(body)
    854-            if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)}  # fmt: skip
    855-
    856-
    857-def _is_stage(module: str, node: ast.AST) -> bool:
    858-    """Whether expression `node` holds a change's stage: a `stage` name, key or parameter, a call
    859-    of `sdlc._stage()` (never `landing._stage()`, which stages a file), or a close's `kind`."""
    860-    for n in ast.walk(node):
    861-        name = getattr(n, "id", getattr(n, "attr", None))
    862-        if isinstance(n, ast.Constant) and n.value == "stage" or name == "stage":
    863-            return True
    864-        if name == "_stage" and module in ("sdlc", "board", "closing", "retro"):
    865-            return True
    866-        if name == "kind" and module == "closing":
    867-            return True
    868-    return False
    869-
    870-
    871-def _reads(module: str, fn: ast.AST) -> bool:
    872-    """Whether a function reads a change's stage. `metrics.py`'s own `STAGES` are the parts of a

### Call 16

Command:
    sed -n 1262,1330p scripts/board.py; grep -n "_checkout_refusals" -A40 scripts/closing.py | sed -n 1,20p; grep -n "def _checkout_refusals" -A45 scripts/closing.py; grep -n "def _close_target" -A50 scripts/closing.py | grep -n "archive\|report\|sha" ; grep -n "def _refs" -A6 tests/test_pull_request.py; grep -n "def _refuse" -A8 scripts/closing.py; sed -n 871,960p tests/test_stage_lifecycle.py; grep -n "_deploy_stop\|\"deploy\"\|_open_deploys" scripts/closing.py
Exit: 0
Output:
    1551:        report["deploy"] = c.deploy = deploy
    1652:    if not c.landed and (held := _open_deploys(c)):
    1855:        report["deploy"] = stopped("the deploy record couldn't be written")
    1859:        report["deploy"] = stopped("its lock couldn't be taken")
    1862:        report["deploy"] = {**plan, "ran": False, "why": "its deploy is running in another close"}
    1868:        report["deploy"] = {**plan, "ran": False, "why": "its record holds no deploy to run"}
    1887:                report["deploy"] = {**plan, "ran": False, "why": why}
    1892:                report["deploy"] = stopped("the deploy record couldn't be written")
    1897:    report["deploy"] = outcome
    1899:        report["done"].append("deploy")
    2267:        "deploy": _deploy_plan(at, c.cfg, _number(c)),
    2277:        "deploy": plans["deploy"]["command"] if plans["deploy"] else None,
    2349:    found += _open_deploys(c)
    2706:    if held := _open_deploys(c):
    2856:    if refusals := _local_ahead(c) + ([] if c.entry.get("landed") else _open_deploys(c)):
    2865:    c.deploy, c.wipe = now["deploy"], now["cleanup"]
    2890:    if not c.entry.get("landed") and (held := _open_deploys(c)):
    3012:        ran = {"deploy": None, "cleanup": wipe["command"] if wipe and wipe["runs"] else None}
    3015:    if ran["deploy"]:
    3054:        report["refusals"] += [] if c.entry.get("landed") else _open_deploys(c)

### Call 17

Command:
    sed -n 2255,2352p scripts/closing.py; sed -n 2695,2712p scripts/closing.py; sed -n 2780,2905p scripts/closing.py; grep -n "def cmd_pr_check" -A45 scripts/closing.py; grep -n "def _commands" -A14 scripts/closing.py; grep -n "def _proposed" -A22 tests/test_pull_request.py; grep -n "def _dropped" -A16 tests/test_pull_request.py
Exit: 0
Output:
    908-    )  # fmt: skip
    909-    assert (_refs(remote), _refs(root)) == before
    910-    assert _record(root)[branch]["seen"]["checks"] == "failing"
    1285:def _dropped(root: Path, tree: Path, branch: str, capsys) -> tuple[int, dict]:
    1286-    intent = tree / ".sdlc" / "work" / branch / "intent.md"
    1287-    if "## Dropped" not in intent.read_text(encoding="utf-8"):
    1288-        with intent.open("a", encoding="utf-8") as f:
    1289-            f.write("\n## Dropped\n\nThe problem went away.\n")
    1290-    capsys.readouterr()
    1291-    code = sdlc.cmd_drop(root, branch[:3])
    1292-    return code, json.loads(capsys.readouterr().out)
    1293-
    1294-
    1295-@pytest.mark.parametrize("state", ["OPEN", "CLOSED"])
    1296-def test_a_proposed_change_can_be_dropped(
    1297-    tmp_path, fake, remote, capsys, monkeypatch, state
    1298-) -> None:
    1299-    """R21: shipped and never merged: closing the drop withdraws an open PR with the reason, then
    1300-    records `Drop NNN-slug` as today, leaving the remote's branch."""
    1301-    root = _repo(tmp_path)

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s)
    sub("scripts/run_records.py",[('''        *((source, "dropped", "drop") for source in _OPEN),
    ''','''        *((source, "dropped", "drop") for source in (*_OPEN, "shipped")),
    ''')])
    sub("scripts/closing.py",[
    ('def _question(c: _Close, kind: str) -> str:','def _question(c: _Close, step: str) -> str:'),
    ('''    }[kind]
        if kind == "drop":
            push''','''    }[step]
        if step == "drop":
            push'''),
    ('        kind = "again" if c.state else "propose"\n','        step = "again" if c.state else "propose"\n'),
    ('        kind, names = "wait", []\n','        step, names = "wait", []\n'),
    ('        kind = "unrecorded" if c.tidy else "finish"\n','        step = "unrecorded" if c.tidy else "finish"\n'),
    ('        report["question"] = _question(c, kind)\n','        report["question"] = _question(c, step)\n'),
    ])
    sub("tests/test_stage_lifecycle.py",[
    ('''    "closing._close_refusals": ("closes", (1,), None, _committed),
    ''','''    "closing._close_refusals": ("closes", (1,), None, _committed),
        "closing._checkout_refusals": ("closes", (1,), None, _committed),
    '''),
    ('''"closing._close_steps closing._machine_line closing._spec_trailer closing._use_lines "
            "closing._step_verify''','''"closing._close_pr closing._close_steps closing._machine_line closing._spec_trailer "
            "closing._use_lines closing._step_verify'''),
    ('''        "sdlc._change_record sdlc._hand_dependents sdlc._nit_claims sdlc._open_claims "
            "sdlc.recorded_issues"
    ''','''        "sdlc._change_record sdlc._hand_dependents sdlc._nit_claims sdlc._open_claims "
            "sdlc._reached_before sdlc.recorded_issues"
    '''),
    ('"closing._close_preview sdlc._open_change_names sdlc._reached_before "\n        "sdlc.cmd_groups','"closing._close_preview sdlc._open_change_names sdlc.cmd_groups'),
    ('"factory._commit_failed run_records.landed_tip sdlc._shipped"','"closing._through_pr factory._commit_failed run_records.landed_tip sdlc._shipped"'),
    ('''            "drop": lambda: sdlc.cmd_drop(tree, "008"),
    ''','''            "drop": lambda: sdlc.cmd_drop(tree, "008"),
    '''),
    ('''        monkeypatch.chdir(root if command == "close" else tree)
            before = _stage(root)
    ''','''        if way == "proposed":  # its pull request never merged, or `drop` refuses it (527)
                sdlc._replace_json(root / ".git", root / ".git" / sdlc.PROPOSALS, {NAME: {}})
            monkeypatch.chdir(root if command == "close" else tree)
            before = _stage(root)
    '''),
    ('''    ways = {(state, "stage"): factory.STAGES for state in STATES}
    ''','''    ways = {(state, "stage"): factory.STAGES for state in STATES}
        ways["shipped", "drop"] = (None, "proposed")
    '''),
    ])
    sub("docs/PROCESS.md",[
    ('''    any_3 --> dropped: drop
    ''','''    any_3 --> dropped: drop
        shipped --> dropped: drop
    '''),
    ('''way. `upgrade` also runs at `plan`, and leaves the stage there.
    ''','''way. `upgrade` also runs at `plan`, and leaves the stage there. `drop` takes a `shipped` change
    only while it waits on a pull request that hasn't merged.
    '''),
    ])
    EOF
    grep -n "STATES\b" tests/test_stage_lifecycle.py | head -4; grep -n "PROPOSAL_LIFECYCLE = " -B14 -A25 scripts/run_records.py; sed -n 215,275p docs/CONTRIBUTING.md; sed -n 88,106p AGENTS.md
Exit: 0
Output:
    `[git] base`, or that `_resolve_trunk()` detects (`main`, else `origin/HEAD`'s branch). The code
    passes it as `trunk`, since `base` already means a boundary or a merge base there. Never write
    `main` into a git call: `test_no_git_call_names_main_itself` fails on one, and a host on `master`
    would get stuck at that step. A command that writes asks `trunk_refusal()` first.

    **Tiers and stages.** Tier 0 gets no folder, Tier 1 an `intent.md`, Tier 2 `intent.md`, `spec.md`
    and `plan.md`. `run_records.py`'s `STAGE_LIFECYCLE` declares the stages in order, what moves a
    change between them and each step's guard, and `STAGES`, `SPEC_REQUIRED_FROM` and
    `PLAN_REQUIRED_FROM` are read from it: with `TIER_ARTIFACTS`, they define what `vet` requires. It
    and the tables for a patch round (`PATCH_LIFECYCLE`), a train (`TRAIN_LIFECYCLE`, and
    `MEMBER_LIFECYCLE` for each change in it) and a deploy (`DEPLOY_LIFECYCLE`) are where their states,
    moves and guards are declared. A guard a table names is read from it, never listed again inline; a
    command with none there (`mark-spec`, `write-spec`, `tell`) still compares the stage itself:
    CONTRIBUTING.md, *The lifecycle tables*. A file with two or more lines starting with `<` is an
    unfilled scaffold.
    Frontmatter values (`id`, `depends_on:`, issue fields) are read as text (`frontmatter_list()`),
    never through YAML, which reads `012` as octal 10 and `1.10` as 1.1.

    **`.sdlc/work/` is committed, one folder per branch.** A change's folder lives on its branch, in

### Call 19

Command:
    grep -n "def _step_record_landing" -A32 scripts/closing.py; python3 - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s)
    sub("tests/test_deploy_lifecycle.py",[('''    "closing._step_merge": "asks `_open_deploys()` again under the lock",
    ''','''    "closing._step_merge": "asks `_open_deploys()` again under the lock",
        "closing._proposal_refusals": "adds `_open_deploys()`'s refusals to a proposal's",
        "closing._make_proposal": "asks `_open_deploys()` again under the lock",
        "closing._check_pr": "adds `_open_deploys()`'s refusals to `--check`'s",
        "closing._finish": "adds `_open_deploys()`'s refusals to a merged change's",
        "closing._step_take_base": "asks `_open_deploys()` again under the lock",
        "closing._step_record_landing": "opens the merged change's own deploy, as `_step_merge()` does",
        "closing._commands": "takes the command from the base branch's plan, never how one stands",
        "closing._question": "names that command in close's question",
        "closing.cmd_pr_check": "says `deploy_line()` of each one still open",
    ''')])
    sub("tests/test_proposal_lifecycle.py",[
    ('''    before = pr._refs(root), json.dumps(pr._record(root))
    ''','''    before = _kept(root)
    '''),
    ('''    assert (pr._refs(root), json.dumps(pr._record(root))) == before
    ''','''    assert _kept(root) == before
    '''),
    ('''@pytest.mark.parametrize("state", STATES)
    def test_every_reader_says''','''def _kept(root: Path) -> tuple[list[str], dict]:
        """The repo's own refs and the record: a fetch moves only `refs/remotes/`."""
        refs = pr._refs(root).splitlines()
        return [ref for ref in refs if not ref.startswith("refs/remotes/")], pr._record(root)


    @pytest.mark.parametrize("state", STATES)
    def test_every_reader_says'''),
    ("import json\n",""),
    ('''PROPOSING = [''','''def _withdrawn(root: Path, state, capsys, monkeypatch) -> tuple[bool, bool]:
        """For a dropped change: whether close goes on to record the drop, and whether it withdraws
        the pull request first."""
        c = closing._close_target(root, root, "001", False, False)
        c.kind, c.entry, asked, went = "dropped", sdlc.proposals(root).get(NAME), [], []
        found = sdlc.tracker(root, c.cfg)
        with monkeypatch.context() as m:
            m.setattr(found, "propose", lambda ask: asked.append(ask) or {"error": None})
            m.setattr(sdlc, "tracker", lambda *_: found)
            m.setattr(closing, "_checkout_refusals", lambda c: False)
            m.setattr(closing, "_close_here", lambda c: went.append(c) or 0)
            closing._close_dropped(c)
        return bool(went), any("withdraw" in ask for ask in asked)


    def _told_landed(root: Path, state, capsys, monkeypatch) -> bool:
        """Whether the tracker is told the change's `Close` commit is on the remote already."""
        c = closing._close_target(root, root, "001", True, False)
        c.sha, c.state, told = "a", state, []
        found = sdlc.tracker(root, c.cfg)
        with monkeypatch.context() as m:
            m.setattr(found, "archive", lambda change: told.append(change) or ("issue", None))
            m.setattr(sdlc, "tracker", lambda *_: found)
            assert closing._step_archive(c) is None
        return told[0]["pull_request"]


    def _card(root: Path, state, capsys, monkeypatch) -> str:
        """The board's next step for the change, given what `proposal_said()` says of it."""
        said = _said(root, state, capsys, monkeypatch)
        card = {"id": "001", "stage": "shipped", "tier": 1, "problems": [], "change": NAME}
        return pr.board.next_action(card | {"proposal": said and {"said": said, "url": None}})


    def _line(root: Path, state, capsys, monkeypatch) -> str:
        """Its line under `status`'s changes to close."""
        said = _said(root, state, capsys, monkeypatch)
        rec = {"id": "001", "slug": "thing", "kind": "shipped"}
        line = sdlc._close_line(rec | {"proposal": said and {"said": said, "url": None}}, {})
        return line.partition("→ ")[2]


    SAID = {
        None: None, "proposed": "waiting on review",
        "stale": "waiting on review, behind by 1: /sdlc:close 001 brings it up to date",
        "merged": "merged: /sdlc:close 001 finishes it",
        "closed": "pull request closed: /sdlc:drop 001 ends it, or reopen it, then /sdlc:close 001",
    }  # fmt: skip
    PROPOSING = ['''),
    ('''    "sdlc.proposal_said": (_said, {
            None: None, "proposed": "waiting on review",
            "stale": "waiting on review, behind by 1: /sdlc:close 001 brings it up to date",
            "merged": "merged: /sdlc:close 001 finishes it",
            "closed": "pull request closed: /sdlc:drop 001 ends it, or reopen it, then /sdlc:close 001",
        }),
    ''','''    "sdlc.proposal_said": (_said, SAID),
        "sdlc._close_line": (_line, SAID | {None: "/sdlc:close 001"}),
        "board.next_action": (_card, SAID | {None: "/sdlc:close 001"}),
    '''),
    ('''        None: (False, False), "proposed": (True, True), "stale": (True, False),
            "merged": (True, True), "closed": (True, True),
        }),
    ''','''        None: (False, False), "proposed": (True, True), "stale": (True, False),
            "merged": (True, True), "closed": (True, True),
        }),
        # Whether the drop goes on, and withdraws first: one with no record may still have one open.
        "closing._close_dropped": (_withdrawn, {
            None: (True, True), "proposed": (True, True), "stale": (True, True),
            "merged": (False, False), "closed": (True, False),
        }),
        "closing._step_archive": (_told_landed, {
            None: False, "proposed": False, "stale": False, "merged": True, "closed": False,
        }),
    '''),
    ('''PASSES_ON: dict[str, str] = {}
    ''','''PASSES_ON = {
        "sdlc.cli_status": "puts `proposal_said()` in what `print_status()` and `--json` show",
        "sdlc.cmd_drop": "says `_undroppable()`'s refusal, and names the pull request of one it lets",
        "board._entry": "puts `proposal_said()` in `/state.json`, for `next_action()` and the page",
        "closing.cmd_close": "sends a change to `_close_pr()` or `_close_here()` by `_through_pr()`",
        "closing._save": "the one writer: reads the record to keep its other entries",
        "closing._forget_proposal": "takes the entry out, whatever its state, and keeps the others",
    }
    '''),
    ])
    sub("docs/CONTRIBUTING.md",[
    ("Five tables in","Six tables in"),
    ('''| `tests/test_deploy_lifecycle.py` |
    ''','''| `tests/test_deploy_lifecycle.py` |
    | `PROPOSAL_LIFECYCLE` | a change's pull request's | `proposal_state()` | `tests/test_proposal_lifecycle.py` |
    '''),
    ])
    sub("AGENTS.md",[('''`MEMBER_LIFECYCLE` for each change in it) and a deploy (`DEPLOY_LIFECYCLE`) are where their states,
    moves and guards are declared. A guard a table names is read from it, never listed again inline; a
    command with none there (`mark-spec`, `write-spec`, `tell`) still compares the stage itself:
    CONTRIBUTING.md, *The lifecycle tables*. A file with two or more lines starting with `<` is an
    unfilled scaffold.
    ''','''`MEMBER_LIFECYCLE` for each change in it), a deploy (`DEPLOY_LIFECYCLE`) and a change's pull request
    (`PROPOSAL_LIFECYCLE`) are where their states, moves and guards are declared. A guard a table names
    is read from it, never listed again inline; a command with none there (`mark-spec`, `write-spec`,
    `tell`) still compares the stage itself: CONTRIBUTING.md, *The lifecycle tables*. A file with two or
    more lines starting with `<` is an unfilled scaffold.
    ''')])
    p=Path("docs/PROCESS.md"); s=p.read_text()
    assert s.endswith("```\n") and s.rstrip().splitlines()[-2].strip()=="any_1 --> [*]: deployed"
    s+='''
    ### A change's pull request: `PROPOSAL_LIFECYCLE`

    Where the base branch's `[git] land` is `"pr"`, the change's entry in close's record, what GitHub
    says of its pull request, and whether anything moved since close last pushed. It is `proposed`
    while it waits on GitHub, and `stale` once another change landed first, the change was shipped
    again, or a push stopped part way. `merged` and `closed` are GitHub's word, and a closed one
    reopened is proposed again. Close finishes a merged change, and ends one in any other state only
    once it is dropped.

    ```mermaid
    stateDiagram-v2
        proposed
        stale
        merged
        closed
        state "merged, proposed, stale or closed" as any_1
        [*] --> proposed: close
        stale --> proposed: close
        proposed --> stale: by hand
        proposed --> merged: by hand
        stale --> merged: by hand
        proposed --> closed: by hand
        stale --> closed: by hand
        closed --> proposed: by hand
        any_1 --> [*]: close
    ```
    '''
    p.write_text(s)
    EOF
    sed -n 104,114p docs/PROCESS.md
    uv run --group dev ruff format tests scripts; uv run --group dev ruff check tests scripts
    uv run --group dev pytest -q --durations=12 tests/test_proposal_lifecycle.py tests/test_lifecycles.py tests/test_stage_lifecycle.py tests/test_deploy_lifecycle.py tests/test_train_lifecycle.py tests/test_patch_lifecycle.py 2>&1 | grep -E "^E  |^FAILED|passed|failed|s (call|setup)" | cut -c1-900
Exit: 0
Output:
    E         -     state "plan, spike, design, build, test, ship or shipped" as any_4
    E               [*] --> plan: new
    E               plan --> design: stage, by hand
    E               spike --> design: stage, by hand...
    E
    E         ...Full output truncated (18 lines hidden), use '-vv' to show
    19.66s call     tests/test_proposal_lifecycle.py::test_close_makes_its_declared_moves_and_no_other
    6.32s call     tests/test_stage_lifecycle.py::test_each_command_makes_its_declared_moves_and_no_other
    5.22s call     tests/test_train_lifecycle.py::test_each_command_makes_a_changes_declared_moves_and_no_other
    4.36s call     tests/test_deploy_lifecycle.py::test_each_command_makes_its_declared_transitions_and_no_other
    3.25s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[holding.release_state]
    1.91s call     tests/test_proposal_lifecycle.py::test_every_reader_says_what_its_cell_does[stale]
    1.86s call     tests/test_deploy_lifecycle.py::test_a_close_goes_ahead_only_in_the_states_the_table_lets_it
    1.80s call     tests/test_proposal_lifecycle.py::test_every_reader_says_what_its_cell_does[merged]
    1.61s call     tests/test_stage_lifecycle.py::test_a_guarded_step_refuses_every_stage_its_guard_leaves_out[factory.cmd_start]
    1.61s call     tests/test_proposal_lifecycle.py::test_every_reader_says_what_its_cell_does[proposed]
    1.57s call     tests/test_proposal_lifecycle.py::test_close_goes_on_by_the_table_s_guards
    1.51s call     tests/test_proposal_lifecycle.py::test_every_reader_says_what_its_cell_does[closed]
    FAILED tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc[STAGE_LIFECYCLE]
    1 failed, 156 passed in 131.84s (0:02:11)

### Call 20

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s)
    sub("docs/PROCESS.md",[('''    any_3 --> dropped: drop
        shipped --> dropped: drop
    ''','''    any_4 --> dropped: drop
    '''),('''    state "plan, spike, design, build, test or ship" as any_3
    ''','''    state "plan, spike, design, build, test or ship" as any_3
        state "plan, spike, design, build, test, ship or shipped" as any_4
    ''')])
    sub("tests/test_stage_lifecycle.py",[('''"closing._use_lines closing._step_verify closing.measure_change factory._open_names holding.dep_states "
            "holding.waits_on''','''"closing._use_lines closing._step_verify closing.measure_change factory._open_names "
            "holding.dep_states holding.waits_on'''),
    ('''sdlc.cmd_groups sdlc.cmd_mark_spec sdlc.held_by_rebase sdlc.load_change "
            "sdlc.ready_to_close"''','''sdlc.cmd_groups sdlc.cmd_mark_spec "
            "sdlc.held_by_rebase sdlc.load_change sdlc.ready_to_close"''')])
    EOF
    uv run --group dev ruff check . ; uv run --group dev ruff format --check .
    grep -n "Not built yet" -B12 -A14 .sdlc/work/527-*/plan.md; grep -n "PROPOSAL_LIFECYCLE\|test_pull_request.py\|PROCESS.md\|R27" .sdlc/work/527-*/*.md; git diff --stat
Exit: 75
Output:
    527-land-through-a-pull-request: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 21

Command:
    uv run --group dev pytest -q tests/test_lifecycles.py tests/test_stage_lifecycle.py tests/test_deploy_lifecycle.py tests/test_modules.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_suite_shape.py tests/test_defaults.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-600
Exit: 0
Output:
    E             build --> plan: upgrade
    E             test --> build: restart
    E             any_3 --> shipped: ship
    E             any_4 --> dropped: drop
    E             shipped --> [*]: close
    E             dropped --> [*]: close
    E         ```
    E
    E       assert '```mermaid\n... close\n```\n' == '```mermaid\n... close\n```\n'
    E
    E         Skipping 263 identical leading characters in diff, use -v to show
    E           any_3
    E         -     state "plan, spike, design, build, test, ship or shipped" as any_4
    E               [*] --> plan: new
    E               plan --> design: stage, by hand
    E               spike --> design: stage, by hand...
    E
    E         ...Full output truncated (18 lines hidden), use '-vv' to show
    FAILED tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc[STAGE_LIFECYCLE]
    1 failed, 431 passed in 76.76s (0:01:16)

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s)
    sub("docs/PROCESS.md",[('''    any_3 --> dropped: drop
        shipped --> dropped: drop
    ''','''    any_4 --> dropped: drop
    '''),('''    state "plan, spike, design, build, test or ship" as any_3
    ''','''    state "plan, spike, design, build, test or ship" as any_3
        state "plan, spike, design, build, test, ship or shipped" as any_4
    ''')])
    sub("tests/test_stage_lifecycle.py",[('''"closing._use_lines closing._step_verify closing.measure_change factory._open_names holding.dep_states "
            "holding.waits_on''','''"closing._use_lines closing._step_verify closing.measure_change factory._open_names "
            "holding.dep_states holding.waits_on'''),
    ('''sdlc.cmd_groups sdlc.cmd_mark_spec sdlc.held_by_rebase sdlc.load_change "
            "sdlc.ready_to_close"''','''sdlc.cmd_groups sdlc.cmd_mark_spec "
            "sdlc.held_by_rebase sdlc.load_change sdlc.ready_to_close"''')])
    EOF
    uv run --group dev ruff check . ; uv run --group dev ruff format --check .
    grep -n "Not built yet" -B12 -A14 .sdlc/work/527-*/plan.md; grep -n "PROPOSAL_LIFECYCLE\|test_pull_request.py\|PROCESS.md\|R27" .sdlc/work/527-*/*.md; git diff --stat
Exit: 0
Output:
     scripts/board.html                        |    7 +-
     scripts/board.py                          |   12 +-
     scripts/closing.py                        | 1330 +++++++++++++++++++++++++++--
     scripts/metrics.py                        |    7 +
     scripts/retro.py                          |   37 +-
     scripts/run_records.py                    |   43 +-
     scripts/sdlc.py                           |  174 +++-
     scripts/trackers/github.py                |  175 ++++
     skills/close/SKILL.md                     |   23 +-
     skills/drop/SKILL.md                      |   19 +-
     tests/conftest.py                         |   81 ++
     tests/test_autopilot.py                   |   11 +
     tests/test_board.py                       |   18 +
     tests/test_deploy_lifecycle.py            |    9 +
     tests/test_land.py                        |   46 +
     tests/test_modules.py                     |   26 +-
     tests/test_skills.py                      |  120 ++-
     tests/test_stage_lifecycle.py             |   19 +-
     tests/test_train.py                       |   13 +
     33 files changed, 2264 insertions(+), 154 deletions(-)

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s)
    sub("tests/test_stage_lifecycle.py",[('''machine_pool.gate_dependents retro._intent_follow "
            "sdlc._change_record sdlc._hand_dependents sdlc._nit_claims sdlc._open_claims "
            "sdlc._reached_before sdlc.recorded_issues"
    ''','''machine_pool.gate_dependents "
            "retro._intent_follow sdlc._change_record sdlc._hand_dependents sdlc._nit_claims "
            "sdlc._open_claims sdlc._reached_before sdlc.recorded_issues"
    ''')])
    w=".sdlc/work/527-land-through-a-pull-request/plan.md"
    p=Path(w); s=p.read_text()
    i=s.index("**Not built yet: the rest of R27.**"); j=s.index("## How the hard parts work")
    s=s[:i]+'''**The rest of R27, built in round 2.** Its harness (`tests/lifecycles.py`), `STAGE_LIFECYCLE` and
    the *Lifecycles* section of `docs/PROCESS.md` are change 523's, which landed on `main` during round
    1; the person had the branch brought up to date (D1). On it: `tests/test_proposal_lifecycle.py`,
    which builds each state from a real proposal, remote and fake pull request, runs close on each,
    shipped and dropped, and holds a cell per state for each function that reads one;
    `STAGE_LIFECYCLE`'s `shipped` to `dropped` by `drop`; both diagrams; and the new functions in 523's
    own lists (`tests/test_stage_lifecycle.py`, `tests/test_deploy_lifecycle.py`). `proposal_state()`'s
    direct tests moved from `tests/test_pull_request.py` to the new file, beside the table's. The two
    conflicts, `_checkout_refusals()` in `closing.py` and `_train_begin()` in `train.py`, kept both
    sides: each reads 523's table, and the train still refuses `land = "pr"` first.

    '''+s[j:]
    s=s.replace("Tests: `tests/test_pull_request.py` (new), ","Tests: `tests/test_pull_request.py` and `tests/test_proposal_lifecycle.py` (new), ")
    p.write_text(s)
    EOF
    sed -n 42,55p .sdlc/work/527-*/plan.md; sed -n 100,140p .sdlc/work/527-*/plan.md; cat .sdlc/work/527-*/checks.md
    uv run --group dev ruff check . ; uv run --group dev ruff format --check .
Exit: 0
Output:
    has AGENTS.md '`_push_change()`, the one forced push'
    has AGENTS.md '`PROPOSALS`'
    has AGENTS.md '**Landing through a pull request'
    has docs/FEATURES.md '**`proposed change`**'
    has docs/FEATURES.md '**`Sdlc-LandedVia`**'
    has skills/close/SKILL.md '`pull-request.md`'
    has skills/drop/SKILL.md '`pull_request`'
    has scripts/closing.py '`_push_change()` is the one forced push'
    ```

    ## a local close's tests are unedited

    R2 asks that these five files pass as they were, which the suite shows; that this change left them
    alone is only its own diff's to say.

    ```sh
    git diff --quiet "$SDLC_BASE" -- tests/test_push.py tests/test_adoption.py tests/test_archive.py tests/test_deploy.py tests/test_cleanup.py
    ```
    All checks passed!
    458 files already formatted

### Call 24

Command:
    D=$(mktemp -d)/copy; mkdir -p "$D"; rsync -a --exclude .git --exclude .venv --exclude .claude/worktrees ./ "$D"/
    cat > "$D/../prove.py" <<'EOF'
    import subprocess,sys,re
    from pathlib import Path
    D=Path(sys.argv[1]); T="tests/test_proposal_lifecycle.py"
    M=[
    ("stage row","scripts/run_records.py",'for source in (*_OPEN, "shipped")),','for source in _OPEN),',"tests/test_stage_lifecycle.py::test_each_command_makes_its_declared_moves_and_no_other"),
    ("reader ignores moved","scripts/run_records.py",None,None,T+"::test_a_proposal_put_in_a_state_reads_as_it"),
    ("table loses stale->proposed","scripts/run_records.py",'        ("stale", "proposed", "close"),\n','',T+"::test_close_makes_its_declared_moves_and_no_other"),
    ("close lists its own refreshes","scripts/closing.py",'c.state is None or c.state in table["refreshes"]:\n        return _propose','c.state in (None, "stale"):\n        return _propose',T+"::test_close_goes_on_by_the_table_s_guards"),
    ("close lists its own finishes","scripts/closing.py",'if c.state in table["finishes"]:','if c.state == "merged":',T+"::test_close_goes_on_by_the_table_s_guards"),
    ("a closed PR withdrawn again","scripts/closing.py",'elif said != "closed" and _checkout','elif _checkout',T+"::test_every_reader_says_what_its_cell_does"),
    ("an unlisted reader","scripts/sdlc.py",'def _undroppable(','def _peek(home):\n    return proposals(home)\n\n\ndef _undroppable(',T+"::test_no_reader_of_the_state_is_left_out"),
    ("diagram loses a move","docs/PROCESS.md",'    closed --> proposed: by hand\n','',"tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc"),
    ]
    for name,f,a,b,t in M:
        p=D/f; s=p.read_text()
        if a is None:
            body=s[s.index("def proposal_state("):]
            m=re.search(r'"stale" if moved else "proposed"',body); 
            if not m: print("LOOK",body[900:1700]); continue
            a,b=m.group(0),'"proposed"'
        assert s.count(a)==1,(name,s.count(a))
        p.write_text(s.replace(a,b))
        r=subprocess.run(["uv","run","--group","dev","pytest","-q",t],cwd=D,capture_output=True,text=True)
        p.write_text(s)
        out=[l for l in r.stdout.splitlines() if l.startswith(("E   ","FAILED")) or "passed" in l or "failed" in l]
        print("##",name,r.returncode); print("\n".join(x[:260] for x in out[:3]+out[-3:]))
    EOF
    python3 "$D/../prove.py" "$D"; rm -rf "$(dirname "$D")"
Exit: none (Claude Code never ran it: Permission for this command was denied by a built-in Claude Code safety check, not by the user. The check stops removals that can delete far more than intended: a system, home or workspace directory, or a target it)
Output:
    Permission for this command was denied by a built-in Claude Code safety check, not by the user. The check stops removals that can delete far more than intended: a system, home or workspace directory, or a target it cannot resolve, such as a

    Run the substitution on its own first, then remove the literal paths it prints.

### Call 25

Command:
    mktemp -d /tmp/prove527.XXXXXX; grep -n "def proposal_state" -A28 scripts/run_records.py
Exit: 0
Output:
    1513-        answer = (entry.get("seen") or {}).get("state")
    1514-    if answer in ("merged", "closed"):
    1515-        return answer
    1516-    return "stale" if moved else "proposed"
    1517-
    1518-
    1519-def patch_reading(folder: Path, ledger: Path | None = None) -> dict | None:
    1520-    """The newest patch round whose ask record `ledger` vouches for, `{round, state, why}`: a copy
    1521-    of `factory.py`'s `patch_state()`, pinned; None with none, or with no ledger (456 R4)."""
    1522-    for k in reversed(_patch_asked(folder)):
    1523-        name = {key: rel.format(k=k) for key, rel in PATCH_RECORDS.items()}
    1524-        if _vouched_record(folder, name["ask"], ledger) is None:
    1525-            continue
    1526-        return {"round": k, **_patch_end(folder, name, ledger)}
    1527-    return None
    1528-
    1529-
    1530-def _patch_asked(folder: Path) -> list[int]:
    1531-    """Every patch round an ask record names, in order, vouched or not."""
    1532-    found = [PATCH_ASK_RE.match(p.name) for p in (folder / "build").glob("patch-*.ask.md")]

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/work/527-land-through-a-pull-request/plan.md"); s=p.read_text()
    a='''Tests: `tests/test_pull_request.py` and `tests/test_proposal_lifecycle.py` (new), `tests/conftest.py` (the fake `gh`'s `pr` commands and
    GraphQL), `tests/test_skills.py` (the push guards, the question's source), `tests/test_modules.py`
    (closing's names and its git environments), `tests/test_board.py` (the drawer's link),
    `tests/test_land.py`, `tests/test_train.py`, `tests/test_autopilot.py`.
    '''
    b='''Tests: `tests/test_pull_request.py` and `tests/test_proposal_lifecycle.py` (new),
    `tests/conftest.py` (the fake `gh`'s `pr` commands and GraphQL), `tests/test_skills.py` (the push
    guards, the question's source), `tests/test_modules.py` (closing's names and its git environments),
    `tests/test_board.py` (the drawer's link), `tests/test_land.py`, `tests/test_train.py`,
    `tests/test_autopilot.py`, and 523's lists in `tests/test_stage_lifecycle.py` and
    `tests/test_deploy_lifecycle.py`.
    '''
    assert a in s
    s=s.replace(a,b)
    a='''were left unedited. GitHub itself'''
    assert a in s
    s=s.replace("drawer link is in `tests/test_board.py`. R31","drawer link is in `tests/test_board.py`. R27 is `tests/test_proposal_lifecycle.py`, with its stage\nrow in `tests/test_stage_lifecycle.py` and its diagrams in `tests/test_lifecycles.py`. R31")
    p.write_text(s)
    EOF
    sed -n 104,116p .sdlc/work/527-*/plan.md
Exit: 0
Output:
    ## Tests

    In `tests/test_pull_request.py` unless named: one or more tests per requirement, each named for it
    in its docstring. R2 is also the five unedited suites. R12 and R30 are in `tests/test_skills.py`,
    R28 in `tests/test_land.py`, `tests/test_train.py` and `tests/test_autopilot.py`. R26's
    drawer link is in `tests/test_board.py`. R27 is `tests/test_proposal_lifecycle.py`, with its stage
    row in `tests/test_stage_lifecycle.py` and its diagrams in `tests/test_lifecycles.py`. R31 is `checks.md`, and so is that the five local suites
    were left unedited. GitHub itself is only exercised by the person's trial in the spec's Verification.

    ## Rollback

    `git revert` covers the code. It doesn't cover a host already in PR mode: set `land` back to

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path(".sdlc/work/527-land-through-a-pull-request/plan.md"); s=p.read_text()
    a="diagrams in `tests/test_lifecycles.py`. R31 is `checks.md`, and so is that the five local suites\nwere left unedited. GitHub itself is only exercised by the person's trial in the spec's Verification.\n"
    assert a in s
    s=s.replace(a,"diagrams in `tests/test_lifecycles.py`. R31 is `checks.md`, and so is that the five local suites were\nleft unedited. GitHub itself is only exercised by the person's trial in the spec's Verification.\n")
    p.write_text(s)
    EOF
    mkdir /tmp/prove527.ATnk9d/copy && rsync -a --exclude .git --exclude .venv --exclude .claude/worktrees ./ /tmp/prove527.ATnk9d/copy/
    cat > /tmp/prove527.ATnk9d/prove.py <<'EOF'
    import subprocess
    from pathlib import Path
    D=Path("/tmp/prove527.ATnk9d/copy"); T="tests/test_proposal_lifecycle.py"
    G=T+"::test_close_goes_on_by_the_table_s_guards"
    M=[
    ("stage row","scripts/run_records.py",'for source in (*_OPEN, "shipped")),','for source in _OPEN),',"tests/test_stage_lifecycle.py::test_each_command_makes_its_declared_moves_and_no_other"),
    ("reader ignores moved","scripts/run_records.py",'return "stale" if moved else "proposed"','return "proposed"',T+"::test_a_proposal_put_in_a_state_reads_as_it"),
    ("table loses stale->proposed","scripts/run_records.py",'        ("stale", "proposed", "close"),\n','',T+"::test_close_makes_its_declared_moves_and_no_other"),
    ("close lists its own refreshes","scripts/closing.py",'c.state is None or c.state in table["refreshes"]:\n        return _propose','c.state in (None, "stale"):\n        return _propose',G),
    ("close lists its own finishes","scripts/closing.py",'if c.state in table["finishes"]:','if c.state == "merged":',G),
    ("a closed PR withdrawn again","scripts/closing.py",'elif said != "closed" and _checkout','elif _checkout',T+"::test_every_reader_says_what_its_cell_does"),
    ("an unlisted reader","scripts/sdlc.py",'def _undroppable(','def _peek(home):\n    return proposals(home)\n\n\ndef _undroppable(',T+"::test_no_reader_of_the_state_is_left_out"),
    ("diagram loses a move","docs/PROCESS.md",'    closed --> proposed: by hand\n','',"tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc"),
    ]
    for name,f,a,b,t in M:
        p=D/f; s=p.read_text()
        assert s.count(a)==1,(name,s.count(a))
        p.write_text(s.replace(a,b))
        r=subprocess.run(["uv","run","--group","dev","pytest","-q",t],cwd=D,capture_output=True,text=True)
        p.write_text(s)
        out=[l for l in r.stdout.splitlines() if l.startswith(("E   ","FAILED")) or "passed" in l or "failed" in l]
        print("##",name,r.returncode); print("\n".join(x[:260] for x in out[:3]+out[-3:]),r.stderr[-300:] if not out else "",flush=True)
    EOF
    python3 /tmp/prove527.ATnk9d/prove.py
Exit: 0
Output:
    E       AssertionError: closing._close_dropped in closed says (True, True), its cell (True, False)
    E       assert not ['closing._close_dropped in closed says (True, True), its cell (True, False)']
    FAILED tests/test_proposal_lifecycle.py::test_every_reader_says_what_its_cell_does[closed]
    E       assert not ['closing._close_dropped in closed says (True, True), its cell (True, False)']
    FAILED tests/test_proposal_lifecycle.py::test_every_reader_says_what_its_cell_does[closed]
    1 failed, 4 passed in 7.85s
    ## an unlisted reader 1
    E       AssertionError: sdlc._peek reads the state: list it
    E       assert not ['sdlc._peek reads the state: list it']
    FAILED tests/test_proposal_lifecycle.py::test_no_reader_of_the_state_is_left_out
    E       assert not ['sdlc._peek reads the state: list it']
    FAILED tests/test_proposal_lifecycle.py::test_no_reader_of_the_state_is_left_out
    1 failed in 1.04s
    ## diagram loses a move 1
    E       AssertionError: docs/PROCESS.md's diagram of PROPOSAL_LIFECYCLE should be:
    E
    E         ```mermaid
    E           ```
    FAILED tests/test_lifecycles.py::test_every_table_is_drawn_in_the_process_doc[PROPOSAL_LIFECYCLE]
    1 failed, 5 passed in 0.20s

### Call 28

Command:
    rm -rf /tmp/prove527.ATnk9d; ls -d /tmp/prove527*; git status --short | grep '^??'; git grep -n -i "five tables\|DEPLOY_LIFECYCLE\|deploy_state()" -- docs README.md AGENTS.md plugins/factory/README.md scripts guide | cut -c1-200; awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l; uv run --quiet --script scripts/sdlc.py drift | head -20; git grep -n -i "shipped change is refused\|only_*waits on a pull request\|drop.*shipped" -- docs README.md AGENTS.md skills guide scripts | cut -c1-200
Exit: 0
Output:
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/guide/review.md"
        },
    AGENTS.md:203:that keeps `main`'s tree (`_drop_record()`). A shipped change is dropped only while its pull request
    docs/PROCESS.md:124:way. `upgrade` also runs at `plan`, and leaves the stage there. `drop` takes a `shipped` change
    scripts/retro.py:646:    grouped row closed, shipped or dropped (`done` with one closed or shipped, else `dropped`), an
    scripts/run_records.py:1448:        *((source, "dropped", "drop") for source in (*_OPEN, "shipped")),
    scripts/sdlc.py:6359:    # A dropped change lands nothing (523): stamped shipped, its close would merge its code.
    scripts/sdlc.py:6881:    human's to commit or discard. A shipped change is refused too, unless it waits on a pull
    scripts/trackers/github.py:1001:        has to have mirrored. A dropped change's issue is closed as not planned. A shipped one's
    skills/close/SKILL.md:3:description: Close a shipped change from the session you're in — bring the session back to the main checkout, fast-forward main to the change's branch, mirror its folder to the
    skills/drop/SKILL.md:3:description: Drop a change that won't ship, from its worktree — record why in its intent, commit its folder on its branch, then close it - mirror it to the tracker (its GitHub i
    skills/drop/SKILL.md:41:`## Dropped` section is expected here: Step 3 writes it. Any other refusal stands: a shipped
    skills/ship/conflict.md:30:other's dropped. In `.sdlc/work/inbox.md`, which only a branch shipped before entries were held

### Call 29

Command:
    sed -n 1,40p docs/PROCESS.md | grep -n -i "tables\|lifecycle"; grep -n "lifecycle tables\|lifecycles.py\|LIFECYCLE" scripts/*.py tests/lifecycles.py tests/test_modules.py | grep -v "^scripts/run_records.py.*\[" | cut -c1-180 | head -40
Exit: 0
Output:
    scripts/run_records.py:1337:DEPLOY_LIFECYCLE = {
    scripts/run_records.py:1356:    """A landed change's deploy's state, one of `DEPLOY_LIFECYCLE`'s, from its `entry` in the
    scripts/run_records.py:1367:# so one state can't say both. `TRAIN_LIFECYCLE` is the train's own, `running` while a `train --run`
    scripts/run_records.py:1368:# holds its lock; `begins` holds the states a second one may begin in. `MEMBER_LIFECYCLE` is one
    scripts/run_records.py:1372:TRAIN_LIFECYCLE = {
    scripts/run_records.py:1385:MEMBER_LIFECYCLE = {
    scripts/run_records.py:1403:    """The landing train's state, one of `TRAIN_LIFECYCLE`'s, from its state file as
    scripts/run_records.py:1412:    """Change `name`'s state in `train`, as `read_train()` gives it, one of `MEMBER_LIFECYCLE`'s:
    scripts/run_records.py:1430:STAGE_LIFECYCLE = {
    scripts/run_records.py:1483:PROPOSAL_LIFECYCLE = {
    scripts/run_records.py:1505:    """A proposed change's state, one of `PROPOSAL_LIFECYCLE`'s, from its `entry` in the record
    scripts/sdlc.py:175:# `run_records.STAGE_LIFECYCLE` (523).
    scripts/sdlc.py:176:STAGES = list(run_records.STAGE_LIFECYCLE["states"])
    scripts/sdlc.py:186:PLAN_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_plan"]
    scripts/sdlc.py:187:SPEC_REQUIRED_FROM = run_records.STAGE_LIFECYCLE["owes_spec"]
    scripts/sdlc.py:2767:        if rec["stage"] not in run_records.STAGE_LIFECYCLE["closes"]:
    scripts/sdlc.py:2824:        "open": [r for r in changes if r["stage"] not in run_records.STAGE_LIFECYCLE["closes"]],
    scripts/sdlc.py:3146:UPGRADE_FROM = run_records.starts_from(run_records.STAGE_LIFECYCLE, "upgrade")
    tests/lifecycles.py:11:to do when there is; `tests/test_lifecycles.py` shows each one failing on a sample. A test builds a
    tests/lifecycles.py:34:    return {name: value for name, value in vars(records).items() if name.endswith("_LIFECYCLE")}

### Call 30

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("scripts/run_records.py"); s=p.read_text()
    a="# again from, `finishes` the ones it tidies up from.\n"
    assert s.count(a)==1
    p.write_text(s.replace(a,"# again from, `finishes` the ones it tidies up from. `tests/test_proposal_lifecycle.py`.\n"))
    EOF
    git rev-parse --short HEAD
Exit: 0
Output:
    2e006de7

### Call 31

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 527
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (6)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 32

Command:
    uv run --group dev pytest -q tests/test_proposal_lifecycle.py tests/test_lifecycles.py tests/test_stage_lifecycle.py tests/test_deploy_lifecycle.py tests/test_pull_request.py
Exit: 0
Output:
    ........................................................................ [ 31%]
    ........................................................................ [ 62%]
    ......................................................s................. [ 93%]
    ..............                                                           [100%]
    229 passed, 1 skipped in 216.85s (0:03:36)

### Call 33

Command:
    uv run --quiet --script scripts/sdlc.py accept 527
Exit: 0
Output:
          "passed": true,
          "seconds": 0.1,
          "left": [],
          "output": ""
        },
        {
          "name": "a local close's tests are unedited",
          "command": "git diff --quiet \"$SDLC_BASE\" -- tests/test_push.py tests/test_adoption.py tests/test_archive.py tests/test_deploy.py tests/test_cleanup.py",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "base": "2e006de77b5790d2fb83cb1d97549b7e37edd7b8",
      "problems": [],
      "warnings": []
    }

### Call 34

Command:
    ! git grep -n -i "five tables" -- docs README.md AGENTS.md plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 35

Command:
    git grep -n "PROPOSAL_LIFECYCLE" -- docs AGENTS.md scripts
Exit: 0
Output:
    AGENTS.md:99:(`PROPOSAL_LIFECYCLE`) are where their states, moves and guards are declared. A guard a table names
    docs/CONTRIBUTING.md:233:| `PROPOSAL_LIFECYCLE` | a change's pull request's | `proposal_state()` | `tests/test_proposal_lifecycle.py` |
    docs/PROCESS.md:239:### A change's pull request: `PROPOSAL_LIFECYCLE`
    scripts/closing.py:2138:    table = sdlc.run_records.PROPOSAL_LIFECYCLE
    scripts/closing.py:3038:    report, table = c.report, sdlc.run_records.PROPOSAL_LIFECYCLE
    scripts/run_records.py:1483:PROPOSAL_LIFECYCLE = {
    scripts/run_records.py:1505:    """A proposed change's state, one of `PROPOSAL_LIFECYCLE`'s, from its `entry` in the record

### Call 36

Command:
    git status --short | grep -v "^ M"; git rev-parse --short HEAD; cat .sdlc/work/527-*/notes.md; grep -n "PERSON\|FINDING\|UNTESTABLE" .sdlc/work/527-*/build/round-1.md
Exit: 0
Output:
    ?? .sdlc/work/527-land-through-a-pull-request/
    ?? skills/close/pull-request.md
    ?? tests/test_proposal_lifecycle.py
    ?? tests/test_pull_request.py
    2e006de7
    # Notes

    - [ ] The pull request's body is the intent, and GitHub reads its closing keywords there as in a
      commit: an intent whose prose says "fixes #12" closes that issue on the merge, whatever its
      `closes:` line says. Quoting such words in the body would stop it.
    - [ ] `sdlc.py pr-check` is a command a person runs. `/sdlc:setup` could offer it, and could say
      `[git] land` exists, once somebody has switched a repo with it.
    - [ ] The branch a change was proposed on stays on the remote after the merge unless the repo deletes
      merged branches itself. `pr-check` could advise that setting too.
    92:- FINDING: 523 is on `main` and its tests check every `*_LIFECYCLE` table, so this change will probably fail the gate once it sits on `main`, until the rest of R27 is built.
    93:- PERSON: run the eight-step trial on a scratch GitHub repo in the spec's Verification, the maintainer. No test here reaches GitHub itself, including whether it refuses auto-merge when nothing blocks the PR (R5).
    94:- PERSON: run or skip the close and drop skills' paid cases (`sdlc.py run-cases`), the maintainer.

