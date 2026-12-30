# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d8b95ca6-7fec-4a3e-b311-966be3267ac9
Task: build

### Call 1

Command:
    ls .sdlc/work/681-early-stages-start-from-the-remote-base/ && cat .sdlc/work/681-early-stages-start-from-the-remote-base/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `sdlc.py new` branches from the local base, and `sdlc.py base` and `sdlc.py resolve` bring a
      change up to date with it (`behind_trunk(main, branch, trunk)` in `cmd_base()`), all from local
      refs. The factory's `fresh`, `open-seed` and a train's bring-up call those commands, and
      `factory.py` runs no network git call of its own.
    - So a clone that hasn't fetched builds, gates and reviews a change on a stale base, and learns of
      it only at the landing: a pull-request close rebases it there, a local close's push is refused,
      and a train under `land = "pr"` refuses to begin until someone pulls by hand.

    The person's requirement, from the design discussion of 2026-12-30: as teammates' changes merge on
    the remote, each of their own parallel changes should pick that up at every stage that starts
    from the base, "just basically a git pull", so that they don't "do a lot of change locally and
    then only get blocked at the landing stage because my current version is not in sync with the
    remote repository".

    ## Outcome

    - `sdlc.py new`, `sdlc.py base` and `sdlc.py resolve` (its start) first sync the local base with
      the configured remote's: fetch the base branch, and fast-forward the local one when it is
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/681-early-stages-start-from-the-remote-base/intent.md .sdlc/work/681-early-stages-start-from-the-remote-base/spec.md
Exit: 0
Output:
    - **A command of its own (`sdlc.py pull`) that skills run before `new` and `base`.** The intent rules out a new command. It would also need its own grant in each skill, and the factory, autopilot and a train would each have to call it. Buil
    - **The base branch's upstream as the remote.** Close's pull-request path, `checkout`, `_unpushed()` and the status nudge all read `[release] remote`. A pull from another remote would update a tracking ref none of them compare against.
    - **Moving `refs/heads/<base>` directly (`fetch <remote> <base>:<base>` or `update-ref`) when the main checkout has another branch out.** That is safe for a ref nobody has checked out, but the intent makes "on another branch" a note. The ma
    - **The subtraction: rebase the change onto `<remote>/<base>` and leave the local base alone.** No local write would happen. But the change's branch would then carry teammates' `Close` commits, which close refuses (`_carries_others()`), and
    - **Fetching inside the main lock.** An unreachable remote would stall every close and `claim()` for up to the timeout. `_propose()` already holds the lock only for writes, never across the network.
    - **Guarding only `scripts/` in the plugin's own repo, as the intent words it.** Autopilot hashes `guide/`, `templates/`, `hooks/`, the manifests and the factory's agents and prompts too. A pull of any of those would end its run, which the
    - **Skipping the pull while a train is under way.** This would avoid spending one of a train's `[land] moves` when another session pulls. But it would mean core acting on the train's state (463 R8), and it would drop the bring-up's pull, wh
    - **Making `new`'s output JSON so the note can ride in it.** `new`'s text is read by two regexes in the factory and by the intent skill. One added line is smaller than a format change.
    - **An `undo` for a pull.** The next `new` or `base` would pull the same commits again, so an undo would mislead.

    ## Verification

    - `./check.sh`: ruff, format, `pytest --static`, the suite and `claude plugin validate --strict`, all green, with `tests/test_base_pull.py` among the tests run.
    - `uv run --group dev pytest tests/test_base_pull.py tests/test_resolve.py tests/test_adoption.py tests/test_modules.py -q`: all pass. The adoption run passes for both `main` and `master` with no added output.
    - `uv run --group dev pytest -q -m portable`: passes. Only R9's timeout test is left unmarked.
    - `factory.py accept` or ship's checks run the `checks.md` section `## The docs say the base is pulled`, which exits 0.
    - **For the person, against a real remote:**
      1. In a clone whose base is a few commits behind its remote, run `/sdlc:intent` through to `new`. `new` prints `pulled <base> to origin's: N commits`, and `git rev-parse <base> origin/<base>` print the same sha.
      2. Point `release.remote` at an unreachable URL and run `/sdlc:ship` on a change. `base` reports `left` with git's words within `PULL_BASE_TIMEOUT`, and ship carries on.
      3. In this repo, with the plugin read in place, push a `scripts/` edit from another clone, then open a change here. `new` prints `left` with the `git -C … merge --ff-only` hand command, and the base stays where it was.

### Call 3

Command:
    F=.sdlc/work/681-early-stages-start-from-the-remote-base; cat $F/plan.md; ls -R $F/build $F/runs | head -30; git status --short; git log --oneline -3
Exit: 0
Output:
    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    .sdlc/work/681-early-stages-start-from-the-remote-base/build:
    base-shots.md

    .sdlc/work/681-early-stages-start-from-the-remote-base/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/681-early-stages-start-from-the-remote-base/
    d96809df Close 676-survey-of-tests-and-structure
    4d9528b5 A survey of tests and structure the retrospective points at
    2c271f07 Close 677-docs-pass-lists-files-with-the-diff

### Call 4

Command:
    grep -n "_read_base\|_move_base\|def _ask_remote\|_ask_remote(\|CLOSING_NAMES\|_merged_scripts\|def _own_repo\|PLUGIN_DIR\b\|_local_ahead\|def _status_entries" scripts/*.py | head -80; wc -l scripts/sdlc.py scripts/closing.py
Exit: 0
Output:
    scripts/sdlc.py:9715:        running = (PLUGIN_DIR / "scripts" / "sdlc.py").resolve()
    scripts/sdlc.py:11777:        "sdlc_metrics", PLUGIN_DIR / "scripts" / "metrics.py"
    scripts/sdlc.py:11810:    spec = importlib.util.spec_from_file_location("sdlc_retro", PLUGIN_DIR / "scripts" / "retro.py")
    scripts/sdlc.py:11824:        "sdlc_closing", PLUGIN_DIR / "scripts" / "closing.py"
    scripts/sdlc.py:11839:        "sdlc_register_file", PLUGIN_DIR / "scripts" / "register_file.py"
    scripts/sdlc.py:11854:        "sdlc_register_github", PLUGIN_DIR / "scripts" / "register_github.py"
    scripts/sdlc.py:12311:        "sdlc_updates", PLUGIN_DIR / "scripts" / "updates.py"
    scripts/sdlc.py:12326:        "sdlc_ci_reading", PLUGIN_DIR / "scripts" / "ci_reading.py"
    scripts/sdlc.py:12340:        "sdlc_pr_reading", PLUGIN_DIR / "scripts" / "pr_reading.py"
    scripts/sdlc.py:12354:        "sdlc_upstream", PLUGIN_DIR / "scripts" / "upstream.py"
    scripts/sdlc.py:12368:        "sdlc_pull_review", PLUGIN_DIR / "scripts" / "pull_review.py"
    scripts/sdlc.py:12382:    spec = importlib.util.spec_from_file_location("sdlc_board", PLUGIN_DIR / "scripts" / "board.py")
    scripts/sdlc.py:16243:        path = PLUGIN_DIR / ".claude-plugin" / "plugin.json"
    scripts/sdlc.py:16984:        path = PLUGIN_DIR / ".claude-plugin" / "plugin.json"
    scripts/sdlc.py:16999:        os.stat(PLUGIN_DIR / ".git")
    scripts/upstream.py:193:    plugin = {sdlc.PLUGIN_DIR, sdlc.PLUGIN_DIR.resolve()}
    scripts/upstream.py:261:        if ".." not in posix.split("/") and (sdlc.PLUGIN_DIR / posix).exists():
       18240 scripts/sdlc.py
        5694 scripts/closing.py
       23934 total

### Call 5

Command:
    sed -n 1,140p scripts/closing.py
Exit: 0
Output:
        fcntl.flock(fd, fcntl.LOCK_EX)


    def _flock_unlock(fd: int) -> None:
        """Let go of the flock on `fd` here, never leaving it to the descriptor's close (317), as
        `factory.py`'s `_unlock()` does: a lock held past its use is the trap 309 hit."""
        import fcntl

        fcntl.flock(fd, fcntl.LOCK_UN)


    # Each module is imported only where it exists: neither is at the top of the file.
    _lock, _unlock = (_msvcrt_lock, _msvcrt_unlock) if os.name == "nt" else (_flock_lock, _flock_unlock)


    def _lock_path(home: Path) -> Path:
        """The file `_main_lock()` locks: `sdlc.lock` in the git common dir, which every worktree
        shares and no tree or `git status` shows, or `.sdlc/lock` outside git. A file, since Windows
        won't open a directory to lock it. The common dir is `sdlc.git_common_dir()`'s, the one

### Call 6

Command:
    sed -n 2140,2180p scripts/closing.py; echo -----; sed -n 2325,2420p scripts/closing.py; echo ----; sed -n 3110,3180p scripts/closing.py
Exit: 0
Output:
        and after each step past it, so a rerun picks up from any stop; the lock is held for the writes
        here, never across the push."""
        main, report = c.main, c.report
        if refusals := _proposal_refusals(c):
            return _refuse(c, *refusals)
        again = not _shipped_again(c)
        before = sdlc._git(main, "rev-parse", c.trunk)
        if err := _move_base(c):
            return _refuse(c, f"{c.trunk} couldn't be fast-forwarded to {c.remote}'s: {err}")
        if c.own_repo and _merged_scripts(main, before, c.trunk):
            return _handoff(main, _same_run(c), "merged", report)
        with _main_lock(main):
            if err := _make_proposal(c, again):
                return _refuse(c, err)
        entry = c.entry
        if c.remote_branch != entry["close"]:
            err = _push_change(
                main, c.remote, c.branch, entry["close"], c.remote_branch, c.trunk
            )  # fmt: skip
            if err:

### Call 7

Command:
    grep -n "CLOSING_NAMES" -A60 tests/test_modules.py | head -150
Exit: 0
Stages: 0 0
Output:
    636-        pytest.param(SDLC_PY, REGISTER_FILE_PY, REGISTER_FILE_NAMES, id="register_file"),
    637-        pytest.param(SDLC_PY, REGISTER_GITHUB_PY, REGISTER_GITHUB_NAMES, id="register_github"),
    638-        pytest.param(FACTORY_PY, LANDING_PY, LANDING_NAMES, id="landing"),
    639-        pytest.param(FACTORY_PY, RUN_STATE_PY, RUN_STATE_NAMES, id="run_state"),
    640-        pytest.param(FACTORY_PY, AUTOPILOT_PY, AUTOPILOT_NAMES, id="autopilot"),
    641-        pytest.param(FACTORY_PY, EVIDENCE_PY, EVIDENCE_NAMES, id="evidence"),
    642-        pytest.param(FACTORY_PY, PARKING_PY, PARKING_NAMES, id="parking"),
    643-        pytest.param(FACTORY_PY, HOLDING_PY, HOLDING_NAMES, id="holding"),
    644-        pytest.param(FACTORY_PY, MACHINE_PY, MACHINE_NAMES, id="machine_pool"),
    645-        pytest.param(FACTORY_PY, TRAIN_PY, TRAIN_NAMES, id="train"),
    646-        pytest.param(FACTORY_PY, PATCH_PY, PATCH_NAMES, id="patch_round"),
    647-        pytest.param(FACTORY_PY, TUNING_PY, TUNING_NAMES, id="tuning"),
    648-    ],
    649-)
    650-def test_the_named_code_lives_in_its_module(script: Path, module: Path, names: set[str]) -> None:
    651-    """R1, R2: each named entry is defined in the module and not in the script, so the module's
    652-    path in `[review] sensitive` names the code."""
    653-    assert module.exists(), f"{module.name} is missing"
    654-    in_script = names & _defined(_tree(script))
    655-    missing = names - _defined(_tree(module))

### Call 8

Command:
    sed -n 100,130p tests/test_modules.py; sed -n 650,760p tests/test_modules.py
Exit: 0
Output:
        missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
        assert not missing, f"upstream.py's docstring lacks {missing}"


    def test_the_pull_review_docstring_holds_the_rules() -> None:
        """537 R24: `pull_review.py`'s docstring is the contract for reviewing a pull request."""
        doc = _module_doc(PULL_REVIEW_PY)
        rules = ("sdlc-review/<n>/", "sdlc-reviews.json", "refs/sdlc/review/", "sdlc:review:",
                 "--render", "--post", "--clear", "An approval is never proposed")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
        assert not missing, f"pull_review.py's docstring lacks {missing}"


    def test_the_register_file_docstring_holds_the_rules() -> None:
        """553: `register_file.py`'s docstring is the contract a second backend keeps."""
        doc = _module_doc(REGISTER_FILE_PY)
        rules = ("register_of()", "`read(root, at=None)`", "`write(home, plan)`", "`files(plan)`",
                 "`plan(home, edits, at=None, landing=False)`", "sibling")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc] + _binding_said(doc)
        assert not missing, f"register_file.py's docstring lacks {missing}"

### Call 9

Command:
    grep -n "^def cmd_new\|^def cmd_base\|^def cmd_resolve\|^def behind_trunk\|^def trunk_refusal\|^def _own_script\|^def _resolve_start\|^def main_root\|^RUNNING_CODE\|^def _git_err\|^def _git(" scripts/sdlc.py
Exit: 0
Output:
    882:def trunk_refusal(home: Path, trunk: str | None, source: str = "config") -> str | None:
    1270:def _git(root: Path, *args: str) -> str | None:
    1484:def main_root(root: Path) -> Path:
    3428:def cmd_new(
    8404:def behind_trunk(main: Path, branch: str, trunk: str | None) -> int | None:
    8487:def cmd_base(root: Path, ident: str | None) -> int:
    8761:def cmd_resolve(root: Path, ident: str | None, mode: str = "start") -> int:
    9695:def _own_script(root: Path) -> Path | None:
    10856:def _git_err(root: Path, *args: str) -> str | None:

### Call 10

Command:
    sed -n 3428,3590p scripts/sdlc.py
Exit: 0
Output:
        arg("--seed", metavar="ID", help="the register id of the seed it takes: on GitHub issues, its "
            "issue becomes the change's"),
    )  # fmt: skip
    def cli_new(root: Path, home: Path, args) -> int:
        return cmd_new(root, args.slug, args.tier, args.title, args.worktree, args.base, args.seed)


    # The last commit of each change dropped where the base branch takes no `Drop` commit (554), by its
    # branch's name: what keeps its history here once the branch is gone. Close writes it, no push sends
    # it, and nothing counts from it, since no other clone has it.
    KEPT_REF = "refs/sdlc/dropped/"


    def kept_drops(home: Path) -> list[str]:
        """Each change this clone dropped with no commit on the base branch, by name (`KEPT_REF`)."""
        refs = (_git(home, "for-each-ref", "--format=%(refname)", KEPT_REF) or "").splitlines()
        return [r.removeprefix(KEPT_REF) for r in refs]


    def _remote_branches(home: Path, remote: str, ident: str) -> tuple[list[str], str | None]:

### Call 11

Command:
    sed -n 8404,8560p scripts/sdlc.py
Exit: 0
Output:
            if _dirty_paths(tree):
                return refuse(
                    f"{branch} has commits of its own and uncommitted work, so it can't rebase: "
                    "commit the work, then run /sdlc:ship again",
                    resolvable=True,
                )
            err = _git_err(tree, "rebase", "-q", trunk)
            if err:
                _git_err(tree, "rebase", "--abort")
                return refuse(f"rebasing onto {trunk} conflicts, so it was aborted: {err}", True)
            report["action"] = "rebased"
        else:
            # The counter `new` wrote beside the folder is untracked until ship commits it, and a
            # change closed meanwhile under local numbering committed the base's: git would refuse to
            # overwrite ours. Set it aside, and keep the higher number.
            counter = tree / ".sdlc" / LAST_ID
            kept = None
            if (
                counter.is_file()
                and _git(tree, "ls-files", "--error-unmatch", f".sdlc/{LAST_ID}") is None

### Call 12

Command:
    sed -n 8560,8600p scripts/sdlc.py; echo ----; sed -n 8761,8880p scripts/sdlc.py
Exit: 0
Output:
                report["outside"] = outside
                _set_pending(tree, branch, [*(_pending(tree, branch) or []), *outside])
            done = _go_on(tree, env)
            if done.returncode and _rebasing(tree) and not _unmerged(tree):
                return refuse(_stuck(tree, "the rebase won't go on", done))
            return step()

        if mode == "abort":
            start = _git(tree, "rev-parse", "--verify", "-q", ref["start"])
            if start is None:
                return refuse("no resolution to abort")
            if _rebasing(tree):
                _git_err(tree, "rebase", "--abort")
            else:
                end = _git(tree, "rev-parse", "--verify", "-q", ref["end"])
                if end is None or _git(tree, "rev-parse", "HEAD") != end:
                    return refuse("the branch has moved since the resolution: nothing aborted")
                if _dirty_paths(tree):
                    _git(tree, "add", "-A")
                    _git(tree, "commit", "-q", "--no-verify", "-m", "sdlc: the resolved work, aborted")

### Call 13

Command:
    sed -n 8880,8940p scripts/sdlc.py; sed -n 9625,9640p scripts/sdlc.py; sed -n 9695,9730p scripts/sdlc.py
Exit: 0
Output:
            edited = _git(root, "diff", "--quiet", base, "--", "scripts") is None or bool(
                _git(root, "ls-files", "--others", "--exclude-standard", "--", "scripts")
            )
            script = root / "scripts" / "sdlc.py"
            running = (PLUGIN_DIR / "scripts" / "sdlc.py").resolve()
            return script if edited and script.is_file() and script.resolve() != running else None
        except Exception:
            return None


    def _run_own(script: Path, argv: list[str]) -> int | None:
        """Run this command again as the change's own script, and give its output, saying so, and its
        exit code as this one's. None when that script crashed before it could answer (a traceback,
        or a failure with nothing said in the script's own voice: no stdout and no `⚠` line, as when
        `uv` can't start it), so the caller runs the command itself and the stage is never blocked by
        a half-built script. A refusal it prints, a `⚠` on stderr as ship's are, is its answer, never
        retried here with code that may not know to refuse."""
        made = subprocess.run(
            [*_script_cmd(), str(script), *argv],
            capture_output=True,

### Call 14

Command:
    grep -n "def fresh_branch\|def cmd_fresh\|def cmd_open_seed\|CREATED_RE\|ISSUE_OPENED_RE\|_bring_up_behind\|fresh_branch(" plugins/factory/scripts/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/autopilot.py:148:CREATED_RE = re.compile(r"^■ (\d{3,}-[a-z0-9][a-z0-9-]*) — tier")
    plugins/factory/scripts/autopilot.py:1354:        (m.group(1) for line in said.splitlines() if (m := CREATED_RE.match(line))), None
    plugins/factory/scripts/factory.py:13169:def fresh_branch(root: Path, name: str, base: str | None) -> tuple[str, str | None, str | None]:
    plugins/factory/scripts/factory.py:13206:def cmd_fresh(root: Path, ident: str) -> int:
    plugins/factory/scripts/factory.py:13268:    state, undo, why = fresh_branch(root, folder.name, out["base"])
    plugins/factory/scripts/factory.py:14160:# opened, or the seed's issue it took (558 R12). `CREATED_RE` is a copy of autopilot's, pinned by a
    plugins/factory/scripts/factory.py:14162:CREATED_RE = re.compile(r"^■ (\d{3,}-[a-z0-9][a-z0-9-]*) — tier")
    plugins/factory/scripts/factory.py:14163:ISSUE_OPENED_RE = re.compile(r"^\s*(?:opened|took)\s+(\S+)\s*$")
    plugins/factory/scripts/factory.py:15302:def cmd_open_seed(root: Path, seed: str) -> int:
    plugins/factory/scripts/factory.py:15350:        name = next((m.group(1) for ln in lines if (m := CREATED_RE.match(ln))), None)
    plugins/factory/scripts/factory.py:15351:        issue = next((m.group(1) for ln in lines if (m := ISSUE_OPENED_RE.match(ln))), None)
    plugins/factory/scripts/landing.py:1257:# on the base before its first stack (`_bring_up_behind()`), said in its signal and the question;
    plugins/factory/scripts/landing.py:1686:    before its first stack (`_bring_up_behind()`, 415). With `probe`, the base branch's
    plugins/factory/scripts/train.py:764:    (`landing.cases_unseen()`, 632 R6), each far-behind one brought up (`_bring_up_behind()`), and
    plugins/factory/scripts/train.py:914:    brought, refused, kept = _bring_up_behind(main, cfg, state, moving, base)
    plugins/factory/scripts/train.py:1010:def _bring_up_behind(
    plugins/factory/scripts/train.py:1015:    (`factory.fresh_branch()`), so what git can settle is settled once, before the stack (415).
    plugins/factory/scripts/train.py:1038:        done, undo, why = factory.fresh_branch(Path(r["worktree"]), r["change"], base)
    plugins/factory/scripts/train.py:1052:# What begin says of a far-behind change it keeps (580), after `fresh_branch()`'s words.

### Call 15

Command:
    sed -n 13140,13300p plugins/factory/scripts/factory.py
Exit: 0
Output:
        arg("id"),
    )
    def cli_fresh(root: Path, args) -> int:
        return cmd_fresh(root, args.id)


    @memo_call
    def cmd_sdlc_path() -> int:
        path, why = sdlc_path()
        return emit(
            {"sdlc": str(path) if path else None, "refusals": [why] if why else []}, 0 if path else 1
        )


    @command(
        "sdlc-path",
        "the sdlc.py of this factory's own version, which land runs",
    )
    def cli_sdlc_path(root: Path, args) -> int:
        return cmd_sdlc_path()

### Call 16

Command:
    grep -rn "fresh_branch" tests/ plugins/ | grep -v "^plugins/factory/scripts/factory.py:131" | head -30; sed -n 14150,14170p plugins/factory/scripts/factory.py; sed -n 15302,15420p plugins/factory/scripts/factory.py
Exit: 0
Output:
        # starts with none rather than with rows its first session refuses.
        starts = folder / run_records.SESSION_STARTS
        carried = False
        if vouched(main, folder, starts):
            with suppress(OSError):
                trusted = starts.read_text(encoding="utf-8")
                _vouch(main, change, change / run_records.SESSION_STARTS, trusted)
                carried = True
        for rel in SEED_MOVES:
            if rel == run_records.SESSION_STARTS and not carried:
                continue
            if (folder / rel).is_file():
                (change / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.move(folder / rel, change / rel)
        # The design notes go to the worktree's ignored `.sdlc/reports/`, where the change's later
        # spec runs read them, never into its folder, which is committed (486 R10). A rerun finds
        # them moved. The ones filed with the group's entries are in them, and go once they are there
        # (545); the folder's go last, so a rerun after any stop finds what is left to do. What is at
        # the target goes first: a link the base branch tracks there would be written through.
        notes = folder / SEED_NOTES

### Call 17

Command:
    sed -n 880,1075p plugins/factory/scripts/train.py
Exit: 0
Output:
    )


    def _back_to(mine: dict) -> str | None:
        """The commit a put-back returns change `mine` to: the one it had before `train --begin`
        moved it (`moved`, 422) when that was its own landing commit (`relanded`), so the move is
        undone with the rest; else its pre-train commit, `pre`. A change committed only after its
        move has no commit before the move to go back to that holds its work."""
        moved = mine.get("moved") or {}
        if moved.get("from") and moved.get("state") != "refused" and mine.get("relanded"):
            return moved["from"]
        return mine.get("pre")


    def _persons_impacts(
        picked: list[dict], by: str | None, impacts: list[str]
    ) -> tuple[dict[str, str], str | None]:
        """The impacts the person gave at the landing (275 R3), each `<NNN>=<part>`, by change: only
        on `--by person`, each change in the batch, each part one of `IMPACTS`, one part a change.
        One equal to the approver's (`read_impact()`) is no change, and left out. Or why not."""

### Call 18

Command:
    sed -n 760,880p plugins/factory/scripts/train.py
Exit: 0
Output:
        if by not in factory.BY_VALUES:
            return factory.emit({"refusals": ["train --begin needs --by auto|person|autopilot"]}, 1)
        base = factory._base(main)
        if base is None:
            return factory.emit(
                {"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1
            )
        ready = factory.parking.ready(main)
        picked = [r for r in ready if any(factory.names_change(r["change"], i) for i in idents)]
        unmatched = [i for i in idents if not any(factory.names_change(r["change"], i) for r in picked)]
        if unmatched:
            return factory.emit({"refusals": [f"not ready to land: {', '.join(unmatched)}"]}, 1)
        given, why = _persons_impacts(picked, by, impacts or [])
        if why:
            return factory.emit({"refusals": [why]}, 1)
        tip = factory._git(main, "rev-parse", f"refs/heads/{base}") or ""
        changes = {}
        for r in picked:
            tree = Path(r["worktree"])
            folder = tree / factory.work_rel(tree) / r["change"]

### Call 19

Command:
    grep -n "SDLC_OWN\|FACTORY_OWN" -A8 plugins/factory/scripts/autopilot.py | head -50; grep -n "def git_identity" -B3 -A30 tests/conftest.py
Exit: 0
Output:
    269-    for name in ("ignore", "attributes"):
    270-        (folder / name).write_text("", encoding="utf-8", newline="\n")
    271-    path = folder / "gitconfig"
    272-    path.write_text(
    273-        f"[core]\n\texcludesFile = {(folder / 'ignore').as_posix()}\n"
    274-        f"\tattributesFile = {(folder / 'attributes').as_posix()}\n"
    275-        "[gc]\n\tauto = 0\n[maintenance]\n\tauto = false\n",
    276-        encoding="utf-8",
    277-        newline="\n",
    278-    )
    279-    with pytest.MonkeyPatch.context() as patched:
    280-        patched.setenv("GIT_CONFIG_GLOBAL", str(path))
    281-        patched.setenv("GIT_CONFIG_NOSYSTEM", "1")
    282-        for role in ("AUTHOR", "COMMITTER"):
    283-            patched.setenv(f"GIT_{role}_NAME", "t")
    284-            patched.setenv(f"GIT_{role}_EMAIL", "t@t")
    285-        yield
    286-
    287-
    288-@pytest.fixture(scope="session", autouse=True)

### Call 20

Command:
    grep -n "def _beside\|def test_.*only_.*module\|def test_.*called_only\|def _called" -A25 tests/test_modules.py | head -90; grep -n '"remote"' scripts/sdlc.py | head -5
Exit: 0
Stages: 0 0
Output:
    198-    "cmd_land_verdicts",
    199-    "land_verdict",
    200-    # 185: the train's clearance of a change's acceptance checks, which `agent --task
    201-    # land-checks` asks before it runs and hashes the file it files a judgement of.
    202-    "checks_clearance",
    203-    "checks_sha",
    204-    # 529 R15: a check's own limit in the landing's words, which the approver's prompt gives too.
    205-    "limit_said",
    206-    # 308 R7: the landing's acceptance checks cleared before ready, beside `_accept_state()`.
    207-    "cmd_precheck",
    208-    # 415: what can never land, by 405's `_base_ignored()`, which a round's snapshot leaves out.
    209-    "_unlanded",
    210-    # 515 R1, R2, R4: the one reader of a checkout's untracked paths outside a folder, the
    211-    # landing's and the build gate's, and the landing's `git status` reading the gate gives it.
    212-    "untracked_outside",
    366:        "remote": "origin",  # where publish, close and release (`git.push`) push main and the tag
    3616:    remote, git = cfg["release"]["remote"], cfg["git"]
    3619:    if _git(home, "remote", "get-url", remote) is None:
    3790:    remote = cfg["release"]["remote"]
    3857:    remote = cfg["release"]["remote"]

### Call 21

Command:
    sed -n 560,630p tests/test_modules.py
Exit: 0
Output:
        }


    def _named(tree: ast.AST) -> set[str]:
        """Every bare name `tree` reads or writes, a call's function included."""
        return {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}


    def _load(name: str, path: Path):
        """The module at `path`, loaded by path under `name`, as the scripts load each other."""
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    @pytest.mark.parametrize(
        "script, module, names",
        [
            pytest.param(SDLC_PY, CLOSING_PY, CLOSING_NAMES, id="closing"),

### Call 22

Command:
    sed -n 1,120p tests/test_resolve.py
Exit: 0
Output:
        _git(root, "commit", "-q", "-am", "main moves")

        based = _run(tree, "base", "001")
        assert based.returncode == 1 and _json(based)["resolvable"] is True, based.stdout

        started = _json(_run(tree, "resolve", "001"))
        assert started["state"] == "conflict", started
        assert set(started["conflicted"]) == {"README.md", ".sdlc/work/inbox.md"}
        assert _git(tree, "rev-parse", "--verify", "refs/sdlc/aside/001-thing")

        _write(tree / "README.md", "one, as main says and as the change says\ntwo\nthree\n")
        _write(tree / ".sdlc" / "work" / "inbox.md",
               INBOX + "\n## [2026-11-02-2] [idea] Main's idea\n\nTheirs.\n"
               "\n## [2026-11-02-1] [idea] The change's idea\n\nOurs, quoting a marker: "
               + "<" * 7 + " mid-line.\n")  # fmt: skip
        done = _json(_run(tree, "resolve", "001", "--continue"))
        assert done["state"] == "clean", done
        assert set(done["resolved"]) == {"README.md", ".sdlc/work/inbox.md"}
        assert _git(tree, "rev-parse", "HEAD") == _git(root, "rev-parse", "main"), "nothing committed"
        assert intent.is_file() and "?? .sdlc/work/001-thing/" in _git(tree, "status", "--porcelain")

### Call 23

Command:
    sed -n 1,80p tests/conftest.py; grep -n "^def \|^@pytest.fixture" tests/conftest.py
Exit: 0
Output:
    360:@pytest.fixture
    361:def as_the_person(monkeypatch) -> None:
    369:def _factory_scripts() -> list[ModuleType]:
    375:@pytest.fixture(autouse=True)
    376:def no_command_slots(monkeypatch) -> None:
    387:@pytest.fixture(autouse=True)
    388:def no_session_listing(request, monkeypatch) -> None:
    398:def _scripts_with(name: str) -> list[ModuleType]:
    409:def _scripts_that_read_memory() -> list[ModuleType]:
    415:@pytest.fixture(autouse=True)
    416:def no_memory_reading(request, monkeypatch) -> None:
    433:@pytest.fixture(autouse=True)
    434:def no_cpu_reading(request, monkeypatch) -> None:
    462:@pytest.fixture
    463:def gh(tmp_path: Path, monkeypatch, request):
    501:@pytest.fixture
    502:def no_gh_process(monkeypatch) -> list[list]:
    526:def bash_calls(reply, tag):
    564:@pytest.fixture
    565:def claude(tmp_path: Path, monkeypatch):

### Call 24

Command:
    grep -ln "import in_process\|from in_process" tests/*.py | head; sed -n 1,60p tests/in_process.py 2>/dev/null | head -80; grep -n "^def sdlc\|^sdlc = \|_load_sdlc\|spec_from_file_location" tests/test_sdlc.py | head
Exit: 0
Stages: 0 0
Output:
            "test_train.py::test_a_child_that_never_says_so_is_held_until_it_exits",
            "test_train.py::test_a_parent_that_fails_while_waiting_stops_the_child",
            "test_train.py::test_a_handed_off_close_frees_the_lock_after_its_close_commit",
            "test_train.py::test_a_read_after_a_child_is_gits",
            "test_land.py::test_a_pinned_sdlc_call_stops_the_own_script_handoff",
            "test_land.py::test_a_change_whose_ship_wants_a_new_flag_lands_through_the_factory",
            "test_land.py::test_resolve_needs_onto_or_continue",
            "test_land.py::test_in_process_sdlc_answers_as_the_script_does",
            "test_factory_seed.py::test_seed_runs_through_the_cli_for_one_id_or_several",
            "test_factory_seed.py::test_open_seed_writes_the_approved_intent",
            "test_factory_spike.py::test_spike_check_holds_the_pool_and_writes_no_record",
            "test_factory_spike.py::test_spike_runs_only_git_and_sdlc",
            "test_factory_spike.py::test_spike_runs_through_the_cli",
        }
    )

    # The module-level caches a fresh process starts empty, emptied before each call: `(module,
    # name)`, where the module is `sdlc`, `factory`, or one `sdlc` binds by that attribute (`retro`).
    49:    spec = importlib.util.spec_from_file_location("sdlc_under_test", SDLC_PY)
    55:sdlc = _load()

### Call 25

Command:
    sed -n 1,70p tests/test_sdlc.py; grep -n "cmd_base(" tests/*.py | head -5; grep -n "def test_.*base.*\b" tests/test_sdlc.py | head -20
Exit: 0
Stages: 0 0
Output:
    1225:def test_status_marks_a_stale_base_and_check_ignores_it(
    1270:def test_base_is_current_when_main_hasnt_moved(tmp_path: Path, capsys) -> None:
    1279:def test_base_fast_forwards_and_carries_uncommitted_edits(tmp_path: Path, capsys) -> None:
    1298:def test_base_refuses_when_main_touched_a_file_the_work_did(tmp_path: Path, capsys) -> None:
    1310:def test_base_rebases_a_clean_branch_with_commits(tmp_path: Path, capsys) -> None:
    1323:def test_base_says_which_refusals_resolve_can_take_on(tmp_path: Path, capsys) -> None:
    1437:def test_resolve_skips_a_commit_the_base_already_holds(tmp_path: Path, capsys) -> None:
    1570:def test_resolve_refusal_names_what_blocks_the_rebase(tmp_path: Path, capsys, monkeypatch) -> None:
    1591:def test_base_follows_a_trunk_that_isnt_main(tmp_path: Path, capsys) -> None:
    1626:def test_context_takes_its_base_from_the_main_checkout(tmp_path: Path, capsys) -> None:
    1641:def test_base_refuses_without_a_base_branch(tmp_path: Path, capsys) -> None:
    1652:def test_base_aborts_a_conflicting_rebase(tmp_path: Path, capsys) -> None:
    1667:def test_base_refuses_commits_plus_uncommitted_work(tmp_path: Path, capsys) -> None:
    1681:def test_base_keeps_the_higher_counter(tmp_path: Path, capsys, theirs: str, kept: int) -> None:
    1693:def test_base_puts_the_counter_back_when_it_refuses(tmp_path: Path, capsys) -> None:
    1704:def test_base_carries_a_factory_run_intact(tmp_path: Path, capsys) -> None:
    1726:def test_base_undo_puts_the_branch_back(tmp_path: Path, capsys) -> None:
    1919:def test_context_refuses_without_the_base(tmp_path: Path, capsys) -> None:
    2686:def test_close_skips_what_the_base_holds_word_for_word_and_refuses_what_it_holds_otherwise():
    3509:def test_held_by_rebase_walks_the_change_trees_once(tmp_path: Path, monkeypatch) -> None:

### Call 26

Command:
    sed -n 1180,1300p tests/test_sdlc.py
Exit: 0
Output:
        tree = _opened(root)
        (tree / "README.md").write_text("our edit\n", encoding="utf-8")
        (tree / "new.txt").write_text("new\n", encoding="utf-8")
        _commit_on_main(root, "other.txt", "theirs\n")
        main_sha, main_status = _git(root, "rev-parse", "main"), _git(root, "status", "--porcelain")

        code, out = _base(tree, "001", capsys)
        assert code == 0 and out["action"] == "fast-forwarded" and out["behind"] == 1, out
        assert _git(tree, "rev-parse", "HEAD") == main_sha == out["to"]
        assert (tree / "README.md").read_text(encoding="utf-8") == "our edit\n"
        assert (tree / "new.txt").read_text(encoding="utf-8") == "new\n"
        assert (tree / "other.txt").read_text(encoding="utf-8") == "theirs\n"
        assert _git(root, "rev-parse", "main") == main_sha
        assert _git(root, "status", "--porcelain") == main_status
        assert _base(tree, "001", capsys)[1]["action"] == "current"


    def test_base_refuses_when_main_touched_a_file_the_work_did(tmp_path: Path, capsys) -> None:
        root = _repo(tmp_path)
        tree = _opened(root)

### Call 27

Command:
    grep -n "^def _repo\b\|^def _git\b" -A25 tests/test_sdlc.py | head -60
Exit: 0
Stages: 0 0
Output:
    752-    (root / "README.md").write_text("a repo\n", encoding="utf-8", newline="\n")
    753-    if trunk != "main":
    754-        (root / ".sdlc").mkdir(exist_ok=True)
    755-        (root / ".sdlc" / "config.toml").write_text(
    756-            f'[git]\nbase = "{trunk}"\n', "utf-8", newline="\n"
    757-        )
    758-    _git(root, "init", "-q", "-b", trunk)
    759-    _git(root, "add", "-A")
    760-    _git(root, "commit", "-q", "-m", "init")
    761-    return root
    762-
    763-
    764-def _sibling(root: Path, name: str) -> Path:
    765-    tree = root.parent / name
    766-    _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
    767-    return tree
    768-
    769-
    770-def test_next_id_reads_the_main_checkout_from_a_worktree(tmp_path: Path) -> None:
    771-    """A worktree reading only its own work/ would hand out a number the main checkout already

### Call 28

Command:
    grep -n "killpg\|start_new_session\|TimeoutExpired\|def _sh\b\|def _sh(" scripts/sdlc.py scripts/closing.py | head -30
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py:1389:def _sh(command: str) -> list[str]:
    scripts/sdlc.py:3832:    except subprocess.TimeoutExpired as e:
    scripts/sdlc.py:4777:        except subprocess.TimeoutExpired as e:
    scripts/sdlc.py:6424:            except subprocess.TimeoutExpired as e:
    scripts/sdlc.py:6874:    except (OSError, subprocess.TimeoutExpired):
    scripts/sdlc.py:7015:    """End a timed-out scope and everything it started (325 R8): its process group, by `killpg`
    scripts/sdlc.py:7032:            os.killpg(proc.pid, signal.SIGKILL)
    scripts/sdlc.py:7037:    except subprocess.TimeoutExpired:
    scripts/sdlc.py:7053:    return {"start_new_session": True}
    scripts/sdlc.py:7064:    except subprocess.TimeoutExpired as e:
    scripts/sdlc.py:7096:    except subprocess.TimeoutExpired:
    scripts/sdlc.py:11245:    except subprocess.TimeoutExpired:
    scripts/sdlc.py:17065:    except (OSError, subprocess.TimeoutExpired) as e:
    scripts/closing.py:2057:    except subprocess.TimeoutExpired as e:
    scripts/closing.py:2065:    """What a timed-out run captured, as text: `TimeoutExpired` holds bytes whatever the text
    scripts/closing.py:2085:    except subprocess.TimeoutExpired:

### Call 29

Command:
    sed -n 7005,7110p scripts/sdlc.py; sed -n 2040,2095p scripts/closing.py
Exit: 0
Output:
        try:
            ran = subprocess.run(
                sdlc._sh(c.wipe["command"]), cwd=c.main, capture_output=True, encoding="utf-8",
                errors="replace", timeout=CLEANUP_TIMEOUT, stdin=subprocess.DEVNULL,
                env=sdlc.host_env(),
            )  # fmt: skip
            if ran.returncode != 0:
                said = (ran.stderr.strip() or ran.stdout.strip())[-500:] or "no output"
                err = f"exited {ran.returncode}: {said}"
        except subprocess.TimeoutExpired:
            err = f"timed out after {CLEANUP_TIMEOUT}s"
        except OSError as e:
            err = f"didn't run: {e}"
        if err:
            c.report["cleanup_failed"] = err
        else:
            c.report["done"].append("cleanup")


    def _reaches(main: Path, branch: str, start: str | None = None) -> dict | None:

### Call 30

Command:
    grep -rn "_ask_remote\|_read_base\|_move_base" tests/ | head -20; grep -rn "remote\", \"add\"\|remote add" tests/*.py | wc -l
Exit: 0
Stages: 0 0
Output:
    tests/test_release_pull_request.py:1095:    "approved": (closing, "_move_base"),
    tests/test_modules.py:106:    "_ask_remote",
    tests/test_modules.py:1858:    ("closing.py", "_ask_remote"): ["{'GIT_TERMINAL_PROMPT': '0', **(env or {})}"],
    tests/test_modules.py:1905:    ("closing.py", "_ask_remote"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0', **(env or {})})"],
    tests/test_modules.py:1915:GIT_READERS = {"_ask_remote", "_sort_fixups", "_holds", "_read_commit", "_git_said"}  # 533
    tests/test_modules.py:1978:    ("closing.py", "_ask_remote"): [
    tests/test_modules.py:1982:    ("closing.py", "_read_fixups"): [("_ask_remote", "apart"), ("_sort_fixups", "apart")],
    tests/test_pull_request.py:2612:    ask = sdlc.closing._ask_remote
    tests/test_pull_request.py:2620:        m.setattr(sdlc.closing, "_ask_remote", broken)
    tests/test_checkout.py:125:    monkeypatch.setattr(closing, "_ask_remote", lambda *a: done)
          41

### Call 31

Command:
    sed -n 1840,2000p tests/test_modules.py; sed -n 1085,1110p tests/test_release_pull_request.py; sed -n 2605,2625p tests/test_pull_request.py
Exit: 0
Output:
        """533 R5: its tip read and its commits not, a teammate's fixup may be what is there: the
        refusal is git's reason, never a rewrite, with no command that would force it away."""
        root = _repo(tmp_path)
        _, branch = _proposed(root, capsys, monkeypatch)
        _fixup(_teammate(tmp_path, remote), branch, {"fix.txt": "x\n"}, "Fix it")
        before = _held(root, remote, branch)
        ask = sdlc.closing._ask_remote

        def broken(main, *args, **more):
            if args[0] == "fetch" and f"refs/heads/{branch}" in args:
                return subprocess.CompletedProcess(args, 128, "", "fatal: the line dropped\n")
            return ask(main, *args, **more)

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, "_ask_remote", broken)
            code, out = _close(root, "001", capsys, monkeypatch, check_only=check_only)
        said = " ".join(out["refusals"])
        assert code == 1 and f"couldn't fetch {branch} from origin: fatal: the line dropped" in said, (
            out
        )

### Call 32

Command:
    sed -n 2000,2090p tests/test_modules.py; sed -n 120,130p tests/test_checkout.py
Exit: 0
Output:
                        if isinstance(n, ast.Assign)
                        and [ast.unparse(t) for t in n.targets] == [var]
                        and isinstance(n.value, ast.Dict)
                    ]
                    if var in params:
                        ok = fn.name in GIT_FORWARDERS | {"_git_env"} and not stores
                    else:
                        ok = len(stores) == 1 and bound and bound[0] in GIT_OVERRIDES.get(key, [])
                    if not ok or len(uses) - len(stores) != given:
    )
    def test_the_change_is_named_as_everywhere(tmp_path, monkeypatch, ident, held, found) -> None:
        """R5: the number is matched by value, never as a prefix, among the remote's branches."""
        listed = "".join(f"{'a' * 40}\trefs/heads/{name}\n" for name in held)
        done = subprocess.CompletedProcess([], 0, listed, "")
        monkeypatch.setattr(closing, "_ask_remote", lambda *a: done)
        names, why = sdlc._remote_branches(tmp_path, "origin", ident)
        assert (names, why) == (found, None)


    # ---------------------------------------------------------------- what it refuses

### Call 33

Command:
    sed -n 1740,1845p tests/test_modules.py
Exit: 0
Output:
                found += 1
                if not _given_git_env(call):
                    wrong.append(where)
                env = next((k.value for k in call.keywords if k.arg == "env"), None)
                if env is not None and "os.environ" in ast.unparse(env):
                    environ.append(where)
            tree = _tree(path)
            for top in tree.body:
                for fn in top.body if isinstance(top, ast.ClassDef) else [top]:
                    for node in ast.walk(fn):
                        if _git_argv(node) and (node.lineno, node.col_offset) not in argvs:
                            stray.append(f"{path.name}:{node.lineno}")
                        if isinstance(node, ast.Constant) and node.value == "--no-verify":
                            skips.append((path.name, getattr(fn, "name", "<module>")))
        assert not wrong, f"these start git without git_env(): {wrong}"
        assert not environ, f"these give git os.environ: {environ}"
        assert not stray, f"a git argv not run where it is written: {stray}"
        assert exempt == GIT_EXEMPT, exempt
        assert found >= GIT_CHILDREN_FLOOR, f"only {found} git children found"
        assert skips == [("sdlc.py", "cmd_resolve")] * 2, skips

### Call 34

Command:
    grep -n '"fetch"\|"pull"\|"ls-remote"\|"push"' plugins/factory/scripts/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:1322:    ("archive", "target"), ("archive", "command"), ("git", "push"), ("git", "land"),

### Call 35

Command:
    sed -n 8134,8160p scripts/sdlc.py; sed -n 1270,1290p scripts/sdlc.py; sed -n 10856,10870p scripts/sdlc.py; grep -n "def _main_lock" -A30 scripts/closing.py | head -40
Exit: 0
Stages: 0 0
Output:
    192-            yield
    193-        finally:
    194-            depth[key] -= 1
    195-        return
    196-    lock.parent.mkdir(parents=True, exist_ok=True)
    197-    fd = os.open(lock, os.O_RDWR | os.O_CREAT, 0o644)
    198-    try:
    199-        _lock(fd)
    200-        depth[key] = 1
    201-        try:
    202-            yield
    203-        finally:
    204-            depth[key] = 0
    205-            _unlock(fd)
    206-    finally:
    207-        os.close(fd)
    208-
    209-
    210-def _inherit_lock(home: Path, held: str | None, release: str | None = None) -> bool:
    211-    """The hold a parent process passed down: with `held` naming this repo's lock file (the

### Call 36

Command:
    grep -n "^def git_env" -A25 scripts/sdlc.py; grep -n "^import\|^from\|^sdlc\b\|^factory\b\|_load\|closing" tests/test_autopilot.py | head -20
Exit: 0
Stages: 0 0
Output:
    1472-    """`root`'s git common dir, absolute, the one place this script asks git for it; None outside
    1473-    git. Kept in `_COMMON_DIRS` once read."""
    1474-    key = root.resolve()
    10:from __future__ import annotations
    12:import hashlib
    13:import json
    14:import os
    15:import re
    16:import shlex
    17:import subprocess
    18:from pathlib import Path
    20:import in_process
    21:import pytest
    22:from factory_helpers import (
    35:from train_driver import fake_claude
    1386:        '[review]\nsensitive = ["scripts/closing.py"]\nirreversible = ["db/*.sql"]\n',
    1391:    assert cfg["guards"] == [".sdlc/SDLC.md", ".sdlc/REVIEW.md", "db/*.sql", "scripts/closing.py"]
    1420:import contextlib  # noqa: E402
    1421:import io  # noqa: E402
    1422:import threading  # noqa: E402

### Call 37

Command:
    sed -n 22,60p tests/test_autopilot.py; grep -n "^def \|^SDLC\b\|^sdlc =\|^factory =" tests/factory_helpers.py | head -40
Exit: 0
Stages: 0 0
Output:
    251:def _verdicts(root, capsys, head=None) -> dict:
    258:def _record(root, capsys, head: str) -> tuple[int, dict]:
    262:def _head(root: Path) -> str:
    272:def _touch(root: Path, path: str) -> None:
    277:def _report(root: Path, n: int, text: str) -> None:
    287:def _from_main(tmp_path: Path, stage: str = "design") -> tuple[Path, Path]:
    302:def _on_main(root: Path, factory_toml: str) -> None:
    312:def _on_base(root: Path, factory_toml: str) -> None:
    325:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    337:def _gate(root, capsys) -> tuple[int, dict]:
    341:def _fixed(root: Path, n: int = 1) -> None:
    351:def _step(root: Path) -> Path:
    355:def _fields(root: Path) -> dict:
    369:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    379:def _restart(root, capsys, words: str | None = None) -> tuple[int, dict]:
    389:def _commit_on_main(root: Path, name: str, text: str) -> None:
    395:def _files(folder: Path) -> dict[str, bytes]:
    418:def _tier1_run(
    433:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
    490:def _answered_round(root: Path, capsys, monkeypatch, *paths: str) -> Path:

### Call 38

Command:
    grep -n "land_deploy\|^DEPLOY_RECORD" scripts/sdlc.py | head -10; grep -n "deploy" tests/test_sdlc.py | head -10
Exit: 0
Stages: 1 0
Output:
    308:        "land_deploy": None,
    309:        # The exits of `land_deploy` that hand the rest to the person (516): recorded `waiting`,
    311:        "land_deploy_handover": [],
    740:            elif (section, key) == ("commands", "land_deploy_handover"):
    5813:# the command, and `stopped`, `waiting` for an exit `[commands] land_deploy_handover` lists (516),
    5816:DEPLOY_RECORD = "sdlc-deploy.json"

### Call 39

Command:
    echo "SDLC_CPUS=$SDLC_CPUS"; uv run --group dev pytest tests/test_base_pull.py -q -x -n 4 2>&1 | tail -20; uv run --group dev pytest tests/test_base_pull.py -q -n 4 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_base_pull.py::test_a_pull_that_cant_move_the_base_leaves_it_and_says_why[uncommitted]
    FAILED tests/test_base_pull.py::test_base_pulls_before_it_brings_the_branch_up
    FAILED tests/test_base_pull.py::test_a_pull_that_cant_move_the_base_leaves_it_and_says_why[fetch fails]
    FAILED tests/test_base_pull.py::test_a_pull_that_cant_move_the_base_leaves_it_and_says_why[no base there]
    FAILED tests/test_base_pull.py::test_a_pull_that_cant_move_the_base_leaves_it_and_says_why[diverged]
    FAILED tests/test_base_pull.py::test_a_current_base_says_nothing_from_new - K...
    FAILED tests/test_base_pull.py::test_a_pull_that_cant_move_the_base_leaves_it_and_says_why[untracked in the way]
    FAILED tests/test_base_pull.py::test_an_ahead_base_is_left_and_counted - subp...
    FAILED tests/test_base_pull.py::test_a_fetch_past_its_time_is_left_with_a_note
    FAILED tests/test_base_pull.py::test_the_pull_fetches_outside_the_main_lock
    FAILED tests/test_base_pull.py::test_new_pulls_only_the_base_it_branches_from
    FAILED tests/test_base_pull.py::test_the_own_repo_pulls_what_runs_nothing - A...
    FAILED tests/test_base_pull.py::test_the_own_repo_leaves_new_code_for_the_person
    FAILED tests/test_base_pull.py::test_a_pull_runs_no_deploy - AssertionError: ...
    FAILED tests/test_base_pull.py::test_the_pull_line_is_read_as_new_writes_it
    FAILED tests/test_base_pull.py::test_new_prints_the_pull_in_one_line[pulled]
    FAILED tests/test_base_pull.py::test_new_prints_the_pull_in_one_line[ahead]
    FAILED tests/test_base_pull.py::test_new_prints_the_pull_in_one_line[left] - ...
    FAILED tests/test_base_pull.py::test_a_github_remote_in_a_test_is_refused_at_once
    25 failed, 1 passed in 1.93s

### Call 40

Command:
    grep -n "^closing\b\|^closing =" scripts/sdlc.py; grep -n "closing\.[a-z_]*(" scripts/sdlc.py | head -5
Exit: 0
Stages: 0 0
Output:
    11862:closing = _load_closing()
    3154:                closing.setdefault(n, []).append(f"{rec['id']}-{rec['slug']}")
    3155:    for n, names in sorted(closing.items()):
    3384:    with closing._main_lock(home):
    3434:    """`new`'s one line for `closing.pull_base()`'s report, or None for none to print."""
    3497:        pull = closing.pull_base(home, cfg)

### Call 41

Command:
    uv run --group dev pytest tests/test_base_pull.py -q 2>&1 | tail -30
Exit: 0
Stages: 1 0
Output:
    >       assert factory.PULL_LINE_RE.match(lines[0]), lines
                   ^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_under_test' has no attribute 'PULL_LINE_RE'

    tests/test_base_pull.py:351: AttributeError
    _________________ test_the_pull_line_is_read_as_new_writes_it __________________

        def test_the_pull_line_is_read_as_new_writes_it() -> None:
            """R15: `factory.PULL_LINE_RE` is a copy of `sdlc.PULL_LINE_RE`, pinned."""
    >       assert factory.PULL_LINE_RE.pattern == sdlc.PULL_LINE_RE.pattern
                   ^^^^^^^^^^^^^^^^^^^^
    E       AttributeError: module 'factory_under_test' has no attribute 'PULL_LINE_RE'

    tests/test_base_pull.py:356: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_base_pull.py::test_new_prints_the_pull_in_one_line[pulled]
    FAILED tests/test_base_pull.py::test_new_prints_the_pull_in_one_line[ahead]
    FAILED tests/test_base_pull.py::test_new_prints_the_pull_in_one_line[left] - ...
    FAILED tests/test_base_pull.py::test_the_pull_line_is_read_as_new_writes_it
    4 failed, 22 passed in 7.81s

### Call 42

Command:
    grep -n "def test.*fresh" tests/test_factory_gate.py | head; sed -n 1700,1765p tests/test_factory_gate.py
Exit: 0
Output:
            if args[0] == "base":
                return 1, {"action": "refused", "resolvable": True, "reason": "a conflict"}, ""
            if "--abort" in args:
                return 1, {"state": "refused", "reason": "no rebase to abort"}, ""
            return 1, {"state": "conflict", "conflicted": ["README.md"], "undo": "the undo"}, ""

        monkeypatch.setattr(factory, "_sdlc", stand)
        state, undo, why = factory.fresh_branch(tree, tree.name, "main")
        assert (state, undo) == ("refused", None) and why.startswith(f"{said}: left as it was"), why
        assert "resolve --abort refused (no rebase to abort): undo: the undo" in why


    def test_fresh_refuses_without_its_own_sdlc(tmp_path, capsys, monkeypatch) -> None:
        """101 R5: no `sdlc.py` of the factory's version, and nothing moves."""
        root = _change(tmp_path, 2, "design")
        _main_moves(root, "one.txt")
        monkeypatch.setattr(factory, "sdlc_path", lambda *a: (None, "no sdlc 9.9 beside this factory"))
        head = _git(root, "rev-parse", "HEAD")
        code, out = _run(capsys, factory.cmd_fresh, root, "008")
        assert (code, out["state"]) == (1, "refused") and "no sdlc 9.9" in out["refusals"][0], out

### Call 43

Command:
    sed -n 1600,1660p tests/test_factory_gate.py
Exit: 0
Output:
        root, tree = _behind(tmp_path)
        folder = tree / ".sdlc" / "work" / tree.name
        _commit_on_main(root, "one.txt", "1\n")
        _commit_on_main(root, "two.txt", "2\n")
        before, files = _git(tree, "rev-parse", "HEAD"), _files(folder)
        code, out = _run(capsys, factory.cmd_fresh, tree, "001")
        assert (code, out["state"], out["behind"]) == (0, "fast-forwarded", 2), out
        assert _git(tree, "rev-parse", "HEAD") == _git(root, "rev-parse", "main")
        assert before.startswith(out["from"]) and out["head"] == _git(tree, "rev-parse", "--short",
                                                                      "HEAD")  # fmt: skip
        assert f"reset --keep {before}" in out["undo"] and out["refusals"] == []
        assert _files(folder) == files, "the change's folder, as it was"
        _no_stash_or_merge(root)
        code, out = _run(capsys, factory.cmd_fresh, tree, "001")
        assert (code, out["state"], out["behind"]) == (0, "current", 0), out


    def test_fresh_holds_a_run_that_stopped_part_way(tmp_path, capsys, monkeypatch) -> None:
        """101 R3: at `stage: build` its rounds were gated and reviewed on the base they had, so
        nothing moves, and `sdlc.py` isn't run at all."""

### Call 44

Command:
    grep -n "^def _commit_on_main" -A6 tests/factory_helpers.py; grep -n "def test_open_seed" tests/test_factory_seed.py | head -20
Exit: 0
Stages: 0 0
Output:
    394-
    395-def _files(folder: Path) -> dict[str, bytes]:
    875:def test_open_seed_writes_the_approved_intent(tmp_path, capsys, monkeypatch) -> None:
    914:def test_open_seed_refuses_a_draft_changed_since_shown(tmp_path, capsys, monkeypatch) -> None:
    933:def test_open_seed_refuses_a_seed_taken_since_shown(tmp_path, capsys, monkeypatch) -> None:
    1004:def test_open_seed_carries_no_session_rows_it_couldnt_vouch(tmp_path, capsys, monkeypatch) -> None:
    1028:def test_open_seed_reports_head_and_removes_the_seed_folder_last(
    1056:def test_open_seed_rerun_never_runs_new_twice(tmp_path, capsys, monkeypatch) -> None:
    1117:def test_open_seed_carries_a_seeds_spike_rows_once(tmp_path, capsys, monkeypatch) -> None:
    1185:def test_open_seed_writes_a_group_on_idea_fixes_and_closes(
    1205:def test_open_seed_leaves_the_taken_issue_off_closes(
    1232:def test_open_seed_refuses_a_setup_or_group_changed_since_shown(
    1256:def test_open_seed_refuses_a_group_member_taken_since_shown(tmp_path, capsys, monkeypatch) -> None:
    1367:def test_open_seed_refuses_under_autopilot(tmp_path, capsys, monkeypatch) -> None:
    1751:def test_open_seed_says_why_a_seed_is_no_longer_open(tmp_path, capsys) -> None:
    2093:def test_open_seed_refuses_a_nit_beyond_the_group_claimed_since_start(
    2360:def test_open_seed_refuses_notes_changed_since_shown(tmp_path, capsys, case) -> None:
    2395:def test_open_seed_moves_the_notes_to_the_worktree(tmp_path, capsys, monkeypatch) -> None:
    2509:def test_open_seed_removes_the_filed_notes(tmp_path, capsys, monkeypatch, case) -> None:
    2554:def test_open_seed_never_writes_the_notes_through_a_link(tmp_path, capsys) -> None:

### Call 45

Command:
    sed -n 1028,1060p tests/test_factory_seed.py; grep -n "^def _seeded\|^def _opened\|^def _started\|^def _approved\|^def _host\b\|^def _seed_host" tests/test_factory_seed.py | head
Exit: 0
Stages: 0 0
Output:
        )
        code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
        assert code == 0, out
        tree, change = _change_of(root, out["change"])
        assert out["head"] == _git(tree, "rev-parse", "--short", "HEAD")
        assert out["issue"] is None and out["sync"] is not None
        assert factory.recorded_closes(change) == ["[12, 15]"]
        assert order[-3:] == ["new", "sync", "rm"], order
        assert not folder.exists()


    @needs_uv
    def test_open_seed_rerun_never_runs_new_twice(tmp_path, capsys, monkeypatch) -> None:
        """R11: a stop after `new` leaves `opened`; a rerun skips `new` and finishes the opening."""
        root, folder = _opened(tmp_path, capsys, monkeypatch, 2)
        news = []
        real_sdlc, real_seeded = factory._sdlc, factory.seeded_intent
    101:def _host(tmp_path: Path, config: str = "") -> Path:
    408:def _seeded(
    854:def _opened(

### Call 46

Command:
    sed -n 101,125p tests/test_factory_seed.py; sed -n 854,875p tests/test_factory_seed.py; grep -n "^FILED\|^from\|^import" tests/test_factory_seed.py | head
Exit: 0
Stages: 0 0
Output:
    def _change_of(root: Path, name: str) -> tuple[Path, Path]:
        tree = next(p for p, b in factory.worktrees(root) if b == name)
        return tree, tree / ".sdlc" / "work" / name


    @needs_uv
    @pytest.mark.real_processes
    def test_open_seed_writes_the_approved_intent(tmp_path, capsys, monkeypatch) -> None:
    13:from __future__ import annotations
    15:import hashlib
    16:import json
    17:import re
    18:import subprocess
    19:import sys
    20:from datetime import date
    21:from pathlib import Path
    23:import in_process
    24:import orphans

### Call 47

Command:
    grep -n "def test.*bring\|def test.*behind\|def test.*far" tests/test_train.py | head -20
Exit: 0
Stages: 0 0
Output:
    10076:def test_begin_names_the_checks_still_to_run_after_the_bring_up(tmp_path, capsys) -> None:
    10121:def test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing(
    10202:def test_an_ejected_brought_up_change_offers_its_bring_up_undo(tmp_path, capsys) -> None:

### Call 48

Command:
    sed -n 10060,10125p tests/test_train.py; sed -n 10200,10250p tests/test_train.py
Exit: 0
Output:
        assert factory.read_train(root) is None


    @needs_uv
    def test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """635 R11 (nit 2026-12-27-24): when `fresh` refuses every far-behind change, no train begins
        and each refusal names its change, the reason, and the bring-up's way on, the one text
        `_record_left_out()` writes too."""
        root = _repo(tmp_path)
        _behind_one(root)
        trees = [_ready(root, slug, {f"{slug}.txt": f"{slug}\n"}) for slug in ("aa", "bb")]
        _move(root, 1)
        monkeypatch.setattr(
            factory, "fresh_branch", lambda tree, name, base: ("refused", None, "it is dirty")
        )
        code, out = _begun(root, capsys, *trees)
        assert code == 1 and factory.read_train(root) is None, out
        for tree, said in zip(trees, out["refusals"], strict=True):

### Call 49

Command:
    grep -n "^def _repo\b\|^def _ready\b\|^def _begun\b\|^def _move\b\|^def _behind_one\b\|^def _checked_behind\b" -A22 tests/test_train.py | head -150
Exit: 0
Stages: 0 0
Output:
    10057-    at `[land] behind = 1`, so `--begin` brings it up and the build its `PASS` named is gone."""
    10058-    _behind_one(root)
    10059-    tree = _ready(root, "aa", {"README.md": "mine\ntwo\nthree\n"})
    10060-    _checks(tree, ("It reads", "grep -q mine README.md"))
    10061-    return tree
    10062-
    10063-
    10064-def _passed(capsys, tree: Path) -> None:
    10065-    code, out = _run(capsys, factory.cmd_accept, tree, tree.name.split("-")[0])
    10066-    assert code == 0 and out.get("verdict", "PASS") == "PASS", out
    10067-    assert factory.landing._accept_state(tree, _folder(tree)) == "PASS"
    10068-
    10069-
    10070-def _main_edits_readme(root: Path, line: str = "three, said main") -> None:
    10071-    (root / "README.md").write_text(f"one\ntwo\n{line}\n", encoding="utf-8", newline="\n")
    10072-    _git(root, "commit", "-q", "-am", "main edits README")
    10073-
    10074-
    10075-@needs_uv
    10076-def test_begin_names_the_checks_still_to_run_after_the_bring_up(tmp_path, capsys) -> None:

### Call 50

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_bring_up_that_pulled_begins_on_the_pulled_tip tests/test_factory_seed.py::test_open_seed_reports_the_pull_new_made tests/test_factory_seed.py::test_open_seed_reports_no_pull_without_a_remote tests/test_factory_gate.py::test_fresh_reports_the_base_it_pulled 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'a0d68273826c...32f570796ec5a' == 'b65d06eca2d8...8e18025e8b580'
    E
    E         - b65d06eca2d8e6b3310f51daef58e18025e8b580
    E         + a0d68273826c0fa75cc0a5dd6a232f570796ec5a
    E       KeyError: 'pull'
    E       KeyError: 'pull'
    E       KeyError: 'pull'
    4 failed in 2.49s

### Call 51

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''def fresh_branch(root: Path, name: str, base: str | None) -> tuple[str, str | None, str | None]:
        """`fresh`'s move of change `name`'s branch onto `base` in its worktree `root`, whatever its
        stage: `sdlc.py base`, and `sdlc.py resolve` when `base` refuses on a conflict it can take on,
        a real conflict aborted (`resolve --abort`), no agent run. Its state (`current`,
        `fast-forwarded`, `rebased` or `resolved`), the undo, and why it didn't move, or None. A real
        conflict aborted cleanly is `conflict`, its words naming the files and nothing of who settles
        it: `cmd_fresh()` before a run leaves it for the person, and the landing train's begin keeps a
        far-behind change for its first stack, where the landing agent resolves it (415, 580). Every
        other refusal, an abort that failed included (the worktree left mid-rebase), is `refused`."""
        _, based, said = _sdlc(["base", name], root)
        action = (based or {}).get("action")
        if based is None:
            return "refused", None, f"sdlc.py base didn't run: {said.strip()[-500:]}"
        if action in ("current", "fast-forwarded", "rebased"):
            return action, based.get("undo"), None
        reason = str(based.get("reason") or said).strip()
        if not based.get("resolvable"):
            return "refused", None, f"sdlc.py base refused: {reason[-500:]}"
        _, resolved, said = _sdlc(["resolve", name], root)
        state = (resolved or {}).get("state")
        if state in ("clean", "current"):
            return "resolved", resolved.get("undo"), None
        if state != "conflict":
            why = (resolved or {}).get("reason") or said
            return "refused", None, f"sdlc.py resolve refused: {str(why).strip()[-500:]}"
        files = ", ".join(resolved.get("conflicted") or [])
        said_of = f"{name} conflicts with {base or 'the base branch'} in {files}"
        _, aborted, said = _sdlc(["resolve", name, "--abort"], root)
        if (aborted or {}).get("state") == "aborted":
            return "conflict", None, said_of
        why = str((aborted or {}).get("reason") or said).strip()[-300:]
        undo = resolved.get("undo")
        way = f"{said_of}{FRESH_FOR_THE_PERSON}; resolve --abort refused ({why}): undo: {undo}"
        return "refused", None, way
    '''
    new = '''def fresh_branch(
        root: Path, name: str, base: str | None
    ) -> tuple[str, str | None, str | None, dict | None]:
        """`fresh`'s move of change `name`'s branch onto `base` in its worktree `root`, whatever its
        stage: `sdlc.py base`, and `sdlc.py resolve` when `base` refuses on a conflict it can take on,
        a real conflict aborted (`resolve --abort`), no agent run. Its state (`current`,
        `fast-forwarded`, `rebased` or `resolved`), the undo, why it didn't move, or None, and the
        pull of the local base from the remote's those commands made first (681): `resolve`'s when it
        ran, else `base`'s, or None. A real
        conflict aborted cleanly is `conflict`, its words naming the files and nothing of who settles
        it: `cmd_fresh()` before a run leaves it for the person, and the landing train's begin keeps a
        far-behind change for its first stack, where the landing agent resolves it (415, 580). Every
        other refusal, an abort that failed included (the worktree left mid-rebase), is `refused`."""
        _, based, said = _sdlc(["base", name], root)
        action = (based or {}).get("action")
        if based is None:
            return "refused", None, f"sdlc.py base didn't run: {said.strip()[-500:]}", None
        pull = based.get("pull")
        if action in ("current", "fast-forwarded", "rebased"):
            return action, based.get("undo"), None, pull
        reason = str(based.get("reason") or said).strip()
        if not based.get("resolvable"):
            return "refused", None, f"sdlc.py base refused: {reason[-500:]}", pull
        _, resolved, said = _sdlc(["resolve", name], root)
        pull = (resolved or {}).get("pull") or pull
        state = (resolved or {}).get("state")
        if state in ("clean", "current"):
            return "resolved", resolved.get("undo"), None, pull
        if state != "conflict":
            why = (resolved or {}).get("reason") or said
            return "refused", None, f"sdlc.py resolve refused: {str(why).strip()[-500:]}", pull
        files = ", ".join(resolved.get("conflicted") or [])
        said_of = f"{name} conflicts with {base or 'the base branch'} in {files}"
        _, aborted, said = _sdlc(["resolve", name, "--abort"], root)
        if (aborted or {}).get("state") == "aborted":
            return "conflict", None, said_of, pull
        why = str((aborted or {}).get("reason") or said).strip()[-300:]
        undo = resolved.get("undo")
        way = f"{said_of}{FRESH_FOR_THE_PERSON}; resolve --abort refused ({why}): undo: {undo}"
        return "refused", None, way, pull
    '''
    assert s.count(old) == 1
    s = s.replace(old, new)
    old2 = '''    state, undo, why = fresh_branch(root, folder.name, out["base"])
        if why:
            return refuse(why + (FRESH_FOR_THE_PERSON if state == "conflict" else ""))
        out.update(state=state, undo=undo)'''
    new2 = '''    state, undo, why, out["pull"] = fresh_branch(root, folder.name, out["base"])
        if why:
            return refuse(why + (FRESH_FOR_THE_PERSON if state == "conflict" else ""))
        out.update(state=state, undo=undo)'''
    assert s.count(old2) == 1
    s = s.replace(old2, new2)
    old3 = '''    out: dict = {"change": None, "state": "refused", **behind_base(root), "from": None}
        out.update(head=None, undo=None, refusals=[])'''
    new3 = '''    out: dict = {"change": None, "state": "refused", **behind_base(root), "from": None}
        out.update(head=None, undo=None, pull=None, refusals=[])'''
    assert s.count(old3) == 1
    s = s.replace(old3, new3)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 52

Command:
    grep -n "setup command shown run once\|    `sdlc.py new` makes the change (its worktree" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    zsh: command not found: sdlc.py

### Call 53

Command:
    grep -n 'makes the change (its worktree' plugins/factory/scripts/factory.py; sed -n 15318,15322p plugins/factory/scripts/factory.py
Exit: 0
Output:
    15319:    `sdlc.py new` makes the change (its worktree, branch and,
        (`beyond_refusals()`, 412), the two reading `sdlc.py nits` once between them (423). Then
        `sdlc.py new` makes the change (its worktree, branch and,
        with GitHub numbering, its issue), `opened` records its name in the seed folder at once, so a
        rerun after a stop never runs `new` twice, and the rest follows, each step safe to repeat: the
        setup

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    old = '''    # Each far-behind change's undo is in the state before its branch moves (422).
        brought, refused, kept = _bring_up_behind(main, cfg, state, moving, base)
    '''
    new = '''    # Each far-behind change's undo is in the state before its branch moves (422).
        brought, refused, kept, pulls = _bring_up_behind(main, cfg, state, moving, base)
        # A bring-up's `base` may have pulled the base forward (681): the train begins on that tip.
        tip = factory._git(main, "rev-parse", f"refs/heads/{base}") or tip
        state["base_tip"] = state["expected"] = tip
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''        out["to_resolve"] = [{"change": n, "reason": why} for n, why in kept.items()]
    '''
    new = '''        out["to_resolve"] = [{"change": n, "reason": why} for n, why in kept.items()]
        if pulls:
            out["pull"] = pulls
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''def _bring_up_behind(
        main: Path, cfg: dict, state: dict, picked: list[dict], base: str
    ) -> tuple[dict[str, str], dict[str, str], dict[str, str]]:'''
    new = '''def _bring_up_behind(
        main: Path, cfg: dict, state: dict, picked: list[dict], base: str
    ) -> tuple[dict[str, str], dict[str, str], dict[str, str], list[dict]]:'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    use; each move then records `fresh`'s own state and undo, written again (422). Three dicts:
        `fresh`'s state by change; why by change for one left out, every refusal but a conflict; and
        why by change for one kept (580), whose conflict git can't settle, aborted and left as it was,
        its move recorded as never made: its first stack meets the conflict, where the landing agent
        resolves it and the landing round reviews it again. No agent runs here."""'''
    new = '''    use; each move then records `fresh`'s own state and undo, written again (422). Three dicts:
        `fresh`'s state by change; why by change for one left out, every refusal but a conflict; and
        why by change for one kept (580), whose conflict git can't settle, aborted and left as it was,
        its move recorded as never made: its first stack meets the conflict, where the landing agent
        resolves it and the landing round reviews it again. Then each pull of the base its `base`
        made that moved it or carried a why (681), in order. No agent runs here."""'''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''    brought, left, kept = {}, {}, {}
        for r in due:
            moved = state["changes"][r["change"]]["moved"]
            done, undo, why = factory.fresh_branch(Path(r["worktree"]), r["change"], base)
    '''
    new = '''    brought, left, kept, pulls = {}, {}, {}, []
        for r in due:
            moved = state["changes"][r["change"]]["moved"]
            done, undo, why, pull = factory.fresh_branch(Path(r["worktree"]), r["change"], base)
            if pull and (pull["state"] == "pulled" or pull.get("why")):
                pulls.append({"change": r["change"], **pull})
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    old = '''        write_train(main, state)
        return brought, left, kept
    '''
    new = '''        write_train(main, state)
        return brought, left, kept, pulls
    '''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    EOF
    grep -n "_bring_up_behind(" plugins/factory/scripts/*.py tests/*.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:1257:# on the base before its first stack (`_bring_up_behind()`), said in its signal and the question;
    plugins/factory/scripts/landing.py:1686:    before its first stack (`_bring_up_behind()`, 415). With `probe`, the base branch's
    plugins/factory/scripts/train.py:764:    (`landing.cases_unseen()`, 632 R6), each far-behind one brought up (`_bring_up_behind()`), and
    plugins/factory/scripts/train.py:914:    brought, refused, kept, pulls = _bring_up_behind(main, cfg, state, moving, base)
    plugins/factory/scripts/train.py:1015:def _bring_up_behind(
    tests/test_train.py:10319:        L._bring_up_behind(tmp_path, {"land": {"behind": 1}}, state, picked, "main")

### Call 55

Command:
    sed -n 15316,15324p plugins/factory/scripts/factory.py; sed -n 10280,10330p tests/test_train.py; sed -n 230,242p tests/test_train_lifecycle.py; sed -n 5698,5720p tests/test_land.py; sed -n 5760,5770p tests/test_land.py; sed -n 5800,5820p tests/test_land.py
Exit: 0
Output:
        which can't put back a change with no landing commit before its move, names that undo."""
        L = factory.train
        root = _repo(tmp_path)
        tree = _ready(root, "stale", "stale's one")
        _behind_by(root, 25, start=1)  # main touches nothing the work does, so `reset --keep` can
        head = _git(tree, "rev-parse", "HEAD")
        moving = factory.fresh_branch

        def killed(*args, **kwargs):
            moving(*args, **kwargs)
            raise KeyboardInterrupt("killed after the move")

        monkeypatch.setattr(factory, "fresh_branch", killed)
        with pytest.raises(KeyboardInterrupt):
            L.cmd_train(root, begin=["001"], by="person")
        capsys.readouterr()
        assert _git(tree, "rev-parse", "HEAD") == _git(root, "rev-parse", "main"), "it moved"
        moved = factory.read_train(root)["changes"][tree.name]["moved"]
        assert moved["from"] == head, moved
        assert moved["undo"] == f"git -C {tree} reset --keep {head}", moved

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    edits = {
     "tests/test_train_lifecycle.py": [(
      '''                    ("stacked", None, None) if name == NEXT else (way, None, "it didn't move")''',
      '''                    ("stacked", None, None, None) if name == NEXT
                        else (way, None, "it didn't move", None)''')],
     "tests/test_train.py": [(
      '''        factory, "fresh_branch", lambda tree, name, base: ("refused", None, "it is dirty")''',
      '''        factory, "fresh_branch", lambda tree, name, base: ("refused", None, "it is dirty", None)''')],
     "tests/test_land.py": [
      ('''            state, undo, why = factory.fresh_branch(tmp_path, "001-stale", "main")''',
       '''            state, undo, why, _ = factory.fresh_branch(tmp_path, "001-stale", "main")'''),
      ('''        ("refused", None, why) if name == stale.name else ("current", None, None)''',
       '''        ("refused", None, why, None) if name == stale.name else ("current", None, None, None)'''),
      ('''    monkeypatch.setattr(factory, "fresh_branch", lambda *a, **k: ("refused", None, why))''',
       '''    monkeypatch.setattr(factory, "fresh_branch", lambda *a, **k: ("refused", None, why, None))'''),
     ],
     "tests/test_factory_gate.py": [
      ('''    assert factory.fresh_branch(tree, tree.name, "main") == ("conflict", None, said)''',
       '''    assert factory.fresh_branch(tree, tree.name, "main") == ("conflict", None, said, None)'''),
      ('''    state, undo, why = factory.fresh_branch(tree, tree.name, "main")''',
       '''    state, undo, why, _ = factory.fresh_branch(tree, tree.name, "main")'''),
     ],
     "plugins/factory/scripts/factory.py": [(
      '''    `sdlc.py new` makes the change (its worktree, branch and,
        with GitHub numbering, its issue; its line for the base it pulled first, 681, is `pull`, read
        by `PULL_LINE_RE`, null on a rerun past it), `opened` records its name in the seed folder at once, so a
        rerun after a stop never runs `new` twice,''',
      '''    `sdlc.py new` makes the change (its worktree, branch and,
        with GitHub numbering, its issue; its line for the base it pulled first, 681, is `pull`, read
        by `PULL_LINE_RE`, null on a rerun past it), `opened` records its name in the seed folder at
        once, so a rerun after a stop never runs `new` twice,''')],
    }
    for f, pairs in edits.items():
        p = Path(f); s = p.read_text()
        for o, n in pairs:
            assert s.count(o) == 1, (f, o)
            s = s.replace(o, n)
        p.write_text(s)
    EOF
    uv run --group dev ruff format --check scripts plugins tests 2>&1 | tail -5; uv run --group dev ruff check scripts plugins tests 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    309 files already formatted
    15323 |     setup
    15324 |     command shown run once (`_run_setup()`, the `setup` marker written first, so a rerun never
          |

    Found 1 error.
    [This command modified 5 files you've previously read: tests/test_land.py, tests/test_factory_gate.py, tests/test_train_lifecycle.py, plugins/factory/scripts/factory.py, tests/test_train.py. Call Read before editing.]

### Call 57

Command:
    uv run --group dev ruff check scripts plugins tests 2>&1 | head -12
Exit: 0
Stages: 1 0
Output:
    E501 Line too long (109 > 100)
         --> plugins/factory/scripts/factory.py:15322:101
          |
    15320 |     with GitHub numbering, its issue; its line for the base it pulled first, 681, is `pull`, read
    15321 |     by `PULL_LINE_RE`, null on a rerun past it), `opened` records its name in the seed folder at
    15322 |     once, so a rerun after a stop never runs `new` twice, and the rest follows, each step safe to repeat: the
          |                                                                                                     ^^^^^^^^^
    15323 |     setup
    15324 |     command shown run once (`_run_setup()`, the `setup` marker written first, so a rerun never
          |

    Found 1 error.

### Call 58

Command:
    uv run --group dev ruff check scripts plugins tests 2>&1 | tail -2; uv run --group dev pytest -q tests/test_base_pull.py tests/test_train.py::test_a_bring_up_that_pulled_begins_on_the_pulled_tip tests/test_factory_seed.py::test_open_seed_reports_the_pull_new_made tests/test_factory_seed.py::test_open_seed_reports_no_pull_without_a_remote tests/test_factory_gate.py::test_fresh_reports_the_base_it_pulled 2>&1 | grep -E "^E |passed|failed" | head -20
Exit: 0
Stages: 0 0 0
Output:
    Found 1 error.
    30 passed in 10.50s

### Call 59

Command:
    uv run --group dev ruff check scripts plugins tests 2>&1 | head -10
Exit: 0
Stages: 1 0
Output:
    E501 Line too long (112 > 100)
         --> plugins/factory/scripts/factory.py:15323:101
          |
    15321 |     by `PULL_LINE_RE`, null on a rerun past it), `opened` records its name in the seed folder at
    15322 |     once, so a rerun after a stop never runs `new` twice, and the rest follows, each step safe to
    15323 |     repeat: the setup command shown run once (`_run_setup()`, the `setup` marker written first, so a rerun never
          |                                                                                                     ^^^^^^^^^^^^
    15324 |     runs it again; a failure reported, never a stop), the approved intent written
    15325 |     (`seeded_intent()`, the group on `idea:`, `fixes:` and `closes:`), a Tier 2's spec draft moved
          |

### Call 60

Command:
    uv run --group dev ruff check scripts plugins tests 2>&1 | tail -2; uv run --group dev ruff format --check scripts plugins tests | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    309 files already formatted

### Call 61

Command:
    sed -n 120,200p tests/test_resolve.py; grep -n "^def test" tests/test_resolve.py
Exit: 0
Output:
        assert _git(trees["001"], "rev-parse", "HEAD") == _git(root, "rev-parse", "main")

        control = _run(trees["002"], "base", "002")
        assert control.returncode == 1 and _json(control)["resolvable"] is True, control.stdout


    def test_a_conflict_in_a_non_ascii_path_is_resolved(tmp_path: Path) -> None:
        """149 R14 (bug 2026-11-18-73): a conflicted file whose name holds non-ASCII characters is
        listed as it is, never git's quoted form, and `--continue` stages it by that name and goes
        on."""
        root = tmp_path / "host"
        name = "docs/café.md"
        _write(root / name, "one\ntwo\nthree\n")
        _write(root / ".gitignore", ".claude/worktrees/\n")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
    78:def test_a_conflict_with_the_base_is_resolved_shipped_and_closed(tmp_path: Path) -> None:
    146:def test_an_inbox_commit_on_the_base_never_stops_an_open_change_s_rebase(tmp_path: Path) -> None:
    190:def test_a_conflict_in_a_non_ascii_path_is_resolved(tmp_path: Path) -> None:

### Call 62

Command:
    cat >> tests/test_resolve.py <<'EOF'


    def test_resolve_pulls_at_its_start_alone(tmp_path: Path, capsys, monkeypatch) -> None:
        """681 R3: `resolve` pulls the base from the remote at its start, and never on `--continue`
        or `--abort`."""
        from factory_helpers import sdlc

        root, bare, mate = tmp_path / "host", tmp_path / "origin.git", tmp_path / "mate"
        _write(root / "README.md", "one\ntwo\nthree\n")
        _write(root / ".gitignore", ".claude/worktrees/\n")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        _git(tmp_path, "init", "-q", "--bare", "-b", "main", str(bare))
        _git(root, "remote", "add", "origin", str(bare))
        _git(root, "push", "-q", "origin", "main")
        assert sdlc.cmd_new(root, "thing", 1, None, worktree=True) == 0
        tree = root / ".claude" / "worktrees" / "001-thing"
        _write(tree / "README.md", "one, as the change says\ntwo\nthree\n")
        _git(tmp_path, "clone", "-q", str(bare), str(mate))
        _write(mate / "README.md", "one, as the remote says\ntwo\nthree\n")
        _git(mate, "commit", "-q", "-am", "the remote moves")
        _git(mate, "push", "-q", "origin", "main")
        fetched, ask = [], sdlc.closing._ask_remote

        def spy(main, *args, **more):
            fetched.append(args[0])
            return ask(main, *args, **more)

        monkeypatch.setattr(sdlc.closing, "_ask_remote", spy)

        def resolve(mode: str) -> dict:
            capsys.readouterr()
            sdlc.cmd_resolve(tree, "001", mode)
            return json.loads(capsys.readouterr().out)

        started = resolve("start")
        assert started["state"] == "conflict" and started["pull"]["state"] == "pulled", started
        assert fetched == ["fetch"]
        fetched.clear()
        assert resolve("abort")["state"] == "aborted" and fetched == []
        assert resolve("start")["state"] == "conflict" and fetched == ["fetch"]
        fetched.clear()
        _write(tree / "README.md", "one, as both say\ntwo\nthree\n")
        assert resolve("continue")["state"] == "clean" and fetched == []
    EOF
    uv run --group dev pytest -q tests/test_resolve.py -k pulls_at_its_start 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 3 deselected in 1.02s

### Call 63

Command:
    uv run --group dev pytest -q tests/test_modules.py 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -30
Exit: 0
Stages: 1 0 0
Output:
    E         Use -v to get more diff
    _________________ test_each_override_is_passed_where_it_is_set _________________
        def test_each_override_is_passed_where_it_is_set() -> None:
            or another dict fails here. A name passed is either the function's parameter (a wrapper in
            where it is passed, so nothing empties or edits it between."""
            passed, loose = {}, []
                    key, rows = (path.name, fn.name), _passed(fn)
                    passed[key] = sorted((name, ast.unparse(env)) for name, env in rows)
    >       assert passed == {k: sorted(v) for k, v in GIT_PASSED.items()}, passed
    E       AssertionError: {('closing.py', '_push'): [('git_env', "{'GIT_TERMINAL_PROMPT': '0'}"), ('run', "sdlc.git_env({'GIT_TERMINAL_PROMPT': ...'), ('_git_said', 'env'), ('_git_said', 'env'), ('_git_said', 'env'), ('_holds', 'env'), ('_rea
    E       assert {('closing.py... 'env')], ...} == {('sdlc.py', ...over)')], ...}
    E
    E         Omitting 32 identical items, use -vv to show
    E         Differing items:
    E         {('closing.py', '_ask_remote'): [('git_env', "{'GIT_TERMINAL_PROMPT': '0', **(env or {})}"), ('git_env', "{'GIT_TERMINAL_PROMPT': '0', **(env or {})}"), ('run', "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0', **(env or {})})")]} != {('
    E         Use -v to get more diff
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]
    FAILED tests/test_modules.py::test_each_git_call_keeps_its_overrides - Assert...
    FAILED tests/test_modules.py::test_each_override_is_passed_where_it_is_set - ...
    3 failed, 208 passed in 7.41s

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py"); s = p.read_text()
    pairs = [
    ('''    "_ask_remote",
        "proposed_entry",
        "adopt_proposal",
    }''',
    '''    "_ask_remote",
        "proposed_entry",
        "adopt_proposal",
        # 681: the pull of the base from the remote's, which `new`, `base` and `resolve` make first.
        "pull_base",
    }'''),
    ('''    # 527: a pull request's own reads and its one push, and its `Close` commit made off any index.
        ("closing.py", "_ask_remote"): ["{'GIT_TERMINAL_PROMPT': '0', **(env or {})}"],''',
    '''    # 527: a pull request's own reads and its one push, and its `Close` commit made off any index;
        # 681: the second, a read bounded in time.
        ("closing.py", "_ask_remote"): ["{'GIT_TERMINAL_PROMPT': '0', **(env or {})}"] * 2,'''),
    ('''    ("closing.py", "_ask_remote"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0', **(env or {})})"],''',
    '''    ("closing.py", "_ask_remote"): ["sdlc.git_env({'GIT_TERMINAL_PROMPT': '0', **(env or {})})"]
        * 2,'''),
    ('''    ("closing.py", "_ask_remote"): [
            ("git_env", "{'GIT_TERMINAL_PROMPT': '0', **(env or {})}"),
            ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0', **(env or {})})"),
        ],''',
    '''    ("closing.py", "_ask_remote"): [
            ("git_env", "{'GIT_TERMINAL_PROMPT': '0', **(env or {})}"),
            ("run", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0', **(env or {})})"),
            # 681: the read bounded in time, its git in a process group of its own.
            ("git_env", "{'GIT_TERMINAL_PROMPT': '0', **(env or {})}"),
            ("Popen", "sdlc.git_env({'GIT_TERMINAL_PROMPT': '0', **(env or {})})"),
        ],'''),
    ('''        if name == "run":
                # Only a git call with overrides''',
    '''        if name in ("run", "Popen"):
                # Only a git call with overrides'''),
    ]
    for o, n in pairs:
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py 2>&1 | grep -E "^E  |passed|failed|^FAILED" | head -20
Exit: 0
Stages: 0 0 0
Output:
    211 passed in 7.14s

### Call 65

Command:
    grep -n "^CLOSING_PY\|^FACTORY_PY\|^ROOT\b\|^ROOT =" tests/test_modules.py | head; cat >> tests/test_modules.py <<'EOF'


    def _reached_from(path: Path, entry: str) -> dict[str, ast.AST]:
        """`entry` and every function of the file at `path` it calls, however deep, by name."""
        defined = _functions(_tree(path))
        found, todo = {}, [entry]
        while todo:
            name = todo.pop()
            if name in found or name not in defined:
                continue
            found[name] = defined[name]
            todo += [n for n in _named(defined[name]) if n in defined]
        return found


    def test_pull_base_never_forces() -> None:
        """681 R11: the pull's one write to the base is `merge --ff-only`: no reset, force,
        `update-ref`, rebase or stash in `pull_base()` or anything it calls in `closing.py`, and no
        `merge` without `--ff-only` beside it."""
        reached = _reached_from(CLOSING_PY, "pull_base")
        assert {"pull_base", "_fetch_base", "_ff_base", "_ask_remote"} <= set(reached), reached
        banned = {"reset", "--force", "-f", "update-ref", "rebase", "stash", "--hard"}
        wrong = []
        for name, fn in reached.items():
            for call in (n for n in ast.walk(fn) if isinstance(n, ast.Call)):
                words = {
                    n.value for n in ast.walk(call)
                    if isinstance(n, ast.Constant) and isinstance(n.value, str)
                }  # fmt: skip
                if hit := words & banned:
                    wrong.append(f"{name}: {sorted(hit)}")
                if "merge" in words and "--ff-only" not in words:
                    wrong.append(f"{name}: a merge without --ff-only")
        assert not wrong, wrong


    NETWORK_GIT = {"fetch", "pull", "ls-remote", "push", "clone"}


    def test_the_factory_makes_no_network_git_call() -> None:
        """681 R16: the factory reaches the remote only through `sdlc.py`'s commands: no git call in
        `plugins/factory/scripts/`, an argv list or a `_git`-like helper's arguments, names a verb
        that reaches the network."""
        found = []
        for path in sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")):
            for call in (n for n in ast.walk(_tree(path)) if isinstance(n, ast.Call)):
                name = getattr(call.func, "id", None) or getattr(call.func, "attr", None) or ""
                first = call.args[0] if call.args else None
                argv = first.elts if first is not None and _git_argv(first) else None
                if argv is None and "git" not in name.lower():
                    continue
                words = {
                    n.value for n in [*(argv or []), *call.args]
                    if isinstance(n, ast.Constant) and isinstance(n.value, str)
                }  # fmt: skip
                if hit := words & NETWORK_GIT:
                    found.append(f"{path.name}:{call.lineno} {sorted(hit)}")
        assert not found, f"the factory reaches the network itself: {found}"
    EOF
    uv run --group dev pytest -q tests/test_modules.py -k "never_forces or no_network" 2>&1 | grep -E "^E  |passed|failed" | head
Exit: 0
Stages: 0 0 0
Output:
    23:ROOT = Path(__file__).resolve().parents[1]
    25:CLOSING_PY = ROOT / "scripts" / "closing.py"
    33:FACTORY_PY = ROOT / "plugins" / "factory" / "scripts" / "factory.py"
    2 passed, 211 deselected in 0.57s

### Call 66

Command:
    cat >> tests/test_autopilot.py <<'EOF'


    def test_running_code_covers_what_autopilot_watches() -> None:
        """681 R12: the pull holds back every path autopilot's `code_digests()` hashes, so a pull at
        its unattended `new` never ends its run: each `SDLC_OWN` entry is in `RUNNING_CODE`, and
        `plugins/factory/` holds every `FACTORY_OWN` one."""
        running = sdlc.closing.RUNNING_CODE
        assert set(ap.SDLC_OWN) <= set(running), running
        assert "plugins/factory/" in running
        assert all(f"plugins/factory/{own}".startswith("plugins/factory/") for own in ap.FACTORY_OWN)
    EOF
    uv run --group dev pytest -q tests/test_autopilot.py -k running_code_covers 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed, 194 deselected in 0.23s

### Call 67

Command:
    grep -n "^FACTORY_ROOT" plugins/factory/scripts/factory.py
Exit: 0
Output:
    161:FACTORY_ROOT = Path(__file__).resolve().parents[1]

### Call 68

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k running_code_covers 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed, 194 deselected in 0.23s

### Call 69

Command:
    git grep -n -i "\bten\b.*WAIT\|the ten above\|Writes before a WAIT\|\bTen, each\|ten named\|ten writes\|ten exceptions" -- ':!.sdlc/work' | head -20
Exit: 0
Stages: 0 0
Output:
    AGENTS.md:131:**Writes before a WAIT.** Ten, each a named exception to confirm-before-writing whose docstring
    AGENTS.md:282:with no WAIT outside the ten above, since each is state like the main lock, not an artifact, and
    tests/test_factory_seed.py:1670:    """R16: AGENTS.md names the seed draft folder among the writes before a WAIT, and the factory

### Call 70

Command:
    sed -n 129,145p AGENTS.md; git grep -n -i "writes before\|before its WAIT\|before a WAIT\|exceptions to confirm" -- docs README.md plugins/factory/README.md skills guide .sdlc/*.md | head -20
Exit: 0
Stages: 0 0
Output:
    **Writes before a WAIT.** Ten, each a named exception to confirm-before-writing whose docstring
    says why it decides nothing the yes hasn't seen: ship's `base` and `resolve`, which move only the
    change's own branch and print the undo (`cmd_base()`, `cmd_resolve()`), and the factory's `fresh`,
    those two before a run (`cmd_fresh()`); ship's `findings.md`, which decides nothing;
    `/sdlc:bug`'s `UPSTREAM_INPUT` (`scripts/upstream.py`); `/sdlc:review-pr`'s workspace,
    `REVIEW_DIR` (`scripts/pull_review.py`); the factory's seed path,
    `/sdlc-factory:build <register id> …`, whose drafts wait in `.sdlc/reports/seeds/<lead>/` until
    `open-seed` runs after the yes (`cmd_seed()`, `cmd_open_seed()`); `start --for build`'s spent hold
    (`cmd_start()`, `spend_hold()`); autopilot's ranking, `RANKING_FILE` (`preview()`,
    `begin_ranking()`); and `/sdlc-factory:spike`'s throwaway checkout of the base branch, its branch
    and its ignored state in `.sdlc/reports/spikes/<id>/`, removed on every way out, a no included,
    while the notes its question approves wait for the yes (`cmd_spike()`). Never a stash (the stack
    is shared across worktrees), and never a merge of `main` into the branch, which close would put on
    `main`'s first-parent line, where `closed_changes()` walks.

    docs/CONTRIBUTING.md:439:The gate never runs a model, so it can't see a skill that writes before its WAIT or words a
    docs/REFERENCE.md:2100:ship writes before it asks, since it holds no decision and the next run rewrites it. Each finding
    skills/ship/SKILL.md:72:skill makes before its WAIT, without asking (with a conflict's resolution and Step 3's
    skills/ship/SKILL.md:240:`Disposition:` lines, and the `By:` line a branch file names on its reviewer's. This is one of the writes beside `base` and `resolve` this skill makes before its WAIT, by a

### Call 71

Command:
    sed -n 280,287p AGENTS.md
Exit: 0
Output:
    (`scripts/updates.py`'s docstring). Its cache (`UPDATE_CACHE`), the base branch's CI reading
    (`CI_CACHE`, `scripts/ci_reading.py`), each proposed change's pull request as GitHub has it
    (`PR_CACHE`, `scripts/pr_reading.py`), ship's marker of the step a ship by hand is at, holding its
    review rounds (`SHIP_MARKER`, `shipping_of()`), the issues register's reading (`REGISTER_CACHE`,
    558) and the retrospective's test times reading (`TESTS_READING`, 674) are the six writes made
    with no WAIT outside the ten above, since each is state like the main lock, not an artifact, and
    dirties no checkout; on a deep diff a round also keeps each path's content as an unreferenced
    blob (`hash-object -w`), which `git gc` prunes. The factory makes one more, `land-check

### Call 72

Command:
    sed -n 1658,1690p tests/test_factory_seed.py; git grep -n "The base branch" docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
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

    WAITS = "2026-12-04-40"
    BOTH = "2026-12-04-41"
    docs/REFERENCE.md:313:### The base branch: `[git] base`

### Call 73

Command:
    sed -n 313,350p docs/REFERENCE.md
Exit: 0
Output:
    as an option (one starting with `-`) or that `git check-ref-format --branch` doesn't give back
    unchanged. A refused value is never replaced by the detected one: `config` warns, and every
    command that needs the base branch refuses, until it is fixed. `/sdlc:setup` writes `base` when
    the branch it detects isn't `main`, so a later change to `origin/HEAD` can't move it, and asks for
    it when nothing is detected.

    **`git.attribution`** is the host's answer to whether a session's commits and pull requests name
    the agent (the harness's `Co-Authored-By:` line and "Generated with" footer; the commits
    `sdlc.py` makes carry only `Sdlc-*` trailers either way). It has no default:

    - **Unset:** nothing is written, and `/sdlc:setup` asks, on a first setup or a later one, proposing
      no answer. `readiness` reports `attribution: missing`, not chosen.
    - **`false`:** setup merges `"attribution": {"commit": "", "pr": "", "sessionUrl": false}` into
      `.claude/settings.json`, beside the allow rules: the object form, since Claude Code before
      v2.1.281 rejects `"attribution": false` and skips the whole file. `readiness` gives that object
      as `attribution.merge` until the file holds it, and warns when `.claude/settings.local.json` sets
      another, which wins over the shared file. `/sdlc:ship` leaves the lines out of its commit too.
      Setup's record notes the object, and `/sdlc:uninstall` removes it only when it is still exactly
      that.
    - **`true`:** the harness's own lines, and nothing written.

### Call 74

Command:
    sed -n 60,90p skills/ship/SKILL.md; grep -n "Step 5\|sdlc.py.*new\b\|new \"\${\|  created\|worktree_setup" skills/intent/SKILL.md | head -20
Exit: 0
Stages: 0 0
Output:
    **`.sdlc/work/` in this skill is `work.dir` from `config`**: this checkout's. The change's folder,
    `.sdlc/work/NNN-slug/`, is part of the diff and of the commit: the review reads the artifacts alongside
    the code they describe, and `/sdlc:close` takes the folder off `main` once the change lands.

    Read `.sdlc/work/NNN-slug/intent.md` and, if Tier 2, `spec.md` — you're about to check the diff against
    them.

    Then everything else this skill looks up about the change, in one call that writes nothing:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py preflight <NNN> --shipping
    19:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py new *)'
    75:Step 5 moves to the change for its spec. The intent is committed and the notes never are, so carry
    223:…` or `# inferred: …`. The comment is for the reader of the draft; the line written in Step 5 is
    263:with this title and this intent, in a new worktree…`. The issue shows the intent once Step 5 syncs it, and is
    303:## Step 5 — Create it
    305:For a batch, `batch.md`'s Step 5 runs this step once a change, in `order`.
    314:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py new <slug> --tier <N> --title "<title>" --worktree --seed <lead id>
    324:`commands.worktree_setup`, run it from the **main checkout** next, in a subshell, `(<command>)`,

### Call 75

Command:
    sed -n 303,335p skills/intent/SKILL.md
Exit: 0
Output:
    `--seed` names the seed the change takes, by its register id, the first of several (the first id
    its `idea:` or `fixes:` line will hold); leave it out for a change from no seed. With the register on GitHub issues, an idea's or a bug's own issue
    becomes the change's, one someone filed included, whose number then stays off `closes:`.

    It prints the folder's path, the worktree's and the main checkout's, and the issue's URL when it
    opened one, or took the seed's. If it refuses because GitHub can't be reached, stop and say so: it never falls back to
    a local number, which could later collide with an issue's. If `config` named a
    `commands.worktree_setup`, run it from the **main checkout** next, in a subshell, `(<command>)`,
    with `{worktree}` replaced by the worktree's path and `{main}` by the main checkout's — a
    worktree lacks every gitignored thing the repo's tools need, and that command is the repo's own
    account of what those are. The subshell keeps a `cd` in it from moving this session into the
    worktree before `EnterWorktree` does, which would leave close nothing to exit. With none
    configured, skip it and say so.

    Then move **this session** into the worktree, so the human never has to start another. Unless the
    answer was `yes, for the factory`: then the session stays in the checkout it started in, where
    the factory's supervisor runs, and every step below writes to the paths `new` printed, as it
    always does, never to a path `config` named from here. Otherwise, `EnterWorktree` with `path` set to the worktree path `new` printed. If
    the tool isn't available or refuses, carry on from here and say so in Step 6, which then names

### Call 76

Command:
    grep -n "fresh" plugins/factory/skills/build/SKILL.md | head -20
Exit: 0
Stages: 0 0
Output:
    14:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh *)'
    129:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
    136:the run's yes. **If `fresh` refuses, show its refusal and stop.** Keep `fresh`'s `head`, not
    149:intent says, `Write` the notes to `start`'s `notes.path` after `fresh` and before the spec-writer
    180:the path and line count of the `notes` its writer was given; and what `fresh` did, its state,

### Call 77

Command:
    sed -n 124,140p plugins/factory/skills/build/SKILL.md; sed -n 176,184p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    ```

    It is a write before this skill's WAIT, by a named exception to confirm-before-writing, as ship's
    `base` is: it moves only the change's own branch, never stashes, merges the base or forces, and
    prints the command that undoes it. A conflict git can't settle is refused, naming its files: the
    person resolves it with `/sdlc:ship` from the worktree, or `sdlc.py resolve`, never an agent before
    the run's yes. **If `fresh` refuses, show its refusal and stop.** Keep `fresh`'s `head`, not
    `start`'s: it is the `--head` every `verdicts` is given, and a run stops when `HEAD` moves.

    ## Step 1 — Show it


    `spec.md` is not written yet: the draft is only in `runs/`, an uncommitted run record.

    Then show, after the change's own words: the spec draft and its questions, when there is one, with
    the path and line count of the `notes` its writer was given; and what `fresh` did, its state,
    `from` → `head` and its `undo`, or, when it `held`, that the run resumes `<behind>` (`behind`)
    commits behind `<base>`. Then the run, as `start`'s `preview` prints it, and what that leaves out:
    its `mode`, and `ui`'s `serve` and `paths` when set. Say that it writes the code and this change's
    folder, and commits nothing.

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md"); s = p.read_text()
    o1 = '''`base` is: it moves only the change's own branch, never stashes, merges the base or forces, and
    prints the command that undoes it. A conflict'''
    n1 = '''`base` is: it moves only the change's own branch, never stashes, merges the base or forces, and
    prints the command that undoes it. First `sdlc.py base` pulls the local base from the remote's,
    only forward, only to what the remote holds, and `fresh` reports it as `pull`. A conflict'''
    o2 = '''`from` → `head` and its `undo`, or, when it `held`, that the run resumes'''
    n2 = '''`from` → `head` and its `undo`, beside its `pull` when that isn't `current` (`pulled` with its
    `commits`, or `ahead` or `left` with its `why`), or, when it `held`, that the run resumes'''
    for o, n in ((o1, n1), (o2, n2)):
        assert s.count(o) == 1; s = s.replace(o, n)
    p.write_text(s)
    EOF
    git diff --stat
Exit: 0
Output:
     AGENTS.md                             |   9 ++-
     docs/REFERENCE.md                     |  17 ++++
     plugins/factory/scripts/factory.py    |  48 +++++++-----
     plugins/factory/scripts/train.py      |  20 +++--
     plugins/factory/skills/build/SKILL.md |   6 +-
     scripts/closing.py                    | 143 ++++++++++++++++++++++++++++++----
     scripts/sdlc.py                       |  45 ++++++++++-
     skills/intent/SKILL.md                |   3 +-
     skills/ship/SKILL.md                  |  10 ++-
     tests/conftest.py                     |   6 +-
     tests/test_autopilot.py               |  11 +++
     tests/test_factory_gate.py            |  25 +++++-
     tests/test_factory_seed.py            |  27 +++++++
     tests/test_land.py                    |   6 +-
     tests/test_modules.py                 |  73 ++++++++++++++++-
     tests/test_resolve.py                 |  45 +++++++++++
     tests/test_train.py                   |  26 ++++++-
     tests/test_train_lifecycle.py         |   3 +-
     18 files changed, 460 insertions(+), 63 deletions(-)

### Call 79

Command:
    sed -n 8524,8534p scripts/sdlc.py
Exit: 0
Output:
        command that undoes it. First it pulls the local base branch from the remote's
        (`closing.pull_base()`, 681, reported as `pull`): the local base moves only forward, only to
        what the remote already holds, from a clean main checkout that has it out; a teammate's
        landing it brings in is the remote's, never deployed from here. A branch with no commits of
        its own, the usual case at ship and always after a factory run, fast-forwards, and git carries the uncommitted work or refuses to
        overwrite it. One with commits rebases, from a clean tree only, and a conflict is aborted.
        Never a stash: the stack is shared with every worktree. Never a merge of the base into the
        branch: close would put it on the base's first-parent line, which `closed_changes()` walks.

        A conflict it refuses is `resolvable` when `resolve` can take it on: ship then resolves it
        (`cmd_resolve()`) rather than stopping. The factory's landing reads the same refusal and

### Call 80

Command:
    sed -n 74,84p skills/ship/SKILL.md
Exit: 0
Output:
    uncommitted work, or a rebase of the branch's own commits from a clean tree. First it pulls the
    local base from the remote's, only forward, only to what the remote holds, only from a clean main
    checkout that has the base out. `--shipping`, here and
    on each script step below, marks the step for the board and `status`: state in the git common dir,
    like the CI cache, never in a checkout, and not one of those writes. Its `pull`: `pulled`, one
    line with `commits`; `ahead` or `left`, its `why` (and `command`) in one line, and carry on;
    `current`, or none, needs no mention. Its `action`: `current` needs no mention. `fast-forwarded` or `rebased`:
    say so, with `behind` (the commits that came in) and the `undo` line, and carry on. **`refused`, `resolvable: true`: resolve
    it now, by `conflict.md`;** otherwise **stop,** with its `reason`. Never stash, merge or reset.

    **`.sdlc/work/` in this skill is `work.dir` from `config`**: this checkout's. The change's folder,

### Call 81

Command:
    sed -n 8520,8540p scripts/sdlc.py
Exit: 0
Output:
        One of the writes a skill makes before its WAIT, by a named exception (004's spec): it moves
        the change's own local branch onto the base, only when nothing conflicts, and prints the
        command that undoes it. First it pulls the local base branch from the remote's
        (`closing.pull_base()`, 681, reported as `pull`): the local base moves only forward, only to
        what the remote already holds, from a clean main checkout that has it out; a teammate's
        landing it brings in is the remote's, never deployed from here. A branch with no commits of
        its own, the usual case at ship and always after a factory run, fast-forwards, and git carries
        the uncommitted work or refuses to overwrite it. One with commits rebases, from a clean tree
        only, and a conflict is aborted. Never a stash: the stack is shared with every worktree. Never
        a merge of the base into the branch: close would put it on the base's first-parent line,
        which `closed_changes()` walks.

        A conflict it refuses is `resolvable` when `resolve` can take it on: ship then resolves it
        (`cmd_resolve()`) rather than stopping. The factory's landing reads the same refusal and
        resolves with its own `factory.py resolve`, so `base` never resolves anything itself."""
        trees = [(t, b) for t, b in worktrees(root) if DIR_RE.match(b)]
        if ident is None:
            here = _git(root, "branch", "--show-current") or ""
            ident = here if DIR_RE.match(here) else None

### Call 82

Command:
    sed -n '/^```sh/,/^```$/p' .sdlc/work/681-early-stages-start-from-the-remote-base/checks.md | sed '1d;$d' > /tmp/681check.sh && sh -e /tmp/681check.sh; echo "exit $?"; git status --short | head
Exit: 0
Stages: 0 0
Output:
    exit 0
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/intent/SKILL.md
     M skills/ship/SKILL.md
     M tests/conftest.py

### Call 83

Command:
    git grep -n "brought_up\|to_resolve" -- '*.md' | grep -v "^.sdlc/work" | head; git grep -n "setup_ok\|\"sync\"\|\`sync\`.*\`setup\`" -- '*.md' | grep -v "^.sdlc/work" | head; git grep -n "resolvable" -- 'docs/*.md' 'README.md' 'plugins/factory/README.md' | head; git grep -n "fresh.*\`state\`\|\`fresh\`.*head" -- '*.md' | grep -v "^.sdlc/work" | head
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/skills/land/SKILL.md:240:Its `brought_up` names each far-behind change it brought up to date, `to_resolve` each kept for
    plugins/factory/skills/build/seed.md:126:(`setup_ok` false) with its exit and output, then carry on; a failed `sync` and any `notes_failed`
    plugins/factory/skills/build/SKILL.md:137:the run's yes. **If `fresh` refuses, show its refusal and stop.** Keep `fresh`'s `head`, not

### Call 84

Command:
    sed -n 236,246p plugins/factory/skills/land/SKILL.md; sed -n 118,130p plugins/factory/skills/build/seed.md
Exit: 0
Output:
    Its `brought_up` names each far-behind change it brought up to date, `to_resolve` each kept for
    its first stack's landing agent, and `left_out` each refused otherwise, ejected (a change whose
    skills' cases gave a result the question never showed among them, its way on
    `/sdlc-factory:land <NNN>`): say each in a line, with why.

    Its `accept` names each change whose acceptance checks are still to run before its commit, read on
    its tree as it now stands, after the bring-up: for each, in order, its acceptance checks through
    **For a seed, first open the change** the yes approved, with `run_in_background`, since the repo's
    `commands.worktree_setup`, which it runs when the question named it, can take minutes:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
    ```

    When it refuses, show the refusal and stop. Otherwise show the setup's result, and a failed one
    (`setup_ok` false) with its exit and output, then carry on; a failed `sync` and any `notes_failed`
    are reported, not a stop either. A stop part way is finished by running it again. From here the
    change is `<NNN>`, `change`'s number: carry on with `SKILL.md`'s Step 3, from its spec draft's
    `write-spec`, as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s
    `head` as every `verdicts`'s `--head`, and with the yes's words, if any, written into the change's

### Call 85

Command:
    python3 - <<'EOF'
    from pathlib import Path
    for f, o, n in [
     ("plugins/factory/skills/land/SKILL.md",
      '''`/sdlc-factory:land <NNN>`): say each in a line, with why.
    ''',
      '''`/sdlc-factory:land <NNN>`): say each in a line, with why. Its `pull` lists each bring-up's
    pull of the base from the remote's that moved it or couldn't: say each in a line, its `why` with it;
    the train begins on the base as pulled.
    '''),
     ("plugins/factory/skills/build/seed.md",
      '''are reported, not a stop either. A stop part way''',
      '''are reported, not a stop either; its `pull`, when set, is `new`'s line for the base it pulled
    from the remote's first: relay it. A stop part way'''),
    ]:
        p = Path(f); s = p.read_text(); assert s.count(o) == 1, f; p.write_text(s.replace(o, n))
    EOF
    git diff plugins/factory/skills/build/seed.md plugins/factory/skills/land/SKILL.md | head -30
Exit: 0
Stages: 0 0
Output:
    +are reported, not a stop either; its `pull`, when set, is `new`'s line for the base it pulled
    +from the remote's first: relay it. A stop part way is finished by running it again. From here the
     change is `<NNN>`, `change`'s number: carry on with `SKILL.md`'s Step 3, from its spec draft's
     `write-spec`, as for a change with a spec draft (Tier 2) or without one (Tier 1), with `open-seed`'s
     `head` as every `verdicts`'s `--head`, and with the yes's words, if any, written into the change's
    diff --git a/plugins/factory/skills/land/SKILL.md b/plugins/factory/skills/land/SKILL.md
    index 5737a2e9..1ec27a47 100644
    --- a/plugins/factory/skills/land/SKILL.md
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -240,7 +240,9 @@ uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py train --begin
     Its `brought_up` names each far-behind change it brought up to date, `to_resolve` each kept for
     its first stack's landing agent, and `left_out` each refused otherwise, ejected (a change whose
     skills' cases gave a result the question never showed among them, its way on
    -`/sdlc-factory:land <NNN>`): say each in a line, with why.
    +`/sdlc-factory:land <NNN>`): say each in a line, with why. Its `pull` lists each bring-up's
    +pull of the base from the remote's that moved it or couldn't: say each in a line, its `why` with it;
    +the train begins on the base as pulled.

     Its `accept` names each change whose acceptance checks are still to run before its commit, read on
     its tree as it now stands, after the bring-up: for each, in order, its acceptance checks through

### Call 86

Command:
    git grep -n "CREATED_RE\|ISSUE_OPENED_RE\|pinned copies\|copies of its parsing" -- '*.md' | grep -v "^.sdlc/work" | head; git grep -n "network" -- plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    AGENTS.md:335:`factory.py`: each reads the other's files with copies of its parsing, pinned by tests, and the
    plugins/factory/README.md:2075:too, through pinned copies; the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and
    plugins/factory/README.md:2232:files with copies of its parsing (`risk_paths()` and the regexes included), pinned by tests, but

### Call 87

Command:
    sed -n 2070,2082p plugins/factory/README.md
Exit: 0
Output:
    `[ui] shoot` for a UI reviewer's screenshots, `shots()`, and `land-check`, which runs the base
    branch's `[land] probe` for each change from a fresh base tree, read-only and with no prompt,
    `landing.run_probe()`), each heavy step holding its weight of
    `[machine] slots` (`machine_slots()`), OS locks on `sdlc-factory-gate-<k>.lock` in the git common
    dir that the OS frees however the step ends, and that `sdlc.py gate`, the gate run by hand, takes
    too, through pinned copies; the change brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and
    `resolve`); a seed's private draft folder before its yes (`seed`, and `seed --discard`), and the
    change opened from it after (`open-seed`, through `sdlc`'s own `new` and `sync`); each agent
    session, its prompt, model and reply's file, and the session ids under `runs/` that measuring reads
    (`agent`: a session runs only through `_claude()`, reached from `agent`, which calls
    `cmd_seed_spec()` for a seed's spec draft and `cmd_autopilot_agent()` for autopilot's sessions);
    an approved spec draft copied into `spec.md` byte for byte (`write-spec`); the screenshots a UI
    review reads, from `[ui]`'s own commands (`shots`, which `agent` runs first); the changes ready

### Call 88

Command:
    uv run --group dev ruff check . 2>&1 | tail -2 && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q --static 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    533 files already formatted
            """508 R8: every run of the factory's build and land skills reads `SKILL.md` whole, and the
            supervisor runs them many times a session, so what only some runs need goes in a side file
            and `SKILL.md` can't regrow unseen. At the fork point build's was 90,474 bytes and land's
            38,696; the split left 50,565 and 32,892."""
            for name, ceiling in FACTORY_BUDGETS.items():
                size = BY_ID[name].stat().st_size
    >           assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    E           AssertionError: sdlc-factory:build's SKILL.md is 32026 bytes, past its 31800
    E           assert 32026 <= 31800

    tests/test_skills.py:1955: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_ship_s_skill_stays_under_its_budget - Asser...
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    2 failed, 6 passed, 745 deselected in 10.57s

### Call 89

Command:
    uv run --group dev pytest -q --static tests/test_skills.py -k "ship_s_skill_stays" 2>&1 | grep -E "^E " | head -3; git diff -U0 skills/ship/SKILL.md plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    @@ -181 +182,2 @@ the path and line count of the `notes` its writer was given; and what `fresh` di
    -`from` → `head` and its `undo`, or, when it `held`, that the run resumes `<behind>` (`behind`)
    +`from` → `head` and its `undo`, beside its `pull` when that isn't `current` (`pulled` with its
    +`commits`, or `ahead` or `left` with its `why`), or, when it `held`, that the run resumes `<behind>` (`behind`)
    diff --git a/skills/ship/SKILL.md b/skills/ship/SKILL.md
    index f2699a13..f64a32e0 100644
    --- a/skills/ship/SKILL.md
    +++ b/skills/ship/SKILL.md
    @@ -74 +74,3 @@ skill makes before its WAIT, without asking (with a conflict's resolution and St
    -uncommitted work, or a rebase of the branch's own commits from a clean tree. `--shipping`, here and
    +uncommitted work, or a rebase of the branch's own commits from a clean tree. First it pulls the
    +local base from the remote's, only forward, only to what the remote holds, only from a clean main
    +checkout that has the base out. `--shipping`, here and
    @@ -76,2 +78,4 @@ on each script step below, marks the step for the board and `status`: state in t
    -like the CI cache, never in a checkout, and not one of those writes. `current` needs no mention. `fast-forwarded` or `rebased`: say so, with `behind` (the
    -commits that came in) and the `undo` line, and carry on. **`refused`, `resolvable: true`: resolve
    +like the CI cache, never in a checkout, and not one of those writes. Its `pull`: `pulled`, one
    +line with `commits`; `ahead` or `left`, its `why` (and `command`) in one line, and carry on;
    +`current`, or none, needs no mention. Its `action`: `current` needs no mention. `fast-forwarded`
    +or `rebased`: say so, with `behind` (the commits that came in) and the `undo` line, and carry on. **`refused`, `resolvable: true`: resolve

### Call 90

Command:
    uv run --group dev pytest -q --static tests/test_skills.py 2>&1 | grep -E "^E  .*bytes|AssertionError:" | head -4; grep -n "SHIP_BUDGET\|FACTORY_BUDGETS = " -A3 tests/test_skills.py | head -12
Exit: 0
Stages: 0 0
Output:
    1945:FACTORY_BUDGETS = {"sdlc-factory:build": 31_800, "sdlc-factory:land": 33_000}
    1946-
    1947-
    1948-def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:

### Call 91

Command:
    grep -n "def test_ship_s_skill_stays_under_its_budget" -A14 tests/test_skills.py; wc -c skills/ship/SKILL.md plugins/factory/skills/land/SKILL.md; git show HEAD:skills/ship/SKILL.md | wc -c
Exit: 0
Stages: 0 0
Output:
    1932:def test_ship_s_skill_stays_under_its_budget() -> None:
    1933-    """Every ship run reads `SKILL.md` whole: what only some runs need goes in a branch file.
    1934-    210's preview clause and `--preview` call bind every run, so they stay: the budget rose by 5.
    1935-    245's `--shipping` marks every run's steps for the board, so it stays too: by 3 more. 254's
    1936-    pointers to `assumed.md` and `--confirmed` sit in the steps that read every branch: by 5."""
    1937-    lines = len(BY_ID["sdlc:ship"].read_text(encoding="utf-8").splitlines())
    1938-    assert lines <= 488, f"ship's SKILL.md is {lines} lines"
    1939-
    1940-
    1941-# 508 R8: each ceiling in bytes, the size the split left rounded up to the next 500.
    1942-# 552 R3: build's came down from 51,000 when its prose was cut to 31,466 bytes.
    1943-# 629: build's rose by 200 for the `rerun` rule and the pointers that name a stopped step.
    1944-# 651: build's rose by 100 for the UI reviewers' left-out clause its quoted question gained (R16).
    1945-FACTORY_BUDGETS = {"sdlc-factory:build": 31_800, "sdlc-factory:land": 33_000}
    1946-
       33531 skills/ship/SKILL.md
       26636 plugins/factory/skills/land/SKILL.md
       60167 total
       33211

### Call 92

Command:
    git show HEAD:skills/ship/SKILL.md | sed -n 70,79p; git show HEAD:skills/ship/SKILL.md | wc -l
Exit: 0
Stages: 0 0
Output:
    `/sdlc:close` only fast-forwards, so a gate and a review run on a base `main` has moved past are
    spent on code that never lands, and run again after the rebase. This is one of three writes this
    skill makes before its WAIT, without asking (with a conflict's resolution and Step 3's
    `findings.md`), because it touches nothing unless it is clean: a fast-forward that carries the
    uncommitted work, or a rebase of the branch's own commits from a clean tree. `--shipping`, here and
    on each script step below, marks the step for the board and `status`: state in the git common dir,
    like the CI cache, never in a checkout, and not one of those writes. `current` needs no mention. `fast-forwarded` or `rebased`: say so, with `behind` (the
    commits that came in) and the `undo` line, and carry on. **`refused`, `resolvable: true`: resolve
    it now, by `conflict.md`;** otherwise **stop,** with its `reason`. Never stash, merge or reset.

         488

### Call 93

Command:
    git show HEAD:plugins/factory/skills/build/SKILL.md | wc -c
Exit: 0
Stages: 0 0
Output:
       31774

### Call 94

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md"); s = p.read_text()
    for o, n in [
     ('''prints the command that undoes it. First `sdlc.py base` pulls the local base from the remote's,
    only forward, only to what the remote holds, and `fresh` reports it as `pull`. A conflict git can't settle is refused, naming its files: the''',
      '''prints the command that undoes it; `sdlc.py base` first pulls the base from the remote's, only
    forward (`pull`). A conflict git can't settle is refused, naming its files: the'''),
     ('''`from` → `head` and its `undo`, beside its `pull` when that isn't `current` (`pulled` with its
    `commits`, or `ahead` or `left` with its `why`), or, when it `held`, that the run resumes `<behind>` (`behind`)''',
      '''`from` → `head`, its `undo` and any `pull` not `current`, or, when it `held`, that the run resumes `<behind>` (`behind`)'''),
    ]:
        assert s.count(o) == 1, o; s = s.replace(o, n)
    p.write_text(s)
    p = Path("skills/ship/SKILL.md"); s = p.read_text()
    o = '''`findings.md`), because it touches nothing unless it is clean: a fast-forward that carries the
    uncommitted work, or a rebase of the branch's own commits from a clean tree. First it pulls the
    local base from the remote's, only forward, only to what the remote holds, only from a clean main
    checkout that has the base out. `--shipping`, here and
    on each script step below, marks the step for the board and `status`: state in the git common dir,
    like the CI cache, never in a checkout, and not one of those writes. Its `pull`: `pulled`, one
    line with `commits`; `ahead` or `left`, its `why` (and `command`) in one line, and carry on;
    `current`, or none, needs no mention. Its `action`: `current` needs no mention. `fast-forwarded`
    or `rebased`: say so, with `behind` (the commits that came in) and the `undo` line, and carry on. **`refused`, `resolvable: true`: resolve
    '''
    n = '''`findings.md`), because it touches nothing unless it is clean: a fast-forward that carries the
    uncommitted work, or a rebase of the branch's own commits from a clean tree, after it pulls the
    base only forward, to the remote's, from a clean main checkout that has it out. `--shipping`, here
    and on each script step below, marks the step for the board and `status`: state in the git common
    dir, like the CI cache, never in a checkout, and not one of those writes. Its `pull`: `pulled`,
    one line with `commits`; `ahead` or `left`, its `why` and any `command`, and carry on. `current`,
    of either, needs no mention. `fast-forwarded` or `rebased`: say so, with `behind` (the commits
    that came in) and the `undo` line, and carry on. **`refused`, `resolvable: true`: resolve
    '''
    assert s.count(o) == 1; p.write_text(s.replace(o, n))
    p = Path("tests/test_skills.py"); s = p.read_text()
    for o, n in [
     ('''    pointers to `assumed.md` and `--confirmed` sit in the steps that read every branch: by 5."""''',
      '''    pointers to `assumed.md` and `--confirmed` sit in the steps that read every branch: by 5.
        681's pull of the base, which Step 0's `base` makes and relays on every run: by 3."""'''),
     ('''    assert lines <= 488, f"ship's SKILL.md is {lines} lines"''',
      '''    assert lines <= 491, f"ship's SKILL.md is {lines} lines"'''),
     ('''# 651: build's rose by 100 for the UI reviewers' left-out clause its quoted question gained (R16).
    FACTORY_BUDGETS = {"sdlc-factory:build": 31_800, "sdlc-factory:land": 33_000}''',
      '''# 651: build's rose by 100 for the UI reviewers' left-out clause its quoted question gained (R16).
    # 681: build's rose by 100 for `fresh`'s pull of the base, named where it runs and shown at Step 1.
    FACTORY_BUDGETS = {"sdlc-factory:build": 31_900, "sdlc-factory:land": 33_000}'''),
    ]:
        assert s.count(o) == 1, o; s = s.replace(o, n)
    p.write_text(s)
    p = Path(".sdlc/work/681-early-stages-start-from-the-remote-base/checks.md"); s = p.read_text()
    o = "grep -qzE 'reports it as[[:space:]]+`pull`' plugins/factory/skills/build/SKILL.md"
    n = "grep -qzE 'first pulls the base from the[[:space:]]+remote' plugins/factory/skills/build/SKILL.md"
    assert s.count(o) == 1; p.write_text(s.replace(o, n))
    EOF
    wc -c plugins/factory/skills/build/SKILL.md; wc -l skills/ship/SKILL.md; sed -n '/^```sh/,/^```$/p' .sdlc/work/681-early-stages-start-from-the-remote-base/checks.md | sed '1d;$d' > /tmp/681check.sh && sh -e /tmp/681check.sh; echo "check exit $?"; uv run --group dev pytest -q --static 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
       31878 plugins/factory/skills/build/SKILL.md
         491 skills/ship/SKILL.md
    check exit 0
    ........                                                                 [100%]
    8 passed, 745 deselected in 1.51s

### Call 95

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 681 2>&1 | tail -60
Exit: 0
Stages: 0 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/681-early-stages-start-from-the-remote-base/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what i

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    681-early-stages-start-from-the-remote-base: the remote gate warns: the gate mirror's Actions budget runs out in about 2.0 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 96

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 681 2>&1 | grep -v "^  ❯\|^$" | head -30
Exit: 0
Stages: 0 0 0
Output:
    681-early-stages-start-from-the-remote-base: this code already passed an earlier check (2026-12-30T00:23:54Z), which the round's snapshot takes as its gate; nothing ran

### Call 97

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_new_branches_from_the_base_the_remote_moved" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'c2b399376f53...920ac5f933f21' == '1b8fa77746d8...d0be3609bf3b3'
    E
    E         - 1b8fa77746d8ea11eb3b996d71fd0be3609bf3b3
    E         + c2b399376f53acb5a72c49ea215920ac5f933f21

### Call 98

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_new_branches_from_the_base_the_remote_moved" "tests/test_base_pull.py::test_base_pulls_before_it_brings_the_branch_up" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'branch': '001-thing', 'behind': 0, 'action': 'current', ...}
    E       assert (0 == 0 and 'current' == 'fast-forwarded'
    E
    E         - fast-forwarded

### Call 99

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_base_pulls_before_it_brings_the_branch_up" "tests/test_resolve.py::test_resolve_pulls_at_its_start_alone" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('aborted' == 'aborted'
    E
    E           aborted and ['fetch'] == []
    E
    E         Left contains one more item: 'fetch'
    E         Use -v to get more diff)

### Call 100

Command:
    uv run --group dev pytest -q "tests/test_resolve.py::test_resolve_pulls_at_its_start_alone" "tests/test_base_pull.py::test_base_reports_the_pull" 2>&1 | grep -E "^E  .*assert|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       assert ({'branch', 'c...e', 'to', ...} == {'branch', 'c... 'state', ...}
    E       assert ({'branch', 'c...e', 'to', ...} == {'branch', 'c... 'state', ...}
    E       assert ({'branch', 'c...e', 'to', ...} == {'branch', 'c... 'state', ...}
    3 failed, 2 passed in 3.87s

### Call 101

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_base_reports_the_pull" "tests/test_base_pull.py::test_a_pull_that_cant_move_the_base_leaves_it_and_says_why" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'branch': '001-thing', 'behind': 0, 'action': 'current', ...}
    E       assert ('pulled' == 'left'
    E       AssertionError: assert 'fac0908493db...833b52ce528fa' == '53936368ff46...f115694883de1'
    FAILED tests/test_base_pull.py::test_a_pull_that_cant_move_the_base_leaves_it_and_says_why[another branch]
    FAILED tests/test_base_pull.py::test_a_pull_that_cant_move_the_base_leaves_it_and_says_why[uncommitted]
    2 failed, 8 passed in 5.77s

### Call 102

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_a_pull_that_cant_move_the_base_leaves_it_and_says_why[another branch]" 2>&1 | grep -B3 "^E " | head -12
Exit: 0
Stages: 1 0 0
Output:
            assert code == 0, out
            assert _git(root, "rev-parse", "main") == before
    >       assert out["pull"]["state"] == "left" and out["pull"]["why"], out
    E       AssertionError: {'change': '001-thing', 'branch': '001-thing', 'behind': 0, 'action': 'current', ...}
    E       assert ('pulled' == 'left'
    E
    E         - left
    E         + pulled)

### Call 103

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_a_pull_that_cant_move_the_base_leaves_it_and_says_why[another branch]" 2>&1 | grep -E "^E " | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: the main checkout's branch moved
    E       assert 'be2ad7bfddcb...d44f0f57aed3e' == '2136b13a9b0c...131d6cf36e4d6'
    E

### Call 104

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_a_pull_that_cant_move_the_base_leaves_it_and_says_why" "tests/test_base_pull.py::test_an_ahead_base_is_left_and_counted" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'remote': 'origin', 'branch': 'main', 'state': 'left', 'from': 'bd9376ec459d76ba90e87eb3da0f835089efc081', ...}
    E       assert ('left' == 'ahead'
    FAILED tests/test_base_pull.py::test_an_ahead_base_is_left_and_counted - Asse...
    1 failed, 6 passed in 4.06s

### Call 105

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_an_ahead_base_is_left_and_counted" "tests/test_base_pull.py::test_a_current_base_says_nothing_from_new" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError:   ahead    main has 0 commit(s) origin lacks: left as it is
    E       assert (0 == 0 and not ['  ahead    main has 0 commit(s) origin lacks: left as it is'])
    FAILED tests/test_base_pull.py::test_a_current_base_says_nothing_from_new - A...
    1 failed, 1 passed in 0.83s

### Call 106

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_a_current_base_says_nothing_from_new" "tests/test_base_pull.py::test_no_remote_leaves_base_and_new_as_they_were" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError:   left     main as it is: couldn't fetch main from origin: fatal: 'origin' does not appear to be a git repository fatal: Could not read from remote repository. Please make sure you have the correct access rights and
    E       assert (0 == 0 and not ["  left     main as it is: couldn't fetch main from origin: fatal: 'origin' does not appear to be a git repository fa...Could not read from remote repository. Please make sure you have the correct access righ
    FAILED tests/test_base_pull.py::test_no_remote_leaves_base_and_new_as_they_were
    1 failed, 1 passed in 0.59s

### Call 107

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_no_remote_leaves_base_and_new_as_they_were" "tests/test_base_pull.py::test_new_pulls_only_the_base_it_branches_from" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError:   pulled   main to origin's: 1 commit(s), 1e2f0ea..2de7f60
    E       assert (0 == 0 and not ["  pulled   main to origin's: 1 commit(s), 1e2f0ea..2de7f60"])
    FAILED tests/test_base_pull.py::test_new_pulls_only_the_base_it_branches_from
    1 failed, 1 passed in 1.00s

### Call 108

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_new_pulls_only_the_base_it_branches_from" "tests/test_base_pull.py::test_a_fetch_past_its_time_is_left_with_a_note" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: the fetch outlived its bound
    E       assert (310969.959094666 - 310949.621553375) < 10
    FAILED tests/test_base_pull.py::test_a_fetch_past_its_time_is_left_with_a_note
    1 failed, 1 passed in 21.31s

### Call 109

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_a_fetch_past_its_time_is_left_with_a_note" "tests/test_base_pull.py::test_the_pull_fetches_outside_the_main_lock" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: [True]
    E       assert ([True] and not True)
    FAILED tests/test_base_pull.py::test_the_pull_fetches_outside_the_main_lock
    1 failed, 1 passed in 1.62s

### Call 110

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_the_pull_fetches_outside_the_main_lock" "tests/test_modules.py::test_pull_base_never_forces" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['_ff_base: a merge without --ff-only']
    E       assert not ['_ff_base: a merge without --ff-only']
    FAILED tests/test_modules.py::test_pull_base_never_forces - AssertionError: [...
    1 failed, 1 passed in 0.50s

### Call 111

Command:
    uv run --group dev pytest -q "tests/test_modules.py::test_pull_base_never_forces" "tests/test_base_pull.py::test_the_own_repo_leaves_new_code_for_the_person" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError:   pulled   main to origin's: 2 commit(s), d0c6bdc..5f6c032
    E       assert (0 == 0 and '5f6c0321be91...3f637e490d59c' == 'd0c6bdcfec07...828a9e73fa662'
    FAILED tests/test_base_pull.py::test_the_own_repo_leaves_new_code_for_the_person
    1 failed, 1 passed in 9.19s

### Call 112

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_the_own_repo_pulls_what_runs_nothing" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError:   left     main as it is: origin's brings new code under the running plugin: pull it by hand: git -C <tmp>/pytest-of-<user>/pytest-4821/test_the_own_repo_pulls_wh
    E       assert (0 == 0 and '1468701c2a49...9df3209427b3d' == 'ba1a5d6b0bba...2b8be90dba6ea'
    FAILED tests/test_base_pull.py::test_the_own_repo_pulls_what_runs_nothing - A...
    1 failed in 0.41s

### Call 113

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_the_own_repo_pulls_what_runs_nothing" "tests/test_base_pull.py::test_a_pull_runs_no_deploy" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert (not True)
    FAILED tests/test_base_pull.py::test_a_pull_runs_no_deploy - AssertionError: ...
    1 failed, 1 passed in 0.67s

### Call 114

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_a_pull_runs_no_deploy" "tests/test_base_pull.py::test_new_prints_the_pull_in_one_line" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError:   opened   main has 1 commit(s) origin lacks: left as it is
    E       assert (0 == 0 and 0 == 1)
    FAILED tests/test_base_pull.py::test_new_prints_the_pull_in_one_line[ahead]
    1 failed, 3 passed in 1.19s

### Call 115

Command:
    grep -n 'state, undo, why, out\["pull"\] = fresh_branch\|out\["pull"\] = next((ln.strip()\|^PULL_LINE_RE' plugins/factory/scripts/factory.py
Exit: 0
Output:
    13276:    state, undo, why, out["pull"] = fresh_branch(root, folder.name, out["base"])
    14173:PULL_LINE_RE = re.compile(r"^  (pulled|ahead|left) +(\S.*)$")
    15363:        out["pull"] = next((ln.strip() for ln in lines if PULL_LINE_RE.match(ln)), None)

### Call 116

Command:
    uv run --group dev pytest -q "tests/test_base_pull.py::test_new_prints_the_pull_in_one_line" tests/test_factory_gate.py::test_fresh_reports_the_base_it_pulled tests/test_factory_seed.py::test_open_seed_reports_the_pull_new_made tests/test_base_pull.py::test_the_pull_line_is_read_as_new_writes_it 2>&1 | grep -E "^E  +(Assert|assert|TypeError)|passed|failed|^FAILED" | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ["  left     main as it is: main and origin's have diverged: publish main's own commits (/sdlc:publish) or set them aside, and the next pull brings it up"]
    E       assert None
    E       TypeError: 'NoneType' object is not subscriptable
    E       AssertionError: assert '^  (pulled|ahead) +(\\S.*)$' == '^  (pulled|a...ft) +(\\S.*)$'
    FAILED tests/test_base_pull.py::test_new_prints_the_pull_in_one_line[left] - ...
    FAILED tests/test_factory_gate.py::test_fresh_reports_the_base_it_pulled - Ty...
    FAILED tests/test_factory_seed.py::test_open_seed_reports_the_pull_new_made
    FAILED tests/test_base_pull.py::test_the_pull_line_is_read_as_new_writes_it
    4 failed, 2 passed in 2.02s

### Call 117

Command:
    grep -n "out\[\"tip\"\]\|state\[\"base_tip\"\] = state\[\"expected\"\] = tip" plugins/factory/scripts/train.py | head
Exit: 0
Stages: 0 0
Output:
    917:    state["base_tip"] = state["expected"] = tip

### Call 118

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_fresh_reports_the_base_it_pulled tests/test_factory_seed.py::test_open_seed_reports_the_pull_new_made tests/test_base_pull.py::test_the_pull_line_is_read_as_new_writes_it "tests/test_base_pull.py::test_new_prints_the_pull_in_one_line" tests/test_train.py::test_a_bring_up_that_pulled_begins_on_the_pulled_tip 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 'c7c3f72b33cd...e16aa8469bcad' == '7324d1b47b7d...3b5c0235ef49f'
    FAILED tests/test_train.py::test_a_bring_up_that_pulled_begins_on_the_pulled_tip
    1 failed, 6 passed in 2.69s

### Call 119

Command:
    uv run --group dev pytest -q tests/test_train.py::test_a_bring_up_that_pulled_begins_on_the_pulled_tip tests/test_modules.py::test_the_factory_makes_no_network_git_call "tests/test_modules.py::test_the_line_between_script_and_module_holds" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed|^FAILED" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: the factory reaches the network itself: ["train.py:917 ['fetch']"]
    E       assert not ["train.py:917 ['fetch']"]
    E       AssertionError: sdlc.py calls these in closing.py; they should stay: ['_ff_base']
    E       assert not ['_ff_base']
    FAILED tests/test_train.py::test_a_bring_up_that_pulled_begins_on_the_pulled_tip
    FAILED tests/test_modules.py::test_the_factory_makes_no_network_git_call - As...
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[closing]
    3 failed, 17 passed in 2.29s

### Call 120

Command:
    git diff --stat && uv run --group dev ruff check . | tail -1 && uv run --group dev ruff format --check . | tail -1 && uv run --group dev pytest -q tests/test_base_pull.py tests/test_resolve.py tests/test_modules.py tests/test_autopilot.py::test_running_code_covers_what_autopilot_watches tests/test_train.py::test_a_bring_up_that_pulled_begins_on_the_pulled_tip tests/test_factory_gate.py::test_fresh_reports_the_base_it_pulled tests/test_factory_seed.py::test_open_seed_reports_the_pull_new_made tests/test_factory_seed.py::test_open_seed_reports_no_pull_without_a_remote tests/test_adoption.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
     plugins/factory/skills/land/SKILL.md  |   4 +-
     scripts/closing.py                    | 143 ++++++++++++++++++++++++++++++----
     scripts/sdlc.py                       |  61 ++++++++++++---
     skills/intent/SKILL.md                |   3 +-
     skills/ship/SKILL.md                  |  11 ++-
     tests/conftest.py                     |   6 +-
     tests/test_autopilot.py               |  11 +++
     tests/test_factory_gate.py            |  26 ++++++-
     tests/test_factory_seed.py            |  27 +++++++
     tests/test_land.py                    |   6 +-
     tests/test_modules.py                 |  73 ++++++++++++++++-
     tests/test_resolve.py                 |  45 +++++++++++
     tests/test_skills.py                  |   8 +-
     tests/test_train.py                   |  26 ++++++-
     tests/test_train_lifecycle.py         |   3 +-
     22 files changed, 482 insertions(+), 76 deletions(-)
    All checks passed!
    534 files already formatted
    .........................................................                [100%]
    273 passed in 66.11s (0:01:06)

### Call 121

Command:
    git diff | grep -nE "^\+.*(if False|RUNNING_CODE\[:-1\]|own or sdlc|\"fetch\", \"-q\"\)|land_deploy\"\] or|  opened   \{base\}|_ff_base\(home)" ; echo "leftovers: $?"; git diff scripts/closing.py | grep -c "^+"
Exit: 0
Stages: 0 0
Output:
    leftovers: 1
    131

### Call 122

Command:
    sed -n 2457,2515p scripts/closing.py; sed -n 3488,3505p scripts/sdlc.py; sed -n 3505,3600p scripts/sdlc.py | grep -n "\btrunk\b\|\bremote\b"
Exit: 0
Output:
        missing = [n for n in wanted if not template_path(home, n)[0].is_file()]
        if missing:
            print(f"⚠  missing template(s) in {TEMPLATE_DIR}: {', '.join(missing)}", file=sys.stderr)
            return 1
        # The base the worktree branches from, brought up to the remote's first (681): before the
        # number, so a remote that won't answer opens no issue while it waits.
        trunk, remote = cfg["git"]["base"], cfg["release"]["remote"]
        pull = None
        if worktree and base == trunk:
            pull = closing.pull_base(home, cfg)
        elif worktree and _git(home, "remote", "get-url", remote) is not None:
            why = f"--base names {base}, not {trunk}: nothing was pulled"
            pull = {"remote": remote, "branch": trunk, "state": "left", "why": why, "command": None}
        if line := pull_line(pull):
            print(line)

        # The number first, then the worktree and branch named after it, then the folder inside: the
        # id is settled before anything in git can claim one, by the change's GitHub issue or by the

### Call 123

Command:
    git grep -n "fast-forwarded\`\|\`fast-forwarded\|state: conflict\|\`conflicted\`" -- docs README.md plugins/factory/README.md guide | head; git grep -n "writes made before\|write made before\|before a yes" -- docs/*.md README.md plugins/factory/README.md | head
Exit: 0
Stages: 1 0
Output:
    (Bash completed with no output)

### Call 124

Command:
    uv run --quiet --script scripts/sdlc.py vet 2>&1 | grep -i "681" | head -5; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 681 2>&1 | grep -v "^  ❯\|^$" | tail -5
Exit: 0
Stages: 0 0 0
Output:
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m
    These plugin directory checks do not change the result below.
    The directory also runs a safety scan and a policy review that this command does not.
    ✔ Validation passed
    681-early-stages-start-from-the-remote-base: the remote gate warns: the gate mirror's Actions budget runs out in about 2.0 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

### Call 125

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 681 2>&1 | grep -v "^  ❯\|^$" | tail -2; git status --short
Exit: 0
Output:
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/build/seed.md
     M plugins/factory/skills/land/SKILL.md
     M scripts/closing.py
     M scripts/sdlc.py
     M skills/intent/SKILL.md
     M skills/ship/SKILL.md
     M tests/conftest.py
     M tests/test_autopilot.py
     M tests/test_factory_gate.py
     M tests/test_factory_seed.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_resolve.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/681-early-stages-start-from-the-remote-base/
    ?? tests/test_base_pull.py

