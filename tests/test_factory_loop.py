"""`factory.py`'s loop: its config, `start` and `stage`, which step `verdicts` reads next, the
stop and step records, verified rework and `carry`, and rounds that converge.

`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
on a change branch with its folder, as `/sdlc:intent` leaves one, so nothing here runs an agent.
"""

from __future__ import annotations

import copy
import inspect
import json
import re
import subprocess
import tomllib
from pathlib import Path

import in_process
import pytest
from factory_helpers import (
    ANSWER_LEDGER,
    EVIDENCE,
    FULL,
    NAME,
    RECONSIDERED,
    ROOT,
    _answered_round,
    _build_report,
    _change,
    _escalated,
    _fields,
    _fixed,
    _gate,
    _gate_config,
    _git,
    _head,
    _main_moves,
    _on_base,
    _on_main,
    _record,
    _recorded,
    _report,
    _restart,
    _review,
    _round,
    _run,
    _step,
    _tier1_run,
    _touch,
    _upgraded,
    _verdicts,
    _verified,
    factory,
    said_calls,
    sdlc,
)
from test_evidence_record import HOST_PATTERN, base_redacts

# ---------------------------------------------------------------- config


def test_config_defaults_and_its_warnings(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.setattr(factory.machine_pool, "usable_cores", lambda: 8)
    cfg, warnings = factory.load_config(tmp_path)
    assert cfg == {
        "reviewers": FULL,
        "rounds": 3,
        "light": {"reviewers": ["code"], "rounds": 2, "chosen": False},
        "models": {},
        "effort": factory.EFFORT_DEFAULTS,
        "mode": "auto",
        "land": {"auto": True, "batch": 5, "moves": 3, "behind": 20, "probe": None},
        "ui": factory.DEFAULTS["ui"],
        "machine": {"slots": 8, "gate_weight": 6, "wide": False},
        "park": {"exit": None, "deadline": 60, "retry": 5},
        "evidence": {"redact": []},
        "patch": {"review_lines": 200},  # 456 R13
    }
    assert warnings == []
    (tmp_path / ".sdlc").mkdir(exist_ok=True)
    (tmp_path / ".sdlc" / "factory.toml").write_text(
        'reviewers = ["code", "secruity"]\nrounds = 9\nloops = 1\n'
        '[models]\nbuilder = "sonnet"\ndesigner = "opus"\n',
        encoding="utf-8",
    )
    cfg, warnings = factory.load_config(tmp_path)
    assert cfg["reviewers"] == FULL and cfg["rounds"] == 3, "reviewers are the base's (569 D8)"
    assert cfg["models"] == {}, "[models] is the base branch's, and there is none"
    assert any("reviewers is read from the base branch" in w for w in warnings)
    assert any("unknown reviewer 'secruity'" in w for w in warnings)
    assert any("rounds must be" in w for w in warnings)
    assert "unknown key loops" in warnings
    assert any("models is read from the base branch" in w for w in warnings)


def test_the_host_patterns_are_the_base_branchs(tmp_path) -> None:
    """354: `[evidence] redact` is read from the base branch alone; unset, nothing is; a pattern
    that isn't a regular expression, or matches nothing at all, is a warning naming it and left
    out, the good ones kept; a change's own setting is ignored, with a warning."""
    root = _change(tmp_path)
    cfg, warnings = factory.load_config(root)
    assert cfg["evidence"] == {"redact": []} and factory.evidence_redact(root) == ()
    assert not [w for w in warnings if "evidence" in w], warnings
    base_redacts(root, HOST_PATTERN, "(unclosed", "x*")
    cfg, warnings = factory.load_config(root)
    assert cfg["evidence"] == {"redact": [HOST_PATTERN]}, cfg["evidence"]
    assert [p.pattern for p in factory.evidence_redact(root)] == [HOST_PATTERN]
    bad = [w for w in warnings if w.startswith("evidence.redact")]
    assert len(bad) == 2 and "'(unclosed'" in bad[0] and "'x*'" in bad[1], bad
    (root / ".sdlc" / "factory.toml").write_text("[evidence]\nredact = []\n", encoding="utf-8")
    _git(root, "add", ".sdlc/factory.toml")
    _git(root, "commit", "-q", "-m", "a change turns its own redaction off")
    cfg, warnings = factory.load_config(root)
    assert cfg["evidence"] == {"redact": [HOST_PATTERN]}, "never the change's own"
    assert any(w.startswith("evidence is read from the base branch") for w in warnings), warnings
    for table in ("redact = 'x'", "redact = [1]", "[evidence.redact]"):
        _, found = factory.run_records.evidence_table(
            tomllib.loads(f"[evidence]\n{table}\n")["evidence"]
        )
        assert found and found[0].startswith("evidence"), (table, found)


def test_light_is_a_table_checked_like_the_top_level(tmp_path: Path) -> None:
    root = _change(tmp_path)
    _on_base(root, '[light]\nreviewers = ["test"]\nrounds = 1\n')
    cfg, warnings = factory.load_config(root)
    assert cfg["light"] == {"reviewers": ["test"], "rounds": 1, "chosen": True} and warnings == []
    _on_base(root, '[light]\nreviewers = ["nobody"]\nrounds = 0\nloops = 2\n')
    cfg, warnings = factory.load_config(root)
    assert cfg["light"] == {"reviewers": ["code"], "rounds": 2, "chosen": False}, (
        "a bad value keeps the default"
    )
    assert "unknown key light.loops" in warnings
    assert any("unknown reviewer 'nobody' in light.reviewers" in w for w in warnings)
    assert any(w.startswith("light.rounds must be") for w in warnings)
    _on_base(root, 'light = "deep"\n')
    assert "light must be a table of reviewers and rounds" in factory.load_config(root)[1]


def test_max_runs_is_shown_before_the_cost_is_approved() -> None:
    """At the full depth, whatever the diff turns out to need: the builder, the approver, and each
    round's reviewers, the docs reviewer, arbiter, builder resume and the builder's two fixes of
    a red gate."""
    cfg = {"reviewers": ["code", "security", "test"], "rounds": 3, "models": {}}
    assert factory.max_runs(cfg) == 2 + 3 * (3 + 1 + 2 + 2)


# ---------------------------------------------------------------- start


@pytest.mark.parametrize(
    "tier, stage, purpose, ok",
    [
        (2, "design", "build", True),
        (2, "plan", "build", True),  # the supervisor has the spec-writer draft the spec first
        (1, "plan", "build", True),
        (2, "build", "build", True),
        (2, "test", "build", False),
    ],
)
def test_start_checks_the_tier_and_stage(tmp_path, capsys, tier, stage, purpose, ok) -> None:
    root = _change(tmp_path, tier, stage)
    code, out = _run(capsys, factory.cmd_start, root, "008", purpose)
    assert (code == 0) is ok and (not out["refusals"]) is ok, out["refusals"]
    assert out["head"] == _git(root, "rev-parse", "--short", "HEAD")
    if ok:
        assert out["change"] == NAME and out["max_runs"] == 29, "2 + 3 rounds × (4 + 1 + 2 + 2)"


def test_start_says_how_far_behind_the_base_the_change_is(tmp_path, capsys) -> None:
    """101 R1: the base branch and how many of its commits `HEAD` lacks, writing nothing."""
    purpose = "build"
    root = _change(tmp_path, 2, "plan")
    _main_moves(root, "one.txt", "two.txt")
    status = _git(root, "status", "--porcelain")
    _, out = _run(capsys, factory.cmd_start, root, "008", purpose)
    assert (out["base"], out["behind"]) == ("main", 2), out
    assert _git(root, "status", "--porcelain") == status, "start writes nothing"
    _git(root, "merge", "-q", "--ff-only", "main")
    _, out = _run(capsys, factory.cmd_start, root, "008", purpose)
    assert (out["base"], out["behind"]) == ("main", 0)
    _git(root, "branch", "-q", "-m", "main", "trunk")
    _, out = _run(capsys, factory.cmd_start, root, "008", purpose)
    assert (out["base"], out["behind"]) == (None, None), "no base, no count"


def test_start_refuses_outside_the_changes_own_worktree(tmp_path, capsys) -> None:
    root = _change(tmp_path, branch="main-ish")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 1 and "own worktree" in out["refusals"][0]
    code, out = _run(capsys, factory.cmd_start, _change(tmp_path / "b"), "9", "build")
    assert code == 1, "id 9 doesn't name 008-reopen-drafts"


# ---------------------------------------------------------------- stage


def test_stage_edits_only_the_two_lines(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    before = intent.read_text(encoding="utf-8")
    code, out = _run(capsys, factory.cmd_stage, root, "008", "build")
    assert code == 0 and out["stage"] == "build"
    after = intent.read_text(encoding="utf-8")
    pairs = zip(before.splitlines(), after.splitlines(), strict=True)
    changed = [(a, b) for a, b in pairs if a != b]
    assert [a.split(":")[0] for a, _ in changed] == ["stage", "updated"]
    assert "id: 008" in after, "never round-tripped: 008 stays 008"
    code, out = _run(capsys, factory.cmd_stage, root, "008", "shipped")
    assert code == 1 and "plan, design, build, test" in out["refusals"][0]


def test_handback_marks_its_time(tmp_path, capsys, monkeypatch) -> None:
    """518 R4: each `stage <NNN> test` appends a handback row to `runs/ready-waits.jsonl`, in
    UTF-8 with `\\n` line ends, beside what the file held; another stage, or a refused call,
    writes none, and the printed JSON is as it was."""
    root = _change(tmp_path)
    waits = root / ".sdlc" / "work" / NAME / factory.run_records.READY_WAITS
    waits.parent.mkdir(parents=True, exist_ok=True)
    checks = (
        '{"cause": "checks", "since": "2026-12-21T09:00:00Z", "until": "2026-12-21T09:05:00Z"}\n'
    )
    waits.write_text(checks, encoding="utf-8", newline="\n")
    clock = iter(["2026-12-21T10:00:00Z", "2026-12-21T11:00:00Z", "2026-12-21T12:00:00Z"])
    monkeypatch.setattr(factory, "_utc_now", lambda: next(clock))
    code, out = _run(capsys, factory.cmd_stage, root, "008", "build")
    assert code == 0 and out == {"change": NAME, "stage": "build"}
    assert waits.read_text(encoding="utf-8") == checks, "no mark for another stage"
    for _ in range(2):
        code, out = _run(capsys, factory.cmd_stage, root, "008", "test")
        assert code == 0 and set(out) == {"change", "stage", "cost", "landing"}, out
    code, out = _run(capsys, factory.cmd_stage, root, "008", "shipped")
    assert code == 1 and out["refusals"], out
    assert waits.read_bytes() == (
        checks
        + '{"mark": "handback", "at": "2026-12-21T10:00:00Z"}\n'
        + '{"mark": "handback", "at": "2026-12-21T11:00:00Z"}\n'
    ).encode("utf-8")


HANDED = """\
---
id: {num}
slug: {slug}
tier: 1
impact: minor
stage: {stage}
created: 2026-10-01
updated: 2026-10-02
depends_on: []
origin: self
---

# {num} — {slug}
"""


def _open_change(root: Path, num: str, slug: str, stage: str, files: dict[str, str],
                 ready: bool = False, step: str | None = None) -> Path:  # fmt: skip
    """A change in a worktree of its own beside `root`: at `stage`, `files` changed, READY when
    `ready`, its `runs/step.md` `step` when given."""
    name = f"{num}-{slug}"
    tree = root.parent / name
    _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
    folder = tree / ".sdlc" / "work" / name
    (folder / "runs").mkdir(parents=True)
    (folder / "intent.md").write_text(
        HANDED.format(num=num, slug=slug, stage=stage), encoding="utf-8"
    )
    if ready:
        (folder / "decision.md").write_text("DECISION: READY\n\nIt holds.\n", encoding="utf-8")
    if step is not None:
        (folder / "runs" / "step.md").write_text(step, encoding="utf-8")
    for path, text in files.items():
        (tree / path).write_text(text, encoding="utf-8")
    return tree


def _handing_back(tmp_path: Path) -> tuple[Path, Path]:
    """The base checkout and change 010's worktree, about to be handed back, editing a.txt and
    b.txt, beside four others: 011 ready, sharing a.txt; 012 building in its last round's review,
    sharing b.txt; 013 building in round 1 of 3; 014 at approve, sharing nothing."""
    root = tmp_path / "base"
    root.mkdir()
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    mine = _open_change(root, "010", "mine", "build", {"a.txt": "a\n", "b.txt": "b\n"})
    _open_change(root, "011", "ready", "test", {"a.txt": "a!\n"}, ready=True)
    last = "STEP: review\nROUND: 3\nLIMIT: 3\n"
    _open_change(root, "012", "near", "build", {"b.txt": "b!\n"}, step=last)
    _open_change(root, "013", "far", "build", {"a.txt": "far\n"}, step="STEP: review\nROUND: 1\n"
                 "LIMIT: 3\n")  # fmt: skip
    _open_change(root, "014", "approving", "build", {"c.txt": "c\n"}, step="STEP: approve\n")
    return root, mine


def test_handback_prints_what_landing_now_weighs(tmp_path, capsys, monkeypatch) -> None:
    """614 R13: `stage <NNN> test` prints `landing` beside `cost`: every other change ready or
    nearly ready, with its step, round, limit and the paths it shares with this one, and none that
    is far from ready; the landing gate's measured time, null with too few runs; the machine's
    load, whether it stalls and the gate queue's length. It words no advice."""
    root, mine = _handing_back(tmp_path)
    monkeypatch.setattr(
        factory.machine_pool, "cpu_reading", lambda: {"load": 3.5, "stalled": False}
    )
    code, out = _run(capsys, factory.cmd_stage, mine, "010", "test")
    assert code == 0 and set(out) == {"change", "stage", "cost", "landing"}, out
    landing = out["landing"]
    assert set(landing) == {"others", "gate_seconds", "machine"}, landing
    others = {o["change"]: o for o in landing["others"]}
    assert set(others) == {"011-ready", "012-near", "014-approving"}, others
    assert others["011-ready"]["step"] == "ready" and others["011-ready"]["shares"] == ["a.txt"]
    assert others["012-near"] == {"change": "012-near", "step": "review", "round": 3, "limit": 3,
                                  "shares": ["b.txt"]}  # fmt: skip
    assert others["014-approving"]["shares"] == [], others
    assert landing["gate_seconds"] is None, "fewer than HISTORY_MIN landing gates"
    assert landing["machine"] == {"load": 3.5, "stalled": False, "queue": 0}, landing
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    rows = [{"step": "gate", "level": "land", "scope": "full", "seconds": s}
            for s in (100, 200, 300, 400, 500)]  # fmt: skip
    (common / factory.MACHINE_HISTORY).write_text(
        "".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8"
    )
    monkeypatch.setattr(factory.machine_pool, "cpu_reading", lambda: None)
    code, out = _run(capsys, factory.cmd_stage, mine, "010", "test")
    landing = out["landing"]
    assert landing["gate_seconds"] == factory.measured_seconds(rows, "gate", "land", "full")
    assert landing["gate_seconds"] is not None
    assert landing["machine"] == {"load": None, "stalled": None, "queue": 0}, landing


def test_the_handback_facts_run_nothing_but_git(tmp_path, capsys, monkeypatch) -> None:
    """614 R15: gathering the handback's facts starts no process but `git`, and leaves a dead gate
    ticket where it was, which the queue's own readers remove."""
    root, mine = _handing_back(tmp_path)
    common = Path(_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir"))
    dead = common / factory.run_records.TICKET_NAME.format("gone")
    dead.write_text(json.dumps({"change": "099-gone", "level": "normal", "dependents": 0,
                                "pid": 1, "since": 1.0}), encoding="utf-8")  # fmt: skip
    ran: list[str] = []
    real_run, real_popen = subprocess.run, subprocess.Popen

    def run(argv, *a, **kw):
        ran.append(Path(str(argv[0])).name)
        return real_run(argv, *a, **kw)

    def popen(argv, *a, **kw):
        ran.append(Path(str(argv[0])).name)
        return real_popen(argv, *a, **kw)

    monkeypatch.setattr(subprocess, "run", run)
    monkeypatch.setattr(subprocess, "Popen", popen)
    code, out = _run(capsys, factory.cmd_stage, mine, "010", "test")
    assert code == 0 and out["landing"]["others"], out
    assert ran and set(ran) == {"git"}, ran
    assert dead.is_file(), "the reading removed nothing"


# ---------------------------------------------------------------- verdicts and the loop


def test_nothing_built_yet_is_a_build(tmp_path, capsys) -> None:
    out = _verdicts(_change(tmp_path), capsys)
    assert (out["next"], out["round"], out["built"]) == ("build", 1, 0)


def test_a_build_with_no_review_is_a_review_of_its_round(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _build_report(root, 1)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"]) == ("review", 1)
    assert out["missing"] == FULL


def test_an_incomplete_round_is_reviewed_again_for_the_missing(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _build_report(root, 1)
    _review(root, 1, "code", "VERDICT: PASS")
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["missing"]) == (
        "review",
        1,
        ["security", "test", "behaviour"],
    )


def test_changes_rework_until_the_rounds_run_out(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _round(root, 1, security="CHANGES")
    assert (_verdicts(root, capsys)["next"], _verdicts(root, capsys)["round"]) == ("arbitrate", 1)
    _verified(root, 1, kept=["security: security fix 1"])
    assert (_verdicts(root, capsys)["next"], _verdicts(root, capsys)["round"]) == ("rework", 1)
    # The step the first version got wrong: once the builder has reworked, round 2 is reviewed,
    # not reworked again.
    _build_report(root, 2)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["missing"]) == ("review", 2, FULL)
    _round(root, 2, test="CHANGES")
    _verified(root, 2, kept=["test: test fix 2"])
    assert _verdicts(root, capsys)["next"] == "rework"
    _round(root, 3, test="CHANGES")
    _verified(root, 3, kept=["test: test fix 3"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["exhausted"]) == ("approve", 3, True)
    assert out["rounds"][2]["reviews"]["test"]["changes"] == ["test fix 3"]


def test_all_pass_goes_to_the_approver_then_done(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _round(root, 1)
    out = _verdicts(root, capsys)
    assert (out["next"], out["exhausted"]) == ("approve", False)
    (root / ".sdlc" / "work" / NAME / "decision.md").write_text("DECISION: READY\n\nAll pass.\n")
    out = _verdicts(root, capsys)
    assert (out["next"], out["decision"]) == ("done", "READY")


def test_a_decision_at_stage_build_is_handed_back_before_done(tmp_path, capsys) -> None:
    """272: a readable decision at `stage: build` reads `handback`, the move to `stage: test` a
    step the loop names; once `stage test` has run, `done`. `verdicts` never moves the stage."""
    root = _change(tmp_path, stage="build")
    _round(root, 1)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").write_text("DECISION: READY\n\nAll pass.\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["decision"], out["round"]) == ("handback", "READY", None), out
    assert "stage: build" in (folder / "intent.md").read_text(encoding="utf-8")
    _run(capsys, factory.cmd_stage, root, "008", "test")
    assert _verdicts(root, capsys)["next"] == "done"


DECIDED = {
    "READY": "DECISION: READY\n\nAll pass.\n",
    "ESCALATE": (
        "DECISION: ESCALATE\n\nWhy.\n\n- ESCALATED: look: the drawer reads oddly\n"
        "  - RISK: low: a phone user squints\n"
    ),
}


def _late_build_stop(out: dict, n: int) -> None:
    """The reading of a builder report written after `decision.md` (406 R5)."""
    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    [late] = [p for p in out["problems"] if f"build/round-{n}.md" in p]
    assert "after decision.md" in late and "no gate or reviewer" in late, late
    assert "/sdlc:ship 008" in late, late


@pytest.mark.parametrize("decision", ["READY", "ESCALATE"])
@pytest.mark.parametrize("stage", ["build", "test"])
def test_a_build_after_the_decision_stops_the_run(tmp_path, capsys, stage, decision) -> None:
    """406 R5: a `decision.md` and a builder report newer than the last review round is a stop
    naming the report and `/sdlc:ship`, never `handback`, `precheck` or `done`; so is a report no
    review round has read at all."""
    root = _change(tmp_path, stage=stage)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    (folder / "decision.md").write_text(DECIDED[decision], encoding="utf-8")
    assert _verdicts(root, capsys)["next"] in ("handback", "done")
    _build_report(root, 2)
    _late_build_stop(_verdicts(root, capsys), 2)
    (folder / "checks.md").write_text("# Checks\n\n## It runs\n\n```sh\ntrue\n```\n", "utf-8")
    _late_build_stop(_verdicts(root, capsys), 2)
    root = _change(tmp_path / "unreviewed", stage=stage)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    (folder / "decision.md").write_text(DECIDED[decision], encoding="utf-8")
    _late_build_stop(_verdicts(root, capsys), 1)


def test_369_a_default_answered_after_ready_never_hands_back_unreviewed(
    tmp_path, capsys, monkeypatch
) -> None:
    """406 R6, #369: a READY carrying the builder's open default D2 with `- CONFIRM:`, D2 then
    answered by the person: `decided` is refused, no round 2 is written, and the run hands back
    round 1's reviewed build; a round 2 written anyway, as the old code did, is the R5 stop."""
    root = _change(tmp_path, stage="build")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, "- DECISION: [default] Keep drafts 30 days? Going ahead with 30.\n",
                  "- DECISION: [default] Log the draft id? Assuming no.\n")  # fmt: skip
    _run(capsys, factory.cmd_decisions, root, "008")
    _round(root, 1)
    (folder / "decision.md").write_text(
        "DECISION: READY\n\nAll pass.\n\n- SETTLED: D1: spec R4 keeps drafts 30 days\n"
        "- CONFIRM: D2: assumed no logging; the landing's yes is enough\n"
        "\n- IMPACT: minor — a test change\n",
        encoding="utf-8",
    )
    _run(capsys, factory.cmd_decisions, root, "008")
    out = _verdicts(root, capsys)
    assert (out["next"], out["assumed"]) == ("handback", ["D2"]), out
    ledger = folder / "decisions.md"
    text = ledger.read_text(encoding="utf-8")
    ledger.write_text(text.replace("- [ ] D2", "- [x] D2").replace(
        "Assuming no.", "Assuming no. → decided: yes, log it"), encoding="utf-8")  # fmt: skip
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    calls: list = []
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: calls.append(argv))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D2")
    assert code == 1 and "decision.md" in out["refusals"][0], out
    assert calls == [] and not (folder / "build" / "round-2.md").exists()
    out = _verdicts(root, capsys)
    assert (out["next"], out["decision"], out["built"]) == ("handback", "READY", 1), out
    _build_report(root, 2, "Logged the draft id, as D2's answer says.\n")
    _late_build_stop(_verdicts(root, capsys), 2)


def test_verdicts_names_precheck_before_handback(tmp_path, capsys) -> None:
    """308 R8: the decision in at `stage: build`, a change with a `checks.md` and no vouched
    accept attempt on the build as it stands reads `precheck`; once one is recorded (a held one
    too), `handback`; a build changed since, or a record the script didn't write, `precheck`
    again. Without a `checks.md`, `handback`, as before."""
    root = _change(tmp_path, stage="build")
    _round(root, 1)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").write_text("DECISION: READY\n\nAll pass.\n", encoding="utf-8")
    assert _verdicts(root, capsys)["next"] == "handback", "no checks.md"
    (folder / "checks.md").write_text("# Checks\n\n## It runs\n\n```sh\ntrue\n```\n", "utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["decision"], out["round"]) == ("precheck", "READY", None), out
    assert "precheck" in factory.STEPS
    build = factory.accept_build(root, folder)
    assert factory._write_accept(root, folder, "HELD", "Held: x", build, [])[1] is None
    assert _verdicts(root, capsys)["next"] == "handback"
    (root / "README.md").write_text("a repo, changed\n", encoding="utf-8")
    assert _verdicts(root, capsys)["next"] == "precheck", "a build changed since"
    record = factory.accept_path(folder)
    text = record.read_text(encoding="utf-8")
    record.write_text(
        text.replace("Build: " + build, "Build: " + factory.accept_build(root, folder))
    )
    assert _verdicts(root, capsys)["next"] == "precheck", "a record the script didn't write"


def test_a_reply_without_a_verdict_stops_the_run(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _round(root, 1)
    _review(root, 1, "code", "Looks fine to me!")
    out = _verdicts(root, capsys)
    assert out["next"] == "stop" and "round-1/code.md" in out["problems"][0]
    (root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "code.md").write_text(
        "VERDICT: PASS\n"
    )
    (root / ".sdlc" / "work" / NAME / "decision.md").write_text("Ship it\n")
    out = _verdicts(root, capsys)
    assert out["next"] == "stop" and "decision.md" in out["problems"][0]


def test_work_on_an_answer_after_a_passing_round_is_reviewed(tmp_path, capsys) -> None:
    """A reviewer's decision in an otherwise passing round: the person answers, the builder acts
    on it, and that work is a new round to review, never straight to the approver."""
    root = _change(tmp_path)
    _round(root, 1)
    review = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "code.md"
    review.write_text(review.read_text() + "- DECISION: [blocking] Soft delete or hard?\n")
    _run(capsys, factory.cmd_decisions, root, "008")
    assert _verdicts(root, capsys)["next"] == "decide"
    ledger = root / ".sdlc" / "work" / NAME / "decisions.md"
    ledger.write_text(
        ledger.read_text().replace("- [ ] D1", "- [x] D1").replace("hard?", "hard? → decided: soft")
    )
    _build_report(root, 2)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"]) == ("review", 2)


def test_reviews_without_a_build_report_are_a_problem(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _review(root, 1, "code", "VERDICT: PASS")
    out = _verdicts(root, capsys)
    assert out["next"] == "stop" and "no build/round-1.md" in out["problems"][0]


def test_head_moving_stops_the_run(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    head = _git(root, "rev-parse", "--short", "HEAD")
    assert _verdicts(root, capsys, head)["next"] == "build"
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "an agent committed")
    out = _verdicts(root, capsys, head)
    assert out["next"] == "stop" and out["head_moved"] is True
    assert "no agent may commit" in out["problems"][0]


# ---------------------------------------------------------------- the stop record (085)


def _stopped(root: Path) -> Path:
    return root / ".sdlc" / "work" / NAME / factory.run_records.STOPPED


@pytest.mark.portable
def test_record_writes_a_stop_and_removes_it_once_clear(tmp_path, capsys) -> None:
    """R1: a stopped reading leaves the record, a clear one takes it away."""
    root = _change(tmp_path)
    _round(root, 1)
    _review(root, 1, "code", "Looks fine to me!")
    code, out = _record(root, capsys, _head(root))
    assert code == 0 and out["next"] == "stop"
    assert _stopped(root).is_file(), "a stopped reading leaves no record"
    _review(root, 1, "code", "VERDICT: PASS")
    code, out = _record(root, capsys, _head(root))
    assert out["next"] == "approve" and not _stopped(root).exists(), "a clear reading keeps it"
    code, out = _record(root, capsys, _head(root))
    assert code == 0 and not _stopped(root).exists(), "removing what isn't there is fine"


@pytest.mark.portable
def test_the_record_is_verdicts_own_reading(tmp_path, capsys) -> None:
    """R2: every problem word for word, in its order, and the way the call named."""
    root = _change(tmp_path)
    _round(root, 1)
    _review(root, 1, "code", "Looks fine to me!")
    _review(root, 1, "test", "Also fine.\nwith a second line")
    (root / ".sdlc" / "work" / NAME / "decision.md").write_text("Ship it\n", encoding="utf-8")
    _, out = _record(root, capsys, _head(root))
    assert len(out["problems"]) == 3, out["problems"]
    lines = _stopped(root).read_text(encoding="utf-8").splitlines()
    assert lines[0] == f"STOPPED: {out['way']}"
    found = [m.group(1) for m in map(factory.run_records.PROBLEM_RE.match, lines) if m]
    assert found == out["problems"]
    assert _stopped(root).read_text(encoding="utf-8") == factory.stop_text(
        NAME, out["way"], out["problems"]
    )


@pytest.mark.portable
def test_a_problem_spanning_lines_is_one_line_of_the_record() -> None:
    text = factory.stop_text(NAME, "rerun", ["one\nproblem", "two"])
    assert [
        m.group(1) for m in map(factory.run_records.PROBLEM_RE.match, text.splitlines()) if m
    ] == [
        "one problem",
        "two",
    ]
    assert factory.run_records.STOPPED_RE.match(text.splitlines()[0]).group(1) == "rerun"
    nxt = [m.group(1) for m in map(factory.run_records.NEXT_RE.match, text.splitlines()) if m]
    assert nxt == [factory.WAYS["rerun"].format(id="008")]


@pytest.mark.portable
def test_each_way_on_fits_two_lines_at_phone_width() -> None:
    """120 (2026-11-17-82): a stop's `NEXT:` is the command and a few words, two lines at most of
    a 390px card's 12px monospace, and still names the command that moves the run on; the longer
    sentence is `WAYS_WHY`'s, in the record's body."""
    assert set(factory.WAYS) == set(factory.WAYS_WHY) == {
        "ship", "mend", "rerun", "parked", "reask", "hand"
    }  # fmt: skip
    # A `parked` stop names what is held and by whom (222 R9), here a short resource and holder.
    words = {"id": "008", "resource": "staging db", "holder": "219-other"}
    for way, text in factory.WAYS.items():
        line = text.format(**words)
        assert len(line) <= 90, (way, len(line))
        # A park's way on is freeing what it waits on: shipping by hand would gate it busy again.
        assert way == "parked" or "/sdlc:ship 008" in line, way
        # `hand` is the one way no rerun moves (264 R10): it never names one.
        assert way in ("ship", "hand") or "/sdlc-factory:build 008" in line, way
        assert len(line) < len(factory.WAYS_WHY[way].format(**words)), way
        # Round 1's ux: the person reads both, so neither says the factory's word for asking again.
        assert "mend" not in line and "mend" not in factory.WAYS_WHY[way], way


@pytest.mark.portable
def test_stop_text_writes_every_way() -> None:
    """264 R10: every way has its `NEXT:` and its sentence, and reads back through both copies of
    `STOPPED_RE`; `hand` never names `/sdlc-factory:build`, and a record holding an old `rerun`
    still reads."""
    for way in factory.WAYS:
        text = factory.stop_text(NAME, way, ["it broke"])
        lines = text.splitlines()
        assert factory.run_records.STOPPED_RE.match(lines[0]).group(1) == way, way
        assert sdlc.run_records.STOPPED_RE.match(lines[0]).group(1) == way, way
        words = {"id": "008", "resource": "the resource", "holder": "unknown"}
        assert lines[1] == f"NEXT: {factory.WAYS[way].format(**words)}", way
        assert factory.WAYS_WHY[way].split()[0] in text, way
    hand = factory.stop_text(NAME, "hand", ["it broke"])
    assert "/sdlc-factory:build" not in hand and "/sdlc:ship 008" in hand
    assert "/sdlc-factory:build 008" in factory.WAYS["reask"].format(id="008")
    old = "STOPPED: rerun\nNEXT: fix it\n\n- PROBLEM: it broke\n"
    assert sdlc.run_records.STOPPED_RE.match(old.splitlines()[0]).group(1) == "rerun"


@pytest.mark.portable
def test_verdicts_alone_writes_nothing(tmp_path, capsys) -> None:
    """R3: without the flag the folder is left byte for byte, a record in it included."""
    root = _change(tmp_path)
    _round(root, 1)
    _review(root, 1, "code", "Looks fine to me!")
    record = _stopped(root)
    record.parent.mkdir(parents=True, exist_ok=True)
    record.write_text("left as it was\n", encoding="utf-8")
    folder = root / ".sdlc" / "work" / NAME

    def tree() -> dict:
        return {p: p.read_bytes() for p in folder.rglob("*") if p.is_file()}

    before = tree()
    assert _verdicts(root, capsys, _head(root))["next"] == "stop"
    assert tree() == before, "a stopped reading wrote"
    _review(root, 1, "code", "VERDICT: PASS")
    before = tree()
    assert _verdicts(root, capsys, _head(root))["next"] == "approve"
    assert tree() == before


@pytest.mark.portable
def test_record_without_a_head_is_refused(tmp_path, capsys) -> None:
    """R3: a call that can't see a HEAD move never removes a HEAD-moved stop."""
    root = _change(tmp_path)
    code, out = _run(capsys, factory.cmd_verdicts, root, "008", None, True)
    assert code == 1 and "--head" in out["refusals"][0]
    assert not _stopped(root).exists()


@pytest.mark.portable
def test_a_stop_names_its_way(tmp_path, capsys) -> None:
    """R4: HEAD moved is ship, a missing evidence alone is mend, anything else is rerun. A reply
    with no verdict is a mend too (301), and so is a CHANGES that lists no change (419 R1); a
    review with no build report for its round is no reply to mend."""
    root = _change(tmp_path / "verdict")
    _round(root, 1)
    _review(root, 1, "code", "Looks fine to me!")
    assert _verdicts(root, capsys)["way"] == "mend"
    _review(root, 1, "code", "VERDICT: CHANGES")
    assert _verdicts(root, capsys)["way"] == "mend"
    _review(root, 1, "code", "VERDICT: PASS")
    _review(root, 2, "code", "VERDICT: PASS")
    assert _verdicts(root, capsys)["way"] == "rerun"

    root = _change(tmp_path / "evidence")
    _report(root, 1, "Built it. The gate passed.\n")
    assert _verdicts(root, capsys)["way"] == "mend"
    _round(root, 1)
    _report(root, 1, "Built it. The gate passed.\n")
    behaviour = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "behaviour.md"
    behaviour.write_text("VERDICT: PASS\n\n## Notes\n\nIt ran fine.\n", encoding="utf-8")
    _recorded(behaviour)  # its session ran no command (563)
    out = _verdicts(root, capsys)
    assert (out["way"], len(out["problems"])) == ("mend", 2)
    _review(root, 2, "code", "VERDICT: PASS")
    assert _verdicts(root, capsys)["way"] == "rerun", "a missing evidence and another problem"

    root = _change(tmp_path / "moved")
    head = _head(root)
    _report(root, 1, "Built it.\n")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "an agent committed")
    _, out = _record(root, capsys, head)
    assert out["way"] == "ship"
    assert "/sdlc:ship 008" in _stopped(root).read_text(encoding="utf-8")

    assert "way" not in _verdicts(_change(tmp_path / "clear"), capsys), "only a stop has a way"


def test_a_third_red_gate_names_rerun(tmp_path, capsys) -> None:
    """R4, the fourth fixture: a third red gate in a round is fixed by its cause, then rerun."""
    root = _change(tmp_path)
    _gate_config(root, "exit 3")
    _build_report(root, 1)
    for _ in range(factory.GATE_FIXES):
        _gate(root, capsys)
        _fixed(root)
    _gate(root, capsys)
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "rerun")


@pytest.mark.portable
def test_a_stale_record_never_stops_the_loop(tmp_path, capsys) -> None:
    """R5: the loop reads the rounds alone; the next recording call clears what was left."""
    root = _change(tmp_path)
    _build_report(root, 1)
    _stopped(root).parent.mkdir(parents=True, exist_ok=True)
    _stopped(root).write_text(factory.stop_text(NAME, "rerun", ["old"]), encoding="utf-8")
    assert _verdicts(root, capsys)["next"] == "review"
    _, out = _record(root, capsys, _head(root))
    assert out["next"] == "review" and not _stopped(root).exists()


@pytest.mark.portable
def test_the_supervisor_records_each_reading() -> None:
    """R14: the build skill's `verdicts` call records, and the skill never edits the record."""
    skill = (ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md").read_text("utf-8")
    calls = [
        line
        for line in skill.splitlines()
        if "factory.py verdicts <" in line and not line.lstrip().startswith("- 'Bash(")
    ]
    assert calls and all("--head <head> --record" in line for line in calls), calls
    assert "runs/stopped.md" in skill


def test_carry_writes_the_unresolved_changes_to_notes_once(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _round(root, 1, code="CHANGES", security="CHANGES")
    code, out = _run(capsys, factory.cmd_carry, root, "008")
    assert code == 0 and out["added"] == ["code: code fix 1", "security: security fix 1"]
    notes = (root / ".sdlc" / "work" / NAME / "notes.md").read_text(encoding="utf-8")
    assert "- [ ] code: code fix 1\n" in notes and "- [ ] security: security fix 1\n" in notes
    assert _run(capsys, factory.cmd_carry, root, "008")[1]["added"] == [], "never twice"
    items = sdlc.open_items(root / ".sdlc" / "work" / NAME)
    assert [i["text"] for i in items] == ["code: code fix 1", "security: security fix 1"]


# ---------------------------------------------------------------- sdlc reads it like any other


def test_sdlc_reads_a_factory_built_change_like_any_other(tmp_path) -> None:
    root = _change(tmp_path, stage="test")
    _round(root, 1)
    _build_report(root, 1, "- DECISION: [default] Paginate at 50? Assuming 50.\n")
    assert factory.cmd_decisions(root, "008") == 0, "a ledger in the folder too"
    (root / ".sdlc" / "work" / NAME / "decision.md").write_text("DECISION: READY\n\nAll pass.\n")
    a = sdlc.analyze(root)
    assert a["problems"] == []
    [rec] = a["changes"]
    assert (rec["id"], rec["tier"], rec["stage"], rec["impact"]) == ("008", 2, "test", "minor")
    assert rec["unfilled"] == [] and rec["undone"] == []
    # Shipped and closed the way close leaves it, the outer loops read it unchanged.
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    intent.write_text(intent.read_text().replace("stage: test", "stage: shipped"))
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "ship 008")
    _git(root, "rm", "-r", "-q", f".sdlc/work/{NAME}")
    _git(root, "commit", "-q", "-m", f"Close {NAME}")
    _git(root, "branch", "-q", "-f", "main", "HEAD")
    [closed] = sdlc.closed_changes(root, None, "main")
    assert (closed["name"], closed["impact"], closed["problems"]) == (NAME, "minor", [])


# ---------------------------------------------------------------- verified rework


def test_a_change_is_verified_before_any_rework(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _round(root, 1, code="CHANGES", security="CHANGES")
    assert _verdicts(root, capsys)["next"] == "arbitrate"
    _verified(root, 1, kept=["code: code fix 1"], dropped=["security: security fix 1"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"]) == ("rework", 1)
    verified = out["rounds"][0]["verified"]
    assert verified["kept"] == [{"role": "code", "change": "code fix 1"}]
    assert verified["dropped"] == [
        {"role": "security", "change": "security fix 1", "why": "not in the code"}
    ]


def test_a_round_whose_changes_are_all_dropped_goes_to_the_approver(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _round(root, 1, code="CHANGES")
    _verified(root, 1, dropped=["code: code fix 1"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["exhausted"]) == ("approve", False)


@pytest.mark.parametrize(
    "kept, dropped, problem",
    [
        ([], [], "answers code: code fix 1 0 times, not once"),
        (["code: code fix 1"], ["code: code fix 1"], "answers code: code fix 1 2 times"),
        (["code: code fix 1", "test: made up"], [], "test: made up, which no review"),
    ],
)
def test_every_change_is_answered_exactly_once(tmp_path, capsys, kept, dropped, problem) -> None:
    root = _change(tmp_path)
    _round(root, 1, code="CHANGES")
    _verified(root, 1, kept=kept, dropped=dropped)
    out = _verdicts(root, capsys)
    assert out["next"] == "stop" and any(problem in p for p in out["problems"]), out["problems"]


def test_the_verify_prompt_numbers_each_change_once(tmp_path) -> None:
    root = _change(tmp_path)
    _build_report(root, 1)
    _review(root, 1, "test", "VERDICT: CHANGES", "src/a.py:1: test it", "src/a.py:1: test it")
    _review(root, 1, "code", "VERDICT: CHANGES", "src/a.py:2: name it", "src/b.py:3: split it")
    _review(root, 1, "security", "VERDICT: PASS")
    _review(root, 1, "behaviour", "VERDICT: PASS", "src/c.py:4: not asked, the verdict passed")
    folder = root / ".sdlc" / "work" / NAME
    state, _ = factory.run_state.loop_state(root, "008", None)
    prompt, target, _ = factory._task(root, folder, state, "arbitrate", "arbiter", None)
    listed = [line for line in prompt.splitlines() if line.startswith("- ")]
    assert listed == [
        "- C1: code: src/a.py:2: name it",
        "- C2: code: src/b.py:3: split it",
        "- C3: test: src/a.py:1: test it",
    ]
    assert target.name == "verified.md"


def test_the_landings_verify_prompt_numbers_as_its_read_does(tmp_path) -> None:
    """The landing's prompt and `land-verdicts`' read number one set of changes: the `CHANGES`
    verdicts' lines, in `REVIEWERS` order, whatever order the files are found in."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    land = folder / "reviews" / "land-1"
    land.mkdir(parents=True)
    texts = {
        "test": "VERDICT: CHANGES\n- CHANGE: src/a.py:1: test it\n",
        "behaviour": "VERDICT: PASS\n- CHANGE: src/c.py:4: not asked\n",
        "code": "VERDICT: CHANGES\n- CHANGE: src/a.py:2: name it\n",
    }
    for role, text in texts.items():
        (land / f"{role}.md").write_text(text, encoding="utf-8")
    prompt, _, _ = factory._land_task(root, folder, "land-arbitrate", "arbiter")
    listed = [line for line in prompt.splitlines() if line.startswith("- ")]
    assert listed == ["- C1: code: src/a.py:2: name it", "- C2: test: src/a.py:1: test it"]
    (land / "verified.md").write_text("- KEPT: code: C1: x\n- DROPPED: test: C2: y — z\n")
    reviews = {
        role: {"verdict": t.split()[1], "changes": [t.split("CHANGE: ")[1].strip()]}
        for role, t in texts.items()
    }
    verified, problems = factory.read_verified(land / "verified.md", 1, reviews)
    assert problems == [] and verified["kept"] == [
        {"role": "code", "change": "src/a.py:2: name it"}
    ]


def test_an_answer_by_id_takes_the_reviewers_text(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _build_report(root, 1)
    _review(root, 1, "code", "VERDICT: CHANGES", "src/a.py:2: name it", "src/b.py:3: split it")
    for role in ("security", "test", "behaviour"):
        _review(root, 1, role, "VERDICT: PASS")
    folder = root / ".sdlc" / "work" / NAME / "reviews" / "round-1"
    (folder / "verified.md").write_text(
        "- KEPT: code: C2: the function does two things\n"
        "- DROPPED: code: C1: a rename — the name is the module's own\n",
        encoding="utf-8",
    )
    out = _verdicts(root, capsys)
    assert out["problems"] == [] and (out["next"], out["round"]) == ("rework", 1)
    verified = out["rounds"][0]["verified"]
    assert verified["kept"] == [{"role": "code", "change": "src/b.py:3: split it"}]
    assert verified["dropped"] == [
        {"role": "code", "change": "src/a.py:2: name it", "why": "the name is the module's own"}
    ]
    _, carried = _run(capsys, factory.cmd_carry, root, "008")
    assert carried["added"] == ["code: src/b.py:3: split it"]
    state, _ = factory.run_state.loop_state(root, "008", None)
    prompt, _, _ = factory._task(
        root, root / ".sdlc" / "work" / NAME, state, "rework", "builder", None
    )
    assert "- code: src/b.py:3: split it" in prompt, "the builder gets the reviewer's words"
    assert "two things" not in prompt and "name it" not in prompt


def test_an_answer_in_its_own_words_resolves_by_its_lead(tmp_path, capsys) -> None:
    """A round as the factory's first real run wrote it: one change, dropped, the arbiter's
    summary of it in place of the reviewer's two sentences. Its files, as they are."""
    root = _change(tmp_path)
    _build_report(root, 1)
    for role in ("security", "test", "behaviour"):
        _review(root, 1, role, "VERDICT: PASS")
    folder = root / ".sdlc" / "work" / NAME / "reviews" / "round-1"
    for name in ("code.md", "verified.md"):
        text = (ROOT / "tests" / "fixtures" / "verified-in-own-words" / name).read_text()
        (folder / name).write_text(text, encoding="utf-8")
    out = _verdicts(root, capsys)
    assert out["problems"] == [] and out["next"] == "approve", out["problems"]
    verified = out["rounds"][0]["verified"]
    asked = out["rounds"][0]["reviews"]["code"]["changes"]
    assert verified["kept"] == [] and [d["change"] for d in verified["dropped"]] == asked
    assert verified["dropped"][0]["why"].startswith("The attribution matches the history.")


@pytest.mark.parametrize(
    "answers, problem",
    [
        (["KEPT: code: C9: made up"], "answers code: C9, which no change of round 1 is"),
        (["KEPT: test: C1: wrong role"], "answers test: C1, which is code's change, not test's"),
        (["KEPT: code: src/a.py:9: reworded"], "src/a.py:9: reworded, which no review of round 1"),
        (["KEPT: code: src/b.py:3: reworded"], "whose lead src/b.py:3 2 of code's changes"),
        (["KEPT: code: C1: once", "DROPPED: code: src/a.py:2: name it — no"], "name it 2 times"),
    ],
)
def test_an_answer_that_names_no_one_change_is_a_stop(tmp_path, capsys, answers, problem) -> None:
    root = _change(tmp_path)
    _build_report(root, 1)
    _review(
        root, 1, "code", "VERDICT: CHANGES",
        "src/a.py:2: name it", "src/b.py:3: split it", "src/b.py:3: and test it",
    )  # fmt: skip
    for role in ("security", "test", "behaviour"):
        _review(root, 1, role, "VERDICT: PASS")
    folder = root / ".sdlc" / "work" / NAME / "reviews" / "round-1"
    (folder / "verified.md").write_text("".join(f"- {a}\n" for a in answers), encoding="utf-8")
    out = _verdicts(root, capsys)
    assert out["next"] == "stop" and any(problem in p for p in out["problems"]), out["problems"]
    assert any("0 times, not once" in p for p in out["problems"]), "the rest go unanswered"


def test_carry_takes_the_kept_changes_and_the_pre_existing_problems(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _round(root, 1, code="CHANGES", security="CHANGES")
    review = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "test.md"
    review.write_text(review.read_text() + "- PREEXISTING: src/old.py:3: an unclosed file\n")
    _verified(root, 1, kept=["code: code fix 1"], dropped=["security: security fix 1"])
    _, out = _run(capsys, factory.cmd_carry, root, "008")
    assert out["added"] == ["code: code fix 1", "pre-existing: src/old.py:3: an unclosed file"]


@pytest.mark.parametrize(
    ("role", "text", "found"),
    [
        ("code", "[context] docs/a.md:3: old flag", ("context", "docs/a.md:3: old flag")),
        ("code", "[cost] src/a.py:1: one caller", ("cost", "src/a.py:1: one caller")),
        ("security", "[correctness] src/a.py:2: wrong", ("correctness", "src/a.py:2: wrong")),
        ("code", "src/a.py:1: no tag", ("correctness", "src/a.py:1: no tag")),
        ("security", "src/a.py:1: no tag", ("contract", "src/a.py:1: no tag")),
        ("test", "[style] src/a.py:1: unknown", ("correctness", "[style] src/a.py:1: unknown")),
        ("security", "[style] src/a.py:1: unknown", ("contract", "[style] src/a.py:1: unknown")),
    ],
)  # fmt: skip
def test_a_finding_takes_its_tagged_pass_else_its_roles(role, text, found) -> None:
    """A line may open with one of the four passes; otherwise, or with any other tag left in its
    text, its role's: `security` is contract, every other reviewer correctness."""
    assert factory.finding_pass(role, text) == found
    if not text.startswith("[style]"):
        assert factory._change_path(text) == found[1].split(":", 1)[0], "a tag is no path"
    assert factory.run_records.CHANGE_RE.pattern == r"^\s*- CHANGE:\s*(.+?)\s*$", "unchanged"


def test_nits_are_read_and_never_verified(tmp_path) -> None:
    """A reviewer's `- NIT:` lines are read apart from its changes: they never make a verdict
    CHANGES, never reach the arbiter and are never reworked."""
    root = _change(tmp_path)
    _build_report(root, 1)
    _review(root, 1, "code", "VERDICT: CHANGES", "src/a.py:2: name it")
    review = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "code.md"
    review.write_text(review.read_text() + "- NIT: src/a.py:9: a long line\n")
    _review(root, 1, "security", "VERDICT: PASS")
    sec = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "security.md"
    sec.write_text(sec.read_text() + "- NIT: [cost] src/b.py:1: a helper with one caller\n")
    for role in ("test", "behaviour"):
        _review(root, 1, role, "VERDICT: PASS")
    folder = root / ".sdlc" / "work" / NAME
    [r1], problems = factory.read_rounds(folder, FULL)
    assert problems == []
    assert r1["reviews"]["code"]["changes"] == ["src/a.py:2: name it"]
    unweighed = {"theme": None, "cost": None, "value": None}
    assert r1["reviews"]["code"]["nits"] == [{"text": "src/a.py:9: a long line", **unweighed}]
    assert r1["reviews"]["security"] == {
        "verdict": "PASS", "changes": [], "preexisting": [],
        "nits": [{"text": "[cost] src/b.py:1: a helper with one caller", **unweighed}],
    }  # fmt: skip
    state, _ = factory.run_state.loop_state(root, "008", None)
    prompt, _, _ = factory._task(root, folder, state, "arbitrate", "arbiter", None)
    assert "a long line" not in prompt and "one caller" not in prompt
    assert [line for line in prompt.splitlines() if line.startswith("- ")] == [
        "- C1: code: src/a.py:2: name it"
    ]


def test_a_nit_is_read_with_its_weights(tmp_path) -> None:
    """129 R1: a nit's trailing `{theme cost value}` is read as its weights and taken off its
    text; a line without them, or with words the rubric doesn't have, is read as it is."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    _review(root, 1, "code", "VERDICT: PASS")
    review = folder / "reviews" / "round-1" / "code.md"
    review.write_text(
        review.read_text()
        + "- NIT: src/a.py:9: a long line {style S low}\n"
        + "- NIT: [cost] src/b.py:1: one caller  {refactor M med}  \n"
        + "- NIT: src/c.py:2: no weights\n"
        + "- NIT: src/d.py:3: odd {style XL low}\n"
    )
    [r1], problems = factory.read_rounds(folder, ["code"])
    assert problems == []
    assert r1["reviews"]["code"]["nits"] == [
        {"text": "src/a.py:9: a long line", "theme": "style", "cost": "S", "value": "low"},
        {"text": "[cost] src/b.py:1: one caller", "theme": "refactor", "cost": "M",
         "value": "med"},
        {"text": "src/c.py:2: no weights", "theme": None, "cost": None, "value": None},
        {"text": "src/d.py:3: odd {style XL low}", "theme": None, "cost": None, "value": None},
    ]  # fmt: skip


def test_the_nit_words_are_sdlcs() -> None:
    """129: the cost and value words a filed nit may hold are copies of `sdlc.py`'s."""
    assert factory.NIT_COSTS == sdlc.NIT_COSTS
    assert factory.NIT_VALUES == sdlc.NIT_VALUES


def _two_rounds(root: Path) -> Path:
    """Two reviewed rounds: kept, dropped, pre-existing and nit lines, and a kept change round 2
    asks for again word for word."""
    folder = root / ".sdlc" / "work" / NAME
    for n in (1, 2):
        _build_report(root, n)
    _review(root, 1, "code", "VERDICT: CHANGES", "src/a.py:1: fix a",
            "[context] docs/x.md:3: says the old flag")  # fmt: skip
    _review(root, 1, "security", "VERDICT: CHANGES", "src/b.py:2: escape it")
    _review(root, 1, "test", "VERDICT: PASS")
    test = folder / "reviews" / "round-1" / "test.md"
    test.write_text(
        test.read_text()
        + "- PREEXISTING: src/old.py:3: an unclosed file\n- NIT: src/a.py:9: a long line\n"
    )
    _review(root, 1, "behaviour", "VERDICT: PASS")
    _verified(root, 1,
              kept=["code: src/a.py:1: fix a", "code: [context] docs/x.md:3: says the old flag"],
              dropped=["security: src/b.py:2: escape it"])  # fmt: skip
    _review(root, 2, "code", "VERDICT: CHANGES", "[context] docs/x.md:3: says the old flag")
    for role in ("security", "test", "behaviour"):
        _review(root, 2, role, "VERDICT: PASS")
    _verified(root, 2, kept=["code: [context] docs/x.md:3: says the old flag"])
    return folder


def test_carry_writes_each_agent_finding_once_by_its_role(tmp_path, capsys) -> None:
    """114 R7: every distinct finding of every complete round, once, by its role, ranked and
    disposed by what became of it, in a findings.md core reads with no problem."""
    root = _change(tmp_path)
    folder = _two_rounds(root)
    test2 = folder / "reviews" / "round-2" / "test.md"
    test2.write_text(test2.read_text() + "- NIT: src/t.py:4: a vague name {tests M med}\n")
    code, out = _run(capsys, factory.cmd_carry, root, "008")
    assert code == 0 and out["findings"] == 6
    text = (folder / "findings.md").read_text(encoding="utf-8")
    assert text.startswith(factory.FINDINGS_HEAD)
    found = sdlc.findings_entries(folder)
    assert found["problems"] == [] and found["open"] == [] and found["fix"] == []
    rows = [(e["id"], e["rank"], e["pass"], e["disposition"], e["by"], e["evidence"], e["class"])
            for e in found["entries"]]  # fmt: skip
    assert rows == [
        ("F1", "important", "correctness", "fixed", "code", "src/a.py:1", "code review, round 1"),
        ("F2", "important", "context", "recorded", "code", "docs/x.md:3", "code review, round 1"),
        ("F3", "important", "contract", "wrong", "security", "src/b.py:2",
         "security review, round 1"),
        ("F4", "preexisting", "correctness", "recorded", "test", "src/old.py:3",
         "test review, round 1"),
        ("F5", "nit", "correctness", "minor", "test", "src/a.py:9", "test review, round 1"),
        ("F6", "nit", "correctness", "recorded", "test", "src/t.py:4", "test review, round 2"),
    ]  # fmt: skip
    entries = found["entries"]
    assert entries[2]["reason"] == "not in the code"
    assert entries[4]["reason"] == "raised by an agent; not weighed or filed"
    assert text.count("says the old flag") == 2, "its heading and body once: round 2 repeats it"
    # 129 R7: a nit to file carries its weights, which core's parser passes over.
    f6 = text.split("## F6.", 1)[1]
    assert "Disposition: recorded\nTheme: tests\nCost: M\nValue: med\nBy: test\n" in f6
    assert "{tests M med}" not in text, "the weights are read off the nit's text"
    assert "Theme:" not in text.split("## F6.", 1)[0], "only a nit to file has them"
    assert sdlc.findings_trailer(entries).endswith(" agents=6 passes=0 passes_wrong=0")
    assert "fixed=0" in sdlc.findings_trailer(entries), "an agent's nit is never ship's count"


def _nits(root: Path, n: int, role: str, *nits: str) -> None:
    """Add `- NIT:` lines to round `n`'s `role` review."""
    path = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}" / f"{role}.md"
    path.write_text(path.read_text() + "".join(f"- NIT: {x}\n" for x in nits))


def _reworked(root: Path, *nits: str) -> Path:
    """Round 1: code asks for a change the arbiter keeps and raises `nits`; round 2, the rework,
    every reviewer passes and raises none."""
    _round(root, 1, code="CHANGES")
    _nits(root, 1, "code", *nits)
    _verified(root, 1, kept=["code: code fix 1"])
    _round(root, 2)
    return root / ".sdlc" / "work" / NAME


def _rows(folder: Path) -> list[tuple]:
    found = sdlc.findings_entries(folder)
    assert found["problems"] == [], found["problems"]
    return [(e["rank"], e["disposition"], e["evidence"], e["reason"]) for e in found["entries"]]


def test_carry_disposes_each_nit_by_its_weights(tmp_path, capsys) -> None:
    """129 R2, 230 R5: the script, never a model, turns each nit's weights into its disposition:
    an `S` or `M` of `med` value is recorded to file, of `low` value minor, `high` value an
    important finding and `L` cost an idea, both carried to notes.md, and a nit without weights
    minor, as before."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    _nits(
        root, 1, "code",
        "src/a.py:1: cheap and worth it {style S med}",
        "src/b.py:2: rename it {refactor M low}",
        "src/c.py:3: users hit it {robustness S high}",
        "src/d.py:4: rethink the module {design L med}",
        "src/e.py:5: no weights",
        "src/f.py:6: split it {refactor M med}",
    )  # fmt: skip
    code, out = _run(capsys, factory.cmd_carry, root, "008")
    assert code == 0
    assert _rows(folder) == [
        ("nit", "recorded", "src/a.py:1", None),
        ("nit", "minor", "src/b.py:2", factory.LOW_REASON),
        ("important", "recorded", "src/c.py:3", factory.HIGH_REASON),
        ("nit", "recorded", "src/d.py:4", factory.IDEA_REASON),
        ("nit", "minor", "src/e.py:5", factory.NIT_REASON),
        ("nit", "recorded", "src/f.py:6", None),
    ]  # fmt: skip
    assert out["added"] == [
        "code: src/c.py:3: users hit it",
        "code: src/d.py:4: rethink the module",
    ]
    notes = (folder / "notes.md").read_text(encoding="utf-8")
    assert "- [ ] code: src/c.py:3: users hit it\n" in notes and "{" not in notes
    filed = [i["file"]["text"] for i in factory.agent_findings(_carried_rounds(root)) if i["file"]]
    assert filed == ["src/a.py:1: cheap and worth it", "src/f.py:6: split it"], "S/M, med only"


def _carried_rounds(root: Path) -> list[dict]:
    cfg, _ = factory.load_config(root)
    return factory._rounds_at_depth(root, root / ".sdlc" / "work" / NAME, cfg)[0]


def test_carry_never_leaves_a_fix_for_ship_to_refuse(tmp_path, capsys) -> None:
    """129 R3: a cheap nit no rework was handed, or one the round after the rework raises again,
    is recorded to file, so `sdlc.py ship` never finds an agent's `fix` or `open`."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    _nits(root, 1, "code", "src/a.py:1: cheap {style S med}")
    _run(capsys, factory.cmd_carry, root, "008")
    found = sdlc.findings_entries(folder)
    assert (found["fix"], found["open"]) == ([], [])
    assert _rows(folder) == [("nit", "recorded", "src/a.py:1", None)], "never handed on"

    root = _change(tmp_path / "again")
    folder = _reworked(root, "src/a.py:1: cheap {style S med}")
    _nits(root, 2, "code", "src/a.py:1: cheap {style S med}")
    _run(capsys, factory.cmd_carry, root, "008")
    found = sdlc.findings_entries(folder)
    assert (found["fix"], found["open"]) == ([], [])
    assert _rows(folder)[1] == ("nit", "recorded", "src/a.py:1", None), "raised again: not made"


def _nit_rows(rounds: list[dict]) -> list[tuple]:
    found = factory.agent_findings(rounds)
    return [(i["text"], i["disposition"], bool(i["file"])) for i in found if i["rank"] == "nit"]


def test_a_nit_a_later_round_raises_reworded_is_filed_once(tmp_path) -> None:
    """230 R1: a role's nits are filed from its last round only, so a nit raised again in other
    words is filed once, as the later round says it."""
    root = _change(tmp_path)
    _reworked(root, "src/a.py:3: X {style M med}")
    _nits(root, 2, "code", "src/a.py:4: X, reworded {style M med}")
    filed = [
        (i["round"], i["file"]["text"])
        for i in factory.agent_findings(_carried_rounds(root))
        if i["file"]
    ]
    assert filed == [(2, "src/a.py:4: X, reworded")]


def test_a_nit_no_later_round_raises_is_fixed_whatever_its_weights(tmp_path, capsys) -> None:
    """230 R2 (reversing 129 R5): a nit a later complete round of its role doesn't raise again is
    never filed, whatever its weights and whether or not a rework was handed it, a restart's first
    round counting as a later round."""
    weighed = (
        "src/a.py:1: one {style M low}",
        "src/b.py:2: two {style S low}",
        "src/c.py:3: three {style M med}",
        "src/d.py:4: four {style S med}",
    )
    unfiled = [(x.split(" {")[0], "fixed", False) for x in weighed]
    root = _change(tmp_path)
    _reworked(root, *weighed)
    assert _nit_rows(_carried_rounds(root)) == unfiled, "after a rework"

    root = _change(tmp_path / "unhanded")
    _round(root, 1)
    _nits(root, 1, "code", *weighed)
    _round(root, 2)
    rounds = _carried_rounds(root)
    assert _nit_rows(rounds) == unfiled, "no rework was handed them"
    assert [r[1:] for r in _nit_rows(rounds[:1])] == [
        ("minor", False), ("minor", False), ("recorded", True), ("recorded", True)
    ], "with no later round, filed by their weights"  # fmt: skip

    # 235 R27: the restart made by `cmd_restart`, as the loop makes one, never set by hand.
    root = _change(tmp_path / "restarted", 2, "test")
    _escalated(root)
    _nits(root, 3, "code", *weighed)
    assert _restart(root, capsys)[0] == 0
    _round(root, 4)
    rounds = _carried_rounds(root)
    assert [(r["round"], r["start"]) for r in rounds][-1] == (4, True), rounds
    assert _nit_rows(rounds) == unfiled, "a restart's first round is a later round"


def test_a_nit_not_filed_says_why(tmp_path, capsys) -> None:
    """230 R3: an earlier round's nit left unfiled keeps its section in findings.md, with why:
    `fixed` when no later nit of its role names its path, `minor` when one does, reworded."""
    root = _change(tmp_path)
    folder = _reworked(root, "src/a.py:3: X {style M med}", "src/b.py:1: gone {style M low}")
    _nits(root, 2, "code", "src/a.py:4: X, reworded {style M med}")
    _run(capsys, factory.cmd_carry, root, "008")
    assert _rows(folder) == [
        ("important", "fixed", "reviews/round-1/code.md", None),
        ("nit", "minor", "src/a.py:3", factory.REPEAT_REASON.format(round=2)),
        ("nit", "fixed", "src/b.py:1", factory.FIXED_REASON),
        ("nit", "recorded", "src/a.py:4", None),
    ]  # fmt: skip
    assert factory.FIXED_REASON == "not raised again by a later round of its review"
    assert factory.REPEAT_REASON.format(round=2) == (
        "raised again, reworded, by round 2 of its review, which it is filed from"
    )
    assert not hasattr(factory, "HANDED_REASON"), "a handed nit is a case of FIXED_REASON"


def test_the_factory_files_no_low_value_nit(tmp_path, capsys) -> None:
    """230 R5: a weighed nit of `low` value is minor, below the factory's filing bar, so it never
    counts towards the landing's nits to file."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    _nits(
        root, 1, "code",
        "src/a.py:1: small {style S low}", "src/b.py:2: middling {style M low}",
        "src/c.py:3: worth it {style M med}",
    )  # fmt: skip
    _run(capsys, factory.cmd_carry, root, "008")
    assert [r[1:] for r in _rows(folder)] == [
        ("minor", "src/a.py:1", factory.LOW_REASON),
        ("minor", "src/b.py:2", factory.LOW_REASON),
        ("recorded", "src/c.py:3", None),
    ]
    assert factory.LOW_REASON == "weighed low value: below the factory's filing bar"
    rounds = _carried_rounds(root)
    assert [i["file"]["text"] for i in factory.agent_findings(rounds) if i["file"]] == [
        "src/c.py:3: worth it"
    ]


def test_a_landing_round_never_changes_the_nits_filed(tmp_path) -> None:
    """129 and 230 R6, at its landing: only the build's rounds are weighed, since the landing
    files its nits before a landing round reaches the record. A landing round that raises a handed
    cheap nit again leaves it fixed, and a nit only a landing round raised is minor, never one to
    file."""
    root = _change(tmp_path)
    _reworked(root, "src/a.py:1: cheap {style S med}", "src/b.py:2: rename it {refactor M med}")
    _nits(root, 2, "code", "src/b.py:2: rename it {refactor M med}")
    rounds = _carried_rounds(root)
    nits = _nit_rows
    before = nits(rounds)
    assert before == [
        ("src/a.py:1: cheap", "fixed", False),
        ("src/b.py:2: rename it", "recorded", True),
    ]
    land = copy.deepcopy(rounds[-1])
    land.update(kind="land", round=1)
    land["reviews"]["code"]["nits"] = [
        factory.read_nit(x)
        for x in ("src/a.py:1: cheap {style S med}", "src/c.py:3: landing only {style M low}")
    ]
    assert nits([*rounds, land]) == [*before, ("src/c.py:3: landing only", "minor", False)]


def test_carry_caps_the_nits_it_files_at_five(tmp_path, capsys) -> None:
    """129 R6: a change files at most five nits, the first five in order; past them, and any nit
    that names no path, is minor, with why."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    _nits(root, 1, "code", "src/a1.py:1: one {style M med}", "the names are long {style M med}",
          *(f"src/a{i}.py:{i}: number {i} {{style M med}}" for i in range(2, 6)))  # fmt: skip
    _nits(root, 1, "test", "tests/t.py:1: six {tests S med}", "tests/u.py:2: seven {tests M med}")
    _run(capsys, factory.cmd_carry, root, "008")
    rows = _rows(folder)
    assert [r[1] for r in rows] == ["recorded", "minor", *["recorded"] * 4, "minor", "minor"]
    assert rows[1][3] == factory.NO_PATH_REASON
    assert rows[6][3] == rows[7][3] == factory.CAP_REASON
    assert factory.CAP_REASON == "past the cap of 5 nits a change files"
    assert factory.NO_PATH_REASON == "names no path, so it can't be filed as a nit"


def test_rework_hands_the_builder_its_cheap_nits(tmp_path) -> None:
    """129 R4: a rework round N lists round N's `S` `med` nits after its kept changes, in the
    reviewers' words; round N+1's review names to each role the ones it raised, to raise again any
    the rework didn't make."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1, code="CHANGES")
    _nits(root, 1, "code", "src/a.py:1: cheap {style S med}", "src/b.py:2: later {style M low}")
    _nits(root, 1, "test", "[cost] tests/t.py:3: one fixture {tests S med}")
    _verified(root, 1, kept=["code: code fix 1"])
    state, _ = factory.run_state.loop_state(root, "008", None)
    assert state["next"] == "rework"
    assert state["handed"] == [
        {"role": "code", "text": "src/a.py:1: cheap"},
        {"role": "test", "text": "[cost] tests/t.py:3: one fixture"},
    ]
    prompt, _, _ = factory._task(root, folder, state, "rework", "builder", None)
    assert prompt.endswith(
        "- code: code fix 1\nAlso make these nits, each weighed cheap and worth it:\n"
        "- code: src/a.py:1: cheap\n- test: [cost] tests/t.py:3: one fixture\n\n"
        + factory.check_line(folder)
    )
    assert "src/b.py:2: later" not in prompt, "an M nit is filed, never handed on"
    _build_report(root, 2)
    state, _ = factory.run_state.loop_state(root, "008", None)
    assert (state["next"], state["round"]) == ("review", 2)
    prompt, _, _ = factory._task(root, folder, state, "review", "code", None)
    assert (
        " Nits handed to the builder last round: src/a.py:1: cheap; raise again, word for word "
        "with its weights, any the rework didn't make." in prompt
    )
    prompt, _, _ = factory._task(root, folder, state, "review", "security", None)
    assert "Nits handed" not in prompt, "security raised none"


def test_a_review_names_its_roles_earlier_nits(tmp_path, capsys) -> None:
    """230 R4: the review of round N+1 names to each role the nits it raised in its latest
    complete build round before, with their weights, to raise again any still true: never another
    role's, never one the handed part already names, and across a restart too."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1, code="CHANGES")
    _nits(root, 1, "code", "src/a.py:1: cheap {style S med}", "src/b.py:2: later {style M low}",
          "src/n.py:3: unweighed")  # fmt: skip
    _nits(root, 1, "test", "tests/t.py:3: one fixture {tests M med}")
    _verified(root, 1, kept=["code: code fix 1"])
    _build_report(root, 2)
    state, _ = factory.run_state.loop_state(root, "008", None)
    assert (state["next"], state["round"]) == ("review", 2)
    prompt, _, _ = factory._task(root, folder, state, "review", "code", None)
    assert (
        " Nits you raised in round 1: src/b.py:2: later {style M low}; src/n.py:3: unweighed;"
        " raise again, word for word with its weights, any that are still true." in prompt
    )
    assert prompt.count("src/a.py:1: cheap") == 1, "a handed nit is named once"
    assert "tests/t.py:3" not in prompt, "another role's nit"
    prompt, _, _ = factory._task(root, folder, state, "review", "test", None)
    assert "Nits you raised in round 1: tests/t.py:3: one fixture {tests M med};" in prompt
    assert "src/b.py:2" not in prompt
    prompt, _, _ = factory._task(root, folder, state, "review", "security", None)
    assert "Nits you raised" not in prompt, "security raised none"

    root = _change(tmp_path / "restarted", 2, "test")
    folder = root / ".sdlc" / "work" / NAME
    _escalated(root)
    _nits(root, 3, "code", "src/a.py:1: cheap {style S med}")
    assert _restart(root, capsys)[0] == 0
    _build_report(root, 4)
    state, _ = factory.run_state.loop_state(root, "008", None)
    assert (state["next"], state["round"], state["handed"]) == ("review", 4, [])
    prompt, _, _ = factory._task(root, folder, state, "review", "code", None)
    assert " Nits you raised in round 3: src/a.py:1: cheap {style S med};" in prompt


def test_a_round_with_only_nits_is_never_reworked(tmp_path, capsys) -> None:
    """129 R4: cheap nits and no kept change go to the approver, never to a rework; and a
    restart's first round starts fresh, handed nothing."""
    root = _change(tmp_path)
    _round(root, 1)
    _nits(root, 1, "code", "src/a.py:1: cheap {style S med}")
    state, _ = factory.run_state.loop_state(root, "008", None)
    assert (state["next"], state["handed"]) == ("approve", [])
    assert all(r["verdict"] == "PASS" for r in state["rounds"][0]["reviews"].values())

    root = _change(tmp_path / "restarted", 2, "test")
    _escalated(root)
    _nits(root, 3, "code", "src/a.py:1: cheap {style S med}")
    assert _restart(root, capsys)[0] == 0
    _build_report(root, 4)
    state, _ = factory.run_state.loop_state(root, "008", None)
    assert (state["next"], state["round"], state["handed"]) == ("review", 4, [])


def test_carry_with_no_complete_round_writes_the_note_alone(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    _review(root, 1, "code", "VERDICT: CHANGES", "src/a.py:1: fix a")
    _run(capsys, factory.cmd_carry, root, "008")
    assert (folder / "findings.md").read_text(encoding="utf-8") == factory.FINDINGS_HEAD
    assert sdlc.findings_entries(folder)["problems"] == []


def test_carry_rewrites_only_the_agents_findings(tmp_path, capsys) -> None:
    """114 R8: a rerun replaces only the sections a factory role raised, keeps the note's lines
    and every other section as written, numbers its own after the highest it kept, and changes no
    byte when nothing is new."""
    root = _change(tmp_path)
    folder = _two_rounds(root)
    ship = (
        "## F1. [important] [correctness] Ship's own\n\nEvidence: src/a.py:4\nClass: logic\n"
        "Disposition: fixed\n"
    )
    path = folder / "findings.md"
    path.write_text(factory.FINDINGS_HEAD + "Fresh review: skipped, no Agent tool\n\n" + ship)
    _run(capsys, factory.cmd_carry, root, "008")
    once = path.read_text(encoding="utf-8")
    assert "Fresh review: skipped, no Agent tool\n" in once and ship in once
    ids = [(e["id"], e["by"]) for e in sdlc.findings_entries(folder)["entries"]]
    assert ids == [("F1", None), ("F2", "code"), ("F3", "code"), ("F4", "security"),
                   ("F5", "test"), ("F6", "test")]  # fmt: skip
    _run(capsys, factory.cmd_carry, root, "008")
    assert path.read_text(encoding="utf-8") == once, "a rerun with nothing new is the same bytes"
    fresh = ship.replace("F1.", "F9.").replace("Ship's own", "A fresh one") + "By: fresh\n"
    path.write_text(once.rstrip("\n") + "\n\n" + fresh)
    _run(capsys, factory.cmd_carry, root, "008")
    ids = [(e["id"], e["by"]) for e in sdlc.findings_entries(folder)["entries"]]
    assert ids[:2] == [("F1", None), ("F9", "fresh")]
    assert [i for i, _ in ids[2:]] == ["F10", "F11", "F12", "F13", "F14"]
    assert factory.FINDINGS_HEAD + "Fresh review: skipped" in path.read_text(encoding="utf-8")


def test_an_exhausted_run_must_escalate_and_ask_to_reconsider(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    for n in (1, 2, 3):
        _round(root, n, code="CHANGES")
        _verified(root, n, kept=[f"code: code fix {n}"])
    assert _verdicts(root, capsys)["exhausted"] is True
    decision = root / ".sdlc" / "work" / NAME / "decision.md"
    decision.write_text("DECISION: READY\n\nClose enough.\n")
    out = _verdicts(root, capsys)
    assert out["next"] == "stop" and "Reconsider the approach" in out["problems"][0]
    decision.write_text("DECISION: ESCALATE\n\nStuck.\n")
    assert _verdicts(root, capsys)["next"] == "stop", "an ESCALATE without the section too"
    decision.write_text("DECISION: ESCALATE\n\nStuck.\n\n## Reconsider the approach\n\nSplit it.\n")
    assert _verdicts(root, capsys)["next"] == "done"


def _kept_again(root: Path, rounds: int = 2, change: str = "src/a.py:1: rename a") -> Path:
    """`rounds` full rounds whose code reviewer asks for `change` each time and the arbiter keeps
    it, the rest passing."""
    for n in range(1, rounds + 1):
        _build_report(root, n)
        _review(root, n, "code", "VERDICT: CHANGES", change)
        for role in ("security", "test", "behaviour"):
            _review(root, n, role, "VERDICT: PASS")
        _verified(root, n, kept=[f"code: {change}"])
    return root / ".sdlc" / "work" / NAME


def test_a_change_kept_twice_escalates_before_the_rounds_run_out(tmp_path, capsys) -> None:
    """136 R3: the arbiter keeping the same `(role, change)` in two rounds of one run means a
    further round won't move it: round 2 of 3 goes to the approver, `exhausted` and `stuck` set,
    and only an ESCALATE with its section will do."""
    folder = _kept_again(_change(tmp_path))
    out = _verdicts(tmp_path / "repo", capsys)
    assert (out["next"], out["round"], out["limit"]) == ("approve", 2, 3), out
    assert out["exhausted"] is True and out["stuck"] == ["code: src/a.py:1: rename a"]
    (folder / "decision.md").write_text("DECISION: READY\n\nClose enough.\n")
    out = _verdicts(tmp_path / "repo", capsys)
    assert out["next"] == "stop" and "Reconsider the approach" in out["problems"][0]
    (folder / "decision.md").write_text(RECONSIDERED)
    assert _verdicts(tmp_path / "repo", capsys)["next"] == "done"
    # A different change kept in round 2 is a rework, as before.
    root = _change(tmp_path / "other")
    _kept_again(root, 1)
    _build_report(root, 2)
    _review(root, 2, "code", "VERDICT: CHANGES", "src/a.py:2: another")
    for role in ("security", "test", "behaviour"):
        _review(root, 2, role, "VERDICT: PASS")
    _verified(root, 2, kept=["code: src/a.py:2: another"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["stuck"], out["exhausted"]) == ("rework", [], False)
    # A restart between the two starts a fresh run: its first round never repeats the old one's.
    root = _change(tmp_path / "restarted")
    folder = _kept_again(root, 2)
    (folder / "decision-1.md").write_text(RECONSIDERED)
    (folder / "build" / "round-2.restart.md").write_text("RESTART: decision-1.md\n")
    out = _verdicts(root, capsys)
    assert (out["next"], out["stuck"]) == ("rework", []), out
    # A round before with no `verified.md` kept nothing, so the same change is kept once.
    root = _change(tmp_path / "unverified")
    (_kept_again(root) / "reviews" / "round-1" / "verified.md").unlink()
    out = _verdicts(root, capsys)
    assert (out["next"], out["stuck"]) == ("rework", []), out


def test_an_untestable_requirement_escalates_after_its_round(tmp_path, capsys) -> None:
    """136 R5: a builder report saying a requirement can't be tested sends its round, once
    reviewed and verified, to the approver with rounds left, `exhausted` set, kept changes or
    none."""
    line = "R4: the drawer reads well: judged by eye, no test can show it"
    root = _change(tmp_path)
    _build_report(root, 1, f"- UNTESTABLE: {line}\n")
    _round(root, 1, code="CHANGES")
    assert _verdicts(root, capsys)["next"] == "arbitrate", "verified first, as any round is"
    _verified(root, 1, kept=["code: code fix 1"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["exhausted"]) == ("approve", 1, True), out
    assert out["untestable"] == [line] and out["stuck"] == []
    root = _change(tmp_path / "passed")
    _build_report(root, 1, f"- UNTESTABLE: {line}\n")
    _round(root, 1)
    out = _verdicts(root, capsys)
    assert (out["next"], out["exhausted"], out["untestable"]) == ("approve", True, [line])


EMPTY_UNTESTABLE = ("none", "none.", "None", "NONE.", "n/a", "N/A.", "na")


def test_an_empty_untestable_answer_is_no_requirement(tmp_path, capsys) -> None:
    """166: a builder writing `- UNTESTABLE: none` (any case, `n/a`, with or without a period)
    names no untestable requirement, so `verdicts` doesn't stop on it; a real one still stops."""
    for n, empty in enumerate(EMPTY_UNTESTABLE):
        root = _change(tmp_path / str(n))
        _build_report(root, 1, f"- UNTESTABLE: {empty}\n")
        _round(root, 1)
        out = _verdicts(root, capsys)
        assert (out["untestable"], out["exhausted"]) == ([], False), (empty, out)
    root = _change(tmp_path / "real")
    _build_report(root, 1, "- UNTESTABLE: R3 needs a live GitHub\n")
    _round(root, 1)
    out = _verdicts(root, capsys)
    assert (out["next"], out["exhausted"]) == ("approve", True), out
    assert out["untestable"] == ["R3 needs a live GitHub"]
    for word in ("nonetheless", "none of R3 can run here", "n/a: R2 needs a live service"):
        assert factory.run_records.UNTESTABLE_RE.match(f"- UNTESTABLE: {word}"), (
            "only an empty answer"
        )


NEXT_STEP = (
    "Under `## Reconsider the approach`, name the next step you'd take: a requirement to "
    "rewrite, a model to try, or an approach to change."
)


def test_an_early_escalation_names_its_reason_to_the_approver(tmp_path) -> None:
    """136 R7: an approver sent a run that stopped early is told why, the repeated changes or the
    untestable lines, and asked to name its next step; a run with nothing kept is asked neither."""
    folder = _kept_again(_change(tmp_path))
    root = tmp_path / "repo"
    state, _ = factory.run_state.loop_state(root, "008", None)
    prompt, _, _ = factory._task(root, folder, state, "approve", "approver", None)
    assert (
        " Round 2 kept again what round 1 kept: code: src/a.py:1: rename a; nothing a further "
        "round does will change it." in prompt
    ), prompt
    assert NEXT_STEP in prompt
    line = "R4: the drawer reads well: judged by eye"
    root = _change(tmp_path / "untestable")
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, f"- UNTESTABLE: {line}\n")
    _round(root, 1)
    state, _ = factory.run_state.loop_state(root, "008", None)
    prompt, _, _ = factory._task(root, folder, state, "approve", "approver", None)
    assert f" The builder reports these requirements can't be tested: {line}." in prompt, prompt
    assert NEXT_STEP in prompt and "kept again" not in prompt
    root = _change(tmp_path / "plain")
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    state, _ = factory.run_state.loop_state(root, "008", None)
    prompt, _, _ = factory._task(root, folder, state, "approve", "approver", None)
    assert NEXT_STEP not in prompt and "can't be tested" not in prompt


REASK = (
    "A kept change the rework didn't make, raise again word for word, as the prompt quotes it: the "
    "run tells a change kept twice by its words, and stops for the person rather than rework it a "
    "third time."
)


def test_the_review_prompt_asks_for_an_undone_kept_change_word_for_word(tmp_path) -> None:
    """136 R4: round N+1's reviewers are told to raise again, word for word, a change kept last
    round that the rework didn't make, so the run can tell one kept twice; each reviewer's own
    prompt says the same, in the same sentence."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1, code="CHANGES")
    _verified(root, 1, kept=["code: code fix 1"])
    _build_report(root, 2)
    (folder / "build" / "round-1.files").write_text("", encoding="utf-8")
    (folder / "build" / "round-2.files").write_text("", encoding="utf-8")
    state, _ = factory.run_state.loop_state(root, "008", None)
    assert (state["next"], state["round"]) == ("review", 2), state
    prompt, _, _ = factory._task(root, folder, state, "review", "code", None)
    assert "Kept last round: code: code fix 1." in prompt
    assert (
        " Raise again, word for word, any change kept last round that the rework didn't make."
        in prompt
    ), prompt
    for role in factory.run_records.REVIEWERS:
        text = (ROOT / "plugins" / "factory" / "agents" / f"reviewer-{role}.md").read_text("utf-8")
        assert REASK in " ".join(text.split()).split("## Later rounds")[1], role


# ---------------------------------------------------------------- rounds that converge


def test_a_snapshot_says_what_the_rework_changed(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    (root / "src").mkdir()
    (root / "src" / "a.py").write_text("a = 1\n")
    (root / "src" / "b.py").write_text("b = 1\n")
    _build_report(root, 1)
    code, out = _run(capsys, factory.cmd_snapshot, root, "008", 1)
    assert code == 0 and out["paths"] == 2
    assert _verdicts(root, capsys)["reworked"] == ["src/a.py", "src/b.py"], "round 1: all of it"
    snap = (root / ".sdlc" / "work" / NAME / "build" / "round-1.files").read_text()
    assert ".sdlc/work" not in snap, "the change's own folder is never a reworked path"
    _round(root, 1, code="CHANGES")
    _verified(root, 1, kept=["code: code fix 1"])
    (root / "src" / "b.py").write_text("b = 2\n")
    (root / "src" / "c.py").write_text("c = 1\n")
    _build_report(root, 2)
    _run(capsys, factory.cmd_snapshot, root, "008", 2)
    assert _verdicts(root, capsys)["reworked"] == ["src/b.py", "src/c.py"]
    assert not (root / ".git" / "refs" / "stash").exists(), "never a stash"


def test_a_round_without_its_snapshot_is_reviewed_whole(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _build_report(root, 1)
    assert _verdicts(root, capsys)["reworked"] is None


def test_what_earlier_rounds_answered_is_settled_and_a_repeat_is_named(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    (root / "src").mkdir()
    (root / "src" / "a.py").write_text("a = 1\n")
    _build_report(root, 1)
    _review(root, 1, "code", "VERDICT: CHANGES", "src/a.py:1: rename a", "src/a.py:1: add a doc")
    _review(root, 1, "security", "VERDICT: PASS")
    _review(root, 1, "test", "VERDICT: PASS")
    _review(root, 1, "behaviour", "VERDICT: PASS")
    _review(root, 1, "docs", "VERDICT: PASS")
    _verified(root, 1, kept=["code: src/a.py:1: rename a"], dropped=["code: src/a.py:1: add a doc"])
    _build_report(root, 2)
    _review(root, 2, "code", "VERDICT: CHANGES", "src/a.py:1: add a doc", "README.md:1: old")
    _review(root, 2, "security", "VERDICT: PASS")
    _review(root, 2, "test", "VERDICT: PASS")
    _review(root, 2, "behaviour", "VERDICT: PASS")
    _review(root, 2, "docs", "VERDICT: PASS")
    out = _verdicts(root, capsys)
    assert out["next"] == "arbitrate"
    assert out["settled"] == ["code: src/a.py:1: add a doc", "code: src/a.py:1: rename a"]
    assert out["repeats"] == ["code: src/a.py:1: add a doc"]
    assert out["untouched"] == ["code: README.md:1: old"], "pre-existing, never reworked"


def test_a_change_asking_for_a_new_file_is_never_pre_existing(tmp_path, capsys) -> None:
    """The test reviewer's usual ask names a file that doesn't exist yet: the change is to create
    it, so it reaches the arbiter as any other, never as pre-existing."""
    root = _change(tmp_path)
    (root / "src").mkdir()
    (root / "src" / "a.py").write_text("a = 1\n")
    _build_report(root, 1)
    asks = ("tests/test_new.py: add a test for R4", "README.md:1: stale", "src/a.py:1: rename")
    _review(root, 1, "test", "VERDICT: CHANGES", *asks)
    _review(root, 1, "code", "VERDICT: PASS")
    _review(root, 1, "security", "VERDICT: PASS")
    assert _verdicts(root, capsys)["untouched"] == ["test: README.md:1: stale"]


def test_a_changes_verdict_with_nothing_to_change_stops_the_run(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _round(root, 1)
    _review(root, 1, "code", "VERDICT: CHANGES")
    out = _verdicts(root, capsys)
    assert out["next"] == "stop" and "lists no - CHANGE: line" in out["problems"][0]
    # 419 R1: the reviewer's to give again, never a rerun that reads the same reply.
    assert (out["way"], out["mend"]) == ("mend", ["code"]), out
    assert out["problems"] == [
        "reviews/round-1/code.md says VERDICT: CHANGES but lists no - CHANGE: line"
    ]


# ---------------------------------------------------------------- the step record (088)


@pytest.mark.portable
def test_record_writes_the_step_it_read(tmp_path, capsys) -> None:
    """R1: every field is `verdicts`' own reading, a stop included."""
    root = _change(tmp_path)
    for setup in (lambda: None, lambda: _build_report(root, 1),
                  lambda: _review(root, 1, "code", "Looks fine to me!")):  # fmt: skip
        setup()
        _, out = _record(root, capsys, _head(root))
        got = _fields(root)
        assert got["step"] == out["next"]
        assert got["round"] == out["round"] and got["limit"] == out["limit"]
        assert got["reviewers"] == out["reviewers"]
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", got["since"])
    assert got["step"] == "stop" and _stopped(root).is_file(), "stopped.md does as it did"


@pytest.mark.portable
def test_record_writes_the_runs_depth(tmp_path, capsys) -> None:
    """175 R6: every reading names its depth in `runs/step.md` as `DEPTH:`, read back as `depth`;
    a record without the line reads as None."""
    root = _change(tmp_path)
    _build_report(root, 1)
    _, out = _record(root, capsys, _head(root))
    assert out["depth"] in ("full", "light")
    text = _step(root).read_text(encoding="utf-8")
    assert f"DEPTH: {out['depth']}" in text.splitlines()
    assert _fields(root)["depth"] == out["depth"]
    assert factory.run_records.read_step("STEP: build\nROUND: 1\n")["depth"] is None
    assert "DEPTH" not in factory.step_text({"next": "build", "round": 1}, "2026-11-19T10:00:00Z")


@pytest.mark.portable
def test_record_writes_an_early_stops_reason(tmp_path, capsys) -> None:
    """2026-11-18-33: a run stopped early, `stuck` (a change its arbiter kept two rounds running)
    or `untestable` (the requirements its builder says no test can show), has the reason in
    `runs/step.md` as `- STUCK:` and `- UNTESTABLE:` lines `read_step()` reads back, for the
    board's card; a run not stopped early has none; a stop's record carries them too."""
    root = tmp_path / "repo"
    _kept_again(_change(tmp_path))
    _, out = _record(root, capsys, _head(root))
    assert (out["next"], out["stuck"]) == ("approve", ["code: src/a.py:1: rename a"])
    text = (root / ".sdlc" / "work" / NAME / factory.run_records.STEP).read_text(encoding="utf-8")
    assert "\n- STUCK: code: src/a.py:1: rename a\n" in text, text
    got = factory.run_records.read_step(text)
    assert (got["stuck"], got["untestable"]) == (["code: src/a.py:1: rename a"], [])
    line = "R4: the drawer reads well: judged by eye, no test can show it"
    root = _change(tmp_path / "untestable")
    _build_report(root, 1, f"- UNTESTABLE: {line}\n")
    _round(root, 1)
    _, out = _record(root, capsys, _head(root))
    assert (out["next"], out["untestable"]) == ("approve", [line])
    got = _fields(root)
    assert (got["stuck"], got["untestable"]) == ([], [line])
    root = _change(tmp_path / "plain")
    _round(root, 1)
    _, out = _record(root, capsys, _head(root))
    assert out["next"] == "approve" and _fields(root)["stuck"] == [] == _fields(root)["untestable"]
    stop = factory.stop_text(NAME, "rerun", ["it broke"], stuck=["code: a"], untestable=[line])
    assert stop.endswith(f"- PROBLEM: it broke\n- STUCK: code: a\n- UNTESTABLE: {line}\n"), stop
    assert factory.stop_text(NAME, "rerun", ["it broke"]).endswith("- PROBLEM: it broke\n")


@pytest.mark.portable
def test_the_step_record_keeps_its_since_while_the_step_holds(
    tmp_path, capsys, monkeypatch
) -> None:
    """R2: a repeated reading keeps the time; a new step or round sets it anew."""
    root = _change(tmp_path)
    _build_report(root, 1)
    _review(root, 1, "code", "VERDICT: PASS")
    times = iter(["2026-11-17T10:00:00Z", "2026-11-17T10:05:00Z", "2026-11-17T10:09:00Z"])
    monkeypatch.setattr(factory, "_utc_now", lambda: next(times))
    _record(root, capsys, _head(root))
    assert (_fields(root)["step"], _fields(root)["round"]) == ("review", 1)
    _review(root, 1, "test", "VERDICT: PASS")
    _record(root, capsys, _head(root))
    assert _fields(root)["since"] == "2026-11-17T10:00:00Z", "reviewers still missing: same step"
    for role in ("security", "behaviour"):
        _review(root, 1, role, "VERDICT: PASS")
    _record(root, capsys, _head(root))
    assert (_fields(root)["step"], _fields(root)["since"]) == ("approve", "2026-11-17T10:05:00Z")


@pytest.mark.portable
def test_a_decide_record_keeps_the_step_it_paused_at(tmp_path, capsys) -> None:
    """R4's paused position: `decide` carries the step the record held before it."""
    root = _change(tmp_path)
    _build_report(root, 1)
    _record(root, capsys, _head(root))
    assert _fields(root)["step"] == "review"
    ledger = root / ".sdlc" / "work" / NAME / "decisions.md"
    ledger.write_text("- [ ] D1 (code round 1, blocking): soft or hard?\n", encoding="utf-8")
    _record(root, capsys, _head(root))
    _record(root, capsys, _head(root))
    assert (_fields(root)["step"], _fields(root)["after"]) == ("decide", "review")


@pytest.mark.portable
def test_the_step_record_never_reaches_the_loop(tmp_path, capsys) -> None:
    """R3: the reading is the same with the record present, absent or garbled, and `verdicts`
    without `--record` never writes it."""
    root = _change(tmp_path)
    _build_report(root, 1)
    _review(root, 1, "code", "VERDICT: CHANGES", "src/a.py:1: a")

    def reading() -> dict:
        return _verdicts(root, capsys, _head(root))

    bare = reading()
    assert not _step(root).exists(), "verdicts alone wrote the step record"
    _record(root, capsys, _head(root))
    assert reading() == bare
    _step(root).write_text("STEP: approve\nROUND: 9\n", encoding="utf-8")
    assert reading() == bare
    _step(root).write_text("garbled \x00 text\n", encoding="utf-8")
    assert reading() == bare
    source = inspect.getsource(factory.run_state.loop_state)
    assert "STEP" not in source and "read_step" not in source


# ---------------------------------------------------------------- a requirement moved (241)

MOVE_Q = "Move R2 to Verification? No test the repo can run shows it."
MOVE_LINE = f"- [x] D1 (builder round 1, blocking): {MOVE_Q} → decided: move R2 to Verification\n"
MOVE_SPEC = (
    "---\nid: 008\nkind: spec\n---\n\n# 008 — keep drafts · spec\n\n## Requirements\n\n"
    "R1. Saving a draft twice keeps one draft, and `test_one_draft` fails on a second.\n\n"
    "R2. The drafts list reads well on a phone,\n"
    "  judged by eye at 375 pixels wide.\n"
    "R3. A draft older than 30 days is gone, and `test_old_drafts` fails if one stays.\n\n"
    "## Design\n\nA table.\n\n## Verification\n\n```bash\n./check.sh\n```\n\n"
    "## Alternatives rejected\n\nNone.\n"
)
MOVED_SPEC = (
    "---\nid: 008\nkind: spec\n---\n\n# 008 — keep drafts · spec\n\n## Requirements\n\n"
    "R1. Saving a draft twice keeps one draft, and `test_one_draft` fails on a second.\n\n"
    "R2. Moved to Verification by D1: the person checks it, not the factory.\n"
    "R3. A draft older than 30 days is gone, and `test_old_drafts` fails if one stays.\n\n"
    "## Design\n\nA table.\n\n## Verification\n\n```bash\n./check.sh\n```\n\n"
    "- R2 (moved by D1), the person's to check: The drafts list reads well on a phone, judged by "
    "eye at 375 pixels wide.\n\n"
    "## Alternatives rejected\n\nNone.\n"
)


@pytest.mark.portable
def test_a_requirement_ends_at_a_heading() -> None:
    """Nit 2026-12-04-6: an item ends at a heading line of any level, as `requirement_items()`
    says, even with no blank line before it; a `#` that opens no heading is the item's text."""
    spec = MOVE_SPEC.replace(
        "  judged by eye at 375 pixels wide.\n",
        "  judged by eye at 375 pixels wide, #3 of 4.\n### Later\nNot an item.\n",
    )
    items = {x["id"]: x["text"] for x in factory.requirement_items(spec)}
    assert items == {
        "R1": "Saving a draft twice keeps one draft, and `test_one_draft` fails on a second.",
        "R2": "The drafts list reads well on a phone, judged by eye at 375 pixels wide, #3 of 4.",
        "R3": "A draft older than 30 days is gone, and `test_old_drafts` fails if one stays.",
    }, items


def _move_run(tmp_path: Path, ledger: str | None = MOVE_LINE, spec: str = MOVE_SPEC) -> Path:
    """A Tier 2 run whose builder raised a move in round 1, with the person's answer: its folder."""
    root = _change(tmp_path, 2, "build")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "spec.md").write_text(spec, encoding="utf-8", newline="\n")
    _build_report(root, 1, f"- DECISION: [blocking] {MOVE_Q}\n")
    if ledger is not None:
        (folder / "decisions.md").write_text(
            f"# Decisions\n\n{ledger}", encoding="utf-8", newline="\n"
        )
    return root


def _move(root, capsys) -> tuple[int, dict]:
    return _run(capsys, factory.cmd_move, root, "008")


@pytest.mark.portable
@pytest.mark.parametrize(
    "ledger, moves",
    [
        (MOVE_LINE, ["D1"]),
        (MOVE_LINE.replace("move R2 to Verification", "Move r2 TO verification, please"), ["D1"]),
        (f"- [ ] D1 (builder round 1, blocking): {MOVE_Q}\n", []),
        (MOVE_LINE.replace("blocking", "default"), []),
        (MOVE_LINE.replace("→ decided:", "→ decided by autopilot:"), []),
        (MOVE_LINE.replace("→ decided:", "→ superseded by D2 → decided:"), []),
        (MOVE_LINE.replace("move R2 to Verification", "keep R2"), []),
        (MOVE_LINE.replace("move R2 to Verification", "move R2 to the plan"), []),
    ],
    ids=["person", "any-case", "open", "default", "autopilot", "superseded", "keep", "other"],
)
def test_only_the_persons_answer_moves_a_requirement(tmp_path, ledger, moves) -> None:
    """241 R8: a blocking line ticked with the person's `move R<n> to Verification` answer, and
    nothing else: never autopilot's, an open line, a default or a superseded one."""
    root = _move_run(tmp_path, ledger)
    found = factory.move_answers(factory.read_ledger(root / ".sdlc" / "work" / NAME))
    assert [d["id"] for d in found] == moves, found


@pytest.mark.portable
def test_a_decided_move_names_the_move_step(tmp_path, capsys) -> None:
    """241 R9: a decided move whose requirement stands unmoved names `move` before any gate or
    review, naming the decision and the requirement; once moved, the run goes on."""
    root = _move_run(tmp_path)
    out = _verdicts(root, capsys)
    assert (out["next"], out["moving"]) == ("move", {"decision": "D1", "requirement": "R2"}), out
    assert "move" in factory.STEPS and "move" in factory.run_records.PAUSES
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    spec.write_text(MOVED_SPEC, encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["moving"]) == ("review", None), out
    # A Tier 1 has no requirements to move.
    root = _move_run(tmp_path / "tier1")
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1"), "utf-8")
    assert _verdicts(root, capsys)["next"] == "review"


@pytest.mark.portable
@pytest.mark.parametrize(
    "spec, why",
    [
        (MOVE_SPEC.replace("R2. The drafts", "The drafts"), "holds no R2"),
        (MOVE_SPEC.replace("R3. A draft", "R2. A draft"), "holds R2 2 times"),
    ],
    ids=["missing", "twice"],
)
def test_a_move_the_spec_cannot_place_stops(tmp_path, capsys, spec, why) -> None:
    """241 R10: a move answer whose requirement the spec doesn't hold, or holds twice, is a
    `rerun` stop naming the decision and saying to edit spec.md by hand."""
    root = _move_run(tmp_path, spec=spec)
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    problem = next(p for p in out["problems"] if "D1" in p)
    assert why in problem and "edit spec.md by hand" in problem, problem


@pytest.mark.portable
def test_move_edits_the_spec_exactly(tmp_path, capsys) -> None:
    """241 R11: the item replaced in place, its continuation lines included, one line at the end
    of `## Verification`, nothing else; a second run is refused and writes nothing."""
    root = _move_run(tmp_path)
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    code, out = _move(root, capsys)
    assert code == 0 and out["refusals"] == [], out
    assert (out["decision"], out["requirement"]) == ("D1", "R2"), out
    assert spec.read_bytes() == MOVED_SPEC.encode("utf-8")
    code, out = _move(root, capsys)
    assert code == 1 and "not 'move'" in out["refusals"][0], out
    assert spec.read_bytes() == MOVED_SPEC.encode("utf-8")
    # A list-marked, bolded item, its section at the end of the file.
    marked = MOVE_SPEC.replace("R2. The drafts", "2. **R2.** The drafts")
    marked = marked.split("## Alternatives")[0]
    root = _move_run(tmp_path / "marked", spec=marked.rstrip("\n") + "\n")
    assert _move(root, capsys)[0] == 0
    text = (root / ".sdlc" / "work" / NAME / "spec.md").read_text(encoding="utf-8")
    assert "\n2. **R2.** Moved to Verification by D1: the person checks it, not the factory.\nR3." \
        in text  # fmt: skip
    assert text.endswith(
        "./check.sh\n```\n\n- R2 (moved by D1), the person's to check: The drafts list reads well "
        "on a phone, judged by eye at 375 pixels wide.\n"
    ), text
    assert _verdicts(root, capsys)["next"] == "review"


@pytest.mark.portable
def test_move_refuses_and_writes_nothing(tmp_path, capsys) -> None:
    """241 R12: autopilot's answer, a Tier 1 change, and a spec with no `## Verification` are each
    refused, and spec.md is left byte for byte."""
    robot = MOVE_LINE.replace("→ decided:", "→ decided by autopilot:")
    no_verification = MOVE_SPEC.replace("## Verification", "## Checking")
    cases = {
        "autopilot": (robot, MOVE_SPEC, "autopilot"),
        "verification": (MOVE_LINE, no_verification, "## Verification"),
    }
    for name, (ledger, text, why) in cases.items():
        root = _move_run(tmp_path / name, ledger, text)
        spec = root / ".sdlc" / "work" / NAME / "spec.md"
        before = spec.read_bytes()
        code, out = _move(root, capsys)
        assert code == 1 and why in out["refusals"][0], (name, out)
        assert spec.read_bytes() == before, name
    root = _move_run(tmp_path / "tier1")
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1"), "utf-8")
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    before = spec.read_bytes()
    code, out = _move(root, capsys)
    assert code == 1 and "Tier 1" in out["refusals"][0], out
    assert spec.read_bytes() == before


def test_decided_waits_for_the_move(tmp_path, capsys, claude) -> None:
    """241 R13: `decided` is refused while verdicts names `move`, and runs once the spec moved."""
    root = _move_run(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "runs").mkdir()
    (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
    assert _verdicts(root, capsys)["next"] == "move"
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 1 and any("move" in r for r in out["refusals"]), out
    assert claude() == [], "no agent ran"
    assert _move(root, capsys)[0] == 0
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 0, out
    assert len(claude()) == 1


@pytest.mark.portable
def test_move_never_trips_the_builder_s_next_session(tmp_path, capsys, monkeypatch) -> None:
    """276: `move` edits spec.md between sessions, so the builder resumed after it, leaving both
    files alone, stops nothing and leaves no `runs/edited.md`."""
    root = _move_run(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "runs").mkdir()
    (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
    before = (folder / "spec.md").read_bytes()
    assert _move(root, capsys)[0] == 0 and (folder / "spec.md").read_bytes() != before
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None, []))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 0 and "problem" not in out, out
    assert not (folder / factory.EDITED).exists()


@pytest.mark.portable
def test_an_untestable_line_for_a_moved_requirement_stops_nothing(tmp_path, capsys) -> None:
    """241 R16: an `- UNTESTABLE:` line for a requirement the spec shows moved never sends the run
    to the approver; one for a requirement still standing does (R17)."""
    root = _move_run(tmp_path, spec=MOVED_SPEC)
    _build_report(root, 1, "- UNTESTABLE: R2: judged by eye\n")
    _round(root, 1)
    out = _verdicts(root, capsys)
    assert (out["untestable"], out["exhausted"]) == ([], False), out
    root = _move_run(tmp_path / "standing", spec=MOVED_SPEC)
    _build_report(root, 1, "- UNTESTABLE: R2: judged by eye\n- UNTESTABLE: R3: needs a clock\n")
    _round(root, 1)
    out = _verdicts(root, capsys)
    assert (out["next"], out["untestable"]) == ("approve", ["R3: needs a clock"]), out


# ---------------------------------------------------------------- a person's step (250)


def test_an_empty_person_answer_is_no_step() -> None:
    """250 R1: `- PERSON:` names a step for a person at the landing; an empty answer (`none`,
    `n/a`, `na`, any case, a period or not) names none."""
    for empty in EMPTY_UNTESTABLE:
        assert not factory.PERSON_RE.match(f"- PERSON: {empty}"), empty
    m = factory.PERSON_RE.match("- PERSON: R3: upload the logo, the person")
    assert m and m.group(1) == "R3: upload the logo, the person"
    for word in ("nonetheless", "none of R3 can run here, the person"):
        assert factory.PERSON_RE.match(f"- PERSON: {word}"), "only an empty answer"


def test_person_steps_read_the_run_s_builder_reports(tmp_path) -> None:
    """250 R2: the current run's builder reports' steps, whitespace collapsed, each once, in round
    then line order; never a round before a restart, a gate's record or a landing's."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    assert factory.person_steps(folder) == []
    _build_report(root, 1, "- PERSON: an old step, the person\n")
    (folder / "decision-1.md").write_text(RECONSIDERED, encoding="utf-8")
    (folder / "build" / "round-2.restart.md").write_text("RESTART: decision-1.md\n")
    _build_report(root, 2, "- PERSON: R4: upload  the logo, the person\n- PERSON: none\n")
    (folder / "build" / "round-2.gate.md").write_text("- PERSON: a gate's, the person\n")
    (folder / "build" / "land-1.md").write_text("- PERSON: a landing's, the person\n")
    _build_report(
        root, 3, "- PERSON: R4: upload the logo, the person\n",
        "- PERSON: confirm the price, the maintainer\n",
    )  # fmt: skip
    assert factory.person_steps(folder) == [
        "R4: upload the logo, the person", "confirm the price, the maintainer",
    ]  # fmt: skip


def test_person_steps_start_at_the_upgrade_round(tmp_path) -> None:
    """250 R2: a run upgraded to Tier 2 (`build/round-<P>.upgraded.md`) reads its steps from round
    P on: the Tier 1 rounds before it are not the current run's."""
    root, folder = _tier1_run(tmp_path)
    _build_report(root, 1, "- PERSON: a Tier 1 step, the person\n")
    _upgraded(root, folder, 2)
    _build_report(root, 2, "- PERSON: R4: upload the logo, the person\n")
    assert factory.read_upgrade(folder)[0]["round"] == 2
    assert factory.person_steps(folder) == ["R4: upload the logo, the person"]


def test_a_person_step_still_reworks(tmp_path, capsys) -> None:
    """250 R3: a round naming a person's step, its arbiter keeping changes with rounds left,
    reworks as it would without the line."""
    root = _change(tmp_path)
    _build_report(root, 1, "- PERSON: R4: run the paid eval suite, the maintainer\n")
    _round(root, 1, code="CHANGES")
    _verified(root, 1, kept=["code: code fix 1"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["exhausted"], out["untestable"]) == ("rework", False, []), out


def test_verdicts_lists_person_steps(tmp_path, capsys) -> None:
    """250 R4: `verdicts` prints the run's steps as `person`; a step alone exhausts nothing."""
    root = _change(tmp_path)
    _build_report(root, 1, "- PERSON: R4: run the paid eval suite, the maintainer\n")
    _round(root, 1)
    out = _verdicts(root, capsys)
    assert out["person"] == ["R4: run the paid eval suite, the maintainer"], out
    assert (out["next"], out["exhausted"]) == ("approve", False), out
    assert _verdicts(_change(tmp_path / "none"), capsys)["person"] == []


def test_an_untestable_line_still_stops_beside_a_person_step(tmp_path, capsys) -> None:
    """250 R5: a report with both lines stops early on its `- UNTESTABLE:`, as before 250."""
    root = _change(tmp_path)
    _build_report(
        root, 1, "- PERSON: R4: upload the logo, the person\n",
        "- UNTESTABLE: R3: judged by eye\n",
    )  # fmt: skip
    _round(root, 1, code="CHANGES")
    _verified(root, 1, kept=["code: code fix 1"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["exhausted"]) == ("approve", True), out
    assert out["untestable"] == ["R3: judged by eye"], out


def test_the_person_line_is_documented() -> None:
    """250 R12: the builder's prompt, the factory README and the land skill name the line."""
    plugin = ROOT / "plugins" / "factory"
    builder = (plugin / "agents" / "builder.md").read_text(encoding="utf-8")
    assert "- PERSON:" in builder and "- UNTESTABLE:" in builder
    assert "- PERSON:" in (plugin / "README.md").read_text(encoding="utf-8")
    land = (plugin / "skills" / "land" / "SKILL.md").read_text(encoding="utf-8")
    assert "`person`" in land and "Person's steps" in land
    build = (plugin / "skills" / "build" / "SKILL.md").read_text(encoding="utf-8")
    assert "person's steps" in build


# ---------------------------------------------------------------- an escalation it can read (246)


def _approved_once(root: Path, decision: str) -> Path:
    """Round 1 built and reviewed clean, and the approver's `decision` on it."""
    _round(root, 1)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "decision.md").write_text(decision, encoding="utf-8")
    return folder


def test_an_escalate_with_no_reason_it_reads_is_a_stop(tmp_path, capsys) -> None:
    """246 R12: an ESCALATE whose only reason sits where no reader looks is a stop, `NO_REASON`,
    the approver's to mend once a round; with that mend spent, the way is `reask` (264), never
    `done`."""
    root = _change(tmp_path)
    folder = _approved_once(
        root, "DECISION: ESCALATE\n\nThe page reads oddly.\n\n> - ESCALATED: look: at 390px\n"
    )
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
    assert factory.NO_REASON in out["problems"], out["problems"]
    (folder / factory.run_records.MENDED).parent.mkdir(parents=True, exist_ok=True)
    (folder / factory.run_records.MENDED).write_text("approver 1\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["reask"]) == ("stop", "reask", ["approver"]), out


@pytest.mark.parametrize(
    "body",
    [
        "- ESCALATED: look: the drafts page reads oddly at 390px\n  - RISK: low: it squints\n",
        "`- ESCALATED: look: the drafts page reads oddly at 390px`\n  `- RISK: low: it squints`\n",
        "## Reconsider the approach\n\nSplit it.\n",
        "## Reconsider the approach  \n\nSplit it.\n",
    ],
    ids=["look", "backticked-look", "reconsider", "reconsider-trailing-space"],
)
def test_an_escalate_with_one_look_reason_is_done(tmp_path, capsys, body) -> None:
    """246 R12: one readable look reason (with its risk, 465 R5), or a `## Reconsider the approach`
    section alone, is a reason: the run is done, never stopped for `NO_REASON`."""
    root = _change(tmp_path)
    _approved_once(root, f"DECISION: ESCALATE\n\nWhy.\n\n{body}")
    out = _verdicts(root, capsys)
    assert out["next"] == "done" and factory.NO_REASON not in out["problems"], out


# ---------------------------------------------------------------- an answer's round (257)


def _sensitive_on_main(root: Path, listed: str) -> None:
    """Commit `[review] sensitive = [listed]` as the base branch's config, back on the change."""
    _git(root, "checkout", "-q", "main")
    (root / ".sdlc").mkdir(exist_ok=True)
    text = f'[review]\nsensitive = ["{listed}"]\n'
    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    _git(root, "add", ".sdlc/config.toml")
    _git(root, "commit", "-q", "-m", "sensitive")
    _git(root, "checkout", "-q", NAME)


def test_an_answer_round_reviews_with_the_narrowed_list(tmp_path, capsys, monkeypatch) -> None:
    """257 R3, R8: a round only D1's answer wrote, on one path no rule widens, is reviewed by code,
    test, behaviour and the docs reviewer its delta calls for, never security, and says why."""
    root = _change(tmp_path)
    _answered_round(root, capsys, monkeypatch, "src/b.py")
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"]) == ("review", 2)
    assert "security" in out["reviewers"], "the run itself is at the full depth"
    assert out["missing"] == ["code", "test", "behaviour", "docs"]
    assert out["answered"] == {
        "round": 2,
        "narrowed": True,
        "why": "round 2's only new work is the answer to D1, on 1 path(s)",
        "decisions": ["D1"],
        "delta": ["src/b.py"],
        "reviewers": ["code", "test", "behaviour", "docs"],
    }


def _stale(root: Path, folder: Path) -> str:
    report = folder / "build" / "round-2.md"
    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    return "round 2's report holds work besides the answer"


def _unvouched(root: Path, folder: Path) -> str:
    record = folder / "build" / "round-2.answered.md"
    record.write_text("ANSWERED: D1\n" + record.read_text(encoding="utf-8"), encoding="utf-8")
    return "round 2's report holds work besides the answer"


def _no_snapshot(root: Path, folder: Path) -> str:
    (folder / "build" / "round-2.files").unlink()
    return "no snapshot to read round 2's delta from"


def _unsettled(root: Path, folder: Path) -> str:
    _review(root, 1, "code", "VERDICT: CHANGES", "src/a.py:1: rename it")
    return "round 1 isn't a settled round of this run"


def _kept(root: Path, folder: Path) -> str:
    _review(root, 1, "code", "VERDICT: CHANGES", "src/a.py:1: rename it")
    _verified(root, 1, kept=["code: src/a.py:1: rename it"])
    return "round 1 kept changes no rework made"


@pytest.mark.parametrize(
    "spoil",
    [_stale, _unvouched, _no_snapshot, _unsettled, _kept],
    ids=["report-changed", "record-unvouched", "no-snapshot", "unsettled", "kept"],
)
def test_an_answer_round_reviews_in_full_when_in_doubt(tmp_path, capsys, monkeypatch, spoil):
    """257 R4: a record the report or the ledger no longer bears out, a missing snapshot, and a
    round before that isn't settled or kept changes each give the run's whole list, and why."""
    root = _change(tmp_path)
    folder = _answered_round(root, capsys, monkeypatch, "src/b.py")
    why = spoil(root, folder)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"]) == ("review", 2), out["problems"]
    assert out["missing"] == out["reviewers"] and "security" in out["missing"]
    assert (out["answered"]["narrowed"], out["answered"]["why"]) == (False, why)
    assert out["answered"]["reviewers"] == out["reviewers"]


def test_an_answer_touching_a_sensitive_path_brings_security_back(
    tmp_path, capsys, monkeypatch
) -> None:
    """257 R4: the delta matched against the base branch's `[review] sensitive`."""
    root = _change(tmp_path, config='[review]\nsensitive = ["src/secret/"]\n')
    _answered_round(root, capsys, monkeypatch, "src/secret/key.py")
    # Round 1 ran light; the run is full now, so round 1 owes security and test to be settled.
    assert _verdicts(root, capsys)["answered"]["why"] == "round 1 isn't a settled round of this run"
    _review(root, 1, "security", "VERDICT: PASS")
    _review(root, 1, "test", "VERDICT: PASS")
    out = _verdicts(root, capsys)
    assert out["missing"] == out["reviewers"] and "security" in out["missing"]
    assert out["answered"]["why"] == "the delta touches sensitive path(s) src/secret/key.py"
    assert out["answered"]["narrowed"] is False


def test_an_answer_past_the_size_reviews_in_full(tmp_path, capsys, monkeypatch) -> None:
    """257 R4: more than `ANSWER_DELTA_PATHS` paths changed."""
    assert factory.ANSWER_DELTA_PATHS == 5
    root = _change(tmp_path)
    _answered_round(root, capsys, monkeypatch, *(f"src/n{i}.py" for i in range(6)))
    out = _verdicts(root, capsys)
    assert out["missing"] == out["reviewers"] and "security" in out["missing"]
    assert out["answered"]["why"] == "the delta changes 6 paths, past 5"


def test_an_answer_no_reviewer_is_called_for_reviews_in_full(tmp_path, capsys, monkeypatch):
    """257 R4: a run of security and docs alone, and a delta under `tests/`, which calls neither
    the docs reviewer nor any other in."""
    root = _change(tmp_path)
    _on_base(root, 'reviewers = ["security"]\n')
    _answered_round(root, capsys, monkeypatch, "tests/test_b.py")
    out = _verdicts(root, capsys)
    assert out["reviewers"] == ["security", "docs"]
    assert out["missing"] == ["security", "docs"]
    assert out["answered"]["why"] == "no reviewer of this run is one an answer's delta calls for"


def test_a_rework_round_an_answer_adds_to_reviews_in_full(tmp_path, capsys, monkeypatch) -> None:
    """257 R5: round 2 written by a rework, then an answer added to it: every reviewer."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1, code="CHANGES")
    _review(root, 1, "docs", "VERDICT: PASS")
    _verified(root, 1, kept=["code: code fix 1"])
    _build_report(root, 2)
    (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None, []))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 0 and out["answered"] is False, out
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"]) == ("review", 2)
    assert out["missing"] == out["reviewers"] and "security" in out["missing"]
    assert out["answered"] is None


def test_a_restart_round_reviews_in_full(tmp_path, capsys, monkeypatch) -> None:
    """257 R6: a restart's round is a fresh build, and an answer added to it is no record."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    code, out = _restart(root, capsys)
    assert code == 0, out
    _build_report(root, 4)
    (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None, []))
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 0 and out["answered"] is False, out
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"]) == ("review", 4)
    assert out["missing"] == out["reviewers"] and "security" in out["missing"]


def test_a_narrowed_round_completes_on_its_own_list(tmp_path, capsys, monkeypatch) -> None:
    """257 R7: once its narrowed reviewers filed, the round is complete: all PASS is `approve`, a
    CHANGES `arbitrate`, never a review asking security."""
    root = _change(tmp_path)
    _answered_round(root, capsys, monkeypatch, "src/b.py")
    for role in ("code", "test", "behaviour", "docs"):
        _review(root, 2, role, "VERDICT: PASS")
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["missing"], out["answered"]) == ("approve", 2, [], None)
    assert out["rounds"][-1]["complete"] is True
    _review(root, 2, "code", "VERDICT: CHANGES", "src/b.py:1: rename it")
    assert (_verdicts(root, capsys)["next"], _verdicts(root, capsys)["round"]) == ("arbitrate", 2)


def test_a_rule_flipping_asks_the_rest(tmp_path, capsys, monkeypatch) -> None:
    """257 R7: a narrowed round reads incomplete again once a rule widens it, here the base
    branch's sensitive list growing to cover its delta, and the reviewers it lacks are asked."""
    root = _change(tmp_path)
    _answered_round(root, capsys, monkeypatch, "src/b.py")
    for role in ("code", "test", "behaviour", "docs"):
        _review(root, 2, role, "VERDICT: PASS")
    assert _verdicts(root, capsys)["next"] == "approve"
    _sensitive_on_main(root, "src/b.py")
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["missing"]) == ("review", 2, ["security"])
    assert out["answered"]["why"] == "the delta touches sensitive path(s) src/b.py"


def test_answered_is_null_without_a_record(tmp_path, capsys) -> None:
    """257 R8: a round with no answered record, and every step but `review`, says null."""
    root = _change(tmp_path)
    _build_report(root, 1)
    out = _verdicts(root, capsys)
    assert out["next"] == "review" and out["answered"] is None
    assert _verdicts(_change(tmp_path / "other"), capsys)["answered"] is None


def test_the_readme_names_the_answer_round() -> None:
    """257 R13: the factory README says the record and its bound, and `verdicts` its field."""
    text = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    assert "round-<N>.answered.md" in text and "ANSWER_DELTA_PATHS" in text
    assert "`answered`" in inspect.getdoc(factory.cmd_verdicts)


UI_TOML = '[ui]\nserve = "serve {port}"\nshoot = "shoot {url} {out}"\npaths = ["web/"]\n'


@pytest.mark.parametrize(
    "earlier, answered, joins",
    [(["web/index.html"], "web/page.html", True), (["web/index.html"], "src/b.py", False)],
    ids=["on-ui-paths", "off-ui-paths"],
)
def test_the_ui_reviewers_join_an_answer_round_by_its_delta(
    tmp_path, capsys, monkeypatch, earlier, answered, joins
) -> None:
    """257 R3: in a run the `[ui]` reviewers join, a narrowed round holds `ui` and `ux` when its
    delta touches `[ui] paths`, and neither when it doesn't. Round 1 touches `web/` too, so the UI
    reviewers ran it and it is settled."""
    root = _change(tmp_path)
    _on_main(root, UI_TOML)
    for path in earlier:
        _touch(root, path)
    _answered_round(root, capsys, monkeypatch, answered)
    out = _verdicts(root, capsys)
    assert {"ui", "ux"} <= set(out["reviewers"]), "the run's [ui] joins"
    assert out["answered"]["narrowed"] is True, out["answered"]
    held = {"ui", "ux"} & set(out["missing"])
    assert held == ({"ui", "ux"} if joins else set())
    assert "security" not in out["missing"]


def test_an_answer_round_starting_a_restart_reviews_in_full(tmp_path, capsys, monkeypatch):
    """257 R4: an answer that wrote a restart's own round has round N-1 before the run's
    `first`, so it is no settled round of this run: the whole list."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    code, out = _restart(root, capsys)
    assert code == 0, out
    _run(capsys, factory.cmd_snapshot, root, "008", 3)
    (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    reply = "Answered it.\n" + EVIDENCE
    monkeypatch.setattr(
        factory, "_claude", lambda argv, cwd: (0, [reply], None, None, said_calls(reply))
    )
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 0 and out["answered"] is True, out
    _run(capsys, factory.cmd_snapshot, root, "008", 4)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["first"]) == ("review", 4, 4)
    assert out["missing"] == out["reviewers"] and "security" in out["missing"]
    assert out["answered"]["why"] == "round 3 isn't a settled round of this run"


# ---------------------------------------------------------------- a person's direction (273)


DIRECTION = "- [x] R1 (person, direction): keep the screen in this change\n"


def _direct(folder: Path, line: str = DIRECTION) -> None:
    path = folder / "decisions.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else "# Decisions\n\n"
    path.write_text(text + line, encoding="utf-8")


def _session(root: Path, monkeypatch, reply: str = "Followed it.\n") -> list[str]:
    """The builder's session on record, and a stand-in that keeps each prompt and writes a file."""
    folder = root / ".sdlc" / "work" / NAME
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    seen: list[str] = []

    def session(argv, cwd):
        seen.append(argv[argv.index("-p") + 1])
        _touch(root, f"src/directed-{len(seen)}.py")
        return 0, [reply + EVIDENCE], None, None, said_calls(reply + EVIDENCE)

    monkeypatch.setattr(factory, "_claude", session)
    return seen


def test_verdicts_names_direct_for_an_undelivered_direction(tmp_path, capsys, monkeypatch):
    """273 R4: an undelivered direction names `direct` over the gate of a build no review has
    started on and over `approve`; a review or an arbitration in flight finishes first. A direct
    round is gated again, then reviewed by the run's whole list."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _gate_config(root, "true")
    _build_report(root, 1)
    _direct(folder)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["directing"]) == ("direct", 1, ["R1"]), out
    seen = _session(root, monkeypatch)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
    assert code == 0 and out["to"].endswith("build/round-1.md") and out["directed"] == ["R1"]
    assert "R1: keep the screen in this change" in seen[-1]
    assert (folder / "build" / "round-1.md").read_text(encoding="utf-8").count("Followed it.") == 1
    assert _verdicts(root, capsys)["next"] == "gate", "the direct round is gated"
    _gate(root, capsys)
    out = _verdicts(root, capsys)
    assert out["next"] == "review" and out["missing"] == out["reviewers"], "the whole list"
    assert FULL[0] in out["missing"] and "security" in out["missing"]
    # A review in flight, then an arbitration, finish before a new direction is sent.
    _review(root, 1, "code", "VERDICT: CHANGES", "code fix 1")
    _direct(folder, DIRECTION.replace("R1", "R2"))
    assert _verdicts(root, capsys)["next"] == "review"
    for role in out["missing"][1:]:
        _review(root, 1, role, "VERDICT: PASS")
    assert _verdicts(root, capsys)["next"] == "arbitrate"
    # A round that passed: R2 is sent before the approver reads the build.
    _verified(root, 1, dropped=["code: code fix 1"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["directing"]) == ("direct", 1, ["R2"]), out
    code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
    assert code == 0 and out["to"].endswith("build/round-2.md"), out
    assert _verdicts(root, capsys)["next"] == "gate"
    _gate(root, capsys)
    assert (_verdicts(root, capsys)["next"], _verdicts(root, capsys)["round"]) == ("review", 2)


REASKED = (
    "- DECISION: [blocking] Page the drafts list at 50?\n"
    "  - OPTION: 50 — one screen's worth\n"
    "  - OPTION: 100 — fewer pages\n"
    "  - WHY: the spec's list view shows 50\n"
)


def test_a_blocking_reraise_resumes_the_builder_with_the_answer(tmp_path, capsys, monkeypatch):
    """273 R6: a decided line the builder raised again in an unreviewed round is never asked of
    the person: `direct` tells the builder the answer, once a round, then the gate."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _gate_config(root, "true")
    _build_report(root, 1, REASKED)
    _run(capsys, factory.cmd_decisions, root, "008")
    ledger = folder / "decisions.md"
    text = ledger.read_text(encoding="utf-8").replace("- [ ] D1", "- [x] D1")
    ledger.write_text(text.replace("at 50?\n", "at 50? → decided: 50\n", 1), encoding="utf-8")
    _gate(root, capsys)
    _round(root, 1, code="CHANGES")
    _verified(root, 1, kept=["code: code fix 1"])
    _build_report(root, 2, REASKED.replace("at 50?", "at 50 or 100, as before?"))
    _, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert out["reraised"] == [{"id": "D1", "source": "builder round 2"}] and out["pending"] == []
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"]) == ("direct", 2), out
    assert out["again"] == [{"id": "D1", "answer": "50"}]
    seen = _session(root, monkeypatch, reply=REASKED.replace("at 50?", "at fifty?"))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
    assert code == 0 and out["directed"] == ["D1"], out
    # 456 R8: and the builder is asked to say it built it.
    told = seen[-1]
    assert "D1 is decided in decisions.md: 50. Build on it; never raise it again, and once" in told
    assert "`- BUILT: D1: <what you built>`" in told
    _, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert out["added"] == [] and out["pending"] == []
    assert _verdicts(root, capsys)["next"] == "gate", "a third raise moves the run on"


# ---------------------------------------------------------------- the person's words mid-run (378)


def _told(root: Path, capsys, words: str) -> None:
    """The person's direction as the build skill gives it: the words file, then `tell`."""
    path = root / ".sdlc" / "work" / NAME / "runs" / "tell.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(words, encoding="utf-8")
    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    assert code == 0, out


@pytest.mark.usefixtures("as_the_person")
def test_a_direction_told_during_a_review_reads_as_direct_not_stop(tmp_path, capsys, monkeypatch):
    """378 R5: a direction told while the builder's session runs, and another told while a round's
    reviews are in flight, each reach `directing` once the session ends; `next` is `direct`,
    never `stop`, and the builder's `direct` prompt carries the words."""
    root = _change(tmp_path, stage="build")
    reply = "Built it.\n" + EVIDENCE

    def builder(argv, cwd):
        _told(root, capsys, "keep the screen in this change")
        _touch(root, "src/drafts.py")
        return 0, [reply], None, None, said_calls(reply)

    monkeypatch.setattr(factory, "_claude", builder)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and "problem" not in out, out
    out = _verdicts(root, capsys)
    assert (out["next"], out["directing"]) == ("direct", ["R1"]), out
    seen = _session(root, monkeypatch)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "direct", None, None)
    assert code == 0 and out["directed"] == ["R1"], out
    assert "R1: keep the screen in this change" in seen[-1]
    out = _verdicts(root, capsys)
    _review(root, 1, out["missing"][0], "VERDICT: PASS")
    _told(root, capsys, "build it in mock mode")
    for role in out["missing"][1:]:
        _review(root, 1, role, "VERDICT: PASS")
    out = _verdicts(root, capsys)
    assert (out["next"], out["directing"], out["problems"]) == ("direct", ["R2"], []), out


FINDING_LINE = "- FINDING: The spec's R2 assumes one draft per user; the code allows many.\n"


def test_an_open_finding_stops_nothing(tmp_path, capsys) -> None:
    """378 R7: an open finding is never `pending` or `assumed`, never a reason, and the loop goes
    on past it: a build with one reads `review`, its reviewed round `approve`."""
    root = _change(tmp_path)
    _build_report(root, 1, FINDING_LINE)
    _run(capsys, factory.cmd_decisions, root, "008")
    found = [{"id": "D1", "source": "builder round 1", "text": FINDING_LINE[11:].strip()}]
    out = _verdicts(root, capsys)
    assert (out["next"], out["pending"], out["assumed"]) == ("review", [], []), out
    assert out["findings"] == found, out
    _round(root, 1)
    out = _verdicts(root, capsys)
    assert (out["next"], out["problems"], out["findings"]) == ("approve", [], found), out


def test_verdicts_lists_open_findings_beside_any_step(tmp_path, capsys) -> None:
    """378 R8: `findings` lists each open finding as `{"id", "source", "text"}`, at a `review`, at
    a `decide` and at a `stop`; a ticked one is gone from it."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1, FINDING_LINE)
    _run(capsys, factory.cmd_decisions, root, "008")
    want = [{"id": "D1", "source": "builder round 1", "text": FINDING_LINE[11:].strip()}]
    out = _verdicts(root, capsys)
    assert (out["next"], out["findings"]) == ("review", want), out
    _review(root, 1, "code", "VERDICT: PASS")
    review = folder / "reviews" / "round-1" / "code.md"
    review.write_text(review.read_text() + "- DECISION: [blocking] Keep drafts forever?\n")
    _run(capsys, factory.cmd_decisions, root, "008")
    out = _verdicts(root, capsys)
    assert (out["next"], out["findings"]) == ("decide", want), out
    _git(root, "commit", "-q", "--allow-empty", "-m", "an agent committed")
    out = _verdicts(root, capsys, head="0000000")
    assert (out["next"], out["findings"]) == ("stop", want), out
    ledger = folder / "decisions.md"
    ledger.write_text(ledger.read_text().replace("- [ ] D1", "- [x] D1"), encoding="utf-8")
    assert _verdicts(root, capsys)["findings"] == []


# ---------------------------------------------------------------- a requirement added (378)

AMEND_Q = "R1 doesn't cover the archive page the person asked for. Add a requirement?"
AMEND_WORDS = "The archive page lists drafts older than 30 days, and `test_archive` fails without."
AMEND_LINE = (
    f"- [x] D1 (builder round 1, blocking): {AMEND_Q} → decided: add a requirement: {AMEND_WORDS}\n"
)
AMENDED_SPEC = MOVE_SPEC.replace(
    "`test_old_drafts` fails if one stays.\n\n## Design",
    f"`test_old_drafts` fails if one stays.\nR4. {AMEND_WORDS} (added by D1)\n\n## Design",
)


def _amend_run(tmp_path: Path, ledger: str | None = AMEND_LINE, spec: str = MOVE_SPEC) -> Path:
    """A Tier 2 run whose builder asked to add a requirement in round 1, with the answer."""
    root = _move_run(tmp_path, None, spec)
    if ledger is not None:
        (root / ".sdlc" / "work" / NAME / "decisions.md").write_text(
            f"# Decisions\n\n{ledger}", encoding="utf-8", newline="\n"
        )
    return root


def _amend(root, capsys) -> tuple[int, dict]:
    return _run(capsys, factory.cmd_amend, root, "008")


@pytest.mark.portable
@pytest.mark.parametrize(
    "ledger, amends",
    [
        (AMEND_LINE, ["D1"]),
        (AMEND_LINE.replace("add a requirement:", "Add A Requirement:"), ["D1"]),
        (AMEND_LINE.replace(AMEND_WORDS, AMEND_WORDS + " @ fig-v2"), ["D1"]),
        (f"- [ ] D1 (builder round 1, blocking): {AMEND_Q}\n", []),
        (AMEND_LINE.replace("blocking", "default"), []),
        (AMEND_LINE.replace("→ decided:", "→ decided by autopilot:"), []),
        (AMEND_LINE.replace("→ decided:", "→ superseded by D2 → decided:"), []),
        (AMEND_LINE.replace("add a requirement:", "keep the scope:"), []),
        (AMEND_LINE.replace(f"add a requirement: {AMEND_WORDS}", "add a requirement:  "), []),
    ],
    ids=["person", "any-case", "version", "open", "default", "autopilot", "superseded",
         "other", "no-words"],
)  # fmt: skip
def test_only_the_persons_answer_amends_the_spec(tmp_path, ledger, amends) -> None:
    """378 R11: a blocking line ticked with the person's `add a requirement: <words>` answer, read
    before any ` @ <version>`, and nothing else: never autopilot's, an open line, a default, a
    superseded one or an answer with no words."""
    root = _amend_run(tmp_path, ledger)
    found = factory.amend_answers(factory.read_ledger(root / ".sdlc" / "work" / NAME))
    assert [d["id"] for d in found] == amends, found


@pytest.mark.portable
def test_a_decided_amendment_names_the_amend_step(tmp_path, capsys) -> None:
    """378 R11: a decided amendment the spec doesn't hold yet names `amend` before any gate or
    review, with the decision and the words; a move answered beside it goes first; once added,
    the run goes on. A spec with no requirement items is a stop; a Tier 1 never amends."""
    root = _amend_run(tmp_path)
    out = _verdicts(root, capsys)
    assert (out["next"], out["amending"]) == ("amend", {"decision": "D1", "words": AMEND_WORDS})
    assert "amend" in factory.STEPS and "amend" in factory.run_records.PAUSES
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    spec.write_text(AMENDED_SPEC, encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["amending"]) == ("review", None), out
    root = _amend_run(tmp_path / "both", AMEND_LINE + MOVE_LINE.replace("D1", "D2"))
    assert _verdicts(root, capsys)["next"] == "move"
    root = _amend_run(tmp_path / "bare", spec=MOVE_SPEC.split("R1. ")[0] + "## Design\n\nA.\n")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "rerun"), out
    problem = next(p for p in out["problems"] if "D1" in p)
    assert "no requirement" in problem and "edit spec.md by hand" in problem, problem
    root = _amend_run(tmp_path / "tier1")
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1"), "utf-8")
    assert _verdicts(root, capsys)["next"] == "review"


@pytest.mark.portable
def test_amend_adds_one_numbered_requirement_and_nothing_else(tmp_path, capsys) -> None:
    """378 R12: one line after the last item, its list marker, the next number and `(added by
    D<n>)`; every other byte kept. A last item with sub-bullets keeps them; a list-marked item's
    marker is the new one's."""
    root = _amend_run(tmp_path)
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    code, out = _amend(root, capsys)
    assert code == 0 and out["refusals"] == [], out
    assert (out["decision"], out["requirement"]) == ("D1", "R4"), out
    assert spec.read_bytes() == AMENDED_SPEC.encode("utf-8")
    assert _verdicts(root, capsys)["next"] == "review"
    bullets = (
        MOVE_SPEC.replace(
            "fails if one stays.\n\n",
            "fails if one stays:\n- `test_old_drafts`\n- a dated draft\n\n",
        )
        .replace("R2. The drafts", "- **R2.** The drafts")
        .replace("R3. A draft", "- **R3.** A draft")
    )
    root = _amend_run(tmp_path / "bullets", spec=bullets)
    assert _amend(root, capsys)[0] == 0
    text = (root / ".sdlc" / "work" / NAME / "spec.md").read_text(encoding="utf-8")
    assert text == bullets.replace(
        "- a dated draft\n\n", f"- a dated draft\n- **R4.** {AMEND_WORDS} (added by D1)\n\n"
    ), text


@pytest.mark.portable
@pytest.mark.parametrize(
    "nits, k",
    [
        ("- **R4** (nit 2026-12-01-1): The list is sorted.\n", "R5"),
        ("R4: The list is sorted.\n", "R5"),
        ("- R4 (nit 2026-12-01-1). The list is sorted.\n", "R5"),
        ("- **R4** (nit a): A.\n- R5: B.\n- R6 (nit c). C.\n", "R7"),
        ("**R9**: A.\nR6) B.\n", "R10"),
    ],
    ids=["bold", "colon", "parenthesised", "every-shape", "highest-not-last"],
)
def test_amend_numbers_past_every_requirement(nits, k) -> None:
    """Bug 2026-12-19-19: the added requirement's number is one past the highest `R<n>` id in
    `## Requirements`, whatever shape its item has, so the spec never holds one number twice; the
    line still follows the last `R<n>.` item's block in today's form."""
    spec = MOVE_SPEC.replace("fails if one stays.\n\n", f"fails if one stays.\n\n{nits}\n")
    out = factory.amend_spec(spec, AMEND_WORDS, "D1")
    assert out is not None and out[1] == k, out
    assert out[0] == spec.replace(
        "fails if one stays.\n\n", f"fails if one stays.\n{k}. {AMEND_WORDS} (added by D1)\n\n"
    )
    assert factory.amend_spec(MOVE_SPEC, AMEND_WORDS, "D1") == (AMENDED_SPEC, "R4")


@pytest.mark.portable
def test_amend_rerun_adds_nothing(tmp_path, capsys) -> None:
    """378 R12: a second `amend` finds the `(added by D1)` item: refused, writing nothing."""
    root = _amend_run(tmp_path)
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    assert _amend(root, capsys)[0] == 0
    code, out = _amend(root, capsys)
    assert code == 1 and "not 'amend'" in out["refusals"][0], out
    assert spec.read_bytes() == AMENDED_SPEC.encode("utf-8")


@pytest.mark.portable
def test_amend_refuses_autopilots_line_and_tier_1(tmp_path, capsys) -> None:
    """378 R12: refused, writing nothing, for a line autopilot decided (saying so) and for a
    Tier 1 change."""
    root = _amend_run(tmp_path, AMEND_LINE.replace("→ decided:", "→ decided by autopilot:"))
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    code, out = _amend(root, capsys)
    assert code == 1 and "autopilot" in out["refusals"][0], out
    assert spec.read_bytes() == MOVE_SPEC.encode("utf-8")
    root = _amend_run(tmp_path / "tier1")
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1"), "utf-8")
    code, out = _amend(root, capsys)
    assert code == 1 and "Tier 2" in out["refusals"][0], out


# ------------------------------------------------------- a requirement changed or dropped (517)

REWRITE_Q = "The person's direction contradicts R2. Change it?"
CHANGE_WORDS = "The drafts list fits 320 pixels wide, and `test_narrow` fails on a wider one."
CHANGE_LINE = (
    f"- [x] D1 (builder round 1, blocking): {REWRITE_Q} → decided: change R2 to: {CHANGE_WORDS}\n"
)
DROP_LINE = f"- [x] D1 (builder round 1, blocking): {REWRITE_Q} → decided: drop R2\n"
R2_BLOCK = "R2. The drafts list reads well on a phone,\n  judged by eye at 375 pixels wide.\n"
CHANGED_SPEC = MOVE_SPEC.replace(R2_BLOCK, f"R2. {CHANGE_WORDS} (changed by D1)\n")
DROPPED_SPEC = MOVE_SPEC.replace(
    R2_BLOCK,
    "R2. ~~The drafts list reads well on a phone, judged by eye at 375 pixels wide.~~ "
    "(dropped by D1)\n",
)


def _rewrite(root, capsys) -> tuple[int, dict]:
    return _run(capsys, factory.cmd_rewrite, root, "008")


def _rewrite_ledger(root: Path, *lines: str) -> None:
    (root / ".sdlc" / "work" / NAME / "decisions.md").write_text(
        "# Decisions\n\n" + "".join(lines), encoding="utf-8", newline="\n"
    )


def _tier1(root: Path) -> None:
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    text = intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1")
    intent.write_text(text, encoding="utf-8", newline="\n")


@pytest.mark.portable
@pytest.mark.parametrize(
    "ledger, found",
    [
        (CHANGE_LINE, [("D1", "R2", "change", CHANGE_WORDS)]),
        (DROP_LINE, [("D1", "R2", "drop", None)]),
        (CHANGE_LINE.replace("→ decided:", "→ decided by autopilot:"), []),
        (CHANGE_LINE.replace("blocking", "default"), []),
        (f"- [ ] D1 (builder round 1, blocking): {REWRITE_Q}\n", []),
        (CHANGE_LINE.replace("→ decided:", "→ superseded by D2 → decided:"), []),
        (CHANGE_LINE.replace(f"change R2 to: {CHANGE_WORDS}", "change R2 to:  "), []),
        (DROP_LINE.replace("drop R2", "dropping R2"), []),
        (DROP_LINE.replace("drop R2", "drop R2: no longer needed"), [("D1", "R2", "drop", None)]),
        (CHANGE_LINE.replace("change R2 to:", "CHANGE r2 TO:"),
         [("D1", "R2", "change", CHANGE_WORDS)]),
        (CHANGE_LINE.replace(CHANGE_WORDS, CHANGE_WORDS + " @ v2"),
         [("D1", "R2", "change", CHANGE_WORDS)]),
    ],
    ids=["change", "drop", "autopilot", "default", "open", "superseded", "no-words", "dropping",
         "drop-reason", "upper-case", "version"],
)  # fmt: skip
def test_only_the_persons_answer_rewrites_the_spec(tmp_path, ledger, found) -> None:
    """517 R7: a blocking line ticked with the person's `change R<n> to: <words>` or `drop R<n>`,
    any case, read before any ` @ <version>`, and nothing else: never autopilot's, a default, an
    open or superseded line, a change with no words, or a word that only starts `drop`."""
    root = _amend_run(tmp_path, ledger)
    got = factory.rewrite_answers(factory.read_ledger(root / ".sdlc" / "work" / NAME))
    assert [(d["id"], d["requirement"], d["kind"], d["words"]) for d in got] == found, got


@pytest.mark.portable
def test_a_decided_rewrite_names_the_rewrite_step(tmp_path, capsys) -> None:
    """517 R8: a decided change the spec doesn't show yet names `rewrite`, with `rewriting`, after
    a `move` and an `amend` answered beside it; once made, the run goes on; a Tier 1 never
    rewrites."""
    root = _amend_run(tmp_path, CHANGE_LINE)
    out = _verdicts(root, capsys)
    want = {"decision": "D1", "requirement": "R2", "kind": "change", "words": CHANGE_WORDS}
    assert (out["next"], out["rewriting"]) == ("rewrite", want), out
    assert "rewrite" in factory.STEPS and "rewrite" in factory.run_records.PAUSES
    assert "rewrite" in factory.OWED_WRITERS
    (root / ".sdlc" / "work" / NAME / "spec.md").write_text(CHANGED_SPEC, encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["rewriting"]) == ("review", None), out
    moving = MOVE_LINE.replace("D1", "D2").replace("R2", "R3")
    root = _amend_run(tmp_path / "move", CHANGE_LINE + moving)
    assert _verdicts(root, capsys)["next"] == "move"
    root = _amend_run(tmp_path / "amend", CHANGE_LINE + AMEND_LINE.replace("D1", "D2"))
    assert _verdicts(root, capsys)["next"] == "amend"
    root = _amend_run(tmp_path / "tier1", CHANGE_LINE)
    _tier1(root)
    assert _verdicts(root, capsys)["next"] == "review"


@pytest.mark.portable
@pytest.mark.parametrize(
    "before, after",
    [
        (MOVE_SPEC.replace(R2_BLOCK, "R2. The drafts list reads well on a phone.\n"), CHANGED_SPEC),
        (MOVE_SPEC.replace("R2. The drafts", "1. **R2.** The drafts"),
         CHANGED_SPEC.replace(f"R2. {CHANGE_WORDS}", f"1. **R2.** {CHANGE_WORDS}")),
        (MOVE_SPEC.replace(R2_BLOCK, "- R2. The drafts list:\n  - reads well on a phone\n")
         .replace("R3. A draft", "- R3. A draft"),
         CHANGED_SPEC.replace(f"R2. {CHANGE_WORDS}", f"- R2. {CHANGE_WORDS}")
         .replace("R3. A draft", "- R3. A draft")),
    ],
    ids=["bare", "numbered-bold-two-lines", "sub-bullet"],
)  # fmt: skip
def test_rewrite_changes_one_requirement_and_nothing_else(tmp_path, capsys, before, after) -> None:
    """517 R9: the requirement's block, its continuation and sub-bullets included, becomes one
    line, its prefix as written, the person's words and `(changed by D<n>)`; every other byte,
    frontmatter included, is kept."""
    root = _amend_run(tmp_path, CHANGE_LINE, before)
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    code, out = _rewrite(root, capsys)
    assert code == 0 and out["refusals"] == [], out
    assert (out["decision"], out["requirement"], out["kind"]) == ("D1", "R2", "change"), out
    assert spec.read_bytes() == after.encode("utf-8")
    # An added requirement keeps its mark, before the change's.
    added = factory.rewrite_spec(AMENDED_SPEC, "R4", "change", "Archived drafts.", "D2")
    assert added == AMENDED_SPEC.replace(
        f"R4. {AMEND_WORDS} (added by D1)", "R4. Archived drafts. (added by D1) (changed by D2)"
    ), added


@pytest.mark.portable
def test_rewrite_drops_one_requirement_and_keeps_its_number(tmp_path, capsys) -> None:
    """517 R10: the block becomes its prefix, its text struck, then `(dropped by D<n>)`; the
    number stays outside the strike, read by both requirement patterns, and the item reads as
    `dropped`; an added mark goes after the struck text."""
    root = _amend_run(tmp_path, DROP_LINE)
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    code, out = _rewrite(root, capsys)
    assert code == 0 and (out["requirement"], out["kind"]) == ("R2", "drop"), out
    assert spec.read_bytes() == DROPPED_SPEC.encode("utf-8")
    items = {x["id"]: x["dropped"] for x in factory.requirement_items(DROPPED_SPEC)}
    assert items == {"R1": False, "R2": True, "R3": False}, items
    line = next(x for x in DROPPED_SPEC.splitlines() if x.startswith("R2."))
    assert factory.REQ_ITEM_RE.match(line) and factory.REQ_ID_RE.match(line).group(1) == "2"
    bold = factory.rewrite_spec(
        MOVE_SPEC.replace("R2. The drafts", "1. **R2.** The drafts"), "R2", "drop", None, "D1"
    )
    assert bold == DROPPED_SPEC.replace("R2. ~~", "1. **R2.** ~~"), bold
    added = factory.rewrite_spec(AMENDED_SPEC, "R4", "drop", None, "D2")
    assert added == AMENDED_SPEC.replace(
        f"R4. {AMEND_WORDS} (added by D1)", f"R4. ~~{AMEND_WORDS}~~ (added by D1) (dropped by D2)"
    ), added


@pytest.mark.portable
def test_rewrite_rerun_writes_nothing(tmp_path, capsys) -> None:
    """517 R11: a second `rewrite` is refused and writes nothing, and `verdicts` names it no
    more; two changes of one requirement end on the later's words; a second drop is made."""
    root = _amend_run(tmp_path, CHANGE_LINE)
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    assert _rewrite(root, capsys)[0] == 0
    code, out = _rewrite(root, capsys)
    assert code == 1 and "not 'rewrite'" in out["refusals"][0], out
    assert spec.read_bytes() == CHANGED_SPEC.encode("utf-8")
    assert _verdicts(root, capsys)["next"] == "review"
    later = CHANGE_LINE.replace("D1", "D2").replace(CHANGE_WORDS, "The list fits any width.")
    root = _amend_run(tmp_path / "two", CHANGE_LINE + later)
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    assert _rewrite(root, capsys)[0] == 0
    assert _verdicts(root, capsys)["rewriting"]["decision"] == "D2"
    assert _rewrite(root, capsys)[0] == 0
    want = MOVE_SPEC.replace(R2_BLOCK, "R2. The list fits any width. (changed by D2)\n")
    assert spec.read_bytes() == want.encode("utf-8")
    assert _verdicts(root, capsys)["next"] == "review"
    assert _rewrite(root, capsys)[0] == 1 and spec.read_bytes() == want.encode("utf-8")
    root = _amend_run(tmp_path / "drops", DROP_LINE + DROP_LINE.replace("D1", "D2"))
    assert _rewrite(root, capsys)[0] == 0
    assert _verdicts(root, capsys)["next"] == "review"


@pytest.mark.portable
def test_rewrite_refuses_and_writes_nothing(tmp_path, capsys) -> None:
    """517 R12: refused, writing nothing, with no rewrite named, for a Tier 1 change, and for a
    line autopilot decided, naming it and saying a change is the person's."""
    cases = {
        "unnamed": (MOVE_LINE.replace("move R2 to Verification", "keep R2"), "not 'rewrite'"),
        "autopilot": (CHANGE_LINE.replace("→ decided:", "→ decided by autopilot:"), "D1"),
    }
    for name, (ledger, why) in cases.items():
        root = _amend_run(tmp_path / name, ledger)
        spec = root / ".sdlc" / "work" / NAME / "spec.md"
        code, out = _rewrite(root, capsys)
        assert code == 1 and why in out["refusals"][0], (name, out)
        assert spec.read_bytes() == MOVE_SPEC.encode("utf-8"), name
    assert "the person's" in out["refusals"][0], out
    root = _amend_run(tmp_path / "tier1", CHANGE_LINE)
    _tier1(root)
    code, out = _rewrite(root, capsys)
    assert code == 1 and "Tier 2" in out["refusals"][0], out
    assert (root / ".sdlc" / "work" / NAME / "spec.md").read_bytes() == MOVE_SPEC.encode("utf-8")


@pytest.mark.portable
@pytest.mark.parametrize(
    "spec, ledger, why",
    [
        (MOVE_SPEC.replace("R2. The drafts", "The drafts"), CHANGE_LINE, "holds no R2"),
        (MOVE_SPEC.replace("R3. A draft", "R2. A draft"), DROP_LINE, "holds R2 2 times"),
        (MOVED_SPEC, CHANGE_LINE.replace("D1", "D2"), "R2 moved to Verification"),
    ],
    ids=["missing", "twice", "moved"],
)
def test_a_rewrite_the_spec_cannot_place_stops(tmp_path, capsys, spec, ledger, why) -> None:
    """517 R12: an answer whose requirement the spec doesn't hold, holds twice, or shows moved to
    Verification before it is a `rerun` stop naming the decision, to edit spec.md by hand."""
    root = _amend_run(tmp_path, ledger, spec)
    out = _verdicts(root, capsys)
    assert (out["next"], out.get("way")) == ("stop", "rerun"), out
    problem = next(p for p in out["problems"] if "D" in p and "R2" in p)
    assert why in problem and problem.endswith("edit spec.md by hand, then rerun"), problem


@pytest.mark.portable
def test_amend_after_a_drop_numbers_past_it() -> None:
    """517 R13: a dropped requirement keeps its number, so `amend` never gives it out again."""
    dropped = factory.rewrite_spec(MOVE_SPEC, "R3", "drop", None, "D1")
    assert dropped is not None
    assert factory.amend_spec(dropped, AMEND_WORDS, "D2")[1] == "R4", dropped
    assert "R3. ~~A draft" in dropped, dropped


# ---------------------------------------------------- a spec numbered `1.`, `2.`, `3.` (539)


def _plain(spec: str) -> str:
    """`spec` with each `R<n>.` item's marker written `<n>.`, as the template's scaffold has it."""
    return re.sub(r"(?m)^R(\d+)\. ", r"\1. ", spec)


PLAIN_SPEC = _plain(MOVE_SPEC)


@pytest.mark.portable
def test_a_plain_list_reads_as_requirements() -> None:
    """539: with no `R<n>` item, each top-level `<n>.` item is `R<n>`, its marker the prefix, the
    same items close measures; an indented list, a bare marker and a line of prose opening with
    another requirement's id are none."""
    spec = PLAIN_SPEC.replace(
        "judged by eye at 375 pixels wide.\n",
        "judged by eye, as\n  R1 says:\n  1. at 375 pixels wide\n4.\n",
    )
    items = factory.requirement_items(spec)
    assert [(x["id"], x["prefix"]) for x in items] == [("R1", "1."), ("R2", "2."), ("R3", "3.")]
    assert items[1]["text"] == "The drafts list reads well on a phone, judged by eye, as R1 says:"
    assert list(sdlc.metrics.requirements(spec)) == ["R1", "R2", "R3"]


@pytest.mark.portable
@pytest.mark.parametrize(
    "first, ids",
    [("R1. ", ["R1"]), ("  R1. ", ["R1"]), ("3. R3. ", ["R3"]), ("- **R1.** ", ["R1"]),
     ("1. **R1. Saving.** ", ["R1"]), ("R1: ", []), ("  R1: ", []),
     ("3. R3: ", []), ("**R1** ", []), ("- R1 (nit a). ", [])],
)  # fmt: skip
def test_a_plain_list_beside_an_id_is_no_requirement(first, ids) -> None:
    """539: a section holding any `R<n>` item, in whatever shape, reads as it did before: its
    plain lists are its items' own."""
    spec = f"## Requirements\n\n{first}Saving keeps:\n1. one draft\n2. its date\n"
    assert [x["id"] for x in factory.requirement_items(spec)] == ids


@pytest.mark.portable
@pytest.mark.parametrize("said", ["R1) does.", "R1 (saving) does.", "R1: it does.", "R1. Then."])
def test_a_wrapped_line_opening_with_an_id_is_its_items_own(said) -> None:
    """539: an indented line under a plain item is its text whatever id it opens with, so it never
    decides how the section reads or cuts its item short, and each edit takes it along."""
    spec = PLAIN_SPEC.replace("  judged by eye at 375 pixels wide.\n", f"  judged as\n   {said}\n")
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
        ("**R2. The list** reads well.", "**The list** reads well."),
        ("R2. **R2. The list** reads well.", "**The list** reads well."),
        ("**R2.5 is** the least ratio.", None),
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
def test_move_keeps_a_plain_number() -> None:
    """539: a moved item keeps its `<n>.`, every other byte as `move` leaves an `R<n>.` spec."""
    assert factory.move_spec(PLAIN_SPEC, "R2", "D1") == _plain(MOVED_SPEC)


@pytest.mark.portable
def test_amend_adds_a_plain_number_to_a_plain_list() -> None:
    """539: the added item is `<k>.`, one past the highest wherever that stands, and never an
    `R<k>.`, even when the words open with an id of their own."""
    want = (_plain(AMENDED_SPEC), "R4")
    assert factory.amend_spec(PLAIN_SPEC, AMEND_WORDS, "D1") == want
    assert factory.amend_spec(PLAIN_SPEC, f"R4. {AMEND_WORDS}", "D1") == want
    out = factory.amend_spec(PLAIN_SPEC.replace("\n1. Saving", "\n9. Saving"), AMEND_WORDS, "D1")
    assert out[1] == "R10" and f"\n10. {AMEND_WORDS} (added by D1)\n" in out[0], out
    # An id a plain item's words cite is no requirement of this spec, so it counts for nothing.
    cited = PLAIN_SPEC.replace("  judged by eye", "  as\n  R30 says, judged by eye")
    assert factory.amend_spec(cited, AMEND_WORDS, "D1")[1] == "R4"


@pytest.mark.portable
@pytest.mark.parametrize("ident", ["", "R2. ", "R2: ", "**R2.** ", "**R2**: "])
def test_change_keeps_a_plain_number(ident) -> None:
    """539: a changed item keeps its `<n>.` and the item straight under it, and words that open
    with an id of their own never turn the list into an `R<n>.` one. Its sub-list, and a wrapped
    line there opening with an id, are its own."""
    want, words = _plain(CHANGED_SPEC), ident + CHANGE_WORDS
    assert factory.rewrite_spec(PLAIN_SPEC, "R2", "change", words, "D1") == want
    nested = PLAIN_SPEC.replace("375 pixels wide.\n", "375 pixels:\n  - wide, as\n    R1 says\n")
    assert factory.rewrite_spec(nested, "R2", "change", words, "D1") == want


@pytest.mark.portable
def test_drop_keeps_a_plain_number() -> None:
    """539: a dropped item keeps its `<n>.` before its struck words, and reads as dropped."""
    out = factory.rewrite_spec(PLAIN_SPEC, "R2", "drop", None, "D1")
    assert out == _plain(DROPPED_SPEC)
    assert [x["dropped"] for x in factory.requirement_items(out)] == [False, True, False]


@pytest.mark.portable
def test_verdicts_reads_past_a_change_on_a_plain_list(tmp_path, capsys) -> None:
    """539: `change R2 to:` on a plain-numbered spec names `rewrite`, which makes it, and the run
    goes on: no stop to edit spec.md by hand."""
    root = _amend_run(tmp_path, CHANGE_LINE, PLAIN_SPEC)
    out = _verdicts(root, capsys)
    want = {"decision": "D1", "requirement": "R2", "kind": "change", "words": CHANGE_WORDS}
    assert (out["next"], out["rewriting"]) == ("rewrite", want), out
    assert _rewrite(root, capsys)[0] == 0
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    assert spec.read_bytes() == _plain(CHANGED_SPEC).encode("utf-8")
    assert _verdicts(root, capsys)["next"] == "review"


@pytest.mark.portable
def test_changing_an_added_requirement_never_adds_it_again(tmp_path, capsys) -> None:
    """517 R13: an item whose `(added by D<n>)` is followed by a change's mark still counts as
    added, so `amend` never adds it a second time."""
    root = _amend_run(tmp_path, AMEND_LINE)
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    assert _amend(root, capsys)[0] == 0
    _rewrite_ledger(root, AMEND_LINE, CHANGE_LINE.replace("D1", "D2").replace("R2", "R4"))
    assert _verdicts(root, capsys)["next"] == "rewrite"
    assert _rewrite(root, capsys)[0] == 0
    text = spec.read_text(encoding="utf-8")
    assert f"R4. {CHANGE_WORDS} (added by D1) (changed by D2)\n" in text, text
    out = _verdicts(root, capsys)
    assert (out["next"], out["amending"]) == ("review", None), out


@pytest.mark.portable
def test_move_takes_a_changed_requirements_words(tmp_path, capsys) -> None:
    """517 R13: a requirement changed, then moved to Verification on a later answer, moves its new
    words, and the change, made before the move, stops nothing after it."""
    root = _amend_run(tmp_path, CHANGE_LINE)
    spec = root / ".sdlc" / "work" / NAME / "spec.md"
    assert _rewrite(root, capsys)[0] == 0
    _rewrite_ledger(root, CHANGE_LINE, MOVE_LINE.replace("D1", "D2"))
    assert _verdicts(root, capsys)["next"] == "move"
    assert _move(root, capsys)[0] == 0
    text = spec.read_text(encoding="utf-8")
    assert f"the person's to check: {CHANGE_WORDS} (changed by D1)\n" in text, text
    assert _verdicts(root, capsys)["next"] == "review"


@pytest.mark.portable
def test_an_untestable_line_for_a_dropped_requirement_stops_nothing(tmp_path, capsys) -> None:
    """517 R13: an `- UNTESTABLE:` line for a requirement the spec shows dropped never sends the
    run to the approver; one for a requirement still standing does."""
    root = _amend_run(tmp_path, DROP_LINE, DROPPED_SPEC)
    _build_report(root, 1, "- UNTESTABLE: R2: judged by eye\n")
    _round(root, 1)
    out = _verdicts(root, capsys)
    assert (out["untestable"], out["exhausted"]) == ([], False), out
    root = _amend_run(tmp_path / "standing", DROP_LINE, DROPPED_SPEC)
    _build_report(root, 1, "- UNTESTABLE: R2: judged by eye\n- UNTESTABLE: R3: needs a clock\n")
    _round(root, 1)
    out = _verdicts(root, capsys)
    assert (out["next"], out["untestable"]) == ("approve", ["R3: needs a clock"]), out


def test_decided_waits_for_the_rewrite(tmp_path, capsys, claude) -> None:
    """517 R14: `decided` is refused while verdicts names `rewrite`, and runs once it is made."""
    root = _amend_run(tmp_path, CHANGE_LINE)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "runs").mkdir()
    (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
    assert _verdicts(root, capsys)["next"] == "rewrite"
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 1 and any("rewrite" in r for r in out["refusals"]), out
    assert claude() == [], "no agent ran"
    assert _rewrite(root, capsys)[0] == 0
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 0, out
    assert len(claude()) == 1


@pytest.mark.portable
def test_rewrite_never_trips_the_builder_s_next_session(tmp_path, capsys, monkeypatch) -> None:
    """517 R14: `rewrite` edits spec.md between sessions, so the builder resumed after it stops
    nothing and leaves no `runs/edited.md`."""
    root = _amend_run(tmp_path, DROP_LINE)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "runs").mkdir()
    (folder / "runs" / "builder.sessions").write_text("s-1\n", encoding="utf-8")
    assert _rewrite(root, capsys)[0] == 0
    assert (folder / "spec.md").read_bytes() == DROPPED_SPEC.encode("utf-8")
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered."], None, None, []))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 0 and "problem" not in out, out
    assert not (folder / factory.EDITED).exists()


# ---------------------------------------------------------------- a step before the slow gate (448)


@pytest.mark.parametrize(
    ("line", "step", "before"),
    [
        ("- PERSON: [before build] run the admin deploy, the maintainer",
         "run the admin deploy, the maintainer", True),
        ("- PERSON: [Before Build] R4: create the tables, the admin",
         "R4: create the tables, the admin", True),
        ("- PERSON: [ before   build ] make the tables, the admin",
         "make the tables, the admin", True),
        ("- PERSON: `[before build]` R4: make the tables, the admin",
         "R4: make the tables, the admin", True),
        ("- PERSON: [BEFORE BUILD]  upload the key, the person",
         "upload the key, the person", True),
        ("- PERSON: R4: make the tables [before build], the admin",
         "R4: make the tables [before build], the admin", False),
        ("- PERSON: R4: upload the logo, the person", "R4: upload the logo, the person", False),
    ],
)  # fmt: skip
def test_the_before_build_marker_is_read_right_after_person(line, step, before) -> None:
    """448 R15: `[before build]` right after `- PERSON:`, any case, any run of spaces inside, with
    or without one pair of backticks, marks the step; anywhere else it is the step's own text."""
    assert factory.person_step(line) == (step, before)


def test_person_steps_list_a_marked_step_without_its_marker(tmp_path) -> None:
    """448 R15: `person_steps()` keeps listing a before-build step, its marker dropped."""
    root = _change(tmp_path)
    _build_report(
        root, 1, "- PERSON: [before build] R4: create the tables, the admin\n",
        "- PERSON: upload the logo, the person\n",
    )  # fmt: skip
    folder = root / ".sdlc" / "work" / NAME
    assert factory.person_steps(folder) == [
        "R4: create the tables, the admin", "upload the logo, the person",
    ]  # fmt: skip


def test_a_before_build_step_is_filed_once_as_a_blocking_line(tmp_path, capsys) -> None:
    """448 R16: `decisions` files each before-build step once as an open blocking line, its text
    `Before the slow gate: <step>`, from the builder's round, its options `done` then `not
    needed`; `verdicts` then names `decide`, and a rerun, or a later round repeating it, adds
    nothing."""
    root = _change(tmp_path)
    _build_report(
        root, 1, "- PERSON: [before build] R4: create the tables, the admin\n",
        "- PERSON: [before build] load the seed rows, the admin\n",
        "- PERSON: upload the logo, the person\n",
    )  # fmt: skip
    _round(root, 1)
    code, out = _run(capsys, factory.cmd_decisions, root, "008")
    assert code == 0 and out["added"] == ["D1", "D2"], out
    folder = root / ".sdlc" / "work" / NAME
    ledger = factory.read_ledger(folder)
    assert [d["text"] for d in ledger] == [
        "Before the slow gate: R4: create the tables, the admin",
        "Before the slow gate: load the seed rows, the admin",
    ]
    for d in ledger:
        assert (d["kind"], d["source"], d["open"]) == ("blocking", "builder round 1", True)
        assert [o["option"] for o in d["options"]] == ["done", "not needed"]
    out = _verdicts(root, capsys)
    assert (out["next"], out["pending"]) == ("decide", ["D1", "D2"]), out
    before = (folder / "decisions.md").read_text(encoding="utf-8")
    _run(capsys, factory.cmd_decisions, root, "008")
    assert (folder / "decisions.md").read_text(encoding="utf-8") == before
    _build_report(root, 2, "- PERSON: [before build] R4: create the tables, the admin\n")
    _run(capsys, factory.cmd_decisions, root, "008")
    assert (folder / "decisions.md").read_text(encoding="utf-8") == before


@pytest.mark.parametrize(
    ("answer", "listed"),
    [("done", False), ("not needed: the gate reads none", False), ("later", True), (None, True)],
)
def test_a_decided_before_build_step_leaves_the_persons_steps(tmp_path, capsys, answer, listed):
    """448 R18: a before-build step the person decided `done` or `not needed` leaves
    `person_steps()`, so the landing never names it again; open, or answered otherwise, it
    stays."""
    root = _change(tmp_path)
    _build_report(root, 1, "- PERSON: [before build] R4: create the tables, the admin\n")
    _run(capsys, factory.cmd_decisions, root, "008")
    folder = root / ".sdlc" / "work" / NAME
    path = folder / "decisions.md"
    if answer is not None:
        text = path.read_text(encoding="utf-8")
        line = (
            "- [ ] D1 (builder round 1, blocking): Before the slow gate: R4: create the tables, "
            "the admin"
        )
        assert line in text, text
        ticked = line.replace("- [ ]", "- [x]") + f"{factory.run_records.DECIDED}{answer}"
        path.write_text(text.replace(line, ticked), encoding="utf-8")
    want = ["R4: create the tables, the admin"] if listed else []
    assert factory.person_steps(folder) == want


# ---------------------------------------------------------------- checks off the list (652)


JOINED = "tr -s '[:space:]' ' ' < README.md | grep -qF 'a b'"
ON_LIST = "grep -qF 'repo' README.md"
ON_BASE = 'git diff --quiet "$SDLC_BASE" -- README.md'


def _checks_md(root: Path, *checks: tuple[str, str]) -> None:
    """Change 008's `checks.md`, one section a `(name, command)`."""
    sections = "".join(f"## {n}\n\nOnly a revert.\n\n```sh\n{c}\n```\n\n" for n, c in checks)
    (root / ".sdlc" / "work" / NAME / "checks.md").write_text(f"# Checks\n\n{sections}", "utf-8")


def _off_list_lines(root: Path, n: int) -> list[dict]:
    path = factory.off_list_path(root / ".sdlc" / "work" / NAME, n)
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()]


def test_snapshot_records_the_checks_the_read_only_list_refuses(
    tmp_path, capsys, monkeypatch
) -> None:
    """652 R4: `snapshot` writes `build/round-<N>.off-list.md`, vouched, naming each check the
    read-only list refuses with its command and why, leaving out an on-list check and one naming
    `"$SDLC_BASE"`; a rewrite onto the list removes it, as does a `checks.md` that won't read."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _checks_md(root, ("Joined", JOINED), ("Token", ON_LIST), ("Unchanged", ON_BASE))
    _build_report(root, 1)
    code, out = _run(capsys, factory.cmd_snapshot, root, "008", 1)
    assert code == 0 and out["off_list"] == ["Joined"], out
    [line] = _off_list_lines(root, 1)
    assert (line["name"], line["command"]) == ("Joined", JOINED)
    assert line["why"] == "`<` outside single quotes", line
    record = factory.off_list_path(folder, 1)
    assert factory.vouched(root, folder, record)
    _checks_md(root, ("Joined", "grep -qzE 'a[[:space:]]+b' README.md"), ("Unchanged", ON_BASE))
    code, out = _run(capsys, factory.cmd_snapshot, root, "008", 1)
    assert code == 0 and out["off_list"] == [] and not record.exists(), out
    _checks_md(root, ("Joined", JOINED))
    _run(capsys, factory.cmd_snapshot, root, "008", 1)
    assert record.is_file()
    (folder / "checks.md").write_text("# Checks\n\n## No block\n\nNothing to run.\n", "utf-8")
    code, out = _run(capsys, factory.cmd_snapshot, root, "008", 1)
    assert code == 0 and not record.exists(), "a checks.md that won't read is never a refusal"


def test_an_off_list_check_reads_fix_before_the_gate_and_after_it(
    tmp_path, capsys, monkeypatch
) -> None:
    """652 R5: an unreviewed round whose vouched off-list record names a check reads `fix`, the
    check in `off_list`, before its gate has run and with a green gate on record."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root = _change(tmp_path)
    _gate_config(root, "true")
    _checks_md(root, ("Joined", JOINED))
    _build_report(root, 1)
    _run(capsys, factory.cmd_snapshot, root, "008", 1)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"]) == ("fix", 1), out
    [named] = out["off_list"]
    assert (named["name"], named["command"]) == ("Joined", JOINED) and named["why"], named
    root = _change(tmp_path / "green")
    _gate_config(root, "true")
    _build_report(root, 1)
    assert _gate(root, capsys)[1]["verdict"] == "PASS"
    _checks_md(root, ("Joined", JOINED))
    _run(capsys, factory.cmd_snapshot, root, "008", 1)
    out = _verdicts(root, capsys)
    assert out["next"] == "fix" and out["gate"]["current"] == "PASS", out


@pytest.mark.parametrize("hand", [False, True])
def test_checks_on_the_list_or_naming_the_base_read_gate(
    tmp_path, capsys, hand, monkeypatch
) -> None:
    """652 R5, R7: on-list checks and one naming `"$SDLC_BASE"` leave the loop at `gate`, and so
    does an off-list record the script didn't write: it reads as none."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root = _change(tmp_path)
    _gate_config(root, "true")
    _checks_md(root, ("Token", ON_LIST), ("Unchanged", ON_BASE))
    _build_report(root, 1)
    _run(capsys, factory.cmd_snapshot, root, "008", 1)
    if hand:
        line = json.dumps({"name": "Joined", "command": JOINED, "why": "by hand"})
        path = factory.off_list_path(root / ".sdlc" / "work" / NAME, 1)
        path.write_text(line + "\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert out["next"] == "gate" and out["off_list"] == [], out


def test_an_off_list_check_is_told_once_and_the_run_goes_on(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """652 R6: `agent --task fix` sends the `checks` part naming the check and the list's why, with
    no gate part while the gate isn't red; once the report is filed the check is told, vouched,
    and `verdicts` reads on, though the check is still off the list. An edited command still off
    the list is told again."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _gate_config(root, "true")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    _checks_md(root, ("Joined", JOINED))
    _run(capsys, factory.cmd_snapshot, root, "008", 1)
    [named] = _verdicts(root, capsys)["off_list"]
    code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
    assert code == 0 and out.get("told") == ["Joined"], out
    argv = claude()[-1]["argv"]
    prompt = argv[argv.index("-p") + 1]
    assert "Joined" in prompt and named["why"] in prompt, prompt
    assert "The gate failed" not in prompt, prompt
    told = folder / factory.CHECKS_TOLD
    assert factory.vouched(root, folder, told)
    _run(capsys, factory.cmd_snapshot, root, "008", 1)
    assert factory.off_list_path(folder, 1).is_file(), "still off the list"
    out = _verdicts(root, capsys)
    assert out["next"] == "gate" and out["off_list"] == [], out
    _checks_md(root, ("Joined", JOINED.replace("'a b'", "'a c'")))
    _run(capsys, factory.cmd_snapshot, root, "008", 1)
    assert _verdicts(root, capsys)["next"] == "fix", "a new command is told again"


def test_a_red_gate_and_an_off_list_check_are_one_fix(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """652 R5, R6: a red gate with an untold off-list check is one `fix`, its prompt both parts."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root = _change(tmp_path)
    _gate_config(root, "exit 3")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    _checks_md(root, ("Joined", JOINED))
    _run(capsys, factory.cmd_snapshot, root, "008", 1)
    assert _verdicts(root, capsys)["next"] == "fix"
    _gate(root, capsys)
    out = _verdicts(root, capsys)
    assert out["next"] == "fix" and out["gate"]["current"] == "FAIL" and out["off_list"], out
    code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
    assert code == 0 and out.get("told") == ["Joined"], out
    argv = claude()[-1]["argv"]
    prompt = argv[argv.index("-p") + 1]
    assert "The gate failed on round 1" in prompt and "Joined" in prompt, prompt


def test_a_failed_fix_tells_nothing(tmp_path, capsys, claude, monkeypatch) -> None:
    """652 R6: a fix whose session fails records no told line, so the loop names `fix` again."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root = _change(tmp_path)
    _gate_config(root, "true")
    _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    _checks_md(root, ("Joined", JOINED))
    _run(capsys, factory.cmd_snapshot, root, "008", 1)
    monkeypatch.setenv("FAKE_CLAUDE_EXIT", "1")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
    assert code == 1, out
    assert not (root / ".sdlc" / "work" / NAME / factory.CHECKS_TOLD).exists()
    assert _verdicts(root, capsys)["next"] == "fix"


def test_a_restarted_run_is_told_its_off_list_checks_again(tmp_path, capsys, monkeypatch) -> None:
    """652 R6: a restart starts a fresh builder session, so a check told before the restart's round
    is told again."""
    in_process.in_process(monkeypatch, factory, sdlc)
    root = _change(tmp_path, stage="test")
    folder = _escalated(root)
    _checks_md(root, ("Joined", JOINED))
    assert factory.record_told(root, folder, 3, [("Joined", JOINED)])
    code, out = _restart(root, capsys)
    assert code == 0, out
    _build_report(root, 4)
    _run(capsys, factory.cmd_snapshot, root, "008", 4)
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"]) == ("fix", 4), out
    assert factory.record_told(root, folder, 4, [("Joined", JOINED)])
    assert _verdicts(root, capsys)["next"] != "fix"


# ---------------------------------------------------------------- 660 R13: a patch round's words


def _patch_record(root: Path, k: int, direction: str, end: str | None) -> None:
    """Patch round `k`'s vouched ask record on the person's words `direction`, and its vouched
    `end` record (`done`, `stop` or `aside`), or none while it runs."""
    folder = root / ".sdlc" / "work" / NAME
    ask = f"DIRECTION: {direction}\nBASE-TREE: {'a' * 40}\n"
    records = [("ask", ask)] + ([(end, "WHY: it ended\n")] if end else [])
    for record, text in records:
        path = factory.patch_path(folder, k, record)
        factory._vouch(root, folder, path, text)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")


def test_only_a_done_patch_round_s_words_mark_a_nit_fixed(tmp_path, capsys) -> None:
    """660 R13: only a done round's direction marks a nit `fixed`; a running, stopped or set-aside
    round naming it changes nothing, nor does an `F<n>` naming no section, a section a factory
    reviewer didn't write, or a finding that isn't a nit; a nit weighed `high` value or `L` cost
    keeps its `note`."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1, code="CHANGES")
    _verified(root, 1, kept=["code: code fix 1"])
    _nits(root, 1, "code", "src/a.py:1: named by the done round {style S med}",
          "src/b.py:2: named by the others alone {style S med}",
          "src/c.py:3: users hit it {robustness S high}",
          "src/d.py:4: rethink the module {design L med}")  # fmt: skip
    assert _run(capsys, factory.cmd_carry, root, "008")[0] == 0
    text = (folder / "findings.md").read_text(encoding="utf-8")
    ids = {said.split(":")[0]: int(n) for n, said in re.findall(r"^## F(\d+)\..*\n\n(.+)$", text,
                                                                re.M)}  # fmt: skip
    assert {"code fix 1", "src/a.py", "src/c.py", "src/d.py"} <= set(ids), text
    ship = "\n## F40. [nit] [correctness] ship's own\n\nsrc/b.py:2: named by the others alone\n\n"
    (folder / "findings.md").write_text(text + ship + "By: ship-code\n", encoding="utf-8")
    named = [ids[k] for k in ("src/a.py", "code fix 1", "src/c.py", "src/d.py")]
    words = ["fix " + " ".join(f"F{n}" for n in named) + ", F40 and F99",
             f"fix F{ids['src/b.py']}"]  # fmt: skip
    (folder / "decisions.md").write_text(
        "# Decisions\n\n" + "".join(f"- [x] R{i} (person, patch): {w}\n" for i, w in
                                    enumerate(words + words[1:] * 2, 1)), encoding="utf-8",
    )  # fmt: skip
    for k, end in ((1, "done"), (2, "stop"), (3, "aside"), (4, None)):
        _patch_record(root, k, f"R{k}", end)
    patched = factory.patch_fixed_nits(root, folder)
    assert set(patched.values()) == {1} and len(patched) == 4, patched
    found = {i["text"].split(":")[0]: i for i in
             factory.agent_findings(_carried_rounds(root), patched)}  # fmt: skip
    assert found["src/a.py"]["disposition"] == "fixed", found["src/a.py"]
    assert found["src/a.py"]["reason"] == factory.PATCH_FIXED_REASON.format(round=1)
    assert found["src/b.py"]["file"] is not None, "named only by rounds that didn't end done"
    assert found["code fix 1"]["rank"] == "important", "a kept change, never a nit"
    assert found["src/c.py"]["note"] and found["src/c.py"]["reason"] == factory.HIGH_REASON
    assert found["src/d.py"]["note"] and found["src/d.py"]["reason"] == factory.IDEA_REASON


# ---------------------------------------------------------------- a finished round's findings (747)

SENSITIVE = '[review]\nsensitive = ["src/secret/"]\n'
HIGH_NIT = "src/c.py:3: users hit it {robustness S high}"


def _finished_round_1(tmp_path: Path, capsys, stage: str = "build") -> Path:
    """A light run on a test alone: round 1 reviewed by its panel, `code` asking for a change the
    arbiter kept and raising a nit weighed `high`, then read by `verdicts --record`, as the loop
    reads every step. Its folder."""
    root = _change(tmp_path, 2, stage, config=SENSITIVE)
    _touch(root, "tests/test_a.py")
    _build_report(root, 1)
    out = _verdicts(root, capsys)
    assert (out["depth"], out["missing"]) == ("light", ["code", "behaviour"]), out
    _review(root, 1, "code", "VERDICT: CHANGES", "tests/test_a.py:1: name the case")
    _review(root, 1, "behaviour", "VERDICT: PASS")
    _nits(root, 1, "code", HIGH_NIT)
    _verified(root, 1, kept=["code: tests/test_a.py:1: name the case"])
    code, out = _record(root, capsys, _head(root))
    assert code == 0 and out["next"] == "rework", out
    return root / ".sdlc" / "work" / NAME


def _joins(root: Path, capsys, case: str) -> None:
    """Round 2, reviewed whole by the reviewers `verdicts` asks for once `case` has added one."""
    folder = root / ".sdlc" / "work" / NAME
    if case == "restart":
        (folder / "decision.md").write_text(RECONSIDERED, encoding="utf-8")
        assert _restart(root, capsys)[0] == 0
    _touch(root, "src/a.py" if case == "docs joins" else "src/secret/key.py")
    _build_report(root, 2)
    out = _verdicts(root, capsys)
    joined = {"docs joins": "docs", "full depth": "security", "restart": "security"}[case]
    assert joined in out["missing"], out["missing"]
    for role in out["missing"]:
        _review(root, 2, role, "VERDICT: PASS")


@pytest.mark.parametrize("case", ["docs joins", "full depth", "restart"])
def test_a_round_that_finished_keeps_its_findings_when_a_reviewer_joins(
    tmp_path, capsys, case
) -> None:
    """747 R12, R14: round 1, complete when `verdicts --record` read it, is marked finished, so a
    reviewer that joins later (the docs reviewer by a rework's diff, security once the diff
    reaches a sensitive path, or after a restart) leaves it incomplete and still finished: `carry`
    puts its findings in findings.md and its high-value nit in notes.md."""
    folder = _finished_round_1(tmp_path, capsys, "test" if case == "restart" else "build")
    root = folder.parents[2]
    mark = folder / "build" / "round-1.finished"
    assert mark.is_file(), "verdicts --record marks the round it read complete"
    assert mark.read_text(encoding="utf-8") == "FINISHED: code, behaviour\n"
    assert factory.vouched(root, folder, mark)
    _joins(root, capsys, case)
    rounds = _carried_rounds(root)
    assert [(r["round"], r["complete"], r["finished"]) for r in rounds] == [
        (1, False, True),
        (2, True, True),
    ], rounds
    code, out = _run(capsys, factory.cmd_carry, root, "008")
    assert code == 0, out
    findings = (folder / "findings.md").read_text(encoding="utf-8")
    assert "tests/test_a.py:1: name the case" in findings, findings
    assert "Class: code review, round 1" in findings, findings
    notes = (folder / "notes.md").read_text(encoding="utf-8")
    assert "- [ ] code: src/c.py:3: users hit it\n" in notes, notes


@pytest.mark.parametrize("spoil", ["by hand", "hollow"])
def test_an_unvouched_or_hollow_mark_finishes_nothing(tmp_path, capsys, spoil) -> None:
    """747 R15: a `round-1.finished` written by hand, or one naming a reviewer whose reply is gone,
    finishes nothing: round 1's findings are left out, as before there was a mark."""
    folder = _finished_round_1(tmp_path, capsys)
    root = folder.parents[2]
    mark = folder / "build" / "round-1.finished"
    if spoil == "by hand":
        mark.write_text("FINISHED: code\n", encoding="utf-8")
    else:
        (folder / "reviews" / "round-1" / "behaviour.md").unlink()
    _joins(root, capsys, "full depth")
    rounds = _carried_rounds(root)
    assert [(r["round"], r["finished"]) for r in rounds] == [(1, False), (2, True)], rounds
    _run(capsys, factory.cmd_carry, root, "008")
    findings = (folder / "findings.md").read_text(encoding="utf-8")
    assert "tests/test_a.py:1: name the case" not in findings, findings
    notes = folder / "notes.md"
    assert "users hit it" not in (notes.read_text(encoding="utf-8") if notes.is_file() else "")


def test_a_finished_mark_never_narrows_a_review(tmp_path, capsys, monkeypatch) -> None:
    """747 R13: `complete` keeps its meaning for an answer's round: one written only for the
    person's answer, after a round finished but no longer complete, whose delta touches a
    sensitive path, still reads round 1 as unsettled and asks for the run's whole list, the
    security reviewer included."""
    root = _change(tmp_path, config=SENSITIVE)
    folder = root / ".sdlc" / "work" / NAME
    _touch(root, "src/a.py")
    _build_report(root, 1)
    _run(capsys, factory.cmd_snapshot, root, "008", 1)
    for role in _verdicts(root, capsys)["missing"]:
        _review(root, 1, role, "VERDICT: PASS")
    assert _record(root, capsys, _head(root))[0] == 0
    assert (folder / "build" / "round-1.finished").is_file()
    (folder / "decisions.md").write_text(ANSWER_LEDGER, encoding="utf-8")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")

    def session(argv, cwd):
        _touch(root, "src/secret/key.py")
        reply = "Answered it.\n" + EVIDENCE
        return 0, [reply], None, None, said_calls(reply)

    monkeypatch.setattr(factory, "_claude", session)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, "D1")
    assert code == 0 and out["answered"], out
    _run(capsys, factory.cmd_snapshot, root, "008", 2)
    out = _verdicts(root, capsys)
    [r1] = [r for r in out["rounds"] if r["round"] == 1]
    assert (r1["complete"], r1["finished"]) == (False, True), r1
    assert out["answered"]["why"] == "round 1 isn't a settled round of this run", out["answered"]
    assert out["missing"] == out["reviewers"] and "security" in out["missing"], out
