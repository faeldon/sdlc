# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ba7b66fb-df94-469f-99fe-41f6af801968
Task: train-resolve

### Call 1

Command:
    git status --short | head -30; grep -c '^<<<<<<<' docs/REFERENCE.md plugins/factory/README.md plugins/factory/prompts/orienting.md plugins/factory/scripts/factory.py plugins/factory/skills/build/SKILL.md scripts/board.py scripts/factory_records.py scripts/sdlc.py tests/test_modules.py tests/test_status.py tests/test_supervisor.py
Exit: 0
Output:
    A  .sdlc/work/497-clarified-directions/reviews/round-1/test.md
    A  .sdlc/work/497-clarified-directions/reviews/round-1/ui.md
    A  .sdlc/work/497-clarified-directions/reviews/round-1/ux.md
    A  .sdlc/work/497-clarified-directions/reviews/round-1/verified.md
    A  .sdlc/work/497-clarified-directions/reviews/round-2/behaviour.md
    A  .sdlc/work/497-clarified-directions/reviews/round-2/code.md
    A  .sdlc/work/497-clarified-directions/reviews/round-2/docs.md
    A  .sdlc/work/497-clarified-directions/reviews/round-2/test.md
    A  .sdlc/work/497-clarified-directions/reviews/round-2/ui.md
    docs/REFERENCE.md:3
    plugins/factory/README.md:1
    plugins/factory/prompts/orienting.md:1
    plugins/factory/scripts/factory.py:9
    plugins/factory/skills/build/SKILL.md:1
    scripts/board.py:1
    scripts/factory_records.py:4
    scripts/sdlc.py:3
    tests/test_modules.py:1
    tests/test_status.py:1
    tests/test_supervisor.py:2

### Call 2

Command:
    for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/prompts/orienting.md plugins/factory/skills/build/SKILL.md scripts/board.py scripts/factory_records.py scripts/sdlc.py tests/test_modules.py tests/test_status.py tests/test_supervisor.py; do echo "=== $f"; grep -n -E '^(<<<<<<<|=======|>>>>>>>)' $f; done
Exit: 0
Output:
    4484:=======
    4487:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    4498:<<<<<<< HEAD
    4505:=======
    4511:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    === tests/test_modules.py
    2055:<<<<<<< HEAD
    2067:=======
    2082:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    === tests/test_status.py
    182:<<<<<<< HEAD
    210:=======
    240:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    === tests/test_supervisor.py
    279:<<<<<<< HEAD
    339:=======
    368:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    513:<<<<<<< HEAD
    515:=======
    517:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)

### Call 3

Command:
    git show bf5e8d325c51016fef440f2d73a59d98b15450a8:.sdlc/work/497-clarified-directions/spec.md | head -80; git show 6b83b3eed21a5aea8cf60c00e865d15a0a8f5cd0:.sdlc/work/499-short-approval-questions/spec.md | head -60
Exit: 0
Output:
    - the light depth
    - `DOCS_ROUND_CLAUSE`
    - the `[ui] serve` command
    - `read-only list`
    - `max_runs`
    - the permission mode

    The same test asserts that each `question` is at most 70 words, answers included.

    R4. **What needs the person's eye is always in the short form.** Each fact below, on a fixture that has it, appears in `question`: a test per fact fails when it is only in `details`. All the facts come from fields the commands already compu
    - **On the opening line**, for a build: what the form does, which is a restart's archive and round, an upgraded run's round, a spec draft's write, or a patch round's answer ids. For a seed: every id, its tier, the GitHub issue a yes opens (
    - **As `⚠ ` lines**, for a build or seed:
      - no gate configured
      - each role on Fable, with `FABLE_SPEND`
      - a re-ask's roles and round, as a paid run
      - a restart's Fable offer, with `Recommended:` and its reasons when recommended
      - each wait that holds, worded by `wait_text()`, and that the hold answer starts the run once they all close
      - each overlap, in the same code as the open change's symbols (`same_code()`) or not in the same code, and that the landing train absorbs it
      - each nit taken in beyond the group
      - the `worktree_setup` command a seed's yes runs from the main checkout

### Call 4

Command:
    sed -n 900,925p docs/REFERENCE.md; echo ------; sed -n 2520,2565p docs/REFERENCE.md
Exit: 0
Output:
      refused. A row from before has no `clarified_from`, and reads as null. `instruct --set
      S<n> --rank <n|none>`, with or without the check file, appends `{"kind": "set", "id", "at",
      "by": "person"}` with the `rank` or `check` it gives, the latest winning per field. `instruct
    >>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
      --close S<n>` appends a `close` row, and a line written before ranks whose `until` is
      `lands:<NNN>` reads closed once that change's `Close` commit is on the base branch, never by a
      rewrite. `instruct --list` prints the open lines, ranked first. `/sdlc:status` lists them under
      *Your instructions* (and `status --json` as `instructions`, each with `rank`, `check` and
    <<<<<<< HEAD
      `name`), the board in a *Focus priorities* panel above the Machine strip, a `details` row a
      line, each read through core's copies in `scripts/factory_records.py` and never
    =======
      `clarified_from`, which the text prints as `clarified from:`), the
      board in a band, each read through core's copies in `scripts/factory_records.py` and never
    >>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
      written; an old `lands:` line whose change was dropped is `stale`. The ledger records and never
      acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
      one hook in the factory's `hooks/hooks.json`, `SessionStart` with the `compact` matcher, runs `instruct --hook` after a
      context summary: it prints the path of `prompts/orienting.md` and the open lines into the
      session's context, writes nothing, and prints nothing inside an agent's session.

### Call 5

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    a1=s.index('<<<<<<< HEAD\n**Your instructions.**')
    e1=s.index('>>>>>>> bf5e8d32',a1); e1=s.index('\n',e1)+1
    new1='''**Your instructions.** With `sdlc-factory`'s supervisor ledger holding open lines, `sdlc.py status`
    prints `■ Your instructions` after `■ Next up`, the ranked lines first, by rank: each line's id,
    `#<rank>` when ranked, its name, or with none the person's words (each further line of the words,
    every line under a name, indented beneath), what it names, an older line's condition and pointers,
    each only when present, a clarified line's `clarified from:` words (the person's own, *A factory
    run's words mid-run*), and its how-to-check words on a line of their own, a section of its own,
    never under *Needs you* (`plugins/factory/README.md`, *Your instructions about the queue*).
    '''
    s=s[:a1]+new1+s[e1:]
    a=s.index('<<<<<<< HEAD\n  `.sdlc/reports/instruction-check.md`')
    e=s.index('>>>>>>> bf5e8d32',a); e=s.index('\n',e)+1
    new2='''  `.sdlc/reports/instruction-check.md` beside it, and any short name to
      `.sdlc/reports/instruction-name.md`, and `factory.py instruct [--rank <n>] [--names <ids>]`
      appends `{"kind": "line", "id": "S<n>", "at", "by": "person", "words", "names", "until": null,
      "points": [], "rank", "check", "name", "clarified_from"}`, under its own lock: `rank` a whole
      number of at least 1 or null, `check` the how-to-check words, stored as given and never run, or
      null, `name` one line shown in place of the words, or null (a line written before names has none,
      and reads so), and `clarified_from` null. With `--clarified`, `words` is a text the person
      approved as shown and `clarified_from` their own words, from `.sdlc/reports/instruction-from.md`;
      a from-file missing, empty or holding the same words with it, or holding words without it, is
      refused. A row from before has no `clarified_from`, and reads as null.
      `instruct --set S<n> --rank <n|none>`, with or without the check or name file, appends `{"kind":
      "set", "id", "at", "by": "person"}` with the `rank`, `check` or `name` it gives, the latest
      winning per field. `instruct
    '''
    s=s[:a]+new2+s[e:]
    a=s.index('<<<<<<< HEAD\n  `name`), the board')
    e=s.index('>>>>>>> bf5e8d32',a); e=s.index('\n',e)+1
    new3='''  `name` and `clarified_from`, which the text prints as `clarified from:`), the board in a *Focus
      priorities* panel above the Machine strip, a `details` row a line, each read through core's
      copies in `scripts/factory_records.py` and never
    '''
    s=s[:a]+new3+s[e:]
    open(p,'w').write(s)
    EOF
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' docs/REFERENCE.md; sed -n 880,935p plugins/factory/README.md
Exit: 0
Output:
    ids it names, if any. When your words need clarifying, the supervisor shows a clarified text, your
    words and the how-to-check words in one dialog, and on your yes writes your own words to
    `.sdlc/reports/instruction-from.md` too and runs `instruct --clarified`: the line's `words` is
    the approved text and its `clarified_from` your words, which `/sdlc:status` prints under it as
    `clarified from:`. A from-file that is missing, empty or the same words with `--clarified`, or
    holding words without it, is refused. A ranked line (1 at the top) is a focus item, which the
    supervisor's update leads with; an unranked one is a standing instruction, applied as written.
    `instruct --set S<n> --rank <n|none>` re-ranks a line, or, with the check file written, gives it
    new how-to-check words: a `set` row, the latest winning, nothing earlier rewritten.
    `instruct --close S<n>` ends a line when you say so, and a line written before ranks whose `until`
    is `lands:<NNN>` still reads closed once that change's `Close` commit is on the base branch: read,
    never written, so the file only grows. `instruct --list` prints the open lines, ranked first,
    writing nothing. `/sdlc:status` shows them under *Your instructions*, the board in a band of its
    own, `start` the lines naming its change or seed, and `land --close`'s `released` the lines naming
    each change it releases. The ledger records and reminds, and never acts: a line that should stop a
    run does it through `hold` or `depends_on:`. `instruct`, `--set` and `--close` refuse inside an
    agent's own session, as `tell` does, and never take your words on their command line.
    >>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)

    **The supervisor keeps you oriented.** `plugins/factory/prompts/orienting.md` is the first prompt a

### Call 6

Command:
    python3 - <<'EOF'
    p='plugins/factory/README.md'
    s=open(p).read()
    a=s.index('<<<<<<< HEAD\n')
    m=s.index('=======\n',a)
    e=s.index('>>>>>>> bf5e8d32',m); e2=s.index('\n',e)+1
    head=s[a+len('<<<<<<< HEAD\n'):m]
    ins='''ids it names, if any.'''
    old='and seed ids it names, if any. A line with no name shows its words where the name would go. A ranked\n'
    assert old in head
    head=head.replace(old,'''and seed ids it names, if any. A line with no name shows its words where the name would go. When
    your words need clarifying, the supervisor shows a clarified text, your words and the how-to-check
    words in one dialog, and on your yes writes your own words to `.sdlc/reports/instruction-from.md`
    too and runs `instruct --clarified`: the line's `words` is the approved text and its
    `clarified_from` your words, which `/sdlc:status` prints under it as `clarified from:`. A from-file
    that is missing, empty or the same words with `--clarified`, or holding words without it, is
    refused. A ranked
    ''')
    s=s[:a]+head+s[e2:]
    open(p,'w').write(s)
    EOF
    sed -n 195,225p plugins/factory/prompts/orienting.md; sed -n 1205,1232p plugins/factory/skills/build/SKILL.md; sed -n 40,52p scripts/board.py
Exit: 0
Output:
    When the person re-ranks a line (`none` unranks it), or gives it new how-to-check words, through
    the check file:
    >>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n>
    ```
    is drafting before any change exists, read from its folder under `.sdlc/reports/seeds/` by
    `factory_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a
    file `/file` serves. `instructions` is the person's open instructions about the queue, as `status`
    lists them (`sdlc.instructions()`, 434), ranked first, each with its `rank` and `check` (485)
    <<<<<<< HEAD
    and `name` (494), which the page shows in a panel above the Machine strip:
    the supervisor ledger read, never locked or written.
    =======
    and `clarified_from` (497), which the page doesn't show: the supervisor ledger read, never locked
    or written.
    >>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    `deploys` is each landed change's open deploy, as `status` lists them (`sdlc.deploys_of()`, 448,
    488): the deploy record read, never written, and each deploy's lock tried read-only, never made;

### Call 7

Command:
    python3 - <<'EOF'
    def res(p,new):
        s=open(p).read()
        a=s.index('<<<<<<< HEAD\n'); e=s.index('>>>>>>> bf5e8d32',a); e=s.index('\n',e)+1
        s=s[:a]+new+s[e:]
        assert '<<<<<<< HEAD' not in s
        open(p,'w').write(s)
    res('plugins/factory/prompts/orienting.md','''An instruction is recorded on the person's words or on a text they approved as shown, never on a
    reading of the supervisor's they didn't approve, and every write stays behind its own question, as
    the build skill's *Words about the queue* says: the words, the how-to-check words and the name each
    through their file, then `factory.py instruct`. A clarified one shows the clarified text, their
    words and the how-to-check words in one dialog, also writes their words to
    `.sdlc/reports/instruction-from.md`, and runs `instruct --clarified`. Only the person marks one
    done: the supervisor may propose it, when a count says it is met, and closes it (`instruct
    --close`) only on their yes. A rank is the person's to give or change, through `instruct --set`,
    never the supervisor's to move; so is a new name, which the supervisor may draft for a line that
    has none, and sets only once the person has seen it.
    ''')
    res('plugins/factory/skills/build/SKILL.md','''seed it names. It appends a line with the next `S<n>` and removes the files it read. Say back the
    `id`, `name`, `words`, `rank`, `check` and `clarified_from` it reports, exactly. Never put the words
    on a command line, never record words they neither gave nor approved as shown, and never edit the
    ledger. A refusal is reported, and nothing is written.
    When the person re-ranks a line (`none` unranks it), or gives it new how-to-check words through
    the check file, or a new name through the name file (a line written with none, too, once they
    have seen the name you drafted), leaving `--rank` out when the rank stays:
    ''')
    res('scripts/board.py','''and `name` (494) and `clarified_from` (497), the first of which the page shows in a panel above the
    Machine strip and the second it doesn't: the supervisor ledger read, never locked or written.
    ''')
    EOF
    sed -n 435,540p scripts/factory_records.py
Exit: 0
Output:
            elif row["kind"] == "set":
                given = sets.setdefault(row["id"], {})
                given.update({k: row[k] for k in ("rank", "check", "name") if k in row})
        out = []
        for row in rows:
            if row["kind"] != "line":
                continue
            line = {k: row[k] for k in INSTRUCTION_LINE_KEYS}
    <<<<<<< HEAD
            given = {k: row.get(k) for k in ("rank", "check", "name")}
            line |= given | sets.get(row["id"], {})
    =======
            line |= {"rank": row.get("rank"), "check": row.get("check")} | sets.get(row["id"], {})
            line["clarified_from"] = row.get("clarified_from")
    >>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
            m = INSTRUCTION_UNTIL_RE.match(str(row["until"]))
            lands = m.group(1) if m else None
            landed = lands is not None and _names_closed(lands, closed_names)
            close = closes.get(row["id"])
            why = "said" if close else ("landed" if landed else None)

### Call 8

Command:
    python3 - <<'EOF'
    p='scripts/factory_records.py'
    s=open(p).read()
    reps=[('''    nor null, or whose `check` or `name` is neither text nor null (485 R9, 494). A copy of
        `factory.py`'s, pinned."""
    ''','''    nor null, or whose `check` or `name` is neither text nor null (485 R9, 494), or a `line` row
        whose `clarified_from` is neither text, null nor absent (497 R7). A copy of `factory.py`'s,
        pinned."""
    '''),('''        ) or kind == "set" and not {"rank", "check", "name"} & set(row) or not (
                _rank_ok(row.get("rank"))
                and all(row.get(k) is None or isinstance(row[k], str) for k in ("check", "name"))
    ''','''            and (row.get("clarified_from") is None or isinstance(row["clarified_from"], str))
            ) or kind == "set" and not {"rank", "check", "name"} & set(row) or not (
                _rank_ok(row.get("rank"))
                and all(row.get(k) is None or isinstance(row[k], str) for k in ("check", "name"))
    '''),('''    """Each `line` row with its state: `rank`, `check` and `name` (494), as the line gave them and
        each `set` row since changed them, in file order, the latest winning per field (a `set` row
        naming no line changes nothing); `open`, `why` (`said` for a `close` row, `landed` once its
    ''','''    """Each `line` row with its state: `rank`, `check` and `name` (494), as the line gave them and
        each `set` row since changed them, in file order, the latest winning per field (a `set` row
        naming no line changes nothing); `clarified_from`, the person's own words a clarified line
        restates, null when it has none (497 R7); `open`, `why` (`said` for a `close` row, `landed` once its
    '''),('''        given = {k: row.get(k) for k in ("rank", "check", "name")}
            line |= given | sets.get(row["id"], {})
    ''','''        given = {k: row.get(k) for k in ("rank", "check", "name")}
            line |= given | sets.get(row["id"], {})
            line["clarified_from"] = row.get("clarified_from")
    ''')]
    import re
    for old,new in reps:
        a=s.index('<<<<<<< HEAD\n'+old)
        e=s.index('>>>>>>> bf5e8d32',a); e=s.index('\n',e)+1
        s=s[:a]+new+s[e:]
    open(p,'w').write(s)
    EOF
    grep -n 'restates, null' scripts/factory_records.py; sed -n 4440,4520p scripts/sdlc.py
Exit: 0
Output:
        a name) indented beneath; then its how-to-check words on a line of their own when it has
        them."""
        words = line["words"].splitlines() or [""]
        first, *more = [line["name"], *words] if line.get("name") else words
    =======
        the first line of its words, then what it names, its condition and any pointer, each only
        when it has one; each further line of the words indented beneath; then, for a clarified line,
        the person's own words (497 R8), and its how-to-check words, each on lines of their own when
        it has them."""
        first, *more = line["words"].splitlines() or [""]
    >>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
        rank = f"  #{line['rank']}" if line.get("rank") is not None else ""
        names = f"  · names {', '.join(line['names'])}" if line["names"] else ""
        until = f"  · until {line['until']}" if line["until"] else ""
        points = "".join(f"  → {p}" for p in line["points"])
        stale = "  (stale: its change is gone: instruct --close it)" if line["stale"] else ""
        out = [f"    {line['id']}{rank}  {first}{names}{until}{points}{stale}"]
        out += [f"        {m}" for m in more]
        for key, label in (("clarified_from", "clarified from"), ("check", "how to check")):
            if line.get(key):

### Call 9

Command:
    sed -n 4520,4535p scripts/sdlc.py; git show bf5e8d32 -- scripts/sdlc.py | grep -n 'clarified' | head -20
Exit: 0
Output:
    def machine_use(home: Path, trunk: str | None = None) -> dict:
        """The machine's pool as the board's band shows it (359 R7): `slots`, the pool's size from the
        base branch's `[machine]` (`_machine_at()`); `used`, the slots the live holds take, and
        `by_kind`, those slots by kind of step, and `by_admission`, by how each was admitted (`fit`
        or `weight`, 366 R13; a hold with no `admitted` is an older writer's, by weight); and
        `reading`, the last memory reading, with the CPU figures read beside it (449) and memory
        wanted and has, its parts and whether the kernel said critical (464)
        (`factory_records.read_reading()`), or None; and `rules`, the note for a `claude` newer than
        the one whose Bash rule matching was rechecked, as the newest per-command session recorded it
        (`factory_records.seen_note()`, 425), or None. Read-only: each hold's lock is opened read-only
    7:    A direction to a running change is recorded only in the person's exact words: the build skill's *Words for a running change* says to write them "as they gave them … never write words they didn't give, and never add your own reading of
    13:    - The board's page doesn't render `clarified_from`. Only `/state.json` and `status` carry it. The spec chose this and the board docstring says so.
    14:    - In round 2 the reviewers read the code, the docs and the tests but did not run `checks.md` themselves. The gate and the clarified-tell tests ran green.
    30:+    `open_names` nor closed on `trunk`), `rank` and `check` (485) and `clarified_from`, the
    31:+    person's own words a clarified line restates or null (497), ranked lines first, read through
    43:+            "clarified_from")  # fmt: skip
    53:+    when it has one; each further line of the words indented beneath; then, for a clarified line,
    66:+    for key, label in (("clarified_from", "clarified from"), ("check", "how to check")):

### Call 10

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    reps=[('''    `open_names` nor closed on `trunk`), `rank` and `check` (485) and `name` (494), ranked lines
        first, read through `factory_records.py`'s copies; and the problems of reading it. Read-only:
        no lock is opened and nothing is written. Empty outside git or with no ledger."""
    ''','''    `open_names` nor closed on `trunk`), `rank` and `check` (485), `name` (494) and
        `clarified_from`, the person's own words a clarified line restates or null (497), ranked lines
        first, read through `factory_records.py`'s copies; and the problems of reading it. Read-only:
        no lock is opened and nothing is written. Empty outside git or with no ledger."""
    '''),('''    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check", "name")
    ''','''    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check", "name",
                "clarified_from")  # fmt: skip
    '''),('''    its name (494), or with none the first line of its words, then what it names, its condition
        and any pointer, each only when it has one; each further line of the words (every line, under
        a name) indented beneath; then its how-to-check words on a line of their own when it has
        them."""
    ''','''    its name (494), or with none the first line of its words, then what it names, its condition
        and any pointer, each only when it has one; each further line of the words (every line, under
        a name) indented beneath; then, for a clarified line, the person's own words (497 R8), and its
        how-to-check words, each on lines of their own when it has them."""
    ''')]
    for old,new in reps:
        a=s.index('<<<<<<< HEAD\n'+old)
        e=s.index('>>>>>>> bf5e8d32',a); e=s.index('\n',e)+1
        s=s[:a]+new+s[e:]
    open(p,'w').write(s)
    EOF
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' scripts/sdlc.py; sed -n 2050,2085p tests/test_modules.py
Exit: 0
Output:
            {"kind": "set", "id": "S1", "at": "c", "by": "person", "name": None},
    =======
        # 497 R7: `clarified_from` as text, null or absent reads; any other value is a problem.
        "".join(json.dumps(r) + "\n" for r in [
            {"kind": "line", "id": "S1", "at": "a", "by": "person", "words": "land 8 first",
             "names": ["8"], "until": None, "points": [], "rank": 1, "check": None,
             "clarified_from": "that one first\n  like I said"},
            {"kind": "line", "id": "S2", "at": "a", "by": "person", "words": "x", "names": [],
             "until": None, "points": [], "rank": None, "check": None, "clarified_from": None},
            {"kind": "line", "id": "S3", "at": "a", "by": "person", "words": "y", "names": [],
             "until": "said", "points": []},
            {"kind": "line", "id": "S4", "at": "a", "by": "person", "words": "z", "names": [],
             "until": None, "points": [], "clarified_from": 3},
            {"kind": "line", "id": "S5", "at": "a", "by": "person", "words": "z", "names": [],
             "until": None, "points": [], "clarified_from": ["said"]},
            {"kind": "set", "id": "S1", "at": "b", "by": "person", "rank": 2},
    >>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
        ]),
        # 485 R8: a ledger with no ranks keeps its order; one of `set` rows alone lists nothing.
        "".join(json.dumps(r) + "\n" for r in [

### Call 11

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    a=s.index('<<<<<<< HEAD\n'); m=s.index('=======\n',a); e=s.index('>>>>>>> bf5e8d32',m); e2=s.index('\n',e)+1
    s=s[:a]+s[a+13:m]+'    ]),\n'+s[m+8:e]+s[e2:]
    open(p,'w').write(s)
    EOF
    sed -n 2053,2058p tests/test_modules.py; sed -n 175,245p tests/test_status.py
Exit: 0
Output:
        with ledger.open("a", encoding="utf-8", newline="\n") as f:
            f.write("".join(json.dumps(r) + "\n" for r in rows))
        out = _status(root, capsys, monkeypatch)
        lines = out.split("■ Your instructions: 4", 1)[1].split("\n■ ", 1)[0].splitlines()
        at = lines.index("    S6  #1  land 008 first")
        assert lines[at + 1 : at + 5] == [
            "        then the rest",
            "        clarified from: that one first",
            "        like I said",
            "        how to check: count the open changes",
        ], lines
        s1 = next(ln for ln in lines if ln.startswith("    S1  "))
        assert s1 == "    S1  land 008 alone first  · names 008  · until said  → after:2026-12-18-3"
        assert sum("clarified from" in ln for ln in lines) == 1, lines
    >>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)


    AT = "2026-12-20T04:41:00+00:00"
    TAIL = {"stdout": ["set up", "<b>bold</b>  spaced", "SDLC-OWED: ./admin.sh 291"],
            "stderr": ["warned", '{"run": "./admin.sh 291"}']}  # fmt: skip

### Call 12

Command:
    python3 - <<'EOF'
    p='tests/test_status.py'
    s=open(p).read()
    a=s.index('<<<<<<< HEAD\n'); m=s.index('=======\n',a); e=s.index('>>>>>>> bf5e8d32',m); e2=s.index('\n',e)+1
    s=s[:a]+s[a+13:m]+'\n\n'+s[m+8:e]+s[e2:]
    open(p,'w').write(s)
    EOF
    sed -n 275,370p tests/test_supervisor.py; sed -n 505,520p tests/test_supervisor.py
Exit: 0
Output:
        assert _rows(root)[-1]["clarified_from"] is None and not path.exists()
    >>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)


        assert _run(capsys, factory.cmd_instruct_close, tree, "S1")[0] == 0
        path = _ledger(root)
        (factory._slot_dir(root) / factory.SUPERVISOR_LOCK).unlink()
        before, mtime = path.read_bytes(), path.stat().st_mtime_ns
        code, out = _run(capsys, factory.cmd_instruct_list, tree)
        assert code == 0, out
        (line,) = out["instructions"]
        assert set(line) == {"id", "at", "words", "names", "until", "points", "stale", "rank",
    <<<<<<< HEAD
                             "check", "name"}, line  # fmt: skip
    =======
                             "check", "clarified_from"}, line  # fmt: skip
    >>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
        assert (
            line["id"] == "S2" and line["words"] == WORDS and line["points"] == ["after:2026-12-18-3"]
        )

### Call 13

Command:
    python3 - <<'EOF'
    p='tests/test_supervisor.py'
    s=open(p).read()
    a=s.index('<<<<<<< HEAD\n# ----'); m=s.index('=======\n',a); e=s.index('>>>>>>> bf5e8d32',m); e2=s.index('\n',e)+1
    s=s[:a]+s[a+13:m]+'\n\n'+s[m+8:e]+s[e2:]
    a=s.index('<<<<<<< HEAD\n'); e=s.index('>>>>>>> bf5e8d32',a); e2=s.index('\n',e)+1
    s=s[:a]+'''                         "check", "name", "clarified_from"}, line  # fmt: skip
    '''+s[e2:]
    open(p,'w').write(s)
    EOF
    grep -n 'def _instruct\b' -A22 tests/test_supervisor.py; grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/scripts/factory.py
Exit: 0
Output:
    7724:=======
    7729:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    7751:<<<<<<< HEAD
    7755:=======
    7760:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    7777:<<<<<<< HEAD
    7780:=======
    7783:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    7825:<<<<<<< HEAD
    7827:=======
    7830:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    7965:<<<<<<< HEAD
    7971:=======
    7979:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    8003:<<<<<<< HEAD
    8005:=======
    8007:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    8012:<<<<<<< HEAD
    8016:=======
    8020:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)

### Call 14

Command:
    sed -n 7660,7840p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return [], [f"couldn't read {SUPERVISOR_LEDGER}: {e}"]
        rows, problems = read_instructions(text)
        base = base or _base(root)
        closed = list(closes(root, base)[0]) if base else []
    <<<<<<< HEAD
        keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check", "name")
    =======
        keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check",
                "clarified_from")  # fmt: skip
    >>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
        lines = [
            {k: s[k] for k in keys}
            for s in instruction_state(rows, closed, _open_names(root))
            if s["open"]
        ]
        return lines, [f"{SUPERVISOR_LEDGER}: {p}" for p in problems]


    def instructions_naming(lines: list[dict], change: str | None, ids: list[str] = ()) -> list[dict]:
        """The lines of `lines` naming change folder `change` (by `names_change()`) or any of `ids`."""

### Call 15

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    def rep(old,new,keep_head=False):
        global s
        a=s.index('<<<<<<< HEAD\n'+old)
        e=s.index('>>>>>>> bf5e8d32',a); e=s.index('\n',e)+1
        s=s[:a]+new+s[e:]
    rep('# And the short name','''# And the short name the supervisor drafted and showed the person, one line, beside them (494).
    INSTRUCTION_NAME_FILE = Path(".sdlc") / "reports" / "instruction-name.md"
    # And the person's own words, when `INSTRUCTION_FILE` holds a text they approved as shown (497 R6).
    INSTRUCTION_FROM_FILE = Path(".sdlc") / "reports" / "instruction-from.md"
    ''')
    rep('    nor null, or whose `check` or `name`','''    nor null, or whose `check` or `name` is neither text nor null (485 R9, 494), or a `line` row
        whose `clarified_from` is neither text, null nor absent (497 R7). Pure."""
    ''')
    rep('        ) or kind == "set" and not {"rank"','''            and (row.get("clarified_from") is None or isinstance(row["clarified_from"], str))
            ) or kind == "set" and not {"rank", "check", "name"} & set(row) or not (
                _rank_ok(row.get("rank"))
                and all(row.get(k) is None or isinstance(row[k], str) for k in ("check", "name"))
    ''')
    rep('    """Each `line` row with its state','''    """Each `line` row with its state: `rank`, `check` and `name` (494), as the line gave them and
        each `set` row since changed them, in file order, the latest winning per field (a `set` row
        naming no line changes nothing); `clarified_from`, the person's own words a clarified line
        restates, null when it has none (497 R7); `open`, `why` (`said` for a `close` row, `landed` once its
    ''')
    rep('        given = {k: row.get(k)','''        given = {k: row.get(k) for k in ("rank", "check", "name")}
            line |= given | sets.get(row["id"], {})
            line["clarified_from"] = row.get("clarified_from")
    ''')
    rep('    keys = ("id"','''    keys = ("id", "at", "words", "names", "until", "points", "stale", "rank", "check", "name",
                "clarified_from")  # fmt: skip
    ''')
    open(p,'w').write(s)
    EOF
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/scripts/factory.py
Exit: 0
Output:
    7938:<<<<<<< HEAD
    7944:=======
    7952:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    7976:<<<<<<< HEAD
    7978:=======
    7980:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)
    7985:<<<<<<< HEAD
    7989:=======
    7993:>>>>>>> bf5e8d32 (The supervisor may word a direction more clearly, for the person to approve)

### Call 16

Command:
    sed -n 7880,8060p plugins/factory/scripts/factory.py
Exit: 0
Output:
        (`AGENT_SESSION_ENV`) nothing. Else a line telling the session to read `orienting.md` again,
        by its path in the running plugin; then, inside git, the open lines in rank order, or that
        none is open, and any problem reading the ledger. Writes nothing, opens no lock, and exits 0
        whatever it meets."""
        if os.environ.get(AGENT_SESSION_ENV):
            return 0
        out = [f"After a context summary, read {(PROMPTS_DIR / 'orienting.md').as_posix()} again."]
        try:
            if _slot_dir(root) is not None:
                lines, problems = open_instructions(root)
                out.append("Your open instructions, ranked first:" if lines else
                           "No open instructions.")  # fmt: skip
                for line in lines:
                    rank = f" #{line['rank']}" if line["rank"] is not None else ""
                    out.append(f"- {line['id']}{rank}: {line['words']}")
                out += [f"- problem: {p}" for p in problems]
        except Exception as e:  # noqa: BLE001 - a hook never fails the session it starts
            out.append(f"- problem: couldn't read the supervisor ledger: {e}")
        with suppress(OSError, ValueError):
            print("\n".join(out))

### Call 17

Command:
    python3 - <<'EOF'
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    def rep(old,new):
        global s
        a=s.index('<<<<<<< HEAD\n'+old)
        e=s.index('>>>>>>> bf5e8d32',a); e=s.index('\n',e)+1
        s=s[:a]+new+s[e:]
    rep('    (485 R4), and the short name','''    (485 R4), and the short name from `INSTRUCTION_NAME_FILE` the same way (494). With `clarified`
        (497 R6), the words are a text the person approved as shown, and their own words, from
        `INSTRUCTION_FROM_FILE` and read the same way, go in `clarified_from` (null without it). Then
        remove the files; its output gives the `id`, `words`, `rank`, `check`, `name`, `clarified_from`
        and `names`. Refused, writing nothing and leaving every file, inside an agent's session
        (`AGENT_SESSION_ENV`), with no words, a name that is no id, a rank that is none (485 R3) or a
        from-file that doesn't match `clarified` (`_instruction_from()`). The person's own write: it
        holds, starts and commits nothing."""
    ''')
    rep('           "rank": ranked, "check": check or None, "name"','''           "rank": ranked, "check": check or None, "name": name or None,
               "clarified_from": said}  # fmt: skip
    ''')
    rep('    _remove_read(root, INSTRUCTION_FILE, INSTRUCTION_CHECK_FILE, INSTRUCTION_NAME_FILE)','''    _remove_read(root, INSTRUCTION_FILE, INSTRUCTION_CHECK_FILE, INSTRUCTION_NAME_FILE,
                     INSTRUCTION_FROM_FILE)
        return emit({"id": row["id"], "words": words, "rank": ranked, "check": check or None,
                     "name": name or None, "clarified_from": said, "names": named,
                     "refusals": []})  # fmt: skip
    ''')
    open(p,'w').write(s)
    EOF
    grep -rn -E '^(<<<<<<<|=======|>>>>>>>)' docs plugins scripts tests | head; uv run --quiet --group dev ruff check . 2>&1 | tail -15; uv run --quiet --group dev ruff format --check . 2>&1 | tail
Exit: 0
Output:
    4496 |     stale = "  (stale: its change is gone: instruct --close it)" if line["stale"] else ""
    4497 |     out = [f"    {line['id']}{rank}  {first}{names}{until}{points}{stale}"]
    4498 |     out += [f"        {m}" for m in more]
         |                                     ^^^^
    4499 |     for key, label in (("clarified_from", "clarified from"), ("check", "how to check")):
    4500 |         if line.get(key):
         |

    Found 4 errors.
    7974 |         return emit({"refusals": [f"the supervisor ledger couldn't take the line: {e}"]}, 1)
         -     _remove_read(root, INSTRUCTION_FILE, INSTRUCTION_CHECK_FILE, INSTRUCTION_NAME_FILE,
         -                  INSTRUCTION_FROM_FILE)
    7975 +     _remove_read(
    7976 +         root, INSTRUCTION_FILE, INSTRUCTION_CHECK_FILE, INSTRUCTION_NAME_FILE, INSTRUCTION_FROM_FILE
    7977 +     )
    7978 |     return emit({"id": row["id"], "words": words, "rank": ranked, "check": check or None,
         |

    1 file would be reformatted, 459 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 18

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    old='''    how-to-check words, each on lines of their own when it has them."""
    '''
    assert s.count(old)==1
    s=s.replace(old,old+'''    words = line["words"].splitlines() or [""]
        first, *more = [line["name"], *words] if line.get("name") else words
    ''')
    open(p,'w').write(s)
    EOF
    uv run --quiet --group dev ruff format plugins/factory/scripts/factory.py; uv run --quiet --group dev ruff check . 2>&1 | tail -20
Exit: 0
Output:
    7740 |     naming no line changes nothing); `clarified_from`, the person's own words a clarified line
    7741 |     restates, null when it has none (497 R7); `open`, `why` (`said` for a `close` row, `landed` once its
         |                                                                                                     ^^^^
    7742 |     `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an open
    7743 |     `lands:` line whose change is neither closed nor among `open_names` (with `open_names` given).
         |

    E501 Line too long (104 > 100)
       --> scripts/factory_records.py:495:101
        |
    493 |     each `set` row since changed them, in file order, the latest winning per field (a `set` row
    494 |     naming no line changes nothing); `clarified_from`, the person's own words a clarified line
    495 |     restates, null when it has none (497 R7); `open`, `why` (`said` for a `close` row, `landed` once its
        |                                                                                                     ^^^^
    496 |     `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an open
    497 |     `lands:` line whose change is neither closed nor among `open_names` (with `open_names` given).
        |

    Found 2 errors.
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 19

Command:
    python3 - <<'EOF'
    for p in ('plugins/factory/scripts/factory.py','scripts/factory_records.py'):
        s=open(p).read()
        old="restates, null when it has none (497 R7); `open`, `why` (`said` for a `close` row, `landed` once its\n    `lands:<NNN>`"
        assert old in s
        s=s.replace(old,"restates, null when it has none (497 R7); `open`, `why` (`said` for a `close` row, `landed`\n    once its `lands:<NNN>`")
        open(p,'w').write(s)
    EOF
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . | tail -3
Exit: 1
Output:
    7740 |     naming no line changes nothing); `clarified_from`, the person's own words a clarified line
    7741 |     restates, null when it has none (497 R7); `open`, `why` (`said` for a `close` row, `landed`
    7742 |     once its `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an open
         |                                                                                                     ^^^
    7743 |     `lands:` line whose change is neither closed nor among `open_names` (with `open_names` given).
    7744 |     The ranked lines first, by rank then by the number of `S<n>`, then the unranked by `S<n>` (485
         |

    E501 Line too long (103 > 100)
       --> scripts/factory_records.py:496:101
        |
    494 |     naming no line changes nothing); `clarified_from`, the person's own words a clarified line
    495 |     restates, null when it has none (497 R7); `open`, `why` (`said` for a `close` row, `landed`
    496 |     once its `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an open
        |                                                                                                     ^^^
    497 |     `lands:` line whose change is neither closed nor among `open_names` (with `open_names` given).
    498 |     The ranked lines first, by rank then by the number of `S<n>`, then the unranked by `S<n>` (485
        |

    Found 2 errors.

### Call 20

Command:
    python3 - <<'EOF'
    for p in ('plugins/factory/scripts/factory.py','scripts/factory_records.py'):
        s=open(p).read()
        old="    once its `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an open\n    `lands:` line whose"
        assert old in s
        s=s.replace(old,"    once its `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an\n    open `lands:` line whose")
        open(p,'w').write(s)
    EOF
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check . | tail -3; export SDLC_CPUS=2; uv run --group dev pytest -q -n 2 tests/test_supervisor.py tests/test_status.py tests/test_modules.py 2>&1 | tail -15
Exit: 0
Output:
       --> scripts/factory_records.py:497:101
        |
    495 |     restates, null when it has none (497 R7); `open`, `why` (`said` for a `close` row, `landed`
    496 |     once its `lands:<NNN>` change is among `closed_names`, else None), `closed_at` and `stale`, an
    497 |     open `lands:` line whose change is neither closed nor among `open_names` (with `open_names` given).
        |                                                                                                     ^^^
    498 |     The ranked lines first, by rank then by the number of `S<n>`, then the unranked by `S<n>` (485
    499 |     R8). A copy of `factory.py`'s, pinned: the caller reads the closed and open changes."""
        |

    Found 2 errors.
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 28%]
    ........................................................................ [ 57%]
    ........................................................................ [ 86%]
    ..................................                                       [100%]
    250 passed in 20.48s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 21

Command:
    python3 - <<'EOF'
    for p in ('plugins/factory/scripts/factory.py','scripts/factory_records.py'):
        s=open(p).read()
        old="an\n    open `lands:` line whose change is neither closed nor among `open_names` (with `open_names` given).\n"
        assert old in s
        s=s.replace(old,"an\n    open `lands:` line whose change is neither closed nor among `open_names` (with `open_names`\n    given).\n")
        open(p,'w').write(s)
    EOF
    uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    460 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 22

Command:
    export SDLC_CPUS=2; uv run --group dev pytest -q -n 2 tests/test_supervisor.py tests/test_status.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py 2>&1 | tail -8
Exit: 0
Output:
    ........................................................................ [ 51%]
    ........................................................................ [ 60%]
    ........................................................................ [ 68%]
    ........................................................................ [ 77%]
    ........................................................................ [ 86%]
    ........................................................................ [ 94%]
    .............................................                            [100%]
    837 passed in 21.60s

