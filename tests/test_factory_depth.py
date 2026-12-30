"""A run's depth, set by risk, the evidence a builder report and a behaviour check owe, the copies
of `sdlc`'s rules the factory keeps (`cases_failures()` now in `landing.py`), the build gate's
question and its preview (210), and the docs round (271).

`factory.py` is loaded by path, once, in `factory_helpers.py`, with `landing.py` and
`run_state.py` reached through it. A test that needs a repo builds a scratch one on a change
branch with its folder, as `/sdlc:intent` leaves one; the rest read a function or a prompt alone.
No agent runs: an answer round's `agent` call gets a stand-in `_claude()`. Read against the code
it loads by 339, and again by 502.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from factory_helpers import (
    EVIDENCE,
    FULL,
    LISTED,
    NAME,
    RECONSIDERED,
    ROOT,
    _answered_round,
    _build_report,
    _change,
    _commit_on_main,
    _escalated,
    _git,
    _on_base,
    _on_main,
    _recorded,
    _report,
    _review,
    _round,
    _run,
    _tier1_run,
    _touch,
    _upgraded,
    _verdicts,
    _verified,
    factory,
    said_calls,
    sdlc,
)

# ---------------------------------------------------------------- depth set by risk


def test_with_no_sensitive_list_every_run_is_full(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _touch(root, "src/a.py")
    _build_report(root, 1)
    out = _verdicts(root, capsys)
    assert (out["depth"], out["missing"], out["limit"]) == ("full", [*FULL, "docs"], 3)


def test_a_diff_touching_no_sensitive_path_runs_light(tmp_path, capsys) -> None:
    root = _change(tmp_path, 1, config=LISTED)
    _touch(root, "src/a.py")
    _build_report(root, 1)
    out = _verdicts(root, capsys)
    light = ["code", "behaviour", "docs"]
    assert (out["depth"], out["missing"], out["limit"]) == ("light", light, 2)
    for role in light:
        _review(root, 1, role, "VERDICT: PASS")
    assert _verdicts(root, capsys)["next"] == "approve", "light's reviewers complete the round"


def test_a_sensitive_path_deepens_the_run_and_it_never_lightens(tmp_path, capsys) -> None:
    root = _change(tmp_path, config=LISTED)
    _touch(root, "src/a.py")
    _build_report(root, 1)
    _review(root, 1, "code", "VERDICT: CHANGES", "src/a.py:1: move it")
    _verified(root, 1, kept=["code: src/a.py:1: move it"])
    _touch(root, "src/secret/key.py")
    _build_report(root, 2)
    out = _verdicts(root, capsys)
    assert (out["depth"], out["sensitive"]) == ("full", ["src/secret/key.py"])
    assert out["missing"] == [*FULL, "docs"] and out["limit"] == 3
    for role in ("code", "security", "test"):
        _review(root, 2, role, "VERDICT: PASS")
    (root / "src" / "secret" / "key.py").unlink()
    out = _verdicts(root, capsys)
    assert out["depth"] == "full" and "never lightens" in out["why"]


def test_the_sensitive_list_is_the_base_branch_s_not_the_change_s(tmp_path, capsys) -> None:
    root = _change(tmp_path, config=LISTED)
    (root / ".sdlc" / "config.toml").write_text('[review]\nsensitive = ["src/"]\n')
    _touch(root, "src/a.py")
    _build_report(root, 1)
    assert _verdicts(root, capsys)["depth"] == "light", "editing the list here changes nothing"


def test_the_landing_code_is_reviewed_in_depth(tmp_path, capsys) -> None:
    """153 R10: this repo's own `[review] sensitive` names `closing.py`, `landing.py`,
    `autopilot.py`, (500 R9) `train.py`, (690) `land_release.py` and `land_record.py`, and (726)
    `land_change.py`, so a diff touching any of them runs full depth, while one elsewhere in
    `sdlc.py` or `factory.py` stays light; and ship's `risk_paths()` names the same modules and
    not the scripts."""
    import tomllib

    listed = tomllib.loads((ROOT / ".sdlc" / "config.toml").read_text(encoding="utf-8"))
    sensitive = listed["review"]["sensitive"]
    config = "[review]\nsensitive = " + json.dumps(sensitive) + "\n"
    modules = [
        "scripts/closing.py",
        "scripts/land_change.py",
        "scripts/land_release.py",
        "scripts/land_record.py",
        "plugins/factory/scripts/landing.py",
        "plugins/factory/scripts/autopilot.py",
        "plugins/factory/scripts/train.py",
    ]
    scripts = ["scripts/sdlc.py", "plugins/factory/scripts/factory.py"]
    for path in (*modules, *scripts):
        assert (ROOT / path).exists(), path
    for n, path in enumerate(modules):
        root = _change(tmp_path / f"module-{n}", config=config)
        _touch(root, path)
        _build_report(root, 1)
        out = _verdicts(root, capsys)
        assert out["depth"] == "full" and path in out["sensitive"], (path, out)
    for n, path in enumerate(scripts):
        root = _change(tmp_path / f"script-{n}", config=config)
        _touch(root, path)
        _build_report(root, 1)
        out = _verdicts(root, capsys)
        assert out["depth"] == "light" and not out["sensitive"], (path, out)
    risky = sdlc.risk_paths([*modules, *scripts], sensitive)
    assert risky == modules, risky


def test_the_gate_itself_is_reviewed_in_depth() -> None:
    """398: this repo's own `[review] sensitive` names `check.sh`, the gate every build round and
    landing runs, so a diff that loosens it is reviewed at full depth."""
    import tomllib

    listed = tomllib.loads((ROOT / ".sdlc" / "config.toml").read_text(encoding="utf-8"))
    sensitive = listed["review"]["sensitive"]
    assert (ROOT / "check.sh").exists()
    assert sdlc.risk_paths(["check.sh"], sensitive) == ["check.sh"], sensitive


def _light_round(tmp_path: Path, tier: object, factory_toml: str | None = None) -> Path:
    """A change at `tier` whose first build touches no sensitive path, with no review yet."""
    root = _change(tmp_path, tier, "build", config=LISTED)
    if factory_toml is not None:
        (root / ".sdlc" / "factory.toml").write_text(factory_toml, encoding="utf-8")
    _touch(root, "src/a.py")
    _build_report(root, 1)
    return root


def test_a_light_round_expects_the_same_panel_at_every_tier(tmp_path, capsys) -> None:
    """R1, R2, R3, R7, and 651 R9: a light round at Tier 2, Tier 1, or a tier that won't read
    expects `code` and `behaviour`; `start` names the same list for the run's one question."""
    both = ["code", "behaviour"]
    for tier, want in ((2, both), (1, both), ("", both)):
        root = _light_round(tmp_path / f"tier-{tier or 'none'}", tier)
        out = _verdicts(root, capsys)
        assert (out["depth"], out["missing"], out["limit"]) == ("light", [*want, "docs"], 2), tier
        _, start = _run(capsys, factory.cmd_start, root, "008", "build")
        assert start["light"]["reviewers"] == want and start["light"]["chosen"] is False, tier
    root = tmp_path / "tier-2" / "repo"
    _review(root, 1, "code", "VERDICT: PASS")
    _review(root, 1, "behaviour", "VERDICT: PASS")
    _review(root, 1, "docs", "VERDICT: PASS")
    out = _verdicts(root, capsys)
    assert _verdicts(root, capsys)["next"] == "approve", "no test reviewer is expected"


def test_a_set_light_list_is_kept_at_either_tier(tmp_path, capsys) -> None:
    """R4, R5: a host's own `[light] reviewers` is used as set, and the default adds
    `behaviour` only when the full depth runs it."""
    root = _light_round(tmp_path / "set", 2)
    _on_base(root, '[light]\nreviewers = ["code"]\n')
    assert _verdicts(root, capsys)["missing"] == ["code", "docs"], "a list set by hand is kept"
    cfg = factory.load_config(root)[0]
    assert cfg["light"]["chosen"] is True
    assert factory.light_reviewers(cfg, 2) == factory.light_reviewers(cfg, 1) == ["code"]
    root = _light_round(tmp_path / "no-test", 2)
    _on_base(root, 'reviewers = ["code", "security"]\n')
    assert _verdicts(root, capsys)["missing"] == ["code", "docs"], "never one the full depth lacks"


def test_a_light_round_includes_the_behaviour_reviewer(tmp_path, capsys) -> None:
    """136 R1: unset, `[light]` runs `behaviour` beside `code` at either tier, as the landing's
    own first check does, so a Tier 1 light round isn't complete without it."""
    root = _light_round(tmp_path, 1)
    cfg = factory.load_config(root)[0]
    assert factory.light_reviewers(cfg, 1) == ["code", "behaviour"]
    assert factory.light_reviewers(cfg, 2) == ["code", "behaviour"], "no test at Tier 2 (651)"
    _review(root, 1, "code", "VERDICT: PASS")
    _review(root, 1, "docs", "VERDICT: PASS")
    out = _verdicts(root, capsys)
    assert (out["next"], out["missing"]) == ("review", ["behaviour"]), "code alone is incomplete"
    _review(root, 1, "behaviour", "VERDICT: PASS")
    assert _verdicts(root, capsys)["next"] == "approve"


def test_the_behaviour_reviewer_never_deepens_a_light_run(tmp_path, capsys) -> None:
    """136 R1: a light round holding `behaviour` keeps a Tier 1 run light into its next round."""
    root = _light_round(tmp_path, 1)
    for role in ("code", "behaviour"):
        _review(root, 1, role, "VERDICT: CHANGES", f"src/a.py:1: {role} fix")
    _verified(root, 1, kept=["code: src/a.py:1: code fix", "behaviour: src/a.py:1: behaviour fix"])
    _build_report(root, 2)
    out = _verdicts(root, capsys)
    want = ["code", "behaviour", "docs"]
    assert (out["depth"], out["missing"], out["limit"]) == ("light", want, 2)


def test_readme_names_the_light_reviewers_and_models() -> None:
    """136 R6: the README's rule for a light run says the reviewers `light_reviewers()` gives, the
    same at either tier (651 R9), and the model `model_for()` gives each scaled reviewer, and gives
    its reasons."""
    text = " ".join((ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").split())
    cfg = factory.load_config(Path("/nonexistent"))[0]
    light = factory._listed(factory.light_reviewers(cfg, 1))
    assert light == factory._listed(factory.light_reviewers(cfg, 2)), "the same at either tier"
    assert f"a light round runs the {light} reviewers" in text, light
    models = {
        factory.model_for(r, cfg, tier, level)
        for r in factory.SCALED
        for tier in (1, 2)
        for level in ("light", "full")
    }
    assert len(models) == 1, models
    (model,) = models
    assert f"Each reviewer runs on {model} at either depth and tier" in text, model
    assert f"Every scaled reviewer runs on {model}**" in text
    # The table under "Why these defaults" (changes 124, 125, 129 and 131) is history, not a rule:
    # no test can read it, so it is checked by hand against each change's `Close` commit.
    assert "### Why these defaults" in text and "Landing catches: k of n" in text


def test_a_host_s_own_depth_and_models_are_kept(tmp_path, capsys) -> None:
    """136 R9: a host that set `rounds`, `[light]` and `[models]` gets what it set from `start`:
    no default this change moved reaches it, at either tier."""
    own = (
        'reviewers = ["code", "security", "test", "behaviour"]\nrounds = 4\n'
        '[light]\nreviewers = ["code"]\nrounds = 1\n'
        '[models]\ncode = "haiku"\nbehaviour = "haiku"\ntest = "opus"\n'
    )
    for tier in (1, 2):
        root = _light_round(tmp_path / f"tier-{tier}", tier, own)
        _on_base(root, own)
        _, out = _run(capsys, factory.cmd_start, root, "008", "build")
        assert (out["reviewers"], out["rounds"]) == (FULL, 4), tier
        assert out["light"] == {
            "reviewers": ["code"], "rounds": 1, "chosen": True, "skippable": []
        }, tier  # fmt: skip
        for level in ("light", "full"):
            models = out["models_at"][level]
            assert (models["code"], models["behaviour"], models["test"]) == (
                "haiku", "haiku", "opus"), (tier, level)  # fmt: skip
        assert out["max_runs"] == 2 + 4 * (4 + 1 + 2 + 2), tier
        assert _verdicts(root, capsys)["missing"] == ["code", "docs"], tier


def test_the_landing_review_judges_a_tier_2_light_run_with_its_light_panel(tmp_path, capsys):
    """R8: after a resolved conflict, the landing review asks for the same tier's reviewers."""
    root = _light_round(tmp_path, 2)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "reviews" / "land-1").mkdir(parents=True)
    (folder / "runs").mkdir()
    (folder / "runs" / "land-resolved").write_text("", encoding="utf-8")
    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
    assert out["missing"] == ["code", "behaviour", "docs"], out


def test_a_builder_report_without_its_record_stops_the_run(tmp_path, capsys) -> None:
    """280: a builder report with no evidence record stops the run naming the record, whatever
    exits it types."""
    root = _change(tmp_path)
    _report(root, 1, "Built.\n\n## Evidence\n\n$ ./check.sh\n12 passed\nexit: 0\n")
    out = _verdicts(root, capsys)
    assert out["next"] == "stop"
    assert (
        "build/round-1.md: it has no evidence record, build/round-1.evidence.md: no command it "
        "cites can be checked" in out["problems"]
    ), out["problems"]


FACTORY = ROOT / "plugins" / "factory"
# The wordings that told an agent a read may leave its `exit:` off (bug 2026-11-21-35).
EXEMPTIONS = ("owes no `exit:`", "owe no `exit:`", "unless it is a read", "needs no `exit:`")


@pytest.mark.portable
def test_no_agent_prompt_lets_a_read_leave_its_exit_off() -> None:
    """215, 244 R12: no prompt, the mend's included, says a read may leave its `exit:` off; each
    agent whose reply ends with `## Evidence`, and the mend, asks for that section, the script
    reading each exit from the session, and the gate record is named in prose (290). Every such
    section is prose, with no citation syntax (563, 642)."""
    prompts = sorted((FACTORY / "agents").glob("*.md")) + [FACTORY / "prompts" / "mend.md"]
    owing = []
    for path in prompts:
        text = " ".join(path.read_text(encoding="utf-8").split())
        for said in EXEMPTIONS:
            assert said not in text, f"{path.name} says {said!r}"
        if "with `## Evidence`" in text:
            owing.append(path.name)
    assert owing == ["builder.md", "resolver.md", "reviewer-behaviour.md"], owing
    for name in owing[:2]:
        text = " ".join((FACTORY / "agents" / name).read_text("utf-8").split())
        assert "$ <command>" not in text and "in prose" in text, name
    behaviour = " ".join((FACTORY / "agents" / "reviewer-behaviour.md").read_text("utf-8").split())
    assert "$ <command>" not in behaviour and "in prose" in behaviour
    # 290 R9: the gate record is named in prose alone, never a `cat` to cite (2026-12-07-5).
    assert "cat .sdlc/work" not in behaviour
    after = behaviour[behaviour.index("gate.md") :]
    assert "in a shell" not in after.split("Other builds share")[0], after
    assert "cite it as you ran it" not in behaviour
    mend = (FACTORY / "prompts" / "mend.md").read_text(encoding="utf-8")
    assert "Run what your report rests on, then reply again, the whole reply" in mend


def test_only_the_newest_report_owes_evidence(tmp_path, capsys) -> None:
    """A run started before the rule keeps its old reports; the next one is checked."""
    root = _change(tmp_path)
    _report(root, 1, "Built before evidence was asked for.\n")
    _round(root, 1, code="CHANGES")
    _verified(root, 1, kept=["code: code fix 1"])
    _build_report(root, 2)
    assert _verdicts(root, capsys)["next"] == "review"


def test_the_behaviour_check_owes_evidence_too(tmp_path, capsys) -> None:
    """563: a behaviour check whose session ran no command stops, its record judged; one with no
    `## Evidence` whose session ran one passes."""
    root = _change(tmp_path)
    _round(root, 1)
    reply = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "behaviour.md"
    reply.write_text("VERDICT: PASS\n\n## Notes\n\nIt ran fine.\n")
    _recorded(reply)
    out = _verdicts(root, capsys)
    assert out["next"] == "stop"
    words = f"reviews/round-1/behaviour.md: {factory.evidence.RAN_NOTHING}"
    assert any(p.startswith(words) for p in out["problems"]), out["problems"]
    _recorded(reply, "## Evidence\n\n$ npm run e2e\n")
    assert _verdicts(root, capsys)["next"] != "stop"


def test_a_host_s_own_reviewers_are_kept_and_behaviour_is_one_it_can_name(tmp_path) -> None:
    root = _change(tmp_path)
    _on_base(root, 'reviewers = ["code", "test"]\n')
    assert factory.load_config(root)[0]["reviewers"] == ["code", "test"]
    _on_base(root, 'reviewers = ["behaviour"]\n')
    cfg, warnings = factory.load_config(root)
    assert cfg["reviewers"] == ["behaviour"] and warnings == []


@pytest.mark.parametrize(
    "patterns",
    [["src/secret/"], ["*.toml"], ["check.sh", ".claude/*"], ["src/*/key.py"], []],
)
def test_the_risk_matcher_is_sdlc_s_own(patterns: list[str]) -> None:
    paths = ["src/secret/key.py", "check.sh", ".claude/settings.json", "pyproject.toml", "a.py"]
    assert factory.risk_paths(paths, patterns) == sdlc.risk_paths(paths, patterns)


def test_the_factorys_copies_of_ships_notes_and_cap_match_sdlcs() -> None:
    """103: the landing writes the `Skill evals:` and `Fresh review:` lines ship reads, and names
    the cases' cost cap, each from a copy, since the factory's cached copy has no `sdlc.py`."""
    assert factory.CASES_RE.pattern == sdlc.CASES_RE.pattern
    assert factory.FRESH_RE.pattern == sdlc.FRESH_RE.pattern
    assert str(factory.CASE_CAP_USD) == sdlc.CASE_CAP["change"][1]


def test_the_factorys_reading_of_case_failures_matches_sdlcs() -> None:
    """156 R13: the landing names a failed case's graders from the run's record with a copy of
    `sdlc.py`'s reading."""
    record = {"verdicts": {
        "a": {"result": "failed", "runs": [{"graders": [{"name": "x"}, {"name": "y"}]},
                                           {"graders": [{"name": "y"}, {"name": "z"}]}]},
        "b": {"result": "passed on rerun", "runs": [{"graders": [{"name": "x"}]}]},
        "c": {"result": "failed", "runs": []}, "d": "nonsense"}}  # fmt: skip
    assert sdlc.cases_failures(record) == {"a": ["x", "y", "z"], "c": []}
    for r in (record, {}, None, {"verdicts": []}):
        assert factory.landing.cases_failures(r) == sdlc.cases_failures(r)


# ---------------------------------------------------------------- the build gate's question


TAIL = (
    "an arbiter weighs each round's findings, the approver decides, its acceptance checks run "
    "before stage: test when every command is on the read-only list, at most 29 agent runs, "
    "agents in auto, all left uncommitted at stage: test?"
)


def _question(root: Path, capsys) -> str | None:
    """The build gate's question as its details give it (499 R1): today's text up to its
    answers, which `tests/test_short_questions.py` pins per form."""
    _, out = _run(capsys, factory.cmd_start, root, "008", "build")
    return out["details"]


def test_start_words_the_build_question_without_a_spec(tmp_path, capsys) -> None:
    """The plain form, word for word as the skill held it: no gate, no sensitive list, no `[ui]`."""
    root = _change(tmp_path, 1, "plan")
    assert _question(root, capsys) == (
        f"Run the factory on {NAME}: the builder plans and builds it, with no gate configured, "
        "code, security, test and behaviour review it in up to 3 rounds, " + TAIL
    )


def test_the_build_question_names_the_base_branch_s_gate_and_light_depth(tmp_path, capsys):
    """The gate clause and the light parenthesis come from the base branch's config alone."""
    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    root = _change(tmp_path, 1, "plan", config=config)
    assert _question(root, capsys) == (
        f"Run the factory on {NAME}: the builder plans and builds it, the base branch's gate "
        "./check.sh runs on each build before any reviewer (up to 2 fixes a round), code, "
        "security, test and behaviour review it in up to 3 rounds (or code and behaviour in up "
        "to 2 rounds, less the behaviour reviewer, if its builder's first report skips it with a "
        "reason, plus one docs-only round when the last keeps only doc changes, when the diff "
        "touches no sensitive path), " + TAIL
    )
    (root / ".sdlc" / "config.toml").write_text('[commands]\ncheck = "true"\n', encoding="utf-8")
    assert "gate ./check.sh runs" in _question(root, capsys), "the change's own copy never counts"


UI_TABLE = '[ui]\nserve = "npm run dev"\nshoot = "shot {url} {out}"\npaths = ["web/", "*.css"]\n'


@pytest.mark.parametrize("missing", [None, "serve", "shoot", "paths"])
def test_the_build_question_names_ui_review_only_when_it_can_run(tmp_path, capsys, missing):
    root = _change(tmp_path, 1, "plan")
    ui = "\n".join(
        line for line in UI_TABLE.splitlines() if not missing or not line.startswith(missing)
    )
    _git(root, "checkout", "-q", "main")
    (root / ".sdlc").mkdir(exist_ok=True)
    _commit_on_main(root, ".sdlc/factory.toml", ui + "\n")
    _git(root, "checkout", "-q", NAME)
    clause = (
        "review it in up to 3 rounds, and, on a diff touching web/, *.css, the ui and ux "
        "reviewers, which start npm run dev, each left out of a round whose screenshots match the "
        "base's, an arbiter"
    )
    assert (clause in _question(root, capsys)) is (missing is None)


def test_the_build_question_asks_to_write_a_spec_draft(tmp_path, capsys) -> None:
    root = _change(tmp_path, 2, "plan")
    assert _question(root, capsys) == (
        f"Write this spec and run the factory on {NAME}: the builder plans and builds it, with no "
        "gate configured, code, security, test and behaviour review it in up to 3 rounds, " + TAIL
    )


def test_the_build_question_sends_an_escalated_change_back(tmp_path, capsys) -> None:
    root = _change(tmp_path, 1, "test")
    _escalated(root)
    assert _question(root, capsys) == (
        f"Send {NAME} back to the factory: decision.md kept as decision-1.md, the builder rebuilds "
        "from round 4 with the approver's reasons, with no gate configured, code, security, test "
        "and behaviour review it in up to 3 more rounds, an arbiter weighs each round's findings, "
        "the approver decides again, its acceptance checks run before stage: test when every "
        "command is on the read-only list, at most 29 agent runs, agents in auto, all left "
        "uncommitted at stage: test? Recommended: yes, on Fable, the builder on Fable, since the "
        "approver wrote ## Reconsider the approach and the run's rounds ran out (Fable draws on "
        "your plan's Fable share, then on usage credits, which a headless session spends without "
        "asking)."
    )


def test_the_build_question_carries_on_an_upgraded_run(tmp_path, capsys) -> None:
    root, folder = _tier1_run(tmp_path, config='[review]\nsensitive = ["src/auth/"]\n')
    _upgraded(root, folder)
    assert _question(root, capsys) == (
        f"Write this spec and carry on {NAME}'s factory run as Tier 2: the builder, resumed, "
        "builds round 2 to it, with no gate configured, code, security, "
        "test and behaviour review it in up to 3 more rounds (or code and behaviour in up "
        "to 2 rounds, less the behaviour reviewer, if its builder's first report skips it "
        "with a reason, plus one docs-only round when the last keeps only doc changes, when the "
        "diff touches no sensitive path), an arbiter weighs each round's "
        "findings, the approver decides, its acceptance checks run before stage: test when "
        "every command is on the read-only list, at most 29 more agent runs, agents in auto, all "
        "left uncommitted at stage: test?"
    )


def test_no_build_question_for_a_refusal(tmp_path, capsys) -> None:
    root = _change(tmp_path, 2, "test")
    assert _question(root, capsys) is None, "a test change with no decision is refused"
    code, out = _run(
        capsys, factory.cmd_start, _change(tmp_path / "c", branch="main-ish"), "008", "build"
    )
    assert code == 1 and out["question"] is None, "no worktree of its own"


def test_no_build_question_without_a_base_branch(tmp_path, capsys) -> None:
    """125: the gate and depth clauses are the base branch's, so with none `start` refuses rather
    than word a question saying there is no gate."""
    root = _change(tmp_path, 1, "plan")
    _git(root, "branch", "-q", "-m", "main", "trunk")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 1 and out["question"] is None
    assert "no base branch: set [git] base in .sdlc/config.toml" in out["refusals"]


# ---------------------------------------------------------------- the build gate's preview (210)


def _preview(root: Path, capsys) -> dict:
    _, out = _run(capsys, factory.cmd_start, root, "008", "build")
    return out


def test_start_build_previews_the_run(tmp_path, capsys) -> None:
    """210 R6: the run the yes approves, from the same `start` output and base-branch check as
    the question: the gate, every role's model at each depth, each depth's rounds, `max_runs`."""
    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    out = _preview(_change(tmp_path, 1, "plan", config=config), capsys)
    lines = out["preview"].splitlines()
    assert lines[0] == "Gate: ./check.sh, on each build before any reviewer (up to 2 fixes a round)"
    assert lines[1] == (
        "Rounds: full, up to 3 (code, security, test and behaviour); light, up to 2 "
        "(code and behaviour, less the behaviour reviewer, if its builder skips it), plus one "
        "docs-only round; at most 29 agent runs"
    )
    for at, level in ((2, "full"), (3, "light")):
        assert lines[at] == _models_line(level, out)
    assert set(out["models_at"]["full"]) == set(factory.ROLES)
    assert len(lines) == 4


def test_start_previews_no_gate(tmp_path, capsys) -> None:
    out = _preview(_change(tmp_path, 1, "plan"), capsys)
    assert out["preview"].splitlines()[0] == "Gate: no gate configured"


def _models_line(level: str, out: dict) -> str:
    models, efforts = out["models_at"][level], out["efforts_at"][level]
    return f"Models, {level}: " + ", ".join(f"{r} {m} {efforts[r]}" for r, m in models.items())


def test_the_build_preview_names_each_roles_model_and_effort(tmp_path, capsys) -> None:
    """454 R9: each `Models, <level>:` line names every role's model and effort; a role on Fable,
    the builder by `--model fable` or another role by the base branch's `[models]`, adds a
    `Fable:` line naming it and what Fable spends; with no role on Fable there is none."""
    root = _change(tmp_path, 1, "plan")
    out = _preview(root, capsys)
    lines = out["preview"].splitlines()
    assert lines[2] == _models_line("full", out) and lines[3] == _models_line("light", out)
    assert "builder opus medium" in lines[2] and "security opus high" in lines[2]
    assert "spec-writer opus high" in lines[2] and "code sonnet medium" in lines[2]
    assert not any(line.startswith("Fable:") for line in lines)

    _, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")
    lines = out["preview"].splitlines()
    assert "builder fable high" in lines[2] and "approver opus medium" in lines[2]
    assert f"Fable: builder; {factory.FABLE_SPEND}" in lines

    _on_main(root, '[models]\nsecurity = "claude-fable-5-2"\n')
    lines = _preview(root, capsys)["preview"].splitlines()
    assert f"Fable: security; {factory.FABLE_SPEND}" in lines, "the base branch's own Fable too"


def test_the_build_question_names_fable_and_what_it_spends(tmp_path, capsys) -> None:
    """454 R9: a run with a role on Fable at the full depth says so in its question, naming each
    such role and what Fable spends, in the change's form and the seed's; one with none says
    nothing of Fable."""
    root = _change(tmp_path, 1, "plan")
    out = _preview(root, capsys)
    assert "Fable" not in out["question"]
    _, out = _run(capsys, factory.cmd_start, root, "008", "build", "fable")
    assert f", the builder on Fable ({factory.FABLE_SPEND})," in out["details"], out["details"]
    assert f"the builder on Fable ({factory.FABLE_SPEND})." in out["question"], "499 R4"
    assert out["question"].endswith(
        "(yes / show the details / change the reviewers or rounds / no)"
    )
    seed = {**out, "seed": "2026-12-19-1", "slug": "reopen-drafts", "ids": None}
    asked = factory.seed_question(seed, None, [], None, "self", None)
    assert f"the builder on Fable ({factory.FABLE_SPEND})" in asked
    shown = factory.seed_preview("---\nid: NNN\n---\n\n## Problem\n\nx\n", None, seed, None)
    assert f"Fable: builder; {factory.FABLE_SPEND}" in shown.splitlines()


PLAIN_ESCALATE = "DECISION: ESCALATE\n\nThe export kept failing review.\n"
OFFERED = "(yes / yes, on Fable / show the details / change the reviewers or rounds)"
RECOMMENDED = "(yes, on Fable / yes / show the details / change the reviewers or rounds)"


def _kept_twice(root: Path) -> None:
    """Two rounds whose arbiter kept the same change: a stuck run."""
    for n in (1, 2):
        _build_report(root, n)
        for role in FULL:
            if role == "code":
                _review(root, n, role, "VERDICT: CHANGES", "the same fix")
            else:
                _review(root, n, role, "VERDICT: PASS")
        _verified(root, n, kept=["code: the same fix"])


def _escalation(root: Path, capsys, reason: str) -> str | None:
    """An escalated Tier 1 at `stage: test`, its run ending for `reason`; the reason its `fable.why`
    names, None for none."""
    folder = root / ".sdlc" / "work" / NAME
    if reason == "reconsider":
        _escalated(root, rounds=1)
        return "the approver wrote ## Reconsider the approach"
    if reason == "ran-out":
        _escalated(root, rounds=3, decision=PLAIN_ESCALATE)
        return "the run's rounds ran out"
    if reason == "stuck":
        _kept_twice(root)
    elif reason == "untestable":
        _build_report(root, 1, "- UNTESTABLE: R1: judged by eye\n")
        _round(root, 1)
    elif reason == "second":
        _escalated(root, rounds=1, decision=PLAIN_ESCALATE)
        assert _run(capsys, factory.cmd_restart, root, "008", None)[0] == 0
        _round(root, 2, code="CHANGES")
        _verified(root, 2, kept=["code: code fix 2"])
        intent = folder / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("stage: build", "stage: test"))
    else:
        _escalated(root, rounds=1, decision=PLAIN_ESCALATE)
    (folder / "decision.md").write_text(PLAIN_ESCALATE, encoding="utf-8")
    return {"stuck": "the run stopped as stuck", "untestable": "the run stopped as untestable",
            "second": "this would be a second restart"}.get(reason)  # fmt: skip


@pytest.mark.parametrize("reason", ["reconsider", "ran-out", "stuck", "untestable", "second",
                                    "none"])  # fmt: skip
def test_a_restart_recommends_fable_only_for_its_reasons(tmp_path, capsys, reason) -> None:
    """454 R10: a restart's question offers `yes, on Fable`, first and recommended, its reasons
    named, when the approver wrote `## Reconsider the approach`, the rounds ran out, the run
    stopped as stuck or untestable, or a restart came before; second and unrecommended otherwise.
    Its preview is the run with the builder on Fable. Never offered while the base branch's
    `[models]` already puts the builder on Fable."""
    root = _change(tmp_path, 1, "test")
    why = _escalation(root, capsys, reason)
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0, out
    fable = out["fable"]
    assert fable["offered"] and not fable["chosen"] and fable["round"] == out["restart"]["round"]
    assert out["models_at"]["full"]["builder"] == "opus", "only the answer puts it on Fable"
    assert "builder fable high" in fable["preview"] and "builder opus" in out["preview"]
    if why:
        assert fable["recommended"] and why in fable["why"], fable
        assert why in out["details"] and out["details"].endswith("asking)."), out["details"]
        assert f"Recommended: yes, on Fable, the builder on Fable, since {why}" in out["question"]
        assert out["question"].endswith(RECOMMENDED), out["question"]
    else:
        assert not fable["recommended"] and fable["why"] == [], fable
        assert out["question"].endswith(OFFERED), out["question"]
        assert "Or yes, on Fable: the builder on Fable" in out["question"], "499 R4"
    assert factory.FABLE_SPEND in out["question"] and factory.FABLE_SPEND in out["details"]

    _on_main(root, '[models]\nbuilder = "fable"\n')
    _, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert out["fable"]["offered"] is False and "yes, on Fable" not in out["question"]
    assert "yes, on Fable" not in out["details"]


def test_start_previews_a_restart(tmp_path, capsys) -> None:
    root = _change(tmp_path, 1, "test")
    _escalated(root)
    lines = _preview(root, capsys)["preview"].splitlines()
    assert (
        lines[-1] == "Restart: decision.md kept as decision-1.md; the builder rebuilds from round 4"
    )


def test_start_previews_an_upgraded_run(tmp_path, capsys) -> None:
    """With `upgraded`, the record and the Requirements of the spec.md `upgrade` wrote; the
    scaffold's prompts are never quoted as requirements."""
    root, folder = _tier1_run(tmp_path)
    _upgraded(root, folder)
    lines = _preview(root, capsys)["preview"].splitlines()
    assert lines[4].startswith("Upgraded: before round 2, on D1: ")
    assert lines[5] == (
        f".sdlc/work/{NAME}/spec.md is still the scaffold upgrade wrote: the spec-writer's draft "
        "holds the requirements"
    )
    spec = (
        "---\nid: 008\n---\n\n# 008\n\n## Requirements\n\nR1. A draft reopens.\n\n## Design\n\nx\n"
    )
    (folder / "spec.md").write_text(spec, encoding="utf-8")
    lines = _preview(root, capsys)["preview"].splitlines()
    assert lines[5:] == ["## Requirements", "", "R1. A draft reopens."]


def test_no_preview_for_a_refusal(tmp_path, capsys) -> None:
    out = _preview(_change(tmp_path / "b", 2, "test"), capsys)
    assert out["refusals"] and out["preview"] is None


@pytest.mark.parametrize(
    "names, said",
    [([], "no reviewer"), (["code"], "code"), (["code", "test"], "code and test"),
     (["code", "security", "test"], "code, security and test")],
)  # fmt: skip
def test_the_build_question_lists_reviewers_as_a_sentence(names, said) -> None:
    assert factory._listed(names) == said


@pytest.mark.parametrize("config", [None, LISTED], ids=["full", "light"])
def test_an_answer_record_never_moves_the_runs_depth(tmp_path, capsys, monkeypatch, config):
    """257 R9: the same change read with its answered record and without it has the same depth,
    why, reviewers, sensitive paths, limit and first: only the round's list narrows."""
    root = _change(tmp_path, config=config)
    folder = _answered_round(root, capsys, monkeypatch, "src/b.py")
    keys = ("depth", "why", "reviewers", "sensitive", "limit", "first")
    narrowed = _verdicts(root, capsys)
    assert narrowed["answered"]["narrowed"] is True
    (folder / "build" / "round-2.answered.md").unlink()
    whole = _verdicts(root, capsys)
    assert whole["answered"] is None
    assert {k: narrowed[k] for k in keys} == {k: whole[k] for k in keys}


# ---------------------------------------------------------------- a light run's docs round (271)


DOCS_LISTED = LISTED + '\n[docs]\ncontext = ["README.md"]\n'


def _snap(root: Path, capsys, n: int) -> None:
    code, out = _run(capsys, factory.cmd_snapshot, root, "008", n)
    assert code == 0, out


def _reviewed_round(root: Path, capsys, n: int, kept: list[str]) -> None:
    """Round `n`'s reviewers, as `verdicts` names them, each passing but `code`, which asks for
    each of `kept` (none: a pass), and the arbiter keeping every one."""
    for role in _verdicts(root, capsys)["missing"]:
        if role == "code" and kept:
            _review(root, n, role, "VERDICT: CHANGES", *kept)
        else:
            _review(root, n, role, "VERDICT: PASS")
    if kept:
        _verified(root, n, kept=[f"code: {c}" for c in kept])


def _docs_run(
    tmp_path: Path, capsys, last: list[str], rounds: int = 2, config: str = DOCS_LISTED
) -> Path:
    """A Tier 1 change whose `rounds` rounds each keep a code change to `src/a.py`, made by the
    next round's rework, but the last, which keeps each of `last`; every build snapshotted."""
    root = _change(tmp_path, 1, "build", config=config)
    _touch(root, "src/a.py")
    for n in range(1, rounds + 1):
        if n > 1:
            (root / "src" / "a.py").write_text(f"round {n}\n", encoding="utf-8")
        _build_report(root, n)
        _snap(root, capsys, n)
        _reviewed_round(root, capsys, n, last if n == rounds else [f"src/a.py:1: fix {n}"])
    return root


def _docs_rework(root: Path, capsys, *paths: str, snap: bool = True) -> None:
    """Round 3's build: each of `paths` edited, its report written, snapshotted unless not."""
    for p in paths:
        (root / p).parent.mkdir(parents=True, exist_ok=True)
        (root / p).write_text("ready to land\n", encoding="utf-8")
    _build_report(root, 3)
    if snap:
        _snap(root, capsys, 3)


README_KEPT = "README.md:1: say ready to land"


def test_a_light_run_whose_last_round_keeps_only_a_doc_edit_gets_one_more_round(tmp_path, capsys):
    """271 R1: the last light round keeps only a change to a reviewed doc: rework, not approve."""
    root = _docs_run(tmp_path, capsys, [README_KEPT])
    out = _verdicts(root, capsys)
    assert out["depth"] == "light", out["why"]
    assert (out["next"], out["round"], out["exhausted"]) == ("rework", 2, False), out
    assert out["docs_round"] is True


@pytest.mark.parametrize(
    "last",
    [
        ["src/a.py:1: rename it"],
        [README_KEPT, "src/a.py:1: rename it"],
        ["tests/test_a.py:1: test it"],
        [f".sdlc/work/{NAME}/plan.md:1: say it"],
    ],
    ids=["code", "doc-and-code", "test", "change-folder"],
)
def test_a_light_run_whose_last_round_keeps_a_code_edit_exhausts(tmp_path, capsys, last):
    """271 R2: any kept change outside the reviewed docs exhausts the run as before."""
    root = _docs_run(tmp_path, capsys, last)
    out = _verdicts(root, capsys)
    assert (out["next"], out["exhausted"], out["docs_round"]) == ("approve", True, False), out
    assert out["limit"] == 2


def test_a_full_run_s_last_round_never_gets_a_docs_round(tmp_path, capsys) -> None:
    """271 R3: a run at the full depth exhausts on a kept doc change in its last round."""
    config = '[review]\nsensitive = ["src/"]\n\n[docs]\ncontext = ["README.md"]\n'
    root = _docs_run(tmp_path, capsys, [README_KEPT], rounds=3, config=config)
    out = _verdicts(root, capsys)
    assert out["depth"] == "full" and out["sensitive"] == ["src/a.py"]
    assert (out["next"], out["exhausted"], out["docs_round"]) == ("approve", True, False), out


def test_no_docs_round_when_light_rounds_equal_full_rounds(tmp_path, capsys) -> None:
    """271 R4: with `[light] rounds` equal to `rounds`, no docs round is offered."""
    root = _docs_run(tmp_path / "a", capsys, [README_KEPT])
    _on_base(root, "rounds = 2\n")
    out = _verdicts(root, capsys)
    assert (out["next"], out["exhausted"], out["docs_round"]) == ("approve", True, False), out


def test_the_docs_round_is_reviewed_by_the_docs_reviewer_alone(tmp_path, capsys) -> None:
    """271 R6: the docs round's build, its delta all docs, is reviewed by `docs` alone, and the
    run stays light; once `docs` passes it, the run goes to the approver, not exhausted."""
    root = _docs_run(tmp_path, capsys, [README_KEPT])
    _docs_rework(root, capsys, "README.md")
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["missing"]) == ("review", 3, ["docs"]), out
    assert out["depth"] == "light" and out["handed"] == []
    _review(root, 3, "docs", "VERDICT: PASS")
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["exhausted"]) == ("approve", 3, False), out
    assert out["depth"] == "light", out["why"]


def test_the_docs_round_s_own_kept_change_exhausts(tmp_path, capsys) -> None:
    """271 R5: a change the docs round keeps exhausts the run: there is no second docs round."""
    root = _docs_run(tmp_path, capsys, [README_KEPT])
    _docs_rework(root, capsys, "README.md")
    _review(root, 3, "docs", "VERDICT: CHANGES", "README.md:2: and say it twice")
    _verified(root, 3, kept=["docs: README.md:2: and say it twice"])
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["exhausted"]) == ("approve", 3, True), out


@pytest.mark.parametrize("snap", [True, False], ids=["strays", "no-snapshot"])
def test_a_docs_round_that_strays_from_the_docs_turns_the_run_full(tmp_path, capsys, snap):
    """271 R7: a docs round whose delta leaves the docs, or can't be read, turns the run full, and
    the full depth's reviewers review it."""
    root = _docs_run(tmp_path, capsys, [README_KEPT])
    _docs_rework(root, capsys, "README.md", "src/b.py", snap=snap)
    out = _verdicts(root, capsys)
    assert out["depth"] == "full", out["why"]
    assert (out["next"], out["round"], out["missing"]) == ("review", 3, [*FULL, "docs"]), out


def test_the_docs_round_is_gated(tmp_path, capsys) -> None:
    """271 R8: the gate runs on the docs round's build before its review."""
    root = _docs_run(tmp_path, capsys, [README_KEPT])
    _git(root, "checkout", "-q", "main")
    config = '[commands]\ncheck = "true"\n' + DOCS_LISTED
    (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    _git(root, "commit", "-q", "-am", "gate")
    _git(root, "checkout", "-q", NAME)
    _docs_rework(root, capsys, "README.md")
    assert (_verdicts(root, capsys)["next"], _verdicts(root, capsys)["round"]) == ("gate", 3)
    code, out = _run(capsys, factory.cmd_gate, root, "008")
    assert code == 0, out
    out = _verdicts(root, capsys)
    assert (out["next"], out["missing"]) == ("review", ["docs"]), out


def test_the_docs_round_raises_the_limit_by_one(tmp_path, capsys) -> None:
    """271 R10: once the docs round is offered, and while it runs, the limit counts it."""
    root = _docs_run(tmp_path, capsys, [README_KEPT])
    head = _git(root, "rev-parse", "--short", "HEAD")
    _, out = _run(capsys, factory.cmd_verdicts, root, "008", head, True)
    step = root / ".sdlc" / "work" / NAME / factory.run_records.STEP
    assert (
        out["limit"] == 3 and factory.run_records.read_step(step.read_text("utf-8"))["limit"] == 3
    )
    _docs_rework(root, capsys, "README.md")
    assert _verdicts(root, capsys)["limit"] == 3


def test_a_light_run_with_its_docs_round_stays_within_max_runs(tmp_path) -> None:
    """271 R12: at the defaults, two light rounds and the docs round, each with its arbiter,
    builder resume and gate fixes, and the first build and the approver, fit in `max_runs()`."""
    root = _light_round(tmp_path, 2)
    cfg = factory.load_config(root)[0]
    assert cfg["light"]["rounds"] < cfg["rounds"]
    light = len(factory.light_reviewers(cfg, 2)) + 1  # the docs reviewer joins every round
    per_round = 1 + 1 + factory.GATE_FIXES  # arbiter, builder resume, gate fixes
    docs_round = 1 + per_round
    taken = 2 + cfg["light"]["rounds"] * (light + per_round) + docs_round
    assert taken <= factory.max_runs(cfg), (taken, factory.max_runs(cfg))


def test_the_docs_round_rework_prompt_names_only_doc_paths(tmp_path, capsys) -> None:
    """271 R9: the docs round's rework says it is the docs-only round, names the kept changes'
    paths as all it may edit, and hands no nits."""
    root = _docs_run(tmp_path, capsys, [README_KEPT])
    review = root / ".sdlc" / "work" / NAME / "reviews" / "round-2" / "code.md"
    review.write_text(review.read_text() + "- NIT: src/a.py:9: a long line {style S med}\n")
    assert factory.run_state.cheap_nits(_verdicts(root, capsys)["rounds"][-1]), "a cheap nit"
    state = _verdicts(root, capsys)
    assert state["handed"] == [], "the docs round is handed no nits"
    folder = root / ".sdlc" / "work" / NAME
    planned = factory._task(root, folder, state, "rework", "builder", None)
    assert not isinstance(planned, str), planned
    prompt = planned[0]
    assert "docs-only round" in prompt and "edit README.md alone" in prompt, prompt
    # The script's own path is the checkout's, whose name may hold any word: never the prompt's.
    words = prompt.replace(factory.FACTORY_SCRIPT.as_posix(), "<factory-script>")
    assert "nits" not in words, words


def test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full(tmp_path, capsys):
    """271 R11: with `[light] rounds` equal to `rounds`, or no sensitive list, neither the
    question nor the preview names a docs round, which can't happen there."""
    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    root = _change(tmp_path / "equal", 1, "plan", config=config)
    _on_base(root, "rounds = 2\n")
    out = _preview(root, capsys)
    assert (
        "(or code and behaviour in up to 2 rounds, less the behaviour reviewer, if its builder's "
        "first report skips it with a reason, when the diff touches no" in out["details"]
    )
    assert "docs-only" not in out["details"] and "docs-only" not in out["preview"]
    # With no sensitive list, at the defaults' `[light] rounds` below `rounds`: only that rule
    # keeps the docs round out of both.
    out = _preview(_change(tmp_path / "unlisted", 1, "plan"), capsys)
    assert factory._docs_round_can(out), "a light run could take its docs round here"
    assert "docs-only" not in out["details"] and "docs-only" not in out["preview"]


def test_readme_names_the_docs_round() -> None:
    """271 R13: the *Depth follows risk* bullet says when a light run gets its docs round and
    when it exhausts."""
    text = " ".join((ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").split())
    bullet = text.split("**Depth follows risk.**")[1].split("### ")[0]
    assert "one docs-only round" in bullet and "the docs reviewer alone" in bullet
    assert "`[light] rounds` is below `rounds`" in bullet
    assert "exhausts" in bullet and "a docs round that strays" in bullet.lower()


# ---------------------------------------------------------------- the builder's panel (569)

SKIP_BEHAVIOUR = "- SKIP REVIEW: behaviour: only a test's fixture changed\n"
SKIP_TEST = "- SKIP REVIEW: `test` — no requirement's test changed\n"


def _panel_round(root: Path, n: int, *lines: str, record: bool = True) -> None:
    """Round `n`'s builder report holding `lines`, and, with `record`, its panel record as
    `agent --task build` writes it (`record_panel()`), vouched."""
    _build_report(root, n, *lines)
    folder = root / ".sdlc" / "work" / NAME
    if record:
        factory.record_panel(root, folder, folder / "build" / f"round-{n}.md")


def _tests_only(tmp_path: Path, tier: int = 1, stage: str = "build") -> Path:
    """A light change whose diff is a test alone, so the docs reviewer never joins."""
    root = _change(tmp_path, tier, stage, config=LISTED)
    _touch(root, "tests/test_a.py")
    return root


def test_a_first_report_s_skips_narrow_a_light_run_s_panel(tmp_path, capsys) -> None:
    """569 R3: at Tier 2 with the default config, round 1 skipping `behaviour` expects `code`
    alone, and the round is complete once it replied; its skip of `test`, in no light panel since
    651, is refused."""
    root = _tests_only(tmp_path, 2)
    _panel_round(root, 1, SKIP_BEHAVIOUR, SKIP_TEST)
    out = _verdicts(root, capsys)
    assert (out["depth"], out["missing"], out["reviewers"]) == ("light", ["code"], ["code"])
    assert [s["role"] for s in out["panel"]["skipped"]] == ["behaviour"]
    assert out["panel"]["refused"] == [{"role": "test", "why": factory.REFUSED_ABSENT}]
    assert out["panel"]["skipped"][0]["why"] == "only a test's fixture changed"
    _review(root, 1, "code", "VERDICT: PASS")
    out = _verdicts(root, capsys)
    assert out["rounds"][0]["complete"] and out["next"] == "approve", out["next"]


def test_a_skip_of_the_floor_or_a_joining_reviewer_is_refused(tmp_path, capsys) -> None:
    """569 R4: a skip of `code`, the floor, or of `docs`, which joins by its own rule, is refused
    with its fixed why and that reviewer stays; the skip of `behaviour` still stands."""
    root = _tests_only(tmp_path)
    _panel_round(
        root, 1, "- SKIP REVIEW: code: a one-line change\n", SKIP_BEHAVIOUR,
        "- SKIP REVIEW: docs: no doc changed\n",
    )  # fmt: skip
    out = _verdicts(root, capsys)
    assert out["missing"] == ["code"]
    assert out["panel"]["refused"] == [
        {"role": "code", "why": "in [light] reviewers"},
        {"role": "docs", "why": "joins by its own rule"},
    ]
    assert [s["role"] for s in out["panel"]["skipped"]] == ["behaviour"]


def test_a_host_s_light_list_is_its_whole_panel(tmp_path, capsys) -> None:
    """569 R4: with the base branch's `[light] reviewers = ["code", "behaviour"]`, the host's list
    is the floor, so a skip of `behaviour` is refused and the panel is the host's."""
    root = _tests_only(tmp_path)
    _on_base(root, '[light]\nreviewers = ["code", "behaviour"]\n')
    _panel_round(root, 1, SKIP_BEHAVIOUR)
    out = _verdicts(root, capsys)
    # The base's config left in the checkout is in the diff, so `docs` joins by its rule.
    assert out["missing"] == ["code", "behaviour", "docs"]
    assert out["panel"]["refused"] == [{"role": "behaviour", "why": "in [light] reviewers"}]
    assert out["panel"]["skipped"] == [] and "nothing" in out["panel"]["why"]


def test_a_change_s_own_factory_toml_never_narrows_its_review_panel(tmp_path, capsys) -> None:
    """569 D8: `reviewers` and `[light]` are the base branch's, as `[models]` is, so a change's
    own `factory.toml` narrowing either leaves its panel as the base sets it at both depths, and
    `config` warns that this checkout's apply once it lands."""
    own = 'reviewers = ["code"]\n\n[light]\nreviewers = ["code"]\n'
    root = _light_round(tmp_path / "light", 1, own)
    out = _verdicts(root, capsys)
    assert out["depth"] == "light" and "behaviour" in out["missing"], out["missing"]
    root = _light_round(tmp_path / "full", 1, own)
    _touch(root, "src/secret/key.py")
    out = _verdicts(root, capsys)
    assert out["depth"] == "full", out["depth"]
    assert set(factory.DEFAULTS["reviewers"]) <= set(out["missing"]), out["missing"]
    cfg, warnings = factory.load_config(root)
    assert cfg["reviewers"] == factory.DEFAULTS["reviewers"]
    assert (cfg["light"]["reviewers"], cfg["light"]["chosen"]) == (["code"], False)
    read = "is read from the base branch's .sdlc/factory.toml: this checkout's"
    assert any(w.startswith(f"reviewers {read}") for w in warnings), warnings
    assert any(w.startswith(f"light {read}") for w in warnings), warnings
    # With no file in the checkout, or one that won't parse, the base's panel is the run's.
    _on_base(root, '[light]\nreviewers = ["code", "test"]\n')
    for text in (None, "reviewers = [\n"):
        config = root / ".sdlc" / "factory.toml"
        config.unlink()
        if text is not None:
            config.write_text(text, encoding="utf-8")
        cfg, _ = factory.load_config(root)
        assert (cfg["light"]["reviewers"], cfg["light"]["chosen"]) == (["code", "test"], True)
        config.write_text("", encoding="utf-8")


def test_a_change_that_drops_the_base_floor_can_skip_no_reviewer(tmp_path, capsys) -> None:
    """569 R4: the change's own `[light] reviewers = ["behaviour"]` leaves its panel the base's
    (D8), so the skip of `behaviour` leaves `code`, and the run never stands with no reviewer."""
    root = _tests_only(tmp_path)
    own = root / ".sdlc" / "factory.toml"
    own.write_text('[light]\nreviewers = ["behaviour"]\n', encoding="utf-8")
    _panel_round(root, 1, SKIP_BEHAVIOUR)
    out = _verdicts(root, capsys)
    assert out["depth"] == "light" and "code" in out["reviewers"], out["reviewers"]


def test_the_panel_reading_loads_no_second_config(tmp_path, capsys, monkeypatch) -> None:
    """747 R16: `panel_reading()` reads the floor and the skippable reviewers from `cfg`, which
    `load_config()` already set to the base branch's, so it never loads the base's config again:
    with `base_config()` raising, the light run's skips read as before."""
    root = _tests_only(tmp_path, 2)
    _panel_round(root, 1, SKIP_BEHAVIOUR, SKIP_TEST)

    def loaded(*_args, **_kwargs):
        raise AssertionError("panel_reading() loaded the base branch's config a second time")

    monkeypatch.setattr(factory, "base_config", loaded)
    out = _verdicts(root, capsys)
    assert (out["depth"], out["missing"], out["reviewers"]) == ("light", ["code"], ["code"])
    assert [s["role"] for s in out["panel"]["skipped"]] == ["behaviour"]
    assert out["panel"]["refused"] == [{"role": "test", "why": factory.REFUSED_ABSENT}]


@pytest.mark.parametrize("case", ["no record", "unvouched", "unread", "nothing skippable"])
def test_a_panel_that_can_t_be_read_runs_today_s(tmp_path, capsys, case) -> None:
    """569 R5: no record, an unvouched one, an `UNREAD:` one, or nothing skippable: the run's
    reviewers are today's light panel, and `panel.why` names which held."""
    root = _tests_only(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    record = folder / "build" / "round-1.panel.md"
    if case == "no record":
        _panel_round(root, 1, SKIP_BEHAVIOUR, record=False)
    elif case == "unvouched":
        _panel_round(root, 1, SKIP_BEHAVIOUR, record=False)
        record.write_text("SKIP: behaviour: written by hand\n", encoding="utf-8")
    elif case == "unread":
        _panel_round(root, 1, SKIP_BEHAVIOUR, "- SKIP REVIEW: behaviour\n")
        assert record.read_text(encoding="utf-8").startswith("UNREAD: ")
    else:
        _on_base(root, '[light]\nreviewers = ["code", "behaviour"]\n')
        _panel_round(root, 1)
    out = _verdicts(root, capsys)
    # The base's config left in the checkout is in the diff, so `docs` joins by its rule.
    today = ["code", "behaviour", *(["docs"] if case == "nothing skippable" else [])]
    assert (out["depth"], out["missing"]) == ("light", today), case
    assert out["panel"]["skipped"] == [], case
    said = {
        "no record": "no build/round-1.panel.md",
        "unvouched": "isn't vouched",
        "unread": "didn't read",
        "nothing skippable": "nothing in this run's light panel",
    }
    assert said[case] in out["panel"]["why"], out["panel"]["why"]


def test_a_full_run_never_reads_the_panel(tmp_path, capsys) -> None:
    """569 R6: a diff touching a `[review] sensitive` path runs every full reviewer, whatever
    round 1's report skips, and its panel is empty."""
    root = _change(tmp_path, 1, "build", config=LISTED)
    _touch(root, "src/secret/key.py")
    _panel_round(root, 1, SKIP_BEHAVIOUR)
    out = _verdicts(root, capsys)
    assert (out["depth"], out["missing"]) == ("full", [*FULL, "docs"])
    assert out["panel"] == {"skipped": [], "refused": [], "why": None, "left_out": []}


def _kept_light(root: Path, n: int, *roles: str) -> None:
    """Light round `n` reviewed by `roles`, `code` asking for a change the arbiter kept."""
    _review(root, n, "code", "VERDICT: CHANGES", f"tests/test_a.py:1: fix {n}")
    for role in roles:
        _review(root, n, role, "VERDICT: PASS")
    _verified(root, n, kept=[f"code: tests/test_a.py:1: fix {n}"])


def test_a_later_report_s_skips_are_never_read(tmp_path, capsys) -> None:
    """569 R7: the panel is the run's first report's; round 2's skip of `behaviour`, even with a
    vouched record beside it, leaves `behaviour` expected."""
    root = _tests_only(tmp_path, 2)
    _panel_round(root, 1)
    _kept_light(root, 1, "behaviour")
    _panel_round(root, 2, SKIP_BEHAVIOUR)
    out = _verdicts(root, capsys)
    assert (out["round"], out["missing"]) == (2, ["code", "behaviour"]), out["missing"]


def test_a_restart_reads_its_own_first_round_s_record(tmp_path, capsys) -> None:
    """569 R7: after a restart the restart round's record decides: round 1 skipped `behaviour`,
    the restart's round 3 skips nothing, so round 3 expects `behaviour`."""
    root = _tests_only(tmp_path, 1, "test")
    folder = root / ".sdlc" / "work" / NAME
    _panel_round(root, 1, SKIP_BEHAVIOUR)
    _kept_light(root, 1)
    _build_report(root, 2)
    _kept_light(root, 2)
    (folder / "decision.md").write_text(RECONSIDERED, encoding="utf-8")
    code, out = _run(capsys, factory.cmd_restart, root, "008", None)
    assert code == 0, out
    _panel_round(root, 3)
    out = _verdicts(root, capsys)
    assert (out["round"], out["missing"]) == (3, ["code", "behaviour"]), out
    assert "round 3's report skips no reviewer" in out["panel"]["why"]


def test_a_skipped_panel_judges_beyond_against_the_panel_before_skips(tmp_path, capsys) -> None:
    """569 R8: round 1 skipped `behaviour`, which replied anyway: round 2 is still light, since
    `beyond` reads the panel before skips; a round that ran `security` makes the run full."""
    root = _tests_only(tmp_path)
    _panel_round(root, 1, SKIP_BEHAVIOUR)
    _kept_light(root, 1, "behaviour")
    _build_report(root, 2)
    out = _verdicts(root, capsys)
    assert (out["depth"], out["round"], out["missing"]) == ("light", 2, ["code"]), out["why"]
    _review(root, 1, "security", "VERDICT: PASS")
    out = _verdicts(root, capsys)
    assert out["depth"] == "full" and "never lightens" in out["why"]


def _skip_record(root: Path, n: int, text: str) -> None:
    """Round `n`'s panel record holding `text`, vouched, as `record_panel()` would write it."""
    folder = root / ".sdlc" / "work" / NAME
    path = factory.panel_path(folder, n)
    path.parent.mkdir(parents=True, exist_ok=True)
    factory._vouch(root, folder, path, text)
    path.write_text(text, encoding="utf-8", newline="\n")


def test_an_answered_round_narrows_from_the_skipped_panel(tmp_path, capsys, monkeypatch):
    """569 R9: a round only answers wrote narrows from the panel the builder laid out, so a
    reviewer round 1 skipped is never brought back by the answer's round."""
    root = _change(tmp_path, config=LISTED)
    _skip_record(root, 1, "SKIP: behaviour: only a fixture changed\n")
    _answered_round(root, capsys, monkeypatch, "src/b.py")
    out = _verdicts(root, capsys)
    assert out["depth"] == "light" and out["answered"]["narrowed"] is True, out["why"]
    assert out["round"] == 2 and "code" in out["missing"]
    assert "behaviour" not in out["missing"], out["missing"]


def test_a_docs_round_stays_the_docs_reviewer_alone(tmp_path, capsys) -> None:
    """569 R9: a light run's docs round is reviewed by `docs` alone, whatever its first report
    skipped."""
    root = _docs_run(tmp_path, capsys, [README_KEPT])
    _skip_record(root, 1, "SKIP: behaviour: only prose changed\n")
    _docs_rework(root, capsys, "README.md")
    out = _verdicts(root, capsys)
    assert (out["next"], out["round"], out["missing"]) == ("review", 3, ["docs"]), out
    assert out["depth"] == "light", out["why"]


def test_a_resolved_conflict_s_landing_runs_the_panel_before_skips(tmp_path, capsys) -> None:
    """569 R9: the build rounds ran `code` alone, but after a resolved conflict the landing round
    expects the panel before the builder's skips, whose reasons never read the resolver's code."""
    root = _tests_only(tmp_path, 2)
    folder = root / ".sdlc" / "work" / NAME
    _panel_round(root, 1, SKIP_BEHAVIOUR, SKIP_TEST)
    assert _verdicts(root, capsys)["missing"] == ["code"]
    (folder / "reviews" / "land-1").mkdir(parents=True)
    (folder / "runs").mkdir(exist_ok=True)
    (folder / "runs" / "land-resolved").write_text("", encoding="utf-8")
    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
    assert out["missing"] == ["code", "behaviour"], out


def test_the_build_question_names_what_the_builder_may_skip(tmp_path, capsys) -> None:
    """569 R13: with a sensitive list and the default `[light]`, the light parenthesis names the
    reviewers the builder's first report may skip; with a host's own `[light] reviewers` nothing
    is skippable, and it reads as before."""
    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    root = _change(tmp_path / "default", 1, "plan", config=config)
    assert (
        "(or code and behaviour in up to 2 rounds, less the behaviour reviewer, if its builder's "
        "first report skips it with a reason, plus one docs-only round" in _question(root, capsys)
    )
    root = _change(tmp_path / "host", 1, "plan", config=config)
    _on_base(root, '[light]\nreviewers = ["code", "behaviour"]\n')
    said = _question(root, capsys)
    assert "(or code and behaviour in up to 2 rounds, plus one docs-only round" in said, said
    assert ", less " not in said and ", less " not in _preview(root, capsys)["preview"]


def test_the_build_question_names_one_skippable_reviewer_singly(tmp_path, capsys) -> None:
    """659: one skippable reviewer is named singly in the question and its preview, as the
    builder's prompt names it; several read `less any of …` as before."""
    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    out = _preview(_change(tmp_path, 1, "plan", config=config), capsys)
    assert (
        "(or code and behaviour in up to 2 rounds, less the behaviour reviewer, if its builder's "
        "first report skips it with a reason, plus one docs-only round" in out["details"]
    ), out["details"]
    assert (
        "(code and behaviour, less the behaviour reviewer, if its builder skips it)"
        in (out["preview"])
    ), out["preview"]
    assert "less any of" not in out["details"] and "less any of" not in out["preview"]
    several = {"skippable": ["test", "behaviour"]}
    assert factory.skips_clause(several) == (
        ", less any of test and behaviour its builder's first report skips with a reason"
    )
    assert factory.skips_clause({"skippable": ["behaviour"]}) == (
        ", less the behaviour reviewer, if its builder's first report skips it with a reason"
    )
    assert factory.skips_clause({"skippable": []}) == ""


def test_the_run_digest_holds_what_the_builder_may_skip(tmp_path) -> None:
    """569 R13: `start`'s `light` carries `skippable`, which the run's digest hashes, so a run
    approved before this change reads as changed and is asked again."""
    root = _change(tmp_path, 1, "plan", config=LISTED)
    fields = factory._run_fields(root, 1)
    assert "light" in factory.RUN_KEYS and fields["light"]["skippable"] == ["behaviour"]
    before = {**fields, "light": {k: v for k, v in fields["light"].items() if k != "skippable"}}
    assert factory.run_digest(fields, None, ["src/secret/"]) != factory.run_digest(
        before, None, ["src/secret/"]
    )


def _first_prompt(root: Path, capsys, monkeypatch) -> str:
    """The prompt `agent --task build` sends a stand-in builder session."""
    seen: list[str] = []

    def session(argv, cwd):
        seen.append(argv[argv.index("-p") + 1])
        return 0, ["Built it.\n" + EVIDENCE], None, None, said_calls("Built it.\n" + EVIDENCE)

    monkeypatch.setattr(factory, "_claude", session)
    code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
    assert code == 0, out
    return seen[-1]


def test_the_first_build_prompt_names_what_may_be_skipped(tmp_path, capsys, monkeypatch):
    """569 R14: the run's first build prompt names the skippable reviewers and the line's shape
    when there are any, and says nothing about skipping when there are none: a host's own
    `[light] reviewers`, or no sensitive list."""
    root = _change(tmp_path / "default", 1, "plan", config=LISTED)
    prompt = _first_prompt(root, capsys, monkeypatch)
    assert (
        "the behaviour reviewer can be left out" in prompt
        and "`- SKIP REVIEW: <reviewer>: <why>`" in prompt
    )
    root = _change(tmp_path / "host", 1, "plan", config=LISTED)
    _on_base(root, '[light]\nreviewers = ["code", "behaviour"]\n')
    assert "SKIP REVIEW" not in _first_prompt(root, capsys, monkeypatch)
    root = _change(tmp_path / "unlisted", 1, "plan")
    assert "SKIP REVIEW" not in _first_prompt(root, capsys, monkeypatch)


# ------------------------------------------------------------ the light depth's test review (651)


def test_the_light_depth_runs_no_test_review(tmp_path, capsys) -> None:
    """651 R9: unset, the light depth gives `code` and `behaviour` at either tier, so the builder
    may skip `behaviour` alone, and `start`'s question names no test reviewer at the light depth."""
    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    for tier in (1, 2):
        root = _change(tmp_path / f"tier-{tier}", tier, "plan", config=config)
        cfg = factory.load_config(root)[0]
        assert factory.light_reviewers(cfg, tier) == ["code", "behaviour"], tier
        assert factory.skippable_reviewers(cfg, tier) == ["behaviour"], tier
        said = _question(root, capsys)
        assert "(or code and behaviour in up to 2 rounds, less the behaviour reviewer" in said, said


def test_a_host_s_light_list_keeps_its_test_reviewer(tmp_path, capsys) -> None:
    """651 R10: a host's own `[light] reviewers = ["code", "test"]` is kept whole at Tier 2."""
    root = _light_round(tmp_path, 2)
    _on_base(root, '[light]\nreviewers = ["code", "test"]\n')
    cfg = factory.load_config(root)[0]
    assert factory.light_reviewers(cfg, 2) == ["code", "test"]
    assert _verdicts(root, capsys)["missing"] == ["code", "test", "docs"]


def test_a_light_runs_old_test_replies_never_deepen_it(tmp_path, capsys) -> None:
    """651 R11: a Tier 2 light run under way, whose round 1 holds a test reply as the old default
    asked, stays light into its next round, and the new panel expects no test reviewer."""
    root = _light_round(tmp_path, 2)
    for role in ("code", "test", "behaviour"):
        _review(root, 1, role, "VERDICT: CHANGES", f"src/a.py:1: {role} fix")
    _verified(root, 1, kept=[f"{r}: src/a.py:1: {r} fix" for r in ("code", "test", "behaviour")])
    _build_report(root, 2)
    out = _verdicts(root, capsys)
    assert (out["depth"], out["missing"], out["limit"]) == (
        "light",
        ["code", "behaviour", "docs"],
        2,
    ), out
