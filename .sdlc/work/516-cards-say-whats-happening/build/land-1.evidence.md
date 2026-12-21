# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b08c5238-8ad4-4313-92a1-d416d3983795
Task: train-resolve

### Call 1

Command:
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_board.py
Exit: 0
Output:
    3151:<<<<<<< HEAD
    3152:=======
    3166:>>>>>>> 643032df (The board's cards say what is really happening: a patch round in progress, and a deploy handed to the person)

### Call 2

Command:
    grep -rn "roundRows\|rounds_are_labelled" tests/ | head; git show 3afb84ac --stat | head -20
Exit: 0
Output:
    commit 3afb84ac40ba0f0f82fe2d55988f471568b02b9e
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Tue Dec 22 05:42:54 2026 +0800

        The tests 502 left: a seed's preview, the docs reviewer's prompt, and the board's page-text tests

        502-tests-that-can-fail went through the suite asking of each test whether it could ever fail, and carried three things forward that it left undone. See .sdlc/work/514-tests-502-left/.

        Carried forward:
        - 11 board page-text tests are kept: outside the harness, and 4 rewritten ones keep a part outside the harness (the table above). They read `render()`, `poll()`, `say()`, `columnOrder()`, `trapTab()`, `paint()`, `show()` and the drawer'

        Shown at landing:
        - Of the 58 board page-text tests, 11 are kept as "outside the harness" and 4 rewritten ones keep such a part. They still read the page as text, so they can pass when the behaviour breaks. — this is the one deferred item, and the person
        - Reviewers expected both `checks.md` sections to exit 0, but none of them ran those sections. — this is an expectation, not a run.

        Refs #514
        Sdlc-Landed: by=person

     .sdlc/work/514-tests-502-left/build/land-accept.md |   19 +
     .../build/round-1.behaviour.evidence.md            |  326 +++

### Call 3

Command:
    git show 3afb84ac -- tests/test_board.py | grep -n "rounds_are_labelled" ; git show 3afb84ac -- tests/test_board.py | grep -n -A25 "def test_rounds_are_labelled\|P1\|\`P" | head -60
Exit: 0
Output:
    360--    assert "`B${r.round}`" in rows and "`L${r.round}`" in rows and "`B${now}`" in rows
    361--    assert "L${p.round}" in rows and "R${" not in rows
    362--    assert "R${" not in script, "no round label reads R anywhere on the page"
    363--
    364--
    365- @pytest.mark.portable
    366- def test_the_page_labels_a_landing_track_and_says_why_it_stopped() -> None:
    367--    """133: a landing's row names itself and its round, the moves it followed out of its bound,
    368--    and the problems of a stop, in text (260), in the drawer's Yours section (457 R6, R11)."""
    369--    script = _page_parts()[1]
    370--    row = re.search(r"function roundRows\(c\) \{(.*?)\n\}", script, re.S).group(1)
    371--    notes = re.search(r"function progressNotes\(p\) \{(.*?)\n\}", script, re.S).group(1)
    372--    assert 'p.kind === "land"' in row and "`landing${" in row
    373--    assert "base moved ${p.moves} of" in notes
    374--    assert "p.problems" not in row + notes, "a landing's problems are the drawer's, never flags"
    375-+    """133: a stop's problems are in the drawer's Yours section (457 R6, R11), from a landing's
    376-+    track alone; the page's row and notes for a landing are run under node in
    377-+    `test_a_landings_notes_say_its_place_wait_and_moves`."""
    378-     card = {"stage": "test", "column": "needs-you", "needs": ["landing stopped at gate"],
    379-             "land_stop": {"after": "gate", "problems": ["red"]},

### Call 4

Command:
    python3 - <<'E'
    p="tests/test_board.py"
    L=open(p,encoding="utf-8").read().split("\n")
    assert L[3150].startswith("<<<<<<<") and L[3165].startswith(">>>>>>>")
    del L[3150:3166]
    open(p,"w",encoding="utf-8",newline="\n").write("\n".join(L))
    E
    grep -c '^<<<<<<<\|^>>>>>>>' tests/test_board.py; sed -n 3146,3156p tests/test_board.py
Exit: 0
Output:
    0
        progress = _cards(repo)["030-draft-land"]["progress"]
        assert (progress["typical"], progress["fraction"], progress["samples"]) == (40, 0.95, 3)


    @pytest.mark.portable
    def test_the_page_labels_a_landing_track_and_says_why_it_stopped() -> None:
        """133: a stop's problems are in the drawer's Yours section (457 R6, R11), from a landing's
        track alone; the page's row and notes for a landing are run under node in
        `test_a_landings_notes_say_its_place_wait_and_moves`."""
        card = {"stage": "test", "column": "needs-you", "needs": ["landing stopped at gate"],
                "land_stop": {"after": "gate", "problems": ["red"]},

### Call 5

Command:
    uv run --group dev pytest -q tests/test_board.py -k "patching or landing_card or page_labels" -n 2
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........ss.s....s..sss.....s....s..s.s.ss.ssss.s..s..................... [ 96%]
    ...                                                                      [100%]
    56 passed, 19 skipped in 6.38s

