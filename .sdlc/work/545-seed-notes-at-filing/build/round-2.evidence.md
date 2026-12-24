# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7addd494-f9e9-4608-96c2-167da49bccab
Task: rework

### Call 1

Command:
    git status --short | grep -v '^ M'; cat .sdlc/work/545-seed-notes-at-filing/reviews/round-1/verified.md; ls .sdlc/work/545-seed-notes-at-filing; cat .sdlc/work/545-seed-notes-at-filing/decisions.md 2>/dev/null
Exit: 1
Output:
    ?? .sdlc/work/545-seed-notes-at-filing/
    - KEPT: test: C1: tests/test_factory_seed.py:2368: R12 says `open-seed` removes the group's filed notes, but the test seeds only one id, so removing just the lead's file would still pass; add a two-id case
    - KEPT: test: C2: .sdlc/work/545-seed-notes-at-filing/checks.md: R16's new question clause and the "show them whole, beside the entry" instruction have no test or check, so both skills could lose them and stay green
    - KEPT: docs: C3: AGENTS.md:173: it still calls `close_cleanup` the one thing close deletes beyond the change's folder, worktree and branch, but close now also removes filed design notes (`_step_remove_notes()`)
    - KEPT: docs: C4: docs/REFERENCE.md:832: *Output checks* says no template prompt line may remain in the intent or spec, but `_scaffold_left()` now skips fenced lines

    ## Notes

    - **What I ran:** only reads: `git status`, `git diff --stat`, the change's `intent.md`, `spec.md`, `checks.md` and gate record (PASS, round scope), and greps and excerpts of the code each change names. I ran no test.
    - **C1:** `_file_notes` is used only by the three 545 tests, and `open-seed`'s test seeds a single id. `cmd_open_seed` passes the whole group to `remove_filed_notes`, so the code is right and only the proof is missing.
    - **C2:** `checks.md` is listed as `untouched`, but I didn't drop it on that ground. The file is new with this change, and the unproved wording is the change's own, so nothing about it is pre-existing. A grep of `tests/` and `checks.md` for
    - **C3 and C4:** both are small doc edits. Each sentence became inaccurate because of this change's own behaviour.
    build
    checks.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

### Call 2

Command:
    sed -n 160,182p AGENTS.md; echo ----; sed -n 822,842p docs/REFERENCE.md; echo ----; sed -n 2362,2404p tests/test_factory_seed.py; grep -n "def _seeded" -A32 tests/test_factory_seed.py; grep -n "^FILED\|^IDEA\|^BUG" tests/test_factory_seed.py; echo ----; grep -n "Show$\|Show them whole" -A3 skills/idea/SKILL.md skills/bug/SKILL.md; sed -n 246,260p plugins/factory/skills/build/SKILL.md; git grep -nE "one thing close deletes|beyond the change's own (folder|worktree)|prompts left in it|no template prompt line" -- . ':!.sdlc/work' ':!CHANGELOG.md' | cut -c1-260
Exit: 0
Output:
    skills/bug/SKILL.md-192-report gets them only when the person discussed it, and a bug in the plugin, met in a host, never.
    **The design notes.** When the change was designed in discussion with the person beyond what its
    intent says, `Write` the notes to `start`'s `notes.path` (the worktree's ignored
    `.sdlc/reports/notes.md`) after `fresh` and before the spec-writer starts, in prose: the decisions
    and why, the options turned down and why, examples, and the person's words where they matter, under
    a heading and `> From a discussion with the person on <today's date>.`. Show them in the same turn,
    each part named by its source line. They stay in the worktree for its later spec runs (a revision,
    a restart, an upgrade, a released hold), never committed, and close removes them with it. With
    `notes.exists`, they are there already, perhaps filed with the seeds: show them, add what was
    discussed since after them, never in their place, and correct them only as the person says. Writing
    them before this skill's WAIT is a named exception to confirm-before-writing, as the
    `decisions.md` revise line is: an ignored file that decides nothing. A change with nothing
    discussed has none.

    With `spec` true, first draft the spec, in the background:

    AGENTS.md:173:and it is the one thing close deletes beyond the change's own folder, worktree and branch, only
    AGENTS.md:350:Approach, no template prompt line) or whose Tier 2 spec or plan is unwritten, and `inbox-commit`
    docs/REFERENCE.md:832:  line of the intent template's `<…>` prompts left in it. A Tier 2's `spec.md` once its stage owes
    docs/REFERENCE.md:833:  one (from `design`), and always at ship: written, no template prompt line, and at least one

### Call 3

Command:
    grep -n "cmd_seed, root, \[" -B4 -A14 tests/test_factory_seed.py | sed -n 1,110p; grep -n "def _with_notes\|def _change_of\|def _draft\|def _host" -A12 tests/test_factory_seed.py; git grep -nE "close_cleanup" -- docs guide skills AGENTS.md | cut -c1-220; sed -n 12998,13020p plugins/factory/scripts/factory.py
Exit: 0
Output:
        for rel in SEED_MOVES:
            if (folder / rel).is_file():
                (change / rel).parent.mkdir(parents=True, exist_ok=True)
                shutil.move(folder / rel, change / rel)
        if trusted is not None:
            with suppress(OSError):
                _vouch(main, change, change / run_records.SESSION_STARTS, trusted)
        # The design notes go to the worktree's ignored `.sdlc/reports/`, where the change's later
        # spec runs read them, never into its folder, which is committed (486 R10). A rerun finds
        # them moved. The ones filed with the group's entries are in them, and go once they are there
        # (545); the folder's go last, so a rerun after any stop finds what is left to do.
        notes = folder / SEED_NOTES
        if notes.is_file():
            _reports(tree)
            shutil.copyfile(notes, tree / run_records.CHANGE_NOTES)
            if failed := remove_filed_notes(main, [e["id"] for e in _group_of(folder)]):
                out["notes_failed"] = failed
            notes.unlink()
        try:
            record_closes(main, change)

### Call 4

Command:
    sed -n 236,246p skills/close/SKILL.md; cat > "$TMPDIR/ed.py" <<'E'
    import pathlib
    def sub(f,*pairs):
        p=pathlib.Path(f); t=p.read_text(encoding="utf-8")
        for a,b in pairs:
            assert t.count(a)==1,(f,a,t.count(a)); t=t.replace(a,b)
        p.write_text(t,encoding="utf-8",newline="\n")
    sub("tests/test_factory_seed.py",(
    '''@pytest.mark.parametrize("case", ["moved", "stopped", "refused", "no-notes"])
    def test_open_seed_removes''','''@pytest.mark.parametrize("case", ["moved", "group", "stopped", "refused", "no-notes"])
    def test_open_seed_removes'''),(
    '''after a stop between the two as well; a refused''','''every id's and not the lead's alone, after a stop between the two as well; a refused'''),(
    '''    root, folder = _seeded(tmp_path, capsys, 1)
        filed = _file_notes(root, IDEA, NOTES)
        other = _file_notes(root, BUG, "# Not this one's\\n")
        if case != "no-notes":
    ''','''    root, folder = _seeded(tmp_path, capsys, 1)
        filed = _file_notes(root, IDEA, NOTES)
        other = _file_notes(root, BUG, "# Not this one's\\n")
        second = _file_notes(root, FILED, "# Show\\n")
        if case == "group":
            _run(capsys, factory.cmd_seed, root, IDEA, True)
            code, out = _run(capsys, factory.cmd_seed, root, [IDEA, FILED])
            assert code == 0, out
            (folder / "intent.md").write_text(_draft(1), encoding="utf-8", newline="\\n")
        if case != "no-notes":
    '''),(
    '''    assert other.is_file() and not folder.exists()


    NOTES_RE''','''    assert second.exists() is (case != "group"), "the group's go, and a seed's outside it stays"
        assert other.is_file() and not folder.exists()


    @needs_uv
    def test_open_seed_never_writes_the_notes_through_a_link(tmp_path, capsys) -> None:
        """545: a link the base branch tracks at the worktree's notes path is replaced, never written
        through to the file it names, outside the worktree."""
        root = _host(tmp_path)
        outside = tmp_path / "outside.md"
        outside.write_text("not notes\\n", encoding="utf-8", newline="\\n")
        link = root / CHANGE_NOTES
        link.parent.mkdir(parents=True)
        link.symlink_to(outside)
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "a link where the notes go")
        code, out = _run(capsys, factory.cmd_seed, root, IDEA)
        assert code == 0, out
        folder = root / SEEDS / IDEA
        (folder / "intent.md").write_text(_draft(1), encoding="utf-8", newline="\\n")
        _with_notes(folder)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0, out
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 0 and out["refusals"] == [], out
        tree, _ = _change_of(root, out["change"])
        assert outside.read_text(encoding="utf-8") == "not notes\\n"
        assert not (tree / CHANGE_NOTES).is_symlink()
        assert (tree / CHANGE_NOTES).read_text(encoding="utf-8") == NOTES


    NOTES_RE'''))
    sub("AGENTS.md",('''and it is the one thing close deletes beyond the change's own folder, worktree and branch, only
    behind the question's yes. The host's `land_deploy`''','''and, with the filed design notes of the entries the change retired (`_step_remove_notes()`, 545), it
    is all close deletes beyond the change's own folder, worktree and branch; the cleanup runs only
    behind the question's yes. The host's `land_deploy`'''))
    sub("docs/REFERENCE.md",('''prompts left in it. A Tier 2's `spec.md` once its stage owes
      one (from `design`), and always at ship: written, no template prompt line, and at least one
      numbered requirement under `## Requirements`; its `plan.md` once its stage owes one (from
      `build`), and always at ship, written, but while the factory is still writing it.''','''prompts left in it outside a code fence. A Tier 2's
      `spec.md` once its stage owes one (from `design`), and always at ship: written, no template
      prompt line outside a fence, and at least one numbered requirement under `## Requirements`; its
      `plan.md` once its stage owes one (from `build`), and always at ship, written, but while the
      factory is still writing it.'''))
    sub("skills/idea/SKILL.md",('''Show them whole, beside the entry. They are never committed, so they may hold what the public entry
    can't. Several ideas from one discussion each get notes that stand alone, with what they share
    repeated. Only''','''Show them whole, beside the entry. They are never committed, so they may hold what the public entry
    can't, but never a password, token or key: they are plain text, and a later session reads them.
    Several ideas from one discussion each get notes that stand alone, with what they share repeated.
    Only'''))
    sub("skills/bug/SKILL.md",('''Show them whole, beside the entry. They are never committed, so they may hold what the public entry
    can't. Several bugs from one discussion each get notes that stand alone, with what they share
    repeated. Only''','''Show them whole, beside the entry. They are never committed, so they may hold what the public entry
    can't, but never a password, token or key: they are plain text, and a later session reads them.
    Several bugs from one discussion each get notes that stand alone, with what they share repeated.
    Only'''))
    C=".sdlc/work/545-seed-notes-at-filing/checks.md"
    sub(C,('''## Notes follow the commit
    ''','''## The question names the notes

    R16: both skills show the notes whole and never a credential in them, and their question, with
    notes, says they are kept and where, while the one without stays as it was. The preview has its
    test; this wording only an edit changes.

    ```sh
    set -e
    for f in skills/idea/SKILL.md:idea skills/bug/SKILL.md:bug; do
      kind=${f##*:}; f=${f%:*}
      t=$(tr -s '[:space:]' ' ' < "$f")
      for s in 'Show them whole, beside the entry' 'never a password, token or key' \\
        "\\`Append this $kind to .sdlc/work/inbox.md as <id> and commit it as \\"File <id>\\"? (yes / edit it / no)\\`" \\
        'With design notes, ask instead:' \\
        'keep its notes, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit it / no)'; do
        printf '%s' "$t" | grep -qF -- "$s" || { echo "$f lacks: $s"; exit 1; }
      done
    done
    tr -s '[:space:]' ' ' < skills/bug/SKILL.md | grep -qF 'keep the notes of <ids with notes>, uncommitted, in .sdlc/reports/notes/<id>.md? (yes / edit them / no)'
    ```

    ## Notes follow the commit
    '''),('''R22: the seed path starts from the notes `seed` wrote, and drop shows the seeds they go back to,
    its preview included.''','''R22: the seed path starts from the notes `seed` wrote, a change's build adds after the notes
    `take-notes` moved rather than over them, and drop shows the seeds they go back to, its preview
    included.'''),('''d=$(tr -s '[:space:]' ' ' < skills/drop/SKILL.md)''','''b=$(tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md)
    printf '%s' "$b" | grep -qF 'add what was discussed since after them, never in their place'
    d=$(tr -s '[:space:]' ' ' < skills/drop/SKILL.md)'''))
    E
    uv run --group dev python "$TMPDIR/ed.py" && rm "$TMPDIR/ed.py" && uv run --group dev pytest -q --tb=short tests/test_factory_seed.py -k "open_seed_removes or through_a_link" | tail -40
Exit: 0
Output:
    - `--force`, `git branch -D`, `ExitWorktree` with `remove`.
    - Running `commands.close_cleanup` from this skill's bash, or deleting anything other than the
      change's own folder, which only `sdlc.py close` removes, in a commit, once the change is on
      `main`. The cleanup is run by `sdlc.py close` behind the yes that named it, or by the human.
    - Starting a drop: writing its reason and committing it is `/sdlc:drop`, which has the `Edit`
      this skill doesn't.
    .....F                                                                   [100%]
    =================================== FAILURES ===================================
    _____________ test_open_seed_never_writes_the_notes_through_a_link _____________
    tests/test_factory_seed.py:2434: in test_open_seed_never_writes_the_notes_through_a_link
        assert outside.read_text(encoding="utf-8") == "not notes\n"
    E   AssertionError: assert '# Design not...goes stale.\n' == 'not notes\n'
    E
    E     - not notes
    E     + # Design notes
    E     +
    E     + Keep one table: a cache was turned down, as it goes stale.
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_open_seed_never_writes_the_notes_through_a_link
    1 failed, 5 passed, 98 deselected in 13.34s

### Call 5

Command:
    uv run --group dev pytest -q --tb=short tests/test_factory_seed.py -k "open_seed_removes or through_a_link"
Exit: 1
Output:
    .F....                                                                   [100%]
    =================================== FAILURES ===================================
    ________________ test_open_seed_removes_the_filed_notes[group] _________________
    tests/test_factory_seed.py:2408: in test_open_seed_removes_the_filed_notes
        assert second.exists() is (case != "group"), "the group's go, and a seed's outside it stays"
    E   AssertionError: the group's go, and a seed's outside it stays
    E   assert True is ('group' != 'group')
    E    +  where True = exists()
    E    +    where exists = PosixPath('<tmp>/pytest-of-<user>/pytest-5234/test_open_seed_removes_the_fil1/host/.sdlc/reports/notes/2026-12-04-36.md').exists
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_open_seed_removes_the_filed_notes[group]
    1 failed, 5 passed, 98 deselected in 12.37s

### Call 6

Command:
    git diff plugins/factory/scripts/factory.py | grep -n "\[:1\]"; git diff -U1 AGENTS.md docs/REFERENCE.md skills/idea/SKILL.md | grep -n "^+" | cut -c1-140; uv run --group dev ruff check .; uv run --group dev ruff format --check .
Exit: 0
Output:
    184:+its report gives for the id, in the main checkout from anywhere. A null `path` means git wouldn't
    185:+ignore them there: write none, and give its `why`. For a retirement, `notes_removed` names the entry
    186:+whose notes went with it, and `notes_failed` any the script couldn't remove.
    193:+Give the commit, the entry's id, where its notes are when it has any, and the next action: the
    194:+command `status` names for it when the human wants it built now, which starts the change that builds
    195:+it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise), or nothing, and
    196:+`/sdlc:status` puts it forward.
    E501 Line too long (135 > 100)
        --> tests/test_factory_seed.py:2370:101
         |
    2368 | … capsys, monkeypatch, case) -> None:
    2369 | …hange's worktree, the group's filed ones go,
    2370 | …p between the two as well; a refused `open-seed` removes none, and a folder with no
         |                                                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    2371 | …
    2372 | …
         |

    Found 1 error.
    472 files already formatted

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py accept 545 | grep -E '"(name|passed|output)"'
Exit: 0
Output:
          "output": ""
          "name": "A short entry",
          "passed": true,
          "output": ""
          "name": "Who files notes",
          "passed": true,
          "output": ""
          "name": "Intent takes the notes",
          "passed": true,
          "output": ""
          "name": "Spec reads the notes",
          "passed": true,
          "output": ""
          "name": "Build and drop say so",
          "passed": true,
          "output": ""
          "name": "Docs",
          "passed": true,
          "output": ""
      "passed": true,

### Call 8

Command:
    cat > "$TMPDIR/ed.py" <<'E'
    import pathlib,re
    def sub(f,a,b):
        p=pathlib.Path(f); t=p.read_text(encoding="utf-8"); assert t.count(a)==1,(f,a,t.count(a)); p.write_text(t.replace(a,b),encoding="utf-8",newline="\n")
    p=pathlib.Path("tests/test_factory_seed.py"); t=p.read_text(encoding="utf-8")
    new='''    """545 R12: once the folder's notes are in the change's worktree, the group's filed ones go,
        every id's and not the lead's alone, after a stop between the two as well; a refused
        `open-seed` removes none, and a folder with no notes leaves them for close."""
    '''
    t,n=re.subn(r'    """545 R12: once the folder\'s notes.*?"""\n',lambda m:new,t,flags=re.S); assert n==1
    p.write_text(t,encoding="utf-8",newline="\n")
    sub("AGENTS.md","Approach, no template prompt line) or whose","Approach, no template prompt line outside a fence) or whose")
    P=".sdlc/work/545-seed-notes-at-filing/plan.md"
    sub(P,"  `test_open_seed_removes_the_filed_notes`; R13","  `test_open_seed_removes_the_filed_notes`, a two-id group included, and\n  `test_open_seed_never_writes_the_notes_through_a_link`; R13")
    sub(P,"- R15, R17 to R23: the `checks.md`","- R15, R17 to R23, and R16's question: the `checks.md`")
    E
    uv run --group dev python "$TMPDIR/ed.py" && rm "$TMPDIR/ed.py"; grep -n "outside a fence) or" -B3 -A4 AGENTS.md; awk 'length>100' AGENTS.md | head
Exit: 0
Output:
    348-publishes or commits instead, wherever it was written. `sync`, `ship` and `close` (before its
    349-merge, never on a dropped change or a rerun past it) refuse a change whose intent lacks what its
    350-skill writes (`origin:`, `serves:` with a product doc, a filled Problem, Outcome and a Tier 1's
    351:Approach, no template prompt line outside a fence) or whose Tier 2 spec or plan is unwritten, and `inbox-commit`
    352-and close refuse a filed or changed register entry that lacks its kind's lines
    353-(`entry_problems()`), each before its first write and each gap naming the skill step that
    354-supplies it (`GAP_STEPS`, pinned to the skills by `tests/test_output_checks.py`); `vet` reports
    355-the same gaps. Close's `measure` records the stages run outside their skill as `Sdlc-ByHand`
    stages (intent → spec → plan → build → ship → close), with a person's approval at every stage
    Approach, no template prompt line outside a fence) or whose Tier 2 spec or plan is unwritten, and `inbox-commit`
    factory`, the hand gate and `status`'s `■ Factory: enabled` (its skill's `factory.md`). `factory.py`

### Call 9

Command:
    git diff -U0 plugins/factory/scripts | grep "remove_filed_notes(main, "; grep -n "R16's question\|through_a_link" .sdlc/work/545-seed-notes-at-filing/plan.md
Exit: 0
Output:
    +        if failed := remove_filed_notes(main, [e["id"] for e in _group_of(folder)]):
    77:  `test_open_seed_never_writes_the_notes_through_a_link`; R13 `test_filed_notes_are_no_seed_card`; R14
    81:- R15, R17 to R23, and R16's question: the `checks.md` sections the spec names.

### Call 10

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py tests/test_skills.py tests/test_output_checks.py tests/test_defaults.py tests/test_nothing_local.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [  7%]
    ........................................................................ [ 15%]
    ........................................................................ [ 23%]
    ........................................................................ [ 31%]
    ........................................................................ [ 39%]
    ........................................................................ [ 47%]
    ........................................................................ [ 55%]
    ........................................................................ [ 63%]
    ........................................................................ [ 70%]
    ........................................................................ [ 78%]
    ........................................................................ [ 86%]
    ........................................................................ [ 94%]
    ..................................................                       [100%]
    914 passed in 183.38s (0:03:03)

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py accept 545 > "$TMPDIR/545-accept.json"
Exit: 75
Output:
    545-seed-notes-at-filing: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 12

Command:
    uv run --quiet --script scripts/sdlc.py accept 545
Exit: 0
Output:
        },
        {
          "name": "Docs",
          "command": "set -e\nr=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md)\nfor s in '.sdlc/reports/notes/<id>.md' '`work.notes`' 'inbox-commit --notes <id>' 'sdlc.py take-notes <NNN>'; do\n  printf '%s' \"$r\" | grep -qF -- \"$s\" || { echo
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
      "base": "eef6f3ad7a2129f52544bb1fe9de63b99be7397c",
      "problems": [],
      "warnings": []
    }

### Call 13

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 14

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    472 files already formatted

### Call 15

Command:
    ! git grep -nE "is the one thing close deletes|no template prompt line(,|\))" -- docs README.md AGENTS.md scripts
Exit: 0
Output:
    (Bash completed with no output)

### Call 16

Command:
    git log -1 --format='%h %s'; git status --short | grep -v '^ M'; git diff --quiet HEAD -- .sdlc/work/inbox.md && echo register-untouched; ls .sdlc/work/545-seed-notes-at-filing
Exit: 0
Output:
    eef6f3ad File 2026-12-23-17
    ?? .sdlc/work/545-seed-notes-at-filing/
    register-untouched
    build
    checks.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

