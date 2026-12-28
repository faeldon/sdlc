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
    """R1: the reviewer in backticks or in any case, after ` — ` or ` - `, each pair in the
    report's order; a `none` line is no skip. The bare reviewer after `:` is 586's real line,
    in `test_a_real_builder_report_reads_as_its_builder_meant`."""
    text = (
        "Built slice 1.\n\n"
        "- SKIP REVIEW: `Test` — the diff adds no requirement's test\n"
        "  - skip review: UX - no page changed\n"
        "- SKIP REVIEW: none\n"
    )
    assert run_records.skipped_reviews(text) == (
        [
            ("test", "the diff adds no requirement's test"),
            ("ux", "no page changed"),
        ],
        None,
    )
    assert run_records.skipped_reviews("Built it.\n") == ([], None)


@pytest.mark.portable
@pytest.mark.parametrize(
    ("report", "read"),
    [
        (
            # 586's `build/round-1.md` (at `d048a465^`), copied as its builder wrote it.
            "- SKIP REVIEW: behaviour: the diff only rewords prose and two refusal strings, whose"
            " `tests/test_bugs.py` pins are updated; no branch or condition changes.\n",
            [
                (
                    "behaviour",
                    "the diff only rewords prose and two refusal strings, whose"
                    " `tests/test_bugs.py` pins are updated; no branch or condition changes.",
                )
            ],
        ),
        (
            # 590's `build/round-1.md` (at `75335430`): the tag named in prose, no skip.
            "No decisions raised. No `- UNTESTABLE:` lines. No `- SKIP REVIEW:` lines, because"
            " the diff touches sensitive paths (`scripts/trackers/github.py`,"
            " `scripts/register_github.py`, `scripts/closing.py`).\n",
            [],
        ),
    ],
    ids=["586-skip-line", "590-prose-mention"],
)
def test_a_real_builder_report_reads_as_its_builder_meant(
    report: str, read: list[tuple[str, str]]
) -> None:
    """R1 on what builders really wrote (606): a real skip line reads as its pair, its
    backticks and closing stop kept in the reason, and the tag named in a sentence is no skip
    and no problem."""
    text = f"Built it.\n\n{report}\n## Evidence\n"
    assert run_records.skipped_reviews(text) == (read, None)


@pytest.mark.portable
@pytest.mark.parametrize(
    "line",
    [
        # 627's `build/round-1.md`, copied as its builder wrote it to keep behaviour review.
        "- SKIP REVIEW: behaviour: none (left out on purpose: the diff changes what sweep"
        " outputs, so behaviour review stays)",
        "- SKIP REVIEW: behaviour: None.",
        "- SKIP REVIEW: ui: n/a, no page changed",
        "- SKIP REVIEW: none (the diff touches a sensitive path)",
    ],
    ids=["627-kept-review", "none-stop", "n/a-comma", "bare-none-with-words"],
)
def test_a_skip_whose_reason_is_none_keeps_the_reviewer(line: str) -> None:
    """648: a reason that is, or starts with, `none` or `n/a` is no skip, whatever follows it,
    while a real skip beside it still reads."""
    text = f"Built it.\n\n{line}\n- SKIP REVIEW: ux: no page changed\n"
    assert run_records.skipped_reviews(text) == ([("ux", "no page changed")], None)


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


@pytest.mark.portable
def test_built_by_reads_the_builder_session(tmp_path: Path) -> None:
    """597 R1: a builder's session file makes the build the factory's; a seed's spec records
    alone, an empty folder and one that isn't there are a hand's."""
    folder = tmp_path / "042-keep-drafts"
    assert run_records.built_by(folder) == "hand", "no folder at all"
    (folder / "runs").mkdir(parents=True)
    (folder / run_records.SPEC_SESSIONS).write_text("s1\n", encoding="utf-8")
    (folder / "runs" / "session-start.jsonl").write_text("{}\n", encoding="utf-8")
    assert run_records.built_by(folder) == "hand", "a seed's spec drafting builds nothing"
    (folder / run_records.BUILDER_SESSIONS).write_text("s2\n", encoding="utf-8")
    assert run_records.built_by(folder) == "factory"
    (folder / run_records.BUILDER_SESSIONS).unlink()
    (folder / run_records.BUILDER_SESSIONS).mkdir()
    assert run_records.built_by(folder) == "hand", "a directory is no session file"


@pytest.mark.portable
def test_a_fault_names_one_or_two_changes() -> None:
    """614 R1: a `FAULT` reads with one change or more, split by commas or spaces, in backticks or
    bold, in the order it names them, so `marshal_check()` can refuse a third with its reason; a
    `PUT BACK` still takes one alone, and a `FAULT` naming none reads as no ruling."""
    read = run_records.read_ruling
    shapes = {
        "RULING: FAULT 101\nWHY: x\nEVIDENCE: FAIL a\n": ["101"],
        "RULING: FAULT 101, 102-b\nWHY: x\n": ["101", "102-b"],
        "RULING: `FAULT 102 101`\nWHY: x\n": ["102", "101"],
        "**RULING: fault `101-a`, **102**.**\nWHY: x\n": ["101-a", "102"],
        "RULING: FAULT 101, 102, 103\nWHY: x\n": ["101", "102", "103"],
    }
    for text, changes in shapes.items():
        got = read(text)
        assert got is not None and (got["kind"], got["changes"]) == ("FAULT", changes), (text, got)
        assert got["said"] == f"FAULT {', '.join(changes)}", got
    assert read("RULING: FAULT\nWHY: x\n") is None
    assert read("RULING: PUT BACK 101, 102\nWHY: x\n") is None
