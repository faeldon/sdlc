"""The supervisor and `agent`: where a change is found, each role's model, a run's stream and
figures, mends, the spec draft and `write-spec`, and what each run was for.

`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
on a change branch with its folder, as `/sdlc:intent` leaves one, so nothing here runs an agent.
"""

from __future__ import annotations

import json
import os
import re
import threading
from datetime import datetime
from pathlib import Path

import in_process
import pytest
from factory_helpers import (
    EVIDENCE,
    FACTORY_PY,
    FULL,
    NAME,
    _answered_round,
    _build_report,
    _change,
    _escalated,
    _files,
    _fixed,
    _from_main,
    _gate,
    _gate_config,
    _git,
    _on_main,
    _recorded,
    _report,
    _restart,
    _review,
    _round,
    _run,
    _verdicts,
    _verified,
    factory,
    said_calls,
    sdlc,
)

# ---------------------------------------------------------------- the supervisor


def test_a_change_is_found_in_its_worktree_from_the_main_checkout(tmp_path, capsys) -> None:
    root, tree = _from_main(tmp_path)
    assert factory.change_root(root, "8").resolve() == tree.resolve()
    assert factory.change_root(tree, "008") == tree, "already in it"
    assert factory.change_root(root, "9") == root, "no worktree: left for find_change to refuse"
    code, out = _run(capsys, factory.cmd_start, factory.change_root(root, "008"), "008", "build")
    assert code == 0 and Path(out["worktree"]).resolve() == tree.resolve()


def test_the_worktree_lister_is_sdlc_s_own(tmp_path) -> None:
    root, _ = _from_main(tmp_path)
    assert factory.worktrees(root) == sdlc.worktrees(root)


def test_a_tier_two_at_plan_starts_with_a_spec_draft_and_shows_its_models(tmp_path, capsys):
    root = _change(tmp_path, tier=2, stage="plan")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and out["spec"] is True
    light = out["models_at"]["light"]
    assert light["code"] == "sonnet", "a Tier 2's reviewers are sonnet at either depth"
    assert (light["security"], light["builder"], light["approver"]) == ("opus",) * 3
    code, out = _run(capsys, factory.cmd_start, _change(tmp_path / "b", tier=2), "008", "build")
    assert out["spec"] is False, "a spec is already approved at stage: design"


@pytest.mark.parametrize(
    "role, tier, level, model",
    [("code", 1, "light", "sonnet"), ("test", 1, "full", "sonnet"),
     ("behaviour", 2, "light", "sonnet"), ("security", 1, "light", "opus"),
     ("builder", 1, "light", "opus"), ("approver", 1, "light", "opus"),
     ("arbiter", 1, "light", "sonnet"), ("spec-writer", 2, "full", "opus")],
)  # fmt: skip
def test_each_role_runs_on_its_model(role, tier, level, model) -> None:
    """136 R2: the scaled reviewers run on sonnet at either depth and tier, haiku nowhere unless
    `[models]` names it; what builds, decides or hunts exploits is opus."""
    cfg, _ = factory.load_config(Path("/nonexistent"))
    assert factory.model_for(role, cfg, tier, level) == model
    assert "haiku" not in {factory.model_for(role, cfg, t, d) for t in (1, 2, None)
                           for d in ("light", "full")}  # fmt: skip
    cfg["models"] = {role: "fable"}
    assert factory.model_for(role, cfg, tier, level) == "fable", "factory.models wins"


def test_the_resolver_has_a_model_of_its_own(tmp_path, capsys) -> None:
    """149 R7: the resolver runs on sonnet at either depth and tier unless `[models] resolver`
    names another, which `start`'s `models_at` shows and no warning calls unknown; the builder's
    model never reaches it."""
    cfg, _ = factory.load_config(Path("/nonexistent"))
    assert {factory.model_for("resolver", cfg, t, d) for t in (1, 2, None)
            for d in ("light", "full")} == {"sonnet"}  # fmt: skip
    cfg["models"] = {"builder": "haiku"}
    assert factory.model_for("resolver", cfg, 1, "full") == "sonnet", "never the builder's"
    root, tree = _from_main(tmp_path)
    _, out = _run(capsys, factory.cmd_start, tree, "008", "build")
    assert {out["models_at"][d]["resolver"] for d in ("light", "full")} == {"sonnet"}
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text(
        '[models]\nresolver = "opus"\nbuilder = "haiku"\n', encoding="utf-8"
    )
    _git(root, "add", ".sdlc/factory.toml")
    _git(root, "commit", "-q", "-m", "models")
    cfg, warnings = factory.load_config(tree)
    assert not any("unknown role" in w for w in warnings), warnings
    assert factory.model_for("resolver", cfg, 1, "light") == "opus"
    _, out = _run(capsys, factory.cmd_start, tree, "008", "build")
    assert {out["models_at"][d]["resolver"] for d in ("light", "full")} == {"opus"}


def test_the_agents_mode_is_the_base_branchs(tmp_path) -> None:
    root = _change(tmp_path)
    _git(root, "checkout", "-q", "main")
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text('mode = "acceptEdits"\n', encoding="utf-8")
    _git(root, "add", ".sdlc/factory.toml")
    _git(root, "commit", "-q", "-m", "mode")
    _git(root, "checkout", "-q", NAME)
    (root / ".sdlc" / "factory.toml").write_text('mode = "bypassPermissions"\n', encoding="utf-8")
    cfg, warnings = factory.load_config(root)
    assert cfg["mode"] == "acceptEdits", "a change can't widen what its own agents may do"
    assert any("read from the base branch" in w for w in warnings)
    (root / ".sdlc" / "factory.toml").write_text('mode = "acceptEdits"\n', encoding="utf-8")
    assert factory.load_config(root)[1] == []


def test_models_are_the_base_branch_s_even_for_an_older_worktree(tmp_path, capsys, claude) -> None:
    """Bug 2026-11-18-41: a `[models]` entry committed on the base branch after a change's
    worktree was made reaches that change's `start` and its agents; one in the change's own
    checkout changes nothing, and says so."""
    root, tree = _from_main(tmp_path)
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text(
        '[models]\nbuilder = "fable"\ndesigner = "opus"\n', encoding="utf-8"
    )
    _git(root, "add", ".sdlc/factory.toml")
    _git(root, "commit", "-q", "-m", "models")
    cfg, warnings = factory.load_config(tree)
    assert any("unknown role 'designer'" in w for w in warnings), "the base's entries are checked"
    assert not (tree / ".sdlc" / "factory.toml").exists(), "the worktree predates it"
    _, out = _run(capsys, factory.cmd_start, tree, "008", "build")
    assert {out["models_at"][d]["builder"] for d in ("light", "full")} == {"fable"}
    code, out = _run(capsys, factory.cmd_agent, tree, "008", "build", None, None)
    assert code == 0 and out["model"] == "fable", out
    argv = claude()[-1]["argv"]
    assert argv[argv.index("--model") + 1] == "fable"

    (tree / ".sdlc" / "factory.toml").write_text(
        '[models]\nbuilder = "haiku"\ncode = "haiku"\n', encoding="utf-8"
    )
    cfg, warnings = factory.load_config(tree)
    assert cfg["models"] == {"builder": "fable"}, "a change can't pick its own agents' models"
    assert any("models is read from the base branch" in w for w in warnings), warnings
    (tree / ".sdlc" / "factory.toml").write_text(
        '[models]\nbuilder = "fable"\ndesigner = "opus"\n', encoding="utf-8"
    )
    assert not [w for w in factory.load_config(tree)[1] if "read from the base branch" in w]


def _base_factory_toml(root: Path, text: str) -> None:
    """Commit `.sdlc/factory.toml` holding `text` on the base branch of `_from_main()`'s repo."""
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text(text, encoding="utf-8")
    _git(root, "add", ".sdlc/factory.toml")
    _git(root, "commit", "-q", "-m", "factory config")


def test_effort_is_the_base_branchs_and_checked(tmp_path) -> None:
    """454 R1: `[effort]` is the base branch's, laid over the defaults; an unknown key or a bad
    value is a warning that leaves the default; a change's own table takes no effect, and says
    so."""
    root, tree = _from_main(tmp_path)
    _base_factory_toml(
        root,
        '[effort]\nbuilder = "low"\napprover = "xhigh"\nintent-writer = "default"\n'
        'designer = "high"\ncode = "huge"\nsecurity = 3\n',
    )
    cfg, warnings = factory.load_config(tree)
    effort = cfg["effort"]
    assert (effort["builder"], effort["approver"], effort["intent-writer"]) == (
        "low", "xhigh", "default")  # fmt: skip
    assert effort["code"] == "medium" and effort["security"] == "high", "bad values keep defaults"
    assert set(effort) == set(factory.EFFORT_KEYS)
    assert any("designer" in w and "effort" in w for w in warnings), warnings
    assert any("effort.code" in w for w in warnings) and any(
        "effort.security" in w for w in warnings
    )
    assert not any(w.startswith("unknown key effort") for w in warnings), warnings

    (tree / ".sdlc").mkdir(exist_ok=True)
    (tree / ".sdlc" / "factory.toml").write_text('[effort]\nbuilder = "max"\n', encoding="utf-8")
    cfg, warnings = factory.load_config(tree)
    assert cfg["effort"]["builder"] == "low", "a change can't raise its own agents' effort"
    assert any("effort is read from the base branch's .sdlc/factory.toml" in w for w in warnings)


def test_effort_defaults_put_depth_where_misses_cost_and_never_max() -> None:
    """454 R2: the spec-writer, the security reviewer, a sensitive Tier 2's builder and a Fable
    session at `high`; every other key at `medium`; none at `max`."""
    cfg, _ = factory.load_config(Path("/nonexistent"))
    high = {"spec-writer", "security", "sensitive-builder", "fable"}
    assert set(factory.EFFORT_KEYS) == {*factory.ROLES, "autopilot-planner", "intent-writer",
                                        "sensitive-builder", "fable"}  # fmt: skip
    for key in factory.EFFORT_KEYS:
        assert factory.EFFORT_DEFAULTS[key] == ("high" if key in high else "medium"), key
        assert cfg["effort"][key] == factory.EFFORT_DEFAULTS[key]
    assert "max" not in factory.EFFORT_DEFAULTS.values()
    assert factory.EFFORT_LEVELS == ("low", "medium", "high", "xhigh", "max", "default")


SENSITIVE = '[review]\nsensitive = ["src/auth/"]\n'


def _auth_change(tmp_path: Path, tier: int, config: str | None = SENSITIVE) -> Path:
    """A change on a base branch tracking `src/auth/login.py` and `src/util.py`."""
    root = _change(tmp_path, tier=tier, config=config)
    _git(root, "checkout", "-q", "main")
    for path in ("src/auth/login.py", "src/util.py"):
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text("x = 1\n", encoding="utf-8")
    _git(root, "add", "src")
    _git(root, "commit", "-q", "-m", "src")
    _git(root, "checkout", "-q", NAME)
    _git(root, "rebase", "-q", "main")
    return root


@pytest.mark.parametrize(
    "tier, config, names, edits, effort",
    [
        (1, SENSITIVE, "src/auth/login.py", None, "medium"),
        (2, SENSITIVE, "src/util.py", None, "medium"),
        (2, SENSITIVE, "src/auth/login.py", None, "high"),
        (2, SENSITIVE, None, "src/auth/login.py", "high"),
        (2, None, "src/auth/login.py", "src/auth/login.py", "medium"),
    ],
    ids=["tier-1", "tier-2-none", "tier-2-spec-names", "tier-2-diff-touches", "no-list"],
)
def test_the_builder_of_a_sensitive_tier_two_gets_its_case_effort(
    tmp_path, tier, config, names, edits, effort
) -> None:
    """454 R3: a Tier 2's builder gets `sensitive-builder` when its diff, or a path its intent or
    spec names, is on the base branch's `[review] sensitive`; anything else its role's key, and a
    session on Fable `fable`."""
    root = _auth_change(tmp_path, tier, config)
    folder = root / ".sdlc" / "work" / NAME
    if names:
        spec = folder / "spec.md"
        spec.write_text(spec.read_text(encoding="utf-8") + f"\nR2. `{names}` changes.\n")
    if edits:
        (root / edits).write_text("x = 2\n", encoding="utf-8")
    cfg, _ = factory.load_config(root)
    assert factory.effort_for(root, folder, "builder", cfg, tier, "opus") == effort
    assert factory.effort_for(root, folder, "builder", cfg, tier, "fable") == "high"
    cfg["effort"]["fable"] = "xhigh"
    assert factory.effort_for(root, folder, "builder", cfg, tier, "claude-fable-5-2") == "xhigh"
    assert factory.effort_for(root, folder, "code", cfg, tier, "sonnet") == "medium"
    assert factory.effort_for(root, folder, "security", cfg, tier, "opus") == "high"


def _flag(argv: list[str], name: str) -> str | None:
    """The value after `name` in `argv`, or None without it."""
    return argv[argv.index(name) + 1] if name in argv else None


def test_every_session_the_factory_starts_gets_its_effort(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """454 R4: `agent` passes each new session `--effort` from `effort_for()`: the builder its
    key, the security reviewer `high`, the code reviewer `medium`; a role set to `default` gets no
    flag. (The resolver's is pinned in `tests/test_train_resolve.py`, the seed spec-writer's in
    `tests/test_factory_seed.py`, autopilot's in `tests/test_autopilot.py`.)"""
    root = _change(tmp_path)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    argv = claude()[-1]["argv"]
    assert code == 0 and _flag(argv, "--effort") == "medium" and out["effort"] == "medium"
    assert argv.index("--effort") == argv.index("--model") + 2, "beside the model"
    _build_report(root, 1)
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "VERDICT: PASS")
    for role, effort in (("security", "high"), ("code", "medium")):
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
        assert code == 0 and _flag(claude()[-1]["argv"], "--effort") == effort, (role, out)
    _on_main(root, '[effort]\ntest = "default"\n')
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "test", None)
    assert code == 0 and "--effort" not in claude()[-1]["argv"] and out["effort"] is None, out


def _start_rows(folder: Path) -> list[dict]:
    path = folder / factory.run_records.SESSION_STARTS
    return [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines()]


def test_a_resumed_session_keeps_its_model_and_effort(tmp_path, capsys, claude) -> None:
    """454 R5: a new session's start is a vouched row; a resumed one passes that row's model and
    effort whatever the base branch's `[models]` and `[effort]` now say; with its row edited,
    it resumes as before this change, on `model_for()`'s model with no `--effort`."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _gate_config(root, "false")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    session = out["session"]
    [row] = _start_rows(folder)
    assert row == {"session": session, "role": "builder", "model": "opus", "effort": "medium",
                   "model_from": "config"}  # fmt: skip
    assert factory.vouched(root, folder, folder / factory.run_records.SESSION_STARTS)
    assert _gate(root, capsys)[0] == 1 and _verdicts(root, capsys)["next"] == "fix"

    _on_main(root, '[models]\nbuilder = "haiku"\n\n[effort]\nbuilder = "low"\n')
    code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
    assert code == 0, out
    argv = claude()[-1]["argv"]
    assert argv[-2:] == ["--resume", session]
    assert (_flag(argv, "--model"), _flag(argv, "--effort")) == ("opus", "medium")
    assert len(_start_rows(folder)) == 1, "a resume adds no row"

    path = folder / factory.run_records.SESSION_STARTS
    path.write_text(path.read_text(encoding="utf-8").replace('"opus"', '"fable"'))
    _fixed(root)
    assert _gate(root, capsys)[0] == 1 and _verdicts(root, capsys)["next"] == "fix"
    code, out = _run(capsys, factory.cmd_agent, root, "008", "fix", None, None)
    assert code == 0, out
    argv = claude()[-1]["argv"]
    assert _flag(argv, "--model") == "haiku" and "--effort" not in argv, "an edited row is none"

    # Nor does a new session add to a record the script didn't write.
    _gate_config(root, "true")
    _fixed(root)
    assert _gate(root, capsys)[0] == 0 and _verdicts(root, capsys)["next"] == "review"
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 1 and "session-start.jsonl isn't a record the script wrote" in out["refusals"][0]


def _starting(root: Path, folder: Path, writers: int, each: int) -> list[threading.Thread]:
    """`writers` threads each recording `each` session starts in `folder`, started."""

    def write(w: int) -> None:
        for i in range(each):
            factory.record_session_start(root, folder, {"session": f"s{w}-{i}", "role": "test"})

    threads = [threading.Thread(target=write, args=(w,)) for w in range(writers)]
    for t in threads:
        t.start()
    return threads


def test_session_starts_recorded_at_once_lose_no_row(tmp_path) -> None:
    """654: session starts recorded at once each keep their row, and the file they leave is the
    one the ledger vouches for."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    for t in _starting(root, folder, 8, 20):
        t.join(timeout=120)
    rows = _start_rows(folder)
    assert len(rows) == 160 and len({r["session"] for r in rows}) == 160
    assert factory.vouched(root, folder, folder / factory.run_records.SESSION_STARTS)


def test_a_reader_never_refuses_session_starts_being_written(tmp_path) -> None:
    """654: a session's refusal check, read while others record their starts, never finds the
    file torn or unvouched."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    path = folder / factory.run_records.SESSION_STARTS
    factory.record_session_start(root, folder, {"session": "first", "role": "test"})
    threads = _starting(root, folder, 4, 25)
    refusals = []
    while any(t.is_alive() for t in threads):
        if why := factory._unvouched_refusal(root, folder, path):
            refusals.append(why)
    for t in threads:
        t.join(timeout=120)
    assert refusals == []
    assert len(_start_rows(folder)) == 101


def test_a_session_start_is_never_added_to_an_edited_file(tmp_path) -> None:
    """654: under the lock the writer checks the file again, so a row edited between the caller's
    check and the write is never vouched by the next, and nothing is written."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    path = folder / factory.run_records.SESSION_STARTS
    factory.record_session_start(root, folder, {"session": "a", "role": "test"})
    forged = path.read_text(encoding="utf-8").replace('"a"', '"z"')
    path.write_text(forged, encoding="utf-8", newline="\n")
    with pytest.raises(OSError):
        factory.record_session_start(root, folder, {"session": "b", "role": "test"})
    assert path.read_text(encoding="utf-8") == forged


def test_each_cost_row_names_its_effort_and_whose_model(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """454 R6: every `costs.jsonl` row names the effort passed (null with no flag) and whose
    choice the model was: `config` from the config, `person` for Fable by the person's word."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    figures = {"cost_usd": 0.5}
    monkeypatch.setenv("FAKE_CLAUDE_FIGURES", _figures(0.5))
    assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
    _build_report(root, 1)
    _on_main(root, '[effort]\ncode = "default"\n')
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "VERDICT: PASS")
    assert _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)[0] == 0
    rows = [json.loads(x) for x in (folder / "runs" / "costs.jsonl").read_text().splitlines()]
    assert [(r["role"], r["effort"], r["model_from"]) for r in rows] == [
        ("builder", "medium", "config"), ("code", None, "config")]  # fmt: skip

    factory.record_cost(folder, "s-f", "builder", "fable", figures, effort="high",
                        model_from="person")  # fmt: skip
    row = json.loads((folder / "runs" / "costs.jsonl").read_text().splitlines()[-1])
    assert (row["model"], row["effort"], row["model_from"]) == ("fable", "high", "person")


def _staged(root: Path, stage: str) -> None:
    intent = root / ".sdlc" / "work" / NAME / "intent.md"
    text = intent.read_text(encoding="utf-8")
    intent.write_text(re.sub(r"(?m)^stage: \S+$", f"stage: {stage}", text), encoding="utf-8")


def test_start_with_model_fable_names_it_and_refuses_a_resumed_builder(
    tmp_path, capsys, monkeypatch
) -> None:
    """454 R8: `start --for build --model fable` shows the builder on Fable at both depths, at
    the Fable effort, in a `fable` object, and writes no record; it refuses a run whose next
    builder session is resumed, and autopilot, writing nothing."""
    root = _change(tmp_path, tier=1, stage="plan")
    folder = root / ".sdlc" / "work" / NAME
    code, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")
    assert code == 0, out
    fable = out["fable"]
    assert (fable["chosen"], fable["round"], fable["roles"]) == (True, 1, ["builder"])
    assert (fable["offered"], fable["recommended"], fable["why"]) == (False, False, [])
    assert fable["preview"] == out["preview"]
    for level in ("light", "full"):
        assert out["models_at"][level]["builder"] == "fable"
        assert out["efforts_at"][level]["builder"] == "high"
        assert out["models_at"][level]["approver"] == "opus", "only the builder"
    assert not (folder / factory.FABLE_RECORD).exists(), "start shows it; fable records it"
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and out["fable"] is None and out["models_at"]["full"]["builder"] == "opus"

    _staged(root, "build")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")
    assert code == 1 and any("Fable starts only with a new session" in r
                             for r in out["refusals"]), out  # fmt: skip
    _staged(root, "plan")
    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
    code, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")
    assert code == 1 and any("autopilot" in r for r in out["refusals"]), out
    assert not (folder / factory.FABLE_RECORD).exists()


def test_fable_is_recorded_only_by_the_person_and_reaches_only_its_runs_new_builder(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """454 R11: `fable` appends a vouched `FABLE: <round>` once, refused in an agent's session,
    under autopilot and where `start --model fable` refuses; only that run's new builder runs on
    Fable, `model_from: person`; an unvouched line, or another run's, leaves it on its model, and
    a restart answered with plain `yes` after a Fable run builds on `opus`."""
    root = _change(tmp_path, tier=1, stage="plan")
    folder = root / ".sdlc" / "work" / NAME
    record = folder / factory.FABLE_RECORD
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    code, out = _run(capsys, factory.cmd_fable, root, "008")
    assert code == 1 and "the person's write" in out["refusals"][0] and not record.exists()
    monkeypatch.delenv(factory.AGENT_SESSION_ENV)
    with monkeypatch.context() as m:
        m.setattr(factory, "autopilot_running", lambda r: True)
        code, out = _run(capsys, factory.cmd_fable, root, "008")
        assert code == 1 and not record.exists(), out
    _staged(root, "build")
    code, out = _run(capsys, factory.cmd_fable, root, "008")
    assert code == 1 and not record.exists(), "a resumed builder never switches"
    _staged(root, "plan")

    code, out = _run(capsys, factory.cmd_fable, root, "008")
    assert code == 0 and (out["round"], out["written"]) == (1, True), out
    code, out = _run(capsys, factory.cmd_fable, root, "008")
    assert code == 0 and out["written"] is False and record.read_text() == "FABLE: 1\n"
    assert factory.vouched(root, folder, record)
    assert set(_files(folder)) - {"intent.md", "spec.md", "plan.md"} == {"runs/fable.md"}

    _staged(root, "build")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and out["model"] == "fable", out
    argv = claude()[-1]["argv"]
    assert (_flag(argv, "--model"), _flag(argv, "--effort")) == ("fable", "high")
    assert factory.session_start(root, folder, out["session"])["model_from"] == "person"
    cfg, _ = factory.load_config(root)
    assert factory.run_model(root, folder, "code", cfg, 1, "full", 1) == ("sonnet", "config")

    # A restart after the Fable run, answered with plain `yes`: its builder is on opus.
    _escalated(root)
    _staged(root, "test")
    assert _restart(root, capsys)[0] == 0
    assert factory.run_model(root, folder, "builder", cfg, 1, "full", 4) == ("opus", "config")
    assert factory.run_model(root, folder, "builder", cfg, 1, "full", 2) == ("fable", "person")
    # An agent's line is no record: the whole file is unvouched.
    record.write_text("FABLE: 1\nFABLE: 4\n", encoding="utf-8")
    assert factory.run_model(root, folder, "builder", cfg, 1, "full", 4) == ("opus", "config")
    assert factory.run_model(root, folder, "builder", cfg, 1, "full", 2) == ("opus", "config")


def test_a_restart_on_fable_records_the_new_runs_first_round(
    tmp_path, capsys, as_the_person
) -> None:
    """454 R11: `fable` on an escalated change, before `restart`, names the restart's round, so
    the new run's builder starts on Fable."""
    root = _change(tmp_path, tier=1, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    _escalated(root)
    code, out = _run(capsys, factory.cmd_fable, root, "008")
    assert code == 0 and out["round"] == 4, out
    assert _restart(root, capsys)[0] == 0
    cfg, _ = factory.load_config(root)
    assert factory.run_model(root, folder, "builder", cfg, 1, "full", 4) == ("fable", "person")
    assert factory.run_model(root, folder, "builder", cfg, 1, "full", 1) == ("opus", "config")


def test_fable_records_the_round_start_reads(tmp_path, capsys, as_the_person) -> None:
    """456 R26: `start --model fable` and `fable` record the round `start` asks
    `fable_recorded()` about, the run's first (`next_first()`), never one past the newest: a change
    whose newest round is past 1 with no restart shows its builder on Fable once `fable` writes."""
    root = _change(tmp_path, tier=1, stage="plan")
    folder = root / ".sdlc" / "work" / NAME
    (folder / "build").mkdir(parents=True, exist_ok=True)
    (folder / "build" / "round-2.md").write_text("built\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")
    assert code == 0 and out["fable"]["round"] == factory.next_first(folder) == 1, out
    code, out = _run(capsys, factory.cmd_fable, root, "008")
    assert code == 0 and (out["round"], out["written"]) == (1, True), out
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and out["models_at"]["full"]["builder"] == "fable", out


# ---------------------------------------------------------------- an agent's run and its figures


def _figures(cost: float | None, tokens_in: int = 10, tokens_out: int = 5) -> str:
    """A result's figures as Claude Code reports them: on a resume, `total_cost_usd` is the
    session's total so far, and `usage` the run's own."""
    usage = {"input_tokens": tokens_in, "output_tokens": tokens_out,
             "cache_creation_input_tokens": 100, "cache_read_input_tokens": 1000}  # fmt: skip
    figures = {"duration_ms": 1200, "num_turns": 3, "usage": usage}
    return json.dumps(figures if cost is None else {**figures, "total_cost_usd": cost})


def test_each_agent_run_records_its_figures_and_a_resume_is_not_counted_twice(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    root, tree = _from_main(tmp_path)
    worktree = factory.change_root(root, "008")
    folder = tree / ".sdlc" / "work" / NAME
    monkeypatch.setenv("FAKE_CLAUDE_FIGURES", _figures(0.5))
    code, out = _run(capsys, factory.cmd_agent, worktree, "008", "build", None, None)
    assert code == 0, out
    session = out["session"]
    rows = [json.loads(x) for x in (folder / "runs" / "costs.jsonl").read_text().splitlines()]
    # 162 R9: when the run began and ended, around the `claude` call, for close's lead time.
    started, ended = rows[0].pop("started"), rows[0].pop("ended")
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    assert datetime.strptime(started, fmt) <= datetime.strptime(ended, fmt)
    assert rows == [{
        "session": session, "role": "builder", "model": "opus", "effort": "medium",
        "model_from": "config", "cost_usd": 0.5,
        "duration_ms": 1200, "turns": 3, "in": 10, "out": 5, "cache_create": 100,
        "cache_read": 1000, "purpose": "build", "task": "build", "round": 1,
    }]  # fmt: skip
    sessions = (folder / "runs" / "builder.sessions").read_text()
    assert sessions == session + "\n", "one id a line, as measuring reads it"

    # The mend resumes the builder, whose total so far is 0.75: 0.25 more, never 1.25. It mends
    # only a report `verdicts` names: here one whose evidence record is gone.
    (folder / "build" / "round-1.evidence.md").unlink()
    monkeypatch.setenv("FAKE_CLAUDE_FIGURES", _figures(0.75, tokens_in=20))
    code, out = _run(capsys, factory.cmd_agent, worktree, "008", "mend", "builder", None)
    assert code == 0 and out["session"] == session
    cost = factory.run_cost(folder)
    assert cost["usd"] == 0.75 and cost["by_role"] == {"builder": 0.75}
    assert cost["by_model"] == {"opus": 0.75} and cost["runs"] == 2 and cost["unknown"] == 0
    assert cost["tokens"] == {"in": 30, "out": 10, "cache_create": 200, "cache_read": 2000}


def test_a_run_reporting_no_cost_or_failing_still_counts(tmp_path, capsys, claude, monkeypatch):
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    monkeypatch.setenv("FAKE_CLAUDE_FIGURES", _figures(None))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and (folder / "build" / "round-1.md").exists(), "a missing cost stops nothing"
    cost = factory.run_cost(folder)
    assert cost["usd"] == 0.0 and cost["unknown"] == 1 and cost["tokens"]["in"] == 10

    # A failed session files no reply, but what it spent is still recorded.
    (folder / "build" / "round-1.md").unlink()
    monkeypatch.setenv("FAKE_CLAUDE_EXIT", "1")
    monkeypatch.setenv("FAKE_CLAUDE_FIGURES", _figures(0.2))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 1 and not (folder / "build" / "round-1.md").exists()
    assert factory.run_cost(folder)["usd"] == 0.2

    # A line that doesn't parse is skipped and counted, never raised.
    with (folder / "runs" / "costs.jsonl").open("a", encoding="utf-8") as f:
        f.write("not json\n")
    assert factory.run_cost(folder)["unknown"] == 2


class _Done:
    """What `_session()` gives back, for `_claude()` read without a process."""

    def __init__(self, stdout: str, returncode: int = 0, stderr: str = "") -> None:
        self.stdout, self.returncode, self.stderr = stdout, returncode, stderr


def _stream(monkeypatch, stdout: str, returncode: int = 0) -> None:
    monkeypatch.setattr(factory, "_session", lambda *a: (_Done(stdout, returncode), None))


def _event(kind: str, text: str | None = None, **fields) -> str:
    if kind == "assistant":
        message = {"role": "assistant", "content": [{"type": "text", "text": text}]}
        return json.dumps({"type": "assistant", "message": message})
    return json.dumps({"type": "result", "is_error": False, "result": text, **fields})


@pytest.mark.portable
def test_claude_returns_every_reply_in_order(tmp_path, monkeypatch) -> None:
    """140 R1: each assistant event's text and each result's, a result that repeats the reply
    before it counted once, in the order the session gave them."""
    lines = [
        json.dumps({"type": "system", "subtype": "init"}),
        _event("assistant", "VERDICT: PASS\n\nFine."),
        _event("result", "VERDICT: PASS\n\nFine."),
        "not json",
        "[1, 2]",
        _event("assistant", "My verdict stands."),
        _event("result", "My verdict stands."),
    ]
    _stream(monkeypatch, "\n".join(lines) + "\n")
    code, replies, problem, *_ = factory._claude(["claude"], tmp_path)
    assert (code, problem) == (0, None)
    assert replies == ["VERDICT: PASS\n\nFine.", "My verdict stands."]
    # A result that differs from its assistant text is a reply of its own, after it.
    _stream(monkeypatch, "\n".join([_event("assistant", "one"), _event("result", "one\ntwo")]))
    assert factory._claude(["claude"], tmp_path)[1] == ["one", "one\ntwo"]


@pytest.mark.portable
def test_a_recorded_stream_with_two_replies_reads_both(tmp_path, monkeypatch) -> None:
    """140 R3: a real session's stream (`tests/fixtures/stream-two-replies.jsonl`): a reviewer
    that started a background task, replied with its verdict, and was woken by the task's notice
    to reply again. The verdict is among the replies, and it is the one a reviewer's holds."""
    text = (Path(__file__).parent / "fixtures" / "stream-two-replies.jsonl").read_text("utf-8")
    _stream(monkeypatch, text)
    code, replies, problem, figures, _ = factory._claude(["claude"], tmp_path)
    assert (code, problem) == (0, None)
    assert replies[0] == "VERDICT: PASS\nThe draft reopens.", replies
    assert len(replies) == 2 and replies[1].startswith("The background command finished")
    assert [r for r in replies if factory.holds("code", r)] == [replies[0]]
    assert figures["cost_usd"] == 0.00477998, "the session's total, the last result's"
    assert figures["turns"] == 3 and figures["duration_ms"] == 2322 + 954


@pytest.mark.portable
def test_a_stream_without_a_result_or_with_an_error_fails(tmp_path, monkeypatch) -> None:
    """140 R4: no result event, an error on the last one, no reply's text, or a non-zero exit is
    a failed session: no reply, only its figures."""
    figures = {"total_cost_usd": 0.1, "num_turns": 1}
    cases = {
        "no result": ([_event("assistant", "VERDICT: PASS")], 0),
        "last result errs": (
            [
                _event("result", "VERDICT: PASS"),
                json.dumps({"type": "result", "is_error": True, "result": "", **figures}),
            ],
            0,
        ),
        "no text": ([_event("result", "  ", **figures)], 0),
        "exit": ([_event("result", "VERDICT: PASS", **figures)], 2),
        "nothing": (["garbage"], 0),
    }
    for name, (lines, exit_code) in cases.items():
        _stream(monkeypatch, "\n".join(lines) + "\n", exit_code)
        code, replies, problem, got, _ = factory._claude(["claude"], tmp_path)
        assert code != 0 and replies == [] and problem, name
        if name in ("last result errs", "exit"):
            assert got and got["cost_usd"] == 0.1, name


@pytest.mark.portable
def test_figures_sum_a_session_s_turns_and_take_its_last_cost() -> None:
    """140 R5: `total_cost_usd` is the session's total so far, so the last result's; each
    result's usage, duration and turns are its own turn's, so they are summed."""
    usage = {"input_tokens": 10, "output_tokens": 5, "cache_creation_input_tokens": 100,
             "cache_read_input_tokens": 1000}  # fmt: skip
    first = {"total_cost_usd": 0.4, "duration_ms": 100, "num_turns": 2, "usage": usage}
    second = {"total_cost_usd": 0.5, "duration_ms": 50, "num_turns": 1, "usage": usage}
    figures = factory._figures([first, second])
    assert figures == {"cost_usd": 0.5, "duration_ms": 150, "turns": 3, "in": 20, "out": 10,
                       "cache_create": 200, "cache_read": 2000}  # fmt: skip
    assert factory._figures([{"result": "x"}]) is None
    one = factory._figures([{"usage": {"input_tokens": 3}}])
    assert one["in"] == 3 and one["cost_usd"] is None and one["out"] is None


def test_a_second_reply_never_replaces_the_verdict(tmp_path, capsys, claude, monkeypatch):
    """140 R2, bug 2026-11-18-26: a reviewer that replies with its verdict, then is woken by a
    background task's notice and replies again, has its verdict filed, never the note."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    for role in FULL[1:]:
        _review(root, 1, role, "VERDICT: PASS")
    verdict = "VERDICT: PASS\n\n## Notes\n\nEach requirement has its code."
    monkeypatch.setenv("FAKE_CLAUDE_REPLIES", json.dumps([verdict, "My verdict stands."]))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 0, out
    filed = (folder / "reviews" / "round-1" / "code.md").read_text(encoding="utf-8")
    assert filed == verdict + "\n"
    assert _verdicts(root, capsys)["next"] == "approve"

    # The last reply that holds one wins: a verdict the reviewer changed on waking is its latest.
    changed = "VERDICT: CHANGES\n- CHANGE: src/drafts.py:3: the check I waited on failed"
    monkeypatch.setenv("FAKE_CLAUDE_REPLIES", json.dumps([verdict, changed, "Done."]))
    (folder / "reviews" / "round-1" / "code.md").unlink()
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 0, out
    assert (
        (folder / "reviews" / "round-1" / "code.md")
        .read_text(encoding="utf-8")
        .startswith("VERDICT: CHANGES")
    )

    # No reply holds a verdict: the last is filed, and a stop the reviewer is mended for (301).
    monkeypatch.setenv("FAKE_CLAUDE_REPLIES", json.dumps(["Reading the diff.", "I ran out."]))
    (folder / "reviews" / "round-1" / "code.md").unlink()
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 0, out
    filed = (folder / "reviews" / "round-1" / "code.md").read_text(encoding="utf-8")
    assert filed == "I ran out.\n"
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["code"]), out


@pytest.mark.portable
def test_holds_picks_each_role_s_answer() -> None:
    """140 R2: what each role's reply must hold for `agent` to file it over a later one."""
    assert factory.holds("behaviour", "Ran it.\nVERDICT: PASS")
    assert not factory.holds("code", "My verdict stands: PASS.")
    assert factory.holds("approver", "DECISION: READY") and not factory.holds("approver", "Ready.")
    assert factory.holds("arbiter", "- KEPT: code: C1: real")
    assert factory.holds("arbiter", "- DROPPED: code: C1: x — not there")
    assert not factory.holds("arbiter", "Nothing to keep.")
    assert factory.holds("builder", "Built.\n\n## Evidence\n$ ./check.sh\nexit: 0")
    assert not factory.holds("builder", "Built.")
    assert factory.holds("spec-writer", "---\nid: 008\n---\n# 008")
    assert not factory.holds("spec-writer", "Here is my thinking.")


@pytest.mark.portable
def test_no_reviewer_runs_the_gate_or_waits_in_the_background() -> None:
    """140 R9: every reviewer and the arbiter is told the gate is the script's, where its record
    is, and to start nothing in the background, whose notice wakes the session after its reply;
    none is told to run the gate."""
    agents = Path(__file__).parents[1] / "plugins" / "factory" / "agents"
    files = [*sorted(agents.glob("reviewer-*.md")), agents / "arbiter.md"]
    assert len(files) == len(factory.run_records.REVIEWERS) + 1
    runs_gate = re.compile(r"(?<!never )\brun (?:the repo's )?(?:tests or )?(?:the )?gate\b", re.I)
    for path in files:
        text = " ".join(path.read_text(encoding="utf-8").split())
        assert "`[commands] check`" in text and "gate.md" in text, path.name
        assert "background" in text, path.name
        assert not runs_gate.search(text), (path.name, runs_gate.search(text))
        assert "Run the repo's tests" not in text, path.name


OPENING_CASES = json.loads(
    (Path(__file__).parent / "fixtures" / "opening-cases.json").read_text(encoding="utf-8")
)


@pytest.mark.portable
@pytest.mark.parametrize("case", OPENING_CASES, ids=[c["name"] for c in OPENING_CASES])
def test_opening_reads_the_answer_line(case) -> None:
    """140 R6: the first line when it matches; else the first matching line when every matching
    line names the same answer; else none. `board.py` and `sdlc.py` pin their copies to this
    same table."""
    regex = {
        "verdict": factory.run_records.VERDICT_RE,
        "decision": factory.run_records.DECISION_RE,
    }[case["kind"]]
    found = factory.run_records.opening(case["lines"], regex)
    got = [found[0], found[1].group(1)] if found else None
    assert got == case["answer"]


def test_a_verdict_after_prose_is_read(tmp_path, capsys) -> None:
    """140 R6: `preamble()`'s cases as they stood, each read as its answer where it stands, the
    prose kept in the file, with no mend; a reply with no verdict is still a stop, mended (301)."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    reply = folder / "reviews" / "round-1" / "code.md"
    text = "Both kept changes are in the code.\n\nVERDICT: PASS\n"
    reply.write_text(text, encoding="utf-8")
    out = _verdicts(root, capsys)
    assert out["next"] == "approve" and not out["problems"], out
    assert reply.read_text(encoding="utf-8") == text, "read in place, never rewritten"
    reply.write_text("Status: reviewed\nVERDICT: CHANGES\n- CHANGE: code fix 1\n", "utf-8")
    out = _verdicts(root, capsys)
    assert out["next"] == "arbitrate" and out["rounds"][0]["reviews"]["code"]["changes"] == [
        "code fix 1"
    ], out
    reply.write_text("VERDICT: PASS\n", encoding="utf-8")
    decision = folder / "decision.md"
    decision.write_text("I read every round.\n\nDECISION: READY\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["decision"]) == ("done", "READY"), out
    decision.unlink()
    reply.write_text("I couldn't review it.\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "mend"), out


def test_a_cost_line_written_mid_rebase_goes_into_the_resolved_commit(tmp_path, capsys) -> None:
    """The builder's resolve run appends to the change's committed `runs/costs.jsonl` while the
    landing's rebase is stopped: `resolve --continue` stages it, or git refuses to continue."""
    root, tree = _from_main(tmp_path)
    costs = tree / ".sdlc" / "work" / NAME / "runs" / "costs.jsonl"
    costs.parent.mkdir()
    costs.write_text('{"session": "s-1", "cost_usd": 0.5}\n', encoding="utf-8")
    (tree / "README.md").write_text("the change's line\n", encoding="utf-8")
    _git(tree, "add", "-A")
    _git(tree, "commit", "-q", "-m", "the change")
    (root / "README.md").write_text("main's line\n", encoding="utf-8")
    _git(root, "commit", "-q", "-am", "main moves")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "008", False, "main")
    assert out["conflicted"] == ["README.md"], out
    with costs.open("a", encoding="utf-8", newline="\n") as f:
        f.write('{"session": "s-2", "role": "builder", "cost_usd": 0.25}\n')
    (tree / "README.md").write_text("main's line, and the change's\n", encoding="utf-8")
    code, out = _run(capsys, factory.train.cmd_resolve, tree, "008", True)
    assert (code, out["state"]) == (0, "resolved"), out
    assert "s-2" in _git(tree, "show", f"HEAD:.sdlc/work/{NAME}/runs/costs.jsonl")


def test_the_hand_back_says_what_the_run_cost(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "runs").mkdir()
    rows = [
        {"session": "s-1", "role": "builder", "model": "opus", "cost_usd": 1.0},
        {"session": "s-2", "role": "code", "model": "sonnet", "cost_usd": 0.25},
        {"session": "s-3", "role": "arbiter", "model": "sonnet", "cost_usd": 0.125},
    ]
    text = "".join(json.dumps(r) + "\n" for r in rows)
    (folder / "runs" / "costs.jsonl").write_text(text, encoding="utf-8")
    code, out = _run(capsys, factory.cmd_stage, root, "008", "build")
    assert "cost" not in out, "only the hand-back reports it"
    code, out = _run(capsys, factory.cmd_stage, root, "008", "test")
    assert code == 0 and out["cost"]["usd"] == 1.375
    assert out["cost"]["by_role"] == {"builder": 1.0, "code": 0.25, "arbiter": 0.125}
    assert out["cost"]["by_model"] == {"opus": 1.0, "sonnet": 0.375}


def test_an_agent_runs_as_its_own_session_in_the_worktree_and_files_its_reply(
    tmp_path, capsys, claude
) -> None:
    root, tree = _from_main(tmp_path)
    worktree = factory.change_root(root, "008")
    code, out = _run(capsys, factory.cmd_agent, worktree, "008", "build", None, None)
    assert code == 0, out
    folder = tree / ".sdlc" / "work" / NAME
    assert (folder / "build" / "round-1.md").read_text().startswith("the report")
    session = (folder / "runs" / "builder.sessions").read_text().split()
    call = claude()[-1]
    assert Path(call["cwd"]).resolve() == tree.resolve()
    argv = call["argv"]
    assert argv[0] == "-p" and argv[1].startswith("Change folder: .sdlc/work/")
    assert argv.count("--verbose") == 1, "stream-json needs it in print mode"
    flags = [a for a in argv[2:] if a != "--verbose"]
    pairs = dict(zip(flags[::2], flags[1::2], strict=True))
    assert pairs["--agent"] == "sdlc-factory:builder" and pairs["--model"] == "opus"
    assert pairs["--permission-mode"] == "auto" and pairs["--output-format"] == "stream-json"
    assert pairs["--session-id"] == session[0] == out["session"]

    # A mend resumes the same builder, with its context, and writes over the report it mends:
    # one `verdicts` names, here a report whose evidence record is gone.
    (folder / "build" / "round-1.evidence.md").unlink()
    code, out = _run(capsys, factory.cmd_agent, worktree, "008", "mend", "builder", None)
    assert code == 0 and claude()[-1]["argv"][-2:] == ["--resume", session[0]]
    assert (folder / "runs" / "builder.sessions").read_text().split() == session


DISAGREEING = "Both kept changes are in the code.\n\nVERDICT: CHANGES\n\nVERDICT: PASS\n"


def test_a_reviewer_s_disagreeing_verdicts_are_mended_by_the_same_reviewer(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """Bug 2026-11-17-18, 140 R7: a reply whose verdict lines disagree, none of them first, is a
    stop the run mends, asking the reviewer that wrote it, in its own session, to reply again
    with one verdict first, written over the old reply. It is never read as either verdict."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    reply = folder / "reviews" / "round-1" / "code.md"
    reply.write_text(DISAGREEING, encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["code"]), out
    assert out["problems"] == [factory._no_verdict(1, "code")]

    (folder / "runs").mkdir()
    (folder / "runs" / "reviewer-code.sessions").write_text("s-code\n", encoding="utf-8")
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "VERDICT: PASS\n\n## Notes\n\nFine.")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
    assert code == 0 and out["to"] == f".sdlc/work/{NAME}/reviews/round-1/code.md", out
    argv = claude()[-1]["argv"]
    assert argv[-2:] == ["--resume", "s-code"] and "sdlc-factory:reviewer-code" in argv
    assert "VERDICT:" in argv[1] and "first line" in argv[1]
    assert reply.read_text(encoding="utf-8").startswith("VERDICT: PASS\n"), "written over"
    assert (folder / "runs" / "reviewer-code.sessions").read_text() == "s-code\n"
    assert _verdicts(root, capsys)["next"] == "approve"

    # A reviewer whose reply opens with its verdict has nothing to mend.
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "security", None)
    assert code == 1 and "not a mend for security" in out["refusals"][0]

    # Once: a second such reply from the same reviewer in the same round is a stop like any other.
    reply.write_text("Still.\n\nVERDICT: PASS\nVERDICT: CHANGES\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "reask", []), out
    calls = len(claude())
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
    assert code == 1 and "mended once" in out["refusals"][0] and len(claude()) == calls


def test_an_approver_s_disagreeing_decisions_are_mended_by_the_approver(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """109 R10, 140 R7: a decision.md whose DECISION: lines disagree, none of them first, is a
    stop the run mends once, resuming the approver's own session and writing its whole new reply
    over the old."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    decision = folder / "decision.md"
    decision.write_text("So:\n\nDECISION: ESCALATE\nDECISION: READY\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
    (folder / "runs").mkdir()
    (folder / "runs" / "approver.sessions").write_text("s-a\n", encoding="utf-8")
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "DECISION: READY\n\nFine.")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "approver", None)
    assert code == 0 and out["to"] == f".sdlc/work/{NAME}/decision.md", out
    argv = claude()[-1]["argv"]
    assert argv[-2:] == ["--resume", "s-a"] and "sdlc-factory:approver" in argv
    assert "DECISION:" in argv[1] and "first line" in argv[1]
    assert decision.read_text(encoding="utf-8") == "DECISION: READY\n\nFine.\n"
    assert _verdicts(root, capsys)["next"] == "done"
    decision.write_text("Again.\n\nDECISION: READY\nDECISION: ESCALATE\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"]) == ("stop", "reask"), "once a round, then afresh (264)"
    # No DECISION: line at all is mended too (301): the approver is asked for one, first.
    decision.write_text("I couldn't decide.\n", encoding="utf-8")
    (folder / "runs" / "mended").unlink()
    assert _verdicts(root, capsys)["way"] == "mend"


def _ladder(root: Path, capsys, claude, monkeypatch, role: str, reply: Path, again: str) -> None:
    """The ladder a reply with no answer line climbs (301): `mend` for `role`, resuming its own
    session, told what the script found and recorded as its cause; still unread, `reask` in a
    fresh session; still unread after that, `hand`."""
    folder = root / ".sdlc" / "work" / NAME
    names = {"code": ("reviewer-code", "VERDICT:", "verdict-lines"),
             "approver": ("approver", "DECISION:", "decision-lines")}  # fmt: skip
    agent, line, cause = names[role]
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / f"{agent}.sessions").write_text("s-1\n", encoding="utf-8")
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", again)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", role, None)
    assert code == 0 and out["to"] == f".sdlc/work/{NAME}/{reply.relative_to(folder).as_posix()}"
    argv = claude()[-1]["argv"]
    assert argv[-2:] == ["--resume", "s-1"] and f"sdlc-factory:{agent}" in argv
    assert f"holds no {line} line" in argv[1] and "first line" in argv[1], argv[1]
    assert (folder / factory.run_records.MEND_CAUSES).read_text(
        encoding="utf-8"
    ) == f"{role} 1 {cause}\n"
    assert reply.read_text(encoding="utf-8") == again + "\n", "written over"
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["reask"]) == ("stop", "reask", [role]), out
    code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", role, None)
    assert code == 0, out
    argv = claude()[-1]["argv"]
    assert "--session-id" in argv and "--resume" not in argv
    assert f"holds no {line} line" in argv[argv.index("-p") + 1]
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"], out["reask"]) == ("stop", "hand", [], []), out


def test_a_reviewer_s_missing_verdict_is_mended_then_reasked_then_handed(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """301: a reviewer reply holding no VERDICT: line at all (a session that ended after one
    sentence) is a `mend` for that reviewer, never a `rerun` that reads the same file again."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    reply = folder / "reviews" / "round-1" / "code.md"
    reply.write_text("I'll start by reading the diff.\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["code"]), out
    assert out["problems"] == [factory._no_verdict(1, "code")]
    _ladder(root, capsys, claude, monkeypatch, "code", reply, "Reading the tests now.")


def test_a_bare_changes_is_mended_then_reasked_then_handed(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """419 R2, R3: a reviewer's `VERDICT: CHANGES` with no `- CHANGE:` line is mended by that
    reviewer's own session, told the `no-change` part and recorded as `change-lines`; still bare,
    a fresh `reask`; still bare after that, `hand`. No step reads `rerun`."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    reply = folder / "reviews" / "round-1" / "code.md"
    bare = "VERDICT: CHANGES\n\nThe tests are thin.\n"
    reply.write_text(bare, encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["code"]), out
    (folder / "runs").mkdir()
    (folder / "runs" / "reviewer-code.sessions").write_text("s-1\n", encoding="utf-8")
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", bare)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "code", None)
    assert code == 0, out
    argv = claude()[-1]["argv"]
    assert argv[-2:] == ["--resume", "s-1"], "the reviewer's own session"
    before = factory.prompt_part("common", "before", fork=_git(root, "merge-base", "HEAD", "main"))
    told = factory.prompt_part("mend", "no-change") + "\n\n" + before  # 747 R8: a shell role's
    assert argv[argv.index("-p") + 1] == told
    assert (folder / factory.run_records.MEND_CAUSES).read_text(
        encoding="utf-8"
    ) == "code 1 change-lines\n"
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["reask"]) == ("stop", "reask", ["code"]), out
    code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "code", None)
    assert code == 0, out
    argv = claude()[-1]["argv"]
    assert "--session-id" in argv and "--resume" not in argv
    assert argv[argv.index("-p") + 1].endswith(told), "a fresh session told the part again"
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"], out["reask"]) == ("stop", "hand", [], []), out


def test_an_approver_s_late_decision_is_mended_then_reasked_then_handed(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """301: an approver reply whose DECISION: runs on after a sentence of prose, so no line opens
    with it, is a `mend` for the approver, never a `rerun` that reads the same file again."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    decision = folder / "decision.md"
    decision.write_text("Every round passed. DECISION: READY\n\nFine.\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
    assert out["problems"] == [factory.run_records.NO_DECISION]
    _ladder(root, capsys, claude, monkeypatch, "approver", decision, "All good. DECISION: READY")


def test_a_verifier_s_unread_answers_are_mended_once(tmp_path, capsys, claude, monkeypatch):
    """109 R10: a verified.md whose answers the script can't read (here in another shape) is a
    stop the run mends once, resuming the arbiter, told what the script found; a second is a
    stop like any other."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1, code="CHANGES")
    verified = folder / "reviews" / "round-1" / "verified.md"
    verified.write_text("- **KEPT:** code: C1: code fix 1\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["arbiter"]), out
    (folder / "runs").mkdir()
    (folder / "runs" / "arbiter.sessions").write_text("s-v\n", encoding="utf-8")
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "- KEPT: code: C1: code fix 1")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "arbiter", None)
    assert code == 0 and out["to"] == f".sdlc/work/{NAME}/reviews/round-1/verified.md", out
    argv = claude()[-1]["argv"]
    assert argv[-2:] == ["--resume", "s-v"] and "sdlc-factory:arbiter" in argv
    assert "code fix 1 0 times, not once" in argv[1] and "- KEPT: <role>: C<n>:" in argv[1]
    assert verified.read_text(encoding="utf-8") == "- KEPT: code: C1: code fix 1\n"
    assert _verdicts(root, capsys)["next"] == "rework"
    verified.write_text("- **KEPT:** code: C1: code fix 1\n", encoding="utf-8")
    assert _verdicts(root, capsys)["way"] == "reask"
    calls = len(claude())
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "arbiter", None)
    assert code == 1 and "mended once" in out["refusals"][0] and len(claude()) == calls


def test_a_build_mend_is_refused_when_verdicts_names_none(tmp_path, capsys, claude) -> None:
    """109 R5, the 103 case: a change at `stage: test`, its landing round's behaviour check missing
    an exit. The build loop's `mend` runs only for a role `verdicts` names in a `mend` stop, so
    nothing runs and nothing appears under `reviews/round-1/`."""
    root = _change(tmp_path, stage="test")
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    (folder / "decision.md").write_text("DECISION: READY\n\nFine.\n", encoding="utf-8")
    land = folder / "reviews" / "land-1"
    land.mkdir(parents=True)
    (land / "behaviour.md").write_text(
        "VERDICT: PASS\n\n## Evidence\n\n$ uv run pytest -q\n3 passed\n", encoding="utf-8"
    )
    before = _files(folder / "reviews" / "round-1")
    assert _verdicts(root, capsys)["next"] == "done"
    for role in ("behaviour", "builder", "code"):
        code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", role, None)
        assert code == 1 and out["refusals"] == [f"verdicts says 'done', not a mend for {role}"]
    assert not claude() and _files(folder / "reviews" / "round-1") == before


@pytest.mark.portable
def test_the_builder_s_evidence_is_mended_once_a_round(tmp_path, capsys, monkeypatch):
    """The same marker holds the evidence mend to once: a second report without it stops. The
    session is a stand-in for `_claude()`, never the `claude` fixture, whose shebang script
    Windows can't run (214)."""
    root = _change(tmp_path)
    _report(root, 1, "Built it. The gate passed.\n")
    (root / ".sdlc" / "work" / NAME / "runs").mkdir()
    (root / ".sdlc" / "work" / NAME / "runs" / "builder.sessions").write_text(
        "s-b\n", encoding="utf-8"
    )
    calls = []
    monkeypatch.setattr(
        factory,
        "_claude",
        lambda argv, cwd: calls.append(argv) or (0, ["Built again."], None, None),
    )
    assert _verdicts(root, capsys)["mend"] == ["builder"]
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    assert code == 0, out
    assert _verdicts(root, capsys)["way"] == "reask"
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    assert code == 1 and "mended once" in out["refusals"][0]
    assert len(calls) == 1 and calls[0][-2:] == ["--resume", "s-b"]


@pytest.mark.portable
def test_a_mend_records_its_step_before_its_session_runs(tmp_path, capsys, monkeypatch):
    """233: `agent --task mend` writes `runs/step.md` as `STEP: mend`, its round, role and start,
    before the session runs, the last reading's limit and reviewers kept; a mend refused writes
    nothing. `runs/stopped.md` stays `verdicts --record`'s."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _report(root, 1, "Built it. The gate passed.\n")
    (folder / "runs").mkdir()
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    last = {"next": "stop", "round": None, "limit": 3, "reviewers": ["code", "test"]}
    text = factory.step_text(last, "2020-01-01T00:00:00Z")
    (folder / factory.run_records.STEP).write_text(text, encoding="utf-8")
    seen = []

    def session(argv, cwd):
        seen.append(
            factory.run_records.read_step(
                (folder / factory.run_records.STEP).read_text(encoding="utf-8")
            )
        )
        return 0, ["Built again."], None, None

    monkeypatch.setattr(factory, "_claude", session)
    assert _verdicts(root, capsys)["mend"] == ["builder"]
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    assert code == 0, out
    [rec] = seen
    assert (rec["step"], rec["round"], rec["role"]) == ("mend", 1, "builder"), rec
    assert (rec["limit"], rec["reviewers"]) == (3, ["code", "test"])
    assert rec["since"] and rec["since"] > "2020-01-01T00:00:00Z"
    assert not (folder / factory.run_records.STOPPED).exists(), "the mend wrote no stop record"
    before = (folder / factory.run_records.STEP).read_text(encoding="utf-8")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    assert code == 1 and "mended once" in out["refusals"][0]
    assert (folder / factory.run_records.STEP).read_text(encoding="utf-8") == before and len(
        seen
    ) == 1


@pytest.mark.portable
def test_a_failed_mend_puts_the_step_record_back(tmp_path, capsys, monkeypatch):
    """233: a mend whose session fails files nothing and leaves `runs/step.md` as the last
    reading wrote it, so no card says `mending` while no session runs."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _report(root, 1, "Built it. The gate passed.\n")
    (folder / "runs").mkdir()
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    text = factory.step_text({"next": "stop", "round": None, "limit": 3}, "2020-01-01T00:00:00Z")
    (folder / factory.run_records.STEP).write_text(text, encoding="utf-8")
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    assert code == 1 and out["problem"] == "the session failed"
    assert (folder / factory.run_records.STEP).read_text(encoding="utf-8") == text
    (folder / factory.run_records.STEP).unlink()
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    assert code == 1 and not (folder / factory.run_records.STEP).exists()


def test_an_agent_out_of_turn_or_failing_files_nothing(tmp_path, capsys, claude, monkeypatch):
    root = _change(tmp_path)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "approve", None, None)
    assert code == 1 and "verdicts says 'build'" in out["refusals"][0] and not claude()
    code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
    assert code == 1, "no step out of turn"
    monkeypatch.setenv("FAKE_CLAUDE_EXIT", "1")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    folder = root / ".sdlc" / "work" / NAME
    assert code == 1 and out["exit"] == 1 and "failed" in out["problem"]
    assert not (folder / "build" / "round-1.md").exists()


def test_a_failed_build_resumes_its_session_once_for_the_report(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """643: a build session that failed and filed no report is resumed by the next `--task
    build`, told to give its report again, its clean reply filed; once a round, so a resume that
    fails too leaves the next build a fresh session."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    monkeypatch.setenv("FAKE_CLAUDE_EXIT", "1")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 1 and "--session-id" in claude()[-1]["argv"]
    failed = out["session"]

    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    argv = claude()[-1]["argv"]
    assert code == 1 and argv[-2:] == ["--resume", failed], "the failed session is resumed"
    assert "ended before its report was filed" in argv[argv.index("-p") + 1]

    monkeypatch.delenv("FAKE_CLAUDE_EXIT")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    argv = claude()[-1]["argv"]
    assert code == 0 and argv[-2] == "--session-id" and argv[-1] != failed, "resumed once a round"
    assert (folder / "build" / "round-1.md").is_file()


def test_a_failed_build_s_resume_files_its_clean_reply(tmp_path, capsys, claude, monkeypatch):
    """643: the resumed session's reply is filed as the round's report, as any build's is."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    monkeypatch.setenv("FAKE_CLAUDE_EXIT", "1")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 1
    failed = out["session"]
    monkeypatch.delenv("FAKE_CLAUDE_EXIT")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and out["session"] == failed and claude()[-1]["argv"][-2] == "--resume"
    assert "the report" in (folder / "build" / "round-1.md").read_text(encoding="utf-8")


# A spec-writer's reply as it comes: a sentence before the draft, the draft's frontmatter, a body
# holding a fenced block with its own `---` line and a longer fence nesting a shorter one, then the
# separator and the questions.
FENCED_DRAFT = """\
---
id: 008
kind: spec
---

# 008 — Reopen saved drafts · spec

## Requirements

R1. The config reads as:

```yaml
---
drafts: 30
---
```

````markdown
```sh
echo inside
```
---
````

~~~
---
~~~

R2. Nothing else.

"""
FENCED_REPLY = "Here is the draft.\n\n" + FENCED_DRAFT + "---\n\n- Resolved: none.\n- Left: none.\n"


@pytest.mark.portable
def test_split_draft_cuts_at_the_last_separator_outside_a_fence() -> None:
    """105 R2: the draft runs from the frontmatter to the last bare `---` outside a fence, whole."""
    preamble, draft, questions = factory.split_draft(FENCED_REPLY)
    assert draft == FENCED_DRAFT, "cut at a fence, or a line lost"
    assert questions == "\n- Resolved: none.\n- Left: none.\n"
    assert preamble == "Here is the draft."


@pytest.mark.portable
@pytest.mark.parametrize(
    "reply, expected",
    [
        (FENCED_DRAFT, (None, FENCED_DRAFT, None)),
        ("no frontmatter at all\n", (None, "no frontmatter at all\n", None)),
        ("---\nid: 008\n---\n\nbody\n", (None, "---\nid: 008\n---\n\nbody\n", None)),
        ("---\nid: 008\n", (None, "---\nid: 008\n", None)),
        ("Hi.\n---\nid: 008\n---\nbody\n---\nq\n", ("Hi.", "---\nid: 008\n---\nbody\n", "q\n")),
        ("---\nid: 1\n---\n```\n---\n", (None, "---\nid: 1\n---\n```\n---\n", None)),
    ],
    ids=["no-separator", "no-frontmatter", "body-only", "unclosed", "preamble", "open-fence"],
)
def test_split_draft_without_a_separator_keeps_the_whole_draft(reply, expected) -> None:
    assert factory.split_draft(reply) == expected


# The shape 240's and 246's spec-writers replied in: the draft wrapped whole in a ```markdown
# fence, the separator and the questions after the fence's closing line. 246's draft also holds
# ```bash blocks, whose bare closing lines a reader of fences alone takes as the wrapper's.
WRAPPED_DRAFT = """\
---
id: 008
kind: spec
---

# 008 — Reopen saved drafts · spec

## Requirements

R1. Nothing else.

"""
WRAPPED_QUESTIONS = "\nResolved:\n- none.\n\nLeft for you:\n- **Keep drafts?** Recommend 30 days.\n"
NESTED_DRAFT = (
    WRAPPED_DRAFT + "## Verification\n\n```bash\n./check.sh\n```\n\nHealthy: all pass.\n\n"
)


@pytest.mark.portable
@pytest.mark.parametrize(
    "draft", [WRAPPED_DRAFT, NESTED_DRAFT], ids=["240-wrapped", "246-wrapped-with-fences"]
)
def test_split_draft_reads_a_draft_wrapped_in_a_fence(draft) -> None:
    """266: a draft wrapped whole in a fence ends at the wrapper's closing line, and what follows
    the separator after it is the questions, not more draft."""
    reply = "I've drafted the spec.\n\n```markdown\n" + draft + "```\n\n---\n" + WRAPPED_QUESTIONS
    preamble, got, questions = factory.split_draft(reply)
    assert got == draft, "the wrapper's closing line, or the questions, read as the draft's"
    assert questions == WRAPPED_QUESTIONS
    assert preamble == "I've drafted the spec.\n\n```markdown"


@pytest.mark.portable
@pytest.mark.parametrize(
    "reply, expected",
    [
        (
            "~~~~\n" + NESTED_DRAFT + "~~~~\n",
            ("~~~~", NESTED_DRAFT, None),
        ),
        (
            "```markdown\n---\nid: 1\n---\nbody\n---\nq\n",
            ("```markdown", "---\nid: 1\n---\nbody\n", "q\n"),
        ),
    ],
    ids=["wrapped-no-questions", "wrapper-never-closed"],
)
def test_split_draft_wrapped_edges(reply, expected) -> None:
    """266: a wrapper with nothing after it leaves no questions; one never closed is read as if
    there were none."""
    assert factory.split_draft(reply) == expected


def test_the_spec_writer_is_told_not_to_wrap_its_draft() -> None:
    """282: a wrapped draft is one shape away from a cut one, so the spec-writer's brief says to
    return the spec and its questions unwrapped, with at most a preamble line before the spec."""
    brief = (FACTORY_PY.parent.parent / "agents" / "spec-writer.md").read_text(encoding="utf-8")
    returned = " ".join(brief.split("## What you return", 1)[1].split())
    assert "never wrap the spec, or the questions, in a code fence" in returned
    assert "nothing before its opening `---` but an optional preamble line" in returned


def test_the_spec_draft_is_written_whole_to_runs(tmp_path, capsys, claude, monkeypatch) -> None:
    """105 R1: the draft and its questions go to `runs/`, byte for byte; spec.md is untouched and
    the JSON names the files, never carrying the draft itself."""
    root = _change(tmp_path, tier=2, stage="plan")
    folder = root / ".sdlc" / "work" / NAME
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", FENCED_REPLY)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    assert code == 0, out
    assert claude()[-1]["argv"][3] == "sdlc-factory:spec-writer"
    assert out["to"] == f".sdlc/work/{NAME}/runs/spec-draft.md"
    assert out["questions"] == f".sdlc/work/{NAME}/runs/spec-questions.md"
    assert out["preamble"] == "Here is the draft." and "reply" not in out
    assert (folder / "runs" / "spec-draft.md").read_bytes() == FENCED_DRAFT.encode()
    questions = (folder / "runs" / "spec-questions.md").read_text(encoding="utf-8")
    assert questions == "\n- Resolved: none.\n- Left: none.\n"
    spec = "# 008 — spec.md\n\nWritten.\n\n## Requirements\n\nR1. It holds.\n"
    assert (folder / "spec.md").read_text() == spec, "untouched"

    # A recheck writes over both; one with no separator leaves no stale questions behind.
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "---\nid: 008\n---\n\nSecond draft.\n")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, None, True)
    assert code == 0 and out["questions"] is None and out["preamble"] is None, out
    draft = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
    assert draft == "---\nid: 008\n---\n\nSecond draft.\n"
    assert not (folder / "runs" / "spec-questions.md").exists()


def test_spec_agent_reply_previews_requirements(tmp_path, capsys, claude, monkeypatch) -> None:
    """210 R5, R12: the filed reply carries the draft's `## Requirements` as the WAIT's preview,
    nothing outside it, and writes nothing beyond the draft's own files."""
    root = _change(tmp_path, tier=2, stage="plan")
    design = "## Design\n\nOne table.\n"
    monkeypatch.setenv(
        "FAKE_CLAUDE_REPLY",
        FENCED_REPLY.replace("\nR2. Nothing else.\n", "\nR2. Nothing else.\n\n" + design),
    )
    before = _git(root, "status", "--porcelain", "--untracked-files=all")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    assert code == 0, out
    preview = out["preview"]
    assert preview.startswith("## Requirements\n\nR1. The config reads as:")
    assert preview.rstrip().endswith("R2. Nothing else.")
    assert "One table" not in preview and "# 008" not in preview and "Resolved" not in preview
    after = _git(root, "status", "--porcelain", "--untracked-files=all").splitlines()
    runs = f".sdlc/work/{NAME}/runs/"
    assert [ln for ln in after if ln not in before.splitlines() and runs not in ln] == []


def test_a_long_spec_preview_is_cut(tmp_path, capsys, claude, monkeypatch) -> None:
    """210 R4, R5: Requirements past 40 lines keep the first 40, naming the draft for the rest; a
    recheck previews its own new draft."""
    root = _change(tmp_path, tier=2, stage="plan")
    reqs = "\n".join(f"R{n}. Requirement {n}." for n in range(1, 46))
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", f"---\nid: 008\n---\n\n## Requirements\n\n{reqs}\n")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    assert code == 0, out
    lines = out["preview"].splitlines()
    assert len(lines) == factory.PREVIEW_LINES + 1
    assert lines[-1] == f"… 7 more lines in .sdlc/work/{NAME}/runs/spec-draft.md"
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "---\nid: 008\n---\n\n## Requirements\n\nR1. One.\n")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, None, True)
    assert code == 0 and out["preview"] == "## Requirements\n\nR1. One.", out


SCAFFOLD = "---\nid: 008\nkind: spec\n---\n\n# 008 — spec\n\n<requirements>\n\n<design>\n"


def _drafted(tmp_path: Path, tier: int = 2, stage: str = "plan") -> Path:
    """A change whose spec.md is the scaffold and whose spec-writer left a fenced draft."""
    root = _change(tmp_path, tier=tier, stage=stage)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "spec.md").write_text(SCAFFOLD, encoding="utf-8", newline="\n")
    (folder / "runs").mkdir()
    (folder / "runs" / "spec-draft.md").write_bytes(FENCED_DRAFT.encode())
    return root


@pytest.mark.portable
def test_write_spec_copies_the_draft_byte_for_byte(tmp_path, capsys) -> None:
    """105 R3: spec.md becomes the draft exactly, and nothing else is written."""
    root = _drafted(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    before = {p: p.read_bytes() for p in folder.rglob("*") if p.is_file() and p.name != "spec.md"}
    code, out = _run(capsys, factory.cmd_write_spec, root, "008")
    assert code == 0 and out["to"] == f".sdlc/work/{NAME}/spec.md", out
    assert (folder / "spec.md").read_bytes() == FENCED_DRAFT.encode()
    after = {p: p.read_bytes() for p in folder.rglob("*") if p.is_file() and p.name != "spec.md"}
    assert after == before, "writes nothing else"
    # A rerun is refused: spec.md is no longer the scaffold.
    code, out = _run(capsys, factory.cmd_write_spec, root, "008")
    assert code == 1 and "scaffold" in out["refusals"][0]


@pytest.mark.portable
@pytest.mark.parametrize(
    "case, why",
    [
        ("no-draft", "no runs/spec-draft.md"),
        ("tier-1", "Tier 2"),
        ("past-plan", "stage: plan"),
        ("written", "scaffold"),
    ],
)
def test_write_spec_refuses_and_writes_nothing(tmp_path, capsys, case, why) -> None:
    root = _drafted(tmp_path, tier=1 if case == "tier-1" else 2,
                    stage="design" if case == "past-plan" else "plan")  # fmt: skip
    folder = root / ".sdlc" / "work" / NAME
    if case == "no-draft":
        (folder / "runs" / "spec-draft.md").unlink()
    if case == "written":
        (folder / "spec.md").write_text("# 008 — spec\n\nA person's words.\n", encoding="utf-8")
    before = (folder / "spec.md").read_bytes()
    code, out = _run(capsys, factory.cmd_write_spec, root, "008")
    assert code == 1 and why in out["refusals"][0], out
    assert (folder / "spec.md").read_bytes() == before


@pytest.mark.portable
def test_the_scaffold_rule_is_sdlc_s_own(tmp_path: Path) -> None:
    """`write-spec` never writes over a person's text: its copy of `is_unfilled()`'s rule."""
    assert factory.PROMPT_RE.pattern == sdlc.PROMPT_RE.pattern
    assert factory.UNFILLED_THRESHOLD == sdlc.UNFILLED_THRESHOLD
    assert factory.FENCE_RE.pattern == sdlc.FENCE_RE.pattern
    fenced = "```\n<a>\n<b>\n```\n"
    spec = tmp_path / "spec.md"
    for text, scaffold in (
        (SCAFFOLD, True), ("<one>\n", False), ("plain\n", False), ("<a>\n<b>\n<c>\n", True),
        (fenced, False), (f"<c>\n{fenced}", False), (f"<c>\n{fenced}<d>\n", True),
    ):  # fmt: skip
        spec.write_text(text, encoding="utf-8", newline="\n")
        assert factory._scaffold(text) == sdlc.is_unfilled(spec) == scaffold, text


def test_a_revision_reaches_the_same_spec_writer_through_the_ledger(tmp_path, capsys, claude):
    """A person's words never go in a command line: a revision is a ticked `R<n>` line in
    `decisions.md`, read by `agent`, and the spec-writer that drafted is resumed with them; a
    recheck resumes it with fixed text. Neither is a decision the loop waits on."""
    root = _change(tmp_path, tier=2, stage="plan")
    folder = root / ".sdlc" / "work" / NAME
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, "R1")
    assert code == 1 and "R1" in out["refusals"][0], "no spec-writer yet, and no R1 line"
    _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
    session = (folder / "runs" / "spec-writer.sessions").read_text().split()
    words = 'drop R3; it\'s "out of scope" & $(nothing) runs'
    (folder / "decisions.md").write_text(
        f"# Decisions\n\n- [x] R1 (person, revise): {words}\n", encoding="utf-8"
    )
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, "R1")
    argv = claude()[-1]["argv"]
    assert code == 0 and argv[1].endswith(words) and argv[-2:] == ["--resume", session[0]]
    draft = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
    assert draft.startswith("the report"), "a revision writes over the draft"
    code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, None, True)
    assert code == 0 and claude()[-1]["argv"][1] == factory.prompt_part("spec", "recheck")
    assert factory.read_ledger(folder) == [], "a revision is no decision the loop waits on"
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None, None, True)
    assert code == 1 and "for --task spec" in out["refusals"][0]


# ---------------------------------------------------------------- what each run was for (174)


@pytest.mark.portable
def test_every_task_has_a_purpose() -> None:
    """174 R1: every task `agent` runs has a purpose, one of `PURPOSES`, in either round."""
    for task in factory.TASKS:
        for rnd, first in ((1, 1), (2, 1), (None, 1)):
            purpose = factory.purpose_of(task, "builder", rnd, first, None, [])
            assert purpose in factory.run_records.PURPOSES, (task, rnd, purpose)
    assert set(factory.run_records.WASTE) < set(factory.run_records.PURPOSES) | {
        "ejected",
        "dropped",
    }
    assert set(factory.RERUNNABLE) <= set(factory.TASKS)


@pytest.mark.portable
@pytest.mark.parametrize(
    "task, role, rnd, first, purpose",
    [
        ("spec", "spec-writer", None, 1, "spec"), ("spec", "spec-writer", 3, 1, "spec"),
        ("build", "builder", 1, 1, "build"), ("build", "builder", 2, 1, "rework"),
        ("build", "builder", 3, 3, "build"), ("build", "builder", 4, 3, "rework"),
        ("review", "code", 1, 1, "build"), ("review", "code", 2, 1, "rework"),
        ("arbitrate", "arbiter", 1, 1, "build"), ("arbitrate", "arbiter", 2, 1, "rework"),
        ("decided", "builder", 1, 1, "build"), ("decided", "builder", 2, 1, "rework"),
        ("approve", "approver", 1, 1, "build"), ("approve", "approver", 3, 1, "build"),
        ("rework", "builder", 1, 1, "rework"), ("fix", "builder", 1, 1, "gate-fix"),
        ("mend", "code", 1, 1, "mend"), ("land-mend", "arbiter", None, 1, "mend"),
        ("train-resolve", "resolver", None, 1, "land"),
        ("land-review", "code", None, 1, "land"),
        ("land-arbitrate", "arbiter", None, 1, "land"),
    ],
)  # fmt: skip
def test_purpose_by_task_and_round(task, role, rnd, first, purpose) -> None:
    """174 R2: the purpose from the task and the round, against the run's first round."""
    land = 1 if task in factory.LAND_TASKS else None
    assert factory.purpose_of(task, role, rnd, first, land, []) == purpose


@pytest.mark.portable
def test_a_second_run_of_a_step_is_a_rerun() -> None:
    """174 R3: the same step for the same role in the same round (or landing) again is a rerun,
    but a second gate fix, answer or conflict is work of its own; rows with no task never match."""
    review = {"task": "review", "role": "code", "round": 2, "purpose": "rework"}
    assert factory.purpose_of("review", "code", 2, 1, None, [review]) == "rerun"
    assert factory.purpose_of("review", "test", 2, 1, None, [review]) == "rework", "another role"
    assert factory.purpose_of("review", "code", 3, 1, None, [review]) == "rework", "another round"
    fix = {"task": "fix", "role": "builder", "round": 2}
    assert factory.purpose_of("fix", "builder", 2, 1, None, [fix]) == "gate-fix"
    land = {"task": "land-review", "role": "code", "land": 1}
    assert factory.purpose_of("land-review", "code", None, 1, 1, [land]) == "rerun"
    assert factory.purpose_of("land-review", "code", None, 1, 2, [land]) == "land"
    resolve = {"task": "train-resolve", "role": "resolver", "land": 1}
    assert factory.purpose_of("train-resolve", "resolver", None, 1, 1, [resolve]) == "land"
    old = {"role": "code", "session": "s"}
    assert factory.purpose_of("review", "code", 1, 1, None, [old]) == "build"


def test_a_row_names_its_purpose_task_and_round(tmp_path, capsys, claude, monkeypatch) -> None:
    """174 R1: every row `agent` writes names its purpose, its task and its round; a review run
    twice in a round is a rerun the second time. Still numbers and names only."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    monkeypatch.setenv("FAKE_CLAUDE_FIGURES", _figures(0.5))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    monkeypatch.setenv("FAKE_CLAUDE_REPLIES", json.dumps(["VERDICT: PASS"]))
    for _ in range(2):
        (folder / "reviews" / "round-1" / "code.md").unlink(missing_ok=True)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
        assert code == 0, out
    rows = [json.loads(x) for x in (folder / "runs" / "costs.jsonl").read_text().splitlines()]
    said = [(r["task"], r["role"], r["round"], r["purpose"]) for r in rows]
    assert said == [
        ("build", "builder", 1, "build"), ("review", "code", 1, "build"),
        ("review", "code", 1, "rerun"),
    ], said  # fmt: skip
    assert all("land" not in r for r in rows), "a loop task's row names no landing"
    assert all(isinstance(v, int | float | str) for r in rows for v in r.values()), rows


def test_a_run_with_no_figures_leaves_the_next_try_its_own_purpose(
    tmp_path, capsys, claude, monkeypatch
) -> None:
    """185 R19 (nit 2026-11-19-36): a run whose `claude` reports no figures writes no row to
    `runs/costs.jsonl`, so the next try of the same task in the same round is not a `rerun`."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    monkeypatch.setenv("FAKE_CLAUDE_FIGURES", _figures(0.5))
    assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
    monkeypatch.setenv("FAKE_CLAUDE_REPLIES", json.dumps(["VERDICT: PASS"]))
    monkeypatch.delenv("FAKE_CLAUDE_FIGURES")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 0, out
    rows = [json.loads(x) for x in (folder / "runs" / "costs.jsonl").read_text().splitlines()]
    assert [r["task"] for r in rows] == ["build"], "no figures, no row"
    (folder / "reviews" / "round-1" / "code.md").unlink()
    monkeypatch.setenv("FAKE_CLAUDE_FIGURES", _figures(0.5))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", "code", None)
    assert code == 0, out
    rows = [json.loads(x) for x in (folder / "runs" / "costs.jsonl").read_text().splitlines()]
    assert [(r["task"], r["purpose"]) for r in rows] == [("build", "build"), ("review", "build")]


@pytest.mark.parametrize(
    "argv", [["--task", "review", "--role", "verifier"], ["--task", "verify"],
             ["--task", "land-verify"]], ids=["role", "task", "land-task"],
)  # fmt: skip
def test_the_verifier_role_and_task_are_gone(tmp_path, argv) -> None:
    """187 R12: the verifier is the arbiter, with no alias: argparse refuses the old names."""
    script = [str(factory.FACTORY_SCRIPT), "agent", "008", *argv]
    env = dict(os.environ)
    code, out, err = in_process.run_main(factory, sdlc, factory.main, script, tmp_path, env)
    assert code == 2, out + err
    assert "invalid choice" in err
    assert "arbiter" in factory.ROLES and "verifier" not in factory.ROLES
    assert {"arbitrate", "land-arbitrate"} <= set(factory.TASKS)
    assert not {"verify", "land-verify"} & set(factory.TASKS)


def test_the_builder_s_resolve_task_is_gone(tmp_path) -> None:
    """780 (2026-12-31-30): every landing is a train, which resolves through `train-resolve`, so
    `agent --task resolve` is refused as an unknown task and its prompt is gone; `train-resolve`
    and the `resolve` command stay, and a past run's `resolve` row still reads as a landing's."""
    script = [str(factory.FACTORY_SCRIPT), "agent", "008", "--task", "resolve"]
    env = dict(os.environ)
    code, out, err = in_process.run_main(factory, sdlc, factory.main, script, tmp_path, env)
    assert code == 2 and "invalid choice: 'resolve'" in err, out + err
    assert "resolve" not in factory.TASKS and "train-resolve" in factory.TASKS
    assert "resolve" not in factory.PROMPT_PARTS and "resolve" not in factory.RESUMES
    assert not (factory.PROMPTS_DIR / "resolve.md").exists()
    assert "resolve" in factory.COMMANDS
    row = {"task": "resolve", "role": "builder", "land": 1, "purpose": "land"}
    assert factory.purpose_of("train-resolve", "resolver", None, 1, 1, [row]) == "land"


def test_models_verifier_is_an_unknown_role() -> None:
    """187 R16: `[models] verifier` has no shim. It warns like any unknown role, and the arbiter
    runs on `[models] arbiter` or its default, `sonnet`."""
    models, warnings = factory._models({"verifier": "opus"})
    assert any("unknown role 'verifier'" in w for w in warnings), warnings
    cfg = factory.load_config(Path("/nonexistent"))[0]
    assert factory.model_for("arbiter", {**cfg, "models": models}, 2, "full") == "sonnet"
    models, warnings = factory._models({"verifier": "opus", "arbiter": "haiku"})
    assert factory.model_for("arbiter", {**cfg, "models": models}, 2, "full") == "haiku"
    assert len(warnings) == 1


def test_the_arbiter_writes_verified_md(tmp_path, capsys, claude, monkeypatch) -> None:
    """187 R13: the arbiter runs as `sdlc-factory:arbiter` on `--task arbitrate`, and its answers
    land in the round's `verified.md`, which keeps its name."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1, code="CHANGES")
    assert _verdicts(root, capsys)["next"] == "arbitrate"
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "- KEPT: code: C1: code fix 1")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "arbitrate", None, None)
    assert code == 0 and out["to"] == f".sdlc/work/{NAME}/reviews/round-1/verified.md", out
    argv = claude()[-1]["argv"]
    assert "sdlc-factory:arbiter" in argv
    assert (folder / "runs" / "arbiter.sessions").is_file()
    text = (folder / "reviews" / "round-1" / "verified.md").read_text(encoding="utf-8")
    assert text == "- KEPT: code: C1: code fix 1\n"
    assert _verdicts(root, capsys)["next"] == "rework"


def test_an_old_verifier_mend_counts_for_its_round(tmp_path, capsys) -> None:
    """187 R14: a `verifier <n>` line in `runs/mended`, written before the rename, is the
    arbiter's mend for round n, so the run doesn't mend it a second time."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1, code="CHANGES")
    verified = folder / "reviews" / "round-1" / "verified.md"
    verified.write_text("- **KEPT:** code: C1: code fix 1\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["arbiter"]), out
    (folder / "runs").mkdir()
    (folder / "runs" / "mended").write_text("verifier 1\n", encoding="utf-8")
    assert factory.mended(folder) == {("arbiter", 1)}
    assert _verdicts(root, capsys)["way"] == "reask", "mended once already, as the verifier"
    assert factory.run_records.RENAMED == {
        "verifier": "arbiter",
        "verify": "arbitrate",
        "land-verify": "land-arbitrate",
    }


def test_an_old_verifier_session_is_resumed_as_the_arbiter(tmp_path, capsys, claude, monkeypatch):
    """187 R14: a run in flight when the plugin updated holds `runs/verifier.sessions`; a mend of
    the arbiter resumes that session rather than refusing for want of `arbiter.sessions`."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1, code="CHANGES")
    verified = folder / "reviews" / "round-1" / "verified.md"
    verified.write_text("- **KEPT:** code: C1: code fix 1\n", encoding="utf-8")
    (folder / "runs").mkdir()
    (folder / "runs" / "verifier.sessions").write_text("s-v\n", encoding="utf-8")
    monkeypatch.setenv("FAKE_CLAUDE_REPLY", "- KEPT: code: C1: code fix 1")
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "arbiter", None)
    assert code == 0, out
    argv = claude()[-1]["argv"]
    assert argv[-2:] == ["--resume", "s-v"] and "sdlc-factory:arbiter" in argv


# ---------------------------------------------------------------- an answer's round (257)


ANSWERS = (
    "# Decisions\n\n"
    "- [x] D1 (code round 1, blocking): Soft delete or hard? → decided: soft\n"
    "- [x] D2 (code round 1, blocking): Page at 50 or 100? → decided: 50\n"
)


def _answering(root: Path, monkeypatch) -> Path:
    """Round 1 reviewed and passed, two of its reviewer's decisions answered, the builder's session
    on record, and a stand-in builder that answers with a short report."""
    folder = root / ".sdlc" / "work" / NAME
    _round(root, 1)
    (folder / "decisions.md").write_text(ANSWERS, encoding="utf-8", newline="\n")
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8", newline="\n")
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Answered it."], None, None))
    return folder


def _decide(root: Path, capsys, decision: str) -> dict:
    code, out = _run(capsys, factory.cmd_agent, root, "008", "decided", None, decision)
    assert code == 0, out
    return out


@pytest.mark.portable
def test_a_decided_round_records_its_answer(tmp_path, capsys, monkeypatch) -> None:
    """257 R1: a `decided` that creates the round's report writes its answered record, vouched,
    naming the answer and the report's hash as written."""
    root = _change(tmp_path)
    folder = _answering(root, monkeypatch)
    _decide(root, capsys, "D1")
    record = folder / "build" / "round-2.answered.md"
    report = (folder / "build" / "round-2.md").read_text(encoding="utf-8")
    assert factory.read_answered(folder, 2) == {
        "decisions": ["D1"],
        "report": factory._record_digest(report),
    }
    assert record.read_text(encoding="utf-8").splitlines()[0] == "ANSWERED: D1"
    assert factory.vouched(root, folder, record)


@pytest.mark.portable
def test_a_second_answer_adds_to_the_record(tmp_path, capsys, monkeypatch) -> None:
    """257 R2: a second `decided` appending to a report only answers wrote keeps the record, both
    ids and the new report's hash, vouched again."""
    root = _change(tmp_path)
    folder = _answering(root, monkeypatch)
    _decide(root, capsys, "D1")
    _decide(root, capsys, "D2")
    report = (folder / "build" / "round-2.md").read_text(encoding="utf-8")
    assert report.count("Answered it.") == 2
    assert factory.read_answered(folder, 2) == {
        "decisions": ["D1", "D2"],
        "report": factory._record_digest(report),
    }
    assert factory.vouched(root, folder, folder / "build" / "round-2.answered.md")


@pytest.mark.portable
def test_a_decided_append_to_other_work_records_nothing(tmp_path, capsys, monkeypatch) -> None:
    """257 R2: an answer added to a round the builder's own work wrote (a rework's) writes no
    record, and neither does one added after that work changed a recorded report."""
    root = _change(tmp_path)
    folder = _answering(root, monkeypatch)
    _build_report(root, 2)
    _decide(root, capsys, "D1")
    assert not (folder / "build" / "round-2.answered.md").exists()
    # A recorded round a gate fix then added to: the next answer leaves the record as it was.
    other = _change(tmp_path / "other")
    folder = _answering(other, monkeypatch)
    _decide(other, capsys, "D1")
    record = folder / "build" / "round-2.answered.md"
    before = record.read_text(encoding="utf-8")
    report = folder / "build" / "round-2.md"
    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    _decide(other, capsys, "D2")
    assert record.read_text(encoding="utf-8") == before


def _review_prompt(root: Path, capsys, monkeypatch, role: str) -> tuple[int, dict, list]:
    """`agent --task review --role <role>` with a stand-in session that keeps its argv."""
    seen = []
    reply = "VERDICT: PASS\n"
    monkeypatch.setattr(
        factory, "_claude", lambda argv, cwd: seen.append(argv) or (0, [reply], None, None)
    )
    code, out = _run(capsys, factory.cmd_agent, root, "008", "review", role, None)
    return code, out, seen


def test_a_decided_session_record_names_its_decision(tmp_path, capsys, monkeypatch) -> None:
    """638: `agent --task decided` writes the decision it answers in its session record, where the
    board reads a builder acting on the person's answer (`run_records.read_answer()`)."""
    rows: list[dict] = []
    monkeypatch.setattr(factory, "_session_files", lambda root, folder, row: rows.append(row)
                        or (None, None))  # fmt: skip
    _answered_round(_change(tmp_path), capsys, monkeypatch)
    [row] = rows
    assert (row["task"], row.get("decided")) == ("decided", "D1"), row
    found = factory.run_records.read_answer(json.dumps(row))
    assert found is not None and found["decided"] == "D1", found


def test_a_narrowed_review_is_told_the_answer(tmp_path, capsys, monkeypatch) -> None:
    """257 R10: a narrowed round's reviewer is told the answer, the round before and the delta,
    in place of the rework's part; a round reviewed in full gets today's prompt."""
    root = _change(tmp_path)
    folder = _answered_round(root, capsys, monkeypatch, "src/b.py")
    code, out, seen = _review_prompt(root, capsys, monkeypatch, "code")
    assert code == 0, out
    prompt = seen[0][seen[0].index("-p") + 1]
    assert "Round 2's only new work is the answer to D1: soft." in prompt
    assert "since round 1, the last reviewed: src/b.py." in prompt
    assert "Reworked:" not in prompt
    # The same round with a fix added to its report is reviewed in full, as any round is.
    (folder / "reviews" / "round-2" / "code.md").unlink()
    report = folder / "build" / "round-2.md"
    report.write_text(report.read_text(encoding="utf-8") + "\nFixed it.\n", encoding="utf-8")
    code, out, seen = _review_prompt(root, capsys, monkeypatch, "code")
    assert code == 0, out
    prompt = seen[0][seen[0].index("-p") + 1]
    assert "only new work" not in prompt
    assert "Reworked: src/b.py. Kept last round: none." in prompt


def test_a_narrowed_review_refuses_security(tmp_path, capsys, monkeypatch) -> None:
    """257 R10: security isn't among a narrowed round's missing reviewers, so it is refused."""
    root = _change(tmp_path)
    _answered_round(root, capsys, monkeypatch, "src/b.py")
    code, out, seen = _review_prompt(root, capsys, monkeypatch, "security")
    assert code == 1 and seen == []
    assert "security isn't among round 2's missing reviewers" in out["refusals"][0]


@pytest.mark.portable
def test_an_answer_added_to_an_unvouched_record_records_nothing(tmp_path, capsys, monkeypatch):
    """257 R2: a record whose ledger line is gone is no record the script wrote: the next answer
    leaves it as it was, so the round reads in full."""
    root = _change(tmp_path)
    folder = _answering(root, monkeypatch)
    _decide(root, capsys, "D1")
    record = folder / "build" / "round-2.answered.md"
    before = record.read_text(encoding="utf-8")
    ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
    kept = [x for x in ledger.read_text(encoding="utf-8").splitlines() if ".answered.md" not in x]
    ledger.write_text("".join(f"{x}\n" for x in kept), encoding="utf-8")
    assert not factory.vouched(root, folder, record)
    out = _decide(root, capsys, "D2")
    assert out["answered"] is False
    assert record.read_text(encoding="utf-8") == before


# ---------------------------------------------------------------- a spent mend's way on (264)


def _spent(root: Path, case: str) -> tuple[Path, str]:
    """A round-1 run whose reply `case` names won't read, its role's one mend already used: the
    folder and the role."""
    folder = root / ".sdlc" / "work" / NAME
    if case == "builder":
        _report(root, 1, "Built it. The gate passed.\n")
    else:
        _round(root, 1, code="CHANGES" if case == "arbiter" else "PASS")
    reviews = folder / "reviews" / "round-1"
    if case == "behaviour":
        # Its session ran no command (563).
        (reviews / "behaviour.md").write_text(
            "VERDICT: PASS\n\nIt ran fine.\n", encoding="utf-8", newline="\n"
        )
        _recorded(reviews / "behaviour.md")
    elif case == "code":
        (reviews / "code.md").write_text(DISAGREEING, encoding="utf-8", newline="\n")
    elif case == "approver":
        (folder / "decision.md").write_text(
            "So:\n\nDECISION: ESCALATE\nDECISION: READY\n", encoding="utf-8", newline="\n"
        )
    elif case == "arbiter":
        (reviews / "verified.md").write_text(
            "- **KEPT:** code: C1: code fix 1\n", "utf-8", newline="\n"
        )
    (folder / "runs").mkdir(exist_ok=True)
    with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
        f.write(f"{case} 1\n")
    return folder, case


SPENT_CASES = ("builder", "behaviour", "code", "approver", "arbiter")


@pytest.mark.portable
@pytest.mark.parametrize("case", SPENT_CASES)
def test_a_spent_mend_names_reask_not_rerun(tmp_path, capsys, case) -> None:
    """264 R1: a stop whose every problem is a reply problem, its role's mend used and its reask
    left, names `reask` with that role, never `rerun`: a rerun reads the same reply again."""
    folder, role = _spent(_change(tmp_path), case)
    out = _verdicts(folder.parents[2], capsys)
    assert (out["next"], out["way"]) == ("stop", "reask"), out
    assert (out["reask"], out["mend"]) == ([role], []), out


@pytest.mark.portable
@pytest.mark.parametrize("case", SPENT_CASES)
def test_a_spent_reask_names_hand(tmp_path, capsys, case) -> None:
    """264 R3: once the role's reask for the round is used too, the way is `hand`, ship it by hand,
    never `rerun` or `reask`."""
    folder, role = _spent(_change(tmp_path), case)
    with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
        f.write(f"{role} 1 reask\n")
    out = _verdicts(folder.parents[2], capsys)
    assert (out["next"], out["way"], out["reask"], out["mend"]) == ("stop", "hand", [], []), out


@pytest.mark.portable
def test_a_mixed_stop_mends_first_then_reasks(tmp_path, capsys) -> None:
    """264 R2: with one role's mend spent and another's left, the run mends the one left first,
    then asks for the rest afresh."""
    root = _change(tmp_path)
    folder, _ = _spent(root, "code")
    reviews = folder / "reviews" / "round-1"
    (reviews / "behaviour.md").write_text("VERDICT: PASS\n\nIt ran fine.\n", encoding="utf-8")
    _recorded(reviews / "behaviour.md")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"], out["reask"]) == (
        "stop", "mend", ["behaviour"], []
    ), out  # fmt: skip
    with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
        f.write("behaviour 1\n")
    out = _verdicts(root, capsys)
    assert (out["way"], sorted(out["reask"]), out["mend"]) == (
        "reask", ["behaviour", "code"], []
    ), out  # fmt: skip


def test_a_spent_mend_beside_another_cause_stays_rerun(tmp_path, capsys) -> None:
    """264 R4: a spent builder mend beside a third red gate is `rerun`: the gate's cause has to be
    fixed whatever the builder says."""
    from factory_helpers import _fixed, _gate, _gate_config

    root = _change(tmp_path)
    _gate_config(root, "exit 3")
    _report(root, 1, "Built it. The gate passed.\n")
    for _ in range(factory.GATE_FIXES):
        _gate(root, capsys)
        _fixed(root)
    _gate(root, capsys)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "mended").write_text("builder 1\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["reask"]) == ("stop", "rerun", []), out


@pytest.mark.portable
def test_mend_and_reask_lines_are_counted_apart(tmp_path) -> None:
    """264 R7: `mended()` and `land_mended()` skip a reask's line, `reasked()` and
    `land_reasked()` read only those."""
    folder = _change(tmp_path) / ".sdlc" / "work" / NAME
    (folder / "runs").mkdir()
    lines = ["builder 1", "code 2 reask", "behaviour land-1", "arbiter land-1 reask",
             "verifier 3 reask"]  # fmt: skip
    (folder / "runs" / "mended").write_text("".join(f"{x}\n" for x in lines), encoding="utf-8")
    assert factory.mended(folder) == {("builder", 1)}
    assert factory.reasked(folder) == {("code", 2), ("arbiter", 3)}
    assert factory.landing.land_mended(folder, 1) == {"behaviour"}
    assert factory.landing.land_reasked(folder, 1) == {"arbiter"}


@pytest.mark.portable
def test_a_reask_runs_a_fresh_session_and_writes_over_the_reply(tmp_path, capsys, monkeypatch):
    """264 R5: `agent --task reask` runs the role in a fresh session, told its own task and what
    the script found; writes over the reply the mend writes, records `runs/step.md` as a mend (put
    back when the session fails), tags its cost `rerun`, writes the evidence record, appends its
    `reask` line, and never adds its session to the role's `.sessions`."""
    root = _change(tmp_path)
    folder, _ = _spent(root, "builder")
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    last = {"next": "stop", "round": None, "limit": 3, "reviewers": ["code"]}
    step = factory.step_text(last, "2020-01-01T00:00:00Z")
    (folder / factory.run_records.STEP).write_text(step, encoding="utf-8")
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "builder", None)
    assert code == 1 and (folder / factory.run_records.STEP).read_text(encoding="utf-8") == step
    assert not factory.reasked(folder), "a failed reask is still left"
    seen, calls = [], []

    def session(argv, cwd):
        calls.append(argv)
        seen.append(
            factory.run_records.read_step(
                (folder / factory.run_records.STEP).read_text(encoding="utf-8")
            )
        )
        return 0, ["Built it.\n\n## Evidence\n\n$ ./check.sh\n"], None, {"cost_usd": 0.5}, []

    monkeypatch.setattr(factory, "_claude", session)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "builder", None)
    assert code == 0 and out["to"] == f".sdlc/work/{NAME}/build/round-1.md", out
    [argv] = calls
    assert "--session-id" in argv and "--resume" not in argv and "s-b" not in argv
    prompt = argv[argv.index("-p") + 1]
    assert "in a fresh session" in prompt and "Build nothing new" in prompt, prompt
    assert "build/round-1.md" in prompt and "factory.py check" in prompt, prompt
    assert (seen[0]["step"], seen[0]["role"], seen[0]["round"]) == ("mend", "builder", 1)
    report = folder / "build" / "round-1.md"
    assert report.read_text(encoding="utf-8").startswith("Built it.\n\n## Evidence"), "written over"
    costs = (folder / factory.run_records.COSTS).read_text(encoding="utf-8")
    [row] = [json.loads(x) for x in costs.splitlines()]
    assert (row["purpose"], row["task"], row["round"]) == ("rerun", "reask", 1), row
    assert out["evidence"]["record"] == f".sdlc/work/{NAME}/build/round-1.evidence.md", out
    lines = (folder / "runs" / "mended").read_text(encoding="utf-8").splitlines()
    assert lines == ["builder 1", "builder 1 reask"]
    assert (folder / "runs" / "builder.sessions").read_text(encoding="utf-8") == "s-b\n"


@pytest.mark.portable
def test_a_reask_is_refused_out_of_turn(tmp_path, capsys, monkeypatch) -> None:
    """264 R6: no reask runs, and nothing is written, without `--role`, for a role `verdicts`
    names in no `reask` stop (a mend left, or another role), a second time in a round, or under
    autopilot."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _report(root, 1, "Built it. The gate passed.\n")
    calls = []
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: calls.append(argv) or (0, ["x"]))

    def refused(role: str | None, words: str) -> None:
        before = _files(folder)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", role, None)
        assert code == 1 and words in out["refusals"][0], out
        assert _files(folder) == before and not calls

    refused(None, "reask needs --role")
    refused("builder", "not a reask for builder")  # its mend is left
    _spent(_change(tmp_path / "spent"), "builder")
    root = tmp_path / "spent" / "repo"
    folder = root / ".sdlc" / "work" / NAME
    refused("code", "not a reask for code")
    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
    refused("builder", "autopilot never asks one")
    monkeypatch.setattr(factory, "autopilot_running", lambda r: False)
    with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
        f.write("builder 1 reask\n")
    refused("builder", "asked afresh once in round 1")


def test_start_names_a_reask_in_its_question(tmp_path, capsys) -> None:
    """264 R12: `start --for build` on a run whose reading is a `reask` stop gives `reask`, its
    round and roles, and its question and preview name each role's reask as one fresh paid
    session; a run with no such stop gains no field and asks as before."""
    root = _change(tmp_path, stage="build")
    _round(root, 1)
    code, plain = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and "reask" not in plain, plain
    folder, _ = _spent(root, "behaviour")
    (folder / "reviews" / "round-1" / "code.md").write_text(DISAGREEING, encoding="utf-8")
    with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
        f.write("code 1\n")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and out["reask"] == {"round": 1, "roles": ["behaviour", "code"]}, out
    for text in (out["question"], out["details"], out["preview"]):
        assert "the behaviour reviewer" in text and "the code reviewer" in text, text
        assert "fresh" in text and "paid" in text, text
    assert out["details"].startswith(plain["details"].split(":")[0]), out["details"]


def test_start_says_it_cannot_tell_the_shell_on_windows(tmp_path, capsys, monkeypatch) -> None:
    """330 R8: on Windows, `start --for build` warns, in one fixed line that also ends its
    preview, that it can't tell which shell a session gets; elsewhere neither says it, and the
    refusals are the same. `claude` is never run to find out."""
    root = _change(tmp_path, stage="build")
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    ran = tmp_path / "claude-ran"
    fake = bin_dir / "claude"
    fake.write_text(f"#!/bin/sh\ntouch '{ran}'\nexit 1\n", encoding="utf-8")
    fake.chmod(0o755)
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setattr(factory.sys, "platform", "darwin")
    code, plain = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and plain["preview"], plain
    assert factory.SHELL_UNKNOWN not in plain["warnings"]
    assert factory.SHELL_UNKNOWN not in plain["preview"]
    monkeypatch.setattr(factory.sys, "platform", "win32")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and out["warnings"].count(factory.SHELL_UNKNOWN) == 1, out
    assert out["preview"].splitlines()[-1] == factory.SHELL_UNKNOWN
    assert out["refusals"] == plain["refusals"]
    for words in ("Bash", "PowerShell", "paid run", "lists both", "evidence check"):
        assert words in factory.SHELL_UNKNOWN, words
    assert not ran.exists(), "start ran claude"


# ---------------------------------------------------------------- a person's direction (273)


WORDS = "keep the screen in this change, build it in mock mode"


def _direct(folder: Path, n: int, words: str = WORDS) -> None:
    """The person's direction `R<n>`, as the build skill writes it: a line added to the ledger."""
    path = folder / "decisions.md"
    text = path.read_text(encoding="utf-8") if path.is_file() else "# Decisions\n\n"
    path.write_text(
        text + f"- [x] R{n} (person, direction): {words}\n", encoding="utf-8", newline="\n"
    )


def _prompts(monkeypatch, reply: str = "Built it.\n") -> list[str]:
    """A stand-in builder session that keeps each prompt it is sent."""
    seen: list[str] = []

    def session(argv, cwd):
        seen.append(argv[argv.index("-p") + 1])
        return 0, [reply + EVIDENCE], None, None, said_calls(reply + EVIDENCE)

    monkeypatch.setattr(factory, "_claude", session)
    return seen


def _kept(root: Path, n: int) -> None:
    """Round `n` reviewed, one change asked for and kept: the next step is a rework."""
    _round(root, n, code="CHANGES")
    _verified(root, n, kept=[f"code: code fix {n}"])


@pytest.mark.portable
def test_a_direction_written_mid_run_is_in_the_next_builder_prompt(tmp_path, capsys, monkeypatch):
    """273 R2: a direction written after round 1's report reaches the round-1 rework's prompt,
    word for word, and the prompt after that one, to the same session, never repeats it."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _kept(root, 1)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    _direct(folder, 1)
    seen = _prompts(monkeypatch)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
    assert code == 0, out
    assert f"R1: {WORDS}" in seen[-1] and seen[-1].endswith(factory.check_line(folder))
    assert out["directed"] == ["R1"]
    _kept(root, 2)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
    assert code == 0, out
    assert WORDS not in seen[-1] and "directed" not in out


@pytest.mark.portable
def test_a_restarts_fresh_builder_is_told_every_direction(tmp_path, capsys, monkeypatch):
    """273 R2: a restart's fresh builder is told a direction the old session was given."""
    root = _change(tmp_path, 2, "test")
    folder = _escalated(root)
    _direct(folder, 1)
    assert factory.record_directed(root, folder, 2, ["R1"])
    _restart(root, capsys)
    seen = _prompts(monkeypatch)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0 and f"R1: {WORDS}" in seen[-1], seen
    assert factory.read_directed(folder, 4) == ["R1"]


@pytest.mark.portable
def test_a_delivered_direction_is_recorded_and_vouched(tmp_path, capsys, monkeypatch) -> None:
    """273 R3: the round the reply went to gets `build/round-<N>.directed.md`, one `DIRECTED:`
    line for each id the prompt carried, vouched; a later delivery in the round adds to it."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _kept(root, 1)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    _direct(folder, 1)
    seen = _prompts(monkeypatch)
    _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
    record = folder / "build" / "round-2.directed.md"
    assert record.read_text(encoding="utf-8") == "DIRECTED: R1\n"
    assert factory.vouched(root, folder, record)
    assert "build/round-*.directed.md" in factory.RECORD_GLOBS
    assert factory.record_directed(root, folder, 2, ["R2"])
    assert record.read_text(encoding="utf-8") == "DIRECTED: R1\nDIRECTED: R2\n"
    assert factory.vouched(root, folder, record)
    assert all("R2" not in p for p in seen), "the record names only what a prompt carried"


@pytest.mark.portable
def test_an_unvouched_directed_record_delivers_nothing(tmp_path, capsys, monkeypatch) -> None:
    """273 R3: a record written by hand is no delivery: the words are sent again."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _kept(root, 1)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    _direct(folder, 1)
    (folder / "build" / "round-1.directed.md").write_text("DIRECTED: R1\n", encoding="utf-8")
    assert _verdicts(root, capsys)["directions"] == [{"id": "R1", "words": WORDS}]
    seen = _prompts(monkeypatch)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
    assert code == 0 and WORDS in seen[-1], out


def test_the_decided_prompt_says_every_answer_stands(tmp_path, capsys, monkeypatch) -> None:
    """273 R7: a builder resumed on an answer is told every other ticked line is settled."""
    root = _change(tmp_path)
    _answering(root, monkeypatch)
    seen = _prompts(monkeypatch)
    _decide(root, capsys, "D1")
    assert "Every other ticked line in decisions.md is settled" in seen[-1]
    assert "never raise it again." in seen[-1]


def test_reviewers_arbiter_and_approver_are_told_the_directions(tmp_path, capsys, monkeypatch):
    """273 R8: a review and an arbitration of round 1 are told each direction a vouched record of
    the round names, never one still to be sent; the approver every one the run sent."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _build_report(root, 1)
    _direct(folder, 1)
    assert factory.record_directed(root, folder, 1, ["R1"])
    _review(root, 1, "code", "VERDICT: CHANGES", "code fix 1")
    later = "name the flag mock"
    _direct(folder, 2, later)
    told = f"R1: {WORDS}"

    def prompt_for(task: str, role: str | None, reply: str) -> str:
        seen: list[str] = []
        monkeypatch.setattr(
            factory, "_claude",
            lambda argv, cwd: seen.append(argv[argv.index("-p") + 1]) or (0, [reply], None, None),
        )  # fmt: skip
        code, out = _run(capsys, factory.cmd_agent, root, "008", task, role, None)
        assert code == 0, out
        return seen[-1]

    prompt = prompt_for("review", "security", "VERDICT: PASS\n")
    assert told in prompt and later not in prompt and "not a finding" in prompt
    for role in ("test", "behaviour"):
        _review(root, 1, role, "VERDICT: PASS")
    prompt = prompt_for("arbitrate", None, "- DROPPED: code: code fix 1 — not in the code\n")
    assert told in prompt and later not in prompt
    assert factory.record_directed(root, folder, 1, ["R2"])
    prompt = prompt_for("approve", None, "DECISION: READY\n")
    assert told in prompt and f"R2: {later}" in prompt


# ---------------------------------------------------------------- a mend's cause (290)


def _cited(folder: Path, rel: str, cited: str, calls: list[dict]) -> Path:
    """The reply at `rel` citing `cited` under `## Evidence`, with a vouched record of `calls`."""
    reply = folder / rel
    reply.parent.mkdir(parents=True, exist_ok=True)
    text = "VERDICT: PASS\n\nIt ran.\n" if rel.startswith("reviews/") else "Built it.\n"
    reply.write_text(f"{text}\n## Evidence\n\n$ {cited}\n", encoding="utf-8", newline="\n")
    factory.evidence.write_evidence_record(
        folder.parents[2], folder, reply, "s-test", "build", calls
    )
    return reply


def _call(command: str, exit: int | None = 0) -> dict:
    return {"command": command, "exit": exit, "why": None if exit is not None else "backgrounded",
            "output": ""}  # fmt: skip


def _stop(folder: Path, cause: str) -> tuple[str, list[str]]:
    """The role and the problems a stop of `cause` is, each made by the function that makes it."""
    root = folder.parents[2]
    report = "build/round-1.md"

    def judged(rel: str, role: str) -> list[str]:
        return factory.evidence.evidence_problems(root, folder, folder / rel, role)

    if cause == "no-evidence":
        reply = _cited(folder, report, "true", [])
        reply.write_text("Built it.\n", encoding="utf-8", newline="\n")
        return "builder", judged(report, "builder")
    if cause == "no-record":
        (folder / "build").mkdir(parents=True, exist_ok=True)
        (folder / report).write_text("Built it.\n" + EVIDENCE, encoding="utf-8", newline="\n")
        return "builder", judged(report, "builder")
    if cause == "verdict-lines":
        return "code", [factory._no_verdict(1, "code")]
    if cause == "change-lines":
        # 419 R2: a CHANGES verdict with no change to check.
        reply = folder / "reviews" / "round-1" / "code.md"
        reply.parent.mkdir(parents=True, exist_ok=True)
        reply.write_text("VERDICT: CHANGES\n\nThin.\n", encoding="utf-8", newline="\n")
        return "code", [factory.unread_problem(1, "code", "round", reply)]
    if cause == "unrun":
        # 419 R11: a reviewer whose every command was refused for the machine's room.
        return "code", [
            factory.unrun_problem("reviews/round-1/code.md", "2 of 2 commands refused for room")
        ]
    if cause == "decision-lines":
        (folder / "decision.md").write_text(
            "So:\n\nDECISION: ESCALATE\nDECISION: READY\n", "utf-8", newline="\n"
        )
        return "approver", [factory.read_decision(folder)[1]]
    if cause == "uncarried-default":
        return "approver", [factory.run_state.uncarried_text("D1", "no CONFIRM line names it")]
    if cause == "no-reason":
        (folder / "decision.md").write_text(
            "DECISION: ESCALATE\n\nIt's hard.\n", "utf-8", newline="\n"
        )
        return "approver", factory.run_state.unreasoned(folder, [], "ESCALATE")
    assert cause == "arbiter-answers", cause
    path = folder / "reviews" / "round-1" / "verified.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("- **KEPT:** code: C1: code fix 1\n", encoding="utf-8", newline="\n")
    reviews = {"code": {"verdict": "CHANGES", "changes": ["code fix 1"]}}
    return "arbiter", factory.read_verified(path, 1, reviews)[1]


# The causes only an earlier change's record holds: `copied` since 550, and since 642 every cause a
# citation's stop gave, which no stop gives now.
PAST_CAUSES = (
    "copied", "read-cited", "never-run", "no-exit", "red-run", "part-run", "refused", "hook-refused"
)  # fmt: skip


@pytest.mark.portable
@pytest.mark.parametrize(
    "cause", [c for c in factory.run_records.MEND_CAUSE_NAMES if c not in (*PAST_CAUSES, "other")]
)
def test_each_mend_cause_comes_from_its_own_stop(tmp_path, cause) -> None:
    """290 R3, R4: each problem a mend answers, made by the real function that makes it, is named
    by its own cause."""
    folder = _change(tmp_path) / ".sdlc" / "work" / NAME
    role, problems = _stop(folder, cause)
    assert problems and all(problems), (cause, problems)
    assert factory.mend_causes(role, problems) == [cause], problems


@pytest.mark.portable
def test_a_mend_cause_of_no_known_shape_is_other() -> None:
    """290 R3: a problem of no known shape is `other`, and so is a mend no problem names; the
    causes come once each, in `MEND_CAUSE_NAMES` order."""
    assert factory.mend_causes("builder", ["build/round-1.md: something new"]) == ["other"]
    assert factory.mend_causes("builder", []) == ["other"]
    assert factory.mend_causes("arbiter", []) == ["other"]
    ran = f"build/round-1.md: {factory.evidence.RAN_NOTHING}, by its evidence record, x"
    forged = "build/round-1.md: its evidence record, x, isn't one the script wrote: y"
    assert factory.mend_causes("builder", [forged, ran, forged]) == ["no-evidence", "no-record"]
    # 642: a citation's refusal, which no stop says now, is no cause of its own.
    never = "build/round-1.md: `b`: the session never ran it"
    assert factory.mend_causes("builder", [never]) == ["other"]


@pytest.mark.portable
def test_a_mend_records_its_cause_beside_its_line(tmp_path, capsys, monkeypatch) -> None:
    """290 R1, R2: a mend and a reask each append their `runs/mended` line and, just before it,
    that line with the stop's causes to `runs/mend-causes`; `runs/mended` holds no cause, and a
    failed session writes neither."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _report(root, 1, "Built it. The gate passed.\n")
    (folder / "runs").mkdir()
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    causes, mended = folder / factory.run_records.MEND_CAUSES, folder / factory.run_records.MENDED
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (1, [], "the session failed", None))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    assert code == 1 and not causes.exists() and not mended.exists(), out
    # The mend's session ran nothing: the reask's cause, not the mend's.
    again = "Built it.\n\n## Evidence\n\n$ ./check.sh\n"
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [again], None, None, []))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    assert code == 0, out
    assert causes.read_text(encoding="utf-8") == "builder 1 no-record\n"
    assert mended.read_text(encoding="utf-8") == "builder 1\n"
    assert _verdicts(root, capsys)["way"] == "reask"
    code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "builder", None)
    assert code == 0, out
    assert causes.read_text(encoding="utf-8").splitlines() == [
        "builder 1 no-record", "builder 1 reask no-evidence"
    ]  # fmt: skip
    assert mended.read_text(encoding="utf-8") == "builder 1\nbuilder 1 reask\n"
    assert not set(factory.run_records.MEND_CAUSE_NAMES) & set(
        mended.read_text(encoding="utf-8").split()
    )


def _run_headers(record: Path) -> list[list[str]]:
    """Each `## Run`'s header lines in `record`, up to its first call or its end."""
    runs: list[list[str]] = []
    for line in record.read_text(encoding="utf-8").splitlines():
        if line.startswith("## Run "):
            runs.append([])
        elif runs and line.startswith(("### Call", "The session ran no command.")):
            runs[-1].append("|")
        elif runs and line and "|" not in runs[-1]:
            runs[-1].append(line)
    return [[h for h in run if h != "|"] for run in runs]


@pytest.mark.portable
def test_a_mending_session_records_no_replaced_line(tmp_path, capsys, monkeypatch) -> None:
    """642 R6: a mend or a reask that writes over a reply, whatever its `## Evidence` held, adds
    no `Replaced:` line to its run's header: each run's header is its session and task alone."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    record = folder / "build" / "round-1.evidence.md"
    cites = "Built it.\n\n## Evidence\n\n$ ./check.sh\n$ uv run pytest -q tests/test_a.py\n"
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [cites], None, None, []))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    assert [h[1:] for h in _run_headers(record)] == [["Task: build"]]
    # The build's session ran nothing, so its report is mended, then reasked, each over a reply
    # citing two commands.
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    assert code == 0, out
    code, out = _run(capsys, factory.cmd_agent, root, "008", "reask", "builder", None)
    assert code == 0, out
    assert [h[1:] for h in _run_headers(record)] == [
        ["Task: build"], ["Task: mend"], ["Task: reask"]
    ]  # fmt: skip
    assert "Replaced:" not in record.read_text(encoding="utf-8")


@pytest.mark.portable
def test_mend_causes_decide_nothing(tmp_path, capsys) -> None:
    """290 R10: `runs/mend-causes`, garbled or not, changes no reading of the run, and only
    `agent`'s writer names it."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _report(root, 1, "Built it. The gate passed.\n")
    (folder / "runs").mkdir()
    (folder / factory.run_records.MENDED).write_text("code 1\n", encoding="utf-8")
    before = (_verdicts(root, capsys), factory.mended(folder), factory.reasked(folder))
    assert before[0]["way"] == "mend", before[0]
    (folder / factory.run_records.MEND_CAUSES).write_text(
        "builder 1\nbuilder 1 reask x\n\0 ,,\n", "utf-8"
    )
    after = (_verdicts(root, capsys), factory.mended(folder), factory.reasked(folder))
    assert after == before
    named = re.compile(r"\bMEND_CAUSES\b")
    source = FACTORY_PY.read_text(encoding="utf-8")
    assert len(named.findall(source)) == 1, "agent's writer: its definition is run_records'"
    writer = source[source.index("def cmd_agent(") :]
    assert named.search(writer[: writer.index("\ndef ")]), "the writer is agent's"
    for path in FACTORY_PY.parent.glob("*.py"):
        if path != FACTORY_PY:
            assert not named.search(path.read_text(encoding="utf-8")), path.name


# ---------------------------------------------------------------- 642: no citation's records


@pytest.mark.portable
def test_a_ran_nothing_mend_writes_no_citation_record(tmp_path, capsys, monkeypatch) -> None:
    """642 R6, R7: a builder mend answering a report whose session ran nothing, the report citing
    a command no call ran, writes `no-evidence` alone to `runs/mend-causes`, no
    `runs/never-ran.jsonl`, and no `Replaced:` line in its run of the record."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _report(root, 1, "Built it.\n\n## Evidence\n\n$ uv run pytest -q tests/test_a.py\n")
    reply = folder / "build" / "round-1.md"
    factory.evidence.write_evidence_record(root, folder, reply, "s-b", "build", [])
    (folder / "runs").mkdir()
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    out = _verdicts(root, capsys)
    assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["builder"]), out
    again = "Built it.\n\n## Evidence\n\nThe suite passed.\n"
    ran = [{"command": "uv run pytest -q", "exit": 0, "why": None, "output": "3 passed"}]
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, [again], None, None, ran))
    code, out = _run(capsys, factory.cmd_agent, root, "008", "mend", "builder", None)
    assert code == 0, out
    causes = (folder / factory.run_records.MEND_CAUSES).read_text(encoding="utf-8")
    assert causes == "builder 1 no-evidence\n", causes
    assert not (folder / factory.run_records.NEVER_RAN).exists()
    record = factory.evidence.evidence_record(folder, reply)
    assert [h[1:] for h in _run_headers(record)] == [["Task: build"], ["Task: mend"]]
    assert "Replaced:" not in record.read_text(encoding="utf-8")
    assert _verdicts(root, capsys)["mend"] == []


# ---------------------------------------------------------------- 490: the never-ran record


@pytest.mark.portable
def test_the_never_ran_record_decides_nothing(tmp_path, capsys) -> None:
    """490 R4: `runs/never-ran.jsonl`, absent, garbled or present, changes no reading of the run
    (`verdicts`, `land-verdicts`, `status --json`, the board). Since 642 nothing in the factory
    names it, so nothing writes it; in core, only the retrospective's reader of past records."""
    import argparse

    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _report(root, 1, "Built it. The gate passed.\n")
    (folder / "runs").mkdir()
    (folder / factory.run_records.MENDED).write_text("code 1\n", encoding="utf-8")
    board = sdlc._load_board()

    def steady(value):
        """`value` with its clock (`now`, every `*_ago`) left out, at any depth."""
        if isinstance(value, dict):
            return {k: steady(v) for k, v in value.items() if k != "now" and not k.endswith("_ago")}
        return [steady(v) for v in value] if isinstance(value, list) else value

    def readings() -> tuple:
        status = sdlc.cli_status(root, root, argparse.Namespace(json=True, all=False))
        said = json.loads(capsys.readouterr().out)
        mine = {c["change"]: c for c in said["changes"]}[NAME]
        # The card's `files` lists every file in the folder, whatever it holds: no reading of it.
        # Its clock (`now`, its ages) ticks between readings.
        cards = {c["change"]: c for c in board.state(root)["changes"]}[NAME]
        cards = steady({k: v for k, v in cards.items() if k != "files"})
        return (
            _verdicts(root, capsys), _run(capsys, factory.landing.cmd_land_verdicts, root, "008"),
            status, steady(mine), cards, factory.mended(folder), factory.reasked(folder),
        )  # fmt: skip

    before = readings()
    assert before[0]["way"] == "mend", before[0]
    path = folder / factory.run_records.NEVER_RAN
    for text in ('{"mend": "code 1", "shape": "pipe"}\n', "\0 not json {\n", ""):
        path.write_text(text, encoding="utf-8")
        assert readings() == before, text
    named = re.compile(r"\bNEVER_RAN\b")
    for path in FACTORY_PY.parent.glob("*.py"):
        text = path.read_text(encoding="utf-8")
        assert not named.search(text) and "never-ran.jsonl" not in text, path.name
    scripts = FACTORY_PY.parents[3] / "scripts"
    for path in scripts.rglob("*.py"):
        text = path.read_text(encoding="utf-8")
        assert "never-ran.jsonl" not in text or path.name == "run_records.py", path.name
        if path.name != "run_records.py":
            assert not named.search(text), path.name
    records = (scripts / "run_records.py").read_text(encoding="utf-8")
    reader = records[records.index("def _never_ran(") :]
    assert len(named.findall(records)) == 2, "its definition and the retrospective's reader"
    assert named.search(reader[: reader.index("\ndef ")]), "read by _never_ran alone"
    counts = records[records.index("def autonomy_counts(") :]
    assert "_never_ran(show" in counts[: counts.index("\ndef ")], "for autonomy_counts"


@pytest.mark.portable
def test_an_agent_session_is_marked_and_tell_refuses_inside_one(tmp_path, capsys, monkeypatch):
    """378 R4: every `claude` session `_claude()` starts is given `AGENT_SESSION_ENV`, and an
    agent's own commands keep it (`_run_unheld()`, as `command-run` runs them); `tell` run with it
    set refuses, writing nothing and keeping the words file."""
    seen = []

    def run(argv, *args, **kwargs):
        seen.append(kwargs.get("env") or {})
        return _Done(_event("result", "Built it."))

    monkeypatch.delenv(factory.AGENT_SESSION_ENV, raising=False)
    monkeypatch.setattr(factory.subprocess, "run", run)
    monkeypatch.setattr(
        factory, "_session", lambda argv, cwd, share, told: (run(argv, env=told), None)
    )
    factory._claude(["claude"], tmp_path)
    assert seen[-1].get(factory.AGENT_SESSION_ENV), seen[-1].keys()
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    factory._run_unheld("true")
    assert seen[-1].get(factory.AGENT_SESSION_ENV) == "1"
    monkeypatch.undo()
    root = _change(tmp_path / "x", stage="build")
    folder = root / ".sdlc" / "work" / NAME
    words = folder / "runs" / "tell.md"
    words.parent.mkdir(parents=True)
    words.write_text("Keep the screen.\n", encoding="utf-8")
    monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
    code, out = _run(capsys, factory.cmd_tell, root, "008", "direction")
    assert code == 1 and "agent" in out["refusals"][0], out
    assert words.exists() and not (folder / "decisions.md").exists()


def test_the_shell_note_follows_the_cut_of_a_long_upgraded_preview() -> None:
    """378 R19 (nit 2026-12-10-14): an upgraded `start` whose spec runs past `PREVIEW_LINES` is
    cut, and the shell note is still the preview's last line, after the cut's closing line."""
    start = {
        "light": {"rounds": 1, "reviewers": ["code"]}, "rounds": 3, "reviewers": ["code", "test"],
        "max_runs": 12, "models_at": {"full": {"builder": "opus"}, "light": {"builder": "sonnet"}},
        "upgraded": {"round": 2, "decision": "D1", "answer": "upgrade to Tier 2"},
    }  # fmt: skip
    spec = "\n".join(f"R{n}. It holds {n}." for n in range(1, factory.PREVIEW_LINES + 10))
    text = factory.build_preview(start, "./check.sh", spec, note=factory.SHELL_UNKNOWN)
    lines = text.splitlines()
    assert lines[-1] == factory.SHELL_UNKNOWN, lines[-3:]
    assert len(lines) == factory.PREVIEW_LINES + 2, "the cut, its closing line, then the note"
    assert f"R{factory.PREVIEW_LINES + 9}." not in text, "the spec's tail is past the cut"


# ---------------------------------------------------------------- the builder's panel (569)

SKIPS = (
    "Built it.\n\n- SKIP REVIEW: behaviour: only README prose changed\n"
    "- SKIP REVIEW: `test` — no requirement's test changed\n"
)


@pytest.mark.portable
def test_the_build_task_records_its_report_s_skips_vouched(tmp_path, capsys, monkeypatch):
    """569 R2: `agent --task build` writes `build/round-1.panel.md` beside the report it files,
    vouched, holding the skips as `skipped_reviews()` read them; a report with none records
    `SKIP: none`, and one that doesn't read records `UNREAD:`."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _prompts(monkeypatch, SKIPS)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    record = folder / "build" / "round-1.panel.md"
    assert record.read_text(encoding="utf-8") == (
        "SKIP: behaviour: only README prose changed\nSKIP: test: no requirement's test changed\n"
    )
    assert factory.vouched(root, folder, record), "the record is the script's, vouched"
    for reply, want in (
        ("Built it.\n", "SKIP: none\n"),
        ("Built it.\n- SKIP REVIEW: behaviour\n", "UNREAD: `- SKIP REVIEW: behaviour`: no reason"),
    ):
        (folder / "build" / "round-1.md").unlink()
        _prompts(monkeypatch, reply)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        assert record.read_text(encoding="utf-8").startswith(want), reply
        assert factory.vouched(root, folder, record), reply


@pytest.mark.portable
def test_a_rework_s_skip_lines_write_no_panel_record(tmp_path, capsys, monkeypatch):
    """569 R2, R7: only the build task writes a panel record; a rework's report with skip lines
    leaves round 1's record as it was and writes none for round 2."""
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    _prompts(monkeypatch, "Built it.\n")
    assert _run(capsys, factory.cmd_agent, root, "008", "build", None, None)[0] == 0
    first = (folder / "build" / "round-1.panel.md").read_text(encoding="utf-8")
    _kept(root, 1)
    _prompts(monkeypatch, SKIPS)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "rework", None, None)
    assert code == 0 and out["to"].endswith("build/round-2.md"), out
    assert not (folder / "build" / "round-2.panel.md").exists()
    assert (folder / "build" / "round-1.panel.md").read_text(encoding="utf-8") == first


# ---------------------------------------------------------------- 660: a builder's own report

OWN_REPORT = (
    "Patched the flag.\n\n- BUILT: D1: paged at 100\n- BUILT: D2: logged it\n\n"
    "## Evidence\n\n`uv run pytest -q tests/test_drafts.py`: 3 passed.\n"
)


def _patch_open(tmp_path: Path, capsys) -> tuple[Path, Path]:
    """Change 008 at `stage: test` with patch round 1 open on D1 and D2, the builder at `build`."""
    import test_patch_round as patches

    ledger = patches.LEDGER + "- [x] D2 (test round 1, default): Log it? → decided: yes\n"
    root = patches._ready(tmp_path, ledger)
    assert patches._patch(root, capsys)[0] == 0
    folder = patches._folder(root)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    return root, folder


def _writes(monkeypatch, target: Path, text: str | None, replies: list[str], add: bool = False):
    """A session that writes `text` to `target` itself (added after what it held, with `add`),
    then replies `replies`, as `_claude()` gives them."""

    def session(argv, cwd):
        if text is not None:
            before = target.read_text(encoding="utf-8") if add and target.exists() else ""
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(before + text, encoding="utf-8", newline="\n")
        return 0, replies, None, None

    monkeypatch.setattr(factory, "_claude", session)


def test_a_builder_s_own_report_is_never_filed_over(tmp_path, capsys, monkeypatch, as_the_person):
    """660 R1, #658: a patch builder that writes `build/patch-1.md` itself and ends on a message
    pointing at it, or on a bullet summary naming evidence with no `## Evidence` heading, has its
    own report filed, both `BUILT` lines and the Evidence kept, never the closing message."""
    for i, closing in enumerate((
        "Report written to build/patch-1.md.",
        "- Patched the flag\n- Built D1 and D2\n- evidence: the tests passed",
    )):  # fmt: skip
        root, folder = _patch_open(tmp_path / str(i), capsys)
        target = factory.patch_path(folder, 1, "report")
        _writes(monkeypatch, target, OWN_REPORT, ["Reading the ask.", closing])
        code, out = _run(capsys, factory.cmd_agent, root, "008", "patch", "builder", None)
        assert code == 0, out
        filed = target.read_text(encoding="utf-8")
        assert "- BUILT: D1: paged at 100" in filed and "- BUILT: D2: logged it" in filed, filed
        assert "## Evidence" in filed and closing not in filed, filed
        assert out["own_report"] is True, out


def test_an_appended_report_the_builder_wrote_is_filed_once(
    tmp_path, capsys, monkeypatch, as_the_person
) -> None:
    """660 R2: a `patch-fix` session that adds its own report after the text the target held as
    it started has it filed once, after that text, never repeated, the closing message never
    added."""
    root, folder = _patch_open(tmp_path, capsys)
    target = factory.patch_path(folder, 1, "report")
    earlier = "Patched.\n- BUILT: D1: paged\n- BUILT: D2: logged\n\n## Evidence\n\nRan it.\n"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(earlier, encoding="utf-8")
    monkeypatch.setattr(
        factory.patch_round, "patch_verdicts",
        lambda root, folder, cfg: {"next": "fix", "recorded": False, "round": 1, "train": False,
                                   "missing": [], "mend": [], "problems": []},
    )  # fmt: skip
    added = "\nFixed the red gate.\n\n## Evidence\n\n`./check.sh`: green.\n"
    _writes(monkeypatch, target, added, ["Done: see build/patch-1.md."], add=True)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "patch-fix", "builder", None)
    assert code == 0, out
    filed = target.read_text(encoding="utf-8")
    assert filed.startswith(earlier) and filed.count("Fixed the red gate.") == 1, filed
    assert "Done: see" not in filed and out["own_report"] is True, filed


def test_the_session_s_write_is_kept_only_when_no_reply_holds_evidence(
    tmp_path, capsys, monkeypatch, as_the_person
) -> None:
    """660 R3: a reply holding `## Evidence` beats the file; a target the session didn't change,
    or one it wrote without `## Evidence`, files the last reply; a reviewer's target is never read
    this way."""
    root, folder = _patch_open(tmp_path, capsys)
    target = factory.patch_path(folder, 1, "report")
    said = "Patched it.\n- BUILT: D1: x\n- BUILT: D2: y\n\n## Evidence\n\nRan it.\n"
    cases = (
        (OWN_REPORT, [said, "Done."], said),  # a reply holding evidence wins
        (None, ["Done."], "Done.\n"),  # the session wrote nothing
        ("Notes, no evidence.\n", ["Done."], "Done.\n"),  # written without `## Evidence`
    )
    for text, replies, want in cases:
        target.unlink(missing_ok=True)
        _writes(monkeypatch, target, text, replies)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "patch", "builder", None)
        assert code == 0, out
        assert target.read_text(encoding="utf-8") == want, (text, replies)
        assert not out.get("own_report"), out
    # Bytes as the session found them are no write of its own, even holding `## Evidence`.
    target.write_text(OWN_REPORT, encoding="utf-8")
    _writes(monkeypatch, target, None, ["Done."])
    assert factory.own_report(OWN_REPORT.encode(), target, False, "builder", "patch") is None
    # A reviewer's target is never read this way, whatever it holds.
    target.write_text("VERDICT: PASS\n\nIt holds.\n", encoding="utf-8")
    assert factory.own_report(None, target, False, "code", "patch-review") is None
    target.write_text(OWN_REPORT, encoding="utf-8")
    assert factory.own_report(None, target, False, "builder", "patch") == OWN_REPORT


def test_a_kept_report_is_redacted_as_a_reply_is(tmp_path, capsys, monkeypatch, as_the_person):
    """660 R4: a kept write passes `_own_folder()`, `_placeholders()` and `_host_redacted()` as a
    reply does, and `agent` says it was the session's own (`own_report`)."""
    root, folder = _patch_open(tmp_path, capsys)
    target = factory.patch_path(folder, 1, "report")
    bare = ".sdlc/" + "work/" + NAME.split("-")[0]  # the scan refuses a bare number written out
    machine = f"Ran it in {root}/src and read {bare} for it.\n\n"
    _writes(monkeypatch, target, machine + OWN_REPORT, ["See the report."])
    code, out = _run(capsys, factory.cmd_agent, root, "008", "patch", "builder", None)
    assert code == 0 and out["own_report"] is True, out
    filed = target.read_text(encoding="utf-8")
    assert str(root) not in filed and f"{factory.run_records.CLONE_MARK}/src" in filed, filed
    assert f".sdlc/work/{NAME} for it" in filed, filed
