"""769: the trial of Claude Code's `/code-review` beside the factory's code reviewer, both on Opus,
in a change's first full review round, measured from the run's records (`trial.py`). Every
session here is a fake `claude`, so none is a paid run; `/code-review`'s replies are the five the
backtest kept, in `tests/fixtures/code-review/`.
"""

from __future__ import annotations

import json
import threading
from pathlib import Path

import pytest
from factory_helpers import (
    FULL,
    LISTED,
    NAME,
    _build_report,
    _change,
    _git,
    _head,
    _on_base,
    _review,
    _run,
    _touch,
    _verdicts,
    factory,
    git_calls,
    unpathed,
)

trial = factory.trial
FIXTURES = Path(__file__).resolve().parent / "fixtures" / "code-review"


def _fixture(name: str) -> str:
    return (FIXTURES / f"{name}.md").read_text(encoding="utf-8")


# ---------------------------------------------------------------- R8: the reply's shape


@pytest.mark.parametrize(
    "name, count, security",
    [
        ("two-findings", 2, 0),
        ("nothing-found", 0, 0),
        ("second-look-added", 5, 0),
        ("with-security-count", 10, 1),
    ],
)
def test_each_recorded_code_review_reply_reads_and_an_unreadable_one_fails(
    name: str, count: int, security: int
) -> None:
    """R8: each recorded reply reads to its count of `path:line: text` findings, the item's lines
    joined, its `Fix:` and `Failure scenario:` included, its tag stripped and a security tag kept
    apart; the count line may follow a sentence, and ten items or more are indented four spaces."""
    found, why = trial.read_code_review(_fixture(name))
    assert why is None, why
    assert len(found) == count
    assert sum(f["security"] for f in found) == security
    for f in found:
        assert trial.FINDING_LEAD_RE.match(f["text"]), f["text"]
        assert not f["text"].split(": ", 1)[1].startswith(("Security", "Ungraded")), f["text"]
        assert "\n" not in f["text"] and "  " not in f["text"]
    if count:
        assert "Fix: " in found[0]["text"] and "Failure scenario: " in found[0]["text"]


def test_a_reply_that_does_not_read_fails_and_never_reads_as_nothing_found() -> None:
    """R8: an unfinished second look, an ungraded count, a count that isn't the items read, an
    item with no `path:line`, a reply with no count line and any other shape each fail."""
    two = _fixture("two-findings")
    first, second = two.split("\n\n2. ", 1)
    bad = {
        "unfinished": _fixture("second-look-unfinished"),
        "ungraded": two.replace("2 findings:", "2 findings (2 ungraded):"),
        "miscounted": two.replace("2 findings:", "3 findings:"),
        "no lead": two.replace("`plugins/factory/scripts/landing.py:2897`", "landing.py"),
        "no count": two.split("\n", 1)[1],
        "prose": "I looked and it seems fine overall.",
        "nothing, and more": "No important findings.\n\nBut one thing: a.py:1 is odd.",
        "a stray paragraph": f"{first}\n\nA summary nobody indented.\n\n2. {second}",
        "empty": "",
    }
    for case, text in bad.items():
        found, why = trial.read_code_review(text)
        assert found is None and why, case
    assert trial.read_code_review("No important findings.\n") == ([], None)
    sec = trial.read_code_review(_fixture("with-security-count"))[0][2]
    assert sec["security"] and sec["text"].startswith("plugins/factory/scripts/factory.py:3465: ")


# ---------------------------------------------------------------- the change a test runs

ON = "[trial]\ncode-review = true\n"
PASS = "VERDICT: PASS\n\n## Notes\n\nFine.\n"


@pytest.fixture
def passing(claude, monkeypatch):
    """The fake `claude`, each session replying a plain PASS."""
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", PASS)
    return claude


def _ready(tmp_path: Path, base: str | None = ON, config: str | None = None) -> Path:
    """Change 008 with round 1 built and its review next, the base branch's `factory.toml`
    `base` (none when None)."""
    root = _change(tmp_path, stage="build", config=config)
    if base is not None:
        _on_base(root, base)
    _touch(root, "src/a.py")
    _build_report(root, 1)
    return root


def _folder(root: Path) -> Path:
    return root / ".sdlc" / "work" / NAME


def _record_text(root: Path) -> str | None:
    path = _folder(root) / factory.run_records.TRIAL_RECORD
    return path.read_text(encoding="utf-8") if path.is_file() else None


def _take(root: Path, capsys) -> dict:
    """`verdicts --record` at round 1's review, which takes the change in or leaves it out."""
    code, out = _run(capsys, factory.cmd_verdicts, root, "008", _head(root), True)
    assert code == 0 and out["next"] == "review" and out["round"] == 1, out
    return factory.trial.vouched_record(root, _folder(root))


# ---------------------------------------------------------------- R1: the key


def test_the_trial_is_read_from_the_base_branch_alone(tmp_path, capsys) -> None:
    """R1: a change's own `[trial]` takes no round in, and `config` warns that it applies once it
    lands; the base branch's takes it in; a value that isn't a boolean warns and leaves it off."""
    root = _ready(tmp_path, base=None)
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text(ON, encoding="utf-8")
    code, out = _run(capsys, factory.cmd_config, root)
    assert any("trial is read from the base branch" in w for w in out["warnings"]), out
    assert "unknown key trial" not in out["warnings"] and "trial" not in out
    assert _take(root, capsys) is None and _record_text(root) is None

    other = _ready(tmp_path / "on")
    assert _take(other, capsys)["taken"] == factory.trial.IDENTITY
    code, out = _run(capsys, factory.cmd_config, other)
    assert out["trial"] == {"code-review": True, "identity": factory.trial.IDENTITY}
    assert not [w for w in out["warnings"] if "trial" in w], out["warnings"]

    bad = _ready(tmp_path / "bad", base='[trial]\ncode-review = "yes"\n')
    code, out = _run(capsys, factory.cmd_config, bad)
    assert any("trial.code-review must be true or false" in w for w in out["warnings"])
    assert _take(bad, capsys) is None and _record_text(bad) is None


# ---------------------------------------------------------------- R3: take-in


def test_a_change_is_taken_in_once_and_left_out_for_each_reason(
    tmp_path, capsys, monkeypatch
) -> None:
    """R3: `verdicts --record` at round 1's review writes the vouched record once, and a plain
    `verdicts` writes nothing; left `light`, `autopilot` or `ended`; two writers racing write one
    record; a round above 1 is never taken."""
    root = _ready(tmp_path)
    assert _verdicts(root, capsys)["next"] == "review" and _record_text(root) is None
    found = _take(root, capsys)
    assert found["taken"] == factory.trial.IDENTITY and not found["settled"]
    first = _record_text(root)
    assert _take(root, capsys)["taken"] and _record_text(root) == first, "written once"

    light = _ready(tmp_path / "light", base=ON, config=LISTED)
    assert _take(light, capsys)["left"] == "light"

    pilot = _ready(tmp_path / "pilot")
    monkeypatch.setattr(factory, "autopilot_running", lambda root: True)
    assert _take(pilot, capsys)["left"] == "autopilot"
    monkeypatch.undo()

    full = _ready(tmp_path / "full")
    ended = {"counted": 30, "unsettled": 0, "spend": 0.0, "ended": factory.trial.LEFT_COUNTED}
    monkeypatch.setattr(factory.trial, "standing", lambda root, found=None: ended)
    assert _take(full, capsys)["left"] == "ended: 30 counted"
    spent = _ready(tmp_path / "spent")
    ended = {**ended, "ended": factory.trial.LEFT_SPENT}
    assert _take(spent, capsys)["left"] == "ended: $150 spent"
    monkeypatch.undo()

    # Two writers at once, `verdicts --record` and an `agent --task review` call: one record.
    racing = _ready(tmp_path / "race")
    state = {"next": "review", "round": 1, "depth": "full", "reviewers": FULL}
    folder = _folder(racing)
    results: list = []
    threads = [
        threading.Thread(target=lambda: results.append(
            factory.trial.take_in(racing, folder, state)))
        for _ in range(4)
    ]  # fmt: skip
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert [r["taken"] for r in results] == [factory.trial.IDENTITY] * 4
    assert _record_text(racing) == f"TAKEN: {factory.trial.IDENTITY}\n"

    # A round above 1, a restart's or an upgrade's first included, is never taken.
    later = _ready(tmp_path / "later")
    assert factory.trial.take_in(later, _folder(later), {**state, "round": 2}) is None
    assert _record_text(later) is None


# ---------------------------------------------------------------- R2: off, nothing changes


def _flag(argv: list[str], name: str) -> str | None:
    return argv[argv.index(name) + 1] if name in argv else None


def _shape(argv: list[str]) -> list[str]:
    """A session's argv with its prompt and session id taken out: what a run starts with."""
    out = list(argv)
    out[out.index("-p") + 1] = "<prompt>"
    for flag in ("--session-id", "--resume"):
        if flag in out:
            out[out.index(flag) + 1] = "<session>"
    return out


def _off_run(tmp_path: Path, capsys, claude, base: str | None) -> dict:
    """What `config`, `start`, `verdicts` and `agent` print, and what `agent` starts and writes,
    for change 008 under the base branch's `factory.toml` `base`."""
    seen: dict = {}
    fresh = _change(tmp_path / "start", stage="design")
    if base is not None:
        _on_base(fresh, base)
    seen["config"] = _run(capsys, factory.cmd_config, fresh)[1]
    seen["start"] = _run(capsys, factory.cmd_start, fresh, "008", "build")[1]
    seen["fields"] = factory._run_fields(fresh, 2, _folder(fresh))
    seen["digest"] = factory.run_digest(seen["fields"], "true", [], None)
    root = _ready(tmp_path / "loop", base=base)
    seen["verdicts"] = _run(capsys, factory.cmd_verdicts, root, "008", _head(root), True)[1]
    for role in ("code", "security"):
        seen[f"agent-{role}"] = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
    seen["argv"] = [_shape(c["argv"]) for c in claude()]
    seen["trial files"] = sorted(p.name for p in (_folder(root) / "runs").glob("trial*"))
    return seen


def test_with_the_trial_off_nothing_the_factory_prints_or_writes_changes(
    tmp_path, capsys, passing
) -> None:
    """R2: with `[trial]` false, `config`, `start`, `verdicts` and `agent` print no `trial` key, no
    trial file is written, and `max_runs`, `models_at`, `efforts_at`, each session's argv and
    `run_digest()` are as with no `[trial]` table."""
    off = _off_run(tmp_path / "off", capsys, passing, "[trial]\ncode-review = false\n")
    plain = _off_run(tmp_path / "plain", capsys, passing, None)
    plain["argv"] = plain["argv"][len(off["argv"]) :]
    for key in ("config", "start", "verdicts"):
        assert "trial" not in off[key] and "trial" not in plain[key], key
    for role in ("code", "security"):
        assert off[f"agent-{role}"][0] == 0 and "trial" not in off[f"agent-{role}"][1]
    for key in ("max_runs", "models_at", "efforts_at"):
        assert off["start"][key] == plain["start"][key], key
    assert "trial" not in off["fields"] and "trial" not in plain["fields"]
    assert off["fields"] == plain["fields"] and off["digest"] == plain["digest"]
    assert off["start"]["question"] == plain["start"]["question"]
    assert off["argv"] == plain["argv"] and off["trial files"] == plain["trial files"] == []


# ---------------------------------------------------------------- R4: the round's models


def test_a_trial_round_moves_only_ours_and_the_arbiter_to_opus(tmp_path, capsys, passing) -> None:
    """R4: in a taken round 1 our code reviewer and the arbiter start on opus at medium, whatever
    `[models]` and `[effort]` say; another reviewer, round 2, a landing round and a patch round
    keep theirs. `start` names the trial, its bound two higher and its digest a `trial` field,
    and once the trial has ended, `start` is as before."""
    models = (
        '[models]\ncode = "haiku"\narbiter = "haiku"\n\n[effort]\ncode = "low"\narbiter = "low"\n'
    )
    root = _ready(tmp_path, base=ON + models)
    folder = _folder(root)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 0, out
    assert (out["model"], out["effort"]) == ("opus", "medium")
    assert factory.trial.taken(root, folder, 1)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "security", None)
    assert code == 0, out
    assert out["model"] == factory.model_for("security", factory.load_config(root)[0], 2, "full")
    cfg = factory.load_config(root)[0]

    def started(role: str, rnd: int | None) -> tuple:
        return factory.started_as(root, folder, "s", False, role, cfg, 2, "full", rnd)

    assert started("arbiter", 1) == ("opus", "medium", "config")
    assert started("code", 1)[:2] == ("opus", "medium")
    for rnd in (2, None):
        assert started("code", rnd)[:2] == ("haiku", "low"), rnd
        assert started("arbiter", rnd)[:2] == ("haiku", "low"), rnd
    assert started("security", 1) == factory.started_as(
        root, folder, "s", False, "security", cfg, 2, "full", 2
    )

    fresh = _change(tmp_path / "start", stage="design")
    _on_base(fresh, ON)
    on = _run(capsys, factory.cmd_start, fresh, "008", "build")[1]
    plain_cfg = factory.load_config(fresh)[0]
    assert on["trial"] == {"identity": factory.trial.IDENTITY, "runs": 2}
    assert on["max_runs"] == factory.max_runs(plain_cfg) + 2
    for asked in (on["question"], on["details"]):
        assert "/code-review" in asked and "Opus" in asked, asked
    fields = factory._run_fields(fresh, 2, _folder(fresh))
    assert fields["trial"] == on["trial"] and fields["max_runs"] == on["max_runs"]
    without = {k: v for k, v in fields.items() if k != "trial"}
    assert factory.run_digest(fields, "true", []) != factory.run_digest(without, "true", [])

    ended = {"counted": 30, "unsettled": 0, "spend": 0.0, "ended": factory.trial.LEFT_COUNTED}
    factory.trial.standing, real = (lambda root, found=None: ended), factory.trial.standing
    try:
        done = _run(capsys, factory.cmd_start, fresh, "008", "build")[1]
    finally:
        factory.trial.standing = real
    assert "trial" not in done and "/code-review" not in done["question"] + done["details"]
    assert done["max_runs"] == factory.max_runs(plain_cfg)


# ---------------------------------------------------------------- the round, to /code-review

OURS = ["src/a.py:1: the save writes twice", "src/a.py:9: the draft is lost"]
TWO = _fixture("two-findings")


def _stand_in(monkeypatch, replies: list, seen: list, act=None) -> None:
    """`_claude()` stood in for: each call noted in `seen` (`argv`, `cwd`, `where`, and what `act`
    found), `act(argv, cwd, where)` run first, then the next of `replies`, a reply's text or the
    whole tuple `_claude()` returns."""

    def session(argv, cwd, where=None):
        seen.append({"argv": list(argv), "cwd": cwd, "where": where,
                     "found": act(argv, cwd, where) if act else None})  # fmt: skip
        reply = replies.pop(0)
        if isinstance(reply, tuple):
            return reply
        return 0, [reply], None, {"cost_usd": 0.25, "duration_ms": 1000}, []

    monkeypatch.setattr(factory, "_claude", session)


def _reviewed(tmp_path: Path, capsys, ours: list[str] = OURS, others: bool = True) -> Path:
    """Change 008 taken in, round 1's reviewers but `/code-review` all filed: our code reviewer's
    `ours`, every other a PASS (none when not `others`)."""
    root = _ready(tmp_path)
    assert _take(root, capsys)["taken"]
    _others(root, capsys)
    _review(root, 1, "code", "VERDICT: CHANGES" if ours else "VERDICT: PASS", *ours)
    return root


def _others(root: Path, capsys) -> None:
    """A PASS from every reviewer round 1 expects but our code reviewer and `/code-review`."""
    for role in _verdicts(root, capsys)["missing"]:
        if role not in ("code", "code-review"):
            _review(root, 1, role, "VERDICT: PASS")


def _code_review(root: Path, capsys) -> tuple[int, dict]:
    return _run(capsys, factory.cmd_agent, root, "008", "review", "code-review", None)


def test_neither_trial_reviewer_is_given_the_other(tmp_path, capsys, monkeypatch) -> None:
    """R5: `code-review` isn't in `missing` before `code.md` is filed; the round isn't complete
    while the record is unsettled; the scratch holds no `reviews/`; and our reviewer's prompt
    names no `code-review`."""
    root = _ready(tmp_path)
    assert _take(root, capsys)["taken"]
    _others(root, capsys)
    out = _verdicts(root, capsys)
    assert out["next"] == "review" and out["missing"] == ["code"], out["missing"]
    seen: list = []
    _stand_in(monkeypatch, ["VERDICT: CHANGES\n- CHANGE: " + OURS[0] + "\n"], seen)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 0, out
    prompt = seen[0]["argv"][seen[0]["argv"].index("-p") + 1]
    assert "code-review" not in unpathed(prompt)
    out = _verdicts(root, capsys)
    assert out["next"] == "review" and out["missing"] == ["code-review"]
    assert out["rounds"][0]["complete"] is False

    def look(argv, cwd, where):
        return sorted(p.relative_to(where).as_posix() for p in where.rglob("*")
                      if ".git" not in p.relative_to(where).parts)  # fmt: skip

    _stand_in(monkeypatch, ["No important findings."], seen, look)
    code, out = _code_review(root, capsys)
    assert code == 0 and out["trial"] == "filed", out
    listed = seen[-1]["found"]
    assert "src/a.py" in listed and f".sdlc/work/{NAME}/build/round-1.md" in listed
    assert not [p for p in listed if "/reviews" in p or "/runs/trial" in p], listed
    after = _verdicts(root, capsys)
    assert after["rounds"][0]["complete"] and after["next"] == "arbitrate"


def test_code_review_runs_in_a_scratch_that_leaves_nothing_behind(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """R6: one session through `_claude()`, `claude -p "/code-review medium"` on opus at medium,
    the base branch's mode, no prompts, project settings, no MCP, the edit tools, `git commit`,
    `git push` and `gh` denied, the stream flags; its directory a scratch clone with no `origin`,
    detached at the change's `HEAD`, the base a local branch at its tip, the uncommitted work laid
    on; removed after, the worktree list and the index as they were; refused for another task, or
    a round not taken or settled."""
    root = _reviewed(tmp_path, capsys)
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "No important findings.")
    trees = _git(root, "worktree", "list", "--porcelain")
    index = _git(root, "ls-files", "--stage")
    code, out = _code_review(root, capsys)
    assert code == 0 and out["trial"] == "filed", out
    [call] = claude()
    argv = call["argv"]
    assert argv[:2] == ["-p", "/code-review medium"]
    assert (_flag(argv, "--model"), _flag(argv, "--effort")) == ("opus", "medium")
    assert _flag(argv, "--permission-mode") == factory.load_config(root)[0]["mode"]
    assert _flag(argv, "--permission-prompts") == "none"
    assert _flag(argv, "--setting-sources") == "project" and "--strict-mcp-config" in argv
    at = argv.index("--disallowedTools")
    assert argv[at + 1 : at + 7] == ["Edit", "Write", "NotebookEdit", "Bash(git commit:*)",
                                     "Bash(git push:*)", "Bash(gh:*)"]  # fmt: skip
    assert _flag(argv, "--output-format") == "stream-json" and "--verbose" in argv
    assert "--session-id" in argv and "--agent" not in argv
    scratch = Path(call["cwd"])
    assert scratch != root and not scratch.exists(), "the scratch is removed"
    assert _git(root, "worktree", "list", "--porcelain") == trees
    assert _git(root, "ls-files", "--stage") == index

    other = _reviewed(tmp_path / "inside", capsys)
    head, base_tip = _git(other, "rev-parse", "HEAD"), _git(other, "rev-parse", "main")

    def inside(argv, cwd, where):
        return {
            "head": _git(where, "rev-parse", "HEAD"),
            "detached": _git(where, "rev-parse", "--abbrev-ref", "HEAD"),
            "base": _git(where, "rev-parse", "main"),
            "remotes": _git(where, "remote"),
            "status": _git(where, "status", "--porcelain", "--untracked-files=all"),
        }

    seen: list = []
    _stand_in(monkeypatch, ["No important findings."], seen, inside)
    assert _code_review(other, capsys)[0] == 0
    found = seen[0]["found"]
    assert found["head"] == head and found["detached"] == "HEAD" and found["base"] == base_tip
    assert found["remotes"] == "" and "src/a.py" in found["status"]
    assert (
        seen[0]["cwd"] == other
        and str(seen[0]["where"]).startswith(str(Path(factory.tempfile.gettempdir()).resolve()))
        or Path(factory.tempfile.gettempdir()) in Path(seen[0]["where"]).parents
    )

    # Refused: another task; a settled record; a change the trial didn't take.
    code, out = _run(capsys, factory.cmd_agent, other, "008", "arbitrate", "code-review", None)
    assert code == 1 and "code-review runs only" in out["refusals"][0]
    code, out = _code_review(other, capsys)
    assert code == 1 and "code-review runs only" in out["refusals"][0], "settled"
    plain = _ready(tmp_path / "plain", base=None)
    _others(plain, capsys)
    _review(plain, 1, "code", "VERDICT: PASS")
    code, out = _code_review(plain, capsys)
    assert code == 1 and "code-review runs only" in out["refusals"][0]


def test_a_code_review_that_writes_fails_and_one_that_reaches_the_change_stops(
    tmp_path, capsys, monkeypatch
) -> None:
    """R7: a write in the scratch fails that attempt, never a stop, and the retry files; a write
    in the change's own worktree is 747's stop, its moved record written."""
    root = _reviewed(tmp_path, capsys)
    seen: list = []

    def write(argv, cwd, where):
        if len(seen) == 0:
            (where / "src" / "a.py").write_text("changed\n", encoding="utf-8")

    _stand_in(monkeypatch, ["No important findings.", "No important findings."], seen, write)
    code, out = _code_review(root, capsys)
    assert code == 0 and out["trial"] == "filed", out
    assert len(seen) == 2 and seen[0]["where"] != seen[1]["where"], "a fresh scratch each try"
    assert (root / "src" / "a.py").read_text() == "x\n"

    other = _reviewed(tmp_path / "reach", capsys)

    def reach(argv, cwd, where):
        (cwd / "src" / "b.py").write_text("reached\n", encoding="utf-8")

    _stand_in(monkeypatch, ["No important findings."], [], reach)
    code, out = _code_review(other, capsys)
    assert code == 1 and "moved in the worktree while the code-review ran" in out["problem"]
    assert list((_folder(other) / "runs").glob("moved.*.md"))
    assert _verdicts(other, capsys)["next"] == "stop"


def test_a_failed_code_review_is_retried_once_then_left_and_never_stops_the_change(
    tmp_path, capsys, monkeypatch
) -> None:
    """R9: a non-zero exit, a timeout, an unreadable reply or a changed scratch fails an attempt;
    after a second, `FAILED:` lines and `UNCOUNTED`, `agent` exits 0 naming why, and the round
    goes to its arbiter, still on opus, with no mend, reask or stop; a person's stop is
    `UNCOUNTED: stopped by the person` after one attempt, with no stopped-by-person record."""
    failing = {
        "exit": (1, [], "the agent session failed: boom", None, None),
        "timeout": (124, [], "the agent ran past 60 minutes", None, None),
        "unread": "Second look didn't finish. Showing first-pass findings.\n",
    }
    for case, reply in failing.items():
        root = _reviewed(tmp_path / case, capsys)
        _stand_in(monkeypatch, [reply, reply], [])
        code, out = _code_review(root, capsys)
        assert code == 0 and out["trial"].startswith("uncounted: "), (case, out)
        record = factory.trial.vouched_record(root, _folder(root))
        assert len(record["failed"]) == 2 and record["uncounted"] == "" and record["settled"]
        state = _verdicts(root, capsys)
        assert state["next"] == "arbitrate" and not state["problems"], (case, state)
        assert state["rounds"][0]["reviews"]["code"]["changes"] == OURS
        cfg = factory.load_config(root)[0]
        assert factory.started_as(root, _folder(root), "s", False, "arbiter", cfg, 2, "full",
                                  1)[0] == "opus"  # fmt: skip

    scratched = _reviewed(tmp_path / "scratched", capsys)

    def write(argv, cwd, where):
        (where / "new.txt").write_text("x\n", encoding="utf-8")

    _stand_in(monkeypatch, ["No important findings."] * 2, [], write)
    code, out = _code_review(scratched, capsys)
    record = factory.trial.vouched_record(scratched, _folder(scratched))
    assert code == 0 and record["failed"] == ["it changed the scratch it ran in"] * 2

    stopped = _reviewed(tmp_path / "stopped", capsys)
    seen: list = []
    stop = (factory.STOPPED_EXIT, [], factory.PERSON_STOPPED, None, None)
    _stand_in(monkeypatch, [stop, "No important findings."], seen)
    code, out = _code_review(stopped, capsys)
    assert code == 0 and out["trial"] == "uncounted: stopped by the person" and len(seen) == 1
    record = factory.trial.vouched_record(stopped, _folder(stopped))
    assert record["uncounted"] == "stopped by the person" and not record["failed"]
    assert not (_folder(stopped) / factory.run_records.PERSON_STOP).exists()
    assert _verdicts(stopped, capsys)["next"] == "arbitrate"
    rows = [
        json.loads(x) for x in (_folder(stopped) / "runs" / "costs.jsonl").read_text().splitlines()
    ]
    assert [r["role"] for r in rows] == ["code-review"] and rows[0]["stopped"]


def test_a_read_code_review_is_filed_with_its_version_head_and_diff(
    tmp_path, capsys, monkeypatch
) -> None:
    """R10: the reply filed through the reply passes, the scratch's path marked as the worktree's;
    the record's `FILED`, `VERSION:`, `HEAD:` and `FINDING:` lines, the security flag kept;
    `runs/trial.diff` rebuilds round 1's code from that `HEAD`; and every cost row of the round's
    code reviewer, `/code-review` and arbiter carries the identity."""
    root = _ready(tmp_path)
    folder = _folder(root)
    assert _take(root, capsys)["taken"]
    _others(root, capsys)
    seen: list = []
    _stand_in(monkeypatch, ["VERDICT: CHANGES\n- CHANGE: " + OURS[0] + "\n"], seen)
    assert _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)[0] == 0
    monkeypatch.setattr(factory, "_claude_version", lambda: (2, 1, 400))
    secure = _fixture("with-security-count")

    def with_path(argv, cwd, where=None):
        seen.append({"found": str(where)})
        reply = secure + f"   Seen in {where}/src.\n"
        return 0, [reply], None, {"cost_usd": 0.5, "duration_ms": 2000}, []

    monkeypatch.setattr(factory, "_claude", with_path)
    code, out = _code_review(root, capsys)
    assert code == 0 and out["trial"] == "filed" and out["findings"] == 10, out
    where = seen[-1]["found"]
    filed = (folder / factory.run_records.TRIAL_REPLY).read_text(encoding="utf-8")
    assert where not in filed and factory.run_records.CLONE_MARK in filed
    record = factory.trial.vouched_record(root, folder)
    assert record["filed"] and record["version"] == "2.1.400"
    assert record["head"] == _git(root, "rev-parse", "HEAD")
    assert len(record["findings"]) == 10 and sum(f["security"] for f in record["findings"]) == 1
    text = (folder / factory.run_records.TRIAL_RECORD).read_text(encoding="utf-8")
    assert "FINDING: [security] plugins/factory/scripts/factory.py:3465: " in text

    # The diff rebuilds round 1's code from HEAD, and holds no change folder.
    diff = folder / factory.run_records.TRIAL_DIFF
    rebuilt = tmp_path / "rebuilt"
    _git(root, "worktree", "add", "-q", "--detach", str(rebuilt), record["head"])
    _git(rebuilt, "apply", str(diff))
    assert (rebuilt / "src" / "a.py").read_text() == "x\n"
    assert ".sdlc/work" not in diff.read_text(encoding="utf-8")

    _stand_in(monkeypatch, ["- KEPT: code: C1: important: real\n"], seen)
    state = _verdicts(root, capsys)
    assert state["next"] == "arbitrate", state
    assert _run(capsys, factory.cmd_agent, root, "008", "arbitrate", None, None)[0] == 0
    rows = [json.loads(x) for x in (folder / "runs" / "costs.jsonl").read_text().splitlines()]
    roles = {r["role"]: r.get("trial") for r in rows}
    assert roles == {"code": factory.trial.IDENTITY, "code-review": factory.trial.IDENTITY,
                     "arbiter": factory.trial.IDENTITY}  # fmt: skip
    assert [r for r in rows if r["role"] == "code-review"][0]["model"] == "opus"


def test_the_arbiter_is_not_told_who_raised_what(tmp_path, capsys, monkeypatch) -> None:
    """R11: the record's findings join `code`'s changes, a text identical to ours once, sorted by
    their `path:line` lead, then text; `code`'s verdict reads `CHANGES`; the arbiter's prompt
    lists them all as `code` and names neither `code-review` nor the trial; and its session
    denies `Read`, `Grep` and `Glob` on the three files that name the source."""
    shared = "plugins/factory/scripts/landing.py:3057: shared text"
    root = _reviewed(tmp_path, capsys, ours=["zz.py:1: ours last", shared])
    two = (
        TWO.replace("2 findings:", "3 findings:")
        + f"\n\n3. `{shared.split(': ', 1)[0]}`: shared text\n"
    )
    _stand_in(monkeypatch, [two], [])
    assert _code_review(root, capsys)[1]["trial"] == "filed"
    state = _verdicts(root, capsys)
    code = state["rounds"][0]["reviews"]["code"]
    assert code["verdict"] == "CHANGES" and len(code["changes"]) == 4
    assert code["changes"].count(shared) == 1
    leads = [c.split(": ", 1)[0] for c in code["changes"]]
    assert leads == sorted(leads, key=lambda x: (x.rsplit(":", 1)[0], int(x.rsplit(":", 1)[1])))
    assert code["changes"][-1] == "zz.py:1: ours last"

    seen: list = []
    _stand_in(monkeypatch, ["- KEPT: code: C1: important: x\n"], seen)
    code_, out = _run(capsys, factory.cmd_agent, root, "008", "arbitrate", None, None)
    assert code_ == 0, out
    argv = seen[0]["argv"]
    prompt = argv[argv.index("-p") + 1]
    assert "code-review" not in unpathed(prompt) and "trial" not in unpathed(prompt).lower()
    assert [line for line in prompt.splitlines() if line.startswith("- C")] == [
        f"- C{i}: code: {c}" for i, c in enumerate(code["changes"], 1)
    ]
    rel = f".sdlc/work/{NAME}"
    assert "--disallowedTools" in argv, "the arbiter's file tools are denied the trial's files"
    at = argv.index("--disallowedTools")
    denied = argv[at + 1 : at + 10]
    for path in (f"{rel}/reviews/round-1/code.md", f"{rel}/runs/trial.md",
                 f"{rel}/runs/trial-reply.md"):  # fmt: skip
        for tool in ("Read", "Grep", "Glob"):
            assert f"{tool}(./{path})" in denied, (tool, path)


# ---------------------------------------------------------------- R12, R13: marks


def _filed(tmp_path: Path, capsys, monkeypatch, security: bool = True) -> Path:
    """Change 008's round 1 with our two changes, `/code-review`'s two, and a security change,
    `/code-review` filed: C1–C4 are `code`'s, C5 security's."""
    root = _ready(tmp_path)
    assert _take(root, capsys)["taken"]
    for role in _verdicts(root, capsys)["missing"]:
        if role == "security" and security:
            _review(root, 1, role, "VERDICT: CHANGES", "src/a.py:3: a token logged")
        elif role != "code":
            _review(root, 1, role, "VERDICT: PASS")
    _review(root, 1, "code", "VERDICT: CHANGES", *OURS)
    _stand_in(monkeypatch, [TWO], [])
    assert _code_review(root, capsys)[1]["trial"] == "filed"
    return root


def _answer(root: Path, *lines: str) -> None:
    path = _folder(root) / "reviews" / "round-1" / "verified.md"
    path.write_text("".join(f"{x}\n" for x in lines), encoding="utf-8")


GOOD = (
    "- KEPT: code: C1: important: the put-back drops its git errors",
    "- DROPPED: code: C2: same C1: the same fault — joined",
    "- DROPPED: code: C3: minor: twice is harmless — it writes the same bytes",
    "- DROPPED: code: C4: spec: the draft is lost — R3 says a draft may go",
    "- KEPT: security: C5: a token logged",
)


def test_each_mark_reads_and_a_wrong_one_is_mended(tmp_path, capsys, monkeypatch) -> None:
    """R12: each mark reads, and a missing one, a `KEPT` marked other than important, a `DROPPED`
    marked important, a `same` naming itself, no code id, or one joined in turn is a problem the
    arbiter's mend takes, its words showing the mark's shape; other roles' answers, and a round
    that isn't a trial round, read as before, marked or not."""
    marks = factory.run_records.trial_marks("\n".join(GOOD))
    assert marks == {
        "C1": {"kept": True, "mark": "important", "same": None},
        "C2": {"kept": False, "mark": "same", "same": "C1"},
        "C3": {"kept": False, "mark": "minor", "same": None},
        "C4": {"kept": False, "mark": "spec", "same": None},
    }
    root = _filed(tmp_path, capsys, monkeypatch)
    _answer(root, *GOOD)
    state = _verdicts(root, capsys)
    assert not state["problems"] and state["next"] == "rework", state["problems"]
    kept = state["rounds"][0]["verified"]["kept"]
    assert [(k["role"], k.get("mark")) for k in kept] == [("code", "important"), ("security", None)]

    wrong = {
        "no mark": ("- KEPT: code: C1: the put-back drops its git errors", "C1 carries no mark"),
        "kept minor": ("- KEPT: code: C1: minor: x", "C1 is kept but marked minor"),
        "dropped important": ("- DROPPED: code: C1: important: x — y", "C1 is dropped but marked"),
        "self": ("- DROPPED: code: C1: same C1: x — y", "C1 joins C1"),
        "not code": ("- DROPPED: code: C1: same C5: x — y", "C1 joins C5"),
    }
    for case, (line, said) in wrong.items():
        _answer(root, line, *GOOD[1:])
        state = _verdicts(root, capsys)
        assert state["next"] == "stop" and state["mend"] == ["arbiter"], (case, state["problems"])
        assert any(said in p and "KEPT: code: C<n>: important" in p for p in state["problems"]), (
            case
        )
    _answer(root, GOOD[0], "- DROPPED: code: C2: same C3: x — y",
            "- DROPPED: code: C3: same C1: x — y", *GOOD[3:])  # fmt: skip
    state = _verdicts(root, capsys)
    assert any("C2 joins C3, which is joined in turn" in p for p in state["problems"])

    seen: list = []
    _stand_in(monkeypatch, ["\n".join(GOOD) + "\n"], seen)
    (_folder(root) / "runs" / "arbiter.sessions").write_text("s-a\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "arbiter", None)
    assert code == 0, out
    prompt = seen[0]["argv"][seen[0]["argv"].index("-p") + 1]
    assert "KEPT: code: C<n>: important" in prompt and "same C<k>" in prompt

    # A round no trial took reads as before, marked or not.
    plain = _ready(tmp_path / "plain", base=None)
    _others(plain, capsys)
    _review(plain, 1, "code", "VERDICT: CHANGES", *OURS)
    _answer(plain, f"- KEPT: code: C1: {OURS[0]}", "- DROPPED: code: C2: minor: x — y")
    state = _verdicts(plain, capsys)
    assert not state["problems"] and state["next"] == "rework"


def test_minor_and_spec_findings_reach_notes_and_never_rework(
    tmp_path, capsys, monkeypatch
) -> None:
    """R13: `important` goes to rework; `carry` writes each `minor` and `spec` drop to notes.md
    once, a `spec` one as true but against the spec, with the arbiter's why; `false` and `same`
    are only dropped; every drop stays readable as findings, as a dropped change is today."""
    root = _filed(tmp_path, capsys, monkeypatch)
    _answer(root, *GOOD)
    seen: list = []
    _stand_in(monkeypatch, ["Reworked.\n"], seen)
    folder = _folder(root)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
    prompt = seen[0]["argv"][seen[0]["argv"].index("-p") + 1]
    state = _verdicts(root, capsys)
    code_changes = state["rounds"][0]["reviews"]["code"]["changes"]
    assert f"- code: {code_changes[0]}" in prompt
    for dropped in code_changes[1:]:
        assert dropped not in prompt, dropped

    for _ in range(2):
        code, out = _run(capsys, factory.cmd_carry, root, "008")
        assert code == 0, out
    notes = (folder / "notes.md").read_text(encoding="utf-8")
    assert notes.count(f"- [ ] code: {code_changes[2]} (minor: it writes the same bytes)") == 1
    assert (
        notes.count(
            f"- [ ] code: {code_changes[3]} (true, but against the spec or a recorded answer: "
            "R3 says a draft may go)"
        )
        == 1
    )
    assert code_changes[1] not in notes, "a joined finding is only dropped"
    rounds = factory._rounds_at_depth(root, folder, factory.load_config(root)[0])[0]
    found = {f["text"]: f for f in factory.agent_findings(rounds)}
    # 815: each drop by its mark, C2's `same C1` taking what C1, still carried, was given.
    said = {t: (found[t]["disposition"], found[t]["reason"]) for t in code_changes[1:]}
    assert said == {
        code_changes[1]: ("recorded", "joined"),
        code_changes[2]: ("minor", "it writes the same bytes"),
        code_changes[3]: ("intentional", "R3 says a draft may go"),
    }


def _marked_round(n: int, changes: list[str], kept: list[dict], dropped: list[dict], **more):
    """A finished round whose `code` reviewer asked for `changes`, answered as given."""
    reviews = {"code": {"verdict": "CHANGES" if changes else "PASS", "changes": changes,
                        "preexisting": [], "nits": []}}  # fmt: skip
    return {"round": n, "kind": "round", "reviews": reviews, "complete": True,
            "verified": {"kept": kept, "dropped": dropped}, **more}  # fmt: skip


def test_a_dropped_finding_is_recorded_by_its_mark() -> None:
    """815: in a trial round a drop marked `minor` is `minor`, `spec` `intentional`, `false` or no
    mark `wrong`, and `same C<k>` whatever C<k> was given, `fixed` for a kept one; the reason is
    the arbiter's. A round with no trial record drops every change as `wrong`, as before."""
    asked = ["a.py:1: kept", "a.py:2: minor", "a.py:3: spec", "a.py:4: false", "a.py:5: unmarked",
             "a.py:6: same as kept", "a.py:7: same as spec"]  # fmt: skip

    def drop(text: str, mark: str | None, same: str | None = None) -> dict:
        return {"role": "code", "change": text, "why": f"why {text[5]}", "mark": mark,
                "same": same}  # fmt: skip

    dropped = [drop(asked[1], "minor"), drop(asked[2], "spec"), drop(asked[3], "false"),
               drop(asked[4], None), drop(asked[5], "same", "C1"),
               drop(asked[6], "same", "C3")]  # fmt: skip
    kept = [{"role": "code", "change": asked[0], "mark": "important", "same": None}]
    rounds = [
        _marked_round(1, asked, kept, dropped, trial={"filed": True}),
        _marked_round(2, [], [], []),
    ]
    found = {f["text"]: (f["disposition"], f["reason"]) for f in factory.agent_findings(rounds)}
    assert found == {
        asked[0]: ("fixed", None),
        asked[1]: ("minor", "why 2"),
        asked[2]: ("intentional", "why 3"),
        asked[3]: ("wrong", "why 4"),
        asked[4]: ("wrong", "why 5"),
        asked[5]: ("fixed", "why 6"),
        asked[6]: ("intentional", "why 7"),
    }
    plain = [_marked_round(1, asked, kept, dropped), _marked_round(2, [], [], [])]
    found = {f["text"]: f["disposition"] for f in factory.agent_findings(plain)}
    assert found == {asked[0]: "fixed", **{t: "wrong" for t in asked[1:]}}


# ---------------------------------------------------------------- R14-R18: the count and report

ID = factory.trial.IDENTITY


def _history(tmp_path: Path) -> Path:
    """A main checkout on `main` with one commit, where changes land and open."""
    root = tmp_path / "repo"
    root.mkdir(parents=True)
    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _row(role: str, usd: float, seconds: int = 60, identity: str | None = ID, **more) -> str:
    row = {"session": f"s-{role}-{usd}-{seconds}", "role": role, "model": "opus",
           "cost_usd": usd, "duration_ms": seconds * 1000, **more}  # fmt: skip
    if identity:
        row["trial"] = identity
    return json.dumps(row)


def _files(ours: list[str] | None, found: list[str] | None, marks: dict[str, str] | None,
           rows: list[str], record: str | None = None, version: str = "2.1.400",
           stage: str = "build") -> dict[str, str]:  # fmt: skip
    """A change folder's trial files: our reviewer's `ours`, `/code-review`'s `found`, the
    arbiter's mark for each pooled text (`same <text>` a join), and the cost `rows`; `record` in
    place of the filed one when given."""
    files = {"intent.md": f"---\nid: 1\ntier: 2\nstage: {stage}\n---\n\n# x\n",
             "runs/costs.jsonl": "".join(f"{r}\n" for r in rows)}  # fmt: skip
    if record is None:
        record = f"TAKEN: {ID}\nFILED\nVERSION: {version}\nHEAD: abc\n" + "".join(
            f"FINDING: {t}\n" for t in found or []
        )
    files["runs/trial.md"] = record
    if ours is not None:
        changes = "".join(f"- CHANGE: {c}\n" for c in ours)
        files["reviews/round-1/code.md"] = f"VERDICT: {'CHANGES' if ours else 'PASS'}\n{changes}"
    if marks is not None:
        pooled = [t for t, _ in factory.trial.pool(ours or [], [{"text": t} for t in found or []])]
        ids = {t: f"C{i}" for i, t in enumerate(pooled, 1)}
        lines = []
        for text, mark in marks.items():
            if mark == "important":
                lines.append(f"- KEPT: code: {ids[text]}: important: {text}")
            elif mark.startswith("same "):
                lines.append(f"- DROPPED: code: {ids[text]}: same {ids[mark[5:]]}: {text} — one")
            else:
                lines.append(f"- DROPPED: code: {ids[text]}: {mark}: {text} — why")
        files["reviews/round-1/verified.md"] = "".join(f"{x}\n" for x in lines)
    return files


def _write(folder: Path, files: dict[str, str]) -> None:
    for rel, text in files.items():
        (folder / rel).parent.mkdir(parents=True, exist_ok=True)
        (folder / rel).write_text(text, encoding="utf-8")


def _land(root: Path, name: str, files: dict[str, str], trailer: str = "") -> None:
    """Change `name` landed on `main`: its own commit holding the folder, then `Close <name>`."""
    folder = root / ".sdlc" / "work" / name
    _write(folder, files)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"{name}'s work")
    _git(root, "rm", "-q", "-r", f".sdlc/work/{name}")
    _git(root, "commit", "-q", "-m", f"Close {name}\n\n{trailer}".strip())


def _open(root: Path, name: str, files: dict[str, str]) -> Path:
    """Change `name` open in its own worktree, its trial record vouched."""
    tree = root.parent / f"wt-{name}"
    _git(root, "worktree", "add", "-q", "-b", name, str(tree), "main")
    folder = tree / ".sdlc" / "work" / name
    _write(folder, files)
    record = folder / "runs" / "trial.md"
    factory._vouch(tree, folder, record, record.read_text(encoding="utf-8"))
    return tree


A1, SHARED, B1, B2, B3 = ("src/a.py:1: A1", "src/a.py:5: SHARED", "src/b.py:1: B1",
                          "src/b.py:2: B2", "src/b.py:3: B3")  # fmt: skip


def _trial_history(tmp_path: Path) -> Path:
    """Two counted changes, one landed and one open, beside one in flight, one left, one failed,
    one of an earlier trial and one dropped."""
    root = _history(tmp_path)
    marks = {A1: "important", SHARED: "important", B1: "important", B2: "false", B3: f"same {A1}"}
    rows = [_row("code", 1.0, 60), _row("code-review", 2.0, 120), _row("arbiter", 0.5, 30),
            _row("builder", 3.0, 300, identity=None, task="rework", round=1)]  # fmt: skip
    _land(root, "101-first", _files([A1, SHARED], [SHARED, B1, B2, B3], marks, rows),
          "Sdlc-Fixes: 2026-01-03-1 severity=high introduced_by=101")  # fmt: skip
    old = _files([A1], [], {A1: "important"}, [_row("code", 9.0, identity="old")],
                 record="TAKEN: old\nFILED\n")  # fmt: skip
    _land(root, "106-earlier", old)
    _open(root, "102-second", _files(["src/c.py:1: C1"], [], {"src/c.py:1: C1": "minor"},
                                     [_row("code", 1.0)], version="2.1.401"))  # fmt: skip
    _open(
        root, "103-flight", _files(None, None, None, [_row("code", 0.25)], record=f"TAKEN: {ID}\n")
    )
    _open(root, "104-left", _files(None, None, None, [], record=f"LEFT: light\nIDENTITY: {ID}\n"))
    failed = f"TAKEN: {ID}\nFAILED: exit 1\nFAILED: exit 1\nUNCOUNTED\n"
    _open(root, "105-failed", _files(None, None, None, [_row("code-review", 0.75)], record=failed))
    _open(root, "107-dropped", _files(None, None, None, [_row("code", 5.0)],
                                      record=f"TAKEN: {ID}\n", stage="dropped"))  # fmt: skip
    return root


def test_the_report_counts_each_reviewer_from_history_and_open_folders(tmp_path, capsys) -> None:
    """R16: from a scratch repo's landed and open changes, each reviewer's important problems
    alone and both found (identical text or a `same` join), its false, minor and spec marks, its
    cost and time, what it sent the builder and its share of round 1's rework; the count, spend,
    left and failed changes, versions, earlier trials and the bugs filed against counted ones."""
    root = _trial_history(tmp_path)
    code, out = _run(capsys, factory.cmd_trial, root, True)
    assert code == 0, out
    code_, cr = out["reviewers"]["code"], out["reviewers"]["code-review"]
    assert (code_["alone"], code_["both"], cr["alone"], cr["both"]) == (0, 2, 1, 2)
    assert (cr["false"], code_["minor"], code_["false"], cr["spec"]) == (1, 1, 0, 0)
    assert (code_["usd"], cr["usd"], out["arbiter"]["usd"]) == (2.0, 2.0, 0.5)
    assert (code_["seconds"], cr["seconds"]) == (120.0, 120.0)
    assert (code_["sent"], cr["sent"]) == (2, 3)
    assert (code_["rework_usd"], cr["rework_usd"]) == (1.0, 2.0)
    assert (out["counted"], out["unsettled"], out["changes"]) == (2, 1, 30)
    assert out["spend"] == 1.0 + 2.0 + 0.5 + 1.0 + 0.25 + 0.75 + 5.0
    assert out["left"] == {"light": 1} and out["failed"] == {"exit 1; exit 1": 1}
    assert out["versions"] == [{"version": "2.1.400", "first": "101-first"},
                               {"version": "2.1.401", "first": "102-second"}]  # fmt: skip
    assert out["earlier"] == {"old": 1} and out["dropped"] == 1 and out["escapes"] == 1
    assert out["result"] is None and out["reminders"] == []
    code, _ = _run_text(capsys, root)
    assert code == 0
    assert "trial" in factory.HELP_ORDER


def _run_text(capsys, root: Path) -> tuple[int, str]:
    code = factory.cmd_trial(root)
    return code, capsys.readouterr().out


def test_the_trial_ends_by_itself_at_30_counted_or_150_dollars(tmp_path, monkeypatch) -> None:
    """R14: in-flight changes hold places, so the count plus them reaching 30 leaves the next
    change out, as does a spend reaching $150, a dropped change's included; a dropped change never
    counts."""
    root = _trial_history(tmp_path)
    now = factory.trial.standing(root)
    assert now == {"counted": 2, "unsettled": 1, "spend": 10.5, "ended": None}
    monkeypatch.setattr(factory.trial, "TRIAL_CHANGES", 3)
    assert factory.trial.standing(root)["ended"] == factory.trial.LEFT_COUNTED, "in flight holds"
    monkeypatch.setattr(factory.trial, "TRIAL_CHANGES", 30)
    monkeypatch.setattr(factory.trial, "TRIAL_SPEND", 10.5)
    assert factory.trial.standing(root)["ended"] == factory.trial.LEFT_SPENT
    dropped = [c for c in factory.trial.records(root)["changes"] if c["change"] == "107-dropped"]
    assert dropped[0]["status"] == "dropped"


def test_a_round_where_neither_reviewer_finds_anything_counts(tmp_path) -> None:
    """D8: a filed record with nothing pooled, our reviewer's `PASS` and no finding of
    `/code-review`'s, owes no arbiter answer and counts; one with a change pooled still waits for
    the answer."""
    root = _history(tmp_path)
    _land(root, "101-clean", _files([], [], None, [_row("code", 1.0)]))
    _land(root, "102-waits", _files([A1], [], None, [_row("code", 1.0)]))
    found = {c["change"]: c for c in factory.trial.records(root)["changes"]}
    assert found["101-clean"]["status"] == "counted", found["101-clean"]
    assert found["101-clean"]["findings"] == [] and found["101-clean"]["kept"] == 0
    assert found["102-waits"]["status"] == "unsettled"
    assert factory.trial.standing(root)["counted"] == 1


def _drop(root: Path, name: str, files: dict[str, str]) -> None:
    """Change `name` dropped: its folder committed on its own branch, then `Drop <name>` merged
    onto `main` keeping `main`'s tree, as close records a drop."""
    _git(root, "checkout", "-q", "-b", name)
    _write(root / ".sdlc" / "work" / name, files)
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", f"{name} dropped")
    _git(root, "checkout", "-q", "main")
    _git(root, "merge", "-q", "--no-ff", "-s", "ours", "-m", f"Drop {name}", name)


def test_the_count_shows_only_the_changes_that_ever_held_a_record(tmp_path, monkeypatch) -> None:
    """R14, at a reading's cost: one `git log` names the landed and dropped changes that ever
    held a trial record, and only those are shown, never each landed change and drop."""
    root = _history(tmp_path)
    plain = {"intent.md": "---\nid: 1\ntier: 1\nstage: build\n---\n\n# x\n"}
    _land(root, "101-first", _files([A1], [], {A1: "important"}, [_row("code", 1.0)]))
    for n in range(110, 114):
        _land(root, f"{n}-plain", plain)
    _drop(root, "120-gone", _files(None, None, None, [_row("code", 2.0)], record=f"TAKEN: {ID}\n"))
    _drop(root, "121-plain", plain)
    calls = git_calls(monkeypatch)
    found = factory.trial.records(root)
    assert {c["change"]: c["where"] for c in found["changes"]} == {
        "101-first": "landed", "120-gone": "dropped",
    }  # fmt: skip
    shown = {c[c.index("show") + 1].split(":", 1)[1].split("/")[2] for c in calls if "show" in c}
    assert shown == {"101-first", "120-gone"}, shown


def test_the_result_follows_the_rule_and_a_short_trial_gives_none(tmp_path, capsys) -> None:
    """R17: no result before 30 count; `stopped short: no result` on the spend; keep each that
    alone found 5, else the cheaper by mean cost; every result with its two reminders."""
    base = {
        "counted": 30,
        "spend": 10.0,
        "reviewers": {"code": {"alone": 0, "usd": 30.0}, "code-review": {"alone": 0, "usd": 60.0}},
    }
    result = factory.trial.result
    assert result({**base, "counted": 29})["result"] is None
    assert result({**base, "counted": 12, "spend": 150.0}) == {
        "result": "stopped short: no result",
        "reminders": [],
    }
    rev = base["reviewers"]
    both = {
        **base,
        "reviewers": {
            "code": {**rev["code"], "alone": 5},
            "code-review": {**rev["code-review"], "alone": 7},
        },
    }
    assert result(both)["result"] == "keep both"
    one = {**base, "reviewers": {**rev, "code-review": {**rev["code-review"], "alone": 5}}}
    assert result(one)["result"] == "keep code-review"
    assert result(base)["result"] == "keep code", "neither: the cheaper"
    said = result(base)
    assert len(said["reminders"]) == 2 and "8 of 40" in said["reminders"][1]
    assert "--sample" in said["reminders"][0]
    root = _history(tmp_path)
    code, text = _run_text(capsys, root)
    assert "0 of 30 counted" in text and "$0.00 of $150" in text and "Result: none" in text


def test_the_sample_is_blind_and_stable(tmp_path, capsys) -> None:
    """R18: up to 40 findings of counted rounds, half kept and half dropped where there are
    enough, each with its change, commit, `HEAD`, diff and the round's other findings, never a
    source or a mark; the same each run."""
    root = _trial_history(tmp_path)
    code, out = _run(capsys, factory.cmd_trial, root, True, True)
    assert code == 0
    drawn = out["sample"]
    assert [e["id"] for e in drawn] == [f"S{i}" for i in range(1, len(drawn) + 1)]
    assert len(drawn) == 6, "every finding of the two counted rounds"
    for e in drawn:
        assert set(e) == {"id", "change", "commit", "head", "diff", "text", "others"}, e
        assert not {"sources", "mark", "same", "kept"} & set(e)
        assert e["diff"].endswith("runs/trial.diff")
        for word in ("code-review", "important", "minor", "false"):
            assert word not in json.dumps(e), (word, e)
    landed = [e for e in drawn if e["change"] == "101-first"]
    assert landed[0]["commit"] and len(landed[0]["others"]) == 4
    assert _run(capsys, factory.cmd_trial, root, True, True)[1] == out, "stable"


def test_changing_the_rule_or_a_model_starts_the_count_again(tmp_path, monkeypatch) -> None:
    """R15: the identity hashes the rule's numbers, the models, the effort and `/code-review`'s
    invocation; a record of another identity is an earlier trial's, never counted or summed."""
    first = factory.trial._identity()
    for name, value in (("TRIAL_CHANGES", 31), ("TRIAL_SPEND", 151.0), ("TRIAL_KEEP_AT", 6),
                        ("TRIAL_SAMPLE", 41), ("TRIAL_DISAGREE", (9, 40)),
                        ("TRIAL_MODELS", {**factory.trial.TRIAL_MODELS, "code": "sonnet"}),
                        ("TRIAL_EFFORT", "high"), ("CODE_REVIEW_PROMPT", "/code-review high"),
                        ("DENIED", ("Edit",))):  # fmt: skip
        monkeypatch.setattr(factory.trial, name, value)
        assert factory.trial._identity() != first, name
        monkeypatch.undo()
    root = _trial_history(tmp_path)
    monkeypatch.setattr(factory.trial, "IDENTITY", "a-new-rule")
    now = factory.trial.standing(root)
    assert now == {"counted": 0, "unsettled": 0, "spend": 0, "ended": None}
    assert factory.trial.report(root)["earlier"] == {"old": 1, ID: 6}
