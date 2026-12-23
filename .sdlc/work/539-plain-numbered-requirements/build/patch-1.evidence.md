# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c995a0c3-e111-48d5-9604-376a1fe75f15
Task: patch

### Call 1

Command:
    cat .sdlc/work/539-plain-numbered-requirements/decisions.md; ls .sdlc/work/539-plain-numbered-requirements/build; cat .sdlc/work/539-plain-numbered-requirements/notes.md
Exit: 0
Output:
      - OPTION: restart — the decision kept, the run started again from the spec on another approach; every round is run again
      - OPTION: keep as built — the build stands as it is; the approach is never reconsidered
      - WHY: the approver's `## Reconsider the approach` section in decision.md says why
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
    # Notes

    - [ ] `metrics.requirements()` (`scripts/metrics.py`) counts an indented wrapped line opening `R1.`, `R1)` or `R1:` as an `R<n>` item, so close's `requirements=` for a plain-numbered spec holding one is wrong (1 instead of 3). The factory's

    - [ ] code: [correctness] plugins/factory/scripts/factory.py:496: the rework narrowed `REQ_SHAPE_RE` on a `<n>.` line to `REQ_LABEL`, which needs either no bold or closed bold around just the id. So `1. **R1. Saving.** Keeps a draft.` no lo
    - [ ] behaviour: plugins/factory/scripts/factory.py:495: `REQ_SHAPE_RE` no longer counts `1. **R1. Title.** text` as an `R<n>` item, because `REQ_LABEL` needs the bold closed right after the id. `REQ_ITEM_RE` at `HEAD` does count it. The se

### Call 2

Command:
    python3 - <<'E'
    p='tests/test_factory_loop.py'; s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    r('''("- **R1.** ", ["R1"]),
         ("R1: ", [])''','''("- **R1.** ", ["R1"]),
         ("1. **R1. Saving.** ", ["R1"]), ("R1: ", [])''')
    r('''        ("R2. **R2**: The list reads well.", "The list reads well."),
    ''','''        ("R2. **R2**: The list reads well.", "The list reads well."),
            ("**R2. The list** reads well.", "**The list** reads well."),
            ("R2. **R2. The list** reads well.", "**The list** reads well."),
            ("**R2.5 is** the least ratio.", None),
    ''')
    open(p,'w',encoding='utf-8').write(s)
    E
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py -k "plain or wrapped" 2>&1 | grep -E "^E  +(Asser|assert|Type|Name)|^FAILED|passed|failed|slots" | cut -c1-160
Exit: 0
Output:
    E       AssertionError: assert ['R1', 'R1', 'R2'] == ['R1']
    E       AssertionError: assert '**R2. The li...hanged by D1)' == '**The list**...hanged by D1)'
    E       AssertionError: assert '**R2. The li...hanged by D1)' == '**The list**...hanged by D1)'
    FAILED tests/test_factory_loop.py::test_a_plain_list_beside_an_id_is_no_requirement[1. **R1. Saving.** -ids4]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[**R2. The list** reads well.-**The list** reads well.]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2. **R2. The list** reads well.-**The list** reads well.]
    3 failed, 33 passed in 1.31s

### Call 3

Command:
    python3 - <<'E'
    p='plugins/factory/scripts/factory.py'; s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    r('''# An id that only labels what follows it: `R3.`, `R3:`, `R3)`, or bold and closed, `**R3**`. It is
    # what makes a `<n>.` line an `R<n>` item, and what `_plain_words()` takes off an edit's words, so
    # no words an edit writes on such a line can make it one.
    REQ_LABEL = r"(?:\\*\\*R\\d+[.:)]?\\*\\*|R\\d+[.:)])(?!\\d)"
    ''','''# An id that only labels what follows it: `R3.`, `R3:`, `R3)`, bold and closed, `**R3**`, or opening
    # a bold title, `**R3. Title.**` (its `**` captured), so every `<n>.` line `REQ_ITEM_RE` reads has one,
    # but for a number, `R2.5`. It is what makes a `<n>.` line an `R<n>` item, and what `_plain_words()`
    # takes off an edit's words, so no words an edit writes on such a line can make it one.
    REQ_LABEL = r"(?:\\*\\*R\\d+[.:)]?\\*\\*|(\\*\\*)?R\\d+\\.(?!\\d)|R\\d+[:)](?!\\d))"
    ''')
    r('''    An id that is part of the sentence (`R2 (the list) reads`) stays."""
        return re.sub(rf"^(?:{REQ_LABEL}[.:)]?\\s*)+", "", words)
    ''','''    The `**` of a bold title the label opens stays (`**R2. The list** reads` is `**The list**
        reads`), as does an id that is part of the sentence (`R2 (the list) reads`)."""
        while m := re.match(rf"{REQ_LABEL}[.:)]?\\s*", words):
            words = (m.group(1) or "") + words[m.end() :]
        return words
    ''')
    open(p,'w',encoding='utf-8').write(s)
    E
    uv run --group dev ruff check plugins tests; uv run --group dev ruff format --check plugins tests
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py 2>&1 | grep -E "^E  +|^FAILED|passed|failed|slots" | cut -c1-160
Exit: 0
Output:
        |                                                                                                     ^^^
    491 | # but for a number, `R2.5`. It is what makes a `<n>.` line an `R<n>` item, and what `_plain_words()`
    492 | # takes off an edit's words, so no words an edit writes on such a line can make it one.
        |

    E501 Line too long (126 > 100)
        --> tests/test_factory_loop.py:2975:101
         |
    2973 |     "first, ids",
    2974 |     [("R1. ", ["R1"]), ("  R1. ", ["R1"]), ("3. R3. ", ["R3"]), ("- **R1.** ", ["R1"]),
    2975 |      ("1. **R1. Saving.** ", ["R1"]), ("R1: ", []), ("  R1: ", []), ("3. R3: ", []), ("**R1** ", []), ("- R1 (nit a). ", [])],
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^
    2976 | )  # fmt: skip
    2977 | def test_a_plain_list_beside_an_id_is_no_requirement(first, ids) -> None:
         |

    Found 2 errors.
    251 files already formatted
    244 passed in 18.49s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 4

Command:
    cat > /tmp/r539.py <<'E'
    import re,sys,glob
    sys.path.insert(0,'tests')
    from factory_helpers import factory as f
    def old(t):
        ls=t.splitlines(); 
        try: a=ls.index('## Requirements')
        except ValueError: return []
        e=next((i for i in range(a+1,len(ls)) if ls[i].startswith('## ')),len(ls))
        return [m.group(3) for x in ls[a+1:e] if (m:=f.REQ_ITEM_RE.match(x))]
    n=0
    for p in glob.glob(sys.argv[1]+'/**/spec.md',recursive=True,include_hidden=True):
        t=open(p,encoding='utf-8').read(); o=old(t); new=[x['id'] for x in f.requirement_items(t)]
        if o:
            n+=1
            if o!=new: print('DIFF',p[-60:],len(o),len(new))
    print('compared',n)
    E
    uv run --group dev python /tmp/r539.py <path-to-clone>/.claude/worktrees | sort | uniq -c | head
Exit: 0
Output:
       1 compared 44

### Call 5

Command:
    python3 - <<'E'
    def r(p,a,b):
        s=open(p,encoding='utf-8').read()
        assert s.count(a)==1,(s.count(a),a); open(p,'w',encoding='utf-8').write(s.replace(a,b))
    r('plugins/factory/scripts/factory.py','''# An id that only labels what follows it: `R3.`, `R3:`, `R3)`, bold and closed, `**R3**`, or opening
    # a bold title, `**R3. Title.**` (its `**` captured), so every `<n>.` line `REQ_ITEM_RE` reads has one,
    # but for a number, `R2.5`. It is what makes a `<n>.` line an `R<n>` item, and what `_plain_words()`
    # takes off an edit's words, so no words an edit writes on such a line can make it one.
    ''','''# An id that only labels what follows it: `R3.`, `R3:`, `R3)`, bold and closed, `**R3**`, or opening
    # a bold title, `**R3. Title.**` (its `**` captured), so every `<n>.` line `REQ_ITEM_RE` reads has
    # one, but for a number, `R2.5`. It is what makes a `<n>.` line an `R<n>` item, and what
    # `_plain_words()` takes off an edit's words, so no words an edit writes there can make it one.
    ''')
    r('tests/test_factory_loop.py','''("  R1: ", []), ("3. R3: ", []), ("**R1** ", []), ("- R1''','''("  R1: ", []),
         ("3. R3: ", []), ("**R1** ", []), ("- R1''')
    r('.sdlc/work/539-plain-numbered-requirements/plan.md','''`REQ_LABEL` is both what makes a `<n>.`
      line an `R<n>` item and what an edit takes off the words, so none it writes can do that.
    ''','''`REQ_LABEL` is both what makes a `<n>.`
      line an `R<n>` item and what an edit takes off the words, so none it writes can do that. It takes
      in a bold title, `1. **R1. Title.** text`, which reads as today, and never a number, `R2.5` (D2).
    ''')
    E
    rm /tmp/r539.py
Exit: 75
Output:
    539-plain-numbered-requirements: the machine's slots stayed short for 300.8s, so the command didn't run

### Call 6

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py -k "plain or wrapped" 2>&1 | grep -E "^E  +(Asser|assert|Type|Name)|^FAILED|passed|failed|slots" | cut -c1-160
Exit: 75
Output:
    539-plain-numbered-requirements: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 7

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_loop.py -k "plain or wrapped" 2>&1 | grep -E "^E  +(Asser|assert|Type|Name)|^FAILED|passed|failed|slots" | cut -c1-160
Exit: 0
Output:
    E       AssertionError: assert ['R1', 'R1', 'R2'] == ['R1']
    E       AssertionError: assert '5 is the lea...hanged by D1)' == 'R2.5 is the ...hanged by D1)'
    E       AssertionError: assert '**R2. The li...hanged by D1)' == '**The list**...hanged by D1)'
    E       AssertionError: assert '**R2. The li...hanged by D1)' == '**The list**...hanged by D1)'
    FAILED tests/test_factory_loop.py::test_a_plain_list_beside_an_id_is_no_requirement[1. **R1. Saving.** -ids4]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2.5 is the least ratio.-None]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[**R2. The list** reads well.-**The list** reads well.]
    FAILED tests/test_factory_loop.py::test_no_words_an_edit_writes_unread_a_plain_list[R2. **R2. The list** reads well.-**The list** reads well.]
    4 failed, 32 passed in 1.96s

### Call 8

Command:
    python3 - <<'E'
    def r(p,a,b):
        s=open(p,encoding='utf-8').read()
        assert s.count(a)==1,(s.count(a),a); open(p,'w',encoding='utf-8').write(s.replace(a,b))
    r('tests/test_factory_loop.py','''("  R1: ", []), ("3. R3: ", []), ("**R1** ", []), ("- R1''','''("  R1: ", []),
         ("3. R3: ", []), ("**R1** ", []), ("- R1''')
    r('.sdlc/work/539-plain-numbered-requirements/plan.md','''`REQ_LABEL` is both what makes a `<n>.`
      line an `R<n>` item and what an edit takes off the words, so none it writes can do that.
    ''','''`REQ_LABEL` is both what makes a `<n>.`
      line an `R<n>` item and what an edit takes off the words, so none it writes can do that. It takes
      in a bold title, `1. **R1. Title.** text`, which reads as today, and never a number, `R2.5` (D2).
    ''')
    E
    rm -f /tmp/r539.py; sed -n 489,498p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # An id that only labels what follows it: `R3.`, `R3:`, `R3)`, bold and closed, `**R3**`, or opening
    # a bold title, `**R3. Title.**` (its `**` captured), so every `<n>.` line `REQ_ITEM_RE` reads has
    # one, but for a number, `R2.5`. It is what makes a `<n>.` line an `R<n>` item, and what
    # `_plain_words()` takes off an edit's words, so no words an edit writes there can make it one.
    REQ_LABEL = r"(?:\*\*R\d+[.:)]?\*\*|(\*\*)?R\d+\.(?!\d)|R\d+[:)](?!\d))"
    # An `R<n>` item in any shape (`REQ_ID_RE`'s, but never prose that opens `R3 says`), its line not
    # indented unless a list marker opens it: a section holding one is never plain (`_plain_section()`).
    REQ_SHAPE_RE = re.compile(
        rf"^(?:\s*\d+\.\s+{REQ_LABEL}|(?:\s*[-*]\s+)?(?:\*\*)?R\d+(?:[.:)]|\*\*|\s+\())"
    )

### Call 9

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_loop.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py
Exit: 75
Output:
    539-plain-numbered-requirements: the machine's slots stayed short for 302.6s, so the command didn't run

### Call 10

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    475 files already formatted

### Call 11

Command:
    uv run --group dev pytest -q -n 2 tests/test_factory_loop.py tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 28%]
    ........................................................................ [ 37%]
    ........................................................................ [ 47%]
    ........................................................................ [ 56%]
    ........................................................................ [ 66%]
    ........................................................................ [ 75%]
    ........................................................................ [ 85%]
    ........................................................................ [ 94%]
    ..........................................                               [100%]
    762 passed in 47.47s

