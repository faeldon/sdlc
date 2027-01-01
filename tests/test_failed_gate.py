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


def _remote_ids(n: int) -> list[str]:
    """`n` failed test ids, as a remote gate's shards name them."""
    return [f"tests/test_r.py::test_{k}" for k in range(n)]


def _remote_tail(block: list[str]) -> list[str]:
    """645: a remote attempt's tail shaped as 599's land-1: one shard's own lines and its summary,
    then the remote gate's failures block and the run's number, last."""
    return [
        "=========================== short test summary info ============================",
        "FAILED tests/test_r.py::test_19 - TypeError: once() takes 3 positional arguments",
        "1 failed, 2556 passed in 331.05s (0:05:31)",
        "remote-gate-time 92.232 tests/test_r.py",
        "##[error]Process completed with exit code 1.",
        "The remote gate's failures:",
        *block,
        "Remote gate red (red at gate (1): pytest, gate (2): pytest): run 51903520479",
    ]


def test_a_remote_failures_block_names_its_ids_whatever_the_shard_summary_says(tmp_path) -> None:
    """645: the remote gate's own block, every shard's `FAILED` lines once, names the ids, in
    order and once each, though the tail's one shard summary counts 1 failed."""
    ids = _remote_ids(20)
    block = [f"FAILED {i} - AssertionError: no" for i in ids] + [f"FAILED {ids[3]}"]
    got, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    assert got == ids, why
    assert "20 test ids" in why and "remote" in why, why


@pytest.mark.parametrize(
    ("extra", "said"),
    [
        (["... and 3 more"], "cut"),
        (["ERROR tests/test_r.py::test_x - fixture 'y' not found"], "error"),
        (["ERROR: not found: tests/test_r.py::test_x"], "error"),
        (["scripts/sdlc.py:12:5: F401 `os` imported but unused"], "lint"),
        (["Would reformat: scripts/sdlc.py"], "lint"),
    ],
    ids=["cut", "an-error", "an-error-colon", "ruff", "format"],
)
def test_a_remote_block_it_cannot_trust_names_none(tmp_path, extra, said) -> None:
    """645: a block cut by `SUMMARY_MAX`, or naming an error, a ruff finding or a file to
    reformat, names none, so the whole check runs."""
    block = [*(f"FAILED {i}" for i in _remote_ids(2)), *extra]
    ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    assert ids is None and said in why, why


def test_a_remote_block_with_no_failed_line_names_none(tmp_path) -> None:
    """645: a block with no `FAILED` line names none, whatever the shard's summary says."""
    ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail([]))), "1")
    assert ids is None and "no FAILED" in why, why


def test_the_remote_block_s_lines_are_the_ones_remote_gate_prints() -> None:
    """645: `remote_gate.summary()` opens its block with the header `named()` looks for."""
    import remote_gate

    assert remote_gate.summary(["FAILED tests/t.py::a"])[0] == failed_gate.REMOTE_FAILURES


def test_a_test_id_its_record_hides_part_of_names_none(tmp_path) -> None:
    """839: an id holding the mark a record writes for a secret names no test run alone, so the
    whole check runs, from pytest's own lines or a remote block."""
    tail = [f"FAILED tests/t.py::test_y[token={failed_gate.HIDDEN}]", "1 failed in 1.0s"]
    ids, why = failed_gate.named(str(_record(tmp_path, tail)), "1")
    assert ids is None and "hides" in why, why
    block = [f"FAILED tests/t.py::test_y[token={failed_gate.HIDDEN}]"]
    ids, why = failed_gate.named(str(_record(tmp_path, _remote_tail(block))), "1")
    assert ids is None and "hides" in why, why
