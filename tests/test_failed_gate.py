"""564 R11: `tests/failed_gate.py`, the reader `./check.sh --failed` and `conftest.py`'s `--failed`
share. It names the failed test ids of a red gate record's attempt only when pytest's summary and
the `FAILED` lines agree; every other record runs the whole check."""

from __future__ import annotations

from pathlib import Path

import failed_gate
import pytest

pytestmark = pytest.mark.portable

TAIL = [
    "........F.......F",
    "=========================== short test summary info ===========================",
    "FAILED tests/test_x.py::test_y - AssertionError: assert 1 == 2",
    "FAILED tests/test_x.py::test_z[a - b]",
    "2 failed, 10 passed, 3 skipped in 1.00s",
]


def _record(tmp_path: Path, *tails: list[str]) -> Path:
    """A landing gate record as `factory.py gate` writes one, an attempt for each tail."""
    sections = []
    for k, tail in enumerate(tails, 1):
        body = "".join(f"    {line}\n" for line in tail) or "    (no output)\n"
        sections.append(
            f"## Attempt {k}\n\nVerdict: FAIL\nCommand: ./check.sh\nBuild: abc\nExit: 1\n"
            f"Tree: unchanged\n\nLast 80 lines of its output:\n\n{body}"
        )
    path = tmp_path / "land-1.gate.md"
    path.write_text("GATE: FAIL\n\n" + "\n".join(sections), encoding="utf-8", newline="\n")
    return path


def test_a_record_whose_failed_lines_match_its_count_names_them(tmp_path) -> None:
    """Each `FAILED` id, cut at ` - ` or the end of its line, once the count is pytest's."""
    path = _record(tmp_path, TAIL)
    ids, why = failed_gate.named(str(path), "1")
    assert ids == ["tests/test_x.py::test_y", "tests/test_x.py::test_z[a"], why
    assert "2 test ids" in why


def test_the_attempt_named_is_the_one_read(tmp_path) -> None:
    """Attempt `k`'s tail alone: an earlier or later attempt's lines never count."""
    one = ["FAILED tests/test_a.py::test_one", "1 failed, 4 passed in 0.50s"]
    path = _record(tmp_path, one, TAIL)
    assert failed_gate.named(str(path), "1")[0] == ["tests/test_a.py::test_one"]
    assert failed_gate.named(str(path), "2")[0] == [
        "tests/test_x.py::test_y",
        "tests/test_x.py::test_z[a",
    ]


def test_a_decorated_summary_with_a_duration_reads(tmp_path) -> None:
    """pytest's summary with its `=` rule and a clock time after the seconds."""
    tail = ["FAILED tests/t.py::a", "==== 1 failed, 3 passed, 1 warning in 401.23s (0:06:41) ===="]
    assert failed_gate.named(str(_record(tmp_path, tail)), "1")[0] == ["tests/t.py::a"]


@pytest.mark.parametrize(
    ("tail", "said"),
    [
        (["FAILED tests/t.py::a", "1 failed, 2 passed, 1 error in 1.0s"], "error"),
        (["FAILED tests/t.py::a", "1 failed, 2 errors in 1.0s"], "error"),
        (["FAILED tests/t.py::a", "2 failed, 2 passed in 1.0s"], "1 test id"),
        (["FAILED tests/t.py::a", "FAILED tests/t.py::a", "2 failed in 1.0s"], "1 test id"),
        (["FAILED tests/t.py::a", "FAILED tests/t.py::b", "1 failed in 1.0s"], "2 test ids"),
        (["All checks passed!", "error: ruff found 1 error"], "summary"),
        (["2 passed in 1.0s"], "summary"),
        (["FAILED tests/t.py::a"], "summary"),
        ([], "summary"),
    ],
    ids=[
        "an-error",
        "errors",
        "fewer",
        "repeated",
        "more",
        "ruff",
        "no-failed",
        "no-count",
        "empty",
    ],
)
def test_a_record_it_cannot_name_runs_the_whole_check(tmp_path, tail, said) -> None:
    """An error, fewer or more distinct ids than the count, or no summary line with a failed
    count (a ruff, format or validate failure stops `check.sh` before pytest): no ids, and why."""
    ids, why = failed_gate.named(str(_record(tmp_path, tail)), "1")
    assert ids is None and said in why, why


@pytest.mark.parametrize(
    ("where", "attempt", "said"),
    [
        (None, "1", "SDLC_RED_GATE"),
        ("", "1", "SDLC_RED_GATE"),
        ("record", None, "SDLC_RED_ATTEMPT"),
        ("record", "x", "SDLC_RED_ATTEMPT"),
        ("record", "3", "attempt 3"),
        ("missing", "1", "couldn't read"),
    ],
    ids=["unset-gate", "empty-gate", "unset-attempt", "bad-attempt", "no-attempt", "no-file"],
)
def test_no_record_to_read_runs_the_whole_check(tmp_path, where, attempt, said) -> None:
    """Either variable unset, or a file or attempt that can't be read: no ids, and why."""
    path = {"record": str(_record(tmp_path, TAIL)), "missing": str(tmp_path / "gone.md")}
    ids, why = failed_gate.named(path.get(where, where), attempt)
    assert ids is None and said in why, why


def test_run_as_a_script_it_says_which_and_exits_by_it(tmp_path, monkeypatch, capsys) -> None:
    """`main()`: one line on stderr saying which ran and why; exit 0 to run the ids alone, else
    1."""
    monkeypatch.setenv("SDLC_RED_GATE", str(_record(tmp_path, TAIL)))
    monkeypatch.setenv("SDLC_RED_ATTEMPT", "1")
    assert failed_gate.main() == 0
    err = capsys.readouterr().err
    assert err.count("\n") == 1 and "pytest alone" in err and "2 test ids" in err, err
    monkeypatch.delenv("SDLC_RED_GATE")
    assert failed_gate.main() == 1
    err = capsys.readouterr().err
    assert err.count("\n") == 1 and "the whole check" in err and "SDLC_RED_GATE" in err, err
