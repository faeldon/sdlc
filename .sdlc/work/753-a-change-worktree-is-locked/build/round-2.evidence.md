# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e31ef492-cd4b-4cd9-bf97-f11c94ac50e7
Task: rework

### Call 1

Command:
    grep -n 'c\["\|c\.get(\|h\.get(\|h\["\|comment\["\|comment\.get(' scripts/register_github.py | sed -n 1,80p; grep -n "def _comment_order" -A6 scripts/register_github.py; grep -n "def _marked" -A12 scripts/register_github.py
Exit: 0
Output:
    1520:def _comment_order(comment: dict) -> tuple:
    1521-    """The one order of an issue's comments, oldest first: by creation time, then by id, which
    1522-    GitHub hands out in the order comments are made, a comment with no id yet last among its
    1523-    time. `view()`, `_posted()` and `_newest()` all read by it (752)."""
    1524-    return (comment.get("created") or "", comment.get("id") is None, comment.get("id") or 0)
    1525-
    1526-
    324:def _marked(out: dict, holder: dict, comment: dict, ident: str) -> None:
    325-    """A comment marked retired or moved: where entry `ident` went, but only when a member wrote
    326-    it, since a retirement's rerun closes the issue it names (R4); anyone else's is a problem."""
    327-    if comment.get("association") not in TRUSTED:
    328-        out["problems"].append(
    329-            f"#{holder['number']}'s comment {comment.get('id') or comment.get('url') or '?'} "
    330-            f"({ident}) is by {comment.get('author') or 'someone'}, who isn't a member"
    331-        )
    332-        return
    333-    out["retired"].setdefault(ident, {"issue": holder["number"], "comment": comment["id"]})
    334-
    335-
    336-def view(holders: list[dict], adopted: Collection[int] = ()) -> dict:

### Call 2

Command:
    grep -n "def _theme_of" -A10 scripts/register_github.py; sed -n 620,650p tests/test_register_github.py
Exit: 0
Output:
    @pytest.mark.parametrize("how", [*DAMAGE, "not a mapping"])
    def test_a_damaged_copy_counts_as_no_copy(tmp_path, gh, how) -> None:
        """753: a copy holding a holder not shaped as the tracker gives one is read as no copy: the
        readers ask GitHub again, and `entries_of()`, which a close's `Sdlc-Fixes:` reads, answers."""
        root = _repo(tmp_path)
        _seeded(tmp_path, _holders())
        assert len(sdlc.inbox_entries(root)) == 4
        cache = sdlc.git_common_dir(root) / sdlc.register_github.REGISTER_CACHE
        kept = json.loads(cache.read_text())
        damaged = json.loads(json.dumps(kept["holders"]))
        if how in DAMAGE:
            DAMAGE[how](damaged[0])
        else:
            damaged[0] = "x"
        cache.write_text(json.dumps({**kept, "holders": damaged}))
        assert len(sdlc.inbox_entries(root)) == 4, "read from GitHub again"
        cache.write_text(json.dumps({**kept, "holders": damaged}))
        ids = [e["id"] for e in sdlc.inbox_entries(root)]
        cache.write_text(json.dumps({**kept, "holders": damaged}))
        assert set(sdlc.register_github.entries_of(root, ids)) == set(ids)

### Call 3

Command:
    python3 - <<'EOF'
    p='tests/test_register_github.py'; s=open(p).read()
    old='''    "a label not a name": lambda h: h.update(labels=[["x"]]),
    }
    '''
    new='''    "a label not a name": lambda h: h.update(labels=[["x"]]),
        "a body not text": lambda h: h.update(body=3),
        "a comment with no id": lambda h: h["comments"][0].pop("id"),
        "a comment's id not a number": lambda h: h["comments"][0].update(id="x"),
        "a comment with no body": lambda h: h["comments"][0].pop("body"),
        "a comment's body not text": lambda h: h["comments"][0].update(body=3),
        "a comment's time not text": lambda h: h["comments"][0].update(created=3),
    }
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''    damaged = json.loads(json.dumps(kept["holders"]))
        if how in DAMAGE:
            DAMAGE[how](damaged[0])
        else:
            damaged[0] = "x"
    '''
    new='''    damaged = json.loads(json.dumps(kept["holders"]))
        first = next(i for i, h in enumerate(damaged) if len(h["comments"]) >= 2)
        if how in DAMAGE:
            DAMAGE[how](damaged[first])
        else:
            damaged[first] = "x"
    '''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k damaged_copy 2>&1 | grep -E "^FAILED|Error:|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E           TypeError: expected string or bytes-like object, got 'int'
    E       AssertionError: read from GitHub again
    E               AttributeError: 'int' object has no attribute 'replace'
    E           TypeError: '<' not supported between instances of 'str' and 'int'
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a body not text]
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a comment with no body]
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a comment's body not text]
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a comment's time not text]
    4 failed, 9 passed, 155 deselected in 2.82s

### Call 4

Command:
    sed -n 363,380p scripts/register_github.py; grep -n "^def _holders\b\|^def _holders(" -A25 tests/test_register_github.py | head -40; grep -n "NOTES_MARK\|^NOTE" scripts/register_github.py | head -3
Exit: 0
Stages: 1 0
Output:
    119-    return [
    120-        _issue(1, "Reopen drafts", ["sdlc:idea", "theme:drafts", "priority:high"],
    121-               "<!-- sdlc:seed:2026-12-01-1 -->\nsummary\n", [entry(1, 1, IDEA)]),
    122-        _issue(2, "Saving a draft loses its title", ["sdlc:bug"],
    123-               "<!-- sdlc:seed:2026-12-01-2 -->\nsummary\n", [entry(2, 2, bug)]),
    124-        _issue(3, "Nits: docs", ["sdlc:nit", "theme:docs"], "<!-- sdlc:nits:docs -->\nsummary\n",
    125-               [entry(3, 3, NIT), _comment(3, 4, "Nice catch.", "NONE", "stranger"),
    126-                entry(3, 5, NIT2)]),
    127-    ]  # fmt: skip
    128-
    129-
    130-def _edit(root: Path, text: str) -> Path:
    131-    path = Path(sdlc.main_root(root)) / sdlc.REGISTER_EDITS / "edit.md"
    132-    path.parent.mkdir(parents=True, exist_ok=True)
    133-    path.write_text(text, encoding="utf-8", newline="\n")
    134-    return path
    135-
    136-
    137-def _commit(root: Path, capsys, source: Path, **more) -> tuple[int, dict]:
    138-    capsys.readouterr()

### Call 5

Command:
    grep -n "^MARK_RE\|def notes_comment\|def _notes_body\|sdlc:notes" scripts/register_github.py | head
Exit: 0
Stages: 0 0
Output:
    19:  are a comment of their own, `<!-- sdlc:notes:<id> -->`, never part of what `read()` returns.
    120:MARK_RE = re.compile(r"^<!-- sdlc:(entry|retired|moved|notes):(\d{4}-\d{2}-\d{2}-\d+) -->\s*$")

### Call 6

Command:
    python3 - <<'EOF'
    p='tests/test_register_github.py'; s=open(p).read()
    old='''    "a comment with no id": lambda h: h["comments"][0].pop("id"),
        "a comment's id not a number": lambda h: h["comments"][0].update(id="x"),
    '''
    new='''    "a notes comment with no id": lambda h: _noted(h["comments"][0]).pop("id"),
        "a comment's id not a number": lambda h: _noted(h["comments"][0]).update(id="x"),
    '''
    assert old in s; s=s.replace(old,new,1)
    old='''DAMAGE = {
        "no comments"'''
    new='''def _noted(comment: dict) -> dict:
        """`comment` made a member's design notes, which `view()` reads by its `id`."""
        comment["body"] = "<!-- sdlc:notes:2026-12-01-9 -->\\nA note."
        return comment


    DAMAGE = {
        "no comments"'''
    assert old in s; s=s.replace(old,new,1)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k damaged_copy 2>&1 | grep -E "^FAILED|Error:|passed|failed"
Exit: 0
Stages: 1 0
Output:
    E           TypeError: expected string or bytes-like object, got 'int'
    E                       KeyError: 'id'
    E       AssertionError: read from GitHub again
    E       AssertionError: read from GitHub again
    E               AttributeError: 'int' object has no attribute 'replace'
    E           TypeError: '<' not supported between instances of 'str' and 'int'
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a body not text]
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a notes comment with no id]
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a comment's id not a number]
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a comment with no body]
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a comment's body not text]
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a comment's time not text]
    6 failed, 7 passed, 155 deselected in 2.06s

### Call 7

Command:
    uv run --group dev pytest -q tests/test_register_github.py 2>&1 | grep -E "^FAILED|Error:|passed|failed"
Exit: 0
Stages: 0 0
Output:
    168 passed in 134.89s (0:02:14)

### Call 8

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k damaged_copy 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a notes comment with no id]
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a comment's id not a number]
    2 failed, 11 passed, 155 deselected in 1.21s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k damaged_copy 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a comment with no body]
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a comment's body not text]
    2 failed, 11 passed, 155 deselected in 1.14s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k damaged_copy 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a body not text]
    FAILED tests/test_register_github.py::test_a_damaged_copy_counts_as_no_copy[a comment's time not text]
    2 failed, 11 passed, 155 deselected in 1.48s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k damaged_copy 2>&1 | tail -1 && uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -1 && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 753 2>&1 | grep -vE "^remote-gate-time" | grep -E "FAILED|red|green|Validation|nothing ran" | tail -8
Exit: 0
Stages: 0 0 0 0
Output:
    13 passed, 155 deselected in 0.94s
    All checks passed!
    263 files already formatted
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed

### Call 12

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 753 2>&1 | tail -2; echo "exit ${pipestatus[1]}"
Exit: 0
Output:
    753-a-change-worktree-is-locked: this code already passed an earlier check (2026-12-31T02:33:31Z), which the round's snapshot takes as its gate; nothing ran
    exit 0

