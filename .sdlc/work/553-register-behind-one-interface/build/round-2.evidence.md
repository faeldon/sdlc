# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 47980343-3da7-4618-970e-2f9dc233fa13
Task: rework

### Call 1

Command:
    git status --short | head -60; git log --oneline -1; cat .sdlc/work/553-register-behind-one-interface/reviews/round-1/verified.md; cat .sdlc/work/553-register-behind-one-interface/notes.md; ls .sdlc/work/553-register-behind-one-interface; cat .sdlc/work/553-register-behind-one-interface/decisions.md 2>/dev/null
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 2

Command:
    grep -n "def edit_file\|def read_edits\|def drop_edit_file\|def cmd_entries\|def held_entries\|def _entry_spans\|def cmd_inbox_commit\|a reason is on the file\|def register_of\|def inbox_entries\|def _register_texts\|def uncommitted" scripts/sdlc.py; sed -n 7230,7480p scripts/sdlc.py; echo =======; sed -n 12100,12400p scripts/sdlc.py
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 3

Command:
    git status --short; git log --oneline -1; grep -n "_register_plan\|undo()\|BaseException\|def _retro_commit\|def cmd_retro_commit" scripts/retro.py; grep -n "whole entry\|heading and lines" skills/*/SKILL.md; grep -n "retro_report\|def test_a_failed_retro_commit\|def test_retro_commit" tests/test_retro.py | head -40; grep -n "reason is on the file" -r scripts tests
Exit: 0
Output:
    2531:    _retro_report_at(root, "2026-10-10", LAST)
    2557:    _retro_report_at(root, "2026-10-10", LAST)
    2566:    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    2586:    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    2640:def test_retro_commit_takes_the_product_doc_too(tmp_path: Path, capsys) -> None:
    2658:def test_retro_commit_refuses_a_product_doc_that_drops_an_open_outcome(tmp_path, capsys) -> None:
    2872:    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    2950:    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    3011:    report = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 25))
    3051:    report = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 25))
    3106:    report = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    3262:    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    4004:    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    4035:    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    5042:    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    5136:    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    5146:    first = sdlc.retro.retro_report(root2, sdlc.load_config(root2)[0], date(2026, 10, 24))
    5172:    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    5185:    text = sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    scripts/sdlc.py:12309:        refusals.append("with --from, a reason is on the file's `Retire <id>: <reason>` line")

### Call 4

Command:
    sed -n '770,790p;1075,1130p;1236,1252p' docs/REFERENCE.md; echo ====; sed -n '378,394p' docs/CONTRIBUTING.md; echo ====; sed -n '268,300p' AGENTS.md; echo ===; awk '/^## Architecture/{s=NR} /^## Invariants/{print NR-s}' AGENTS.md; grep -n "Architecture\|400" tests/*.py | grep -i "400\|cap" | head; git grep -n "heading and lines\|one interface\|one code\|from the main checkout" -- docs AGENTS.md README.md skills scripts tests plugins; grep -n "neither a .Retire\|held twice" -r tests plugins scripts
Exit: 0
Output:
    `inbox.md` here replaces what `.sdlc/work/inbox.md` starts as, when the first entry is
    filed in a repo with none, and `notes.md` what a change's `notes.md` starts as, when a
    skill or the factory first writes one. None has prompts: its note carries the rules. `checks.md`
    is what a change's acceptance checks start as; its one example section's prompts make an untouched
    copy a scaffold, which `sdlc.py vet` reports rather than runs. `findings.md` is the shape of the
    file `/sdlc:ship` writes its review's findings into; an override keeps its `## F<n>. [rank]
    [pass] title` headings and `Evidence:`, `Class:`, `Disposition:` and `Reason:` lines, which
    `sdlc.py` counts.

    `changelog.md` here replaces the section `/sdlc:release` adds to `release.changelog`. Its
    placeholders are `{{version}}`, `{{date}}` and `{{notes}}`, filled as plain text, so a brace in a
    note is kept as written. An override must keep `{{version}}` and `{{notes}}`. Like `issue.md`, its
    | an entry block with no `Update` line | files it, after the last one there |

    An entry is copied as it stands, so what a skill's question showed is what is committed. The first
    entry in a repo with no inbox starts it from the `inbox.md` template. Every refusal comes before
    anything is written: an id filed twice, or one changed or retired that isn't there; an edit that
    changes nothing; two operations on one id; an entry that wouldn't read back whole (a line starting
    ...
    </persisted-output>

### Call 5

Command:
    grep -n -i "retag" skills/idea/*.md skills/bug/*.md tests/test_skills.py tests/test_bugs.py; grep -n "held_entries\|entries.md\|neither" plugins/factory/scripts/*.py tests/test_land.py | head -30; sed -n '/def _pinned_copies/,/^$/p' tests/test_land.py | head -5; grep -n "def drop_entries" -A25 plugins/factory/scripts/train.py; grep -n "inbox.md\|INBOX" plugins/factory/scripts/*.py
Exit: 0
Output:
    93-
    94-def _fresh_round(folder: Path, mine: dict) -> None:
    95-    """Open a landing round for a train's change already in place, when its newest round is an
    96-    earlier train's (`rounds_before`, from `train --begin`): a change brought up to date by hand
    plugins/factory/scripts/autopilot.py:693:    path = main / factory.INBOX
    plugins/factory/scripts/autopilot.py:1282:    path = main / factory.INBOX
    plugins/factory/scripts/factory.py:573:> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    plugins/factory/scripts/factory.py:10018:        if INBOX.as_posix() in files:
    plugins/factory/scripts/factory.py:10024:                    "resolve", "gone", gone=", ".join(dict.fromkeys(gone)), inbox=INBOX.as_posix()
    plugins/factory/scripts/factory.py:11157:    register = root / INBOX
    plugins/factory/scripts/factory.py:11641:INBOX = Path(".sdlc") / "work" / "inbox.md"
    plugins/factory/scripts/factory.py:11692:    path = root / INBOX
    plugins/factory/scripts/factory.py:11925:    path = main / INBOX
    plugins/factory/scripts/landing.py:3577:    from `old`, their trees differ in `INBOX` or nowhere (the gate tests a tree, so a commit and
    plugins/factory/scripts/landing.py:3581:    register = factory.INBOX.as_posix()
    plugins/factory/scripts/run_state.py:171:    """The stop a round is when the checkout changes the register (`factory.INBOX`) against where
    plugins/factory/scripts/run_state.py:180:    register = factory.INBOX.as_posix()
    plugins/factory/scripts/train.py:75:    register = root / factory.INBOX
    plugins/factory/scripts/train.py:1186:    register, own = factory.INBOX.as_posix(), f"{factory.work_rel(tree)}/{name}/"
    plugins/factory/scripts/train.py:2310:    if factory.INBOX.as_posix() in files:

### Call 6

Command:
    grep -n "^def _inbox_commit" scripts/sdlc.py; sed -n "$(grep -n '^def _inbox_commit' scripts/sdlc.py | cut -d: -f1),+190p" scripts/sdlc.py; sed -n 11035,11052p scripts/sdlc.py; grep -rn "can't be read" scripts/sdlc.py scripts/closing.py | grep -i regist; grep -rnE "changes nothing|two operations|never closed|is never read|set twice|no entry below|read back|wouldn't read|isn't in the register|names nothing to|isn't an entry's heading" tests --include=*.py | grep -v test_register_edits
Exit: 0
Output:
    tests/test_land.py:411:    # 103 R9: ship's paragraphs, read back from notes.md's ticks and decision.md's RECOVER lines,
    tests/test_land.py:1276:    "README.md, docs/a.md: The second line is never read\n"
    tests/test_land.py:1313:        "  - D2: an open Medium finding → filed as a bug, med: The second line is never read "
    tests/test_land.py:1326:        ("idea", "Word the empty drafts state"), ("bug", "The second line is never read"),
    tests/test_land.py:1717:    bug = "filed as a bug, med: The second line is never read (README.md, docs/a.md)"
    tests/test_land.py:2118:    `land` changes nothing: HEAD, the message and the ledger's lines all stay."""
    tests/test_land.py:4053:BUG = f"- UNDONE: {PRE} → bug: med: README.md, docs/a.md: The second line is never read\n"
    tests/test_land.py:4064:    title = "The second line is never read"
    tests/test_land.py:4069:                               "title": "The second line is never read"}  # fmt: skip
    tests/test_land.py:4071:        "filed as a bug, med: The second line is never read (README.md, docs/a.md)"
    tests/test_land.py:4101:            "  docs/a.md: The second line is never read",
    tests/test_land.py:4318:        "The second line is never read",
    tests/test_land.py:5404:    default 20; a change's own is never read, and a bad value warns and leaves the default."""
    tests/test_land.py:7047:    sets or edits its own is never read."""
    tests/test_land.py:8267:    `pr` only the main checkout's own file holds changes nothing."""
    tests/test_deploy.py:268:    # A line outside the kept tail of 20 is never read.
    tests/test_indicators.py:466:    and is never read."""
    tests/test_indicators.py:574:        # 184 R15: a row that would read back from the report as another key.
    tests/test_factory_seed.py:1901:    the group's own left out; a revision is not. Its slug holding the id changes nothing (443)."""
    tests/test_modules.py:2677:    # 321: a round check's attempt, then a full one; a `Scope:` line in the tail is never read.

### Call 7

Command:
    sed -n 1055,1092p docs/REFERENCE.md; git diff AGENTS.md; cat .sdlc/work/553-register-behind-one-interface/checks.md; grep -n "Edit file\|refus" .sdlc/work/553-register-behind-one-interface/plan.md
Exit: 0
Output:
    uv run --quiet --script scripts/sdlc.py config | grep -qF '"scripts/register_file.py"'
    ```

    ## Close deletes a fixed bug's entry

    R23. The old wording said `sdlc.py ship` or `/sdlc:ship` deletes it, in three files.

    ```sh
    for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do
      text=$(tr -s '[:space:]' ' ' < "$file")
      case "$text" in
        *'ship` deletes'* | *'ship` removes it with the fix'*) echo "$file: old wording"; exit 1 ;;
      esac
      case "$text" in *'`/sdlc:close` deletes'* | *'`/sdlc:close` removes it'*) ;; *) exit 1 ;; esac
    done
    ```
    31:  `_close_commit()`, `_close_refusals()`, `_pr_register()`, `_pr_tree()` and
    56:   `register_of()`, and `inbox-commit --from` with every refusal (R1 to R10). The form that names
    71:- **R6:** `test_bugs.py`'s and `test_output_checks.py`'s refusal cases, parametrized over both forms.
    86:refused; delete the folder.

### Call 8

Command:
    cat > /tmp/r553_tests.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_register_edits.py")
    t = p.read_text(encoding="utf-8")
    start = t.index("REFUSED = {\n")
    end = t.index("@pytest.mark.portable\ndef test_a_fenced_heading_is_the_entrys_own_text")
    new = '''# Each case: the edit file, what its refusal says is wrong, and the mend the same refusal gives.
    FORMS = (
        "before the first entry, a line is `Retire <id>: <reason>`, "
        "`Set <id> <Priority|Theme|Issue>: <value>` or `Update <id>`, and an entry starts "
        "`## [<id>] [<kind>] <title>`, outside a fence"
    )
    TWICE = f"{TWO} is named by two operations"
    ONE_OF = "keep one, and to change more than one line use `Update <id>` alone"
    ABOVE = "is this entry's text here, not an edit: move it above the first entry, or fence it"
    REFUSED = {
        "files an id already there": (
            FILED.replace(NEW, TWO), f"{TWO} is already in the register",
            "take a new id from `next-entry`",
        ),
        "updates an id that isn't": (
            f"Update {NEW}\\n\\n{FILED}", f"{NEW} isn't in the register", "`entries` prints those that are",
        ),
        "sets an id that isn't": (
            f"Set {NEW} Theme: x\\n", f"{NEW} isn't in the register", "`entries` prints those that are",
        ),
        "retires an id that isn't": (
            f"Retire {NEW}: declined\\n", f"{NEW} isn't in the register",
            "`entries` prints those that are",
        ),
        "an update that changes nothing": (
            f"Update {TWO}\\n\\n{E2}", f"{TWO}: the update changes nothing",
            "take out its `Update` line and its entry",
        ),
        "a set that changes nothing": (
            f"Set {THREE} Priority: low\\n", f"{THREE}: `Set` changes nothing: its Priority: is so",
            "take the line out",
        ),
        "removes a line it lacks": (
            f"Set {TWO} Theme:\\n", f"{TWO}: `Set` changes nothing: its Theme: is so",
            "take the line out",
        ),
        "one id retired and set": (f"Retire {TWO}: declined\\nSet {TWO} Theme: x\\n", TWICE, ONE_OF),
        "one id updated and set": (f"Update {TWO}\\nSet {TWO} Theme: x\\n\\n{E2}z\\n", TWICE, ONE_OF),
        "one id retired and filed": (f"Retire {TWO}: declined\\n\\n{E2}", TWICE, ONE_OF),
        "one id retired twice": (
            f"Retire {TWO}: declined\\nRetire {TWO}: duplicate\\n", TWICE, ONE_OF,
        ),
        "one id updated twice": (
            f"Update {TWO}\\nUpdate {TWO}\\n\\n{E2}More.\\n", f"line 2: `Update {TWO}` is there twice",
            "keep one",
        ),
        "one line set twice": (
            f"Set {TWO} Theme: x\\nSet {TWO} Theme: y\\n", f"line 2: {TWO}'s Theme: is set twice",
            "keep one",
        ),
        "an id held twice": (
            f"{FILED}\\n{FILED}", f"line 6: {NEW} is held twice", "take a new id from `next-entry`",
        ),
        "a retirement with no reason": (
            f"Retire {TWO}:\\n", f"{TWO} is removed with no reason", f"give `Retire {TWO}: <reason>`",
        ),
        "an update with no entry": (
            f"Update {TWO}\\n", f"line 1: `Update {TWO}` has no entry below",
            "add the whole entry as it becomes",
        ),
        "a line that can't be set": (
            f"Set {TWO} Severity: low\\n", "line 1: Set takes Priority, Theme, Issue, got Severity:",
            "change any other with `Update <id>`",
        ),
        "an issue line removed": (
            f"Set {TWO} Issue:\\n", "line 1: Issue: needs a value", "give each, as `#12, #15`",
        ),
        "a stray line": (f"File this one.\\n\\n{FILED}", "line 1: not an edit", FORMS),
        "an update line with a colon": (f"Update {ONE}:\\n\\n{LATER}", "line 1: not an edit", FORMS),
        "a set line in lower case": (f"Set {ONE} theme: x\\n", "line 1: not an edit", FORMS),
        "a fenced entry": (f"```\\n{FILED}```\\n", "line 1: not an edit", FORMS),
        "a heading that is no entry's": (
            f"{FILED}\\n## Why\\n\\nMore.\\n", "line 6: a `## ` line that isn't an entry's heading",
            "write `## [<id>] [<kind>] <title>`, or fence it",
        ),
        "nothing to do": (
            "# Only a title\\n", "names nothing to file, change or retire",
            "add an entry, or a `Retire`, `Set` or `Update` line",
        ),
        # R5: text that wouldn't read back whole, and an edit that would be read as an entry's text.
        "a heading in the body": (
            f"{FILED}\\n# Why\\n\\nMore.\\n", f"line 6: {NEW}: a line starting with `#`", "fence it",
        ),
        "a heading with no space": (
            f"{FILED}##[{TWO}] [idea] Hidden\\n", f"line 5: {NEW}: a line starting with `#`", "fence it",
        ),
        "a key line given twice": (
            f"{FILED}Theme: other\\n", f"line 5: {NEW}: a second `Theme:` line is never read", "keep one",
        ),
        "a fence left open": (
            f"{FILED}\\n```\\ncode\\n", f"line 6: {NEW}: the fence opened here is never closed", "close it",
        ),
        "a retirement below an entry": (
            f"{FILED}\\nRetire {TWO}: declined\\n", f"line 6: {NEW}: `Retire {TWO}: declined`", ABOVE,
        ),
        "a set below an entry": (
            f"{FILED}Set {TWO} Theme: x\\n", f"line 5: {NEW}: `Set {TWO} Theme: x`", ABOVE,
        ),
        "an update below an entry": (
            f"{FILED}\\nUpdate {TWO}\\n\\n{E2}z\\n", f"line 6: {NEW}: `Update {TWO}`", ABOVE,
        ),
    }  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize("name", REFUSED)
    def test_what_doesnt_fit_is_refused_and_nothing_written(tmp_path: Path, capsys, name) -> None:
        """R4, R5: an operation that doesn't fit the register, and text that wouldn't read back whole,
        are refused by name, each saying how to mend it, with `HEAD`, the index and the register's
        bytes as they were."""
        edit, said, mend = REFUSED[name]
        root = _repo(tmp_path)
        before = _state(root)
        code, out = _from(root, capsys, edit)
        assert code == 1, out
        assert any(said in r and mend in r for r in out["refusals"]), out["refusals"]
        assert _state(root) == before and out["done"] == []


    @pytest.mark.portable
    def test_an_edit_line_shown_in_a_fence_is_the_entrys_own_text(tmp_path: Path, capsys) -> None:
        """R5: an entry may show an edit file in a fence: it files whole, and edits nothing."""
        root = _repo(tmp_path)
        entry = f"{FILED}\\n```\\nRetire {TWO}: declined\\nSet {ONE} Theme: x\\nUpdate {ONE}\\n```\\n"
        code, out = _from(root, capsys, entry)
        assert code == 0 and out["commit"] == f"File {NEW}", out
        assert _register(root) == f"{REGISTER}\\n{entry}"


    @pytest.mark.portable
    def test_a_reason_beside_a_file_is_refused(tmp_path: Path, capsys) -> None:
        """R6: with `--from`, `--reason` is refused, naming the line that carries one."""
        root = _repo(tmp_path)
        before = _state(root)
        code, out = _from(root, capsys, f"Retire {TWO}: declined\\n", reasons=[f"{TWO}=declined"])
        assert code == 1, out
        assert out["refusals"] == [
            "with --from, a reason is on the file's `Retire <id>: <reason>` line"
        ]
        assert _state(root) == before


    '''
    t = t[:start] + new + t[end:]
    t = t.replace('''    assert code == 1 and any(f"{NEW} wouldn't read back" in r for r in out["refusals"]), out
    ''', '''    said, mend = f"{NEW} wouldn't read back", "mend that in the register first"
        assert code == 1 and any(said in r and mend in r for r in out["refusals"]), out
    ''')
    t = t.replace('''@pytest.mark.portable
    def test_config_names_where_an_edit_file_goes''', '''@pytest.mark.portable
    @pytest.mark.parametrize("why", ["not UTF-8", "not readable"])
    def test_entries_says_why_it_cant_read_the_register(tmp_path, capsys, monkeypatch, why) -> None:
        """R11: a register it can't read is a refusal and exit 1, never a traceback, since each filing
        skill runs `entries` first."""
        root = _repo(tmp_path)
        if why == "not UTF-8":
            (root / INBOX).write_bytes(REGISTER.encode("utf-8") + b"\\xff\\xfe\\n")
        else:

            def refuse(*_a, **_k):
                raise PermissionError(13, "Permission denied")

            monkeypatch.setattr(sdlc.register_file, "read", refuse)
        capsys.readouterr()
        assert sdlc.cmd_entries(root, []) == 1
        shown = capsys.readouterr()
        assert shown.out == "" and "the register can't be read: " in shown.err


    @pytest.mark.portable
    def test_config_names_where_an_edit_file_goes''')
    p.write_text(t, encoding="utf-8", newline="\n")

    p = Path("tests/test_retro.py")
    t = p.read_text(encoding="utf-8")
    t = t.replace('''def test_retro_commit_holds_the_lock_from_its_reading_to_its_commit(
    ''', '''def test_a_report_that_fails_puts_the_register_back(tmp_path: Path, capsys, monkeypatch) -> None:
        """553 R15: the register is written before the report, so a report that raises takes the
        register's edit back with it, and leaves the file for a rerun."""
        root = _ranked(tmp_path)
        register = root / ".sdlc" / "work" / "inbox.md"
        seen: list[str] = []

        def broken(*_a, **_k):
            seen.append(register.read_text(encoding="utf-8"))
            raise RuntimeError("no report")

        monkeypatch.setattr(sdlc.retro, "retro_report", broken)
        with pytest.raises(RuntimeError, match="no report"):
            _retro_from(root, capsys, SEED)
        assert len(seen) == 1 and SEED in seen[0], "the register was written first"
        assert register.read_text(encoding="utf-8") == REGISTER
        assert _git(root, "status", "--porcelain").strip().split() == ["M", ".sdlc/DIRECTION.md"]
        assert (root / ".sdlc" / "reports" / "register" / "2026-10-24.md").is_file()


    def test_retro_commit_says_why_it_cant_read_the_register(tmp_path: Path, capsys) -> None:
        """553 R15: a register that isn't UTF-8 is a refusal, as `inbox-commit` gives, never a
        traceback."""
        root = _ranked(tmp_path)
        (root / ".sdlc" / "work" / "inbox.md").write_bytes(b"\\xff\\xfe\\n")
        head = _git(root, "rev-parse", "HEAD")
        code, out = _retro_from(root, capsys, SEED)
        assert code == 1 and "the register can't be read: " in out["refusals"][0], out
        assert _git(root, "rev-parse", "HEAD") == head


    def test_retro_commit_holds_the_lock_from_its_reading_to_its_commit(
    ''', 1)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    python3 /tmp/r553_tests.py && uv run --quiet --group dev pytest -q -n 1 tests/test_register_edits.py tests/test_retro.py -k "refused or fence or entries_says or cant_read or puts_the_register_back or reason_beside" 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | cut -c1-220
Exit: 1
Output:
    Traceback (most recent call last):
      File "/tmp/r553_tests.py", line 177, in <module>
        p.write_text(t, encoding="utf-8", newline="\n")
    TypeError: write_text() got an unexpected keyword argument 'newline'

### Call 9

Command:
    git diff --stat -- tests/test_retro.py; wc -l tests/test_register_edits.py; uv run --quiet --group dev python /tmp/r553_tests.py && wc -l tests/test_register_edits.py && uv run --quiet --group dev pytest -q -n 1 tests/test_register_edits.py tests/test_retro.py -k "refused or fence or entries_says or cant_read or puts_the_register_back or reason_beside" 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed" | cut -c1-220
Exit: 0
Output:
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[an id held twice]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[an update with no entry]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[a line that can't be set]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[an issue line removed]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[a stray line]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[an update line with a colon]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[a set line in lower case]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[a fenced entry]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[a heading that is no entry's]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[nothing to do]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[a key line given twice]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[a fence left open]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[a retirement below an entry]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[a set below an entry]
    FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[an update below an entry]
    FAILED tests/test_register_edits.py::test_a_fence_open_in_the_register_never_swallows_an_entry
    FAILED tests/test_register_edits.py::test_entries_says_why_it_cant_read_the_register[not UTF-8]
    FAILED tests/test_register_edits.py::test_entries_says_why_it_cant_read_the_register[not readable]
    FAILED tests/test_retro.py::test_retro_commit_says_why_it_cant_read_the_register
    31 failed, 10 passed in 13.33s

### Call 10

Command:
    cat > /tmp/r553_code.py <<'EOF'
    from pathlib import Path

    def sub(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a[:90])
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")

    sub("scripts/sdlc.py", [
     ('def held_entries(text: str, verb: Callable[[int, str], bool] | None = None) -> dict:',
      'def held_entries(text: str, verb: Callable[[int, str], None] | None = None) -> dict:'),
     ('''that isn't an entry's heading, an id held twice), each naming its line. `verb` takes a line
        before the first entry that is no `Retire`, and says whether it is one of its own
        (`edit_file()`); a change's file has none."""''',
      '''that isn't an entry's heading, an id held twice), each naming its line. `verb` takes each
        line before the first entry that is no `Retire`, to read or refuse (`edit_file()`); without
        one, as for a change's file, such a line is a problem."""'''),
     ('''out["problems"].append(f"line {n}: a `## ` line that isn't an entry's heading")''',
      '''out["problems"].append(
                        f"line {n}: a `## ` line that isn't an entry's heading: write "
                        "`## [<id>] [<kind>] <title>`, or fence it"
                    )'''),
     ('''out["problems"].append(f"line {n}: {heading['id']} is held twice")''',
      '''out["problems"].append(
                        f"line {n}: {heading['id']} is held twice: keep one, or take a new id from "
                        "`next-entry`"
                    )'''),
     ('''            elif verb is None or not verb(n, line.strip()):
                    out["problems"]''', '''            elif verb:
                    verb(n, line.strip())
                else:
                    out["problems"]'''),
     ('''entry: `Update <id>`, whose entry below replaces the one there, and `Set <id> <key>: <value>`,
        a SETTABLE line. Refused here is what no register could take: one id under two operations, and
        text that wouldn't read back whole (`_lost_lines()`)."""''',
      '''entry: `Update <id>`, whose entry below replaces the one there, and `Set <id> <key>: <value>`,
        a SETTABLE line. Refused here is what no register could take: a line that is none of these, one
        id under two operations, and text that wouldn't read back whole (`_lost_lines()`)."""'''),
     ('    def verb(n: int, line: str) -> bool:\n', '    def verb(n: int, line: str) -> None:\n'),
     ('`{line}` is there twice")', '`{line}` is there twice: keep one")'),
     ('''                problems.append(f"line {n}: Set takes {', '.join(SETTABLE)}, got {key}:")
    ''', '''                problems.append(
                        f"line {n}: Set takes {', '.join(SETTABLE)}, got {key}: — change any other "
                        "with `Update <id>`"
                    )
    '''),
     ('''                problems.append(f"line {n}: Issue: needs a value: an entry keeps its issues")
    ''', '''                problems.append(
                        f"line {n}: Issue: needs a value, since an entry keeps its issues: give each, "
                        "as `#12, #15`"
                    )
    '''),
     ('''{ident}'s {key}: is set twice")''', '''{ident}'s {key}: is set twice: keep one")'''),
     ('''        else:
                return False
            return True

    ''', '''        else:
                problems.append(
                    f"line {n}: not an edit: before the first entry, a line is `Retire <id>: "
                    f"<reason>`, `Set <id> <{'|'.join(SETTABLE)}>: <value>` or `Update <id>`, and an "
                    "entry starts `## [<id>] [<kind>] <title>`, outside a fence"
                )

    '''),
     ('''    problems += [f"line {n}: `Update {i}` has no entry below" for i, n in update.items()
                     if i not in held["chunks"]]  # fmt: skip
    ''', '''    problems += [f"line {n}: `Update {i}` has no entry below: add the whole entry as it becomes"
                     for i, n in update.items() if i not in held["chunks"]]  # fmt: skip
    '''),
     ('''    problems += [f"{i} is named by two operations" for i, n in named.items() if n > 1]
    ''', '''    problems += [f"{i} is named by two operations: keep one, and to change more than one line use "
                     "`Update <id>` alone" for i, n in named.items() if n > 1]  # fmt: skip
    '''),
     ('''problems.append("it names nothing to file, change or retire")''',
      '''problems.append("it names nothing to file, change or retire: add an entry, or a `Retire`, "
                            "`Set` or `Update` line")  # fmt: skip'''),
     ('''    register: a line starting with `#`, which ends an entry, a key line given twice, whose second
        is never read, and a fence left open, which takes in every entry after it."""''',
      '''    register: a line starting with `#`, which ends an entry, a key line given twice, whose second
        is never read, an edit's own line, which below an entry's heading would be filed as its prose
        and edit nothing, and a fence left open, which takes in every entry after it."""'''),
     ('''        elif ident and (m := BODY_RE.match(line.strip())):
                if m.group(1) in keys:
                    found.append(f"line {n}: {ident}: a second `{m.group(1)}:` line is never read")
    ''', '''        elif ident and any(
                verb.match(line.strip()) for verb in (RETIRE_LINE_RE, SET_LINE_RE, UPDATE_LINE_RE)
            ):
                found.append(f"line {n}: {ident}: `{line.strip()}` is this entry's text here, not an "
                             "edit: move it above the first entry, or fence it")  # fmt: skip
            elif ident and (m := BODY_RE.match(line.strip())):
                if m.group(1) in keys:
                    found.append(f"line {n}: {ident}: a second `{m.group(1)}:` line is never read: "
                                 "keep one")  # fmt: skip
    '''),
     ('the fence opened here is never closed")', 'the fence opened here is never closed: close it")'),
     ('''    An id it doesn't hold prints nothing and exits 1. Writes nothing."""
        home = main_root(root)
        lines = (register_of(home).read(home) or "").splitlines(keepends=True)
    ''', '''    An id it doesn't hold prints nothing and exits 1, as a register it can't read does. Writes
        nothing."""
        home = main_root(root)
        try:
            lines = (register_of(home).read(home) or "").splitlines(keepends=True)
        except (OSError, UnicodeDecodeError) as e:
            print(f"⚠  the register can't be read: {e}", file=sys.stderr)
            return 1
    '''),
     ('''    """`scripts/register_file.py`, the register kept as a file, bound like closing: the one code
        that reads or writes it, apart so `[review] sensitive` can name it."""''',
      '''    """`scripts/register_file.py`, the register kept as a file, bound like closing: the one code
        in `scripts/` that reads or writes it, apart so `[review] sensitive` can name it."""'''),
    ])
    sub("scripts/register_file.py", [
     ('''"""register_file — the register kept as a file, `.sdlc/work/inbox.md`: the one code that reads or
    writes that file, and today's one backend.
    ''', '''"""register_file — the register kept as a file, `.sdlc/work/inbox.md`: the one code in `scripts/`
    that reads or writes that file, and today's one backend. The factory's scripts still read the file
    themselves, and a train's `drop_entries()` edits a checkout's copy, so a second backend has those to
    move too.
    '''),
     ('''which the factory's landing goes through. A second backend is a sibling of this file with the same
    four calls, and no edit to a caller:
    ''', '''which the factory's landing goes through. A second backend is a sibling of this file with the same
    four calls, and no edit to a caller here:
    '''),
     ('f"{i}: the update changes nothing")',
      'f"{i}: the update changes nothing: take out its `Update` line and "\n                     "its entry")  # fmt: skip'),
     ('f"{i}: `Set` changes nothing: {key}: is that already")',
      'f"{i}: `Set` changes nothing: its {key}: is so "\n                     "already, so take the line out")  # fmt: skip'),
     ('''f"{i} isn't in the register" for i in''',
      '''f"{i} isn't in the register: `entries` prints those that are"
                 for i in'''),
     ('''        "open above it"
    ''', '''        "open above it: mend that in the register first"
    '''),
    ])
    sub("scripts/retro.py", [
     ('''    plan, problems = _register_plan(home, cfg, source)
    ''', '''    try:
            plan, problems = _register_plan(home, cfg, source)
        except (OSError, UnicodeDecodeError) as e:
            refusals.append(f"the register can't be read: {e}")
            return emit(1)
    '''),
    ])
    sub("docs/REFERENCE.md", [
     ('''`inbox.md` here replaces what `.sdlc/work/inbox.md` starts as, when the first entry is
    filed in a repo with none, and `notes.md` what a change's `notes.md` starts as, when a
    skill or the factory first writes one. None has prompts: its note carries the rules. `checks.md`
    ''', '''`inbox.md` here replaces what `.sdlc/work/inbox.md` starts as, when `inbox-commit --from` or
    `retro-commit --from` files the first entry in a repo with none (close, filing a change's held
    entries, starts it with no template), and `notes.md` what a change's `notes.md` starts as, when a
    skill or the factory first writes one. None has prompts: its note carries the rules. `checks.md`
    '''),
     ('''changes nothing; two operations on one id; an entry that wouldn't read back whole (a line starting
    with `#` or a key line given twice, outside a fence, or a fence left open); what *Output checks*
    refuses; and''', '''changes nothing; two operations on one id; a line that is none of these, or a `Retire`, `Set` or
    `Update` line below the first entry, where it would be that entry's text; an entry that wouldn't
    read back whole (a line starting with `#` or a key line given twice, outside a fence, or a fence
    left open); what *Output checks* refuses; and'''),
     ('''from a change's worktree it refuses. The code reaches the inbox through one interface,
    `register_of()` in `sdlc.py`, whose one backend today is `scripts/register_file.py`.
    ''', '''from a change's worktree it refuses. `sdlc.py` reaches the inbox through one interface,
    `register_of()`, whose one backend today is `scripts/register_file.py`; the factory's scripts still
    read the file themselves, and a train's `drop_entries()` edits a checkout's copy.
    '''),
     ('''proposes one for each behind a single approval, from the main checkout, and commits them as one
    `Update <id>, …`.
    ''', '''proposes one for each behind a single approval, from any checkout, and commits them in the main
    checkout as one `Update <id>, …`.
    '''),
    ])
    sub("docs/CONTRIBUTING.md", [
     ("`.sdlc/work/inbox.md`: the one code that reads or writes it, and today's",
      "`.sdlc/work/inbox.md`: the one code in `scripts/` that reads or writes it (the factory's scripts have their own readers, and a train's `drop_entries()` edits it), and today's"),
    ])
    sub("AGENTS.md", [
     ('''titles are read for good, but never match an entry by title alone. The current register is read and
    changed through one interface, the backend `register_of()` names, today `register_file.py` alone: a
    skill reads with `entries` and hands `inbox-commit --from` the approved text, never opening the
    file. `inbox-commit` (`cmd_inbox_commit()`) is the only code that commits the register on its own,
    always on the base branch in the main checkout, so an entry never rides on a change's branch, where
    a drop would lose it and every landing would conflict on it. What ship and the factory's landing
    file or retire is held in the change's `entries.md` (`held_entries()`, the factory's copies pinned),
    and close commits it into the register only inside the `Close` commit, under the same
    `_main_lock()`; `ship` refuses an uncommitted register edit, and `drop` a held entry. Design notes
    are never in it (`FILED_NOTES`, `test_nothing_else_names_the_notes`). Release, publish and measuring
    never read it (`test_release_publish_and_measuring_never_read_the_register`). Entries, bugs, nits
    and their ranking: REFERENCE.md, *`.sdlc/work/` and worktrees*.
    ''', '''titles are read for good, but never match an entry by title alone. `sdlc.py` reads and changes the
    current register through one interface, the backend `register_of()` names, today `register_file.py`
    alone (the factory still reads the file itself, and a train's `drop_entries()` edits it): a skill
    reads with `entries` and hands `inbox-commit --from` the approved text, never opening the file.
    `inbox-commit` (`cmd_inbox_commit()`) is the only code that commits the register on its own, always
    on the base branch in the main checkout, so an entry never rides on a change's branch, where a drop
    would lose it and every landing would conflict on it. What ship and the factory's landing file or
    retire is held in the change's `entries.md` (`held_entries()`, the factory's copies pinned), and
    close commits it only inside the `Close` commit, under the same `_main_lock()`; `ship` refuses an
    uncommitted register edit, and `drop` a held entry. Design notes are never in it (`FILED_NOTES`,
    `test_nothing_else_names_the_notes`). Release, publish and measuring never read it
    (`test_release_publish_and_measuring_never_read_the_register`). REFERENCE.md, *`.sdlc/work/` and
    worktrees*.
    '''),
    ])
    p = Path("skills/bug/SKILL.md"); t = p.read_text(encoding="utf-8")
    assert t.count("the heading and lines as they become") == 2
    p.write_text(t.replace("the heading and lines as they become", "the whole entry as it becomes"), encoding="utf-8", newline="\n")
    EOF
    uv run --quiet --group dev python /tmp/r553_code.py && uv run --quiet --group dev ruff check . ; uv run --quiet --group dev ruff format --check . ; awk '/^## Architecture/{s=NR} /^## Invariants/{print NR-s}' AGENTS.md; git diff --unified=0 | grep '^+' | awk 'length>101' | grep -v '^+|' | cut -c1-140; uv run --quiet --group dev pytest -q -n 1 tests/test_register_edits.py tests/test_retro.py -k "register_edits or retro_commit or puts_the_register_back" 2>&1 | grep -E "^(FAILED|ERROR|E  )|passed|failed" | cut -c1-260
Exit: 0
Output:
    145 |     found += [f"{i} is already in the register: take a new id from `next-entry`"
        |

    1 file would be reformatted, 479 files already formatted
    401
    +  intent["/sdlc:intent<br/>calls: config, status, entries, next, lookup, groups, nits, new, take-notes, sync"]
    +  retro["/sdlc:retro<br/>calls: config, retro, entries, next-entry, retro-commit<br/>five passes: cost, architecture, process, product, dir
    +  idea["/sdlc:idea<br/>calls: config, entries, status, next-entry, inbox-commit"] --> widea["WAIT: /sdlc:idea"]
    +  bug["/sdlc:bug<br/>calls: config, bugs, entries, next-entry, inbox-commit"] --> wbug["WAIT: /sdlc:bug"]
    +  triage["/sdlc:triage<br/>calls: config, entries, intake, bugs, next-entry, inbox-commit, mark-triaged, needs-info, sync"] --> wtriage["WA
    +approved unfixed are entries there too, tagged `[nit]`, each with `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by: NNN-slug (pass)`
    +left open); what *Output checks* refuses; and a main checkout with anything uncommitted, the inbox included. When git refuses the
    +register entry removed or changed beyond those two lines. With them it commits a report it writes itself, `.sdlc/retros/<date>.md`, rendere
    +`Write` what was approved to `<id>.md` in the folder `config`'s `work.edits` names (several bugs: the
    +uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit --from <file> --notes <id>
    +description: File an idea in .sdlc/work/inbox.md, or edit or retire one, or retire a nit — takes the idea in the person's own words, checks
    +uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit --from <file> --notes <id>
    +   uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit --from <file> --triaged <N>=<verdict>[:<ref>] --why <N>=<re
    104 passed in 18.71s
    [This command modified 4 files you've previously read: skills/bug/SKILL.md, scripts/sdlc.py, scripts/register_file.py, scripts/retro.py. Call Read before editing.]

### Call 11

Command:
    cat > /tmp/r553_fix.py <<'EOF'
    import textwrap
    from pathlib import Path
    def sub(path, pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a[:90])
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("scripts/register_file.py", [
     ('''            _changed(out, i, lines != made, f"{i}: the update changes nothing: take out its `Update` line and "
                         "its entry")  # fmt: skip
    ''', '''            _changed(out, i, lines != made, f"{i}: the update changes nothing: take out its "
                         "`Update` line and its entry")  # fmt: skip
    '''),
     ('''    found = [f"{i} isn't in the register: `entries` prints those that are"
                 for i in dict.fromkeys(out["gone"])]
    ''', '''    found = [
            f"{i} isn't in the register: `entries` prints those that are"
            for i in dict.fromkeys(out["gone"])
        ]
    '''),
    ])
    sub("tests/test_register_edits.py", [
     ('''        f"Update {NEW}\\n\\n{FILED}", f"{NEW} isn't in the register", "`entries` prints those that are",
    ''', '''        f"Update {NEW}\\n\\n{FILED}", f"{NEW} isn't in the register",
            "`entries` prints those that are",
    '''),
     ('''a second `Theme:` line is never read", "keep one",
    ''', '''a second `Theme:` line is never read",
            "keep one",
    '''),
     ('''the fence opened here is never closed", "close it",
    ''', '''the fence opened here is never closed",
            "close it",
    '''),
    ])
    def rewrap(path, first, last, edits=()):
        p = Path(path); t = p.read_text(encoding="utf-8")
        a = t.index(first); a = t.rindex("\n\n", 0, a) + 2
        b = t.index("\n\n", t.index(last, a))
        para = " ".join(t[a:b].split())
        for x, y in edits:
            assert para.count(x) == 1, x
            para = para.replace(x, y)
        w = textwrap.fill(para, 100, break_long_words=False, break_on_hyphens=False)
        p.write_text(t[:a] + w + t[b:], encoding="utf-8", newline="\n")
    rewrap("AGENTS.md", "**The register: `inbox_entries()`.**", "`test_nothing_else_names_the_notes`", [
      ("the factory still reads the file itself", "the factory reads the file itself"),
      ("where a drop would lose it and every landing would conflict on it", "where a drop would lose it and every landing conflict on it"),
    ])
    rewrap("docs/REFERENCE.md", "An entry is copied as it stands, so what a skill's question showed", "the file stays for a rerun")
    rewrap("docs/REFERENCE.md", "`inbox.md` here replaces what `.sdlc/work/inbox.md`", "`sdlc.py` counts.")
    rewrap("docs/REFERENCE.md", "The filing skills write their file, after the yes", "edits a checkout's copy.")
    EOF
    uv run --quiet --group dev python /tmp/r553_fix.py && uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . ; awk '/^## Architecture/{s=NR} /^## Invariants/{print NR-s}' AGENTS.md; grep -n "one interface, the backend" -B6 -A14 AGENTS.md; git diff docs/REFERENCE.md | grep '^[+-]' | cut -c1-130; git diff --stat
Exit: 0
Output:
     skills/intent/SKILL.md          |  39 +--
     skills/retro/SKILL.md           |  25 +-
     skills/triage/SKILL.md          |  26 +-
     tests/round_gate.py             |   6 +-
     tests/test_adoption.py          |  13 +-
     tests/test_bugs.py              | 231 +++++++++--------
     tests/test_config_resolution.py |   1 +
     tests/test_inbox.py             |   7 +-
     tests/test_modules.py           |  96 ++++++-
     tests/test_nits.py              |  15 +-
     tests/test_output_checks.py     |  33 ++-
     tests/test_pull_request.py      |   5 +-
     tests/test_register_lands.py    | 153 +++++++++++-
     tests/test_retro.py             | 185 +++++++++++++-
     tests/test_sdlc.py              |  11 +-
     tests/test_skills.py            |  93 ++++++-
     tests/test_windows.py           |   4 +-
     tests/test_work_folder.py       |   1 +
     28 files changed, 1428 insertions(+), 708 deletions(-)
    [This command modified 2 files you've previously read: tests/test_register_edits.py, scripts/register_file.py. Call Read before editing.]

### Call 12

Command:
    cat >> /tmp/r553_fix2.py <<'EOF'
    src = open("/tmp/r553_fix.py").read()
    exec(src[:src.index("sub(\"scripts/register_file.py\"")])
    exec(src[src.index("def rewrap"):src.index("rewrap(\"AGENTS.md\"")])
    rewrap("AGENTS.md", "**The register: `inbox_entries()`.**", "`test_nothing_else_names_the_notes`", [
      ("today `register_file.py` alone (the", "today `register_file.py` (the"),
      ("commits the register on its own, always", "commits the register alone, always"),
      ("every landing conflict on it", "every landing would conflict on it"),
      ("titles are read for good, but never match", "titles are read for good; never match"),
    ])
    EOF
    uv run --quiet --group dev python /tmp/r553_fix2.py; awk '/^## Architecture/{s=NR} /^## Invariants/{print NR-s}' AGENTS.md; sed -n 276,293p AGENTS.md
    cat >> .sdlc/work/553-register-behind-one-interface/notes.md <<'EOF'
    - [ ] `skills/idea/SKILL.md` Step 4 still names a retag in its preview ("for a retag, the heading and
      lines as they become"), though only `/sdlc:bug` retags: the words can go.
    EOF
    sed -n 20,95p .sdlc/work/553-register-behind-one-interface/plan.md
    uv run --quiet --group dev pytest -q -n 1 tests/test_register_edits.py tests/test_bugs.py tests/test_output_checks.py tests/test_register_lands.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py tests/test_nothing_local.py 2>&1 | grep -E "^(FAILED|ERROR|E  )|passed|failed" | cut -c1-260
Exit: 0
Output:
    - **R12:** `test_modules.py`, the list of functions that name the register's file, with reasons.
    - **R13:** `test_register_lands.py`, whose setup runs a whole close: a stand-in that keeps entries as JSON in another path, so a
      caller that reads the plan's own content breaks.
    - **R14:** `test_register_lands.py` and `test_pull_request.py`; only how a test calls
      `register_plan()` changes, never an expected text.
    - **R15:** `test_retro.py`. **R16:** `test_bugs.py`.
    - **R17 to R19:** `test_skills.py`.
    - **R20 to R23:** `checks.md`, each true only until someone reverts it.

    ## Rollback

    `git revert <sha>` covers all of it. Nothing is migrated: the register's file, its commits and
    `entries.md` keep their shape, so entries filed through `--from` read the same under the old code.
    Left behind and ignored by git: any edit file under `.sdlc/reports/register/` whose commit was
    refused; delete the folder.
    E       AssertionError: Architecture runs to 401 lines, past 400
    E       assert 401 <= 400
    E        +  where 401 = len(['## Architecture', '', "This is the map: the boundaries, and the rules no one function shows. Each rule's detail is s... named function's", 'docstring for the rest. Change a rule there; change this map only when
    FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
    1 failed, 1236 passed in 115.06s (0:01:55)

### Call 13

Command:
    cat > /tmp/r553_fix3.py <<'EOF'
    src = open("/tmp/r553_fix.py").read()
    exec(src[:src.index("sub(\"scripts/register_file.py\"")])
    exec(src[src.index("def rewrap"):src.index("rewrap(\"AGENTS.md\"")])
    R = "Release, publish and measuring never read it (`test_release_publish_and_measuring_never_read_the_register`). "
    rewrap("AGENTS.md", "**The register: `inbox_entries()`.**", "`test_nothing_else_names_the_notes`", [
      (R, ""), ("What ship and the factory's landing file", R + "What ship and the factory's landing file"),
      ("titles are read for good; never match", "titles are read for good, but never match"),
    ])
    EOF
    uv run --quiet --group dev python /tmp/r553_fix3.py; awk '/^## Architecture/{s=NR} /^## Invariants/{print NR-s}' AGENTS.md; sed -n 280,293p AGENTS.md
    uv run --quiet --group dev pytest -q -n 1 tests/test_feature_map.py 2>&1 | tail -3
    SDLC_CPUS=1 uv run --quiet --script scripts/sdlc.py accept 553 | tail -30
Exit: 0
Output:
        },
        {
          "name": "Close deletes a fixed bug's entry",
          "command": "for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do\n  text=$(tr -s '[:space:]' ' ' < \"$file\")\n  case \"$text\" in\n    *'ship` deletes'* | *'ship` removes it with the fix'*) echo \"$file: old w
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
      "base": "6ccce588ee5cd09afe398d0cb4bf3f8187eb20f9",
      "problems": [],
      "warnings": []
    }

### Call 14

Command:
    cat > /tmp/r553_break.py <<'EOF'
    import subprocess, hashlib
    from pathlib import Path
    E, R = "tests/test_register_edits.py", "tests/test_retro.py"
    W = E + "::test_what_doesnt_fit_is_refused_and_nothing_written"
    S, F, T = "scripts/sdlc.py", "scripts/register_file.py", "scripts/retro.py"
    cases = [
     ("--reason with --from allowed", S, "    if source is not None and reasons:\n", "    if False:\n", E + "::test_a_reason_beside_a_file_is_refused"),
     ("no undo when report raises", T, "    except BaseException:\n        undo()\n", "    except BaseException:\n", R + "::test_a_report_that_fails_puts_the_register_back"),
     ("retro catches OSError only", T, "    except (OSError, UnicodeDecodeError) as e:\n        refusals.append(f\"the register can't be read: {e}\")\n        return emit(1)", "    except OSError as e:\n        refusals.append(f\"the register can't be read: {e}\")\n        return emit(1)", R + "::test_retro_commit_says_why_it_cant_read_the_register"),
     ("entries exits 0 unread", S, "        print(f\"⚠  the register can't be read: {e}\", file=sys.stderr)\n        return 1\n", "        print(f\"⚠  the register can't be read: {e}\", file=sys.stderr)\n        return 0\n", E + "::test_entries_says_why_it_cant_read_the_register"),
     ("edit line below an entry let through", S, "        elif ident and any(\n", "        elif False and any(\n", W),
     ("fenced edit line refused", S, "        elif fenced:\n            continue\n        elif line.startswith(\"## \"):  # one", "        elif fenced and not line.startswith((\"Retire\", \"Set\", \"Update\")):\n            continue\n        elif line.startswith(\"## \"):  # one", E + "::test_an_edit_line_shown_in_a_fence_is_the_entrys_own_text"),
     ("Update twice let through", S, "            if m.group(1) in update:\n", "            if False:\n", W),
     ("stray line dropped silently", S, "            problems.append(\n                f\"line {n}: not an edit", "            str(\n                f\"line {n}: not an edit", W),
     ("mend cut: id taken", F, ": take a new id from `next-entry`\"", "\"", W),
     ("mend cut: # line", S, "ends the entry: fence it\")", "ends the entry\")", W),
     ("mend cut: no reason", S, "{k} is removed with no reason: give {ask}", "{k} is removed with no reason", W),
    ]
    for name, path, a, b, test in cases:
        p = Path(path); was = p.read_bytes(); t = was.decode()
        assert t.count(a) == 1, (name, t.count(a))
        try:
            p.write_bytes(t.replace(a, b).encode())
            r = subprocess.run(["uv","run","--quiet","--group","dev","pytest","-q","-n","0","--tb=line",test], capture_output=True, encoding="utf-8")
        finally:
            p.write_bytes(was)
        assert p.read_bytes() == was
        out = r.stdout.splitlines()
        print("==", name, "exit", r.returncode)
        for l in out:
            if l.startswith("FAILED") or "passed" in l or "failed" in l or "Error" in l: print("  ", l[:210])
    EOF
    shasum scripts/sdlc.py scripts/retro.py scripts/register_file.py > /tmp/r553.sha; uv run --quiet --group dev python /tmp/r553_break.py; shasum -c /tmp/r553.sha
Exit: 0
Output:
       E   AssertionError: ['2026-10-02-1 is already in the register']
       <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_register_edits.py:393: AssertionError: ['2026-10-02-1 is already in the register']
       FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[files an id already there]
       1 failed, 30 passed in 3.64s
    == mend cut: # line exit 1
       E   AssertionError: ['edit.md: line 6: 2026-10-05-1: a line starting with `#` ends the entry']
       <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_register_edits.py:393: AssertionError: ['edit.md: line 6: 2026-10-05-1: a line starting with `#` ends the e
       E   AssertionError: ['edit.md: line 5: 2026-10-05-1: a line starting with `#` ends the entry', '2026-10-02-1 is used 2 times: /sdlc:idea S...idea]) writes it', '2026-10-02-1 has no line of description: /sdlc:id
       <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_register_edits.py:393: AssertionError: ['edit.md: line 5: 2026-10-05-1: a line starting with `#` ends the e
       FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[a heading in the body]
       FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[a heading with no space]
       2 failed, 29 passed in 3.69s
    == mend cut: no reason exit 1
       E   AssertionError: ['2026-10-02-1 is removed with no reason']
       <path-to-clone>/.claude/worktrees/553-register-behind-one-interface/tests/test_register_edits.py:393: AssertionError: ['2026-10-02-1 is removed with no reason']
       FAILED tests/test_register_edits.py::test_what_doesnt_fit_is_refused_and_nothing_written[a retirement with no reason]
       1 failed, 30 passed in 3.69s
    scripts/sdlc.py: OK
    scripts/retro.py: OK
    scripts/register_file.py: OK

### Call 15

Command:
    cat > /tmp/r553_plan.py <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/553-register-behind-one-interface/plan.md"); t = p.read_text(encoding="utf-8")
    a = "    and `Set` lines, and `_lost_lines()`, what wouldn't read back whole (R5). Without `verb`, a\n    change's `entries.md` reads as it did."
    assert t.count(a) == 1
    t = t.replace(a, "    and `Set` lines, which refuses any other line naming every form it takes, and `_lost_lines()`,\n    what wouldn't read back whole (R5), an edit's line below an entry included. Without `verb`, a\n    change's `entries.md` reads as it did. Every refusal says its mend.")
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --quiet --group dev python /tmp/r553_plan.py; rm -f /tmp/r553_*.py /tmp/r553.sha
    git grep -n "the one code\|one code that reads" -- docs AGENTS.md README.md scripts | grep -i regist
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 553 > /tmp/check553.log 2>&1; echo "exit $?"; grep -E "^(FAILED|ERROR)|passed|failed" /tmp/check553.log | cut -c1-220; tail -5 /tmp/check553.log | cut -c1-300
Exit: 0
Output:
    docs/CONTRIBUTING.md:387:| `scripts/register_file.py` | the register kept as a file, `.sdlc/work/inbox.md`: the one code in `scripts/` that reads or writes it (the factory's scripts have their own readers, and a train's `drop_entries()` edi
    scripts/sdlc.py:11068:    """`scripts/register_file.py`, the register kept as a file, bound like closing: the one code
    exit 0
    All checks passed!
    9236 passed, 109 skipped in 732.35s (0:12:12)
    ✔ Validation passed
    ✔ Validation passed
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 16

Command:
    uv run --quiet --group dev pytest -q -n 1 tests/test_register_edits.py tests/test_bugs.py tests/test_output_checks.py tests/test_register_lands.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 303s, so the command didn't run

### Call 17

Command:
    uv run --quiet --group dev pytest -q -n 1 tests/test_retro.py -k "retro_commit or register or insight"
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 303s, so the command didn't run

### Call 18

Command:
    uv run --quiet --script scripts/sdlc.py accept 553
Exit: 0
Output:
        },
        {
          "name": "Close deletes a fixed bug's entry",
          "command": "for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do\n  text=$(tr -s '[:space:]' ' ' < \"$file\")\n  case \"$text\" in\n    *'ship` deletes'* | *'ship` removes it with the fix'*) echo \"$file: old w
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
      "base": "6ccce588ee5cd09afe398d0cb4bf3f8187eb20f9",
      "problems": [],
      "warnings": []
    }

### Call 19

Command:
    ! git grep -n "the heading and lines as they become" -- skills/bug docs
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 302.8s, so the command didn't run

### Call 20

Command:
    git grep -n "drop_entries()" -- docs AGENTS.md scripts/register_file.py
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 303s, so the command didn't run

### Call 21

Command:
    git log --oneline -1; git status --short -- .sdlc; rm -f /tmp/check553.log
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 22

Command:
    uv run --quiet --group dev pytest -q -n 1 tests/test_register_edits.py tests/test_bugs.py tests/test_output_checks.py tests/test_register_lands.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 23

Command:
    uv run --quiet --group dev pytest -q -n 1 tests/test_register_edits.py tests/test_bugs.py tests/test_output_checks.py tests/test_register_lands.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 24

Command:
    uv run --quiet --group dev pytest -q -n 1 tests/test_register_edits.py tests/test_bugs.py tests/test_output_checks.py tests/test_register_lands.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py
Exit: 75
Output:
    553-register-behind-one-interface: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 25

Command:
    git log --oneline -1; git status --short -- .sdlc; rm -f /tmp/check553.log; ! git grep -n "the heading and lines as they become" -- skills/bug docs
Exit: 75
Output:
    553-register-behind-one-interface: memory held outside the factory stayed short for 301.6s, so the command didn't run

### Call 26

Command:
    git log --oneline -1; git status --short -- .sdlc; rm -f /tmp/check553.log; ! git grep -n "the heading and lines as they become" -- skills/bug docs
Exit: 75
Output:
    553-register-behind-one-interface: memory held outside the factory stayed short for 301.6s, so the command didn't run

