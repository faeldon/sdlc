# Evidence: build/land-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 894030c4-c1db-458e-8589-602425dc3927
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_archive.py
Exit: 0
Output:
    3545:<<<<<<< HEAD
    3546:=======
    3687:>>>>>>> ac5c72eb (Retro reads the issue register's history)

### Call 2

Command:
    sed -n 3530,3560p tests/test_archive.py; echo ------; sed -n 3675,3700p tests/test_archive.py
Exit: 0
Output:
        root, folder = trg._taken(tmp_path, capsys)
        intents.write(folder / "intent.md")
        mark = sdlc.register_github.FILED_MARK
        kept = f"{mark}\n{trg.FILED_BODY}"
        for _ in range(2):
    ------
        h.seed(tmp_path, [h.issue(
            1, "Reopen drafts", ["sdlc", "tier: 1", "stage: dropped"], [
                _intent_comment(name, "Anyone's reason.", "NONE", "drive-by"),
                _intent_comment(name, "The drafts it reopens are gone.", "MEMBER", "zq-member"),
            ], body, "CLOSED", "not planned", h.at("2026-11-01"), h.at("2026-11-04"))])  # fmt: skip
        (issue,), why = _github(root).dropped_issues()
        assert why is None
        assert [set(c) for c in issue["comments"]] == [{"association", "body"}] * 2
        assert [c["association"] for c in issue["comments"]] == ["NONE", "MEMBER"]
        assert sdlc.issue_drop(issue)["reason"] == "The drafts it reopens are gone."
        untrusted = {**issue, "comments": issue["comments"][:1]}
        assert sdlc.issue_drop(untrusted)["reason"] == ""
    >>>>>>> ac5c72eb (Retro reads the issue register's history)

### Call 3

Command:
    sed -n 3546,3687p tests/test_archive.py | grep -n '^def \|^async def '; git log --oneline -5 HEAD -- tests/test_archive.py; git diff 35d4ca3d906ae5a431b218bcffdb102eff16759e~1 HEAD -- tests/test_archive.py | head -80
Exit: 0
Output:
    4:def test_sync_and_close_keep_the_filed_text(tmp_path, gh, capsys) -> None:
    34:def _commented(gh, n: int, *comments: tuple[int, str, str, str]) -> None:
    49:def test_register_history_joins_pages_and_passes_since(tmp_path, gh, monkeypatch) -> None:
    74:def _rendered(root: Path, name: str) -> str:
    81:def test_a_dropped_change_s_issue_carries_the_drop_line(tmp_path, gh) -> None:
    109:def _intent_comment(name: str, reason: str, assoc: str, who: str) -> dict:
    120:def test_a_drop_s_reason_is_read_from_a_member_s_comment_alone(tmp_path, gh) -> None:
    d4dea6ff A major release is the person's decision, never added up from changes
    e9b09bf6 A ready change's wait before its landing starts gets a timed cause of its own
    8d152d13 One reader of a factory run's records, loaded by both scripts, in place of pinned copies
    1db75827 The board reads at a glance
    53d6ed5d A handed-off close lets the main lock go once its Close commit is made

### Call 4

Command:
    git show 35d4ca3d906ae5a431b218bcffdb102eff16759e -- tests/test_archive.py | grep -n '^[-+]def \|^-' | head -20
Exit: 0
Output:
    26:--- a/tests/test_archive.py
    37:+def _commented(gh, n: int, *comments: tuple[int, str, str, str]) -> None:
    52:+def test_register_history_joins_pages_and_passes_since(tmp_path, gh, monkeypatch) -> None:
    77:+def _rendered(root: Path, name: str) -> str:
    84:+def test_a_dropped_change_s_issue_carries_the_drop_line(tmp_path, gh) -> None:
    112:+def _intent_comment(name: str, reason: str, assoc: str, who: str) -> dict:
    123:+def test_a_drop_s_reason_is_read_from_a_member_s_comment_alone(tmp_path, gh) -> None:

### Call 5

Command:
    grep -n 'def test_sync_and_close_keep_the_filed_text' tests/*.py; git log --oneline -3 -S'test_sync_and_close_keep_the_filed_text' -- tests/test_archive.py; git show 35d4ca3d906ae5a431b218bcffdb102eff16759e -- tests/test_archive.py | sed -n 1,40p
Exit: 0
Output:
        Refs #590
        Sdlc-Landed: by=person

    diff --git a/tests/test_archive.py b/tests/test_archive.py
    index 72947c6f..f0ad67fb 100644
    --- a/tests/test_archive.py
    +++ b/tests/test_archive.py
    @@ -3542,3 +3542,116 @@ def test_a_machine_reading_that_fails_leaves_every_other_line(tmp_path, gh, monk
         line, rest = measured(boom)
         assert line == [] and rest == whole
         assert coverage(boom).endswith(" machine=failed")
    +
    +
    +# ---------------------------------------------------------------- the register's history (590)
    +
    +
    +def _commented(gh, n: int, *comments: tuple[int, str, str, str]) -> None:
    +    """Issue `n` on the fake GitHub holding `comments`, each (id, body, created, updated)."""
    +    state = gh()
    +    state["issues"].append({

### Call 6

Command:
    sed -n 3546,3585p tests/test_archive.py; git grep -n 'filed_text\|FILED_BODY' HEAD -- tests | head
Exit: 0
Output:
        change = sdlc._tracker_change(root, folder)
        assert change["keep_from"] == mark
        tracker = sdlc.tracker(root, sdlc.load_config(root)[0])
        url, why = tracker.archive(change)
        assert why is None and url.endswith("/issues/10"), why
        body = _issue(gh, 10)["body"]
        assert mark + body.partition(mark)[2] == kept, body
        assert body.startswith(change["body"].rstrip("\n") + "\n\n" + mark), body


    # ---------------------------------------------------------------- the register's history (590)


    def _commented(gh, n: int, *comments: tuple[int, str, str, str]) -> None:
        """Issue `n` on the fake GitHub holding `comments`, each (id, body, created, updated)."""
        state = gh()
        state["issues"].append({
            "number": n, "title": f"Holder {n}", "url": f"https://github.com/o/r/issues/{n}",
            "state": "OPEN", "labels": [{"name": "sdlc:idea"}], "body": "", "reason": None,
            "assignees": [], "blockedBy": [],

### Call 7

Command:
    git show 35d4ca3d906ae5a431b218bcffdb102eff16759e:tests/test_archive.py | grep -n 'def test_sync_and_close_keep'; git show 35d4ca3d906ae5a431b218bcffdb102eff16759e~1:tests/test_archive.py | grep -n 'def test_sync_and_close_keep'; git show HEAD:tests/test_archive.py | grep -n 'def test_sync_and_close_keep'; git show 35d4ca3d906ae5a431b218bcffdb102eff16759e --stat | grep archive; git log --oneline -3 ac5c72eb
Exit: 0
Output:
     tests/test_archive.py                              |  113 +
    ac5c72eb Retro reads the issue register's history
    60719a67 Triage on the issue register adopts the filed issue, never copies it
    e0ca2266 The landing's yes covers its patch rounds

### Call 8

Command:
    git merge-base --is-ancestor 60719a67 HEAD && echo anc; git show 60719a67 --stat | grep -c test_archive; git show 60719a67 | grep -n 'test_sync_and_close_keep' | head -3
Exit: 0
Output:
    1
    2516:+    def test_sync_and_close_keep_the_filed_text(tmp_path, gh, capsys) -> None:
    2566:+    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_sync_and_close_keep_the_filed_text tests/test_register_github.py::test_sync_keeps_a_filed_issue_s_title 2>&1 | grep -E "^E  .*|passed|failed" | head -8
    2585:+    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_sync_and_close_keep_the_filed_text 2>&1 | grep -E "^E  .*|passed|failed" | head -3

### Call 9

Command:
    git show ac5c72eb:tests/test_archive.py | grep -n 'def test_sync_and_close_keep'; git show ac5c72eb --stat | grep -i 'test_archive\|register_github'; git show ac5c72eb~1:tests/test_archive.py | grep -n 'def test_sync_and_close_keep'
Exit: 0
Output:
    3563:def test_sync_and_close_keep_the_filed_text(tmp_path, gh, capsys) -> None:
     scripts/register_github.py                         |  110 +
     tests/test_archive.py                              |  113 +
     tests/test_register_github.py                      |  152 +
    3563:def test_sync_and_close_keep_the_filed_text(tmp_path, gh, capsys) -> None:

### Call 10

Command:
    grep -n 'FILED_MARK' scripts/register_github.py | head -2; grep -n 'FILED_BODY\|def _taken' tests/test_register_github.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    python3 - <<'E'
    p='tests/test_archive.py'
    L=open(p,encoding='utf-8').read().split('\n')
    i=L.index('<<<<<<< HEAD')
    j=L.index('# ---------------------------------------------------------------- the register\'s history (590)')
    k=next(n for n,l in enumerate(L) if l.startswith('>>>>>>> '))
    new=L[:i]+['','']+L[j:k]+L[k+1:]
    open(p,'w',encoding='utf-8',newline='\n').write('\n'.join(new))
    E
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_archive.py; sed -n 3540,3552p tests/test_archive.py; uv run --group dev pytest -q tests/test_archive.py -k "register_history or drop_line or member_s_comment" 2>&1 | tail -5
Exit: 0
Output:
            raise RuntimeError("unreadable")

        line, rest = measured(boom)
        assert line == [] and rest == whole
        assert coverage(boom).endswith(" machine=failed")


    # ---------------------------------------------------------------- the register's history (590)


    def _commented(gh, n: int, *comments: tuple[int, str, str, str]) -> None:
        """Issue `n` on the fake GitHub holding `comments`, each (id, body, created, updated)."""
        state = gh()
    ...                                                                      [100%]
    3 passed, 200 deselected in 1.45s

