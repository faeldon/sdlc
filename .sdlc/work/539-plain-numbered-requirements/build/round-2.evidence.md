# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c995a0c3-e111-48d5-9604-376a1fe75f15
Task: rework

### Call 1

Command:
    cat .sdlc/work/539-plain-numbered-requirements/reviews/round-1/verified.md; ls .sdlc/work/539-plain-numbered-requirements; python3 -c "
    import sys; sys.path.insert(0,'scripts'); import metrics
    for w in ('R1) does.','R1 (saving) does.','R1. Then.'):
        print(w, metrics.requirements('## Requirements\n\n1. One.\n2. Two as\n   '+w+'\n3. Three.\n'))"
    grep -n "def test_a_plain_list_reads" -A75 tests/test_factory_loop.py
Exit: 75
Output:
    539-plain-numbered-requirements: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 2

Command:
    cat .sdlc/work/539-plain-numbered-requirements/reviews/round-1/verified.md; ls .sdlc/work/539-plain-numbered-requirements; grep -n "def test_a_plain_list_reads" -A75 tests/test_factory_loop.py
Exit: 0
Output:
    3013-@pytest.mark.portable
    3014-def test_drop_keeps_a_plain_number() -> None:
    3015-    """539: a dropped item keeps its `<n>.` before its struck words, and reads as dropped."""
    3016-    out = factory.rewrite_spec(PLAIN_SPEC, "R2", "drop", None, "D1")
    3017-    assert out == _plain(DROPPED_SPEC)
    3018-    assert [x["dropped"] for x in factory.requirement_items(out)] == [False, True, False]
    3019-
    3020-
    3021-@pytest.mark.portable
    3022-def test_verdicts_reads_past_a_change_on_a_plain_list(tmp_path, capsys) -> None:
    3023-    """539: `change R2 to:` on a plain-numbered spec names `rewrite`, which makes it, and the run
    3024-    goes on: no stop to edit spec.md by hand."""
    3025-    root = _amend_run(tmp_path, CHANGE_LINE, PLAIN_SPEC)
    3026-    out = _verdicts(root, capsys)
    3027-    want = {"decision": "D1", "requirement": "R2", "kind": "change", "words": CHANGE_WORDS}
    3028-    assert (out["next"], out["rewriting"]) == ("rewrite", want), out
    3029-    assert _rewrite(root, capsys)[0] == 0
    3030-    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    3031-    assert spec.read_bytes() == _plain(CHANGED_SPEC).encode("utf-8")
    3032-    assert _verdicts(root, capsys)["next"] == "review"

### Call 3

Command:
    python3 -c "
    import sys; sys.path.insert(0,'scripts'); import metrics
    for w in ('R1) does.','R1 (saving) does.','R1. Then.'):
        print(w, metrics.requirements('## Requirements\n\n1. One.\n2. Two as\n   '+w+'\n3. Three.\n'))"
Exit: 1
Output:
    Traceback (most recent call last):
      File "<string>", line 2, in <module>
      File "<path-to-clone>/.claude/worktrees/539-plain-numbered-requirements/scripts/metrics.py", line 287, in <module>
        TOKEN_KEYS = <redacted>, ("in", "cache_create", "cache_read", "out"), strict=True))
    TypeError: zip() takes no keyword arguments

### Call 4

Command:
    python3 - <<'E'
    p='tests/test_factory_loop.py'; s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    r('''    [("R1. ", ["R1"]), ("3. R3. ", ["R3"]), ("- **R1.** ", ["R1"]), ("R1: ", []),
         ("**R1** ", []), ("- R1 (nit a). ", [])],
    ''','''    [("R1. ", ["R1"]), ("  R1. ", ["R1"]), ("3. R3. ", ["R3"]), ("- **R1.** ", ["R1"]),
         ("R1: ", []), ("  R1: ", []), ("3. R3: ", []), ("**R1** ", []), ("- R1 (nit a). ", [])],
    ''')
    r('''@pytest.mark.portable
    def test_move_keeps_a_plain_number() -> None:''','''@pytest.mark.portable
    @pytest.mark.parametrize("said", ["R1) does.", "R1 (saving) does.", "R1: it does.", "R1. Then."])
    def test_a_wrapped_line_opening_with_an_id_is_its_items_own(said) -> None:
        """539: an indented line under a plain item is its text whatever id it opens with, so it never
        decides how the section reads or cuts its item short, and each edit takes it along."""
        spec = PLAIN_SPEC.replace("  judged by eye at 375 pixels wide.\\n", f"  judged as\\n   {said}\\n")
        items = factory.requirement_items(spec)
        text = f"The drafts list reads well on a phone, judged as {said}"
        assert [x["id"] for x in items] == ["R1", "R2", "R3"], items
        assert items[1]["text"] == text
        moved = _plain(MOVED_SPEC).replace("judged by eye at 375 pixels wide.", f"judged as {said}")
        assert factory.move_spec(spec, "R2", "D1") == moved
        assert factory.rewrite_spec(spec, "R2", "change", CHANGE_WORDS, "D1") == _plain(CHANGED_SPEC)


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "words, kept",
        [
            ("R2 (the list) reads well.", None),
            ("**R2 (the list)** reads well.", None),
            ("R1 (save) also keeps the date.", None),
            ("**R2: the list** reads well.", None),
            ("R2** reads well.", None),
            ("R2.5 is the least ratio.", None),
            ("R2) The list reads well.", "The list reads well."),
            ("R2.The list reads well.", "The list reads well."),
            ("R2. **R2**: The list reads well.", "The list reads well."),
        ],
    )
    def test_no_words_an_edit_writes_unread_a_plain_list(words, kept) -> None:
        """539: whatever id the person's words open with, a changed and an added item leave every item
        read under its own number, the words whole but for a bare id that only labels them."""
        kept = kept or words
        changed = factory.rewrite_spec(PLAIN_SPEC, "R2", "change", words, "D1")
        items = factory.requirement_items(changed)
        assert [x["id"] for x in items] == ["R1", "R2", "R3"], changed
        assert items[1]["text"] == f"{kept} (changed by D1)"
        added, ident = factory.amend_spec(PLAIN_SPEC, words, "D1")
        items = factory.requirement_items(added)
        assert ident == "R4" and [x["id"] for x in items] == ["R1", "R2", "R3", "R4"], added
        assert items[3]["text"] == f"{kept} (added by D1)"


    @pytest.mark.portable
    def test_move_keeps_a_plain_number() -> None:''')
    r('''in out[0], out


    @pytest.mark.portable
    @pytest.mark.parametrize("ident", ["",''','''in out[0], out
        # An id a plain item's words cite is no requirement of this spec, so it counts for nothing.
        cited = PLAIN_SPEC.replace("  judged by eye", "  as\\n  R30 says, judged by eye")
        assert factory.amend_spec(cited, AMEND_WORDS, "D1")[1] == "R4"


    @pytest.mark.portable
    @pytest.mark.parametrize("ident", ["",''')
    open(p,'w',encoding='utf-8').write(s)
    E
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py -k "plain or wrapped" 2>&1 | grep -E "^E  +(Asser|assert|Type|Name)|^FAILED|passed|failed|slots" | cut -c1-170
Exit: 0
Output:
    E       assert ['R2'] == ['R1', 'R2', 'R3']
    E       AssertionError: ---
    E       assert [] == ['R1', 'R2', 'R3']
    E       AssertionError: ---
    E       assert [] == ['R1', 'R2', 'R3']
    E       AssertionError: assert 'R31' == 'R4'
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1) does.]
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1: it does.]
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1 (saving) does.]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R1 (save) also keeps the date.-None]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2 (the list) reads well.-None]
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1. Then.]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[**R2: the list** reads well.-None]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[**R2 (the list)** reads well.-None]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2.5 is the least ratio.-None]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2.The list reads well.-The list reads well.]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2** reads well.-None]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2. **R2**: The list reads well.-The list reads well.]
    FAILED tests/test_factory_loop.py::test_amend_adds_a_plain_number_to_a_plain_list
    13 failed, 19 passed in 1.13s

### Call 5

Command:
    python3 - <<'E'
    p='plugins/factory/scripts/factory.py'; s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    r('''# An `R<n>` item in any shape (`REQ_ID_RE`'s, but never prose that opens `R3 says`): a section
    # holding one is never read as plain.
    REQ_SHAPE_RE = re.compile(r"^\\s*(?:\\d+\\.\\s+|[-*]\\s+)?(?:\\*\\*)?R\\d+(?:[.:)]|\\*\\*|\\s+\\()")
    ''','''# An id that only labels what follows it: `R3.`, `R3:`, `R3)`, or bold and closed, `**R3**`. It is
    # what makes a `<n>.` line an `R<n>` item, and what `_plain_words()` takes off an edit's words, so no
    # words an edit writes on such a line can make it one.
    REQ_LABEL = r"(?:\\*\\*R\\d+[.:)]?\\*\\*|R\\d+[.:)])(?!\\d)"
    # An `R<n>` item in any shape (`REQ_ID_RE`'s, but never prose that opens `R3 says`), its line not
    # indented unless a list marker opens it: a section holding one is never plain (`_plain_section()`).
    REQ_SHAPE_RE = re.compile(
        rf"^(?:\\s*\\d+\\.\\s+{REQ_LABEL}|(?:\\s*[-*]\\s+)?(?:\\*\\*)?R\\d+(?:[.:)]|\\*\\*|\\s+\\())"
    )
    # A line that starts another item of a plain section, where an indented `R<n>.` is wrapped prose.
    PLAIN_START_RE = re.compile(r"^\\s*(?:\\d+\\.\\s|[-*]\\s)")
    ''')
    r('''(`REQ_ID_RE`, every shape, so a nit's `**R21**` counts too), its prefix the last item's
        with the id changed (its list marker and bold kept), or `<k>.` on a plain-numbered spec, whose
        items count too (539), on its own line right after the last item's block (the item and any
        lines straight after it, up to a blank line or a heading, so its sub-bullets stay its own).
    ''','''(`REQ_ID_RE`, every shape, so a nit's `**R21**` counts too), its prefix the last item's
        with the id changed (its list marker and bold kept), or on a plain-numbered spec `<k>.`, one
        past the highest item (539), on its own line right after the last item's block (the item and
        any lines straight after it, up to a blank line or a heading, so its sub-bullets stay its own).
    ''')
    r('''    ids = [int(m.group(1)) for x in lines[head + 1 : end] if (m := REQ_ID_RE.match(x))]
        k = 1 + max([*ids, *(int(x["id"][1:]) for x in items)])
        if last["plain"]:
            prefix, words = f"{k}.", _plain_words(words)
        else:
    ''','''    if last["plain"]:
            k = 1 + max(int(x["id"][1:]) for x in items)
            prefix, words = f"{k}.", _plain_words(words)
        else:
            k = 1 + max(int(m.group(1)) for x in lines[head + 1 : end] if (m := REQ_ID_RE.match(x)))
    ''')
    r('''without the id they open with (`R<n>.`,
        `R<n>:`, `**R<n>**`), which would make the list read as an `R<n>` one, its other items gone
        (539)."""
        return re.sub(r"^(?:\\*\\*R\\d+[.:)]?\\*\\*[.:)]?|R\\d+[.:)])\\s+", "", words)
    ''','''without any label they open with
        (`REQ_LABEL`), which would make the list read as an `R<n>` one, its other items gone (539).
        An id that is part of the sentence (`R2 (the list) reads`) stays."""
        return re.sub(rf"^(?:{REQ_LABEL}[.:)]?\\s*)+", "", words)


    def _plain_section(section: list[str]) -> bool:
        """Whether a `## Requirements` section is plain-numbered (539): it has a top-level `<n>.` item
        and no `R<n>` item (`REQ_SHAPE_RE`). An indented line that opens with an id and no list marker
        is an item only before the first `<n>.` one; after it, it is an item's own wrapped text."""
        first = next((i for i, x in enumerate(section) if REQ_PLAIN_RE.match(x)), None)
        return first is not None and not any(
            REQ_SHAPE_RE.match(x.lstrip() if i < first else x) for i, x in enumerate(section)
        )
    ''')
    r('''another item, or a heading of any level. In a section with no `R<n>` item in any shape
        (`REQ_SHAPE_RE`), each top-level `<n>.` item is `R<n>`, its prefix `<n>.` and `plain` true
        (539), as `metrics.requirements()` reads it."""''','''another item, or a heading of any level. In a plain-numbered section (`_plain_section()`),
        each top-level `<n>.` item is `R<n>`, its prefix `<n>.` and `plain` true (539)."""''')
    r('''    plain = not any(REQ_SHAPE_RE.match(x) for x in lines[start + 1 : end])
    ''','''    plain = _plain_section(lines[start + 1 : end])
        item_re, start_re = (REQ_PLAIN_RE, PLAIN_START_RE) if plain else (REQ_ITEM_RE, ITEM_START_RE)
    ''')
    r('''(REQ_PLAIN_RE if plain else REQ_ITEM_RE).match(lines[i]''','''item_re.match(lines[i]''')
    r('''not (ITEM_START_RE.match(lines[j])''','''not (start_re.match(lines[j])''')
    open(p,'w',encoding='utf-8').write(s)
    p='.sdlc/work/539-plain-numbered-requirements/plan.md'; s=open(p,encoding='utf-8').read()
    a=s.index('- **When a section is plain.**'); b=s.index('- **Where a rewritten block ends.**')
    s=s[:a]+'''- **When a section is plain.** `REQ_ITEM_RE` misses `R1:` and `**R1**`, shapes a spec may hold
      beside a plain sub-list. The constraint says any `R<n>` item keeps today's reading, so the plain
      reading also needs no line shaped as such an id (`REQ_SHAPE_RE`, `_plain_section()`). Prose that
      opens with an id is no item: a line opening `R3 says`, a `<n>.` item opening `R3 (the list)`, and
      an indented line under a plain item, whatever id it opens with.
    '''+s[b:]
    a=s.index('- **Words that carry an id.**'); b=s.index('## Work order')
    s=s[:a]+'''- **Words that carry an id.** An answer `change R2 to: R2. …` would put an `R2.` in a plain list,
      and every other item would vanish at the next reading. `REQ_LABEL` is both what makes a `<n>.`
      line an `R<n>` item and what an edit takes off the words, so none it writes can do that.

    '''+s[b:]
    open(p,'w',encoding='utf-8').write(s)
    E
    uv run --group dev ruff format plugins/factory/scripts/factory.py; uv run --group dev ruff check .
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py 2>&1 | grep -E "^E  +|^FAILED|passed|failed|slots" | cut -c1-170
Exit: 0
Output:
    1 file left unchanged
    E501 Line too long (101 > 100)
       --> plugins/factory/scripts/factory.py:490:101
        |
    488 | REQ_PLAIN_RE = re.compile(r"^((\d+)\.)\s+(.*)$")
    489 | # An id that only labels what follows it: `R3.`, `R3:`, `R3)`, or bold and closed, `**R3**`. It is
    490 | # what makes a `<n>.` line an `R<n>` item, and what `_plain_words()` takes off an edit's words, so no
        |                                                                                                     ^
    491 | # words an edit writes on such a line can make it one.
    492 | REQ_LABEL = r"(?:\*\*R\d+[.:)]?\*\*|R\d+[.:)])(?!\d)"
        |

    Found 1 error.
    240 passed in 14.75s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 6

Command:
    uv run --group dev python -c "
    import sys; sys.path.insert(0,'scripts'); import metrics
    for w in ('R1) does.','R1 (saving) does.','R1. Then.'):
        print(w, metrics.requirements('## Requirements\n\n1. One.\n2. Two as\n   '+w+'\n3. Three.\n'))"; grep -n "REQ_LABEL\|start_re\|_plain_section(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    R1) does. {'R1': 'R1) does.'}
    R1 (saving) does. {'R1': '1. One.', 'R2': '2. Two as R1 (saving) does.', 'R3': '3. Three.'}
    R1. Then. {'R1': 'R1. Then.'}
    492:REQ_LABEL = r"(?:\*\*R\d+[.:)]?\*\*|R\d+[.:)])(?!\d)"
    494:# indented unless a list marker opens it: a section holding one is never plain (`_plain_section()`).
    496:    rf"^(?:\s*\d+\.\s+{REQ_LABEL}|(?:\s*[-*]\s+)?(?:\*\*)?R\d+(?:[.:)]|\*\*|\s+\())"
    2329:def start_reask(root: Path, ident: str) -> dict | None:
    2688:    if building and (reask := start_reask(root, ident)):
    3422:    (`REQ_LABEL`), which would make the list read as an `R<n>` one, its other items gone (539).
    3424:    return re.sub(rf"^(?:{REQ_LABEL}[.:)]?\s*)+", "", words)
    3427:def _plain_section(section: list[str]) -> bool:
    3442:    another item, or a heading of any level. In a plain-numbered section (`_plain_section()`),
    3449:    plain = _plain_section(lines[start + 1 : end])
    3450:    item_re, start_re = (REQ_PLAIN_RE, PLAIN_START_RE) if plain else (REQ_ITEM_RE, ITEM_START_RE)
    3461:            and not (start_re.match(lines[j]) or HEADING_LINE_RE.match(lines[j]))

### Call 7

Command:
    python3 - <<'E'
    p='plugins/factory/scripts/factory.py'; s=open(p,encoding='utf-8').read()
    a='''`**R3**`. It is
    # what makes a `<n>.` line an `R<n>` item, and what `_plain_words()` takes off an edit's words, so no
    # words an edit writes on such a line can make it one.
    '''
    assert s.count(a)==1
    s=s.replace(a,'''`**R3**`. It is
    # what makes a `<n>.` line an `R<n>` item, and what `_plain_words()` takes off an edit's words, so
    # no words an edit writes on such a line can make it one.
    ''')
    open(p,'w',encoding='utf-8').write(s)
    E
    cat > .sdlc/work/539-plain-numbered-requirements/notes.md <<'E'
    # Notes

    - [ ] `metrics.requirements()` (`scripts/metrics.py`) counts an indented wrapped line opening `R1.`, `R1)` or `R1:` as an `R<n>` item, so close's `requirements=` for a plain-numbered spec holding one is wrong (1 instead of 3). The factory's reader no longer does; the two agree on every other plain spec tried.
    E
    sed -n 486,500p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # A requirement's first line in a section with no `R<n>` item, as the template's scaffold numbers it
    # (539): a top-level `<n>.`, the shape `metrics.requirements()` falls back to.
    REQ_PLAIN_RE = re.compile(r"^((\d+)\.)\s+(.*)$")
    # An id that only labels what follows it: `R3.`, `R3:`, `R3)`, or bold and closed, `**R3**`. It is
    # what makes a `<n>.` line an `R<n>` item, and what `_plain_words()` takes off an edit's words, so
    # no words an edit writes on such a line can make it one.
    REQ_LABEL = r"(?:\*\*R\d+[.:)]?\*\*|R\d+[.:)])(?!\d)"
    # An `R<n>` item in any shape (`REQ_ID_RE`'s, but never prose that opens `R3 says`), its line not
    # indented unless a list marker opens it: a section holding one is never plain (`_plain_section()`).
    REQ_SHAPE_RE = re.compile(
        rf"^(?:\s*\d+\.\s+{REQ_LABEL}|(?:\s*[-*]\s+)?(?:\*\*)?R\d+(?:[.:)]|\*\*|\s+\())"
    )
    # A line that starts another item of a plain section, where an indented `R<n>.` is wrapped prose.
    PLAIN_START_RE = re.compile(r"^\s*(?:\d+\.\s|[-*]\s)")
    # A line that starts another item, any list marker or a requirement's id, ending the one before.

### Call 8

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py -k "plain or wrapped" 2>&1 | grep -E "^E  +(Asser|assert|Type|Name)|^FAILED|passed|failed|slots" | cut -c1-150
Exit: 0
Output:
    E       assert [] == ['R1', 'R2', 'R3']
    E       AssertionError: ---
    E       assert [] == ['R1', 'R2', 'R3']
    E       AssertionError: ---
    E       assert [] == ['R1', 'R2', 'R3']
    E       AssertionError: ---
    E       assert [] == ['R1', 'R2', 'R3']
    E       AssertionError: ---
    E       assert ['R2'] == ['R1', 'R2', 'R3']
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1) does.]
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1: it does.]
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1 (saving) does.]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R1 (save) also keeps the date.-None]
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1. Then.]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2 (the list) reads well.-None]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[**R2 (the list)** reads well.-None]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[**R2: the list** reads well.-None]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2** reads well.-None]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2.5 is the least ratio.-None]
    10 failed, 22 passed in 1.02s

### Call 9

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py -k "plain or wrapped" 2>&1 | grep -E "^E  +(Asser|assert|Type|Name)|^FAILED|passed|failed|slots" | cut -c1-150
Exit: 0
Output:
    E       assert ['R2'] == ['R1', 'R2', 'R3']
    E       AssertionError: assert '---\nid: 008...ed\n\nNone.\n' == '---\nid: 008...ed\n\nNone.\n'
    E       AssertionError: assert '---\nid: 008...ed\n\nNone.\n' == '---\nid: 008...ed\n\nNone.\n'
    E       AssertionError: ---
    E       assert ['R2'] == ['R1', 'R2', 'R3']
    E       AssertionError: assert ('---\nid: 00...one.\n', 'R4') == ('---\nid: 00...one.\n', 'R4')
    E       AssertionError: assert '---\nid: 008...ed\n\nNone.\n' == '---\nid: 008...ed\n\nNone.\n'
    E       AssertionError: assert '---\nid: 008...ed\n\nNone.\n' == '---\nid: 008...ed\n\nNone.\n'
    FAILED tests/test_factory_loop.py::test_a_plain_list_beside_an_id_is_no_requirement[  R1. -ids1]
    FAILED tests/test_factory_loop.py::test_a_plain_list_beside_an_id_is_no_requirement[  R1: -ids5]
    FAILED tests/test_factory_loop.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own[R1. Then.]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2) The list reads well.-The list reads well.]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2. **R2**: The list reads well.-The list reads well.]
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[R2. ] - A...
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[R2: ] - A...
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2.The list reads well.-The list reads well.]
    FAILED tests/test_factory_loop.py::test_amend_adds_a_plain_number_to_a_plain_list
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[**R2.** ]
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[**R2**: ]
    11 failed, 21 passed in 1.06s

### Call 10

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_supervisor.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [ 10%]
    ........................................................................ [ 15%]
    ........................................................................ [ 20%]
    ........................................................................ [ 25%]
    ........................................................................ [ 30%]
    ........................................................................ [ 35%]
    ........................................................................ [ 40%]
    ........................................................................ [ 45%]
    ........................................................................ [ 50%]
    ........................................................................ [ 55%]
    ........................................................................ [ 60%]
    ........................................................................ [ 65%]
    ........................................................................ [ 70%]
    ........................................................................ [ 75%]
    ........................................................................ [ 80%]
    ........................................................................ [ 85%]
    ........................................................................ [ 90%]
    ........................................................................ [ 95%]
    ....................................................................     [100%]
    1436 passed in 31.54s

### Call 11

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    463 files already formatted

### Call 12

Command:
    sed -n 3420,3452p plugins/factory/scripts/factory.py; sed -n 495,499p plugins/factory/scripts/factory.py; git status --short; git log --oneline -1
Exit: 0
Output:
        plain = _plain_section(lines[start + 1 : end])
        item_re, start_re = (REQ_PLAIN_RE, PLAIN_START_RE) if plain else (REQ_ITEM_RE, ITEM_START_RE)
        items, i = [], start + 1
        while i < end:
    REQ_SHAPE_RE = re.compile(
        rf"^(?:\s*\d+\.\s+{REQ_LABEL}|(?:\s*[-*]\s+)?(?:\*\*)?R\d+(?:[.:)]|\*\*|\s+\())"
    )
    # A line that starts another item of a plain section, where an indented `R<n>.` is wrapped prose.
    PLAIN_START_RE = re.compile(r"^\s*(?:\d+\.\s|[-*]\s)")
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/answers.md
     M plugins/factory/skills/instruct/SKILL.md
     M tests/test_factory_loop.py
     M tests/test_skills.py
     M tests/test_supervisor.py
    ?? .sdlc/work/539-plain-numbered-requirements/
    5620207e File 2026-12-23-15

