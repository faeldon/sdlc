# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5f8d5ed1-b709-4ecc-ac0f-989f9f757956
Task: patch-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote; ls .sdlc/work/535-checkout-from-remote .sdlc/work/535-checkout-from-remote/build .sdlc/work/535-checkout-from-remote/reviews/* ; git status --short; git diff 3a66e506993a10eaa593620db1c78eaa12b5ea92
Exit: 0
Output:
    +@pytest.mark.parametrize("linked", [True, False])
    +def test_a_teammate_s_commit_is_folded_from_here_too(
    +    tmp_path, fake, remote, capsys, monkeypatch, linked
    +) -> None:
    +    """R13, with 533: the first close here asks to fold a commit pushed since the checkout, never
    +    names a push that would take it off, and folds it on a yes."""
    +    second = _pushed_to_since(tmp_path, remote, capsys, monkeypatch, linked)
    +    code, out = pr._close(second, "001", capsys, monkeypatch, check_only=True)
    +    assert code == 0 and out["asks"] is True and "Fix a typo" in out["question"], out
    +    assert [f["subject"] for f in out["fold"]["commits"]] == ["Fix a typo"]
    +    assert "--force-with-lease" not in json.dumps(out)
    +    code, out = pr._yes(second, "001", capsys, monkeypatch)
    +    assert code == 0 and out["state"] == "proposed", out
    +    assert pr._line(remote, NAME) == [f"Close {NAME}", f"ship {NAME}", "init"]
    +    assert _git(remote, "show", f"{NAME}^:fix.txt") == "x" and len(fake()["prs"]) == 1
    +
    +
     def test_a_dropped_change_s_close_that_can_t_read_it_refuses(
         tmp_path, fake, remote, capsys, monkeypatch
     ) -> None:

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote/.sdlc/work/535-checkout-from-remote; cat build/patch-1.ask.md build/patch-1.md build/patch-1.gate.md checks.md decisions.md; cat decision.md
Exit: 0
Output:
    - ESCALATED: look: `scripts/closing.py: _read_proposal()` and `_close_dropped()` — a landed change can be recorded as dropped. Accept it as built, file it, or send it back for a fix with a test.
      - RISK: medium: a checkout's entry has a `url` and no `number`, so `_read_proposal()` discards a merged answer whose head differs from `pushed`. `said` is then None, the withdraw finds no open pull request and skips the re-read, and close

    The code reading behind that look:
    - **Order needed:** the drop happens on the second machine while the pull request is open. The first machine then refreshes it, it merges, and the second machine runs close.
    - **Why the builder's fix misses it:** the fix for a merged change was made in `_undroppable()`, which covers only a drop made after the merge.
    - **What limits the damage:** the merged commits stay on the remote base branch.
    - **Spec limit it breaks:** the spec says that once one machine refreshes the change, the other's close refuses. On this path it doesn't.

    **What the person should see at the landing**
    - SHOWN: for a branch pushed by hand under `land = "pr"`, `checkout` now prints a `git push --force-with-lease` command that deletes the remote branch, for the person to run — the spec asked only for a warning. The command is never run for
    - SHOWN: `_write_state()` now removes the temp path and creates it new — this shared function also serves `new` and other callers, and the change closes a symlink overwrite found in round 1.
    - PERSON: on a real repo with `land = "pr"`, propose a change, clone elsewhere, run `sdlc.py checkout NNN` and then `/sdlc:close NNN`; it should name the same pull request and ask its question. You run this (spec, *Verification*).

    **For the person at ship**
    - Look first at `_read_proposal()` and `_close_dropped()` in `scripts/closing.py`, then `adopt_proposal()` and `proposed_entry()`.
    - `PROPOSALS` is now written by `checkout` as well as close. You approved this in the spec's *Contracts touched*.
    - The new `checkout` command and its `worktree_setup` run from the base branch's config are also as the spec describes them.
    - `tests/test_modules.py` gains three names, as you decided in D1.
    - IMPACT: minor — someone can now check a change out on another machine with `sdlc.py checkout`, and `status` lists the changes only the remote has.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote; grep -n "R13\|R5\b\|teammate" -A2 .sdlc/work/535-checkout-from-remote/spec.md | head -60; sed -n 2150,2340p scripts/closing.py; grep -n '"url"\|_sort_fixups\|def _unmerged\|def _propose\b\|def _propose(' scripts/closing.py | head -40
Exit: 0
Output:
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
    2240:    opened = entry.get("number") is not None or entry.get("url")
    2242:        shown = f"#{ref}" if entry.get("number") else entry["url"]
    2248:        link = entry.get("url")
    2249:        ours = answer["url"] == link if link else answer["state"] == "open"
    2252:        c.entry = {**entry, "number": answer["number"], "url": answer["url"]}
    2777:def _propose(c: _Close) -> int:
    2849:    seen = {"state": "open", "head": entry["close"], "sha": None, "url": said["url"],
    2852:    err = _save(c, number=said["number"], url=said["url"], told=entry["commit"], seen=_seen(seen))
    2857:        k: said[k] for k in ("number", "url", "auto_merge", "why")}})  # fmt: skip
    2954:def _unmerged(c: _Close) -> list[str]:

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote; grep -n -i -A12 "^## Verification" .sdlc/work/535-checkout-from-remote/spec.md; grep -n "^def _elsewhere\|^def _checkout\|^def fake\|^def remote\|^def _kept" -A22 tests/test_checkout.py | head -90; git log --oneline -1 main; git merge-base HEAD main
Exit: 0
Output:
    418-
    419-
    420-def _picked_up(tmp_path: Path, capsys, monkeypatch, **more) -> tuple[Path, Path]:
    421-    """The two machines, once the second has checked the proposed change out."""
    422-    root, second = _elsewhere(tmp_path, capsys, monkeypatch, **more)
    423-    code, _, err = _checkout(second, "001", capsys)
    424-    assert code == 0, err
    425-    return root, second
    426-
    427-
    428-def test_the_record_is_the_first_machine_s(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    429-    """R8, R9, R10: the entry holds what the first machine's does of the proposal, with the pull
    430-    request's link and the text it shows, and never its number or what a yes there approved."""
    431-    root, second = _picked_up(tmp_path, capsys, monkeypatch)
    432-    theirs, ours = pr._record(root)[NAME], pr._record(second)[NAME]
    433-    assert {k: ours[k] for k in KEYS} == {k: theirs[k] for k in KEYS}
    434-    assert ours["url"] == theirs["url"] and ours.get("told") == ours["commit"]
    435-    assert "approved" in theirs and not {"number", "approved"} & set(ours)
    21eb7825 Close 537-review-a-teammates-pull-request
    dc99970b6febddc28219b13f88a2009eebf42d79

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && uv run --group dev pytest -q -rs -n "${SDLC_CPUS:-1}" tests/test_checkout.py -k "teammate"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..ss                                                                     [100%]
    =========================== short test summary info ============================
    SKIPPED [2] tests/test_checkout.py:558: needs 533, which folds them
    2 passed, 2 skipped in 10.56s

### Call 6

Command:
    S=$(mktemp -d) && echo "$S" && mkdir "$S/stack" "$S/base" "$S/tmp" && git archive main | tar -x -C "$S/stack" && B=$(git merge-base HEAD main) && git archive "$B" | tar -x -C "$S/base" && { git diff --name-only "$B" -- . ':!.sdlc'; git ls-files --others --exclude-standard -- . ':!.sdlc'; } | while read -r f; do if [ -f "$S/base/$f" ] && [ -f "$S/stack/$f" ]; then git merge-file -q "$S/stack/$f" "$S/base/$f" "$f" || echo "CONFLICT $f"; else mkdir -p "$S/stack/$(dirname "$f")" && cp "$f" "$S/stack/$f" && echo "copied $f"; fi; done
Exit: 0
Output:
    <tmp>/tmp.HyJU7WqH6I
    CONFLICT AGENTS.md
    CONFLICT scripts/closing.py
    copied tests/test_checkout.py

### Call 7

Command:
    S=<tmp>/tmp.HyJU7WqH6I; awk '/^<<<<<<< /{p=1} p{print FILENAME":"FNR": "$0} /^>>>>>>> /{p=0}' $S/stack/scripts/closing.py
Exit: 0
Output:
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:39: on the local branch, whose folder every reader still needs; `sdlc.PROPOSALS` holds how far close
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:40: got, so any stop is safe to rerun, and close never merges, approves or rebases on GitHub. Close
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:41: holds `_main_lock()` from its merge to its `Close` commit, reentrant within a thread and inherited
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:42: by a handed-off close through `LOCK_HELD_ENV` until that child's `Close` commit, when, asked by
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:43: `LOCK_RELEASE_ENV`, it says so and the parent lets its own lock go; `fcntl` and `msvcrt` are
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:44: imported only inside the functions that need them.
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:45: =======
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:46: `cmd_publish`, and by `cmd_close` and `cmd_release` through `_push_plan()`. `_push_change()` is
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:47: the one forced push, called only by `_propose()`: a change's own branch, never the base's, with a
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:48: lease naming the exact commit expected there. While a change waits on its pull request, its `Close`
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:49: commit is on its remote branch and under `sdlc.PROPOSED_REF` alone, never on the local branch, whose
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:50: folder every reader still needs; `sdlc.PROPOSALS` holds how far close got, so any stop is safe to
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:51: rerun, and close never merges, approves or rebases on GitHub. `sdlc.py checkout` (535) writes that
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:52: record too, on another machine: `proposed_entry()` reads it back from the `Close` commit close made,
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:53: and `adopt_proposal()` keeps it. Close holds `_main_lock()` from its
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:54: merge to its `Close` commit, reentrant within a thread and inherited by a handed-off close through
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:55: `LOCK_HELD_ENV` until that child's `Close` commit, when, asked by `LOCK_RELEASE_ENV`, it says so
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:56: and the parent lets its own lock go; `fcntl` and `msvcrt` are imported only inside the functions
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:57: that need them.
    <tmp>/tmp.HyJU7WqH6I/stack/scripts/closing.py:58: >>>>>>> scripts/closing.py

### Call 8

Command:
    S=<tmp>/tmp.HyJU7WqH6I; python3 -I - "$S/stack/scripts/closing.py" <<'EOF'
    import sys, re
    p = sys.argv[1]
    t = open(p).read()
    # docstring conflict only: keep main's side
    t = re.sub(r"^<<<<<<< [^\n]*\n(.*?)^=======\n.*?^>>>>>>> [^\n]*\n", r"\1", t, flags=re.S | re.M)
    open(p, "w").write(t)
    EOF
    cd $S/stack && git init -q . 2>/dev/null; uv run --group dev pytest -q -rs -n "${SDLC_CPUS:-1}" tests/test_checkout.py
Exit: 0
Output:
    Using CPython 3.14.11
    Creating virtual environment at: .venv
    Installed 12 packages in 41ms
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 93%]
    .....                                                                    [100%]
    77 passed in 109.13s (0:01:49)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/535-checkout-from-remote

### Call 9

Command:
    S=<tmp>/tmp.HyJU7WqH6I; cat > $S/stack/tests/test_zz_probe.py <<'EOF'
    from test_checkout import *  # noqa: F403
    from test_checkout import _checkout, _elsewhere, pr, NAME


    def test_probe_checkout_after_push(tmp_path, fake, remote, capsys, monkeypatch) -> None:
        """The docs' new bullet: checkout of a branch a teammate pushed on top of."""
        _, second = _elsewhere(tmp_path, capsys, monkeypatch)
        pr._push_theirs(pr._teammate(tmp_path, remote), NAME, {"fix.txt": "x\n"}, "Fix a typo")
        code, out, err = _checkout(second, "001", capsys)
        print("PROBE", code, out, err)
    EOF
    cd $S/stack && uv run --group dev pytest -q -s tests/test_zz_probe.py -k probe 2>&1 | grep -v "^ " | tail -15
    cd <path-to-clone>/.claude/worktrees/535-checkout-from-remote && git diff --name-status dc99970b6febddc28219b13f88a2009eebf42d79 -- tests && git diff --numstat dc99970b6febddc28219b13f88a2009eebf42d79 -- tests
Exit: 0
Output:
    .............................................................................PROBE 1  ⚠  001-thing on origin holds no .sdlc/work/001-thing/intent.md, so it isn't that change's branch

    .
    78 passed in 101.61s (0:01:41)
    A	tests/test_checkout.py
    M	tests/test_modules.py
    M	tests/test_proposal_lifecycle.py
    899	0	tests/test_checkout.py
    4	0	tests/test_modules.py
    3	0	tests/test_proposal_lifecycle.py

### Call 10

Command:
    cat .sdlc/work/535-checkout-from-remote/build/land-accept.md
Exit: 0
Output:
    ## Attempt 2

    Verdict: PASS
    Build: d83c80b93062f7af

    - The docs name checkout: exit 0, passed
        (no output)
    - No existing test was edited: exit 0, passed
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: 94ae7d6532f41b92
    By: train

    - The docs name checkout: exit 0, passed
        (no output)
    - No existing test was edited: exit 0, passed
        (no output)

### Call 11

Command:
    cd <tmp>/tmp.HyJU7WqH6I/stack && uv run --group dev pytest -q -rs -n 2 tests/test_checkout.py -k teammate
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 8.29s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/535-checkout-from-remote

### Call 12

Command:
    cd <tmp>/tmp.HyJU7WqH6I/stack && uv run --group dev pytest -q -s tests/test_zz_probe.py::test_probe_checkout_after_push
Exit: 0
Output:
    PROBE 1  ⚠  001-thing on origin holds no .sdlc/work/001-thing/intent.md, so it isn't that change's branch

    .
    1 passed in 1.98s
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/535-checkout-from-remote

