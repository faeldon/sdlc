"""The records a change commits hide what a command printed that a repo never commits: each
credential shape `run_records.redacted()` knows, and each match of the base branch's
`[evidence] redact`, in the gate's, the acceptance checks' and the hand gate's records as in the
evidence record; older records are found and cleaned (`forbidden_lines()`, `defuse`).

Every secret here is built from parts, so this file holds none of them whole.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

import pytest
from factory_helpers import (
    HOST_PATTERN,
    KEY_LINE,
    PRIVATE,
    PRIVATE_END,
    ROOT,
    TOKEN,
    factory,
)

rr = factory.run_records
WIDGET = re.compile(HOST_PATTERN)


# ---------------------------------------------------------------- the cleaner


@pytest.mark.portable
def test_a_comparison_hides_the_value_after_it() -> None:
    """`==` is read whole, so the value after it is hidden, never left beside a stray `=`."""
    got = rr.redacted("assert token == 'abc'")
    assert "abc" not in got and got == f"assert token == {rr.REDACTED}", got
    got = rr.redacted("assert api_key==xyz")
    assert "xyz" not in got and "=" + rr.REDACTED not in got.replace("==", ""), got


@pytest.mark.portable
def test_a_test_id_keeps_its_name() -> None:
    """`::` is never a separator, so a class named for a secret keeps its test's name."""
    line = "FAILED tests/test_x.py::TestSecret::test_y - AssertionError"
    assert rr.redacted(line) == line
    assert rr.redacted("tests/test_x.py::TestPassword::test_z") == (
        "tests/test_x.py::TestPassword::test_z"
    )
    got = rr.redacted("tests/test_x.py::test_y[token=abc]")
    assert "abc" not in got and "test_y[token=" in got, "its own parameter is still hidden"


@pytest.mark.portable
def test_cleaning_twice_is_cleaning_once() -> None:
    text = "\n".join(
        [
            f"GH_TOKEN={TOKEN}",
            "assert token == 'abc'",
            "Authorization: Bearer abcdefghij",
            PRIVATE, KEY_LINE, PRIVATE_END,
            "widget-42 secret_id: widget-7",
            "12 passed",
        ]
    )  # fmt: skip
    once = rr.redacted(text, (WIDGET, re.compile("red")))
    assert TOKEN not in once and "widget-42" not in once and KEY_LINE not in once
    assert rr.redacted(once, (WIDGET, re.compile("red"))) == once
    assert "12 passed" in once


@pytest.mark.portable
def test_a_key_whose_start_was_cut_is_hidden_to_its_end() -> None:
    """Output that begins inside a private key, its `BEGIN` line cut away, is hidden up to the
    key's end; what follows is kept."""
    text = f"{KEY_LINE}\n{KEY_LINE}\n{PRIVATE_END}\n3 passed"
    assert rr.redacted(text) == f"{rr.REDACTED}\n3 passed"


@pytest.mark.portable
def test_a_text_that_only_names_a_keys_end_keeps_what_comes_before() -> None:
    """Only a text that starts in a key's base64 body is hidden to the key's end: a test that
    names the end line keeps its failures and traceback, and a command naming it keeps the rest."""
    text = f"FAILED tests/t.py::test_pem\nTraceback\nassert out.endswith('{PRIVATE_END}')"
    assert rr.redacted(text) == (
        f"FAILED tests/t.py::test_pem\nTraceback\nassert out.endswith('{rr.REDACTED}')"
    )
    command = f"grep -c -- '{PRIVATE_END}' key.pem"
    assert rr.redacted(command) == f"grep -c -- '{rr.REDACTED}' key.pem"


@pytest.mark.portable
def test_a_written_tail_is_one_cleaning_would_not_change() -> None:
    """A writer cleans the output whole, marks its paths, cuts it, then cleans the tail as the
    block a reader checks, so a pattern matching a mark or the tail's first line is hidden by the
    writer, never first found by the checker."""
    shapes = (re.compile(r"(?i)\bhome\b"), re.compile(r"^tail-start"))
    output = "\n".join(["filler"] * 20 + ["tail-start here"] + ["filler"] * 78 + ["/h/file"])
    marked = rr.redacted(output, shapes).replace("/h", "<home>")
    block = rr.cleaned_block(marked.splitlines()[-80:], shapes)
    record = "GATE: PASS\n\nLast 80 lines of its output:\n\n" + "".join(f"    {x}\n" for x in block)
    assert rr.cleaned_record(record, shapes) == record
    assert "tail-start" not in record and "<home>" not in record
    reason = rr.output_text("at /h/x", shapes, lambda s: s.replace("/h", "<home>"))
    assert rr.redacted(reason, shapes) == reason and "home" not in reason


@pytest.mark.portable
def test_the_patterns_are_checked_as_the_factory_checks_them() -> None:
    """The `[evidence]` table is read in `run_records.py`: a bad pattern is a warning and left out,
    the rest kept."""
    table, warnings = rr.evidence_table({"redact": [WIDGET.pattern, "(unclosed", "x*"]})
    assert table == {"redact": [WIDGET.pattern]} and len(warnings) == 2, warnings
    assert [p.pattern for p in rr.redact_shapes({"redact": [WIDGET.pattern, "("]})] == [
        WIDGET.pattern
    ]
    assert rr.redact_shapes("not a table") == ()


# ---------------------------------------------------------------- a record's output


GATE_RECORD = f"""GATE: FAIL

## Attempt 1

Verdict: FAIL
Command: ./check.sh
Build: abc
Exit: 1
Fallback: the remote said GH_TOKEN={TOKEN}
Tree: unchanged

Last 80 lines of its output:

    {KEY_LINE}
    {PRIVATE_END}
    widget-42 failed
    FAILED tests/test_x.py::TestSecret::test_y - assert token == 'abc'
    1 failed in 0.1s
"""


@pytest.mark.portable
def test_a_record_is_cleaned_in_its_output_alone() -> None:
    """A record's own lines keep their shape; each output block, `Fallback:`'s reason and a
    `- problem:` line are cleaned, an output that starts inside a key hidden to its end."""
    cleaned = rr.cleaned_record(GATE_RECORD, (WIDGET,))
    assert TOKEN not in cleaned and KEY_LINE not in cleaned and "widget-42" not in cleaned
    assert "    FAILED tests/test_x.py::TestSecret::test_y - assert token == " in cleaned
    for own in ("GATE: FAIL\n", "Verdict: FAIL\n", "Command: ./check.sh\n", "Exit: 1\n"):
        assert own in cleaned, own
    assert rr.read_gate_attempts(cleaned)[0]["verdict"] == "FAIL"
    assert rr.cleaned_record(cleaned, (WIDGET,)) == cleaned
    accept = (
        "ACCEPT: FAIL\n\n## Attempt 1\n\nVerdict: FAIL\nBuild: b\n\n- It runs: exit 1, failed\n"
    )
    accept += f"    GH_TOKEN={TOKEN}\n- problem: saw widget-9\n"
    cleaned = rr.cleaned_record(accept, (WIDGET,))
    assert TOKEN not in cleaned and "widget-9" not in cleaned
    assert "- It runs: exit 1, failed\n" in cleaned and "- problem: saw " in cleaned


@pytest.mark.portable
def test_the_records_holding_output_are_named() -> None:
    for rel in ("build/round-2.gate.md", "build/land-1.gate.md", "build/land-1.build.md",
                "build/patch-1.gate.md", "build/land-accept.md", "build/gate.md"):  # fmt: skip
        assert rr.output_record(rel), rel
    for rel in ("build/round-2.md", "intent.md", "build/round-1.evidence.md", "notes.md"):
        assert not rr.output_record(rel), rel


# ---------------------------------------------------------------- every writer cleans


# Each function that cuts what a command printed to a record's tail, by its script: a new one
# must clean the output before the cut (`redacted()`) and the tail after it as the block a reader
# checks (`cleaned_block()`), so it is added here.
OUTPUT_WRITERS = {
    ("plugins/factory/scripts/factory.py", "_gate_step"),
    ("plugins/factory/scripts/factory.py", "_accept_attempt"),
    ("scripts/sdlc.py", "cmd_gate"),
}
# The others that keep what a command or a tracker said, each by the cleaner it calls: a busy
# gate's answer, which the park keeps; a pull request's red checks, in a landing gate record; and
# `sdlc.py accept`'s output, cut to its own 40 lines before the factory records it.
OTHER_WRITERS = {
    ("plugins/factory/scripts/parking.py", "busy_of"): "redacted(",
    ("plugins/factory/scripts/landing.py", "_pr_red_attempt"): "cleaned_block(",
    ("scripts/sdlc.py", "cmd_accept"): "redacted(",
}


def _functions(rel: str) -> dict[str, str]:
    text = (ROOT / rel).read_text(encoding="utf-8")
    tree = ast.parse(text)
    return {
        node.name: ast.get_source_segment(text, node) or ""
        for node in ast.walk(tree)
        if isinstance(node, ast.FunctionDef)
    }


def test_every_writer_of_command_output_cleans_it() -> None:
    factory_scripts = (ROOT / "plugins" / "factory" / "scripts").glob("*.py")
    scripts = [
        p.relative_to(ROOT).as_posix() for p in [*factory_scripts, ROOT / "scripts" / "sdlc.py"]
    ]
    cut = re.compile(r"\[-(?:factory\.)?GATE_TAIL:\]")
    found = {
        (rel, name) for rel in scripts for name, src in _functions(rel).items() if cut.search(src)
    }
    assert found >= OUTPUT_WRITERS, "the search lost a known writer: was its cut renamed?"
    assert found == OUTPUT_WRITERS, "a new writer of a command's output is listed here"
    for rel, name in OUTPUT_WRITERS:
        src = _functions(rel)[name]
        assert "redacted(" in src and "cleaned_block(" in src, f"{rel}'s {name} doesn't clean"
    for (rel, name), cleaner in OTHER_WRITERS.items():
        assert cleaner in _functions(rel)[name], f"{rel}'s {name} doesn't clean what it keeps"


@pytest.mark.portable
def test_the_bisect_s_mark_is_the_records() -> None:
    """`tests/failed_gate.py` runs on the standard library alone, so it holds the mark's copy."""
    import failed_gate

    assert failed_gate.HIDDEN == rr.REDACTED


# ---------------------------------------------------------------- a record written before


def _older(folder: Path, rel: str, text: str, vouch: bool, root: Path) -> Path:
    """`text` at `rel` in the change's folder, as the script wrote a record before 839: vouched
    for when `vouch`."""
    path = folder / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    if vouch:
        factory._vouch(root, folder, path, text)
    return path


def test_an_older_record_is_refused_then_cleaned_then_accepted(tmp_path, capsys) -> None:
    """839: a vouched gate record holding a credential or a listed pattern in its output is named
    by its line, never its text; `defuse` cleans the output alone, the record still vouched for
    and read back the same; a record no ledger vouched for is cleaned and stays unvouched."""
    from factory_helpers import NAME, _change, _on_main, _run

    root = _change(tmp_path)
    _on_main(root, f"[evidence]\nredact = ['{HOST_PATTERN}']\n")
    folder = root / ".sdlc" / "work" / NAME
    gate = _older(folder, "build/round-1.gate.md", GATE_RECORD, True, root)
    hand = _older(folder, "build/gate.md", GATE_RECORD, False, root)
    before = factory.read_gate_file(gate)["attempts"]
    lines = GATE_RECORD.splitlines()
    hidden = [n for n, line in enumerate(lines, 1) if "GH_TOKEN" in line or KEY_LINE in line
              or PRIVATE_END in line or "widget-42" in line or "'abc'" in line]  # fmt: skip
    found = factory.forbidden_lines(folder, root)
    assert found == [f"build/gate.md:{n}" for n in hidden] + [
        f"build/round-1.gate.md:{n}" for n in hidden
    ], found
    said = factory._leak_output(found)
    assert TOKEN not in said and "widget-42" not in said and "defuse" in said
    code, out = _run(capsys, factory.cmd_defuse, root, "008")
    assert code == 0 and out["left"] == [], out
    assert out["changed"] == ["build/gate.md", "build/round-1.gate.md"], out
    text = gate.read_text(encoding="utf-8")
    assert TOKEN not in text and KEY_LINE not in text and "widget-42" not in text
    assert "TestSecret::test_y" in text and "Command: ./check.sh\n" in text
    assert factory.vouched(root, folder, gate), "still the script's record"
    assert not factory.vouched(root, folder, hand), "never vouched for by the cleaning"
    after = factory.read_gate_file(gate)["attempts"]
    assert [{k: v for k, v in a.items() if k != "tail"} for a in after] == [
        {k: v for k, v in a.items() if k != "tail"} for a in before
    ]
    assert factory.forbidden_lines(folder, root) == []
    code, out = _run(capsys, factory.cmd_defuse, root, "008")
    assert code == 0 and out["changed"] == [], "a cleaned record is never refused again"


def test_a_persons_file_is_not_searched_for_credentials(tmp_path) -> None:
    """839: only a record's output is searched for the credential shapes: a person's words are
    theirs to rewrite."""
    from factory_helpers import NAME, _change

    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "notes.md").write_text(f"GH_TOKEN={TOKEN}\n", encoding="utf-8")
    assert factory.forbidden_lines(folder, root) == []


def test_a_pull_requests_red_checks_are_cleaned(tmp_path) -> None:
    """839 round 2: the red a pull request's checks gave is written as a command's output is, a
    check name matching the base branch's `[evidence] redact` as the mark, the record vouched for
    and one the checker finds nothing in."""
    from factory_helpers import NAME, _change, _on_main

    root = _change(tmp_path)
    _on_main(root, f"[evidence]\nredact = ['{HOST_PATTERN}']\n")
    folder = root / ".sdlc" / "work" / NAME
    pr = {"number": 7, "url": "https://github.com/o/r/pull/7"}
    checks = {"widget-42 e2e": "failing", "lint": "passing"}
    assert factory.landing._pr_red_attempt(root, folder, "abc123", pr, checks) is None
    path = folder / "build" / "land-1.gate.md"
    text = path.read_text(encoding="utf-8")
    assert "widget-42" not in text and f"    {rr.REDACTED} e2e: failing, " in text, text
    assert factory.vouched(root, folder, path)
    assert factory.forbidden_lines(folder, root) == []
