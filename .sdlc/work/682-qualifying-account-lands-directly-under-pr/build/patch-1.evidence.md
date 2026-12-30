# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: dc04ab73-a3c8-4da2-9c9b-79092fadc0f2
Task: patch

### Call 1

Command:
    grep -n "def _commands_key\|def _direct_key\|def _land_direct\|def _direct_unasked\|def _direct_preview\|_direct_key(" scripts/closing.py
Exit: 0
Output:
    2481:def _commands_key(commands: dict, fold: dict | None = None) -> str:
    3782:def _direct_key(commands: dict) -> str:
    3788:def _direct_preview(c: _Close, ran: dict) -> str:
    3801:def _direct_unasked(c: _Close) -> str | None:
    3818:def _land_direct(c: _Close) -> int:
    3825:    if c.asked != _direct_key(ran):
    4138:        report["direct"].update(approves=_direct_key(ran), preview=_direct_preview(c, ran))

### Call 2

Command:
    sed -n 2475,2500p scripts/closing.py; echo ----; sed -n 3740,3880p scripts/closing.py; echo ----; sed -n 4110,4145p scripts/closing.py
Exit: 0
Output:
            f"Folded into the change: {f['author']}: {f['subject']} "
            f"({', '.join(map(_one_line, f['paths']))})"
            for f in (c.fold or {}).get("commits", [])
        ]
        if moves := [*folds, *_base_moves(c)]:
            lines = [*moves, *([""] if lines else []), *lines]
        report["asks"] = not _covered(c, again)
        if report["asks"]:
            report["question"] = _question(c, step)
            report["approves"] = _commands_key(ran, c.fold)
            report["preview"] = sdlc._preview_cut("\n".join(lines), None)
        if report["asks"] and step == "propose" and (c.direct or {}).get("offered"):
            report["direct"].update(approves=_direct_key(ran), preview=_direct_preview(c, ran))
        return _emit(report, 0)


    def _base_moves(c: _Close) -> list[str]:
        """What this run and the one that finishes the change do to the main checkout, for the preview:
        that the base branch moves, when it does now, and each file its moves delete from the disk,
        the change's own and a fixup's among them, since the run that lands those asks nothing.

### Call 3

Command:
    sed -n 1,80p tests/test_direct_landing.py; grep -n "^def test_" tests/test_direct_landing.py
Exit: 0
Output:
    53:def test_the_key_is_read_from_the_base_branch_alone(
    81:def test_check_reports_direct_only_when_the_key_is_set(
    101:def test_direct_is_offered_by_rank_and_never_on_an_unknown_role(
    120:def test_an_account_below_the_floor_sees_today_s_question(
    138:def test_a_qualifying_account_gets_the_third_answer_and_its_own_key(
    178:def test_the_run_reads_the_role_again(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    205:def test_way_direct_refuses_what_no_yes_named(
    233:def test_a_change_behind_the_remote_is_refused_and_never_rebased(
    252:def test_a_local_base_ahead_is_refused(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    272:def test_a_direct_landing_pushes_first_then_finishes(
    311:def test_a_refused_push_changes_nothing_here_or_there(
    354:def test_a_push_reported_failed_that_landed_still_finishes(
    385:def test_an_unreadable_remote_after_a_failed_push_keeps_the_record(
    400:def test_a_direct_record_the_remote_lacks_is_forgotten(
    422:def test_a_stop_between_the_push_and_the_finish_resumes_as_direct(
    443:def test_the_finish_moves_nothing_it_can_t_take_back(
    473:def test_way_direct_survives_both_handoffs(tmp_path, fake, remote, monkeypatch) -> None:
    493:def test_status_says_a_direct_landing_waits_on_close() -> None:
    500:def test_a_change_landing_directly_can_t_be_dropped(tmp_path, fake) -> None:
    510:def test_a_direct_landing_is_landed_to_release_and_retro(

### Call 4

Command:
    sed -n 200,275p tests/test_direct_landing.py
Exit: 0
Output:
        pr._shipped(root)
        _, shown = _check(root, capsys, monkeypatch)
        (root / "mine.txt").write_text("mine\n", encoding="utf-8")
        pr._git(root, "add", "-A")
        pr._git(root, "commit", "-q", "-m", "Mine alone")
        there = pr._refs(remote)
        code, out = pr._close(
            root, "001", capsys, monkeypatch, way="direct", approved=shown["direct"]["approves"]
        )
        assert code == 1 and [r for r in out["refusals"] if "origin lacks" in r], out
        assert pr._refs(remote) == there and not pr._record(root)


    # ---------------------------------------------------------------- the landing


    def test_a_direct_landing_pushes_first_then_finishes(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """R11: the `Close` commit, built on the change's commit with the closing lines and

### Call 5

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k added_after_the_check 2>&1 | grep -E "^E   |passed|failed" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...ub.com/o/r/issues/1', 'closed_because': 'its Close commit was pushed to the base branch already
    E       assert (0 == 1)
    1 failed, 30 deselected in 2.22s

### Call 6

Command:
    grep -rn "_direct_key" scripts plugins tests | grep -v "def _direct_key"; uv run --group dev pytest -q tests/test_direct_landing.py -k added_after_the_check 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    scripts/closing.py:3827:    if c.asked != _direct_key(ran, commit):
    scripts/closing.py:4144:            approves=_direct_key(ran, commit), preview=_direct_preview(c, ran)
    1 passed, 30 deselected in 1.04s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "added_while" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Stages: 0 0 0
Output:
    1 passed, 31 deselected in 1.35s

### Call 8

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "added_after_the_check" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>...ub.com/o/r/issues/1', 'closed_because': 'its Close commit was pushed to the base branch already
    E       assert (0 == 1)
    1 failed, 31 deselected in 1.42s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_direct_landing.py -k "added_while" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '001-thing', 'main_checkout': '<tmp>/pytest-of-<user>..._the_0/repo/.claude/worktrees/001-thing reset --keep bc4079db27e00af1ede10345cec4a88d95e165ee`,
    E       assert (1 == 1 and [])
    1 failed, 31 deselected in 1.41s

### Call 10

Command:
    uv run --group dev pytest -q -n 1 tests/test_direct_landing.py tests/test_proposal_lifecycle.py tests/test_deploy_lifecycle.py tests/test_skills.py tests/test_modules.py tests/test_suite_shape.py 2>&1 | tail -1; uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1
Exit: 0
Stages: 1 0
Output:
    1022 passed in 94.98s (0:01:34)
    All checks passed!
    1 file would be reformatted, 548 files already formatted

### Call 11

Command:
    uv run --group dev ruff format --check . 2>&1 | head -3
Exit: 0
Stages: 1 0
Output:
    unformatted: File would be reformatted
        --> scripts/closing.py:4143:33
         |

### Call 12

Command:
    uv run --group dev ruff format --diff scripts/closing.py 2>&1 | head -20
Exit: 0
Stages: 1 0
Output:
    --- scripts/closing.py
    +++ scripts/closing.py
    @@ -4140,9 +4140,7 @@
             report["preview"] = sdlc._preview_cut("\n".join(lines), None)
         if report["asks"] and step == "propose" and (c.direct or {}).get("offered"):
             commit = sdlc._git(c.main, "rev-parse", f"refs/heads/{c.branch}") or ""
    -        report["direct"].update(
    -            approves=_direct_key(ran, commit), preview=_direct_preview(c, ran)
    -        )
    +        report["direct"].update(approves=_direct_key(ran, commit), preview=_direct_preview(c, ran))
         return _emit(report, 0)



    1 file would be reformatted

### Call 13

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -1; grep -n "approves\|key" skills/close/pull-request.md | grep -i direct | head; grep -n "names another deploy or cleanup\|direct.approves\|commit the question" docs/REFERENCE.md | head
Exit: 0
Stages: 1 0
Output:
    All checks passed!
    549 files already formatted
    26:Offered, it holds that answer's own `approves` and `preview`. A `state` of `direct` is a direct
    97:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py close <NNN> --way direct --approved <direct.approves>

### Call 14

Command:
    awk '/\*\*Landing directly: `\[git\] direct`/{f=1} f{print; n++} n>22{exit}' docs/REFERENCE.md
Exit: 0
Output:
    at or above that role, close's question keeps `yes`, which proposes the change as for everyone, and
    adds `yes, land it directly`, previewed with what the push sends; every other account sees the
    question word for word as before. The key is read from the base branch as `land` is (the remote's
    tip once this repo holds it), never from the change's own config or an edit in the main checkout,
    and the factory's landing names a change that sets it. The role is read through the tracker (`gh
    repo view --json viewerPermission`, within ten seconds) by the run that asks and again by the run
    that lands, never from a cache; one that can't be read offers nothing. The key decides only who is
    offered the answer, and is no boundary: GitHub's reply to the push is the authority, so a ruleset
    that refuses the push is a refusal like any other, and a ruleset stays optional.

    The direct answer puts the change on the remote's base branch before anything here moves. It
    refuses a local base branch ahead of the remote's and a change behind it, which it never rebases,
    since ship's gate and review ran on the base it has; then it makes the `Close` commit on the
    change's own, with a `Closes #N` line for its issue and each on its `closes:` line and
    `Sdlc-LandedVia: way=direct` last, records it, and pushes it, unforced, to the base branch, whatever
    `[git] push` says. Only once the remote holds it does close fast-forward the base branch here,
    archive the change, run its deploy and cleanup, and remove the worktree and the branch. A refused
    push, because the remote moved or a rule refused it, changes nothing here or there: close says why
    in git's words, which carry GitHub's, and names the two ways on, closing again or answering `yes` to
    propose it. A run that stops past the push, or a push git called failed that landed, is finished by

### Call 15

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py tests/test_docs*.py 2>&1 | tail -1; SDLC_BASE=$(git merge-base HEAD main) uv run --quiet --script scripts/sdlc.py accept 682 2>&1 | tail -3
Exit: 0
Output:
    (eval):1: no matches found: tests/test_docs*.py
      "problems": [],
      "warnings": []
    }

### Call 16

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    23 passed in 3.07s

### Call 17

Command:
    sed -n 485,492p docs/REFERENCE.md
Exit: 0
Output:
    The direct answer puts the change on the remote's base branch before anything here moves. It names
    the change's commit as the question saw it, so a commit added to the branch after the question is
    refused, and asked about again, never pushed unreviewed. It refuses a local base branch ahead of
    the remote's and a change behind it, which it never rebases, since ship's gate and review ran on
    the base it has; then it makes the `Close` commit on the change's own, with a `Closes #N` line for its issue and each on its `closes:` line and
    `Sdlc-LandedVia: way=direct` last, records it, and pushes it, unforced, to the base branch, whatever
    `[git] push` says. Only once the remote holds it does close fast-forward the base branch here,
    archive the change, run its deploy and cleanup, and remove the worktree and the branch. A refused

### Call 18

Command:
    python3 - <<'EOF'
    import textwrap, pathlib
    p = pathlib.Path("docs/REFERENCE.md")
    lines = p.read_text(encoding="utf-8").split("\n")
    s = next(i for i,l in enumerate(lines) if l.startswith("The direct answer puts the change"))
    e = next(i for i in range(s, len(lines)) if not lines[i].strip())
    body = " ".join(" ".join(lines[s:e]).split())
    lines[s:e] = textwrap.fill(body, width=100, break_long_words=False, break_on_hyphens=False).split("\n")
    p.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    EOF
    python3 -c "
    for n,l in enumerate(open('docs/REFERENCE.md',encoding='utf-8').read().splitlines(),1):
        if 480<n<505 and len(l)>100: print(n,len(l))"; uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    23 passed in 3.07s

### Call 19

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 682 2>&1 | grep -vE '^remote-gate-time' | tail -6
Exit: 0
Stages: 0 0 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    682-qualifying-account-lands-directly-under-pr: the remote gate warns: the gate mirror's Actions budget runs out in about 1.9 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $1 would carry it there

