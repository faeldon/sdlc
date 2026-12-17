GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh
Build: b482244454d9112a
Exit: 1
Python: /opt/homebrew/anaconda3/bin/python
Seconds: 499.6
Waited: 0.0
Tree: unchanged

Last 80 lines of its output:

                        _review_at(home, name, rec["sha"], rec.get("findings"))
                        if rec
                        else {"state": "unknown", "counts": None, "findings": [], "problems": []}
                    )
                return reviews[name]
        
            escapes: dict[str, dict] = {}
            unattributed = 0
            opened = [
                {"id": b["id"], "title": b["title"], "severity": b["severity"] or None,
                 "paths": b["paths"] or None, "introduced_by": b["introduced_by"],
                 "reported": b["reported"], "text": "\n".join(filter(None, [b["title"], b["text"]]))}
                for b in open_bugs
            ]  # fmt: skip
            # Each escaped bug's own text, for `_names()`: an open one's from the register now, a fixed
            # one's from the register as its fixing change's own commit held it (R8), each read once.
            registers: dict[str, dict[str, str]] = {}
            texts: dict[str, list[tuple[str | None, str | None]]] = {}
        
            def text_of(source: dict) -> str | None:
                if "text" in source:
                    return source["text"]
                at = source.get("at")
                if not at:
                    return None
                if at not in registers:
                    registers[at] = _bug_texts_at(home, at)
                return registers[at].get(source.get("id") or "")
        
            for source in [*fixed, *opened]:
                if not in_window(source.get("reported")):
                    continue
                by = source.get("introduced_by")
                if not by or by == "unknown":
                    unattributed += 1
                    continue
                name = introducer(by) or by
                row = escapes.setdefault(
                    name,
                    {"bugs": 0, "tier": (history.get(name) or {}).get("tier"),
                     "way": _way(history[name]) if name in history else "unknown", "escaped": []},
                )  # fmt: skip
                row["bugs"] += 1
                row["escaped"].append(
                    {"id": source.get("id"), "title": source.get("title"),
                     "severity": source.get("severity"), "paths": _bug_paths(source.get("paths"))}
                )  # fmt: skip
                texts.setdefault(name, []).append((source.get("id"), text_of(source)))
            for name, row in escapes.items():
                known = [p for b in row["escaped"] for p in b["paths"] or []]
                paths = known if any(b["paths"] is not None for b in row["escaped"]) else None
                seen = review(name)
                marked = []
                for f in seen["findings"]:
                    # Named by any of the change's escaped bugs; unknown while one couldn't be read.
    >               said = [_names(f, text, bug_id, name) for bug_id, text in texts[name]]
                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    E               TypeError: _names() takes 2 positional arguments but 4 were given
    
    scripts/retro.py:5298: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_bugs.py::test_each_escape_carries_the_review_its_change_got[# Findings\n\n> What ship's review found.\n\n## F1. [important] [correctness] A draft saved twice keeps two\n\nEvidence: src/drafts.py:3\nClass: a write with no check for the row it replaces\nDisposition: fixed\n\n## F2. [nit] [cost] A helper with one caller\n\nEvidence: src/list/view.py:9\nClass: a layer with one caller\nDisposition: minor\nReason: harmless\n-Sdlc-Findings: important=1 nit=1 correctness=1 contract=0 cost=1 context=0-file]
    FAILED tests/test_bugs.py::test_a_finding_names_a_bug_when_either_cites_the_other[finding0-Saved twice. F1 of 001 flagged it.-True]
    FAILED tests/test_bugs.py::test_a_finding_names_a_bug_when_either_cites_the_other[finding1-Saved twice; the start change's F1 saw it.-True]
    FAILED tests/test_bugs.py::test_a_finding_names_a_bug_when_either_cites_the_other[finding2-Saved twice, as F1 said.-False]
    FAILED tests/test_bugs.py::test_a_finding_names_a_bug_when_either_cites_the_other[finding3-F12 of 001 saw something else.-False]
    FAILED tests/test_bugs.py::test_a_finding_names_a_bug_when_either_cites_the_other[finding4-It is A write with\n  no check for the row it replaces, again.-True]
    FAILED tests/test_bugs.py::test_a_finding_names_a_bug_when_either_cites_the_other[finding5-src/drafts.py breaks on a second save.-False]
    FAILED tests/test_bugs.py::test_a_finding_names_a_bug_when_either_cites_the_other[finding6-None-None]
    FAILED tests/test_bugs.py::test_a_finding_names_a_bug_when_either_cites_the_other[finding7-Anything.-True]
    FAILED tests/test_bugs.py::test_a_finding_names_a_bug_when_either_cites_the_other[finding8-None-True]
    FAILED tests/test_bugs.py::test_a_finding_names_a_bug_when_either_cites_the_other[finding9-Anything.-False]
    FAILED tests/test_bugs.py::test_a_finding_names_an_escape_only_when_the_bug_cites_it[Nothing about the review.-named0]
    FAILED tests/test_bugs.py::test_a_finding_names_an_escape_only_when_the_bug_cites_it[F1 of 001 flagged it.-named1]
    FAILED tests/test_bugs.py::test_a_fixed_bug_s_text_is_read_at_its_fix[False-None]
    FAILED tests/test_bugs.py::test_a_fixed_bug_s_text_is_read_at_its_fix[True-True]
    FAILED tests/test_bugs.py::test_a_findings_file_that_no_longer_parses_says_so
    FAILED tests/test_retro.py::test_the_memo_changes_no_figure - TypeError: _nam...
    FAILED tests/test_retro.py::test_git_reads_grow_by_at_most_the_bound_per_change
    18 failed, 6546 passed, 76 skipped in 499.06s (0:08:19)
