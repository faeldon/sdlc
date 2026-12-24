# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3be6b1ab-6c00-446c-a410-11ddc82094b3
Task: build

### Call 1

Command:
    cd .sdlc/work/557-release-leftover-kept-through-a-kill && ls -la && cat intent.md spec.md plan.md; cat decisions.md notes.md 2>/dev/null; cd - ; git status --short; git log --oneline -3; echo $SDLC_CPUS; grep -n "sdlc-release\|leftover\|RELEASE_RECORD" -r scripts/*.py docs README.md skills | cut -c1-220
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 2

Command:
    cat .sdlc/work/557-release-leftover-kept-through-a-kill/*.md; ls -la .sdlc/work/557-release-leftover-kept-through-a-kill
Exit: 0
Output:
    In `scripts/closing.py`, make the record say the leftover is release's own before
    `refs/sdlc/proposed/sdlc-release` is moved off it: write the record (its `pushed`, the leftover,
    and the new `commit`) under `_main_lock()` before the `update-ref`, and have the run after a kill
    that finds the record's `commit` with the ref not on it move the ref there, rather than make the
    commit again; or keep the order and have `_release_foreign()` also take the commit the ref's
    reflog names before it, whichever is smaller and keeps the record the one reader of what release
    pushed. Keep `RELEASE_LIFECYCLE` in `scripts/run_records.py` as the one place a state is
    declared: add none unless the fix needs one.

    Test it in `tests/test_pull_request.py` beside 543's tests of a leftover, on the bare remote and
    fake `gh` there: kill the proposal at each point between the commit and the record (a stand-in
    for `_save_release()` that raises, and one for the ref's update), then run release again and
    assert it replaces the leftover with no refusal, one commit and one pull request; and assert a
    commit release never pushed is still refused. Run
    `uv run --group dev pytest tests/test_pull_request.py -q`.
    total 8
    drwxr-xr-x@ 4 jafaeldon  staff   128 Dec 24 22:21 .
    drwxr-xr-x@ 4 jafaeldon  staff   128 Dec 24 22:21 ..
    -rw-r--r--@ 1 jafaeldon  staff  3658 Dec 24 22:21 intent.md
    drwxr-xr-x@ 5 jafaeldon  staff   160 Dec 24 22:26 runs

### Call 3

Command:
    git status --short; git log --oneline -3; echo "cpus=$SDLC_CPUS"; grep -rnE "sdlc-release|leftover|RELEASE_RECORD" scripts docs README.md skills | cut -c1-200
Exit: 0
Output:
    scripts/sdlc.py:10509:    if in_flight and r.leftover:
    scripts/sdlc.py:10510:        report["leftover"] = r.leftover
    scripts/sdlc.py:10543:        if in_flight and r.leftover and r.leftover["deletes"]:
    scripts/sdlc.py:10580:        "release through a pull request, or the branch a closed one left (`leftover`)",
    docs/REFERENCE.md:2106:   and puts the checkout back. It pushes that commit as `sdlc-release` and opens a pull request,
    docs/REFERENCE.md:2116:   deletes `sdlc-release` from the remote, and runs none of the host's commands.
    docs/REFERENCE.md:2128:  local one if the key is back at `local`. That local release also deletes the `sdlc-release` its
    docs/REFERENCE.md:2129:  pull request left on the remote. `release --check` reports it as `leftover`, whose `deletes` the
    docs/REFERENCE.md:2135:- **A commit on `sdlc-release` that release didn't push** is listed and never overwritten.
    docs/REFERENCE.md:2142:release due for what it carries, from what release last saw, never asking GitHub. What release keeps between its runs is `sdlc-release.json` in
    docs/REFERENCE.md:2143:the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, but
    docs/REFERENCE.md:2526:whole micro-dollars and ten-thousandths of a minute, leftovers to the largest remainders, so they
    skills/release/SKILL.md:26:`main` moves only on GitHub: release pushes its commit to `sdlc-release` and opens a pull request,
    skills/release/SKILL.md:104:When `leftover` is in the output, an earlier release's pull request ended without merging and left
    skills/release/SKILL.md:105:its branch, `sdlc-release`, on the remote. Show `leftover.deletes`, what this release will also
    skills/release/SKILL.md:106:delete, or, when that is null, `leftover.why` the branch stays and the `leftover.command` that
    skills/release/SKILL.md:138:release reaches whoever installs from the remote. With `leftover.deletes` set, end it with `…, and
    skills/release/SKILL.md:139:<leftover.deletes>?`, the script's words as they are, and put them in each yes option's `preview`
    skills/release/SKILL.md:168:`--approved <leftover.approves>` only after a yes to a question that named `leftover.deletes`:
    skills/release/pull-request.md:35:- **A commit on `sdlc-release` that release didn't push.** Somebody else's work: the refusal lists

### Call 4

Command:
    sed -n 3560,4000p scripts/closing.py
Exit: 0
Output:
    def _said_waiting(r: _ReleasePr) -> int:
        """Report a release that waits: what moves it on, GitHub by itself or a person, and that it has
        no tag yet."""
        tags = _tags_of(r.entry["plan"])
        if r.report["pr"].get("auto_merge"):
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

### Call 5

Command:
    sed -n 4000,4330p scripts/closing.py
Exit: 0
Output:
        pushes = _push_plan(r.main, r.cfg, "release")["on"]
        if r.plan is None:
            late = f", with {_said_late(r)}" if r.late else ""
            noted = " with notes that list " + ("them" if len(r.late) > 1 else "it") + " too"
            tag = f"tag the merged commit {_tags_of(entry['plan'])}{noted if late else ''}"
            tag += (f", push that tag to {remote} and delete {branch} there" if pushes else
                    f", which stays here for /sdlc:publish to push, and delete {branch} from {remote}"
                    )  # fmt: skip
            return (f"Finish {entry['subject']}, merged as {pr}{late}: fast-forward {base} to "
                    f"{remote}'s, {tag}? (yes / no)")  # fmt: skip
        units, subject = _release_units(r.plan), r.plan.subject
        files = list(dict.fromkeys(f for u in units for f in u["files"]))
        ran = [u[k] for k in ("after_bump", "prepare") for u in units if u[k]]
        asked, how = f"{subject}: ", f"and open a pull request into {base}"
        if r.fresh and entry:
            asked = f"{pr} was closed without merging. {subject} afresh: "
        elif entry.get("number"):
            asked = f"{subject} again, in place of the {entry['subject']} {pr} proposes: "
            how = f"with a lease and update {pr}, into {base}"
        elif not entry and r.remote_branch:

### Call 6

Command:
    sed -n 1535,1680p scripts/run_records.py; sed -n 5475,5520p scripts/sdlc.py; grep -n "leftover\|_save_release\|^def \(test_.*release\|_.*release\)\|RELEASE_RECORD" tests/test_pull_request.py
Exit: 0
Output:
    def release_said(home: Path, trunk: str | None) -> dict | None:
        """What a release in flight waits on, for `status`, from its record and the base branch here:
        `{subject, units, said, url}`, or None with none. What release last saw, never what GitHub says
        now, so every wait names release, which asks."""
        entry = release_proposal(home)
        if entry is None:
            return None
        seen, again = entry.get("seen") or {}, "/sdlc:release"
        tip = _git(home, "rev-parse", "--verify", "-q", f"refs/heads/{trunk}")
        moved = tip != entry.get("base") or release_unfinished(entry)
        said = {
            None: f"its pull request isn't open yet: {again} opens it",
            "proposed": f"waiting on review: {again} once it has merged",
            "stale": f"waiting on review, and {trunk} has moved or its last push didn't finish: "
            f"{again} brings it up to date, or tags it once merged",
            "merged": f"merged: {again} finishes it",
            "closed": f"its pull request was closed: {again} starts it afresh",
        }[state := run_records.release_state(entry, None, moved)]

### Call 7

Command:
    grep -rn "PROPOSED_REF" scripts plugins tests | cut -c1-170; grep -rnE "_restore_release|_make_release|_save_release|_forget_release" scripts tests | cut -c1-150; grep -rlE "leftover|543" tests; sed -n 5455,5482p scripts/sdlc.py
Exit: 0
Output:
        else:
            said = f"waiting on review: {again} once it has merged"
        if now == "unknown":
            said += f" (GitHub couldn't be read: {reading.get('why')})"
        elif now == "unread":
            said += " (not read yet)"
        return {"said": said, "url": url}


    # The release landing through a pull request (534), one at a time, in the git common dir: `number`
    # and `url`, the pull request; `base` and `commit`, the release commit and the base branch's it
    # sits on; `pushed`, the sha last pushed to `RELEASE_BRANCH`; `told`, the plan whose text the pull
    # request shows; `subject` and `plan`, each unit's part with what `prepare` printed; `approved`, the
    # key of the plan a yes covered, and `late`, the changes it named that landed after the proposal;
    # `asked`, the `version` and `unit` it was proposed with; `was`, what the commit still pushed holds
    # while its replacement isn't; `seen`, the tracker's last answer and when. Written by release alone,
    # under `_main_lock()`, and gone with the release; `status` only reads it. When a release made here
    # after a closed pull request leaves `RELEASE_BRANCH` on the remote, `PROPOSED_REF` alone stays, on
    # release's own commit there, so the next proposal replaces it (543).
    RELEASE_RECORD = "sdlc-release.json"

### Call 8

Command:
    grep -n "def _restore_release" -A45 scripts/sdlc.py; sed -n 2095,2150p docs/REFERENCE.md; grep -n "RELEASE_BRANCH\|closed\b.*release\|^def " tests/test_pull_request.py | grep -in "releas\|closed\|leftover\|kill\|stop" | cut -c1-170
Exit: 0
Output:
    release due for what it carries, from what release last saw, never asking GitHub. What release keeps between its runs is `sdlc-release.json` in
    the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, but
    for the ref when a local release leaves a closed one's branch on the remote: it stays until the next
    proposal, which knows the branch's commit by it, in this clone alone. A release already proposed
    finishes this way even after the key goes back to `local`. As the base branch moves without you
    here, publish pushes a tag the remote lacks although landed work follows it, once the remote's base
    branch is where yours is.

    ## Retrospectives
    13:153:def test_a_local_close_that_stopped_past_its_merge_stays_local(
    69:1018:def test_a_rerun_resumes_from_any_stop(
    77:1190:def test_an_unreadable_pull_request_stops_the_run(
    82:1294:def test_a_refresh_that_stopped_before_its_push_is_finished(
    89:1457:def test_a_finish_stopped_at_any_step_runs_the_deploy_once(
    95:1571:def test_a_refresh_stopped_before_its_push_still_finishes_what_merged(
    97:1617:def test_unrecorded_finishes_after_a_refresh_that_stopped(
    100:1708:def test_a_closed_pull_request_names_both_ways_on(
    131:2402:def test_a_fold_resumes_from_any_stop(
    132:2436:def test_fixups_taken_off_after_a_stopped_fold_have_a_way_on(
    152:2843:def _half_closed(root: Path) -> None:

### Call 9

Command:
    sed -n 480,640p tests/test_release_pull_request.py; grep -n "^def \|^@pytest" tests/test_release_pull_request.py | cut -c1-140
Exit: 0
Output:
    1389:@pytest.mark.parametrize("deleted", [True, False])
    1390:def test_the_next_proposal_goes_on_after_a_closed_one(
    1413:def test_the_ref_keeps_the_commit_that_is_on_the_branch(
    1439:def test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal(
    1457:@pytest.mark.parametrize("unit, tags", [
    1460:def test_one_pull_request_carries_every_unit(tmp_path, fake, remote, capsys, unit, tags) -> None:
    1473:def test_no_unit_is_tagged_when_one_can_t_be(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    1495:def _all(root: Path) -> tuple:
    1505:def test_check_writes_nothing_and_words_each_question(tmp_path, fake, remote, capsys) -> None:
    1563:def test_the_plugin_s_own_cases_are_said_here_too(
    1574:def _said(root: Path, capsys, monkeypatch) -> str:
    1583:@pytest.mark.parametrize("units", [False, True])
    1584:def test_status_shows_the_release_in_flight(
    1629:@pytest.mark.parametrize("units", [False, True])
    1630:def test_a_release_in_flight_is_not_said_due_too(
    1657:def test_unreleased_says_a_release_is_in_flight(tmp_path, fake, remote, capsys) -> None:
    1681:def _tagged_here(root: Path, units: bool) -> None:
    1692:@pytest.mark.parametrize("units", [False, True])
    1693:@pytest.mark.parametrize("land", ["pr", "local"])
    1694:def test_publish_pushes_a_tag_the_base_moved_past(

### Call 10

Command:
    sed -n 1,130p tests/test_release_pull_request.py; grep -n "543\|_forget\|PROPOSED\|proposed/" tests/test_release_pull_request.py; sed -n 90,260p tests/test_release_lifecycle.py
Exit: 0
Output:
            m.setattr(closing, "_finish_release", lambda r: closing._emit(r.report, 0))
            m.setattr(closing, "_make_release", lambda r, e, begun: went.append(bool(begun)) or "no")
            rp._release(root, capsys)
        return went[0] if went else None


    PROPOSING = ["version files", "commit", "push branch", "pull request"]
    FINISHING = ["fast-forward", "tag", "push", "delete branch"]
    AGAIN = "Release 0.5.0 again, in"
    # What each function that decides by a release's state says of it in each, as in
    # `test_proposal_lifecycle.py`.
    READERS = {
        "run_records.release_state": (
            lambda root, state, capsys, monkeypatch: _state(root),
            {state: state for state in (None, "proposed", "stale", "merged", "closed")}),
        "sdlc.release_said": (_said, {
            None: None, "proposed": "waiting on review: /sdlc:release once it has merged",
            "stale": "waiting on review, and main has moved or its last push didn't finish: "
            "/sdlc:release brings it up to date, or tags it once merged",
            "merged": "merged: /sdlc:release finishes it",

### Call 11

Command:
    sed -n 1064,1165p tests/test_release_pull_request.py; sed -n 1383,1456p tests/test_release_pull_request.py; grep -n "def _git_err" -A14 scripts/sdlc.py; grep -n "def _held_here" -A10 scripts/closing.py; sed -n 4325,4400p scripts/closing.py
Exit: 0
Output:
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

### Call 12

Command:
    cat > /tmp/ins557.py <<'EOF'
    p="tests/test_release_pull_request.py"
    s=open(p,encoding="utf-8").read()
    mark="def test_a_commit_on_top_of_a_leftover_still_stops_the_next_proposal("
    new='''def _stopped_over_a_leftover(tmp_path, fake, capsys, monkeypatch, stop, before) -> tuple[Path, str]:
        """A proposal killed before or after its `stop`, its record or its ref's move, over the branch a
        closed release left with no record: the repo, and the commit still on the remote's branch."""
        root, left, _ = _closed(tmp_path, capsys, fake)
        assert "branch_left" in _release(root, capsys)[1] and _record(root) is None
        _back_to_pr(root)
        key = _check(root, capsys)["approves"]
        with monkeypatch.context() as m:
            if stop == "record":
                _killed(m, closing, "_save_release", before, lambda r, **more: "commit" in more)
            else:
                _killed(m, sdlc, "_git_err", before,
                        lambda _, *args: args[:2] == ("update-ref", REF))  # fmt: skip
            with pytest.raises(Stopped):
                _release(root, capsys, approved=key)
        return root, left


    @pytest.mark.parametrize("before", [True, False])
    @pytest.mark.parametrize("stop", ["record", "ref"])
    def test_a_proposal_stopped_over_a_leftover_still_replaces_it(
        tmp_path, fake, remote, capsys, monkeypatch, stop, before
    ) -> None:
        """557: killed on either side of its record or its ref's move, the rerun knows the leftover for
        release's own and replaces it, with one commit and one pull request; a commit the record names
        is the one that goes, and the ref ends on it."""
        root, left = _stopped_over_a_leftover(tmp_path, fake, capsys, monkeypatch, stop, before)
        assert _branch(remote) == left and _open(fake) == []
        made = (_record(root) or {}).get("commit")
        assert (made is None) is ((stop, before) == ("record", True))
        code, out = _release(root, capsys)
        assert code == 0 and out["state"] == "proposed" and not out["refusals"], out
        assert ("commit" in out["done"]) is (made is None)
        (one,) = _open(fake)
        entry = _record(root)
        assert entry["number"] == one["number"] and entry["commit"] == (made or entry["commit"])
        assert _branch(remote) == entry["commit"] == _git(root, "rev-parse", REF) != left
        assert pr._line(remote, BRANCH).count("Release 0.5.1") == 1


    def test_a_ref_that_can_t_be_moved_is_moved_by_the_rerun(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """557: git refusing the ref stops the run before its push, and the rerun sends the commit
        already made."""
        root = _repo(tmp_path)
        lock = root / ".git" / f"{REF}.lock"
        lock.parent.mkdir(parents=True)
        lock.touch()
        _refused(root, capsys, "Nothing is lost", ".lock")
        made = _record(root)["commit"]
        assert _branch(remote) is None and _git(root, "status", "--porcelain") == ""
        lock.unlink()
        code, out = _release(root, capsys)
        assert code == 0 and "commit" not in out["done"], out
        assert _branch(remote) == made == _git(root, "rev-parse", REF) and len(_open(fake)) == 1


    @pytest.mark.parametrize("before", [True, False])
    @pytest.mark.parametrize("stop", ["record", "ref"])
    def test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused(
        tmp_path, fake, remote, capsys, monkeypatch, stop, before
    ) -> None:
        """557: whatever the stop left, a commit release never pushed is refused with its command."""
        root, _ = _stopped_over_a_leftover(tmp_path, fake, capsys, monkeypatch, stop, before)
        theirs = pr._push_theirs(pr._teammate(tmp_path, remote), BRANCH, {"a.txt": "x"}, "A fixup")
        _refused(root, capsys, "A fixup", "never overwrites", "git push --force-with-lease")
        assert _branch(remote) == theirs and _open(fake) == []


    '''
    assert s.count(mark)==1
    open(p,"w",encoding="utf-8",newline="\n").write(s.replace(mark,new+mark))
    EOF
    python3 -I /tmp/ins557.py; grep -n "def _others_commits" -A35 scripts/closing.py
    uv run --group dev pytest tests/test_release_pull_request.py -q -k "leftover or ref_that" 2>&1 | tail -40
Exit: 0
Output:
    said = ('A fixup', 'never overwrites', 'git push --force-with-lease')
    flags = {}

        def _refused(root: Path, capsys, *said: str, **flags) -> dict:
            code, out = _release(root, capsys, **flags)
            told = " ".join(out["refusals"])
    >       assert code == 1 and all(s in told for s in said), out
    E       AssertionError: {'version': None, 'next': None, 'tag': None, 'files': [], ...}
    E       assert (1 == 1 and False)
    E        +  where False = all(<generator object _refused.<locals>.<genexpr> at 0x10a8abae0>)

    tests/test_release_pull_request.py:104: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_release_pull_request.py::test_a_proposal_stopped_over_a_leftover_still_replaces_it[record-True]
    FAILED tests/test_release_pull_request.py::test_a_proposal_stopped_over_a_leftover_still_replaces_it[ref-True]
    FAILED tests/test_release_pull_request.py::test_a_proposal_stopped_over_a_leftover_still_replaces_it[ref-False]
    FAILED tests/test_release_pull_request.py::test_a_ref_that_can_t_be_moved_is_moved_by_the_rerun
    FAILED tests/test_release_pull_request.py::test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused[ref-True]
    FAILED tests/test_release_pull_request.py::test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused[ref-False]
    6 failed, 6 passed, 127 deselected in 27.20s

### Call 13

Command:
    cat > /tmp/fix557.py <<'EOF'
    p="scripts/closing.py"
    s=open(p,encoding="utf-8").read()
    def r(a,b):
        global s
        assert s.count(a)==1,a
        s=s.replace(a,b)
    r('''    open one up to date. The record is written before the push and after each step past it, so a
        rerun goes on from any stop, and a commit already made for this base and this plan is the one
        that goes."""
    ''','''    open one up to date. The record is written before the push and after each step past it, so a
        rerun goes on from any stop, and a commit already made for this base and this plan is the one
        that goes. It is written before the ref moves too: until it names the leftover a closed release
        left, the ref alone does (`_release_foreign()`), and a rerun moves a ref a stop left behind
        (557)."""
    ''')
    r('''        return _refuse(r, why)
        commit, branch = r.entry["commit"], sdlc.RELEASE_BRANCH
    ''','''        return _refuse(r, why)
        commit, branch = r.entry["commit"], sdlc.RELEASE_BRANCH
        if err := sdlc._git_err(r.main, "update-ref", sdlc.PROPOSED_REF + branch, commit):
            return _refuse(r, f"the release's commit is made, but its ref couldn't be moved to it: "
                              f"{err}. Nothing is lost: release again")  # fmt: skip
    ''')
    r('''    commit, why = _release_commit(r)
        ref = sdlc.PROPOSED_REF + sdlc.RELEASE_BRANCH
        why = why or sdlc._git_err(r.main, "update-ref", ref, commit)
        sdlc._restore''','''    commit, why = _release_commit(r)
        sdlc._restore''')
    open(p,"w",encoding="utf-8",newline="\n").write(s)
    EOF
    python3 -I /tmp/fix557.py
    uv run --group dev pytest tests/test_release_pull_request.py tests/test_release_lifecycle.py -q -n 1 2>&1 | tail -15
    uv run --group dev ruff check scripts tests/test_release_pull_request.py; uv run --group dev ruff format --check scripts tests/test_release_pull_request.py; git diff scripts
Exit: 0
Output:
    @@ -3881,6 +3883,9 @@ def _propose_release(r: _ReleasePr) -> int:
         if why := _save_release(r, **begun) if made else _make_release(r, edits, begun):
             return _refuse(r, why)
         commit, branch = r.entry["commit"], sdlc.RELEASE_BRANCH
    +    if err := sdlc._git_err(r.main, "update-ref", sdlc.PROPOSED_REF + branch, commit):
    +        return _refuse(r, f"the release's commit is made, but its ref couldn't be moved to it: "
    +                          f"{err}. Nothing is lost: release again")  # fmt: skip
         if r.remote_branch != commit:
             if err := _push_change(r.main, r.remote, branch, commit, r.remote_branch, r.trunk):
                 return _refuse(r, f"pushing {branch} failed: {err}. Nothing is lost: release again "
    @@ -3908,8 +3913,6 @@ def _make_release(r: _ReleasePr, edits: list, begun: dict) -> str | None:
                     "release: commit it, ignore it or move it away, or have the command stage only its "
                     "own files, and release again")  # fmt: skip
         commit, why = _release_commit(r)
    -    ref = sdlc.PROPOSED_REF + sdlc.RELEASE_BRANCH
    -    why = why or sdlc._git_err(r.main, "update-ref", ref, commit)
         sdlc._restore_release(r.plan, built=not why)
         if why:
             return why
    [This command modified 1 file you've previously read: scripts/closing.py. Call Read before editing.]

### Call 14

Command:
    uv run --group dev pytest tests/test_release_pull_request.py -q -k "stopped_over_a_leftover" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 15

Command:
    uv run --group dev pytest tests/test_release_pull_request.py -q -k "stopped_over_a_leftover or ref_that" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 16

Command:
    uv run --group dev pytest tests/test_release_pull_request.py -q -k "pushed_over_a_leftover" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 17

Command:
    git diff --stat; git diff scripts | grep '^[+-]'; uv run --group dev pytest tests/test_release_pull_request.py -q -k "leftover or ref_that or stopped_anywhere" 2>&1 | tail -5
Exit: 0
Output:
     scripts/closing.py                 |  9 +++--
     tests/test_release_pull_request.py | 70 ++++++++++++++++++++++++++++++++++++++
     2 files changed, 76 insertions(+), 3 deletions(-)
    --- a/scripts/closing.py
    +++ b/scripts/closing.py
    -    that goes."""
    +    that goes. It is written before the ref moves too: until it names the leftover a closed release
    +    left, the ref alone does (`_release_foreign()`), and a rerun moves a ref a stop left behind
    +    (557)."""
    +    if err := sdlc._git_err(r.main, "update-ref", sdlc.PROPOSED_REF + branch, commit):
    +        return _refuse(r, f"the release's commit is made, but its ref couldn't be moved to it: "
    +                          f"{err}. Nothing is lost: release again")  # fmt: skip
    -    ref = sdlc.PROPOSED_REF + sdlc.RELEASE_BRANCH
    -    why = why or sdlc._git_err(r.main, "update-ref", ref, commit)
    ................................                                         [100%]
    32 passed, 107 deselected in 72.41s (0:01:12)

### Call 18

Command:
    uv run --group dev pytest tests/test_release_pull_request.py -q -k "stopped_over_a_leftover" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
Exit: 0
Output:
    E       AssertionError: {'version': '0.5.0', 'next': '0.5.1', 'tag': 'v0.5.1', 'files': ['pkg.json'], ...}
    E       assert (1 == 0)
    E       AssertionError: assert (None is None) is (('ref', True) == ('record', True)
    E
    E         At index 0 diff: 'ref' != 'record'
    E         Use -v to get more diff)
    E       AssertionError: assert (None is None) is (('ref', False) == ('record', True)
    E
    E         At index 0 diff: 'ref' != 'record'
    E         Use -v to get more diff)
    FAILED tests/test_release_pull_request.py::test_a_proposal_stopped_over_a_leftover_still_replaces_it[record-True]
    FAILED tests/test_release_pull_request.py::test_a_proposal_stopped_over_a_leftover_still_replaces_it[ref-True]
    FAILED tests/test_release_pull_request.py::test_a_proposal_stopped_over_a_leftover_still_replaces_it[ref-False]
    3 failed, 1 passed, 135 deselected in 32.26s

### Call 19

Command:
    uv run --group dev pytest tests/test_release_pull_request.py -q -k "stopped_over_a_leftover or ref_that" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
Exit: 0
Output:
    E       AssertionError: assert '9295b1b4c4c2...8fba12ffb0540' == '5dc38a25af5d...25867ac34aca1'
    E
    E         - 5dc38a25af5dc6a2eb236214f3425867ac34aca1
    E         + 9295b1b4c4c22a13c86a531602e8fba12ffb0540
    E       AssertionError: assert 'd834707004c3...15e5e342ab84c' == 'e303d9c60df9...dfbc8034a44d3'
    E
    E         - e303d9c60df991294bb7f9499b0dfbc8034a44d3
    E         + d834707004c39144e94b5fda43415e5e342ab84c
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-5481/test_a_ref_that_can_t_be_moved0/repo', 'rev-parse', 'refs/sdlc/proposed/sdlc-rel
    FAILED tests/test_release_pull_request.py::test_a_proposal_stopped_over_a_leftover_still_replaces_it[record-False]
    FAILED tests/test_release_pull_request.py::test_a_proposal_stopped_over_a_leftover_still_replaces_it[ref-True]
    FAILED tests/test_release_pull_request.py::test_a_ref_that_can_t_be_moved_is_moved_by_the_rerun
    3 failed, 2 passed, 134 deselected in 12.15s

### Call 20

Command:
    uv run --group dev pytest tests/test_release_pull_request.py -q -k "pushed_over_a_leftover" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-260
Exit: 0
Output:
    E       AssertionError: {'version': '0.5.0', 'next': '0.5.1', 'tag': 'v0.5.1', 'files': ['pkg.json'], ...}
    E       assert (0 == 1)
    E       AssertionError: {'version': '0.5.0', 'next': '0.5.1', 'tag': 'v0.5.1', 'files': ['pkg.json'], ...}
    E       assert (0 == 1)
    E       AssertionError: {'version': '0.5.0', 'next': '0.5.1', 'tag': 'v0.5.1', 'files': ['pkg.json'], ...}
    E       assert (0 == 1)
    E       AssertionError: {'version': '0.5.0', 'next': '0.5.1', 'tag': 'v0.5.1', 'files': ['pkg.json'], ...}
    E       assert (0 == 1)
    FAILED tests/test_release_pull_request.py::test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused[record-True]
    FAILED tests/test_release_pull_request.py::test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused[record-False]
    FAILED tests/test_release_pull_request.py::test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused[ref-True]
    FAILED tests/test_release_pull_request.py::test_a_commit_pushed_over_a_leftover_after_a_stop_is_refused[ref-False]
    4 failed, 135 deselected in 11.46s

### Call 21

Command:
    uv run --group dev pytest tests/test_release_pull_request.py tests/test_release_lifecycle.py tests/test_modules.py tests/test_nothing_local.py -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 19%]
    ........................................................................ [ 39%]
    ........................................................................ [ 59%]
    ........................................................................ [ 79%]
    ........................................................................ [ 99%]
    .                                                                        [100%]
    361 passed in 307.84s (0:05:07)

### Call 22

Command:
    uv run --group dev ruff check scripts/closing.py tests/test_release_pull_request.py && uv run --group dev ruff format --check scripts/closing.py tests/test_release_pull_request.py
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 23

Command:
    git diff scripts/closing.py; git status --short; git log --oneline -1; git grep -n "proposed/sdlc-release" -- docs README.md AGENTS.md skills
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 303s, so the command didn't run

### Call 24

Command:
    uv run --group dev ruff check scripts/closing.py tests/test_release_pull_request.py && uv run --group dev ruff format --check scripts/closing.py tests/test_release_pull_request.py
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 25

Command:
    git diff scripts/closing.py; git status --short; git log --oneline -1; git grep -n "proposed/sdlc-release" -- docs README.md AGENTS.md skills
Exit: 75
Output:
    557-release-leftover-kept-through-a-kill: the machine's slots stayed short for 303s, so the command didn't run

### Call 26

Command:
    uv run --group dev ruff check scripts/closing.py tests/test_release_pull_request.py && uv run --group dev ruff format --check scripts/closing.py tests/test_release_pull_request.py && git diff scripts/closing.py && git status --short && git log --oneline -1 && git grep -n "proposed/sdlc-release" -- docs README.md AGENTS.md skills
Exit: 0
Output:
    +    if err := sdlc._git_err(r.main, "update-ref", sdlc.PROPOSED_REF + branch, commit):
    +        return _refuse(r, f"the release's commit is made, but its ref couldn't be moved to it: "
    +                          f"{err}. Nothing is lost: release again")  # fmt: skip
         if r.remote_branch != commit:
             if err := _push_change(r.main, r.remote, branch, commit, r.remote_branch, r.trunk):
                 return _refuse(r, f"pushing {branch} failed: {err}. Nothing is lost: release again "
    @@ -3908,8 +3913,6 @@ def _make_release(r: _ReleasePr, edits: list, begun: dict) -> str | None:
                     "release: commit it, ignore it or move it away, or have the command stage only its "
                     "own files, and release again")  # fmt: skip
         commit, why = _release_commit(r)
    -    ref = sdlc.PROPOSED_REF + sdlc.RELEASE_BRANCH
    -    why = why or sdlc._git_err(r.main, "update-ref", ref, commit)
         sdlc._restore_release(r.plan, built=not why)
         if why:
             return why
     M scripts/closing.py
     M tests/test_release_pull_request.py
    ?? .sdlc/work/557-release-leftover-kept-through-a-kill/
    2b2d95cb Retire 2026-12-23-2
    docs/REFERENCE.md:2143:the git common dir and the ref `refs/sdlc/proposed/sdlc-release`, both gone with the release, but

## Run 2

Session: 3be6b1ab-6c00-446c-a410-11ddc82094b3
Task: fix

### Call 1

Command:
    cat .sdlc/work/557-release-leftover-kept-through-a-kill/build/round-1.gate.md | cut -c1-600 | tail -150
Exit: 0
Output:
            @pytest.mark.portable
            def test_no_test_takes_a_fixture_it_never_uses() -> None:
                found = [
                    f"{path.name}: {each}"
                    for path in sorted(TESTS.glob("test_*.py"))
                    for each in unused_fixtures(path.read_text(encoding="utf-8"))
                ]
        >       assert found == [], "drop the argument:\n" + "\n".join(found)
        E       AssertionError: drop the argument:
        E         test_release_pull_request.py: test_a_ref_that_can_t_be_moved_is_moved_by_the_rerun: monkeypatch
        E       assert ['test_releas... monkeypatch'] == []
        E
        E         Left contains one more item: 'test_release_pull_request.py: test_a_ref_that_can_t_be_moved_is_moved_by_the_rerun: monkeypatch'
        E         Use -v to get more diff

        tests/test_suite_shape.py:57: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses
        1 failed, 8176 passed, 108 skipped in 497.99s (0:08:17)

### Call 2

Command:
    python3 -I - <<'EOF'
    p="tests/test_release_pull_request.py"
    s=open(p,encoding="utf-8").read()
    a="""def test_a_ref_that_can_t_be_moved_is_moved_by_the_rerun(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
    """
    assert s.count(a)==1
    open(p,"w",encoding="utf-8",newline="\n").write(s.replace(a,"def test_a_ref_that_can_t_be_moved_is_moved_by_the_rerun(tmp_path, fake, remote, capsys) -> None:\n"))
    EOF
    uv run --group dev ruff check tests/test_release_pull_request.py && uv run --group dev ruff format --check tests/test_release_pull_request.py && uv run --group dev pytest tests/test_suite_shape.py tests/test_release_pull_request.py -q -k "suite_shape or leftover or ref_that"
Exit: 0
Output:
    All checks passed!
    1 file already formatted
    ..................                                                       [100%]
    18 passed, 127 deselected in 56.73s

