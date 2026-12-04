# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fd5662c4-7cd9-4499-b123-01b203bf71cc
Task: review

### Call 1

Command:
    cat .sdlc/work/257-answer-round-reviews-delta/build/round-2.gate.md | head -20; git status --short; git diff --stat HEAD~1 2>/dev/null | tail -5; ls .sdlc/work/257-answer-round-reviews-delta; grep -n "answer_round\|def test.*ui\|first" tests/test_factory_loop.py | head -50
Exit: 0
Output:
    480:def test_sdlc_reads_a_factory_built_change_like_any_other(tmp_path) -> None:
    621:    """A round as the factory's first real run wrote it: one change, dropped, the arbiter's
    929:    never filed, whatever its weights and whether or not a rework was handed it, a restart's first
    960:    assert _nit_rows(rounds) == unfiled, "a restart's first round is a later round"
    1032:    """129 R6: a change files at most five nits, the first five in order; past them, and any nit
    1049:def test_rework_hands_the_builder_its_cheap_nits(tmp_path) -> None:
    1125:    restart's first round starts fresh, handed nothing."""
    1232:    # A restart between the two starts a fresh run: its first round never repeats the old one's.
    1246:def test_an_untestable_requirement_escalates_after_its_round(tmp_path, capsys) -> None:
    1254:    assert _verdicts(root, capsys)["next"] == "arbitrate", "verified first, as any round is"
    1269:def test_an_empty_untestable_answer_is_no_requirement(tmp_path, capsys) -> None:
    1608:def test_only_the_persons_answer_moves_a_requirement(tmp_path, ledger, moves) -> None:
    1726:def test_an_untestable_line_for_a_moved_requirement_stops_nothing(tmp_path, capsys) -> None:
    1802:def test_an_answer_round_reviews_with_the_narrowed_list(tmp_path, capsys, monkeypatch) -> None:
    1854:def test_an_answer_round_reviews_in_full_when_in_doubt(tmp_path, capsys, monkeypatch, spoil):
    1979:def test_the_readme_names_the_answer_round() -> None:
    1994:def test_the_ui_reviewers_join_an_answer_round_by_its_delta(
    2013:def test_an_answer_round_starting_a_restart_reviews_in_full(tmp_path, capsys, monkeypatch):
    2015:    `first`, so it is no settled round of this run: the whole list."""
    2030:    assert (out["next"], out["round"], out["first"]) == ("review", 4, 4)

### Call 2

Command:
    sed -n 1960,2045p tests/test_factory_loop.py; uv run --group dev pytest tests/test_factory_loop.py -q -k "answer_round" 2>&1 | tail -5
Exit: 0
Output:
        root = _change(tmp_path, 2, "test")
        folder = _escalated(root)
        code, out = _restart(root, capsys)
        assert code == 0, out
        _run(capsys, factory.cmd_snapshot, root, "008", 3)
        (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
        (folder / "runs").mkdir(exist_ok=True)
        (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
        reply = "Answered it.\n" + EVIDENCE
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [reply], None, None))
        code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
        assert code == 0 and out["answered"] is True, out
        _run(capsys, factory.cmd_snapshot, root, "008", 4)
        out = _verdicts(root, capsys)
        assert (out["next"], out["round"], out["first"]) == ("review", 4, 4)
        assert out["missing"] == out["reviewers"] and "security" in out["missing"]
        assert out["answered"]["why"] == "round 3 isn't a settled round of this run"
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........                                                               [100%]
    10 passed, 121 deselected in 15.06s

