# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9dc0e2c1-7f5c-4c44-80b5-4c312f896405
Task: review

### Call 1

Command:
    ls .sdlc/work/368-undone-wrapped-lines .sdlc/work/368-undone-wrapped-lines/* && git log --oneline -8 && git status --short && git diff $(git merge-base main HEAD) --stat
Exit: 0
Output:
    reviewer-code.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    step.md
    5202a6f3 Close 367-base-from-main-checkout
    b1ae4f62 Read the base branch's name from the main checkout, never the change's
    c7387072 Close 363-agent-command-slots
    38af0d95 Charge machine slots for an agent's commands, not its whole session
    f7e0d12c Close 365-land-probe
    9ccef93a Let a host check a change before the landing's gate
    dba60dc4 Close 364-ci-machine-free-tests
    ef6e1321 Make the two Linux-only test failures pass on any machine
     M plugins/factory/agents/approver.md
     M plugins/factory/scripts/landing.py
     M tests/test_land.py
    ?? .sdlc/work/368-undone-wrapped-lines/
     plugins/factory/agents/approver.md |  6 ++-
     plugins/factory/scripts/landing.py | 70 ++++++++++++++++++----------
     tests/test_land.py                 | 94 ++++++++++++++++++++++++++++++++++++++
     3 files changed, 144 insertions(+), 26 deletions(-)

### Call 2

Command:
    git diff $(git merge-base main HEAD); cat .sdlc/work/368-undone-wrapped-lines/build/round-1.md
Exit: 0
Output:
    - `test_land_check_shows_a_wrapped_undone_items_disposition`: `land-check` shows the approver's `dropped` for a wrapped item, not the seed fallback.

    **Results:**
    - The five new test runs failed before the fix, showing the seed fallback or no proposal read, and pass after it.
    - The 21 existing undone, recover, bug and seed tests in `tests/test_land.py` pass.
    - I also ran all of `tests/test_land.py`, `tests/test_skills.py` and `tests/test_archive.py`: 953 passed. That run went past the 10-minute foreground limit and finished in the background, so its result isn't usable as evidence and I haven't

    **One extra behaviour:** an `- UNDONE:` line written inside a single pair of backticks now reads as the plain line, because it goes through `factory.unwrapped()` as `read_recover()` already did. Before, such a line didn't read at all. The i

    Nothing was left in `notes.md`.

    - UNTESTABLE: none

    No decisions raised.

    ## Evidence

    $ uv run --group dev ruff format plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_land.py && uv run --group dev pytest -q tests/test_land.py -k "wrapped_und
    $ tr -s '[:space:]' ' ' < plugins/factory/agents/approver.md | grep -qF 'A long line may wrap onto lines indented under it'
    $ uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_land.py -k "undone or recover or proposal or approver or bug or seed"

### Call 3

Command:
    grep -rn "UNDONE" plugins/factory/scripts scripts plugins/factory/skills plugins/factory/README.md docs/REFERENCE.md; grep -n "def note_items" -A30 plugins/factory/scripts/landing.py; grep -n "UNDONE_RE =\|BUG_PROPOSAL_RE =\|def unwrapped" -A8 plugins/factory/scripts/factory.py; echo $SDLC_CPUS
Exit: 0
Output:
    2966-    """`line` with the one pair of backticks `WRAPPED_RE` finds taken off, the backticks inside it
    2967-    kept; else `line` as it is. `factory_records.py` holds a copy, pinned by a test."""
    2968-    m = WRAPPED_RE.match(line)
    2969-    if not m:
    2970-        return line
    2971-    return m.group(1) + (m.group(2) if m.group(2) is not None else m.group(3) + m.group(4))
    2972-
    2973-
    --
    8571:UNDONE_RE = re.compile(r"^\s*- UNDONE:\s*(.+?)\s+→\s+(seed|dropped|bug):\s*(.+?)\s*$")
    8572:BUG_PROPOSAL_RE = re.compile(r"^([^\s:]+):\s*(.*?):\s+(.+)$")
    8573-PREEXISTING_ITEM = "pre-existing:"
    8574-# An item's way back may be its indented lines alone (`- RECOVER: <path>:`, its steps below).
    8575-RECOVER_RE = re.compile(r"^\s*- RECOVER:\s*(.+?):(?:\s+(.+?))?\s*$")
    8576-# A notes.md item a landing (or ship) gave its disposition, as `land_message()` reads it back.
    8577-# An unticked note, as `sdlc.py`'s `OPEN_ITEM_RE` reads one.
    8578-OPEN_NOTE_RE = re.compile(r"^\s*[-*] \[ \] (.+?)\s*$")
    8579-TICKED_RE = re.compile(r"^\s*[-*] \[x\] (.+?) → (seed|dropped|bug): (.+?)\s*$")
    8580-# findings.md's note lines ship reads, and the cost ceiling of a change's run of the skills'
    1

### Call 4

Command:
    grep -n "^def _repo\b\|^def _ready\b\|^def _folder\b\|^def _run\b\|^needs_uv\|^BUG\b\|^BUG =\|^PRE =\|^def _git\b\|^factory =\|^def _load" -A25 tests/test_land.py | head -150; grep -n "autouse" -B3 -A15 tests/conftest.py tests/test_land.py
Exit: 0
Output:
    tests/conftest.py-76-# GitHub, as a fake `gh` on PATH that keeps its issues in a JSON file, so the tests that
    tests/test_land.py-43-REVIEWED = [*factory.DEFAULTS["reviewers"], "docs"]
    tests/test_land.py-44-
    tests/test_land.py-45-
    tests/test_land.py:46:@pytest.fixture(autouse=True)
    tests/test_land.py-47-def _in_process(request, monkeypatch) -> None:
    tests/test_land.py-48-    """349: every `sdlc.py` call and loop step runs in this process, but in the boundary set."""
    tests/test_land.py-49-    if not request.node.get_closest_marker("real_processes"):
    tests/test_land.py-50-        in_process.in_process(monkeypatch, factory, sdlc)
    tests/test_land.py-51-
    tests/test_land.py-52-
    tests/test_land.py-53-needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    tests/test_land.py-54-# A landing fix's builder report that the fix was already made, with its evidence and no edit:
    tests/test_land.py-55-# the answer line alone, and the whole report (`test_train.py`'s copy is its own change's).
    tests/test_land.py-56-ALREADY_MADE = "FIX: ALREADY MADE"
    tests/test_land.py-57-MADE_REPORT = (
    tests/test_land.py-58-    f"{ALREADY_MADE}\n\nREADME.md already says it.\n\n"
    tests/test_land.py-59-    "## Evidence\n$ grep -c one README.md\n1\nexit: 0\n"
    tests/test_land.py-60-)
    tests/test_land.py-61-

### Call 5

Command:
    mkdir -p "${TMPDIR:-/tmp}/beh368" && cd "${TMPDIR:-/tmp}/beh368" && cat > e2e.py <<'EOF'
    import json, os, subprocess, sys, tempfile
    from pathlib import Path

    wt = Path(sys.argv[1])
    sys.path.insert(0, str(wt / "tests"))
    os.environ.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", SDLC_NO_MEMORY_READING="1",
        GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t")
    import test_land as t

    A = "Rename the flag to what the docs call it, once the docs settle on a name"
    B = "Page the list when it is long"
    C = "pre-existing: README.md:2: the second line says two, and nothing reads it"
    D = "Sort the drafts"
    root = t._repo(Path(tempfile.mkdtemp()))
    tree = t._ready(root, "noted", "noted's one")
    folder = t._folder(tree)
    (folder / "notes.md").write_text(
        "# Notes\n\n- [ ] Rename the flag to what the docs call it,\n  once the docs settle on a name\n"
        f"- [ ] {B}\n- [ ] {C}\n- [ ] {D}\n", encoding="utf-8")
    with (folder / "decision.md").open("a", encoding="utf-8", newline="\n") as f:
        f.write("\n- UNDONE: Rename the flag to what the docs call it,\n  once the docs settle on a name\n"
                "  → dropped: the flag went\n  away in round 2\n"
                f"- UNDONE: {B}\n  → seed: Paging the\n    drafts list\n"
                f"- UNDONE: {C}\n  → bug: med: README.md,\n\n  docs/a.md: The second line is never read\n"
                f"- UNDONE: {D} → seed: Sorting\n")
    out = subprocess.run(["uv", "run", "--quiet", "--script",
        str(wt / "plugins/factory/scripts/factory.py"), "land-check"], cwd=root,
        capture_output=True, encoding="utf-8")
    print("exit", out.returncode, out.stderr[-2000:])
    d = json.loads(out.stdout)
    for entry in d["batch"]:
        for u in entry["undone"]:
            print(json.dumps(u, ensure_ascii=False))
    EOF
    cat > edge.py <<'EOF'
    import importlib.util, sys, tempfile
    from pathlib import Path
    s = importlib.util.spec_from_file_location("f", Path(sys.argv[1]) / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(s); s.loader.exec_module(f)
    cases = {
     "tab": "- UNDONE: a b\n\t→ seed: T\n",
     "crlf": "- UNDONE: a b\r\n  → seed: T\r\n",
     "backticked": "`- UNDONE: a b → seed: T`\n",
     "indented item": "  - UNDONE: a b\n    → dropped: r\n  after\n",
     "one-line then prose at indent": "- UNDONE: a → seed: T\nFine.\n",
     "one-line then deeper line": "- UNDONE: a → seed: T\n  extra words\n",
     "end of file": "- UNDONE: a\n  → seed: T",
    }
    for name, text in cases.items():
        d = Path(tempfile.mkdtemp())
        (d / "decision.md").write_bytes(("DECISION: READY\n\n" + text).encode())
        print(name, f.landing.read_proposals(d))
    EOF
    uv run --quiet --with python-frontmatter --with pytest python e2e.py <path-to-clone>/.claude/worktrees/368-undone-wrapped-lines
Exit: 1
Output:
    Traceback (most recent call last):
      File "<tmp>/beh368/e2e.py", line 8, in <module>
        import test_land as t
      File "<path-to-clone>/.claude/worktrees/368-undone-wrapped-lines/tests/test_land.py", line 25, in <module>
        from factory_helpers import _recorded, git_calls, said_calls
      File "<path-to-clone>/.claude/worktrees/368-undone-wrapped-lines/tests/factory_helpers.py", line 27, in <module>
        factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
      File "<path-to-clone>/.claude/worktrees/368-undone-wrapped-lines/tests/factory_helpers.py", line 23, in _load
        spec.loader.exec_module(mod)
      File "<path-to-clone>/.claude/worktrees/368-undone-wrapped-lines/plugins/factory/scripts/factory.py", line 125, in <module>
        import tomllib
    ModuleNotFoundError: No module named 'tomllib'

### Call 6

Command:
    uv run --group dev python "${TMPDIR:-/tmp}/beh368/e2e.py" "$PWD"
Exit: 0
Output:
    exit 0
    {"line": 3, "text": "Rename the flag to what the docs call it, once the docs settle on a name", "dropped": "the flag went away in round 2"}
    {"line": 5, "text": "Page the list when it is long", "seed": "Paging the drafts list"}
    {"line": 6, "text": "pre-existing: README.md:2: the second line says two, and nothing reads it", "bug": {"severity": "med", "paths": ["README.md", "docs/a.md"], "title": "The second line is never read"}, "shown": "filed as a bug, med: The s
    {"line": 7, "text": "Sort the drafts", "seed": "Sorting"}

### Call 7

Command:
    uv run --group dev python "${TMPDIR:-/tmp}/beh368/edge.py" "$PWD"
Exit: 0
Output:
    tab ({'a b': ('seed', 'T')}, [])
    crlf ({'a b': ('seed', 'T')}, [])
    backticked ({'a b': ('seed', 'T')}, [])
    indented item ({'a b': ('dropped', 'r')}, [])
    one-line then prose at indent ({'a': ('seed', 'T')}, [])
    one-line then deeper line ({'a': ('seed', 'T extra words')}, [])
    end of file ({'a': ('seed', 'T')}, [])

### Call 8

Command:
    uv run --group dev pytest -q tests/test_land.py -k "wrapped_undone or preexisting_item_as_a_bug or recover"
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed, 228 deselected in 11.90s

