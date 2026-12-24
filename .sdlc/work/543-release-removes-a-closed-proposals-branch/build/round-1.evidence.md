# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f1acddc6-7408-466f-9a0c-167967321392
Task: build

### Call 1

Command:
    cd .sdlc/work/543-release-removes-a-closed-proposals-branch && ls -R . && cat intent.md spec.md plan.md; cat decisions.md notes.md 2>/dev/null; git status --short; git log --oneline | head -5
Exit: 0
Output:
    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    ?? ./
    de565e71 Close 538-train-print-reads-untracked-files
    1c829fc8 A train retries a refused change once a file in its uncommitted folder is fixed
    24055f1d Close 535-checkout-from-remote
    db9e8620 A change in review can be picked up on another machine from its remote branch
    e3861269 Close 534-release-through-a-pull-request

### Call 2

Command:
    grep -n "^def \|^class \|^[A-Z_]* = " scripts/closing.py; grep -n "_drop_release_branch\|_release_pr\|release_state\|RELEASE_LIFECYCLE" -r scripts tests docs AGENTS.md skills README.md .sdlc/*.md plugins
Exit: 0
Output:
    ugrep: warning: scripts/closing.py: No such file or directory
    (eval):1: no matches found: .sdlc/*.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch && wc -l scripts/closing.py && grep -n "^def \|^class \|^[A-Z_]* = " scripts/closing.py; grep -n "_drop_release_branch\|_release_pr\b\|release_state\|_forget_release\|_release_foreign\|_restore_release\|RELEASE_RECORD\|_untracked(" -r scripts tests docs AGENTS.md skills README.md plugins
Exit: 0
Output:
    tests/test_modules.py:90:    "_release_pr",
    tests/test_modules.py:91:    "_forget_release",
    tests/test_modules.py:346:    "release_state", "spend_hold", "hold_release", "_pause", "hold_wait", "cmd_hold",
    tests/test_modules.py:1050:             "hold --release", "hold --wait", "same code", "waits_on()", "release_state()",
    tests/test_modules.py:2150:    ("holding.py", "release_state"): "holding's is whether an approving hold starts its run now; "
    AGENTS.md:222:`closing._release_pr()` (534), which pushes `sdlc-release` alone and, by
    AGENTS.md:223:`run_records.release_state()`, waits, makes the commit again or tags what GitHub merged: only a
    AGENTS.md:225:`RELEASE_RECORD` says a yes covered asks first (`_release_agreed()`). REFERENCE.md, *Releases*.
    AGENTS.md:474:  `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which the second
    docs/CONTRIBUTING.md:234:| `RELEASE_LIFECYCLE` | a release's pull request's | `release_state()` | `tests/test_release_lifecycle.py` |
    plugins/factory/scripts/holding.py:23:before it is written, only when `release_state()` says it starts: the record vouched and unspent,
    plugins/factory/scripts/holding.py:604:def release_state(root: Path, folder: Path, start: dict) -> dict | None:
    plugins/factory/scripts/holding.py:700:    `RELEASED: <UTC stamp>`, vouched before it is written, only when `release_state()` says it
    plugins/factory/scripts/holding.py:706:    state = release_state(root, folder, start)
    plugins/factory/scripts/holding.py:787:    hold whose `release_state()` says it starts, adding `RELEASED:`, vouched, and refuses
    plugins/factory/scripts/factory.py:2512:# The words `holding.release_state()` opens a `why` with when an approving hold's changes are still
    plugins/factory/scripts/factory.py:2518:    """Whether an approving hold's `why` (`holding.release_state()`) says only that it still
    plugins/factory/scripts/factory.py:2726:            out["released"] = holding.release_state(root, folder, out)
    plugins/factory/scripts/landing.py:3358:    `starts` and `why` from `release_state()` on `start`'s reading of it (`_start_out()`); and
    plugins/factory/scripts/landing.py:3386:                else factory.holding.release_state(t["tree"], folder, start)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch && cat skills/release/SKILL.md; ls skills/release; cat .sdlc/work/543-release-removes-a-closed-proposals-branch/runs/spec-questions.md | head -60
Exit: 0
Output:
    pull-request.md
    SKILL.md

    **Resolved**

    - **Where does the deletion happen?** In the local release that follows the closed pull request. `_release_pr()` already runs there and reads the record and GitHub's answer before `cmd_release()` forgets the record.
    - **Does it follow `git.push`?** Yes. The intent's Contracts line says so, and a local release with `git.push` off asks "Nothing is pushed". The branch is then left, and the report gives the command.
    - **Should the record outlive the local release?** No. When the branch is left, only the existing ref `refs/sdlc/proposed/sdlc-release` stays. The next proposal from this clone then knows the commit is release's own and replaces it, and its
    - **Does `RELEASE_LIFECYCLE` gain a move?** No, `closed → None` by `release` is already declared.
    - **Which test file?** The intent names `tests/test_release_pr.py`, which doesn't exist. The tests go in `tests/test_release_pull_request.py`.

    **Nits**

    - **Taken: 2026-12-23-6** (cost S, `scripts/closing.py`, which this design edits), as R15 and R16. Its fix also touches `_restore_release()` in `scripts/sdlc.py`. As the nit words it, the fix could delete an ignored file of yours that `afte
    - **Left:** none.

    **For you to settle**

    - **A policy sentence changes.** AGENTS.md says the forced push happens "only where the repo lands through a pull request". This deletion happens after the key is back at `local`, so approving the spec approves rewording that. If you'd rath
    - **A release proposed but never given a pull request** (a first run that stopped after its push) also leaves the branch. I report it and don't delete it, because release can't tell "no pull request" from "GitHub couldn't be read", and dele

### Call 5

Command:
    sed -n 1,78p scripts/closing.py; sed -n 2052,2095p scripts/closing.py; sed -n 2213,2242p scripts/closing.py; sed -n 2313,2350p scripts/closing.py; sed -n 2366,2396p scripts/closing.py; sed -n 2930,2965p scripts/closing.py
Exit: 0
Output:
        if branch == trunk or not ours:
            return (
                f"{branch} isn't a change's own branch or {sdlc.RELEASE_BRANCH}: nothing else is "
                "pushed this way"
            )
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

### Call 6

Command:
    sed -n 3585,3975p scripts/closing.py
Exit: 0
Output:
            how = "GitHub merges it once the repo's rules pass"
        else:
            how = f"auto-merge is off: once it is approved and its checks pass, {sdlc.BY_HAND_MERGE}"
        r.report["then"] = f"No tag was made yet. {how}; then /sdlc:release tags its commit {tags}"
        return _emit(r.report, 0)


    def _wait_release(r: _ReleasePr) -> int:
        """Say how the pull request stands: nothing here waits on release, so nothing is made."""
        if why := _release_foreign(r):
            return _refuse(r, *why)
        if r.check_only:
            r.report.update(asks=False, question=None, preview=None, approves=None)
        return _said_waiting(r)


    # ------------------------------------------------ once a release has merged


    def _merged_wrong(r: _ReleasePr) -> str | None:

### Call 7

Command:
    sed -n 4077,4275p scripts/closing.py
Exit: 0
Output:
        if report["refusals"]:
            return _emit(report, 1)
        if r.plan is not None and (cases := sdlc._release_cases(r.main)) is not None:
            report["cases"] = cases
        report["asks"] = r.fresh or r.entry.get("approved") != r.key
        asked = dict.fromkeys(("question", "preview", "approves"))
        if report["asks"]:
            units = r.entry["plan"] if r.plan is None else _release_units(r.plan)
            # First, so long notes never cut them off.
            lines = [f"Tag, once merged: {_tags_of(units)}", f"Files: {', '.join(report['files'])}"]
            lines += ["", *report["notes"].splitlines()]
            asked = {"question": _release_question(r), "approves": r.key,
                     "preview": sdlc._preview_cut("\n".join(lines), None)}  # fmt: skip
        report.update(asked)
        return _emit(report, 0)


    # ------------------------------------------------ what a repo needs first

    GIT_NEEDED = (2, 40)  # `git merge-tree --write-tree --merge-base`, which the shape check runs

### Call 8

Command:
    sed -n 5355,5440p scripts/sdlc.py; sed -n 9835,9860p scripts/sdlc.py; sed -n 9990,10440p scripts/sdlc.py
Exit: 0
Output:
        for rec in out.split("\x03"):
            if not rec.strip():
                continue
            sha, subject, when, body = rec.strip("\n").split("\x02", 3)
            found["ahead"].append(f"{sha} {subject}")
            for prefix in (CLOSE_PREFIX, DROP_PREFIX):
                if subject.startswith(prefix) and DIR_RE.match(subject[len(prefix) :]):
                    found["changes"] += 1
                    oldest = int(when)  # newest first, so the last one seen is the oldest
                    found["closes"] += closed_by(body) if closed_by else []
        found["closes"].sort()
        now = datetime.now(UTC).timestamp()
        found["oldest_days"] = None if oldest is None else int((now - oldest) // 86400)
        return found


    def unpushed_line(up: dict) -> str:
        """`_unpushed()` in one line: how many closed changes, how old, and the issues a push closes."""
        n, days = up["changes"], up["oldest_days"]
        line = f"{n} closed change{'s' if n != 1 else ''} not on {up['remote']}/{up['branch']}"

### Call 9

Command:
    wc -l tests/test_release_pull_request.py; sed -n 1,330p tests/test_release_pull_request.py
Exit: 0
Output:
        sweep = 'after_bump = "echo new > lock.txt && git add -A"\n'
        root = _repo(tmp_path, _config(more=LOG + sweep))
        (root / "mine.txt").write_text("my own\n", encoding="utf-8")
        before = _refs(remote)
        out = _refused(root, capsys, "mine.txt", "before the release")
        assert "lock.txt" not in " ".join(out["refusals"])
        assert "CHANGELOG.md" not in " ".join(out["refusals"])
        assert (root / "mine.txt").read_text(encoding="utf-8") == "my own\n"
        assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
        assert _refs(remote) == before and _record(root) is None
        (root / "mine.txt").unlink()
        (root / "lock.txt").unlink()
        assert _release(root, capsys)[0] == 0
        added = _git(remote, "show", "--diff-filter=A", "--name-only", "--format=", BRANCH)
        assert added.splitlines() == ["CHANGELOG.md", "lock.txt"]


    def _set_config(root: Path, text: str) -> None:
        (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
        _git(root, "commit", "-q", "-am", "Another setting")

### Call 10

Command:
    grep -n "^def \|^@pytest\|^[A-Z_]* = " tests/test_release_pull_request.py; grep -n "closed" tests/test_release_pull_request.py
Exit: 0
Output:
    1119:def _said(root: Path, capsys, monkeypatch) -> str:
    1128:@pytest.mark.parametrize("units", [False, True])
    1129:def test_status_shows_the_release_in_flight(
    1171:@pytest.mark.parametrize("units", [False, True])
    1172:def test_a_release_in_flight_is_not_said_due_too(
    1199:def test_unreleased_says_a_release_is_in_flight(tmp_path, fake, remote, capsys) -> None:
    1223:def _tagged_here(root: Path, units: bool) -> None:
    1234:@pytest.mark.parametrize("units", [False, True])
    1235:@pytest.mark.parametrize("land", ["pr", "local"])
    1236:def test_publish_pushes_a_tag_the_base_moved_past(
    514:    """R8: never taken for merged or closed."""
    942:# ---------------------------------------------------------------- closed unmerged
    952:def test_a_closed_pull_request_is_proposed_afresh_on_a_yes(
    955:    """R15: `--check` says it was closed and asks, and a yes opens a new pull request."""
    962:    assert shown["state"] == "closed" and shown["asks"] is True
    963:    assert shown["question"].startswith(f"#{n} was closed without merging. Release 0.5.0 afresh")
    971:def test_a_closed_pull_request_reopened_is_waited_on_again(tmp_path, fake, remote, capsys) -> None:
    976:    assert _check(root, capsys)["state"] == "closed"
    983:def test_a_closed_one_with_the_key_at_local_is_released_here(
    1160:    said("closed", "afresh", url)

### Call 11

Command:
    cat tests/test_release_lifecycle.py; sed -n 60,130p tests/test_modules.py; sed -n 780,960p tests/test_skills.py
Exit: 0
Output:
            re.I,
        )
        for path in files:
            text = " ".join(path.read_text(encoding="utf-8").split())
            found = wrong.search(text)
            assert found is None, f"{path.relative_to(ROOT)} still says {found.group(0)!r}"
        ship = " ".join((ROOT / "skills" / "ship" / "SKILL.md").read_text("utf-8").split())
        assert "never edits the register" in ship and "`entries.md`" in ship
        assert "Retire <id>: <reason>" in ship


    def test_status_reads_next_up_s_two_groups() -> None:
        """062 R8: status recommends what's ready before a seed no one ranked, and never decides for
        the person whether a seed is worth building."""
        text = " ".join((ROOT / "skills" / "status" / "SKILL.md").read_text(encoding="utf-8").split())
        assert "**`Ready to build`**" in text and "**`Needs a decision`**" in text
        assert "the person's call, never yours" in text
        assert "9. The first `Ready to build` line, else the first `Needs a decision` line" in text
        assert "one an idea or a bug, the command that takes them as one change" in text
        assert "`held by seed <lead>'s draft`, which is no command to recommend" in text, "306"

### Call 12

Command:
    cat skills/release/pull-request.md; grep -n -i "sdlc-release\|closed without\|both gone" docs/*.md AGENTS.md README.md; sed -n 462,482p AGENTS.md; sed -n 960,1060p tests/test_release.py; grep -n "def \|release" tests/test_skills.py | grep -i releas
Exit: 0
Output:
    800:# `sdlc-release`, which its finish deletes.
    801:LEASED_CALLERS = {"_propose", "_propose_release", "_drop_release_branch"}
    860:    never forced, is called by publish behind its own approval, and by close and release only when
    862:    is called by close, of the change's own branch, and by release (534), of `sdlc-release`, when
    877:    assert _callers_of(sources, "_propose_release") == {"_release_pr"}
    878:    assert _callers_of(sources, "_release_pr") == {"cmd_release"}
    884:    assert callers == {"cmd_publish", "_step_push", "cmd_release", "_push_tags"}, callers
    885:    assert _callers_of(sources, "_push_tags") == {"_finish_release"}
    887:    for name in ("_close_preview", "_release_plan", "_push_tags"):
    892:@pytest.mark.parametrize("name", ["sdlc:release", "sdlc:retro"])
    893:def test_release_and_retro_read_no_change_s_measured_numbers(name: str) -> None:
    900:def test_release_skill_lines_stay_short() -> None:
    901:    """Nit 2026-10-24-9: past the frontmatter, release's lines fit 100 characters, but the
    903:    text = (ROOT / "skills" / "release" / "SKILL.md").read_text(encoding="utf-8")
    1075:def test_retro_closes_its_own_loop_and_release_says_when_one_is_due() -> None:
    1086:    release = (ROOT / "skills" / "release" / "SKILL.md").read_text(encoding="utf-8")
    1087:    step4 = release.split("## Step 4")[1].split("## Out of scope")[0]
    1424:    """R8 (nit 2026-11-03-16): Step 2 offers CI workflows and release scripts as risky paths, so
    1427:    assert "(`.github/workflows/`)" in step1 and "release or install scripts" in step1
    1709:    assert factory["version"] == sdlc["version"], "one release carries both"

### Call 13

Command:
    sed -n 328,470p tests/test_release_pull_request.py; sed -n 520,560p tests/test_release_pull_request.py
Exit: 0
Output:
    def test_a_moved_base_with_the_same_plan_is_remade_unasked(tmp_path, fake, remote, capsys) -> None:
        """R9: the commit made again on the new base, pushed with its lease, the same pull request, and
        no question."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        first = _record(root)
        _register(root)
        assert _check(root, capsys)["asks"] is False
        code, out = _release(root, capsys)
        assert code == 0 and out["state"] == "proposed" and "push branch" in out["done"], out
        entry = _record(root)
        assert entry["number"] == first["number"] and len(fake()["prs"]) == 1
        assert entry["commit"] != first["commit"]
        assert _git(remote, "rev-parse", f"{BRANCH}^") == _git(root, "rev-parse", "main")
        assert pr._line(remote, BRANCH).count("Release 0.5.0") == 1


    def test_another_plan_is_asked_again(tmp_path, fake, remote, capsys) -> None:
        """R9: a change landed since, or another version named: `--check` asks, and a run without that
        question's key, or with an older one's, is refused with nothing pushed."""

### Call 14

Command:
    sed -n 854,1118p tests/test_release_pull_request.py; sed -n 1195,1222p tests/test_release_pull_request.py
Exit: 0
Output:
        reads as `missing`, a tag to make by hand: `in_flight` says it is release's to finish, and a
        repo with none in flight has no such key."""

        def unreleased() -> dict:
            capsys.readouterr()
            assert sdlc.cmd_unreleased(root) == 0
            return json.loads(capsys.readouterr().out)

        root = _repo(tmp_path)
        assert "in_flight" not in unreleased()
        _yes(root, capsys)
        _merge(tmp_path, remote, fake, BRANCH, "squash")
        _refused(root, capsys, "squashed")
        _git(root, "pull", "-q", "--ff-only", "origin", "main")
        out = unreleased()
        assert out["missing"] and out["in_flight"]["subject"] == "Release 0.5.0"
        assert out["in_flight"]["url"] == fake()["prs"][0]["url"]


    # ---------------------------------------------------------------- publish

### Call 15

Command:
    sed -n 2030,2090p docs/REFERENCE.md; sed -n 740,778p tests/test_skills.py; grep -n "^def \|^FAKE\|^GITHUB" tests/test_pull_request.py | head -60; grep -rn "400" tests/*.py | grep -i "arch\|cap" ; grep -n "_state(" tests/test_release.py | head -3; grep -n "2026-12-23-6" -A12 .sdlc/work/inbox.md; ls .sdlc/work; cat templates/checks.md | head -5; grep -rn "approved" docs/REFERENCE.md | head; head -40 CHANGELOG.md
Exit: 1
Output:
    169-Value: med
    170-Raised by: 534-release-through-a-pull-request (correctness)
    543-release-removes-a-closed-proposals-branch
    inbox.md
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    docs/REFERENCE.md:252:- `run` runs only inside `sdlc.py run-cases <NNN>`, never pre-approved: each run is paid, and the
    docs/REFERENCE.md:377:commits it named, and the run that follows a yes takes it as `--approved <key>`. A finishing run
    docs/REFERENCE.md:390:you approved it at ship.
    docs/REFERENCE.md:734:pointer there, not the line again. A proposed edit is shown with the findings, approved with the
    docs/REFERENCE.md:993:`/sdlc:ship`, or the factory's landing, approved unfixed are entries there too,
    docs/REFERENCE.md:1313:it first`), an answered escalation (`Escalated, answered · land it`), an approved READY (`Approved ·
    docs/REFERENCE.md:1472:whose yes approved the run (its record's `APPROVES:` line, not yet released) reads `waits on 288,
    docs/REFERENCE.md:1473:290 to land, then builds on its approved run`, and then `/sdlc-factory:build NNN starts its
    docs/REFERENCE.md:1474:approved run, with no question`. A
    docs/REFERENCE.md:1525:pre-approved, since it runs a command: no skill runs it, and ship's own gate is unchanged. The board
    head: CHANGELOG.md: No such file or directory

### Call 16

Command:
    sed -n 1535,1600p scripts/run_records.py; sed -n 735,798p tests/test_skills.py; grep -n "architecture_stays_a_map" -A25 tests/*.py | head -50; awk '/^## Architecture/{a=NR} /^## Invariants/{print NR-a}' AGENTS.md; sed -n 785,815p tests/test_pull_request.py; sed -n 95,120p tests/test_release.py
Exit: 0
Output:
        return code, json.loads(capsys.readouterr().out)


    def _state(root: Path) -> tuple[str, str, str]:
        return _git(root, "status", "--porcelain"), _git(root, "tag"), _git(root, "rev-parse", "HEAD")


    # ---------------------------------------------------------------- the listing


    def _measured(root: Path, name: str) -> None:
        """A closed change whose `Close` commit carries close's measured numbers."""
        _ship(root, name, "minor")
        _git(root, "rm", "-r", "-q", f".sdlc/work/{name}")
        trailers = "Sdlc-Mode: manual\nSdlc-Totals: elapsed=30 agent=20 response=10 stops=4 required=4"
        _git(root, "commit", "-q", "-m", f"Close {name}", "-m", trailers)


    @pytest.mark.parametrize("cmd", ["unreleased", "release"])
    def test_each_change_s_measured_numbers_print_only_when_asked(

### Call 17

Command:
    grep -n "CLOSING_NAMES" -B3 -A12 tests/test_modules.py | sed -n 1,90p; grep -n "sdlc-release\|branch_left\|proposal_left" -r skills plugins docs evals scripts --include=* | grep -v "^scripts/closing.py" | head -30; echo "$SDLC_CPUS"
Exit: 0
Output:
    540-        pytest.param(FACTORY_PY, TRAIN_PY, TRAIN_NAMES, id="train"),
    --
    553-
    554-def test_close_push_and_the_lock_live_in_closing() -> None:
    555-    """R1, by its own name."""
    556:    test_the_named_code_lives_in_its_module(SDLC_PY, CLOSING_PY, CLOSING_NAMES)
    557-
    558-
    559-def test_the_update_check_lives_in_updates() -> None:
    560-    """312 R1: the update check is `updates.py`'s, and the readers other modules share stay in
    561-    `sdlc.py`, none of them taken by the module."""
    562-    test_the_named_code_lives_in_its_module(SDLC_PY, UPDATES_PY, UPDATES_NAMES)
    563-    left = SHARED_UPDATE_NAMES - _defined(_tree(SDLC_PY))
    564-    assert not left, f"sdlc.py no longer defines {sorted(left)}"
    565-    taken = SHARED_UPDATE_NAMES & _defined(_tree(UPDATES_PY))
    566-    assert not taken, f"updates.py took {sorted(taken)}"
    567-
    568-
    (eval):1: no matches found: --include=*
    1

### Call 18

Command:
    grep -n "PROPOSED_REF\|sdlc/proposed" -r scripts plugins/factory/scripts skills | head -40; grep -n "^def _git\b\|^def _git(" -A14 scripts/sdlc.py; sed -n 455,485p tests/test_pull_request.py; sed -n 25,110p tests/test_pull_request.py; grep -n -- "--approved\|release_proposal\|sdlc-release" docs/FEATURES.md docs/PROCESS.md docs/CONTRIBUTING.md evals -r | head
Exit: 0
Output:
    def test_another_land_is_a_warning(tmp_path, capsys, value, shown) -> None:
        """R1: any other value, a string or not, is a warning that names it."""
        out = _config(_repo(tmp_path, f"[git]\nland = {value}\n", remote=False), capsys)
        assert [w for w in out["warnings"] if "git.land must be local or pr" in w and shown in w]


    def _spied(monkeypatch) -> list[list[str]]:
        """Every git command run from here on, without its `git -C <path>`."""
        ran, run = [], subprocess.run

        def seen(args, *rest, **more):
            if isinstance(args, list) and args[:1] == ["git"]:
                ran.append(args[3:])
            return run(args, *rest, **more)

        monkeypatch.setattr(subprocess, "run", seen)
        return ran

    ugrep: warning: -r: No such file or directory
    docs/FEATURES.md:109:- **`proposed release`**: a release waiting on its pull request, where `[git] land = "pr"`: `/sdlc:release` pushed its commit as `sdlc-release` and opened the pull request, GitHub merges it by rebase, and a later releas

### Call 19

Command:
    cat > /tmp/s1_543.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_release_pull_request.py")
    t = p.read_text(encoding="utf-8")
    t = t.replace("import json\nimport shlex\n", "import json\nimport re\nimport shlex\n", 1)
    old_start = t.index("def test_a_closed_one_with_the_key_at_local_is_released_here(")
    old_end = t.index("# ---------------------------------------------------------------- units\n")
    new = '''def _closed(tmp_path: Path, capsys, fake, config: str | None = None) -> tuple[Path, str, int]:
        """A release proposed, closed without merging, and the key back at `local`: the repo, the
        commit left on the remote's branch and the pull request's number."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        left, n = _record(root)["commit"], _shut(fake)
        _set_config(root, config or _config("local"))
        return root, left, n


    def _branch(remote: Path) -> str | None:
        """The commit the release's branch is at on the remote."""
        return dict(reversed(x.split()) for x in _refs(remote).splitlines()[::-1]).get(BRANCH) or next(
            (x.split()[1] for x in _refs(remote).splitlines() if x.split()[0] == f"refs/heads/{BRANCH}"),
            None,
        )


    def _removed_by_its_command(root: Path, remote: Path, said: str) -> None:
        """The one command `branch_left` prints takes the branch off the remote."""
        (command,) = re.findall(r"`(git push [^`]+)`", said)
        assert _branch(remote) is not None
        subprocess.run(shlex.split(command), cwd=root, check=True, capture_output=True)
        assert _branch(remote) is None


    def _made_here(root: Path) -> None:
        """The local release is made, and nothing says one is in flight."""
        assert _tags(root)["v0.5.0"] == _git(root, "rev-parse", "main")
        assert _record(root) is None and sdlc.release_proposal(root) is None


    def test_a_closed_one_with_the_key_at_local_is_released_here(
        tmp_path, fake, remote, capsys
    ) -> None:
        """R15: the next release is a local one, and the record goes once it is made, never before. 543
        R3, R9: with no yes for the branch it left, that stays, and the ref that knows its commit."""
        root, left, _ = _closed(tmp_path, capsys, fake)
        code, out = _release(root, capsys, check_only=True)
        assert code == 0 and not NEW_KEYS & set(out) and _record(root) is not None, out
        code, out = _release(root, capsys)
        assert code == 0 and "commit" in out["done"], out
        _made_here(root)
        assert _branch(remote) == left == _git(root, "rev-parse", REF)


    def test_a_closed_one_s_branch_is_deleted_on_the_yes_that_named_it(
        tmp_path, fake, remote, capsys
    ) -> None:
        """543 R1: `--check` names the branch the closed pull request left, and a run given its key
        makes the local release and deletes it."""
        root, left, n = _closed(tmp_path, capsys, fake)
        shown = _check(root, capsys)
        said = shown["leftover"]
        assert said["deletes"] == (
            f"delete {BRANCH} from origin, where #{n}, closed without merging, left it"
        )
        assert (said["branch"], said["remote"], said["sha"], said["number"], said["why"]) == (
            BRANCH, "origin", left, n, None,
        )  # fmt: skip
        assert "delete branch (--check)" in shown["skipped"]
        code, out = _release(root, capsys, approved=said["approves"])
        assert code == 0 and "delete branch" in out["done"] and "branch_left" not in out, out
        _made_here(root)
        assert _branch(remote) is None and REF not in _refs(root)
        assert _tags(remote)["v0.5.0"] == _git(remote, "rev-parse", "main")


    @pytest.mark.parametrize("when", ["before", "after", "last"])
    def test_a_commit_somebody_pushed_is_never_deleted(
        tmp_path, fake, remote, capsys, monkeypatch, when
    ) -> None:
        """543 R2: pushed before `--check`, after it, or between the branch's last reading and the
        deletion, whose lease refuses it: the release is made, the branch stays and the commit is
        listed."""
        root, _, _ = _closed(tmp_path, capsys, fake)
        clone = pr._teammate(tmp_path, remote)

        def theirs() -> str:
            return pr._push_theirs(clone, BRANCH, {"a.txt": "x"}, "Their fixup")

        if when == "before":
            tip = theirs()
        said = _check(root, capsys)["leftover"]
        assert (said["deletes"] is None) is (when == "before") is (said["approves"] is None)
        if when == "after":
            tip = theirs()
        elif when == "last":
            push, pushed = closing._push_change, []

            def late(*args):
                pushed.append(theirs())
                return push(*args)

            monkeypatch.setattr(closing, "_push_change", late)
        code, out = _release(root, capsys, approved=said["approves"])
        if when == "last":
            (tip,) = pushed
        assert code == 0 and "delete branch" not in out["done"], out
        _made_here(root)
        assert _branch(remote) == tip
        assert "Their fixup" in out["branch_left"] and "release again" not in out["branch_left"]
        assert "Release 0.5.0" not in out["branch_left"], "release's own commit isn't theirs"
        _removed_by_its_command(root, remote, out["branch_left"])


    @pytest.mark.parametrize("key", [None, "0123456789abcdef"])
    def test_no_branch_is_deleted_without_its_yes(tmp_path, fake, remote, capsys, key) -> None:
        """543 R3: no key, or one of another question."""
        root, left, _ = _closed(tmp_path, capsys, fake)
        assert _check(root, capsys)["leftover"]["deletes"]
        code, out = _release(root, capsys, approved=key)
        assert code == 0 and "delete branch" not in out["done"] and _branch(remote) == left, out
        _made_here(root)
        assert "no yes named" in out["branch_left"]
        _removed_by_its_command(root, remote, out["branch_left"])


    def test_git_push_off_deletes_nothing(tmp_path, fake, remote, capsys) -> None:
        """543 R4: `git.push` without release: `--check` says why the branch stays, and a run with the
        key it would have had pushes nothing at all."""
        root, _, _ = _closed(tmp_path, capsys, fake)
        key = _check(root, capsys)["leftover"]["approves"]
        _set_config(root, _config("local").replace("[git]\\n", "[git]\\npush = []\\n"))
        before = _refs(remote)
        said = _check(root, capsys)["leftover"]
        assert said["deletes"] is None and said["approves"] is None
        assert "git.push doesn't name release" in said["why"]
        code, out = _release(root, capsys, approved=key)
        assert code == 0 and _refs(remote) == before, out
        _made_here(root)
        assert "git.push doesn't name release" in out["branch_left"]
        _removed_by_its_command(root, remote, out["branch_left"])


    def test_a_remote_that_refuses_deletions_keeps_the_branch(tmp_path, fake, remote, capsys) -> None:
        """543 R5: what the remote said is why, and the command works once it allows them."""
        root, left, _ = _closed(tmp_path, capsys, fake)
        _git(remote, "config", "receive.denyDeletes", "true")
        key = _check(root, capsys)["leftover"]["approves"]
        code, out = _release(root, capsys, approved=key)
        assert code == 0 and _branch(remote) == left and "push" in out["done"], out
        _made_here(root)
        assert "couldn't be deleted" in out["branch_left"]
        _git(remote, "config", "receive.denyDeletes", "false")
        _removed_by_its_command(root, remote, out["branch_left"])


    @pytest.mark.parametrize("why", ["gone", "unread"])
    def test_a_leftover_never_stops_a_local_release(
        tmp_path, fake, remote, capsys, monkeypatch, why
    ) -> None:
        """543 R6: a branch somebody deleted already is no news; one that can't be read is said, and
        the release is made either way."""
        root, left, _ = _closed(tmp_path, capsys, fake)
        if why == "gone":
            _git(remote, "branch", "-D", BRANCH)
        else:
            _git(root, "remote", "set-url", "origin", str(tmp_path / "github.com" / "o" / "none.git"))
        shown = _check(root, capsys)
        code, out = _release(root, capsys, approved="0123456789abcdef")
        assert code == 0 and "tag" in out["done"], out
        _made_here(root)
        if why == "gone":
            assert not {"leftover", "branch_left"} & (set(shown) | set(out))
            assert REF not in _refs(root)
        else:
            assert shown["leftover"]["deletes"] is None and shown["leftover"]["command"] is None
            assert "couldn't read" in shown["leftover"]["why"]
            assert "couldn't read" in out["branch_left"]
            assert _git(root, "rev-parse", REF) == left == _branch(remote)


    @pytest.mark.parametrize("theirs", [False, True])
    def test_check_of_a_closed_one_writes_nothing(tmp_path, fake, remote, capsys, theirs) -> None:
        """543 R7: nothing here, on the remote or on GitHub, a commit of somebody else's there
        unfetched included."""
        root, _, _ = _closed(tmp_path, capsys, fake)
        if theirs:
            pr._push_theirs(pr._teammate(tmp_path, remote), BRANCH, {"a.txt": "x"}, "A fixup")
        before = _all(root), _refs(remote), fake()["prs"]
        assert _check(root, capsys)["leftover"]
        assert (_all(root), _refs(remote), fake()["prs"]) == before


    def test_a_proposal_with_no_pull_request_keeps_its_branch(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """543 R8: a proposal stopped after its push has no pull request GitHub could say is closed, so
        its branch is left and said."""
        root = _repo(tmp_path)
        with monkeypatch.context() as m:
            _killed(m, closing, "_tell_release", True)
            with pytest.raises(Stopped):
                _release(root, capsys)
        left = _record(root)["pushed"]
        assert _record(root)["number"] is None and _branch(remote) == left
        _set_config(root, _config("local"))
        said = _check(root, capsys)["leftover"]
        assert said["deletes"] is None and said["approves"] is None and "pull request" in said["why"]
        code, out = _release(root, capsys, approved="0123456789abcdef")
        assert code == 0 and _branch(remote) == left, out
        _made_here(root)
        _removed_by_its_command(root, remote, out["branch_left"])


    '''
    new = re_branch = new
    s = new.index("def _branch(remote")
    e = new.index("def _removed_by_its_command")
    new = new[:s] + '''def _branch(remote: Path) -> str | None:
        """The commit the release's branch is at on the remote."""
        refs = dict(ref.split() for ref in _refs(remote).splitlines())
        return refs.get(f"refs/heads/{BRANCH}")


    ''' + new[e:]
    t = t[:old_start] + new + t[old_end:]
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    python3 /tmp/s1_543.py && uv run --group dev pytest -q tests/test_release_pull_request.py -k "closed_one or somebody_pushed or without_its_yes or git_push_off or refuses_deletions or leftover or no_pull_request_keeps" 2>&1 | tail -30
Exit: 1
Output:
    Traceback (most recent call last):
      File "/tmp/s1_543.py", line 225, in <module>
        p.write_text(t, encoding="utf-8", newline="\n")
    TypeError: write_text() got an unexpected keyword argument 'newline'

### Call 20

Command:
    uv run --group dev python /tmp/s1_543.py && uv run --group dev pytest -q tests/test_release_pull_request.py -k "closed_one or somebody_pushed or without_its_yes or git_push_off or refuses_deletions or leftover or no_pull_request_keeps" 2>&1 | tail -30
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 300.7s, so the command didn't run

### Call 21

Command:
    git diff --stat; grep -n "_named\b\|short" scripts/closing.py | head
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 300.5s, so the command didn't run

### Call 22

Command:
    git diff --stat
Exit: 0
Output:
    (Bash completed with no output)

### Call 23

Command:
    uv run --group dev python /tmp/s1_543.py && uv run --group dev pytest -q tests/test_release_pull_request.py -k "closed_one or somebody_pushed or without_its_yes or git_push_off or refuses_deletions or leftover or no_pull_request_keeps" 2>&1 | tail -30
Exit: 0
Output:
    >       said = _check(root, capsys)["leftover"]
                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'leftover'

    tests/test_release_pull_request.py:1180: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_release_pull_request.py::test_a_closed_one_with_the_key_at_local_is_released_here
    FAILED tests/test_release_pull_request.py::test_a_closed_one_s_branch_is_deleted_on_the_yes_that_named_it
    FAILED tests/test_release_pull_request.py::test_a_commit_somebody_pushed_is_never_deleted[before]
    FAILED tests/test_release_pull_request.py::test_a_commit_somebody_pushed_is_never_deleted[after]
    FAILED tests/test_release_pull_request.py::test_a_commit_somebody_pushed_is_never_deleted[last]
    FAILED tests/test_release_pull_request.py::test_no_branch_is_deleted_without_its_yes[None]
    FAILED tests/test_release_pull_request.py::test_no_branch_is_deleted_without_its_yes[0123456789abcdef]
    FAILED tests/test_release_pull_request.py::test_git_push_off_deletes_nothing
    FAILED tests/test_release_pull_request.py::test_a_remote_that_refuses_deletions_keeps_the_branch
    FAILED tests/test_release_pull_request.py::test_a_leftover_never_stops_a_local_release[unread]
    FAILED tests/test_release_pull_request.py::test_check_of_a_closed_one_writes_nothing[False]
    FAILED tests/test_release_pull_request.py::test_check_of_a_closed_one_writes_nothing[True]
    FAILED tests/test_release_pull_request.py::test_a_proposal_with_no_pull_request_keeps_its_branch
    13 failed, 1 passed, 93 deselected in 81.61s (0:01:21)

### Call 24

Command:
    cat > /tmp/s1_543_code.py <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py")
    t = p.read_text(encoding="utf-8")
    def sub(a, b):
        global t
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    sub('''        self.due: list[dict] = []  # the merged release's units whose tag isn't made
    ''', '''        self.due: list[dict] = []  # the merged release's units whose tag isn't made
            self.leftover: dict | None = None  # the branch a closed one left, `_release_leftover()`'s
    ''')
    sub('''    if r.stands in table["begins"] and r.land != "pr":
            return None if r.land == sdlc.LAND_MODES[0] else _refuse(r, unknown)
    ''', '''    if r.stands in table["begins"] and r.land != "pr":
            if r.land != sdlc.LAND_MODES[0]:
                return _refuse(r, unknown)
            r.leftover = _release_leftover(r)
            return None
    ''')
    sub('''def _save_release(r: _ReleasePr, **more) -> str | None:
    ''', '''def _release_leftover(r: _ReleasePr) -> dict | None:
        """The branch a proposal that ended unmerged left on the remote, as the local release after it
        is about to be made (543), or None with none there: `deletes`, the words its question adds,
        and `approves`, the key a yes to them gives back; or `why` it stays. Its `command` removes it,
        None when it couldn't be read. Deleted only when the commit there is release's own, GitHub said
        its pull request is closed (it has a `number`), and `git.push` names release."""
        entry, branch, remote = r.entry or {}, sdlc.RELEASE_BRANCH, r.remote
        foreign = _release_foreign(r)
        sha, number = r.remote_branch, entry.get("number")
        if sha is None and not foreign:
            return None
        left = {"branch": branch, "remote": remote, "sha": sha, "number": number}
        push, why, command = _push_plan(r.main, r.cfg, "release"), None, None
        if sha is None:
            why = " ".join(foreign[0].split())
        else:
            command = f"git push --force-with-lease={branch}:{sha} {remote} :refs/heads/{branch}"
            if foreign:
                said, _ = _others_commits(r, branch, sha, entry.get("pushed"))
                why = (f"it holds commits release didn't push: {said}. Keep what you want of them on a "
                       "branch of its own first")  # fmt: skip
            elif number is None:
                why = "release knows no pull request of it, so none that GitHub says is closed"
            elif not push["on"]:
                why = push["off_because"]
        deletes = None if why else (
            f"delete {branch} from {remote}, where #{number}, closed without merging, left it"
        )  # fmt: skip
        approves = _commands_key(left) if deletes else None
        return {**left, "deletes": deletes, "why": why, "command": command, "approves": approves}


    def _leave_proposal(r: _ReleasePr, report: dict) -> None:
        """End a proposal that never merged, its release now made here (543), in that release's
        `report`: delete the branch it left when the yes named that and `git.push` names release, else
        say why it stays and what removes it, and forget the proposal. Nothing here fails the release,
        which is made."""
        r.report, left, keep = report, r.leftover, None
        if left:
            why = left["why"] or "no yes named its deletion"
            agreed = left["approves"] is not None and r.asked == left["approves"]
            if agreed and _push_plan(r.main, r.cfg, "release")["on"]:
                _drop_release_branch(r)
                why = report.pop("branch_left", None)
                if why:  # read again: a commit pushed since is why, and the command names the tip now
                    left = _release_leftover(r)
                    why = left and (left["why"] or " ".join(why.split()))
            if why:
                entry = r.entry or {}
                ours = [entry.get("pushed"), entry.get("commit")]
                keep = left["sha"] if left["sha"] in ours else ours[0] or ours[1]
                where = "may still be" if left["command"] is None else "is still"
                report["branch_left"] = f"{left['branch']} {where} on {left['remote']}: {why}"
                if left["command"]:
                    report["branch_left"] += f". Remove it with `{left['command']}`"
        _forget_release(r.main, report, keep)


    def _save_release(r: _ReleasePr, **more) -> str | None:
    ''')
    sub('''def _forget_release(main: Path, report: dict) -> None:
        """Remove the release's record and its ref: a failure is said, never refused, since the release
        is over."""
    ''', '''def _forget_release(main: Path, report: dict, keep: str | None = None) -> None:
        """Remove the release's record and its ref: a failure is said, never refused, since the release
        is over. With `keep`, release's own commit on a branch left on the remote, the ref stays on it,
        so the next proposal knows it for release's own (`_release_foreign()`)."""
    ''')
    sub('''    if sdlc._git(main, "rev-parse", "--verify", "-q", ref):
            sdlc._git(main, "update-ref", "-d", ref)
    ''', '''    if keep:
            sdlc._git(main, "update-ref", ref, keep)
        elif sdlc._git(main, "rev-parse", "--verify", "-q", ref):
            sdlc._git(main, "update-ref", "-d", ref)
    ''')
    p.write_text(t, encoding="utf-8", newline="\n")
    p = Path("scripts/sdlc.py")
    t = p.read_text(encoding="utf-8")
    sub('''    report, refusals = rel.report, rel.report["refusals"]

        def emit(code: int) -> int:
    ''', '''    report, refusals = rel.report, rel.report["refusals"]
        if in_flight and r.leftover:
            report["leftover"] = r.leftover

        def emit(code: int) -> int:
    ''')
    sub('''        report["skipped"] = [f"{name} (--check)" for name, _ in steps]
            return emit(0)
        for i, (name, step) in enumerate(steps):
            if err := step():
                report["skipped"] = [n for n, _ in steps[i:]]
                refusals''', '''        names = [name for name, _ in steps]
            if in_flight and r.leftover and r.leftover["deletes"]:
                names.append("delete branch")
            report["skipped"] = [f"{name} (--check)" for name in names]
            return emit(0)
        for i, (name, step) in enumerate(steps):
            if err := step():
                report["skipped"] = [n for n, _ in steps[i:]]
                refusals''')
    sub('''        # One whose pull request was closed, with the key back at `local`: this release is it.
            closing._forget_release(home, report)
    ''', '''        # One whose pull request was closed, with the key back at `local`: this release is it.
            closing._leave_proposal(r, report)
    ''')
    sub('''    merged; `approved` is that way's flag."""''', '''    merged. `approved` is the key of what the question named: that way's plan, or, here, the
        branch a closed pull request left, which this release deletes (`closing._leave_proposal()`)."""''')
    sub('''help="the key `--check` gave with its question, through a pull request"),''', '''help="the key `--check` gave with what its question named: a "
            "release through a pull request, or the branch a closed one left (`leftover`)"),''')
    sub('''# under `_main_lock()`, and gone with the release; `status` only reads it.
    ''', '''# under `_main_lock()`, and gone with the release; `status` only reads it. When a release made here
    # after a closed pull request leaves `RELEASE_BRANCH` on the remote, `PROPOSED_REF` alone stays, on
    # release's own commit there, so the next proposal replaces it (543).
    ''')
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/s1_543_code.py && uv run --group dev ruff format scripts tests/test_release_pull_request.py && uv run --group dev ruff check scripts tests/test_release_pull_request.py && git diff --stat && uv run --group dev pytest -q tests/test_release_pull_request.py -k "closed_one or somebody_pushed or without_its_yes or git_push_off or refuses_deletions or leftover or no_pull_request_keeps or local_release_is" 2>&1 | tail -40
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 25

Command:
    for i in 1 2; do uptime; done
Exit: 0
Output:
    20:37  up 13 days, 14:35, 2 users, load averages: 15.33 24.64 41.50
    20:37  up 13 days, 14:35, 2 users, load averages: 15.33 24.64 41.50

### Call 26

Command:
    uv run --group dev python /tmp/s1_543_code.py && uv run --group dev ruff format scripts tests/test_release_pull_request.py && uv run --group dev ruff check scripts tests/test_release_pull_request.py && git diff --stat && uv run --group dev pytest -q tests/test_release_pull_request.py -k "closed_one or somebody_pushed or without_its_yes or git_push_off or refuses_deletions or leftover or no_pull_request_keeps or local_release_is" 2>&1 | tail -40
Exit: 0
Output:
    1 file reformatted, 13 files left unchanged
    All checks passed!
     scripts/closing.py                 |  73 ++++++++++++-
     scripts/sdlc.py                    |  22 +++-
     tests/test_release_pull_request.py | 203 +++++++++++++++++++++++++++++++++++--
     3 files changed, 282 insertions(+), 16 deletions(-)
    ................                                                         [100%]
    16 passed, 91 deselected in 25.09s
    [This command modified 2 files you've previously read: scripts/sdlc.py, scripts/closing.py. Call Read before editing.]

### Call 27

Command:
    git diff scripts; grep -n "def _removed_by_its_command" -A8 tests/test_release_pull_request.py
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 28

Command:
    uv run --group dev python /tmp/s23_tests.py && uv run --group dev ruff format tests/test_release_pull_request.py && uv run --group dev ruff check tests/test_release_pull_request.py; uv run --group dev pytest -q tests/test_release_pull_request.py -k "next_proposal or after_bump or person_s or refuses_deletions" 2>&1 | grep -v "^    \|^$" | tail -60
Exit: 0
Output:
    capsys = <_pytest.capture.CaptureFixture object at 0x1091c73f0>
    >       assert "Release 0.5.0" not in " ".join(out["refusals"]), "release's own commit isn't theirs"
    E       AssertionError: release's own commit isn't theirs
    E       assert 'Release 0.5.0' not in 'sdlc-releas...elease again'
    E
    E         'Release 0.5.0' is contained here:
    E           f23b34 t: Release 0.5.0. Keep what you want of them on a branch of its own, then take them off origin yourself with `git push --force-with-lease=sdlc-release:0e79b8ec5ceb0147f6b1a4204df530c337a2d68e origin :refs/heads/sdlc-relea
    E         ?           +++++++++ ++++
    tests/test_release_pull_request.py:1283: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_release_pull_request.py::test_a_stray_file_after_bump_stages_is_never_taken
    FAILED tests/test_release_pull_request.py::test_a_failed_proposal_removes_what_after_bump_created[after_bump]
    FAILED tests/test_release_pull_request.py::test_a_failed_proposal_removes_what_after_bump_created[prepare]
    FAILED tests/test_release_pull_request.py::test_a_failed_proposal_removes_what_after_bump_created[commit]
    FAILED tests/test_release_pull_request.py::test_a_failed_proposal_removes_what_after_bump_created[stray]
    FAILED tests/test_release_pull_request.py::test_a_failed_proposal_keeps_what_may_be_the_person_s[shown]
    FAILED tests/test_release_pull_request.py::test_the_next_proposal_goes_on_after_a_closed_one[False]
    FAILED tests/test_release_pull_request.py::test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal
    8 failed, 5 passed, 104 deselected in 16.19s
    [This command modified 1 file you've previously read: tests/test_release_pull_request.py. Call Read before editing.]

### Call 29

Command:
    uv run --group dev ruff format scripts tests/test_release_pull_request.py && uv run --group dev ruff check scripts && uv run --group dev pytest -q tests/test_release_pull_request.py 2>&1 | grep -v "^    \|^$" | tail -40; git diff scripts | head -330
Exit: 0
Output:
         if in_flight:
             # One whose pull request was closed, with the key back at `local`: this release is it.
    -        closing._forget_release(home, report)
    +        closing._leave_proposal(r, report)
         if report["push"]["on"]:
             # The release is made either way: a push that fails is said, and publish finishes it.
             trunk = cfg["git"]["base"]
    @@ -10353,7 +10373,11 @@ def cmd_release(
         arg("--version", help="release as X.Y.Z instead of the computed version"),
         arg("--unit", help="release this one release unit alone, in a repo with [[release.unit]]"),
         arg("--metrics", action="store_true", help=METRICS_HELP),
    -    arg("--approved", help="the key `--check` gave with its question, through a pull request"),
    +    arg(
    +        "--approved",
    +        help="the key `--check` gave with what its question named: a "
    +        "release through a pull request, or the branch a closed one left (`leftover`)",
    +    ),
     )
     def cli_release(root: Path, home: Path, args) -> int:
         return cmd_release(

### Call 30

Command:
    uv run --group dev ruff format scripts tests/test_release_pull_request.py && uv run --group dev ruff check scripts && uv run --group dev pytest -q tests/test_release_pull_request.py 2>&1 | grep -v "^    \|^$" | tail -40
Exit: 0
Output:
    14 files left unchanged
    All checks passed!
    ........................................................................ [ 61%]
    .............................................                            [100%]
    117 passed in 195.68s (0:03:15)

### Call 31

Command:
    cat > /tmp/s4.py <<'EOF'
    from pathlib import Path


    def edit(path, *pairs):
        p = Path(path)
        t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")


    edit("skills/release/SKILL.md", (
    """each says what it needs (the main checkout, on `main`, committed; a tag that doesn't exist yet;
    something with an impact other than `none`).
    """, """each says what it needs (the main checkout, on `main`, committed; a tag that doesn't exist yet;
    something with an impact other than `none`).

    When `leftover` is in the output, an earlier release's pull request ended without merging and left
    its branch, `sdlc-release`, on the remote. Show `leftover.deletes`, what this release will also
    delete, or, when that is null, `leftover.why` the branch stays and the `leftover.command` that
    removes it, which the human runs.
    """), (
    """pushed.`, with units `…and tag each, then push <git.base> and each tag to <remote>?`: a pushed
    release reaches whoever installs from the remote. With `cases`, say where the
    """, """pushed.`, with units `…and tag each, then push <git.base> and each tag to <remote>?`: a pushed
    release reaches whoever installs from the remote. With `leftover.deletes` set, end it with `…, and
    <leftover.deletes>?`, the script's words as they are, and put them in each yes option's `preview`
    too: the branch is deleted only on a yes that named it. With `cases`, say where the
    """), (
    """With `--unit <unit>` and `--version X.Y.Z` exactly as approved, if either was. Exit 0 is `done`:
    """, """With `--unit <unit>` and `--version X.Y.Z` exactly as approved, if either was, and
    `--approved <leftover.approves>` only after a yes to a question that named `leftover.deletes`:
    without it the release is made and the branch stays. Exit 0 is `done`:
    """), (
    """If the output's `retro_due.due` is true, add one line after it""",
    """With `delete branch` in `done`, say the branch a closed pull request left is gone from the remote.
    With `branch_left`, say it as printed: why the branch is still there, and the one command that
    removes it, the human's to run. The release is made either way.

    If the output's `retro_due.due` is true, add one line after it"""))

    edit("AGENTS.md", (
    """  asks. `_push_change()`, the one forced push, is called only where the repo lands through a pull
      request: by close's `_propose()`, for the change's own branch alone, and by release's
      `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which the second
      deletes. Each names in its lease the exact commit expected there, and the base branch is always
      refused. Ship never pushes.
    """, """  asks. `_push_change()`, the one forced push, is called only for what lands, or was proposed,
      through a pull request: by close's `_propose()`, for the change's own branch alone, and by
      release's `_propose_release()` and `_drop_release_branch()`, for `sdlc-release` alone, which the
      second deletes: once a release has merged, or, in the local release made after its pull request
      was closed unmerged (`_leave_proposal()`), when `git.push` names release and the question named
      the deletion. Each names in its lease the exact commit expected there, and the base branch is
      always refused. Ship never pushes.
    """))

    edit("docs/REFERENCE.md", (
    """- **Closed unmerged,** it counts as no release: the next run asks to propose it afresh, or makes a
      local one if the key is back at `local`.
    """, """- **Closed unmerged,** it counts as no release: the next run asks to propose it afresh, or makes a
      local one if the key is back at `local`. That local release also deletes the `sdlc-release` its
      pull request left on the remote. `release --check` reports it as `leftover`, whose `deletes` the
      question names and whose `approves` the run takes as `--approved <key>`. The branch stays, and
      `branch_left` says why and gives the one command that removes it, when no yes named the deletion,
      `git.push` doesn't name `release`, somebody else pushed to the branch, no pull request of the
      release is known to be closed, or the remote refuses. The release is made either way, and the
      next one through a pull request replaces the commit release left there, naming it in its question.
    """), (
    """the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, and a
    release already proposed""", """the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, but for
    the ref when a local release leaves a closed one's branch on the remote: it stays until the next
    proposal, which knows the branch's commit by it, in this clone alone. A
    release already proposed"""))

    edit("scripts/closing.py", (
    """proposes (`_propose_release()`), waits (`_wait_release()`) or tags what GitHub merged
    (`_finish_release()`), or gives the release back to be made locally. This repo lists the file in
    """, """proposes (`_propose_release()`), waits (`_wait_release()`) or tags what GitHub merged
    (`_finish_release()`), or gives the release back to be made locally, which ends a closed one with
    `_leave_proposal()` (543). This repo lists the file in
    """), (
    """`_propose_release()` and `_drop_release_branch()` for `sdlc.RELEASE_BRANCH`: never the base's, with
    a lease naming the exact commit expected there. On""", """`_propose_release()` and `_drop_release_branch()` for `sdlc.RELEASE_BRANCH`: never the base's, with
    a lease naming the exact commit expected there. The branch a closed pull request left is deleted
    only by the local release after it, on a yes that named it and with `git.push` naming release. On"""))

    edit("tests/test_modules.py", ('    "_forget_release",\n', '    "_leave_proposal",\n'))

    edit("tests/test_skills.py", (
    """# `sdlc-release`, which its finish deletes.
    """, """# `sdlc-release`, which its finish deletes, or the local release after a closed one (543).
    """), (
    """    is called by close, of the change's own branch, and by release (534), of `sdlc-release`, when
        the repo lands through a pull request. Ship never pushes.\"\"\"
    """, """    is called by close, of the change's own branch, and by release (534), of `sdlc-release`, for
        what lands through a pull request, or was closed there (543 R13), whose branch only
        `_leave_proposal()` deletes, once it has read `git.push`. Ship never pushes.\"\"\"
    """), (
    """    assert _callers_of(sources, "_release_pr") == {"cmd_release"}
    """, """    assert _callers_of(sources, "_release_pr") == {"cmd_release"}
        drops = _callers_of(sources, "_drop_release_branch")
        assert drops == {"_finish_release", "_leave_proposal"}, drops
        assert _callers_of(sources, "_leave_proposal") == {"cmd_release"}
    """), (
    """    for name in ("_close_preview", "_release_plan", "_push_tags"):
    """, """    for name in ("_close_preview", "_release_plan", "_push_tags", "_leave_proposal"):
    """), (
    """def _function(source: str, name: str) -> str:
    """, """def test_release_deletes_a_leftover_only_on_the_yes_that_named_it() -> None:
        \"\"\"543 R12: the branch a closed pull request left is shown in Step 1, named in the one WAIT's
        question and its preview in the script's words, deleted by a key given only after that yes, and
        reported when it stays.\"\"\"
        text = (ROOT / "skills" / "release" / "SKILL.md").read_text(encoding="utf-8")
        assert len(re.findall(r"^#+ .*WAIT", text, re.M)) == 1
        parts = [" ".join(p.split()) for p in re.split(r"^## (?:Step \\d|Out of scope)", text, flags=re.M)]
        show, ask, run, report = parts[2:6]
        for name in ("`leftover`", "`leftover.deletes`", "`leftover.why`", "`leftover.command`"):
            assert name in show, name
        assert "end it with `…, and <leftover.deletes>?`" in ask
        assert "put them in each yes option's `preview` too" in ask
        assert "only on a yes that named it" in ask
        assert (
            "`--approved <leftover.approves>` only after a yes to a question that named "
            "`leftover.deletes`" in run
        )
        assert "leftover.approves" not in show + ask + report
        assert "`branch_left`" in report and "`delete branch` in `done`" in report


    def _function(source: str, name: str) -> str:
    """))
    Path(".sdlc/work/543-release-removes-a-closed-proposals-branch/checks.md").write_text("""# Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs name the deletion

    R14: each doc says that the local release after a closed pull request deletes its branch, and only
    rewording it back would lose that.

    ```sh
    set -e
    said() { tr -s '[:space:]' ' ' < "$1" | grep -qF -- "$2"; }
    said AGENTS.md '(`_leave_proposal()`), when `git.push` names release and the question named the deletion'
    said docs/REFERENCE.md 'That local release also deletes the `sdlc-release`'
    said docs/REFERENCE.md 'reports it as `leftover`'
    said docs/REFERENCE.md '`branch_left` says why'
    said docs/REFERENCE.md 'but for the ref when a local release leaves'
    said scripts/closing.py 'The branch a closed pull request left is deleted only by the local release after it'
    ```
    """, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/s4.py && uv run --group dev ruff format tests scripts && uv run --group dev ruff check tests scripts && uv run --group dev pytest -q tests/test_skills.py tests/test_modules.py tests/test_feature_map.py tests/test_release_lifecycle.py 2>&1 | grep -v "^    \|^$" | tail -30; git diff --stat
Exit: 0
Output:
       |
    38 | …`sdlc.RELEASE_BRANCH`: never the base's, with
    39 | …anch a closed pull request left is deleted
    40 | …d it and with `git.push` naming release. On a change's branch that may be a teammate's:
       |                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    41 | …nto the change's own commit first
    42 | …(`_agreed()`), and any other is refused
       |

    Found 1 error.
     AGENTS.md                          |  12 +-
     docs/REFERENCE.md                  |  12 +-
     scripts/closing.py                 |  98 ++++++++++--
     scripts/sdlc.py                    |  38 ++++-
     skills/release/SKILL.md            |  17 ++-
     tests/test_modules.py              |   2 +-
     tests/test_release_pull_request.py | 304 ++++++++++++++++++++++++++++++++++++-
     tests/test_skills.py               |  35 ++++-
     8 files changed, 478 insertions(+), 40 deletions(-)
    [This command modified 3 files you've previously read: tests/test_skills.py, scripts/closing.py, tests/test_modules.py. Call Read before editing.]

### Call 32

Command:
    cat > /tmp/s5.py <<'EOF'
    from pathlib import Path
    p = Path("scripts/closing.py"); t = p.read_text(encoding="utf-8")
    a = """only by the local release after it, on a yes that named it and with `git.push` naming release. On a change's branch that may be a teammate's:
    plain"""
    assert t.count(a) == 1
    t = t.replace(a, """only by the local release after it, on a yes that named it and with `git.push` naming release. On a
    change's branch that may be a teammate's: plain""")
    p.write_text(t, encoding="utf-8", newline="\n")
    p = Path("docs/REFERENCE.md"); t = p.read_text(encoding="utf-8")
    i = t.index("the git common dir and the ref `refs/sdlc/proposed/sdlc-release`"); j = t.index("\n\n", i)
    import textwrap
    t = t[:i] + "\n".join(textwrap.wrap(" ".join(t[i:j].split()), 100, break_on_hyphens=False, break_long_words=False)) + t[j:]
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/s5.py && uv run --group dev ruff check tests scripts && sed -n 28,45p scripts/closing.py && git diff docs AGENTS.md skills && uv run --group dev pytest -q tests/test_skills.py tests/test_modules.py tests/test_feature_map.py tests/test_release_lifecycle.py 2>&1 | grep -v "^    \|^$" | tail -30; sh -c "$(awk '/^```sh/{f=1;next} /^```/{f=0} f' .sdlc/work/543-release-removes-a-closed-proposals-branch/checks.md)"; echo "check exit $?"
Exit: 0
Output:
    E501 Line too long (129 > 100)
      --> scripts/closing.py:41:101
       |
    39 | a lease naming the exact commit expected there. The branch a closed pull request left is deleted
    40 | only by the local release after it, on a yes that named it and with `git.push` naming release. On a
    41 | change's branch that may be a teammate's: plain commits on top of what close pushed are folded into the change's own commit first
       |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    42 | (`_folded()`, 533), only behind a yes that named each (`_agreed()`), and any other is refused
    43 | (`_sort_fixups()`). While a change waits on its pull request, its `Close` commit is on its remote
       |

    Found 1 error.
    check exit 0

### Call 33

Command:
    cat > /tmp/s6.py <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("scripts/closing.py"); t = p.read_text(encoding="utf-8")
    i = t.index("What it keeps: the core pushes"); j = t.index("The measure step reads a factory", i)
    t = t[:i] + "\n".join(textwrap.wrap(" ".join(t[i:j].split()), 100, break_on_hyphens=False, break_long_words=False)) + "\n" + t[j:]
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/s6.py && uv run --group dev ruff check tests scripts && sed -n 30,62p scripts/closing.py && git diff docs AGENTS.md skills && uv run --group dev pytest -q tests/test_skills.py tests/test_modules.py tests/test_feature_map.py tests/test_release_lifecycle.py 2>&1 | grep -v "^    \|^$" | tail -30; sh -c "$(awk '/^```sh/{f=1;next} /^```/{f=0} f' .sdlc/work/543-release-removes-a-closed-proposals-branch/checks.md)"; echo "check exit $?"
Exit: 0
Output:
    ........................................................................ [ 60%]
    ........................................................................ [ 68%]
    ........................................................................ [ 77%]
    ........................................................................ [ 85%]
    ........................................................................ [ 94%]
    ..............................................                           [100%]
    =================================== FAILURES ===================================
    ________________________ test_only_the_named_steps_push ________________________
    >       assert _callers_of(sources, "_leave_proposal") == {"cmd_release"}
    E       AssertionError: assert {'_drop_relea...'cmd_release'} == {'cmd_release'}
    E
    E         Extra items in the left set:
    E         '_release_foreign'
    E         '_drop_release_branch'
    E         Use -v to get more diff
    tests/test_skills.py:905: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_only_the_named_steps_push - AssertionError:...
    1 failed, 837 passed in 84.18s (0:01:24)
    check exit 0

### Call 34

Command:
    uv run --group dev ruff check scripts; uv run --group dev pytest -q tests/test_skills.py -k "push or leftover or release"; grep -n -i "untracked" docs/REFERENCE.md | head -20; git grep -n -i "three callers\|only where the repo lands through" -- docs AGENTS.md README.md scripts tests
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 35

Command:
    uv run --group dev pytest -q --tb=short tests/test_release_pull_request.py -k "check_of_a_closed or no_pull_request_keeps or leftover_never or next_proposal_goes or after_bump_created or stray_file" 2>&1 | grep "^E  \|^FAILED\|passed\|failed"
Exit: 0
Output:
    E    +  where {'changes', 'done', 'files', 'leftover', 'next', 'notes', ...} = set({'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...})
    E    +  and   {'branch_left', 'changes', 'done', 'files', 'leftover', 'next', ...} = set({'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...})
    E   AssertionError: assert (('refs/heads...LOSED', ...}]) == (('refs/heads...LOSED', ...}])
    E
    E     At index 0 diff: ('refs/heads/main 3f3ee20da97edee7772c53682281c09004bbf9c7\nrefs/remotes/origin/main 3f3ee20da97edee7772c53682281c09004bbf9c7\nrefs/remotes/origin/sdlc-release 9eab8d819e6e2f234f49c49b6d2dfa3e8ef1a9d7\nrefs/sdlc/propo
    E
    E     ...Full output truncated (2 lines hidden), use '-vv' to show
    E   AssertionError: assert ('delete sdlc-release from origin, where #None, closed without merging, left it' is None)
    E   AssertionError: Release 0.5.1: set it in pkg.json, commit "Release 0.5.1" with these notes on a branch of its own, push it to origin as sdlc-release and open a pull request into main, which GitHub merges by rebase once its rules pass? N
    E   assert (('in place of `3994235`, which an earlier release left there' in 'Release 0.5.1: set it in pkg.json, commit "Release 0.5.1" with these notes on a branch of its own, push it to origin ...erged commit v0.5.1, pushes that tag to or
    FAILED tests/test_release_pull_request.py::test_a_stray_file_after_bump_stages_is_never_taken
    FAILED tests/test_release_pull_request.py::test_a_failed_proposal_removes_what_after_bump_created[after_bump]
    FAILED tests/test_release_pull_request.py::test_a_failed_proposal_removes_what_after_bump_created[prepare]
    FAILED tests/test_release_pull_request.py::test_a_failed_proposal_removes_what_after_bump_created[commit]
    FAILED tests/test_release_pull_request.py::test_a_failed_proposal_removes_what_after_bump_created[stray]
    FAILED tests/test_release_pull_request.py::test_a_leftover_never_stops_a_local_release[gone]
    FAILED tests/test_release_pull_request.py::test_check_of_a_closed_one_writes_nothing[True]
    FAILED tests/test_release_pull_request.py::test_a_proposal_with_no_pull_request_keeps_its_branch
    FAILED tests/test_release_pull_request.py::test_the_next_proposal_goes_on_after_a_closed_one[False]
    9 failed, 3 passed, 105 deselected in 16.11s

### Call 36

Command:
    uv run --group dev pytest -q --tb=short tests/test_release_pull_request.py -k "without_its_yes or git_push_off or person_s" 2>&1 | grep "^E  \|^FAILED\|passed\|failed"; git diff scripts/closing.py | grep "^+" | grep -n "left = \|check_only\|elif"
Exit: 0
Output:
    E    +  where False = exists()
    E    +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-5064/test_a_failed_proposal_keeps_w2/repo/conf/my.env').exists
    E   AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...}
    E   assert (0 == 0 and 'delete branch' not in ['version files', 'commit', 'tag', 'delete branch', 'push'])
    E   AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...}
    E   assert (0 == 0 and 'delete branch' not in ['version files', 'commit', 'tag', 'delete branch', 'push'])
    E   AssertionError: assert ('delete sdlc-release from origin, where #1000, closed without merging, left it' is None)
    FAILED tests/test_release_pull_request.py::test_a_failed_proposal_keeps_what_may_be_the_person_s[untracked]
    FAILED tests/test_release_pull_request.py::test_a_failed_proposal_keeps_what_may_be_the_person_s[ignored]
    FAILED tests/test_release_pull_request.py::test_a_failed_proposal_keeps_what_may_be_the_person_s[shown]
    FAILED tests/test_release_pull_request.py::test_no_branch_is_deleted_without_its_yes[None]
    FAILED tests/test_release_pull_request.py::test_no_branch_is_deleted_without_its_yes[0123456789abcdef]
    FAILED tests/test_release_pull_request.py::test_git_push_off_deletes_nothing
    6 failed, 111 deselected in 7.55s
    45:+    left = {"branch": branch, "remote": remote, "sha": sha, "number": number}
    55:+        elif number is None:
    57:+        elif False:
    79:+                left = _release_leftover(r)
    97:+    elif sdlc._git(main, "rev-parse", "--verify", "-q", ref):
    98:+    elif not entry and r.remote_branch:

### Call 37

Command:
    uv run --group dev pytest -q --tb=short tests/test_release_pull_request.py -k "is_deleted_on_the_yes or on_top_of_a_leftover" 2>&1 | grep "^E  \|^FAILED\|passed\|failed"
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 38

Command:
    uv run --group dev pytest -q --tb=short tests/test_release_pull_request.py -k "is_deleted_on_the_yes or on_top_of_a_leftover" 2>&1 | grep "^E  \|^FAILED\|passed\|failed"
Exit: 0
Output:
    E   AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...}
    E   assert (0 == 0 and 'delete branch' in ['version files', 'commit', 'tag', 'push'])
    E   AssertionError: {'version': '0.5.0', 'next': '0.5.1', 'tag': 'v0.5.1', 'files': ['pkg.json'], ...}
    E   assert (0 == 1)
    FAILED tests/test_release_pull_request.py::test_a_closed_one_s_branch_is_deleted_on_the_yes_that_named_it
    FAILED tests/test_release_pull_request.py::test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal
    2 failed, 115 deselected in 47.13s

### Call 39

Command:
    uv run --group dev pytest -q --tb=short tests/test_release_pull_request.py tests/test_skills.py -k "somebody_pushed or refuses_deletions or next_proposal_goes or only_the_named or leftover_only_on" 2>&1 | grep "^E  \|^FAILED\|passed\|failed"
Exit: 0
Output:
    E     File "<path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/scripts/closing.py", line 4270
    E       elifsdlc._git(main, "rev-parse", "--verify", "-q", ref):
    E                                                              ^
    E   SyntaxError: invalid syntax
    E     File "<path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch/scripts/closing.py", line 4270
    E       elifsdlc._git(main, "rev-parse", "--verify", "-q", ref):
    E                                                              ^
    E   SyntaxError: invalid syntax

### Call 40

Command:
    uv run --group dev pytest -q --tb=short tests/test_release_pull_request.py tests/test_skills.py -k "somebody_pushed or refuses_deletions or next_proposal_goes or only_the_named or leftover_only_on" 2>&1 | grep "^E  \|^FAILED\|passed\|failed"
Exit: 0
Output:
    E   AssertionError: {'version': '0.4.2', 'next': '0.5.0', 'tag': 'v0.5.0', 'files': ['pkg.json'], ...}
    E   assert (0 == 0 and 'delete branch' not in ['version files', 'commit', 'tag', 'delete branch', 'push'])
    E   AssertionError: sdlc-release is still on origin: sdlc-release couldn't be deleted from origin: remote: error: denying ref deletion for refs/heads/sdlc-release To <tmp>/pytest-of-jafaeld
    E   assert (0 == 1)
    E    +  where 0 = len([])
    E   AssertionError: {'version': '0.5.0', 'next': '0.5.1', 'tag': 'v0.5.1', 'files': ['pkg.json'], ...}
    E   assert 1 == 0
    E   assert '`--approved <leftover.approves>` only after a yes to a question that named `leftover.deletes`' in '— Make it ```bash uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py release ``` With `--unit <unit>` an...it fails,
    E   AssertionError: assert ['_push_chang...ut its lease'] == []
    E
    E     Left contains one more item: '_push_change() forces without its lease'
    E     Use -v to get more diff
    FAILED tests/test_release_pull_request.py::test_a_commit_somebody_pushed_is_never_deleted[before]
    FAILED tests/test_release_pull_request.py::test_a_commit_somebody_pushed_is_never_deleted[after]
    FAILED tests/test_release_pull_request.py::test_a_commit_somebody_pushed_is_never_deleted[last]
    FAILED tests/test_release_pull_request.py::test_a_remote_that_refuses_deletions_keeps_the_branch
    FAILED tests/test_release_pull_request.py::test_the_next_proposal_goes_on_after_a_closed_one[False]
    FAILED tests/test_skills.py::test_release_deletes_a_leftover_only_on_the_yes_that_named_it
    FAILED tests/test_skills.py::test_only_the_named_steps_push - AssertionError:...
    7 failed, 1 passed, 723 deselected in 12.71s

### Call 41

Command:
    uv run --group dev pytest -q --tb=short tests/test_release_pull_request.py tests/test_skills.py -k "leftover_never or only_the_named" 2>&1 | grep "^E  \|^FAILED\|passed\|failed"
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302s, so the command didn't run

### Call 42

Command:
    uv run --group dev pytest -q --tb=short tests/test_release_pull_request.py tests/test_skills.py -k "leftover_never or only_the_named" 2>&1 | grep "^E  \|^FAILED\|passed\|failed"
Exit: 0
Output:
    E   AssertionError: assert ('delete sdlc-release from origin, where #1000, closed without merging, left it' is None)
    E   AssertionError: _leave_proposal pushes without git.push
    E   assert '_push_plan(' in 'r: _ReleasePr, report: dict) -> None:\n    """End a proposal that never merged, its release now made here (543), in t...     report["branch_left"] += f". Remove it with `{left[\'command\']}`"\n    _forget_releas
    E    +  where 'r: _ReleasePr, report: dict) -> None:\n    """End a proposal that never merged, its release now made here (543), in t...     report["branch_left"] += f". Remove it with `{left[\'command\']}`"\n    _forget_release(r.main, repo
    FAILED tests/test_release_pull_request.py::test_a_leftover_never_stops_a_local_release[unread]
    FAILED tests/test_skills.py::test_only_the_named_steps_push - AssertionError:...
    2 failed, 1 passed, 728 deselected in 10.75s

### Call 43

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 44

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 45

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    461 files already formatted

### Call 46

Command:
    uv run --group dev pytest -q tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_release.py tests/test_skills.py tests/test_modules.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 20%]
    ........................................................................ [ 27%]
    ........................................................................ [ 34%]
    ........................................................................ [ 41%]
    ........................................................................ [ 48%]
    ........................................................................ [ 55%]
    ........................................................................ [ 62%]
    ........................................................................ [ 68%]
    ........................................................................ [ 75%]
    ........................................................................ [ 82%]
    ........................................................................ [ 89%]
    ........................................................................ [ 96%]
    ....................................                                     [100%]
    1044 passed in 282.55s (0:04:42)

### Call 47

Command:
    ! git grep -n -e "only where the repo lands through a pull" -e "both gone with the release, and a" -- AGENTS.md README.md docs scripts skills tests && sh .sdlc/work/543-release-removes-a-closed-proposals-branch/../../../scripts/none.sh 2>/dev/null; git grep -n "_push_change\|forced push\|_drop_release_branch" -- docs README.md AGENTS.md .sdlc/SDLC.md .sdlc/REVIEW.md .sdlc/PRODUCT.md guide plugins/factory/README.md; git status --short; git diff scripts | grep "^[-+]"
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 48

Command:
    sed -n '/^```sh/,/^```/p' .sdlc/work/543-release-removes-a-closed-proposals-branch/checks.md | sed '1d;$d' | sh
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 49

Command:
    ! git grep -n -e "only where the repo lands through a pull" -e "both gone with the release, and a" -- AGENTS.md README.md docs scripts skills tests
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 50

Command:
    git grep -n "_push_change\|forced push\|_drop_release_branch" -- docs README.md AGENTS.md .sdlc/SDLC.md .sdlc/REVIEW.md .sdlc/PRODUCT.md guide plugins/factory/README.md; git status --short; git diff scripts | grep "^[-+]"
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 51

Command:
    uv run --quiet --script scripts/sdlc.py accept 543
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 52

Command:
    ! git grep -n -e "only where the repo lands through a pull" -e "both gone with the release, and a" -- AGENTS.md README.md docs scripts skills tests
Exit: 0
Output:
    (Bash completed with no output)

### Call 53

Command:
    uv run --quiet --script scripts/sdlc.py accept 543
Exit: 0
Output:
      "checks": [
        {
          "name": "The docs name the deletion",
          "command": "set -e\nsaid() { tr -s '[:space:]' ' ' < \"$1\" | grep -qF -- \"$2\"; }\nsaid AGENTS.md '(`_leave_proposal()`), when `git.push` names release and the question named the deletion'\nsaid docs/REFERENCE.md 'That local release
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
      "base": "de565e71233e13148dc28f56604dfaa254c1be3e",
      "problems": [],
      "warnings": []
    }

### Call 54

Command:
    git grep -n "_push_change\|forced push\|_drop_release_branch" -- docs README.md AGENTS.md .sdlc/SDLC.md .sdlc/REVIEW.md .sdlc/PRODUCT.md guide plugins/factory/README.md; git status --short; git diff scripts | grep "^[-+]"
Exit: 0
Output:
    +            held = _git(home, "ls-files", "--others", "-z")
    +            rel.here = None if held is None else set(held.split("\0"))
    -    merged; `approved` is that way's flag."""
    +    merged. `approved` is the key of what the question named: that way's plan, or, here, the
    +    branch a closed pull request left, which this release deletes (`closing._leave_proposal()`)."""
    +    if in_flight and r.leftover:
    +        report["leftover"] = r.leftover
    -        report["skipped"] = [f"{name} (--check)" for name, _ in steps]
    +        names = [name for name, _ in steps]
    +        if in_flight and r.leftover and r.leftover["deletes"]:
    +            names.append("delete branch")
    +        report["skipped"] = [f"{name} (--check)" for name in names]
    -        closing._forget_release(home, report)
    +        closing._leave_proposal(r, report)
    -    arg("--approved", help="the key `--check` gave with its question, through a pull request"),
    +    arg(
    +        "--approved",
    +        help="the key `--check` gave with what its question named: a "
    +        "release through a pull request, or the branch a closed one left (`leftover`)",
    +    ),

### Call 55

Command:
    uv run --group dev pytest -q --tb=short tests/test_release_pull_request.py -k record_missed
Exit: 1
Output:
    F                                                                        [100%]
    =================================== FAILURES ===================================
    _____________ test_a_push_the_record_missed_is_still_release_s_own _____________
    tests/test_release_pull_request.py:1238: in test_a_push_the_record_missed_is_still_release_s_own
        assert REF in _refs(root) and _git(root, "rev-parse", REF) == left
    E   AssertionError: assert ('refs/sdlc/proposed/sdlc-release' in 'refs/heads/main 207a11208efa39a91edf19fd3dfb1b32eebcb9b2\nrefs/remotes/origin/main 0fbf3eef26b29ff42e4d9f296360d0d516...\nrefs/tags/v0.4.2 24b08b288a6db488295b5611721548ac580
    E    +  where 'refs/heads/main 207a11208efa39a91edf19fd3dfb1b32eebcb9b2\nrefs/remotes/origin/main 0fbf3eef26b29ff42e4d9f296360d0d516...\nrefs/tags/v0.4.2 24b08b288a6db488295b5611721548ac5809e107\nrefs/tags/v0.5.0 b36755f184faa598b0c58dbba82
    =========================== short test summary info ============================
    FAILED tests/test_release_pull_request.py::test_a_push_the_record_missed_is_still_release_s_own
    1 failed, 117 deselected in 67.24s (0:01:07)

### Call 56

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    461 files already formatted

### Call 57

Command:
    uv run --group dev pytest -q tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_release.py tests/test_skills.py tests/test_modules.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 20%]
    ........................................................................ [ 27%]
    ........................................................................ [ 34%]
    ........................................................................ [ 41%]
    ........................................................................ [ 48%]
    ........................................................................ [ 55%]
    ........................................................................ [ 62%]
    ........................................................................ [ 68%]
    ........................................................................ [ 75%]
    ........................................................................ [ 82%]
    ........................................................................ [ 89%]
    ........................................................................ [ 96%]
    .....................................                                    [100%]
    1045 passed in 311.77s (0:05:11)

## Run 2

Session: f1acddc6-7408-466f-9a0c-167967321392
Task: fix

### Call 1

Command:
    cat .sdlc/work/543-release-removes-a-closed-proposals-branch/build/round-1.gate.md; git status --short
Exit: 75
Output:
    543-release-removes-a-closed-proposals-branch: the machine's slots stayed short for 303s, so the command didn't run

### Call 2

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    466 files already formatted

### Call 3

Command:
    uv run --group dev pytest -q tests/test_suite_shape.py tests/test_release_pull_request.py
Exit: 0
Output:
    ........................................................................ [ 58%]
    ....................................................                     [100%]
    124 passed in 213.65s (0:03:33)

