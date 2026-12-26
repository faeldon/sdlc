"""The readers in `scripts/run_records.py` that no other test file owns: a builder report's
`- SKIP REVIEW:` lines (569 R1), read by one parser here and by no copy in a factory script.

`run_records.py` is loaded by path, through `factory_helpers.py`'s `factory`, which binds the
same module `sdlc.py` loads."""

from __future__ import annotations

from pathlib import Path

import pytest
from factory_helpers import ROOT, factory

run_records = factory.run_records


@pytest.mark.portable
def test_a_report_s_skip_lines_are_read_in_every_shape_a_model_writes() -> None:
    """R1: the reviewer bare or in backticks, in any case, after `:`, ` — ` or ` - `, each pair
    in the report's order; a `none` line is no skip."""
    text = (
        "Built slice 1.\n\n"
        "- SKIP REVIEW: behaviour: only README prose and a test's fixture changed\n"
        "- SKIP REVIEW: `Test` — the diff adds no requirement's test\n"
        "  - skip review: UX - no page changed\n"
        "- SKIP REVIEW: none\n"
    )
    assert run_records.skipped_reviews(text) == (
        [
            ("behaviour", "only README prose and a test's fixture changed"),
            ("test", "the diff adds no requirement's test"),
            ("ux", "no page changed"),
        ],
        None,
    )
    assert run_records.skipped_reviews("Built it.\n") == ([], None)


@pytest.mark.portable
def test_a_fenced_skip_line_is_an_example_never_read() -> None:
    """R1: a line inside a code fence is the report quoting the shape, never a skip."""
    text = "Built it.\n\n```\n- SKIP REVIEW: behaviour: an example\n```\n"
    assert run_records.skipped_reviews(text) == ([], None)


@pytest.mark.portable
@pytest.mark.parametrize(
    ("line", "said"),
    [
        ("- SKIP REVIEW: behaviour", "no reason"),
        ("- SKIP REVIEW: behaviour:   ", "no reason"),
        ("- SKIP REVIEW: arbiter: it judges nothing here", "'arbiter' is no reviewer"),
        ("- SKIP REVIEW: test: twice\n- SKIP REVIEW: `test` - again", "names test twice"),
    ],
    ids=["no-reason", "blank-reason", "unknown", "twice"],
)
def test_a_bad_skip_line_leaves_the_whole_list_unread(line: str, said: str) -> None:
    """R1: a line with no reason, naming no reviewer `REVIEWERS` holds, or naming one twice
    makes the result unreadable: no pair is kept, and the problem quotes the first bad line."""
    text = f"- SKIP REVIEW: code: fine\n{line}\n"
    pairs, problem = run_records.skipped_reviews(text)
    assert pairs == [] and problem is not None, problem
    assert said in problem and "SKIP REVIEW" in problem, problem


def test_no_factory_script_keeps_its_own_skip_parser() -> None:
    """R1: the skip line is parsed in `run_records.py` alone (AGENTS.md, *Modules loaded by
    path*): no script under `plugins/factory/scripts/` holds the line's pattern."""
    for path in sorted((ROOT / "plugins" / "factory" / "scripts").glob("*.py")):
        text = path.read_text(encoding="utf-8")
        assert "SKIP REVIEW" not in text, path.relative_to(ROOT).as_posix()
    assert "SKIP REVIEW" in Path(run_records.__file__).read_text(encoding="utf-8")
