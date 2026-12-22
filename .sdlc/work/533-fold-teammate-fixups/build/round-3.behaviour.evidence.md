# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 58efda2b-e7a6-4733-990c-657af6765584
Task: review

### Call 1

Command:
    ls .sdlc/work/533-fold-teammate-fixups .sdlc/work/533-fold-teammate-fixups/reviews .sdlc/work/533-fold-teammate-fixups/reviews/round-* .sdlc/work/533-fold-teammate-fixups/build; git log --oneline -8; git status --short; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    dc99970b Close 527-land-through-a-pull-request
    65d9b065 Close can land a change through a pull request
    cdb5faf7 File 2026-12-22-27
    b460631d Close 529-check-timeout-says-so
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out
    8bcd66d9 Close 524-status-gives-the-orientation
    60d41bfd /sdlc:status gives the orientation report, with more when the factory is enabled
    2e006de7 File 2026-12-22-18
     M AGENTS.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/close/pull-request.md
     M tests/test_modules.py
     M tests/test_proposal_lifecycle.py
     M tests/test_pull_request.py
    ?? .sdlc/work/533-fold-teammate-fixups/
    cpus=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/533-fold-teammate-fixups/.sdlc/work/533-fold-teammate-fixups && cat intent.md spec.md checks.md
Exit: 0
Output:
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs say a teammate's commits are folded in

    R17: prose, so only an edit that takes it out again could fail it. Whole words, since "folder" is in
    both files, and only `docs/REFERENCE.md`'s section on it, since the board's section folds cards.

    ```sh
    set -e
    landing() { awk '/^### /{on = /^### Landing through a pull request/} on' docs/REFERENCE.md; }
    flat() { tr -s '[:space:]' ' '; }
    if flat < docs/REFERENCE.md | grep -qF "aren't taken up"; then exit 1; fi
    landing | flat | grep -qiwE "fold|folds|folded"
    landing | flat | grep -qF "Co-authored-by"
    flat < skills/close/pull-request.md | grep -qiwE "fold|folds|folded"
    flat < skills/close/pull-request.md | grep -qF "Co-authored-by"
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/533-fold-teammate-fixups/.sdlc/work/533-fold-teammate-fixups && cat build/round-3.gate.md build/round-3.md build/round-3.files reviews/round-2/behaviour.md reviews/round-2/verified.md; ls runs; cat decisions.md 2>/dev/null
Exit: 1
Output:
    - **The data loss:** I didn't reproduce it, since that needs a scratch repo and I write nothing. The round 2 security review reports reproducing it through close, and `core.ignorecase` is `true` in this checkout. The missed refusal follows
    - **The fix:** the two-way prefix test also refuses a plain file or symlink at `.sdlc`. It still allows `.sdlc/config.toml` and names like `.sdlc/workshop.md`, because of the trailing slashes.
    - **Gate:** `build/round-2.gate.md` says `GATE: PASS`, exit 0, scope `round`. The part I read shows no test count.
    - **What I ran:** only reads (`git status`, `git diff --stat`, `grep`, `sed`, `cat`). I ran no tests.
    arbiter.sessions
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md

### Call 4

Command:
    git diff --stat && grep -n "def _read_fixups\|def _sort_fixups\|def _read_commit\|def _folded\|def _credited\|def _close_pr\|work folder\|casefold" scripts/closing.py; grep -n "^def test\|^def \w*fix\w*" tests/test_pull_request.py | grep -in "fixup\|work_folder\|fold"
Exit: 0
Output:
    2405:    this one, or a path in the work folder or in its place (`_overlaps()`), read commit by commit,
    2449:    one, other = f"{path.casefold()}/", f"{folder.casefold()}/"
    2458:def _read_commit(main: Path, sha: str, env: dict | None = None) -> dict:
    2715:def _credited(message: str, own: str, authors: list[tuple[str, str]]) -> str:
    2734:def _folded(c: _Close, commit: str) -> tuple[str, str | None]:
    74:1755:def _fixup(
    75:1792:def test_check_names_every_fixup_and_writes_nothing(
    76:1821:def test_nothing_is_folded_without_its_own_yes(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    77:1861:def test_a_yes_folds_the_fixups(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    78:1898:def test_an_agent_s_fixup_is_folded_uncredited(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    80:1943:def test_a_fixup_that_arrives_before_the_push_is_kept(
    81:1975:def test_a_moved_base_and_fixups_take_one_run(tmp_path, fake, remote, capsys, monkeypatch) -> None:
    82:1989:def test_a_fold_that_conflicts_changes_nothing(
    83:2015:def test_a_change_shipped_again_and_fixups_take_one_run(
    84:2043:def test_a_fold_resumes_from_any_stop(
    85:2077:def test_fixups_taken_off_after_a_stopped_fold_have_a_way_on(
    86:2100:def test_a_folded_change_is_found_once_it_lands(
    89:2219:def test_a_fixup_under_the_work_folder_is_refused(
    90:2252:def test_the_preview_names_what_a_fixup_deletes(
    92:2294:def test_a_drop_folds_no_fixup(tmp_path, fake, remote, capsys, monkeypatch) -> None:

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/533-fold-teammate-fixups && sed -n 2350,2470p scripts/closing.py; sed -n 2215,2262p tests/test_pull_request.py; git config core.ignorecase
Exit: 0
Output:
        for code, out in runs:
            said = " ".join(out["refusals"])
            assert code == 1 and f"changes {path}, which is in or replaces .sdlc/work/" in said, out
            assert "Ana: Touch it" in said
            assert "never overwrites" in said and "--force-with-lease" in said
        assert _held(root, remote, branch) == before


    def test_the_preview_names_what_a_fixup_deletes(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """533 R13: each fixup with its paths, and each file of the main checkout's that they delete,
        never one only the change's branch had."""
        root = _repo(tmp_path)
        (root / "old.txt").write_text("kept here\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "a file")
        _git(root, "push", "-q", "origin", "main")
        _, branch = _proposed(root, capsys, monkeypatch)
    true

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/533-fold-teammate-fixups && sed -n 1,80p .sdlc/work/533-fold-teammate-fixups/build/round-3.md; sed -n 1740,1800p tests/test_pull_request.py; ls /tmp/tmp.* "$TMPDIR" 2>/dev/null | head -30; find "$TMPDIR" /tmp -name e2e.py 2>/dev/null | head
Exit: 0
Output:
        return (_refs(remote), _git(root, "rev-parse", branch), _git(tree, "status", "--porcelain"),
                _record(root))  # fmt: skip


    def test_check_names_every_fixup_and_writes_nothing(
        tmp_path, fake, remote, capsys, monkeypatch
    ) -> None:
        """533 R2: whatever the proposal's yes covers, `--check` asks, naming each fixup by author and
        subject, oldest first, as commits nobody gated or reviewed here, with nothing fetched."""
        root = _repo(tmp_path)
        _, branch = _proposed(root, capsys, monkeypatch)
        clone = _teammate(tmp_path, remote)
        one = _fixup(clone, branch, {"thing.txt": "the change, fixed\n"}, "Fix a typo")
    (eval):1: no matches found: /tmp/tmp.*
    <tmp>/tmp.ndE6j8yonh/e2e.py
    <tmp>/tmp.VQ9WA7iXt0/e2e.py
    <tmp>/tmp.Db01HJoPpX/e2e.py
    <tmp>/tmp.IE8nuA6HCD/e2e.py
    <tmp>/tmp.cAKE3KERjl/e2e.py
    <tmp>/tmp.UH8tv12FKY/e2e.py

### Call 7

Command:
    grep -n "^def _repo\|^def _proposed\|^def _teammate\|^def _close\b\|^def _close(\|^def _yes\|^def fake\|^def remote\|^def _refs\|^def _record\|^def _git\|^from\|^import\|^class \|^def _load" tests/test_pull_request.py; sed -n 1,60p tests/test_pull_request.py; git diff tests/test_pull_request.py | head -30
Exit: 0
Output:
    +    _git(clone, "fetch", "-q", "origin")
    +    _git(clone, "checkout", "-q", "-B", "work", f"origin/{branch}")
    +    _git(clone, "commit", "-q", "--amend", "-m", "A second fixup")
    +    _git(clone, "push", "-q", "--force", "origin", f"work:{branch}")
    +    theirs = _git(clone, "rev-parse", "work")
         for flags in ({"check_only": True}, {}):
             code, out = _close(root, "001", capsys, monkeypatch, **flags)
             assert code == 1 and "never overwrites" in " ".join(out["refusals"])
    @@ -769,6 +774,56 @@ def test_a_commit_that_arrives_before_the_push_is_refused_by_the_lease(
         assert _git(remote, "rev-parse", branch) == theirs[0] and fake()["prs"] == []


    +CREDIT = [
    +    ("Fix it", [("Ana", "ana@x.org")], "Fix it\n\nCo-authored-by: Ana <ana@x.org>\n"),
    +    # One paragraph that looks like a trailer is the subject.
    +    ("fix: it", [("Ana", "ana@x.org")], "fix: it\n\nCo-authored-by: Ana <ana@x.org>\n"),
    +    ("Fix it\n\nWhy: not.\nMore of it.\n", [("Ana", "ana@x.org")],
    +     "Fix it\n\nWhy: not.\nMore of it.\n\nCo-authored-by: Ana <ana@x.org>\n"),
    +    ("Fix it\n\nWhy.\n\nSdlc-Landed: by=person\n", [("Ana", "ana@x.org"), ("Bo", "bo@x.org")],
    +     "Fix it\n\nWhy.\n\nSdlc-Landed: by=person\nCo-authored-by: Ana <ana@x.org>\n"

### Call 8

Command:
    mktemp -d
Exit: 0
Output:
    <tmp>/tmp.R5r7tZXMaH

### Call 9

Command:
    D=<tmp>/tmp.R5r7tZXMaH
    cp <tmp>/tmp.VQ9WA7iXt0/e2e.py $D/e2e.py
    cat >> $D/e2e.py <<'EOF'

    print("== symlink or file in place of the work folder's parent")
    for n, (path, target) in enumerate([(".SDLC", Path("elsewhere")), (".sdlc", "a file\n"), (".Sdlc/Work", Path("elsewhere"))]):
        d, root, tree, branch, bare, clone = setup(f"parent{n}")
        reports = tree / ".sdlc" / "reports"
        reports.mkdir()
        (reports / ".gitignore").write_text("*\n")
        (reports / "notes.md").write_text("kept\n")
        if path == ".sdlc":
            t._git(clone, "fetch", "-q", "origin")
            t._git(clone, "checkout", "-q", "-f", "-B", "work", f"origin/{branch}")
            t._git(clone, "rm", "-r", "-q", "--cached", "--ignore-unmatch", ".sdlc")
            blob = d / "blob"; blob.write_text("a file\n")
            sha = t._git(clone, "hash-object", "-w", str(blob))
            t._git(clone, "update-index", "--add", "--cacheinfo", f"100644,{sha},.sdlc")
            t._git(clone, "commit", "-q", "-m", "Touch it", "--author", t.ANA)
            t._git(clone, "push", "-q", "origin", f"work:{branch}")
        else:
            t._fixup(clone, branch, {path: target, "fix.txt": "x\n"}, "Touch it")
        held = (t._refs(bare), t._git(root, "rev-parse", branch))
        for args in (["--check"], ["--approved", "any"], []):
            code, o = close(root, *args)
            print(path, args, code, o.get("refusals") or o)
        print(path, "untouched:", held == (t._refs(bare), t._git(root, "rev-parse", branch)),
              "notes kept:", (reports / "notes.md").is_file())

    print("== a neighbour of the work folder still folds")
    d, root, tree, branch, bare, clone = setup("near")
    t._fixup(clone, branch, {".sdlc/workshop.md": "x\n"}, "Add a note")
    code, shown = close(root, "--check")
    print(code, shown.get("asks"), shown.get("refusals"))
    code, o = close(root, "--approved", shown["approves"])
    print(code, o.get("state"), o.get("folded"), o.get("refusals"))
    EOF
    cd <path-to-clone>/.claude/worktrees/533-fold-teammate-fixups && uv run --group dev python $D/e2e.py "$PWD" $D/run1
Exit: 0
Output:
    == symlink or file in place of the work folder's parent
    parent0 proposed: 0 proposed
    .SDLC ['--check'] 1 ["f24428982b changes .SDLC, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: f244289 Ana: Touch it. B
    .SDLC ['--approved', 'any'] 1 ["f24428982b changes .SDLC, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: f244289 Ana: T
    .SDLC [] 1 ["f24428982b changes .SDLC, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: f244289 Ana: Touch it. Bring what
    .SDLC untouched: True notes kept: True
    parent1 proposed: 0 proposed
    .sdlc ['--check'] 1 ["533d46b514 changes .sdlc, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 533d46b Ana: Touch it. B
    .sdlc ['--approved', 'any'] 1 ["533d46b514 changes .sdlc, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 533d46b Ana: T
    .sdlc [] 1 ["533d46b514 changes .sdlc, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 533d46b Ana: Touch it. Bring what
    .sdlc untouched: True notes kept: True
    parent2 proposed: 0 proposed
    .Sdlc/Work ['--check'] 1 ["9d44f7d425 changes .Sdlc/Work, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 9d44f7d Ana: T
    .Sdlc/Work ['--approved', 'any'] 1 ["9d44f7d425 changes .Sdlc/Work, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 9d44
    .Sdlc/Work [] 1 ["9d44f7d425 changes .Sdlc/Work, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 9d44f7d Ana: Touch it.
    .Sdlc/Work untouched: True notes kept: True
    == a neighbour of the work folder still folds
    near proposed: 0 proposed
    0 True []
    0 proposed [{'sha': '69c092a2aa4b68992cb0232e57fb14a4c211a266', 'author': 'Ana', 'subject': 'Add a note', 'credited': True}] []

### Call 10

Command:
    uv run --group dev pytest tests/test_pull_request.py tests/test_proposal_lifecycle.py -q -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 34%]
    .......................s................................................ [ 68%]
    ..................................................................       [100%]
    209 passed, 1 skipped in 368.05s (0:06:08)

### Call 11

Command:
    git diff docs/REFERENCE.md skills/close/pull-request.md
Exit: 0
Output:
     - Exit 0 with `state` `proposed`: the pull request is open and waiting. That is no failure, and the
       change hasn't landed.
    @@ -76,10 +86,12 @@ last yes named goes back to Step 0, which asks with the new one.

     ## Step 4

    -For a change that is waiting, report its `url`, its approvals and checks, and `next` as printed. With
    -`auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and merge*,
    -never squash or a merge commit. With `renumbered`, name each register entry filed under another id,
    -the old and the new. Say that the worktree and branch stay until it has merged.
    +For a change that is waiting, report its `url`, its approvals and checks, and `next` as printed.
    +With `auto_merge` `false`, give `why`, and that a person merges it on GitHub with *Rebase and
    +merge*, never squash or a merge commit. With `folded`, name each commit folded in and its author,
    +and that a `Co-authored-by` line credits each one whose `credited` is `true`; the teammate takes the
    +branch again before pushing more to it. With `renumbered`, name each register entry filed under
    +another id, the old and the new. Say that the worktree and branch stay until it has merged.

     For one that is finished, report as `SKILL.md` says, and that nothing was pushed: GitHub moved the
     base branch. With `unrecorded`, repeat what won't be counted, and that `artifacts_kept` names the

### Call 12

Command:
    uv run --group dev python <tmp>/tmp.R5r7tZXMaH/e2e.py "$PWD" <tmp>/tmp.R5r7tZXMaH/run2
Exit: 0
Output:
    == symlink or file in place of the work folder's parent
    parent0 proposed: 0 proposed
    .SDLC ['--check'] 1 ["16e23c9743 changes .SDLC, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 16e23c9 Ana: Touch it. B
    .SDLC ['--approved', 'any'] 1 ["16e23c9743 changes .SDLC, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 16e23c9 Ana: T
    .SDLC [] 1 ["16e23c9743 changes .SDLC, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 16e23c9 Ana: Touch it. Bring what
    .SDLC untouched: True notes kept: True
    parent1 proposed: 0 proposed
    .sdlc ['--check'] 1 ["962fa9fc56 changes .sdlc, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 962fa9f Ana: Touch it. B
    .sdlc ['--approved', 'any'] 1 ["962fa9fc56 changes .sdlc, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 962fa9f Ana: T
    .sdlc [] 1 ["962fa9fc56 changes .sdlc, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 962fa9f Ana: Touch it. Bring what
    .sdlc untouched: True notes kept: True
    parent2 proposed: 0 proposed
    .Sdlc/Work ['--check'] 1 ["8bb79aa00e changes .Sdlc/Work, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 8bb79aa Ana: T
    .Sdlc/Work ['--approved', 'any'] 1 ["8bb79aa00e changes .Sdlc/Work, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 8bb7
    .Sdlc/Work [] 1 ["8bb79aa00e changes .Sdlc/Work, which is in or replaces .sdlc/work/, and close takes nothing there from a pull request. 001-thing on origin holds commits close didn't push, which it never overwrites: 8bb79aa Ana: Touch it.
    .Sdlc/Work untouched: True notes kept: True
    == a neighbour of the work folder still folds
    near proposed: 0 proposed
    0 True []
    0 proposed [{'sha': 'cbf3c96ffd7399332e3dbd4851a4744de684d28c', 'author': 'Ana', 'subject': 'Add a note', 'credited': True}] []

