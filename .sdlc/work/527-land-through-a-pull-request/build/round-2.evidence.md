# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bac9e863-4928-4763-83b8-0ff2107c6d07
Task: rework

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/527-land-through-a-pull-request; git status --short | grep -v '^ M'; git rev-parse --short HEAD; cat .sdlc/work/527-*/reviews/round-1/verified.md; cat .sdlc/work/527-*/decisions.md | cut -c1-400
Exit: 0
Output:
      - OPTION: treat the first yes as covering it — fewer questions; new content goes out unseen
      - WHY: the first yes was given on different content
      - REASON: spec
    - [ ] D3 (builder round 1, default): Keep two tracker methods the spec doesn't name, `owns()` and `closing()`? Going ahead with both, as optional.
      - OPTION: keep both — a PR can't close someone else's issue, and core never writes GitHub's keyword; a larger tracker interface
      - OPTION: drop `owns()` — one less GitHub read; a change with a number from elsewhere could close a stranger's issue
      - WHY: `Closes #N` acts on whatever issue has that number, and an existing test keeps the keyword out of core
      - REASON: spec
    - [ ] D4 (builder round 1, default): Keep `refs/sdlc/proposed/NNN-slug` after `--unrecorded`? Going ahead with keeping it, and close reports it.
      - OPTION: keep it — the change's folder can still be recovered; one leftover ref
      - OPTION: remove it — nothing left behind; after a squash no commit here holds the folder
      - WHY: a squash merge drops the only commit that held the change's artifacts
      - REASON: spec
    - [ ] D5 (builder round 1, finding): 523 is on `main` and its tests check every `*_LIFECYCLE` table, so this change will probably fail the gate once it sits on `main`, until the rest of R27 is built.
    - [ ] D6 (ux round 1, default): With auto-merge refused or off, what should `status` and the board say? Assuming they say a person has to merge it.
      - OPTION: `auto-merge is off: once approved, Rebase and merge on GitHub, then /sdlc:close NNN`, read from the record's `seen.auto_merge` — the one person who can move it is told; a longer line, only as fresh as close's last reading
      - OPTION: keep `waiting on review` — shorter; after approval nothing merges it, and only close's own report said so
      - WHY: `proposal_said()` ignores `seen.auto_merge`, so this wait can look like the normal one forever, and R26 doesn't say what this case shows
      - REASON: spec
    - [ ] D7 (behaviour round 1, finding): Dropping a proposed change that holds register entries from ship (`entries.md`) is refused until each entry is filed with `/sdlc:idea`. That commits to the local base branch, which then stops the next

### Call 2

Command:
    sed -n 2060,2260p scripts/closing.py
Exit: 0
Output:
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

### Call 3

Command:
    sed -n 2355,2790p scripts/closing.py
Exit: 0
Output:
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

### Call 4

Command:
    sed -n 2850,3136p scripts/closing.py
Exit: 0
Output:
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

### Call 5

Command:
    cat skills/close/SKILL.md skills/close/pull-request.md; sed -n 40,175p .sdlc/work/527-*/spec.md
Exit: 0
Output:
      - AskUserQuestion
      - Read
      - ExitWorktree
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
      - 'Bash(git log *)'
    disable-model-invocation: true
    ---

    # Close — land a shipped change and tidy up after it

    The end of a change's life, after `/sdlc:ship` has committed it, folder and all, on its own branch
    in its own worktree. What's left is easy to forget or do in the wrong order: fast-forward `main`,
    mirror the change to the tracker, take its folder off `main`, remove the worktree and branch, and
    clean up whatever the worktree made outside git, if the repo names something. One command does all
    of it behind one approval, the cleanup last and only when `commands.close_cleanup_runs` says close
    runs it; otherwise the cleanup stays the human's.

    ...
    </persisted-output>

### Call 6

Command:
    grep -n "enablePullRequestAutoMerge" -B14 -A6 scripts/trackers/github.py; grep -n "def propose" -A110 scripts/trackers/github.py; grep -n "def proposal_said" -A32 scripts/sdlc.py; grep -n "def _undroppable" -A22 scripts/sdlc.py; grep -n "waiting on review" -r tests scripts skills docs README.md guide evals plugins | cut -c1-220; sed -n 510,530p scripts/board.html; sed -n 1870,1895p scripts/board.html; sed -n 176,190p skills/status/SKILL.md
Exit: 0
Output:
      const yours = yoursSection(c);
      const table = c.mode === "factory" ? roundsTable(c) : null;
      $("d-yours").replaceChildren(...[yours, table].filter(Boolean));
      $("d-files").replaceChildren(...fileList(c));
      $("scrim").hidden = $("drawer").hidden = false;
    4. **Runners-up** — at most two, one line each. One may be a theme from `Themes:` when its entries
       would go well together as one change.

    Pick the recommendation on this order of precedence, stopping at the first that applies. An open
    change in flight (marked neither `quiet` nor `stopped`) is never picked: say it's in flight in the
    shape line.

    1. Anything `vet --strict` flags as broken — fix the pipeline before extending it.
    2. A `→ /sdlc:close NNN` line under `Landing` — `/sdlc:close NNN` lands it; a `→
       /sdlc-factory:land NNN` line, a change a stopped train put back, lands through the factory.
    3. A `stopped` change, or a quiet one already at `stage: build` or later — finish what's started
       before opening more. A stopped one's command is its own `→` line, and its `⚠` lines are the why.
    4. A quiet change others are declared to depend on: nothing that reads a thing can be built, or
       pointed at it, until the thing exists.
    5. `Unpushed` — `/sdlc:publish`, from the main checkout: landed work on one machine alone is work

### Call 7

Command:
    sed -n 1,145p tests/test_pull_request.py; grep -n "^def \|^@pytest" tests/test_pull_request.py | sed -n 1,400p
Exit: 0
Output:
    1408:def test_a_changed_deploy_is_asked_again(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1430:def _landed_after_review(tmp_path, fake, remote, capsys, monkeypatch) -> tuple[Path, str]:
    1443:def test_a_change_is_dated_by_its_landing_and_measured_by_its_proposal(
    1464:def _wip(changes: list[dict]) -> dict:
    1472:def test_a_change_s_paths_leave_out_the_base_it_landed_on(
    1484:def test_the_retrospective_counts_the_review_wait(
    1502:def test_a_window_with_no_pull_request_says_nothing_of_them(
    1516:def _said(root: Path, capsys, monkeypatch) -> tuple[str, dict]:
    1527:def test_status_and_the_board_say_what_a_proposed_change_waits_on(
    1555:def test_a_local_close_is_shown_as_before(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1575:def _pr_check(root: Path, capsys) -> tuple[int, dict, dict]:
    1583:def test_pr_check_on_a_repo_that_is_ready(tmp_path, fake, remote, capsys) -> None:
    1599:def _half_closed(root: Path) -> None:
    1605:def _open_deploy(root: Path) -> None:
    1609:def _behind_theirs(root: Path) -> None:
    1613:@pytest.mark.parametrize(
    1629:def test_pr_check_names_each_prerequisite_unmet(
    1642:def _set_config(root: Path, text: str) -> None:
    1646:def test_pr_check_s_advice_never_fails_it(tmp_path, fake, remote, capsys) -> None:
    1658:def test_pr_check_says_what_it_couldn_t_read(tmp_path, fake, remote, capsys, monkeypatch) -> None:

### Call 8

Command:
    sed -n 925,1420p tests/test_pull_request.py
Exit: 0
Output:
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

### Call 9

Command:
    sed -n 1420,1430p tests/test_pull_request.py; sed -n 1516,1572p tests/test_pull_request.py; sed -n 186,222p tests/test_pull_request.py; sed -n 376,410p tests/test_pull_request.py; sed -n 851,890p tests/test_pull_request.py
Exit: 0
Output:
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
            if f"Closes #{issue['number']}\n" in pr["body"]:
                issue["state"] = "CLOSED"
        fake.set(issues=issues)
        return sha


    def _proposed(root, capsys, monkeypatch, slug: str = "thing", **more) -> tuple[Path, str]:
        """A change shipped and proposed."""
        tree, branch = _shipped(root, slug, **more)

### Call 10

Command:
    sed -n 15,140p skills/close/SKILL.md
Exit: 0
Output:
    For a dropped change, ask instead:

    > `Close dropped NNN-slug: archive it to <where> and close it as not planned, record a "Drop NNN-slug" commit on <git.base> that changes no files, then remove its worktree and delete its branch? (yes / no)`

    `<where>` is `its GitHub issue` or the host's command. When `archive.kept_because` is set, leave
    out `archive it to <where>, ` (and `and close it as not planned`). When `push.on` is true, end
    with `…delete its branch, then push <git.base> to <remote>?`: the yes covers the push and every
    commit shown, and they can't be taken back once pushed. When `cleanup.runs` is true, end with
    `…, then run <cleanup.command>?`, after the push when there is one, the command word for word:
    the yes covers it, for this change only, and what it deletes isn't in git. When the JSON has
    `deploy`, put `, then run its deploy <deploy.command> from the main checkout` after the push and
    before the cleanup's clause, the command word for word: the yes covers it once, for this change,
    and what a deploy does is outside the repo.

    When `deletes` lists any path, follow `fast-forward <git.base> to it` with `, deleting from the
    main checkout <ignored paths> (now ignored) and <other paths>`: up to five paths in all,
    `ignored` first, then `and N more` for the rest, leaving out a part that is empty. With `deletes.unknown`, follow it with `, though which files it deletes from the
    main checkout couldn't be listed`. With both lists empty, the question is as above, word for word.

    When the JSON's `land` is `pr`, ask its `question` instead, word for word, with its `preview` as the

### Call 11

Command:
    cat skills/close/pull-request.md; wc -c skills/close/*.md
Exit: 0
Output:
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
        4050 skills/close/pull-request.md
       18042 skills/close/SKILL.md
       22092 total

### Call 12

Command:
    grep -n "^R1[5-9]\|^R2[0-9]\|^## \|^### " .sdlc/work/527-*/spec.md; awk '/^R18\./,/^R27\./' .sdlc/work/527-*/spec.md; grep -n "asks\|approved\|covers\|deletes" .sdlc/work/527-*/spec.md
Exit: 0
Output:
    R27. `scripts/run_records.py` gains `PROPOSAL_LIFECYCLE` and `proposal_state()`, in the shape change
    47:method. A test fails if the tracker ever runs `gh pr merge` or `gh pr review`, in any case R4 covers.
    72:test covers each and fails if the remote or the record changed:
    93:pushes nothing. A test covers one found before the push and one that arrives in between, which the
    120:commit's parent, which is plain equality when the base didn't move. A test covers a merge onto the
    132:shape is right or the merged tree doesn't match. A test covers both shapes.
    137:`Drop NNN-slug` as today. A test covers a drop with the PR open, with it closed, and with it merged,
    141:state, the question and its preview. It gives `asks: false` only when an earlier yes covers what the
    143:compares the repo before and after, and covers each case.
    166:`docs/PROCESS.md` gains the diagram that harness asks for. `STAGE_LIFECYCLE` gains `shipped` to
    178:`READ_ONLY`. A test covers each prerequisite unmet.
    180:R30. `skills/close/SKILL.md` asks the script's question for a PR-mode run under its one WAIT heading,
    181:and skips it only on `asks: false`. The local question stays word for word. What only PR mode needs
    195:`[review] sensitive` covers them. The record's readers go in `scripts/sdlc.py` beside
    222:| `approved` | the deploy and cleanup commands the yes covered |
    274:`--check` can't fetch, so it asks the remote for the base's sha with `ls-remote` and says when the
    293:The first question names everything its yes covers:
    302:what the fast-forward deletes. A later run asks again only as R22 says, which is how the person answers
    356:- **Close's WAIT.** One yes now covers a later run of close on the same change, within the limits in

### Call 13

Command:
    sed -n 150,182p docs/REFERENCE.md; sed -n 300,385p docs/REFERENCE.md; sed -n 1085,1112p docs/REFERENCE.md; grep -n "def _ff_deletions" -A45 scripts/closing.py; grep -n '"close"' scripts/sdlc.py | head; grep -n "unrecorded" scripts/sdlc.py scripts/closing.py | head -40
Exit: 0
Output:
    scripts/closing.py:1286:    root: Path, ident: str | None, check_only: bool = False, unrecorded: bool = False
    scripts/closing.py:1335:    pull request instead (`_close_pr()`); `unrecorded` is that way's `--unrecorded`."""
    scripts/closing.py:1344:        argv += ["--unrecorded"] if unrecorded else []
    scripts/closing.py:1348:    c.tidy = unrecorded
    scripts/closing.py:1636:                argv = [branch, *(["--unrecorded"] if c.tidy else [])]
    scripts/closing.py:1733:    c.unrecorded = sdlc._write_deploy_record(c.main, c.branch, entry)
    scripts/closing.py:1734:    if c.unrecorded:
    scripts/closing.py:1735:        c.report["deploy_record_failed"] = c.unrecorded
    scripts/closing.py:1853:    if c.unrecorded:
    scripts/closing.py:2072:    know, or `--unrecorded` with nothing proposed, is a refusal, and says so by going this way."""
    scripts/closing.py:2079:            f"--unrecorded: {branch} has no pull request recorded, so close it without the flag"
    scripts/closing.py:2135:        return _refuse(c, f"--unrecorded: {c.branch}'s pull request is {c.state}, not merged")
    scripts/closing.py:2881:        ("verify", _step_unrecorded if c.tidy else _step_shape),
    scripts/closing.py:2900:            f"{why}, {UNCOUNTED}. Nothing here was removed. `sdlc.py close {number} --unrecorded` "
    scripts/closing.py:2913:def _step_unrecorded(c: _Close) -> str | None:
    scripts/closing.py:2928:    c.report["unrecorded"] = f"its commits aren't on {c.trunk}'s line, {UNCOUNTED}"
    scripts/closing.py:2997:        "unrecorded": (
    scripts/closing.py:3024:    deploy and the cleanup that yes named. `--unrecorded` is always a question of its own."""
    scripts/closing.py:3059:                                      "--unrecorded` finishes it")  # fmt: skip
    scripts/closing.py:3060:        step = "unrecorded" if c.tidy else "finish"

### Call 14

Command:
    grep -n "graphql" -B3 -A30 tests/conftest.py | sed -n 1,130p; grep -n "d-issue" scripts/board.html | head; cat .sdlc/work/527-*/decisions.md | sed -n 23,60p; grep -n "_close_line\|proposal_said" -r tests plugins | head -20
Exit: 0
Output:
    366:.d-head a.d-issue { color: var(--ink); }
    367:.d-issue:hover, .d-issue:focus-visible { border-color: var(--accent); outline: none; }
    1090:    link: c.issue ? h("a", { class: "d-issue", href: c.issue, target: "_blank", rel: "noopener noreferrer" },
    1093:    pull: c.proposal && /^https:\/\//.test(c.proposal.url || "") ? h("a", { class: "d-issue", href: c.proposal.url,
    - [ ] D5 (builder round 1, finding): 523 is on `main` and its tests check every `*_LIFECYCLE` table, so this change will probably fail the gate once it sits on `main`, until the rest of R27 is built.
    - [ ] D6 (ux round 1, default): With auto-merge refused or off, what should `status` and the board say? Assuming they say a person has to merge it.
      - OPTION: `auto-merge is off: once approved, Rebase and merge on GitHub, then /sdlc:close NNN`, read from the record's `seen.auto_merge` — the one person who can move it is told; a longer line, only as fresh as close's last reading
      - OPTION: keep `waiting on review` — shorter; after approval nothing merges it, and only close's own report said so
      - WHY: `proposal_said()` ignores `seen.auto_merge`, so this wait can look like the normal one forever, and R26 doesn't say what this case shows
      - REASON: spec
    - [ ] D7 (behaviour round 1, finding): Dropping a proposed change that holds register entries from ship (`entries.md`) is refused until each entry is filed with `/sdlc:idea`. That commits to the local base branch, which then stops the next
    tests/test_proposal_lifecycle.py:188:    said = sdlc.proposal_said(NAME, entry, 1 if state == "stale" else 0)
    tests/test_proposal_lifecycle.py:247:    """The board's next step for the change, given what `proposal_said()` says of it."""
    tests/test_proposal_lifecycle.py:257:    line = sdlc._close_line(rec | {"proposal": said and {"said": said, "url": None}}, {})
    tests/test_proposal_lifecycle.py:277:    "sdlc.proposal_said": (_said, SAID),
    tests/test_proposal_lifecycle.py:278:    "sdlc._close_line": (_line, SAID | {None: "/sdlc:close 001"}),
    tests/test_proposal_lifecycle.py:309:    "sdlc.cli_status": "puts `proposal_said()` in what `print_status()` and `--json` show",
    tests/test_proposal_lifecycle.py:311:    "board._entry": "puts `proposal_said()` in `/state.json`, for `next_action()` and the page",
    tests/test_proposal_lifecycle.py:316:ASKED = {"proposals", "proposal_state", "proposal_said", "_undroppable", "_through_pr"}
    tests/test_proposal_lifecycle.py:328:        or states or fn.name in ("proposal_state", "proposal_said")

### Call 15

Command:
    sed -n 1240,1282p scripts/closing.py; grep -n "def _step_delete_branch" -A28 scripts/closing.py; grep -n "def _step_remove_worktree" -A22 scripts/closing.py; grep -n "def _run_close_steps" -A48 scripts/closing.py; sed -n 1622,1665p scripts/closing.py; sed -n 10212,10235p scripts/sdlc.py; grep -n "def _handoff" -A30 scripts/closing.py
Exit: 0
Output:
    1050-    `release` once on the first line that is exactly `RELEASE_LINE` and that token: <redacted> then the
    1051-    lock is free while the child finishes. A child that never says so holds it until it exits, as
    1052-    before. Any exception while it waits, an interrupt included, kills the child and waits for
    1053-    it before going on, so no child runs on under a hold no process holds."""
    1054-    script = main / "scripts" / "sdlc.py"
    1055-    lock = str(_lock_path(main))
    1056-    depth = _lock_depth().get(lock, 0)
    1057-    passed = {LOCK_HELD_ENV: lock} if depth else {}
    1058-    token = <redacted>
    1059-    if release is not None and depth == 1 and lock not in _inherited():
    1060-        token = <redacted>
    1061-        passed[LOCK_RELEASE_ENV] = token
    1062-    child = subprocess.Popen(
    1063-        [*sdlc._script_cmd(), str(script), "close", *argv],
    1064-        stdout=subprocess.PIPE,
    1065-        stderr=subprocess.PIPE,
    1066-        encoding="utf-8",
    1067-        # Read as it comes: a byte that isn't UTF-8 must never stop the wait, killing the child.
    1068-        errors="replace",
    1069-        env={**sdlc.host_env(), HANDOFF_ENV: ran, **passed},

### Call 16

Command:
    grep -n '"pr"' tests/conftest.py | head; grep -n "def pr_\|headRefOid\|FAKE_GH_REMOTE" -B2 -A12 tests/conftest.py | sed -n 1,140p; git show HEAD:tests/test_pull_request.py 2>/dev/null | head -1; sed -n 224,283p tests/test_pull_request.py; grep -n "BASE_KEY =" scripts/*.py; grep -n "Bash(\|approved\|--check" tests/test_skills.py | grep -n "close" | head; grep -rn "close_line\|→ /sdlc:close" skills evals plugins/factory/skills docs README.md | cut -c1-170
Exit: 0
Output:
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


    scripts/sdlc.py:8755:BASE_KEY = "Sdlc-Base"
    5:662:    assert "sdlc.py close <NNN> --check" in text and "sdlc.py close <NNN>\n" in text
    6:679:    `close --check` worded, whole, and is skipped only on the script's `asks: false`; the skill
    skills/close/SKILL.md:61:run `sdlc.py status` instead and ask which of the changes with a `→ /sdlc:close` line under
    skills/status/SKILL.md:56:the shipped or dropped changes waiting on close, each a `→ /sdlc:close NNN` line (`→
    skills/status/SKILL.md:184:2. A `→ /sdlc:close NNN` line under `Landing` — `/sdlc:close NNN` lands it; a `→

### Call 17

Command:
    sed -n 797,823p tests/test_pull_request.py; grep -n "def _step_measure" -A14 scripts/closing.py; grep -n "def measure_change" -A4 scripts/closing.py; grep -n "style\b\|\.css\|<style" tests/test_board.py | head; grep -n "land = \"pr\"\|DEPLOY\b" tests/test_pull_request.py; grep -n "def _change_base" -A25 scripts/sdlc.py | head -40; sed -n 655,720p tests/test_skills.py
Exit: 0
Output:
    CORE_SOURCES = ("sdlc.py", "retro.py", "closing.py")
    # A git call naming push: `_git(home, "push", …)`, `_git_err(…)`, or a `["git", …]` list.
    GIT_PUSH = re.compile(r'_git\w*\(\s*\w+,\s*"push"|\["git",[^\]]*"push"')


    def _core_sources() -> list[str]:
        """Each core file's text, apart: `_function()` reads a body up to the next `def`, which
        must never run on from one file's last function into the next file."""
        return [(ROOT / "scripts" / name).read_text(encoding="utf-8") for name in CORE_SOURCES]


    def _defining(sources: list[str], name: str) -> str:
        return next(text for text in sources if f"\ndef {name}(" in text)


    # The one forced push's lease (527 R12): the exact commit expected on the change's own branch, or
    # `''`, git's word for no branch there yet.
    LEASE = "f\"--force-with-lease={ref}:{expected or ''}\""

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_pull_request.py"); s=p.read_text()
    def sub(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a)
        s=s.replace(a,b)
    sub('''    assert _line(root, "main")[0] == f"Close {branch}" and not fake.ran("pr")
        assert not (root''','''    assert _line(root, "main")[0] == f"Close {branch}"
        assert not fake.ran("pr") and not fake.ran("api", "graphql")
        assert not (root''')
    sub('''def _refs(repo: Path) -> str:
    ''','''def _yes(root: Path, ident: str, capsys, monkeypatch, **flags) -> tuple[int, dict]:
        """A close as the skill runs it: `--check`, then the run, given what its question named."""
        _, shown = _close(root, ident, capsys, monkeypatch, check_only=True, **flags)
        named = {"approved": shown["approves"]} if shown.get("approves") else {}
        return _close(root, ident, capsys, monkeypatch, **flags, **named)


    def _refs(repo: Path) -> str:
    ''')
    sub('''    tree, branch = _shipped(root, slug, **more)
        code, out = _close(root, branch[:3], capsys, monkeypatch)
    ''','''    tree, branch = _shipped(root, slug, **more)
        code, out = _yes(root, branch[:3], capsys, monkeypatch)
    ''')
    # the check test's own closes
    i=s.index("def test_check_writes_nothing_and_asks_only"); j=s.index("def test_a_changed_deploy_is_asked_again")
    body=s[i:j].replace('assert _close(root, "001", capsys, monkeypatch)[0] == 0','assert _yes(root, "001", capsys, monkeypatch)[0] == 0')
    k=s.index("# ---------------------------------------------------------------- phase 5: the readers")
    new='''CHANGED = [
        (DEPLOY, DEPLOY.replace(">> deployed", ">> elsewhere")),
        (DEPLOY + CLEAN, DEPLOY + CLEAN.replace(">> cleaned", ">> elsewhere")),
    ]


    @pytest.mark.parametrize("old, new", CHANGED, ids=["deploy", "cleanup"])
    @pytest.mark.parametrize("fetched", [False, True])
    def test_a_changed_command_is_asked_again(
        tmp_path, fake, remote, capsys, monkeypatch, old, new, fetched
    ) -> None:
        """R22: a deploy or cleanup the first yes didn't name is a new question, even one that came
        with the base branch under the merged change, and even when something else fetched it between
        `--check` and the run: the run that finds it runs nothing."""
        root = _repo(tmp_path, old)
        _, branch = _proposed(root, capsys, monkeypatch)
        clone = _teammate(tmp_path, remote)
        _push_theirs(clone, "main", {".sdlc/config.toml": new}, "Move it")
        _merge(tmp_path, remote, fake, branch)
        _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
        assert out["asks"] is False and "approves" not in out, "nothing fetched says otherwise yet"
        if fetched:
            _git(root, "fetch", "-q", "origin")
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "another deploy or cleanup" in out["refusals"][0] and out["done"] == []
        assert not (root / "deployed").exists() and not (root / "elsewhere").exists()
        _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
        assert out["asks"] is True and "echo 001 >> elsewhere" in out["question"], out
        code, _ = _close(root, "001", capsys, monkeypatch, approved="another")
        assert code == 1 and not (root / "elsewhere").exists()
        assert _close(root, "001", capsys, monkeypatch, approved=out["approves"])[0] == 0
        assert (root / "elsewhere").exists()


    def test_a_run_that_waits_approves_nothing_new(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R22: a command fetched between `--check` and a run that only brings the change up to date,
        or only waits, is never written down as one a yes covered: the next question names it."""
        root = _repo(tmp_path, DEPLOY)
        _, branch = _proposed(root, capsys, monkeypatch)
        first = _record(root)[branch]["approved"]
        assert first == {"deploy": "echo 001 >> deployed", "cleanup": None}
        _push_theirs(_teammate(tmp_path, remote), "main", {".sdlc/config.toml": CHANGED[0][1]}, "Move")
        assert _close(root, "001", capsys, monkeypatch, check_only=True)[1]["asks"] is False
        _git(root, "fetch", "-q", "origin")
        for _ in ("refreshed", "waits"):
            assert _close(root, "001", capsys, monkeypatch)[0] == 0
            assert _record(root)[branch]["approved"] == first
            _, out = _close(root, "001", capsys, monkeypatch, check_only=True)
            assert out["asks"] is True and "elsewhere" in out["question"], out
        assert _yes(root, "001", capsys, monkeypatch)[0] == 0
        assert "elsewhere" in _record(root)[branch]["approved"]["deploy"]
        assert _close(root, "001", capsys, monkeypatch, check_only=True)[1]["asks"] is False


    def test_a_proposal_nobody_was_asked_about_covers_no_command(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R22: a first run given no answer to its question proposes the change, which runs nothing,
        and leaves the deploy to be asked about before the run that would start it."""
        root = _repo(tmp_path, DEPLOY)
        _, branch = _shipped(root)
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        _merge(tmp_path, remote, fake, branch)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "echo 001 >> deployed" in out["refusals"][0] and out["done"] == []
        assert _yes(root, "001", capsys, monkeypatch)[0] == 0 and (root / "deployed").exists()


    def test_the_question_names_what_leaves_the_disk(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R22: what the change itself stops tracking is in the first question's preview, since the run
        that deletes it asks nothing, and in any later one; a base branch not fetched yet is said."""
        root = _repo(tmp_path)
        for name in (".env", "old.txt"):
            (root / name).write_text("kept here\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "two files")
        _git(root, "push", "-q", "origin", "main")
        tree, branch = _shipped(root)
        _git(tree, "rm", "-q", "--cached", ".env")
        _git(tree, "rm", "-q", "old.txt")
        (tree / ".env").unlink()
        with (tree / ".gitignore").open("a", encoding="utf-8") as f:
            f.write(".env\\n")
        _git(tree, "commit", "-q", "-am", "stop tracking them")
        gone = {"ignored": [".env"], "other": ["old.txt"]}
        named = ["Deleted from the main checkout (now ignored): .env",
                 "Deleted from the main checkout (removed): old.txt"]  # fmt: skip

        def check() -> dict:
            return _close(root, "001", capsys, monkeypatch, check_only=True)[1]

        out = check()
        assert out["deletes"] == gone and set(named) <= set(out["preview"].splitlines()), out
        assert _yes(root, "001", capsys, monkeypatch)[0] == 0
        # Asked again while it waits, the question still names them.
        record = root / ".git" / "sdlc-proposals.json"
        entry = _record(root)[branch]
        record.write_text(json.dumps({branch: {**entry, "approved": {"deploy": "x"}}}))
        out = check()
        assert out["asks"] is True and set(named) <= set(out["preview"].splitlines()), out
        record.write_text(json.dumps({branch: entry}))
        _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\\n"}, "Theirs")
        out = check()
        assert "isn't fetched" in out["deletes"]["unknown"]
        assert {k: out["deletes"][k] for k in gone} == gone
        _merge(tmp_path, remote, fake, branch)
        out = check()
        assert out["state"] == "merged" and "isn't fetched" in out["deletes"]["unknown"], out
        assert {k: out["deletes"][k] for k in gone} == gone
        _git(root, "fetch", "-q", "origin")
        assert check()["deletes"] == gone
        assert (root / ".env").exists() and _close(root, "001", capsys, monkeypatch)[0] == 0
        assert not (root / ".env").exists() and not (root / "old.txt").exists()


    '''
    s=s[:i]+body+new+s[k:]

    # lost commits: before the wrong-merge test
    sub('''@pytest.mark.parametrize("how, said", [("squash", "squashed"), ("merge", "merge commit")])
    def test_a_wrong''','''def _more(tree: Path) -> str:
        """Another ship of a proposed change: a commit its pull request doesn't hold."""
        (tree / "thing.txt").write_text("the change, fixed\\n", encoding="utf-8")
        _git(tree, "commit", "-q", "-am", "the fix")
        return _git(tree, "rev-parse", "HEAD")


    @pytest.mark.parametrize("how", ["rebase", "squash"])
    def test_a_commit_that_never_merged_is_never_lost(
        tmp_path, fake, remote, capsys, monkeypatch, how
    ) -> None:
        """R19, R20: shipped again, then the earlier head merged before close pushed the rest: `--check`
        and the run refuse before they write anything, `--unrecorded` too, and name the commit and the
        way on, which finishes the change and keeps the commit."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        fix = _more(tree)
        _merge(tmp_path, remote, fake, branch, how)
        flags = {"unrecorded": True} if how == "squash" else {}
        before = _git(root, "rev-parse", "main"), _refs(remote)
        for more in ({"check_only": True}, {}):
            code, out = _close(root, "001", capsys, monkeypatch, **more, **flags)
            why = " ".join(out["refusals"])
            assert code == 1 and "the fix" in why and "merged without" in why and not out["done"], out
            assert _git(root, "branch", "--contains", fix, "--format=%(refname:short)") == branch
            assert tree.exists() and (_git(root, "rev-parse", "main"), _refs(remote)) == before
        (back,) = [part for part in why.split("`") if "reset --keep" in part]
        _git(root, "branch", "kept", branch)
        subprocess.run(["sh", "-c", back], check=True, capture_output=True)
        assert _yes(root, "001", capsys, monkeypatch, **flags)[0] == 0 and not tree.exists()
        assert _git(root, "rev-parse", "kept") == fix


    def test_a_commit_made_while_it_finishes_is_never_lost(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R19: the branch is read again right before it is moved."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        _merge(tmp_path, remote, fake, branch)
        whole, made = sdlc.closing._step_take_base, []

        def late(c):
            made.append(_more(tree))
            return whole(c)

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, "_step_take_base", late)
            code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "the fix" in " ".join(out["refusals"]) and out["done"] == ["merge"], out
        assert _git(root, "rev-parse", branch) == made[0] and tree.exists()


    @pytest.mark.parametrize("stop", ["_pr_commit", "_push_change"])
    def test_a_refresh_stopped_before_its_push_still_finishes_what_merged(
        tmp_path, fake, remote, capsys, monkeypatch, stop
    ) -> None:
        """R19: the branch rebased and its new commit never pushed, then the earlier head merged: the
        same change on another base, so nothing would be lost and it finishes."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\\n"}, "Theirs")

        def killed(*args):
            raise Stopped

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, stop, killed)
            with pytest.raises(Stopped):
                _close(root, "001", capsys, monkeypatch)
        _merge(tmp_path, remote, fake, branch)
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and not tree.exists(), out


    @pytest.mark.parametrize("how, said", [("squash", "squashed"), ("merge", "merge commit")])
    def test_a_wrong''')
    sub('''    assert _record(root)[branch]["seen"]["problem"] == "shape"
        code, out''','''    assert _record(root)[branch]["seen"]["problem"] == "shape" and out["done"] == []
        assert "won't count it" in _said(root, capsys, monkeypatch)[0]
        code, out''')
    sub('''    _git(root, "reset", "-q", "--keep", "HEAD~2")
        fake.pr(n, merge''','''    fake.pr(n, merge''')
    # drops
    sub('''def _state(root: Path) -> tuple:
        """Everything''','''def test_a_pull_request_that_merges_as_it_is_withdrawn_is_no_drop(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R21: merged between close's reading and its withdrawal, which then finds none open: the
        change landed, so no drop is recorded."""
        root = _repo(tmp_path)
        tree, branch = _proposed(root, capsys, monkeypatch)
        assert _dropped(root, tree, branch, capsys)[0] == 0
        whole = sdlc.closing._checkout_refusals

        def merging(c):
            _merge(tmp_path, remote, fake, branch)
            return whole(c)

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, "_checkout_refusals", merging)
            code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 1 and "isn't a drop" in " ".join(out["refusals"]), out
        assert _line(root, "main") == ["init"] and tree.exists()


    @pytest.mark.parametrize("opened", [False, True])
    def test_a_change_pushed_and_never_recorded_as_proposed_can_be_dropped(
        tmp_path, fake, remote, capsys, monkeypatch, opened
    ) -> None:
        """R21: a first run stopped past its push, before its pull request or before recording it: the
        drop goes through, and closing it withdraws the one it finds."""
        root = _repo(tmp_path)
        tree, branch = _shipped(root)

        def killed(c):
            raise Stopped

        with monkeypatch.context() as m:
            m.setattr(sdlc.closing, "_tell_github", killed)
            with pytest.raises(Stopped):
                _close(root, "001", capsys, monkeypatch)
        entry = _record(root)[branch]
        assert entry["pushed"] and "number" not in entry
        if opened:
            _tracker(root).propose({**CHANGE, "branch": branch, "sha": entry["close"]})
        code, out = _dropped(root, tree, branch, capsys)
        assert code == 0 and out["reached"] == "shipped", out
        code, out = _close(root, "001", capsys, monkeypatch)
        assert code == 0 and _line(root, "main")[0] == f"Drop {branch}", out
        assert [p["state"] for p in fake()["prs"]] == (["CLOSED"] if opened else [])
        assert not tree.exists() and _record(root) == {}


    def _state(root: Path) -> tuple:
        """Everything''')
    # trailers
    sub('''def test_a_refresh_keeps_the_author_date(''','''def test_only_another_ship_measures_the_change_again(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R16: a new `Close` for a moved base alone keeps the first one's measured trailers; one for a
        change shipped again carries its own."""
        root = _repo(tmp_path)
        now = ["first"]
        monkeypatch.setattr(sdlc.closing, "measure_change", lambda *a, **k: [f"Sdlc-Totals: {now[0]}"])

        def totals() -> list[str]:
            said = _git(remote, "show", "-s", "--format=%B", branch).splitlines()
            return [line for line in said if line.startswith("Sdlc-Totals")]

        tree, branch = _proposed(root, capsys, monkeypatch)
        now[0] = "second"
        _push_theirs(_teammate(tmp_path, remote), "main", {"theirs.txt": "x\\n"}, "Theirs")
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        assert _line(remote, branch)[2] == "Theirs" and totals() == ["Sdlc-Totals: first"]
        _more(tree)
        assert _close(root, "001", capsys, monkeypatch)[0] == 0
        assert totals() == ["Sdlc-Totals: second"]


    def test_a_refresh_keeps_the_author_date(''')
    # tracker head
    sub('''@pytest.mark.parametrize("state", ["OPEN", "MERGED", "CLOSED"])
    def test_proposal_reads''','''def test_auto_merge_is_only_for_the_commit_close_pushed(tmp_path, fake) -> None:
        """R5: the commit is named, so GitHub refuses once somebody pushed another over it."""
        out = _tracker(tmp_path).propose(CHANGE)
        assert any("head=a" in call for call in fake.ran("api", "graphql"))
        fake.pr(out["number"], autoMergeRequest=None, headRefOid="theirs")
        out = _tracker(tmp_path).propose({**CHANGE, "title": None, "body": None})
        assert out["error"] is None and out["auto_merge"] is False and "head" in out["why"]
        assert fake()["prs"][0]["autoMergeRequest"] is None


    @pytest.mark.parametrize("state", ["OPEN", "MERGED", "CLOSED"])
    def test_proposal_reads''')
    # status
    sub('''        ({}, "waiting on review", None),
    ''','''        ({}, "waiting on review", "/sdlc:close 001 once it has merged"),
            ({"auto_merge": False}, "waiting on review, auto-merge is off", "Rebase and merge"),
    ''')
    p.write_text(s)
    p=Path("tests/conftest.py"); s=p.read_text()
    sub('''        one = next(p for p in st["prs"] if f"id={p['id']}" in args)
    ''','''        one = next(p for p in st["prs"] if f"id={p['id']}" in args)
            wanted = next((a[5:] for a in args if a.startswith("head=")), None)
            if "expectedHeadOid" in asked and pr_shape(one)["headRefOid"] not in (None, wanted):
                print("gh: Head sha didn't match expected head oid.", file=sys.stderr)
                done(1)
    ''')
    p.write_text(s)
    EOF
    uv run --group dev ruff format tests; uv run --group dev ruff check tests
    uv run --group dev pytest -q tests/test_pull_request.py -k "local_close_stays or never_lost or still_finishes or wrong_merge or withdrawn_is_no or recorded_as_proposed or measures_the_change or commit_close_pushed or say_what_a or changed_command or approves_nothing or covers_no or leaves_the_disk" 2>&1 | grep -E "^E   +[A-Z]|^FAILED|passed|failed" | cut -c1-330
Exit: 0
Output:
    E       KeyError: 'deletes'
    E           AssertionError:
    FAILED tests/test_pull_request.py::test_auto_merge_is_only_for_the_commit_close_pushed
    FAILED tests/test_pull_request.py::test_only_another_ship_measures_the_change_again
    FAILED tests/test_pull_request.py::test_a_commit_that_never_merged_is_never_lost[rebase]
    FAILED tests/test_pull_request.py::test_a_commit_that_never_merged_is_never_lost[squash]
    FAILED tests/test_pull_request.py::test_a_commit_made_while_it_finishes_is_never_lost
    FAILED tests/test_pull_request.py::test_a_wrong_merge_is_refused_then_finished_unrecorded[squash-squashed]
    FAILED tests/test_pull_request.py::test_a_wrong_merge_is_refused_then_finished_unrecorded[merge-merge commit]
    FAILED tests/test_pull_request.py::test_a_pull_request_that_merges_as_it_is_withdrawn_is_no_drop
    FAILED tests/test_pull_request.py::test_a_changed_command_is_asked_again[False-deploy]
    FAILED tests/test_pull_request.py::test_a_changed_command_is_asked_again[False-cleanup]
    FAILED tests/test_pull_request.py::test_a_changed_command_is_asked_again[True-deploy]
    FAILED tests/test_pull_request.py::test_a_changed_command_is_asked_again[True-cleanup]
    FAILED tests/test_pull_request.py::test_a_run_that_waits_approves_nothing_new
    FAILED tests/test_pull_request.py::test_a_proposal_nobody_was_asked_about_covers_no_command
    FAILED tests/test_pull_request.py::test_the_question_names_what_leaves_the_disk
    FAILED tests/test_pull_request.py::test_status_and_the_board_say_what_a_proposed_change_waits_on
    16 failed, 6 passed, 106 deselected in 42.31s
    [This command modified 1 file you've previously read: tests/test_pull_request.py. Call Read before editing.]

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s)
    sub("tests/test_pull_request.py",[('lambda *a, **k: [f"Sdlc-Totals: {now[0]}"]','lambda *a: ({"coverage": "full"}, [f"Sdlc-Totals: {now[0]}"])')])
    sub("scripts/trackers/github.py",[
    ('''# merges at once a pull request nothing blocks. The mutation refuses such a one instead.
    AUTO_MERGE = (
        "mutation($id: ID!) { enablePullRequestAutoMerge(input: "
        "{pullRequestId: $id, mergeMethod: REBASE}) { clientMutationId } }"
    )
    ''','''# merges at once a pull request nothing blocks. The mutation refuses such a one instead, and one
    # whose head isn't the commit named, which somebody pushed since.
    AUTO_MERGE = (
        "mutation($id: ID!, $head: GitObjectID) { enablePullRequestAutoMerge(input: "
        "{pullRequestId: $id, expectedHeadOid: $head, mergeMethod: REBASE}) { clientMutationId } }"
    )
    '''),
    ('''        on, why = self._auto_merge(pr)
    ''','''        on, why = self._auto_merge(pr, change["sha"])
    '''),
    ('''    def _auto_merge(self, pr: dict) -> tuple[bool, str | None]:
            """Turn on auto-merge by rebase for `pr`, unless it is on already: (on, why not)."""
    ''','''    def _auto_merge(self, pr: dict, head: str) -> tuple[bool, str | None]:
            """Turn on auto-merge by rebase for `pr` while its head is the commit `head`, unless it is
            on already: (on, why not)."""
    '''),
    ('''        made = self._gh("api", "graphql", "-f", f"id={pr['id']}", "-f", f"query={AUTO_MERGE}")
    ''','''        made = self._gh("api", "graphql", "-f", f"id={pr['id']}", "-f", f"head={head}",
                            "-f", f"query={AUTO_MERGE}")  # fmt: skip
    '''),
    ('''the one already open from it up to date, then turn on auto-merge by rebase:
            `{number, url, auto_merge, why, error}`. `why`''','''the one already open from it up to date, then turn on auto-merge by rebase for the
            pushed commit `change["sha"]`: `{number, url, auto_merge, why, error}`. `why`'''),
    ])
    sub("scripts/sdlc.py",[
    ('''        help="finish a change its pull request merged in another shape, which nothing counts",
        ),
    )
    def cli_close(root: Path, home: Path, args) -> int:
        return closing.cmd_close(root, args.id, args.check, args.unrecorded)
    ''','''        help="finish a change its pull request merged in another shape, which nothing counts",
        ),
        arg(
            "--approved",
            metavar="KEY",
            help="--check's `approves`, once its question was answered yes: the deploy and cleanup "
            "commands it named",
        ),
    )
    def cli_close(root: Path, home: Path, args) -> int:
        return closing.cmd_close(root, args.id, args.check, args.unrecorded, args.approved)
    '''),
    ('''    pull request's link; None with no record. It is what close last saw, never what GitHub says
        now, so a merge shows only as the wait it was until close reads it."""
    ''','''    pull request's link; None with no record. It is what close last saw, never what GitHub says
        now, so a merge shows only as the wait it was until close reads it, and the wait names close."""
    '''),
    ('''    else:
            said = "waiting on review"
        return {"said": said, "url": url}
    ''','''    elif seen.get("auto_merge") is False:
            said = f"waiting on review, auto-merge is off: once approved, {BY_HAND_MERGE}, then {again}"
        else:
            said = f"waiting on review: {again} once it has merged"
        return {"said": said, "url": url}
    '''),
    ('''def proposal_said(change: str,''','''# What a person does to a pull request GitHub won't merge by itself: never a squash.
    BY_HAND_MERGE = "Rebase and merge on GitHub"


    def proposal_said(change: str,'''),
    ])
    sub("scripts/closing.py",[
    ('''        self.shown: dict = {}  # the deploy and cleanup plans `--check` could show
    ''','''        self.shown: dict = {}  # the deploy and cleanup plans `--check` could show
            self.asked: str | None = None  # `--approved`: the commands its question named, a key
    '''),
    ('''    root: Path, ident: str | None, check_only: bool = False, unrecorded: bool = False
    ) -> int:
    ''','''    root: Path,
        ident: str | None,
        check_only: bool = False,
        unrecorded: bool = False,
        approved: str | None = None,
    ) -> int:
    '''),
    ('''    pull request instead (`_close_pr()`); `unrecorded` is that way's `--unrecorded`."""
    ''','''    pull request instead (`_close_pr()`); `unrecorded` and `approved` are that way's flags."""
    '''),
    ('''        argv += ["--unrecorded"] if unrecorded else []
    ''','''        argv += ["--unrecorded"] if unrecorded else []
            argv += ["--approved", approved] if approved else []
    '''),
    ('''    c.tidy = unrecorded
        if not''','''    c.tidy, c.asked = unrecorded, approved
        if not'''),
    ('''                argv = [branch, *(["--unrecorded"] if c.tidy else [])]
                    return _handoff(main, argv, "merged"''','''                return _handoff(main, _same_run(c), "merged"'''),
    ('''        return _handoff(main, [c.branch], "merged", report)
    ''','''        return _handoff(main, _same_run(c), "merged", report)
    '''),
    ('''def _merged_scripts(main: Path,''','''def _same_run(c: _Close) -> list[str]:
        """This run's arguments, for the script it hands the rest to."""
        return [
            c.branch, *(["--unrecorded"] if c.tidy else []),
            *(["--approved", c.asked] if c.asked else []),
        ]  # fmt: skip


    def _merged_scripts(main: Path,'''),
    ('''    # What `--check` could show, read before the fetch: a deploy or a cleanup this run finds after
        # it that no question named is refused, and the next question names it.
        c.shown = _plans(c)
    ''','''    # What `--check` shows, read before the fetch. Only what a yes named is ever recorded as
        # approved or run (`_agreed()`), whatever the fetch, here or anyone's, brings.
        c.shown = _plans(c)
    '''),
    ('''    """The commands `_plans()` runs, `{deploy, cleanup}`, each None when none runs: what a yes to
        the question covers, kept in the record's `approved`."""
        wipe = plans["cleanup"]
        return {
            "deploy": plans["deploy"]["command"] if plans["deploy"] else None,
            "cleanup": wipe["command"] if wipe and wipe["runs"] else None,
        }
    ''','''    """The commands `_plans()` runs, `{deploy, cleanup}`, each None when none runs: what a yes to
        the question covers, kept in the record's `approved`."""
        wipe = plans["cleanup"]
        return {
            "deploy": plans["deploy"]["command"] if plans["deploy"] else None,
            "cleanup": wipe["command"] if wipe and wipe["runs"] else None,
        }


    def _commands_key(commands: dict) -> str:
        """`commands` as the key `--check` prints with its question and the run takes back in
        `--approved`, so the run knows which ones the yes was given on."""
        return hashlib.sha256(json.dumps(commands, sort_keys=True).encode("utf-8")).hexdigest()[:16]


    def _agreed(c: _Close, commands: dict) -> bool:
        """Whether a yes named exactly `commands`: the one just given, when the run carries its key,
        else the one the record keeps, where none at all is a yes to no command."""
        if c.asked:
            return c.asked == _commands_key(commands)
        return commands == ((c.entry or {}).get("approved") or {"deploy": None, "cleanup": None})


    def _approving(c: _Close, commands: dict) -> dict:
        """What a run that carries a yes adds to the record: `approved`, those `commands`, or nothing
        when the yes was given on others or the run carries none."""
        return {"approved": commands} if c.asked and _agreed(c, commands) else {}
    '''),
    ('''    return _save(c, **made, approved=_commands(c.shown), seen=seen,
                     told=commit if again and told == old else told)  # fmt: skip
    ''','''    return _save(c, **made, **_approving(c, _commands(c.shown)), seen=seen,
                     told=commit if again and told == old else told)  # fmt: skip
    '''),
    ('''    if err := _save(c, seen=_seen(answer), approved=_commands(c.shown)):
    ''','''    if err := _save(c, seen=_seen(answer), **_approving(c, _commands(c.shown))):
    '''),
    ('''BY_HAND_MERGE = "once it is approved and its checks pass, press *Rebase and merge* on GitHub"


    ''',''),
    ('''        c.report["next"] = f"auto-merge is off: {BY_HAND_MERGE}, then /sdlc:close {number}"
    ''','''        c.report["next"] = (f"auto-merge is off: once it is approved and its checks pass, "
                                f"{sdlc.BY_HAND_MERGE}, then /sdlc:close {number}")  # fmt: skip
    '''),
    ('''UNCOUNTED = "so release,''','''def _unmerged(c: _Close) -> list[str]:
        """The refusal for work on the change's branch that its pull request merged without, listed
        with the way on: it was shipped again, and GitHub merged the earlier head before close pushed
        the rest. Finishing would move or remove the branch, and those commits with it. Read against
        the commit close last pushed, since that is what merged; the same change on another base, which
        a stopped refresh leaves, loses nothing."""
        main, pushed, pr = c.main, c.entry["pushed"], f"#{c.entry['number']}"
        tip = sdlc._git(main, "rev-parse", f"refs/heads/{c.branch}") or ""
        ours = f"{pushed}^"
        for held in (ours, c.trunk, *([c.tip] if _held_here(main, c.tip) else [])):
            if sdlc._git(main, "merge-base", "--is-ancestor", tip, held) is not None:
                return []
        said = metrics_of(main, pushed)
        now = c.tip if _held_here(main, c.tip) else c.trunk
        since = sdlc._git(main, "merge-base", tip, now) or ""
        if said and _same_change(main, (said, ours), (since, tip)):
            return []
        listed = sdlc._git(main, "log", "--format=%h %s", "--cherry-pick", "--right-only",
                           f"{ours}...{tip}", "--not", now) or tip  # fmt: skip
        return [
            f"{pr} merged without work {c.branch} holds, which finishing would remove: "
            f"{'; '.join(listed.splitlines())}. Keep it on a branch of its own (`git -C {c.tree} branch "
            f"<name>`), put the change back to what merged with `git -C {c.tree} reset --keep "
            f"{sdlc._git(main, 'rev-parse', ours) or ours}`, and close again; then open a change for "
            "it and `git cherry-pick` those commits there"
        ]


    UNCOUNTED = "so release,'''),
    ])
    EOF
    grep -n "^import\|^from" scripts/closing.py; grep -n "parse_trailers" scripts/*.py | head -5; grep -n "commits. already\|closing\.\(BY_HAND\)" -r tests scripts
Exit: 1
Output:
    49:import json
    50:import os
    51:import platform
    52:import re
    53:import secrets
    54:import subprocess
    55:import sys
    56:import tempfile
    57:import threading
    58:from collections.abc import Iterator
    59:from contextlib import ExitStack, contextmanager, suppress
    60:from datetime import UTC, date, datetime, timedelta
    61:from datetime import time as dtime
    62:from pathlib import Path
    64:import frontmatter
    scripts/closing.py:726:        sdlc.metrics.parse_trailers(sdlc._git(main, "show", "-s", "--format=%B", branch) or "")
    scripts/metrics.py:12:    parse_trailers(body)                          -> dict | None
    scripts/metrics.py:2290:def parse_trailers(body: str | None) -> dict | None:
    scripts/retro.py:1386:                fields = (sdlc.metrics.parse_trailers(line) or {}).get("spec") if line else None
    scripts/retro.py:4524:        rec["metrics"] = sdlc.metrics.parse_trailers(body)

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
    sub("scripts/closing.py",[
    ("import json\nimport os\n","import hashlib\nimport json\nimport os\n"),
    ('''    said = metrics_of(main, pushed)
        now =''','''    body = sdlc._git(main, "show", "-s", "--format=%B", pushed)
        said = (sdlc.metrics.parse_trailers(body) or {}).get("base")
        now ='''),
    ('''    """Tidy up a change GitHub has merged: bring the base branch here to the remote's, check the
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
    ''','''    """Tidy up a change GitHub has merged: check that nothing on its branch stayed behind and the
        shape it merged in, bring the base branch here to the remote's, put the change's branch on its
        merged commit, then mirror it, open its deploy, and remove its worktree and branch as a local
        close does. It commits nothing, pushes nothing and forces nothing, runs only the deploy and
        the cleanup a yes named, and a rerun picks up where a stop left it."""
        refusals = _local_ahead(c) + ([] if c.entry.get("landed") else _open_deploys(c))
        if refusals := refusals + _unmerged(c):
            return _refuse(c, *refusals)
        if not c.tidy and (why := _merged_shape(c)):
            _save(c, seen=_seen(c.answer, problem="shape"))
            return _refuse(
                c, f"{why}, {UNCOUNTED}. Nothing here was changed. `sdlc.py close {_number(c)} "
                   "--unrecorded` archives it and removes its worktree and branch, and says so on "
                   "nothing else",
            )  # fmt: skip
        now = _plans(c)
        ran = _commands(now)
        if not _agreed(c, ran):
            named = " and ".join(v for v in ran.values() if v) or "none"
            return _refuse(
                c,
                f"{c.trunk} came with another deploy or cleanup than the last yes named (now {named}): "
                "close again, and it asks with the new one",
            )
        if (more := _approving(c, ran)) and (err := _save(c, **more)):
            return _refuse(c, err)
    '''),
    ('''    number = _number(c)
        if why := _merged_shape(c):
            _save(c, seen=_seen(c.answer, problem="shape"))
            return (
                f"{why}, {UNCOUNTED}. Nothing here was removed. `sdlc.py close {number} --unrecorded` "
                "archives it and removes its worktree and branch, and says so on nothing else"
            )
        # The branch goes''','''    # Read again right before the branch moves: a session may have committed there since.
        if left := _unmerged(c):
            return left[0]
        # The branch goes'''),
    ('''    entry, sha = c.entry, c.answer.get("sha")
        if _merged_shape(c) is None:
    ''','''    entry, sha = c.entry, c.answer.get("sha")
        if left := _unmerged(c):
            return left[0]
        if _merged_shape(c) is None:
    '''),
    ('''    if said == "merged":
            return _refuse(c, f"#{entry['number']} merged, so {c.branch} landed and isn't a drop: undo "
                              f"it with `git reset --keep {entry['commit'][:10]}` in {c.tree}, then "
                              f"/sdlc:close {_number(c)}")  # fmt: skip
    ''','''    landed = (f"its pull request merged, so {c.branch} landed and isn't a drop: undo it with `git "
                  f"reset --keep {entry.get('commit', '')[:10]}` in {c.tree}, then /sdlc:close "
                  f"{_number(c)}")  # fmt: skip
        if said == "merged":
            return _refuse(c, landed)
    '''),
    ('''        c.report["done"].append("withdraw pull request")
    ''','''        # None open to withdraw, where one was just read: it was closed, or it merged, since.
            if gone["number"] is None and said is not None:
                if why := _read_proposal(c):
                    return _refuse(c, why)
                if c.answer["state"] == "merged":
                    return _refuse(c, landed)
            c.report["done"].append("withdraw pull request")
    '''),
    ('''        and entry.get("approved") == _commands(c.shown)
    ''','''        and _agreed(c, _commands(c.shown))
    '''),
    ('''    entry = c.entry or {}
        return (
            not c.tidy
    ''','''    return (
            not c.tidy
    '''),
    ('''        report["refusals"] += [] if c.entry.get("landed") else _open_deploys(c)
    ''','''        report["refusals"] += [] if c.entry.get("landed") else _open_deploys(c)
            report["refusals"] += _unmerged(c)
    '''),
    ('''    if c.state != "proposed" and sdlc._git(c.main, "rev-parse", c.trunk) != c.tip:
            lines = [*_base_moves(c), *([""] if lines else []), *lines]
        report["asks"] = not _covered(c, again)
        if report["asks"]:
            report["question"] = _question(c, step)
            report["preview"] = sdlc._preview_cut("\\n".join(lines) or report.get("next", ""), None)
    ''','''    elif c.state == "proposed":
            lines = [report["next"]]
        # First, so a long pull request never cuts them off.
        if moves := _base_moves(c):
            lines = [*moves, *([""] if lines else []), *lines]
        report["asks"] = not _covered(c, again)
        if report["asks"]:
            report["question"] = _question(c, step)
            report["approves"] = _commands_key(ran)
            report["preview"] = sdlc._preview_cut("\\n".join(lines), None)
    '''),
    ])
    p=Path("scripts/closing.py"); s=p.read_text()
    i=s.index("def _base_moves("); j=s.index("# ------------------------------------------------ what a repo needs first")
    s=s[:i]+'''def _base_moves(c: _Close) -> list[str]:
        """What this run and the one that finishes the change do to the main checkout, for the preview:
        that the base branch moves, when it does now, and each file its moves delete from the disk,
        the change's own among them, since the run that lands those asks nothing. `deletes` holds
        them, with `unknown` beside them while the remote's base branch isn't fetched."""
        moves = c.state != "proposed" and sdlc._git(c.main, "rev-parse", c.trunk) != c.tip
        held = _held_here(c.main, c.tip)
        since = sdlc._git(c.main, "merge-base", c.trunk, c.branch) or c.trunk
        found = [_ff_deletions(c.main, c.tree, since, c.branch)]
        found += [_ff_deletions(c.main, c.tree, c.trunk, c.tip)] if moves and held else []
        gone = {key: sorted({p for each in found for p in each.get(key, [])})
                for key in ("ignored", "other")}  # fmt: skip
        # Another change's removal of a file this one ignores is the one deletion, said once.
        gone["other"] = [p for p in gone["other"] if p not in gone["ignored"]]
        unknown = [each["unknown"] for each in found if "unknown" in each]
        said = [f"{c.trunk} moves to {c.remote}'s {c.tip[:10]}."] if moves and held else []
        if moves and not held:
            unknown.append(f"{c.remote}'s {c.trunk} isn't fetched yet")
            said = [f"{c.trunk} moves to {c.remote}'s {c.tip[:10]}, not fetched yet, so what others' "
                    "changes there delete from the main checkout can't be listed."]  # fmt: skip
        if moves or any(gone.values()) or unknown:
            c.report["deletes"] = {**gone, **({"unknown": "; ".join(unknown)} if unknown else {})}
        for key, why in (("ignored", "now ignored"), ("other", "removed")):
            said += [f"Deleted from the main checkout ({why}): {p}" for p in gone[key]]
        return said


    '''+s[j:]
    p.write_text(s)
    EOF
    sed -i.bak 's/x/x/' /dev/null 2>/dev/null; uv run --group dev ruff format scripts tests; uv run --group dev ruff check scripts tests; git diff --stat -- scripts | tail -1
Exit: 0
Output:
    2902 |         f"{'; '.join(listed.splitlines())}. Keep it on a branch of its own (`git -C {c.tree} branch "
         |                                                                                                     ^
    2903 |         f"<name>`), put the change back to what merged with `git -C {c.tree} reset --keep "
    2904 |         f"{sdlc._git(main, 'rev-parse', ours) or ours}`, and close again; then open a change for "
         |

    E501 Line too long (126 > 100)
       --> scripts/trackers/github.py:255:101
        |
    253 |         """Open a pull request from the pushed `change["branch"]` into `change["base"]`, or bring
    254 |         the one already open from it up to date, then turn on auto-merge by rebase for the
    255 |         pushed commit `change["sha"]`: `{number, url, auto_merge, why, error}`. `why` is GitHub's reason when auto-merge stays
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^
    256 |         off, which is never a failure; `error` why there is no pull request. A None `title` leaves
    257 |         an open one's text as it is. With `withdraw`, a reason, it closes the open one with that
        |

    Found 2 errors.
     8 files changed, 1814 insertions(+), 82 deletions(-)
    [This command modified 2 files you've previously read: tests/test_pull_request.py, scripts/closing.py. Call Read before editing.]

### Call 21

Command:
    uv run --group dev pytest -q tests/test_pull_request.py 2>&1 | grep -E "^E   +[A-Z]|^FAILED|passed|failed|^tests.*Error" | cut -c1-420
Exit: 0
Output:
    127 passed, 1 skipped in 191.82s (0:03:11)

### Call 22

Command:
    sed -n 138,190p skills/close/SKILL.md; sed -n 50,62p skills/status/SKILL.md; sed -n 352,370p scripts/board.html; grep -n "\.d-head\b" -A6 scripts/board.html | head -20; sed -n 170,185p AGENTS.md; grep -n "through a pull\|_close_pr\|--unrecorded\|approved" docs/CONTRIBUTING.md docs/FEATURES.md docs/REFERENCE.md | cut -c1-200; sed -n 40,64p docs/PROCESS.md; sed -n 385,405p docs/REFERENCE.md; grep -n "SKILL_BUDGET\|bytes\|budget" tests/test_skills.py | head; sed -n 1,46p scripts/closing.py | grep -n "pull request" -A8
Exit: 0
Output:
    1497:        assert size <= ceiling, f"{name}'s SKILL.md is {size} bytes, past its {ceiling}"
    9:`_hand_back()`), and `_push()` with `_push_plan()`. Landing through a pull request (527, `[git]
    10-land = "pr"`) is here too, from `_through_pr()` down: `cmd_close()` hands such a change to
    11-`_close_pr()`, which proposes it (`_propose()`), waits on it, or finishes it once GitHub merged
    12-it (`_finish()`, whose steps are `_finish_steps()`). A local close runs none of it, and
    13-`cmd_pr_check()` says what a repo needs first. This repo lists the file in `[review] sensitive`,
    14-read from the base branch, so a change touching it is reviewed at full depth with the security
    15-reviewer, while a change elsewhere in `sdlc.py` can stay light.
    16-
    17-The line between here and `sdlc.py` is a rule `tests/test_modules.py` holds: a function lives
    --
    34:lease naming the exact commit expected there. While a change waits on its pull request, its `Close`
    35-commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local branch, whose
    36-folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop is safe to
    37-rerun, and close never merges, approves or rebases on GitHub. Close holds `_main_lock()` from its
    38-merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
    39-`LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so
    40-and the parent lets its own lock go; `fcntl` and `msvcrt` are imported only inside the functions
    41-that need them.
    42-The measure step reads a factory run's files on the change's branch through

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
    p=Path("scripts/closing.py"); s=p.read_text()
    i=s.index('    return [\n        f"{pr} merged without work {c.branch} holds'); j=s.index("UNCOUNTED = ")
    s=s[:i]+'''    back = sdlc._git(main, "rev-parse", ours) or ours
        return [
            f"{pr} merged without work {c.branch} holds, which finishing would remove: "
            f"{'; '.join(listed.splitlines())}. Keep it on a branch of its own (`git -C {c.tree} "
            f"branch <name>`), put the change back to what merged with `git -C {c.tree} reset --keep "
            f"{back}`, and close again; then open a change for it and `git cherry-pick` those commits "
            "there"
        ]


    '''+s[j:]
    p.write_text(s)
    sub("scripts/trackers/github.py",[('''`: `{number, url, auto_merge, why, error}`. `why` is GitHub's reason when auto-merge stays
            off, which is never a failure; `error` why there is no pull request. A None `title` leaves
            an open one's text as it is. With `withdraw`, a reason, it closes the open one with that
            comment instead, and having none is fine. It never merges, approves or reviews."""''','''`: `{number, url, auto_merge, why, error}`. `why` is
            GitHub's reason when auto-merge stays off, which is never a failure; `error` why there is no
            pull request. A None `title` leaves an open one's text as it is. With `withdraw`, a reason,
            it closes the open one with that comment instead, and having none is fine, `number` None
            then. It never merges, approves or reviews."""''')])
    sub("tests/test_proposal_lifecycle.py",[('None: None, "proposed": "waiting on review",','None: None, "proposed": "waiting on review: /sdlc:close 001 once it has merged",')])
    EOF
    uv run --group dev ruff check .; uv run --group dev ruff format .
    uv run --group dev pytest -q tests/test_proposal_lifecycle.py tests/test_deploy_lifecycle.py tests/test_stage_lifecycle.py tests/test_modules.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-420
Exit: 0
Output:
    All checks passed!
    468 files left unchanged
    E           KeyError: 'number'
    E           KeyError: 'number'
    E           KeyError: 'number'
    E       AssertionError: closing._base_moves reads the state: list it
    E       assert not ['closing._base_moves reads the state: list it']
    FAILED tests/test_proposal_lifecycle.py::test_every_reader_says_what_its_cell_does[None]
    FAILED tests/test_proposal_lifecycle.py::test_every_reader_says_what_its_cell_does[proposed]
    FAILED tests/test_proposal_lifecycle.py::test_every_reader_says_what_its_cell_does[stale]
    FAILED tests/test_proposal_lifecycle.py::test_no_reader_of_the_state_is_left_out
    4 failed, 267 passed in 110.01s (0:01:50)
    [This command modified 1 file you've previously read: scripts/closing.py. Call Read before editing.]

### Call 24

Command:
    git grep -n "from the .Close. commit\|after the push\|→ /sdlc:close\|waiting on review\|the \`Close\` commit, under\|same lock" -- docs AGENTS.md README.md skills guide scripts plugins/factory/README.md evals | cut -c1-210; git grep -n "enablePullRequest\|propose(change)\|--unrecorded\|auto-merge" -- docs AGENTS.md README.md | cut -c1-200; grep -n "propose(change)" -A22 docs/CONTRIBUTING.md; grep -n "awk\|400\|100" tests/test_modules.py tests/test_feature_map.py tests/test_defaults.py | grep -i agents | head
Exit: 0
Output:
    436-  open one with that comment. It never merges, approves or reviews, and never opens a second;
    437-- `proposal(ref)`: one pull request read by number or branch: `{number, url, state, head, sha,
    438-  approvals, checks, mergeable, auto_merge, why}`, `state` being `open`, `merged`, `closed` or
    439-  `unknown`, which is what an unreadable one is, always with a `why`. With `ref` None, what the repo
    440-  allows: `{rebase, squash, merge, auto_merge, signed_in, why}`, each None when it couldn't be read;
    441-- `closing(numbers)`: the lines that close those issues as the pull request holding them merges,
    442-  since the keyword is the host's: core puts them at the top of its text. Reads no network;
    443-- `owns(change)`: why the issue with the change's number isn't the one it was numbered from, or
    444-  None: a pull request that says `Closes #N` closes it as it merges. Read before a first proposal.
    445-
    446-A tracker that reads the issues people file has `intake()`. The commands that read or mark issues
    447-go through `_intake_tracker()`, which refuses a tracker without it: `intake` (`intake()`,
    448-`dangling()`), `closes` and ship's `preflight` (`titles()`), `needs-info` (`needs_info()`), and
    449-`mark-triaged` and `sync` (`mark()`, `open_marks()`, `open_numbers()`, `unmark()`, and
    450-`closed_by()`). Close is the exception: once a change has landed, its record step marks issues
    451-whenever the tracker has `mark()`, with or without `intake()`, calling `mark()`, `open_marks()`,
    452-`open_numbers()`, `unmark()` and `closed_by()`. `closed_by()` is also read on its own, whenever
    453-the tracker has it. Core says what the repo records about each issue
    tests/test_feature_map.py:363:def test_agents_md_fits_100_columns() -> None:
    tests/test_feature_map.py:364:    """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""

### Call 25

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s)
    sub("tests/test_proposal_lifecycle.py",[
    ('''lambda ask: asked.append(ask) or {"error": None}''','''lambda ask: asked.append(ask) or withdrawn'''),
    ('''    found = sdlc.tracker(root, c.cfg)
        with monkeypatch.context() as m:
            m.setattr(found, "propose"''','''    found = sdlc.tracker(root, c.cfg)
        withdrawn = {"error": None, "number": (c.entry or {}).get("number")}
        with monkeypatch.context() as m:
            m.setattr(found, "propose"'''),
    ('''def _told_landed(''','''def _moving(root: Path, state, capsys, monkeypatch) -> bool:
        """Whether the preview says that the run moves the base branch, the remote's being ahead."""
        c = closing._close_target(root, root, "001", True, False)
        c.state, c.tip, c.remote = state, "0" * 40, "origin"
        return any("moves to origin's" in line for line in closing._base_moves(c))


    def _told_landed('''),
    ('''    "closing._step_archive": (_told_landed, {''','''    "closing._base_moves": (_moving, {
            None: True, "proposed": False, "stale": True, "merged": True, "closed": True,
        }),
        "closing._step_archive": (_told_landed, {'''),
    ])
    sub("scripts/board.html",[('''.d-head a.d-issue { color: var(--ink); }
    ''','''.d-head a.d-issue { color: var(--ink); }
    /* The issue's and the pull request's buttons (527), as far apart as the head's own parts. */
    #d-links { display: flex; flex-wrap: wrap; gap: 6px 10px; }
    ''')])
    sub("docs/REFERENCE.md",[
    ('''close` runs it once for a shipped change, from the main checkout, after the push (or the nudge)
    and before the cleanup, with thirty minutes to finish, and `/sdlc:close`'s question names it. A
    ''','''close` runs it once for a shipped change, from the main checkout, after the push (or the nudge)
    and before the cleanup, with thirty minutes to finish, and `/sdlc:close`'s question names it.
    Through a pull request (`[git] land = "pr"`), that is after GitHub's merge, in the close that finds
    it merged, which pushes nothing. A
    '''),
    ('''- `deploying`, from the `Close` commit, written under the same lock, until the command returns,
      with its `command` and when (`at`). Close''','''- `deploying`, from the `Close` commit, written under the same lock, until the command returns,
      with its `command` and when (`at`). Through a pull request the `Close` commit is made when the
      change is proposed, and the record only once it has merged, by the close that finishes it
      (`record landing`). Close'''),
    ('''train's gate, and a factory landing in flight on its change's line. While''','''train's gate, and a factory landing in flight on its change's line. A shipped change with a pull
    request recorded says what it waits on instead, with its next step and its URL, as *Landing through
    a pull request* below `[git]` gives it. While'''),
    ('''One yes covers all of that for the change. Close asks again only when what it named has changed: the
    change was shipped again, or the deploy or cleanup command is another. `/sdlc:status` and the board
    show a proposed change under Landing as `waiting on review`, with its URL, from what close last saw.
    They never ask GitHub, so run close to find out whether it merged.
    ''','''One yes covers all of that for the change. Close asks again only when what it named has changed: the
    change was shipped again, or the deploy or cleanup command is another. `close --check` prints
    `approves` with its question, a key to the two commands it named, and the run that follows a yes
    takes it as `--approved <key>`. A finishing run whose commands no yes named refuses before it changes
    anything, however they reached this checkout. The first question's preview also names each file the
    change itself takes off the main checkout's disk when it lands (`deletes`), since the run that does
    it asks nothing.

    `/sdlc:status` and the board show a proposed change under Landing as `waiting on review: /sdlc:close
    NNN once it has merged`, with its URL, from what close last saw; with auto-merge refused or off, that
    a person merges it on GitHub. They never ask GitHub, so run close to find out whether it merged.

    A change shipped again while it waits can lose the race: GitHub merges the earlier commits before
    close pushes the new ones. Close then refuses to finish, `--unrecorded` too, lists what didn't merge
    and says how to keep it on a branch of its own.
    '''),
    ])
    sub("AGENTS.md",[('''`DEPLOY_RECORD` in the git common dir, holds it `deploying` from the `Close` commit, under the
    same lock, then''','''`DEPLOY_RECORD` in the git common dir, holds it `deploying` from the `Close` commit, under the
    same lock (through a pull request, from the close that finds it merged), then'''),
    ('''covers the later runs unless what it named changed: the script words the question and says `asks`
    (`_covered()`, `_question()`). The factory''','''covers the later runs unless what it named changed: the script words the question and says `asks`
    (`_covered()`, `_question()`), and a run records or runs only the deploy and cleanup a yes named
    (`_agreed()`, by the key `--approved` carries). It never finishes over commits the pull request
    merged without (`_unmerged()`). The factory''')])
    sub("skills/close/SKILL.md",[('''run `sdlc.py status` instead and ask which of the changes with a `→ /sdlc:close` line under
    **Landing** to close.''','''run `sdlc.py status` instead and ask which of the changes whose `→` line under **Landing** names
    `/sdlc:close` to close: one `waiting on review` too, since only close learns that it merged.''')])
    sub("skills/status/SKILL.md",[('''   /sdlc-factory:land NNN` line, a change a stopped train put back, lands through the factory.
    ''','''   /sdlc-factory:land NNN` line, a change a stopped train put back, lands through the factory. One
       that waits on a pull request names its step in its line: recommend that step, but keep one only
       `waiting on review` as a runner-up, `/sdlc:close NNN`, which finds out whether it has merged.
    '''),
    ('''/sdlc-factory:land NNN` for one a stopped train put back), and a factory landing in flight.
    ''','''/sdlc-factory:land NNN` for one a stopped train put back, and what it waits on, its step and its URL
    for one with a pull request), and a factory landing in flight.
    ''')])
    sub("skills/close/pull-request.md",[
    ('''are Step 2's. `--check` writes and fetches nothing, so `deletes.unknown` can say that the base
    branch's new commits aren't here to read yet.

    A refusal here is said and stopped on as any other is. Three have a way on of their own:
    ''','''are Step 2's, and `approves` Step 3's. `deletes` holds what the change itself takes off the main
    checkout's disk from the first run on, since the run that lands it asks nothing. `--check` writes
    and fetches nothing, so its `unknown` can say that the base branch's new commits aren't here to read
    yet: what others' changes delete is then unlisted, and the paths beside it still stand.

    A refusal here is said and stopped on as any other is. Four have a way on of their own:
    '''),
    ('''- **Merged by squash, or with a merge commit.** The change is on the base branch, but no release,
      retro or metric will count it. Say that plainly, then run Step 0 again with `--unrecorded` when
      the human wants it finished all the same:
    ''','''- **Work the pull request merged without.** The change was shipped again, and GitHub merged the
      earlier commits first. The refusal lists what stayed behind and gives the commands that keep it.
      They are the human's to run or to ask for, before anything else is closed.
    - **Merged by squash, or with a merge commit.** The change is on the base branch, but no release,
      retro or metric will count it. Say that plainly. `--check` records nothing, so also run Step 3's
      `close <NNN>`, which the first yes covers: it refuses the same way, changes nothing but the
      record, and `status` and the board then say it too. Run Step 0 again with `--unrecorded` when the
      human wants it finished all the same:
    '''),
    ('''keeps its worktree, and the session can stay in it. Then run close as `SKILL.md` says, or, for a yes
    to the `--unrecorded` question:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --unrecorded
    ```
    ''','''keeps its worktree, and the session can stay in it. After a yes, give the run the `approves` printed
    with that question, so it runs only the deploy and cleanup the human saw, with `--unrecorded` when
    the question was that one's:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --approved <approves>
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --unrecorded --approved <approves>
    ```

    With `asks` `false` there is no `approves`: run close as `SKILL.md` says. Never pass one from an
    earlier question, or one nobody answered. A run that refuses for another deploy or cleanup than the
    last yes named goes back to Step 0, which asks with the new one.
    '''),
    ])
    EOF
    grep -n "below .\[git\]" docs/REFERENCE.md; uv run --group dev ruff check tests; uv run --group dev ruff format tests
    uv run --group dev pytest -q tests/test_proposal_lifecycle.py tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py tests/test_nothing_local.py tests/test_modules.py 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-420
Exit: 0
Output:
    1120:a pull request* below `[git]` gives it. While a patch round runs on a
    All checks passed!
    188 files left unchanged
    E       assert [177] == []
    E
    E         Left contains one more item: 177
    E         Use -v to get more diff
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    1 failed, 919 passed in 93.30s (0:01:33)
    [This command modified 1 file you've previously read: skills/close/SKILL.md. Call Read before editing.]

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s)
    W=".sdlc/work/527-land-through-a-pull-request/"
    sub("AGENTS.md",[('''same lock (through a pull request, from the close that finds it merged), then `stopped` once it ends any way but exit 0, or `waiting` on an exit the base's
    `land_deploy_handover` lists, until''','''same lock (through a pull request, from the close that finds it merged), then `stopped` once it
    ends any way but exit 0, or `waiting` on an exit the base's `land_deploy_handover` lists, until''')]) if "merged), then `stopped`" in Path("AGENTS.md").read_text() else None
    sub("docs/REFERENCE.md",[('''request recorded says what it waits on instead, with its next step and its URL, as *Landing through
    a pull request* below `[git]` gives it. While''','''request recorded says what it waits on instead, with its next step and its URL (*Landing through a
    pull request*). While''')])
    sub("docs/CONTRIBUTING.md",[('''  host merge it by rebase once its own rules pass: `{number, url, auto_merge, why, error}`. `why` is
    ''','''  host merge it by rebase once its own rules pass, and only at `change["sha"]`, the commit close
      pushed: `{number, url, auto_merge, why, error}`. `why` is
    '''),('''  open one with that comment. It never merges''','''  open one with that comment, `number` None when none was open. It never merges''')])
    sub(W+"checks.md",[('''has docs/REFERENCE.md '--unrecorded'
    ''','''has docs/REFERENCE.md '--unrecorded'
    has docs/REFERENCE.md '`--approved <key>`'
    has docs/REFERENCE.md 'Through a pull request the `Close` commit is made when the change is proposed'
    has docs/REFERENCE.md 'A shipped change with a pull request recorded says what it waits on instead'
    '''),('''has AGENTS.md '`PROPOSALS`'
    ''','''has AGENTS.md '`PROPOSALS`'
    has AGENTS.md '(through a pull request, from the close that finds it merged)'
    '''),('''## a local close's tests are unedited
    ''','''## the drawer's two links stand apart

    The issue's and the pull request's buttons are added with nothing between them, so the space is this
    rule's alone, and only an edit to it takes that out.

    ```sh
    grep -qE '^#d-links \\{ display: flex; flex-wrap: wrap; gap: [0-9]+px [0-9]+px; \\}$' scripts/board.html
    ```

    ## a local close's tests are unedited
    ''')])
    s=Path(W+"plan.md").read_text()
    i=s.index("## How the hard parts work")
    s=s[:i]+'''**Round 1's review, answered in round 2:**

    - `_unmerged()` refuses to finish, `--unrecorded` too, over work the pull request merged without: in
      `--check`, before the run's first write, and again right before the branch moves. It reads the
      branch against the commit close last pushed, which is what merged, not the record's `commit`,
      which a stopped refresh can have moved on.
    - `--check` prints `approves`, a key to the commands its question names, and the run takes it as
      `--approved`. `_agreed()` is the one rule: a run records or runs only the commands a yes named, by
      that key or by the record. A run without one still proposes, waits and refreshes, which run no
      host command, and leaves `approved` as it was.
    - `_base_moves()` lists what the change itself deletes beside what the base's move does, always.
    - A wrong merge is found before anything is moved, and recorded, so `status` says it.
    - `status` and the board name `/sdlc:close` on a change waiting on review, and say when auto-merge is
      off (D6). A drop reads the pull request again when it finds none open to withdraw, and auto-merge
      names the commit close pushed.

    '''+s[i:]
    Path(W+"plan.md").write_text(s)
    EOF
    sed -n 174,182p AGENTS.md; awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l; sed -n 95,125p .sdlc/work/527-*/plan.md; grep -n "approved\|shown\|deletes" .sdlc/work/527-*/plan.md; git diff -- scripts/closing.py | grep "^+" | grep -n "def _unmerged" ; grep -n "def _unmerged" -A45 scripts/closing.py
Exit: 75
Output:
    527-land-through-a-pull-request: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s)
    W=".sdlc/work/527-land-through-a-pull-request/"
    sub("AGENTS.md",[('''same lock (through a pull request, from the close that finds it merged), then `stopped` once it ends any way but exit 0, or `waiting` on an exit the base's
    `land_deploy_handover` lists, until''','''same lock (through a pull request, from the close that finds it merged), then `stopped` once it
    ends any way but exit 0, or `waiting` on an exit the base's `land_deploy_handover` lists, until''')])
    sub("docs/REFERENCE.md",[('''request recorded says what it waits on instead, with its next step and its URL, as *Landing through
    a pull request* below `[git]` gives it. While''','''request recorded says what it waits on instead, with its next step and its URL (*Landing through a
    pull request*). While''')])
    sub("docs/CONTRIBUTING.md",[('''  host merge it by rebase once its own rules pass: `{number, url, auto_merge, why, error}`. `why` is
    ''','''  host merge it by rebase once its own rules pass, and only at `change["sha"]`, the commit close
      pushed: `{number, url, auto_merge, why, error}`. `why` is
    '''),('''  open one with that comment. It never merges''','''  open one with that comment, `number` None when none was open. It never merges''')])
    sub(W+"checks.md",[('''has docs/REFERENCE.md '--unrecorded'
    ''','''has docs/REFERENCE.md '--unrecorded'
    has docs/REFERENCE.md '`--approved <key>`'
    has docs/REFERENCE.md 'Through a pull request the `Close` commit is made when the change is proposed'
    has docs/REFERENCE.md 'A shipped change with a pull request recorded says what it waits on instead'
    '''),('''has AGENTS.md '`PROPOSALS`'
    ''','''has AGENTS.md '`PROPOSALS`'
    has AGENTS.md '(through a pull request, from the close that finds it merged)'
    '''),('''## a local close's tests are unedited
    ''','''## the drawer's two links stand apart

    The issue's and the pull request's buttons are added with nothing between them, so the space is this
    rule's alone, and only an edit to it takes that out.

    ```sh
    grep -qE '^#d-links \\{ display: flex; flex-wrap: wrap; gap: [0-9]+px [0-9]+px; \\}$' scripts/board.html
    ```

    ## a local close's tests are unedited
    ''')])
    s=Path(W+"plan.md").read_text()
    i=s.index("## How the hard parts work")
    s=s[:i]+'''**Round 1's review, answered in round 2:**

    - `_unmerged()` refuses to finish, `--unrecorded` too, over work the pull request merged without: in
      `--check`, before the run's first write, and again right before the branch moves. It reads the
      branch against the commit close last pushed, which is what merged, not the record's `commit`,
      which a stopped refresh can have moved on.
    - `--check` prints `approves`, a key to the commands its question names, and the run takes it as
      `--approved`. `_agreed()` is the one rule: a run records or runs only the commands a yes named, by
      that key or by the record. A run without one still proposes, waits and refreshes, which run no
      host command, and leaves `approved` as it was.
    - `_base_moves()` lists what the change itself deletes beside what the base's move does, always.
    - A wrong merge is found before anything is moved, and recorded, so `status` says it.
    - `status` and the board name `/sdlc:close` on a change waiting on review, and say when auto-merge is
      off (D6). A drop reads the pull request again when it finds none open to withdraw, and auto-merge
      names the commit close pushed.

    '''+s[i:]
    Path(W+"plan.md").write_text(s)
    EOF
    sed -n 174,190p AGENTS.md; awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l; sed -n 98,130p .sdlc/work/527-*/plan.md; grep -n "def _unmerged" -A45 scripts/closing.py
Exit: 0
Output:
    2906-        "there"
    2907-    ]
    2908-
    2909-
    2910-UNCOUNTED = "so release, the retrospective and the metrics won't count the change"
    2911-
    2912-
    2913-def _finish(c: _Close) -> int:
    2914-    """Tidy up a change GitHub has merged: check that nothing on its branch stayed behind and the
    2915-    shape it merged in, bring the base branch here to the remote's, put the change's branch on its
    2916-    merged commit, then mirror it, open its deploy, and remove its worktree and branch as a local
    2917-    close does. It commits nothing, pushes nothing and forces nothing, runs only the deploy and
    2918-    the cleanup a yes named, and a rerun picks up where a stop left it."""
    2919-    refusals = _local_ahead(c) + ([] if c.entry.get("landed") else _open_deploys(c))
    2920-    if refusals := refusals + _unmerged(c):
    2921-        return _refuse(c, *refusals)
    2922-    if not c.tidy and (why := _merged_shape(c)):
    2923-        _save(c, seen=_seen(c.answer, problem="shape"))
    2924-        return _refuse(
    2925-            c, f"{why}, {UNCOUNTED}. Nothing here was changed. `sdlc.py close {_number(c)} "

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def sub(path, pairs):
        p=Path(path); s=p.read_text()
        for a,b in pairs:
            assert s.count(a)==1,(path,s.count(a),a)
            s=s.replace(a,b)
        p.write_text(s)
    sub("AGENTS.md",[('''ends any way but exit 0, or `waiting` on an exit the base's `land_deploy_handover` lists, until it is done or the person's `deployed`; close holds
    `DEPLOY_LOCK` for the deploy's life, which `status` and the board try read-only
    (`deploy_running()`), and a rerun runs it only holding that lock with no `started`
    (`_step_deploy()`). Close''','''ends any way but exit 0, or `waiting` on an exit the base's `land_deploy_handover` lists, until it
    is done or the person's `deployed`; close holds `DEPLOY_LOCK` for the deploy's life, which `status`
    and the board try read-only (`deploy_running()`), and a rerun runs it only holding that lock with no
    `started` (`_step_deploy()`). Close''')])
    sub(".sdlc/work/527-land-through-a-pull-request/plan.md",[('''- **A deploy or cleanup that changed with the fetch** is refused before the finish, so the next
      question names it: `--check` can't have shown what wasn't fetched.
    ''','''- **A deploy or cleanup no yes named** is refused before the finish, whoever fetched it, so the next
      question names it.
    ''')])
    EOF
    mkdir -p /tmp/prove527b/copy && rsync -a --exclude .git --exclude .venv --exclude .claude/worktrees ./ /tmp/prove527b/copy/
    cat > /tmp/prove527b/prove.py <<'EOF'
    import subprocess
    from pathlib import Path
    D=Path("/tmp/prove527b/copy"); T="tests/test_pull_request.py::"
    C="scripts/closing.py"
    M=[
    ("C1 run: no check first",C,"if refusals := refusals + _unmerged(c):","if refusals:","test_a_commit_that_never_merged_is_never_lost"),
    ("C1 --check: no check",C,'        report["refusals"] += _unmerged(c)\n',"","test_a_commit_that_never_merged_is_never_lost"),
    ("C3 no second look before the reset",C,"    # Read again right before the branch moves: a session may have committed there since.\n    if left := _unmerged(c):","    if left := []:","test_a_commit_made_while_it_finishes_is_never_lost"),
    ("C1 a rebased same change refused",C,"    if said and _same_change(","    if False and _same_change(","test_a_refresh_stopped_before_its_push_still_finishes_what_merged"),
    ("C2/C7 own deletions unlisted",C,"found = [_ff_deletions(c.main, c.tree, since, c.branch)]","found = []","test_the_question_names_what_leaves_the_disk"),
    ("C7 unfetched base unsaid",C,'''unknown.append(f"{c.remote}'s {c.trunk} isn't fetched yet")''','pass',"test_the_question_names_what_leaves_the_disk"),
    ("C4 finish compares with its own reading",C,"if not _agreed(c, ran):","if ran != _commands(c.shown):","test_a_changed_command_is_asked_again"),
    ("C4 a wait approves",C,'return {"approved": commands} if c.asked and _agreed(c, commands) else {}','return {"approved": commands}',"test_a_run_that_waits_approves_nothing_new"),
    ("C6 only the deploy compared",C,'    return commands == ((c.entry or {}).get("approved") or {"deploy": None, "cleanup": None})','    return commands["deploy"] == ((c.entry or {}).get("approved") or {"deploy": None})["deploy"]',"test_a_changed_command_is_asked_again"),
    ("C5 a refresh measures again",C,"        c.captured[:] = _kept_trailers(main, entry[\"close\"])","        _step_measure(c)","test_only_another_ship_measures_the_change_again"),
    ("C9 no command named","scripts/sdlc.py",'said = f"waiting on review: {again} once it has merged"','said = "waiting on review"',"test_status_and_the_board_say_what_a_proposed_change_waits_on"),
    ("D6 auto-merge off unsaid","scripts/sdlc.py",'elif seen.get("auto_merge") is False:','elif False:',"test_status_and_the_board_say_what_a_proposed_change_waits_on"),
    ("nit shape unrecorded",C,'        _save(c, seen=_seen(c.answer, problem="shape"))\n','',"test_a_wrong_merge_is_refused_then_finished_unrecorded"),
    ("nit head unnamed","scripts/trackers/github.py","expectedHeadOid: $head, ","","test_auto_merge_is_only_for_the_commit_close_pushed"),
    ("nit drop not read again",C,'if gone["number"] is None and said is not None:','if False:',"test_a_pull_request_that_merges_as_it_is_withdrawn_is_no_drop"),
    ("nit local close reads GitHub",C,'    if land == "local":\n        return False','    if land == "local":\n        sdlc.tracker(main, c.cfg).proposal(None)\n        return False',"test_a_local_close_stays_local"),
    ("nit pushed-only change can't drop","scripts/sdlc.py",'        return None  # pushed, and no pull request opened yet','        return "no"',"test_a_change_pushed_and_never_recorded_as_proposed_can_be_dropped"),
    ]
    for name,f,a,b,t in M:
        p=D/f; s=p.read_text()
        if s.count(a)!=1: print("##",name,"COUNT",s.count(a)); continue
        p.write_text(s.replace(a,b))
        r=subprocess.run(["uv","run","--group","dev","pytest","-q",T+t],cwd=D,capture_output=True,text=True)
        p.write_text(s)
        out=[l for l in r.stdout.splitlines() if l.startswith("E   ") and "Error" in l or l.startswith("FAILED") or " passed" in l or " failed" in l]
        print("##",name,r.returncode); print("\n".join(x[:210] for x in out[:2]+out[-2:]),r.stderr[-300:] if not out else "",flush=True)
    EOF
    python3 /tmp/prove527b/prove.py
Exit: 0
Output:
    ## nit head unnamed 1
    FAILED tests/test_pull_request.py::test_auto_merge_is_only_for_the_commit_close_pushed
    1 failed in 0.45s
    FAILED tests/test_pull_request.py::test_auto_merge_is_only_for_the_commit_close_pushed
    1 failed in 0.45s
    ## nit drop not read again 1
    FAILED tests/test_pull_request.py::test_a_pull_request_that_merges_as_it_is_withdrawn_is_no_drop
    1 failed in 2.18s
    FAILED tests/test_pull_request.py::test_a_pull_request_that_merges_as_it_is_withdrawn_is_no_drop
    1 failed in 2.18s
    ## nit local close reads GitHub 1
    E       AssertionError: assert (not [] and not [['api', 'graphql', '-F', 'owner={owner}', '-F', 'name={repo}', ...], ['api', 'graphql', '-F', 'owner={owner}', '-F', 'name={repo}', ...]])
    E       AssertionError: assert (not [] and not [['api', 'graphql', '-F', 'owner={owner}', '-F', 'name={repo}', ...], ['api', 'graphql', '-F', 'owner={owner}', '-F', 'name={repo}', ...]])
    FAILED tests/test_pull_request.py::test_a_local_close_stays_local[[git]\nland = "local"\n]
    2 failed in 3.04s
    ## nit pushed-only change can't drop 1
    E       AssertionError: {'change': '001-thing', 'reached': 'shipped', 'paths': ['.sdlc/work/001-thing/intent.md'], 'refusals': ['no'], ...}
    FAILED tests/test_pull_request.py::test_a_change_pushed_and_never_recorded_as_proposed_can_be_dropped[False]
    FAILED tests/test_pull_request.py::test_a_change_pushed_and_never_recorded_as_proposed_can_be_dropped[False]
    1 failed, 1 passed in 3.07s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_pull_request.py"); s=p.read_text()
    def sub(a,b,n=1):
        global s
        assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
    sub('assert out["deletes"] == gone and set(named)','assert out.get("deletes") == gone and set(named)')
    sub('''assert "isn't fetched" in out["deletes"]["unknown"]''','''assert "isn't fetched" in out["deletes"].get("unknown", ""), out''')
    sub('''assert out["state"] == "merged" and "isn't fetched" in out["deletes"]["unknown"], out''','''assert out["state"] == "merged" and "isn't fetched" in out["deletes"].get("unknown", ""), out''')
    sub('assert _record(root)[branch]["seen"]["problem"] == "shape" and out["done"] == []','assert _record(root)[branch]["seen"].get("problem") == "shape" and out["done"] == []')
    p.write_text(s)
    q=Path("/tmp/prove527b/prove.py"); t=q.read_text().replace("for name,f,a,b,t in M:","for name,f,a,b,t in [m for m in M if m[0][:5] in ('C2/C7','C7 un','nit s')]:")
    q.write_text(t)
    EOF
    uv run --group dev ruff check .; uv run --group dev ruff format --check .
    cp tests/test_pull_request.py /tmp/prove527b/copy/tests/test_pull_request.py
    python3 /tmp/prove527b/prove.py; rm -rf /tmp/prove527b
    git show HEAD:scripts/board.html | grep -cE '^#d-links \{'
    git grep -n "Three have a way\|_step_shape\|the pull request.s \`url\`" -- docs AGENTS.md skills scripts | cut -c1-140
    uv run --quiet --script scripts/sdlc.py drift | grep -A1 '"breaking"\|"refresh"\|"report"'; git status --short | grep -v '^ M'
Exit: 0
Output:
    FAILED tests/test_pull_request.py::test_the_question_names_what_leaves_the_disk
    FAILED tests/test_pull_request.py::test_the_question_names_what_leaves_the_disk
    1 failed in 2.29s
    ## nit shape unrecorded 1
    E       AssertionError: assert (None == 'shape')
    E       AssertionError: assert (None == 'shape')
    FAILED tests/test_pull_request.py::test_a_wrong_merge_is_refused_then_finished_unrecorded[merge-merge commit]
    2 failed in 3.52s
    0
    scripts/closing.py:2956:        ("verify", _step_unrecorded if c.tidy else _step_shape),
    scripts/closing.py:2970:def _step_shape(c: _Close) -> str | None:
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
    ?? .sdlc/work/527-land-through-a-pull-request/
    ?? skills/close/pull-request.md
    ?? tests/test_proposal_lifecycle.py
    ?? tests/test_pull_request.py
    [This command modified 1 file you've previously read: tests/test_pull_request.py. Call Read before editing.]

### Call 30

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 527 | tail -n 60 | cut -c1-200 | grep -E "FAILED|passed|failed|Error|✔|✘|would|E501"
Exit: 0
Output:
    tests/test_feature_map.py:366: AssertionError
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [1...
    1 failed, 8083 passed, 109 skipped in 499.78s (0:08:19)

### Call 31

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("AGENTS.md"); s=p.read_text()
    for n,l in enumerate(s.splitlines(),1):
        if len(l)>100: print(n,len(l),l)
    a='''and the board try read-only (`deploy_running()`), and a rerun runs it only holding that lock with no
    `started` (`_step_deploy()`). Close refuses another change while the record holds one (`_open_deploys()`,
    by `DEPLOY_LIFECYCLE`'s `closes`).
    '''
    if a in s:
        p.write_text(s.replace(a,'''and the board try read-only (`deploy_running()`), and a rerun runs it only holding that lock with no
    `started` (`_step_deploy()`). Close refuses another change while the record holds one
    (`_open_deploys()`, by `DEPLOY_LIFECYCLE`'s `closes`).
    '''))
    print([n for n,l in enumerate(p.read_text().splitlines(),1) if len(l)>100])
    EOF
Exit: 0
Output:
    181 105 `started` (`_step_deploy()`). Close refuses another change while the record holds one (`_open_deploys()`,
    []

### Call 32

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

### Call 33

Command:
    uv run --group dev pytest -q tests/test_pull_request.py tests/test_proposal_lifecycle.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [ 43%]
    ..........s............................................................. [ 86%]
    .......................                                                  [100%]
    166 passed, 1 skipped in 244.09s (0:04:04)

### Call 34

Command:
    uv run --quiet --script scripts/sdlc.py accept 527
Exit: 0
Output:
          "passed": true,
          "seconds": 0.0,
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

### Call 35

Command:
    ! git grep -n "changes with a .→ /sdlc:close" -- docs README.md AGENTS.md skills plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 36

Command:
    git grep -n "waiting on review" -- docs README.md AGENTS.md skills plugins/factory/README.md scripts
Exit: 0
Output:
    docs/PROCESS.md:54:  wclose -.->|git.land is pr| proposed["a pull request, waiting on review<br/>GitHub merges it by rebase; a later close finishes the change"]
    docs/REFERENCE.md:376:`/sdlc:status` and the board show a proposed change under Landing as `waiting on review: /sdlc:close
    scripts/sdlc.py:4972:        said = f"waiting on review, behind by {behind}: {again} brings it up to date"
    scripts/sdlc.py:4974:        said = f"waiting on review, auto-merge is off: once approved, {BY_HAND_MERGE}, then {again}"
    scripts/sdlc.py:4976:        said = f"waiting on review: {again} once it has merged"
    skills/close/SKILL.md:62:`/sdlc:close` to close: one `waiting on review` too, since only close learns that it merged.
    skills/status/SKILL.md:188:   `waiting on review` as a runner-up, `/sdlc:close NNN`, which finds out whether it has merged.

### Call 37

Command:
    git grep -n "from the .Close. commit" -- docs README.md AGENTS.md skills plugins/factory/README.md scripts
Exit: 0
Output:
    AGENTS.md:176:`DEPLOY_RECORD` in the git common dir, holds it `deploying` from the `Close` commit, under the
    docs/REFERENCE.md:173:- `deploying`, from the `Close` commit, written under the same lock, until the command returns,

### Call 38

Command:
    git rev-parse --short HEAD; git status --short | grep -v '^ M'; git diff --stat -- .sdlc/work/inbox.md; git diff --quiet HEAD -- .sdlc/work/527-land-through-a-pull-request/spec.md; echo spec $?; ls .sdlc/work/527-*/
Exit: 0
Output:
    2e006de7
    ?? .sdlc/work/527-land-through-a-pull-request/
    ?? skills/close/pull-request.md
    ?? tests/test_proposal_lifecycle.py
    ?? tests/test_pull_request.py
    spec 0
    build
    checks.md
    conflicts.md
    decisions.md
    intent.md
    notes.md
    plan.md
    reviews
    runs
    spec.md

