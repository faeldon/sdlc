"""A run's depth, set by risk, the evidence a builder report and a behaviour check owe, the copies
of `sdlc`'s rules the factory keeps, and the build gate's question.

`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
on a change branch with its folder, as `/sdlc:intent` leaves one, so nothing here runs an agent.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from factory_helpers import (
    FULL,
    LISTED,
    NAME,
    ROOT,
    _answered_round,
    _build_report,
    _change,
    _commit_on_main,
    _escalated,
    _git,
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
    """153 R10: this repo's own `[review] sensitive` names `closing.py` and `landing.py`, so a
    diff touching either runs full depth, while one elsewhere in `sdlc.py` or `factory.py` stays
    light; and ship's `risk_paths()` names the same two modules and not the scripts."""
    import tomllib

    listed = tomllib.loads((ROOT / ".sdlc" / "config.toml").read_text(encoding="utf-8"))
    sensitive = listed["review"]["sensitive"]
    config = "[review]\nsensitive = " + json.dumps(sensitive) + "\n"
    closing, landing = "scripts/closing.py", "plugins/factory/scripts/landing.py"
    scripts = ["scripts/sdlc.py", "plugins/factory/scripts/factory.py"]
    for path in (closing, landing, *scripts):
        assert (ROOT / path).exists(), path
    for n, path in enumerate((closing, landing)):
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
    risky = sdlc.risk_paths([closing, landing, *scripts], sensitive)
    assert risky == [closing, landing], risky


def _light_round(tmp_path: Path, tier: object, factory_toml: str | None = None) -> Path:
    """A change at `tier` whose first build touches no sensitive path, with no review yet."""
    root = _change(tmp_path, tier, "build", config=LISTED)
    if factory_toml is not None:
        (root / ".sdlc" / "factory.toml").write_text(factory_toml, encoding="utf-8")
    _touch(root, "src/a.py")
    _build_report(root, 1)
    return root


def _on_base(root: Path, factory_toml: str) -> None:
    """`factory_toml` committed on the base branch too, where `[models]` and the rest of what
    shapes a run are read from, and left in the change's checkout as it was."""
    config = root / ".sdlc" / "factory.toml"
    _git(root, "checkout", "-q", "main")
    config.write_text(factory_toml, encoding="utf-8")
    _git(root, "add", ".sdlc/factory.toml")
    _git(root, "commit", "-q", "-m", "factory.toml")
    _git(root, "checkout", "-q", NAME)
    config.write_text(factory_toml, encoding="utf-8")


def test_a_tier_2_light_round_includes_the_test_reviewer(tmp_path, capsys) -> None:
    """R1, R2, R3, R7: a Tier 2's light rounds expect the test reviewer; a Tier 1's, or one whose
    tier won't read, don't; `start` names the same list for the run's one question."""
    both = ["code", "behaviour"]
    for tier, want in ((2, ["code", "test", "behaviour"]), (1, both), ("", both)):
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
    assert (out["next"], out["missing"]) == ("review", ["test"]), "code alone is incomplete"
    _review(root, 1, "test", "VERDICT: PASS")
    assert _verdicts(root, capsys)["next"] == "approve"


def test_a_set_light_list_is_kept_at_either_tier(tmp_path, capsys) -> None:
    """R4, R5: a host's own `[light] reviewers` is used as set, and the Tier 2 default adds
    `test` only when the full depth runs it."""
    root = _light_round(tmp_path / "set", 2, '[light]\nreviewers = ["code"]\n')
    assert _verdicts(root, capsys)["missing"] == ["code", "docs"], "a list set by hand is kept"
    cfg = factory.load_config(root)[0]
    assert cfg["light"]["chosen"] is True
    assert factory.light_reviewers(cfg, 2) == factory.light_reviewers(cfg, 1) == ["code"]
    root = _light_round(tmp_path / "no-test", 2, 'reviewers = ["code", "security"]\n')
    assert _verdicts(root, capsys)["missing"] == ["code", "docs"], "never one the full depth lacks"


def test_a_light_round_includes_the_behaviour_reviewer(tmp_path, capsys) -> None:
    """136 R1: unset, `[light]` runs `behaviour` beside `code` at either tier, as the landing's
    own first check does, so a Tier 1 light round isn't complete without it."""
    root = _light_round(tmp_path, 1)
    cfg = factory.load_config(root)[0]
    assert factory.light_reviewers(cfg, 1) == ["code", "behaviour"]
    assert factory.light_reviewers(cfg, 2) == ["code", "test", "behaviour"], "REVIEWERS order"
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


def test_the_test_reviewer_never_deepens_a_tier_2_light_run(tmp_path, capsys) -> None:
    """R6: a Tier 2 light round holding `code`, `test` and `behaviour` keeps the run light."""
    root = _light_round(tmp_path, 2)
    for role in ("code", "test", "behaviour"):
        _review(root, 1, role, "VERDICT: CHANGES", f"src/a.py:1: {role} fix")
    _verified(root, 1, kept=[f"{r}: src/a.py:1: {r} fix" for r in ("code", "test", "behaviour")])
    _build_report(root, 2)
    out = _verdicts(root, capsys)
    want = ["code", "test", "behaviour", "docs"]
    assert (out["depth"], out["missing"], out["limit"]) == ("light", want, 2), out


def test_readme_names_the_light_reviewers_and_models() -> None:
    """136 R6: the README's rule for a Tier 1 light run says the reviewers `light_reviewers()`
    gives and the model `model_for()` gives each scaled reviewer, and gives its reasons."""
    text = " ".join((ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").split())
    cfg = factory.load_config(Path("/nonexistent"))[0]
    light = factory._listed(factory.light_reviewers(cfg, 1))
    assert f"a Tier 1's light rounds run the {light} reviewers" in text, light
    models = {factory.model_for(r, cfg, 1, "light") for r in factory.SCALED}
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
        assert out["light"] == {"reviewers": ["code"], "rounds": 1, "chosen": True}, tier
        for level in ("light", "full"):
            models = out["models_at"][level]
            assert (models["code"], models["behaviour"], models["test"]) == (
                "haiku", "haiku", "opus"), (tier, level)  # fmt: skip
        assert out["max_runs"] == 2 + 4 * (4 + 1 + 2 + 2), tier
        assert _verdicts(root, capsys)["missing"] == ["code", "docs"], tier


def test_the_landing_review_judges_a_tier_2_light_run_with_its_test_reviewer(
    tmp_path, capsys
) -> None:
    """R8: after a resolved conflict, the landing review asks for the same tier's reviewers."""
    root = _light_round(tmp_path, 2)
    folder = root / ".sdlc" / "work" / NAME
    (folder / "reviews" / "land-1").mkdir(parents=True)
    (folder / "runs").mkdir()
    (folder / "runs" / "land-resolved").write_text("", encoding="utf-8")
    _, out = _run(capsys, factory.landing.cmd_land_verdicts, root, "008")
    assert out["missing"] == ["code", "test", "behaviour", "docs"], out


@pytest.mark.parametrize(
    "text, problem",
    [
        ("Built it. The gate passed.\n", "has no `## Evidence` section"),
        ("Built it.\n\n## Evidence\n\nAll green.\n", "shows no command run"),
        ("Built.\n\n## Evidence\n\n$ ./check.sh\n12 passed\n$ pytest\nexit: 0\n", "`./check.sh`"),
        ("Built.\n\n## Evidence\n\n$ ./check.sh\n12 passed\n\n## Notes\n\nexit: 0\n", "no `exit:`"),
        (
            "Built.\n\n## Evidence\n\n$ uv run pytest -q | grep passed\n12 passed\n",
            "`uv run pytest -q | grep passed` has no `exit:`",
        ),
    ],
)
def test_a_builder_report_without_its_evidence_stops_the_run(
    tmp_path, capsys, text: str, problem: str
) -> None:
    root = _change(tmp_path)
    _report(root, 1, text)
    out = _verdicts(root, capsys)
    assert out["next"] == "stop"
    assert any("build/round-1.md" in p and problem in p for p in out["problems"]), out["problems"]


# 123 R1: what the script can tell changes nothing, and what it can't.
READS = [
    "cat plan.md",
    "grep -n x a ; grep -n x b ; cmp a b",
    "git -C . show HEAD:a",
    "sed -n '1,5p' f",
    "jq '.a | .b' f.json",
    "awk '$2 > 0 {print $1}' f",
    "awk -F, -v n=2 '{print $n}' f",
    "cat a 2>&1",
    "rg -n x src",
    "file x",
    "file -b -m magic x",
    "git diff",
    "git diff --text --no-ext-diff --no-textconv",
    "git log -p --exit-code",
    "git log --format='%H %s'",
    "git show HEAD",
    "git log --no-show-signature -1",
]
NON_READS = [
    "./check.sh",
    "uv run pytest -q | grep passed",
    "sed -i s/a/b/ f",
    "cat a > b",
    "cat $(x)",
    "find . -delete",
    "git diff --output=f",
    "tee f",
    "xargs rm",
    "X=1 cat f",
    "jq . f > g",
    "awk '{print > \"out\"}' f",
    "awk '{print | \"sh\"}' f",
    "awk 'BEGIN{system(\"rm f\")}'",
    "awk -i inplace '{print}' f",
    "awk -f prog.awk f",
    "awk 'BEGIN{system (\"rm f\")}'",
    "cat a >2",
    "cat a > 2",
    "echo hi >> 1",
    "cat a 2>1",
    "cat a &>1",
    "rg --pre ./x y",
    "rg --pre=./x y",
    "rg --pre-glob '*.gz' --pre ./x y",
    "file -C -m magic",
    "file -bC -m magic",
    "file --compile -m magic",
    "file --comp -m magic",
    "git diff --ext-diff",
    "git log -p --ext",
    "git show --textconv HEAD:a",
    "git -C . blame --textc a",
    "git cat-file --textconv HEAD:a",
    "git -c diff.external=./x diff",
    "git log --show-signature",
    "git show --show-signature HEAD",
    "git -C . log -1 --show-signature --oneline",
    "git log --format=%G?",
    "git log --pretty=format:'%h %GS'",
    "git log --pretty=tformat:%GK",
    "git show -s --format='%GG' HEAD",
    "git shortlog --format=%GS",
    "git log --format %G?",
    "git log --pretty %GF",
    "git -c log.showSignature=true log",
]


@pytest.mark.portable
def test_a_read_is_only_what_the_script_can_tell_changes_nothing() -> None:
    """123 R1: `is_read()` passes only the closed allowlist, judged stage by stage; anything it
    can't see into, or that writes, redirects or runs something else, is not a read."""
    wrong = [c for c in READS if not factory.is_read(c)]
    wrong += [c for c in NON_READS if factory.is_read(c)]
    assert not wrong, wrong


@pytest.mark.portable
def test_a_read_showing_its_output_needs_no_exit() -> None:
    """123 R2: a read followed by a non-blank, non-fence line owes no `exit:`, fenced or not."""
    plain = "## Evidence\n\n$ cat plan.md\n# Plan\n$ grep -n x a ; cmp a b\n3:x\n"
    fenced = "## Evidence\n\n```\n$ git -C . show HEAD:a\nline\n```\n"
    assert factory.read_evidence(plain, "r") == []
    assert factory.read_evidence(fenced, "r") == []


@pytest.mark.portable
def test_a_read_naming_a_mark_is_still_a_read() -> None:
    """135: a filed reply names this machine's paths by `<home>` and `<path-to-clone>`, whose `<`
    and `>` are words there, never redirects: a read naming one owes no `exit:`, as the path it
    replaced didn't. A real redirect beside a mark still makes it a non-read."""
    for mark in (factory.HOME_MARK, factory.CLONE_MARK):
        command = f"ls {mark}/.nvm/bin"
        assert factory.is_read(command), command
        text = f"## Evidence\n\n$ {command}\nnode\n"
        assert factory.read_evidence(text, "r") == [], text
        assert not factory.is_read(f"cat {mark}/a > {mark}/b")
        assert not factory.is_read(f"cat {mark}/a >out")


@pytest.mark.portable
def test_a_silent_read_still_needs_its_exit() -> None:
    """123 R3: a read that prints nothing, before the next `$` or the end, a fence or a blank line
    all it shows, still owes its exit: the exit is its only result."""
    for text in (
        "## Evidence\n\n$ cmp a b\n$ ./check.sh\n1 passed\nexit: 0\n",
        "## Evidence\n\n```\n$ cmp a b\n\n```\n",
    ):
        assert factory.read_evidence(text, "r") == ["r: `cmp a b` has no `exit:` line"], text


@pytest.mark.portable
def test_evidence_citing_the_gate_record_is_a_read() -> None:
    """155 R10: a reviewer's evidence may cite the gate's record by reading it, which owes no
    exit; a run of `factory.py check` is a command like any other, and owes its own."""
    record = ".sdlc/work/008-reopen-drafts/build/round-1.gate.md"
    for cite in (f"cat {record}", f"head -n 3 {record}"):
        text = f"## Evidence\n\n$ {cite}\nGATE: PASS\n"
        assert factory.read_evidence(text, "r") == [], cite
    run = "uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 008"
    assert factory.read_evidence(f"## Evidence\n\n$ {run}\n12 passed\n", "r") == [
        f"r: `{run}` has no `exit:` line"
    ]


FACTORY = ROOT / "plugins" / "factory"
# The wordings that told an agent a read may leave its `exit:` off (bug 2026-11-21-35).
EXEMPTIONS = ("owes no `exit:`", "owe no `exit:`", "unless it is a read", "needs no `exit:`")


@pytest.mark.portable
def test_no_agent_prompt_lets_a_read_leave_its_exit_off() -> None:
    """215, 244 R12: no prompt, the mend's included, says a read may leave its `exit:` off; since
    244 every agent whose reply ends with `## Evidence` cites each command exactly as it ran it,
    the script reading its exit from the session, and the gate record is cited like any command."""
    prompts = sorted((FACTORY / "agents").glob("*.md")) + [FACTORY / "prompts" / "mend.md"]
    owing = []
    for path in prompts:
        text = " ".join(path.read_text(encoding="utf-8").split())
        for said in EXEMPTIONS:
            assert said not in text, f"{path.name} says {said!r}"
        if "with `## Evidence`" in text:
            owing.append(path.name)
            assert "exactly as you ran it" in text, path.name
    assert owing == ["builder.md", "resolver.md", "reviewer-behaviour.md"], owing
    behaviour = " ".join((FACTORY / "agents" / "reviewer-behaviour.md").read_text("utf-8").split())
    assert "round-N.gate.md` in a shell and cite it as you ran it" in behaviour
    mend = (FACTORY / "prompts" / "mend.md").read_text(encoding="utf-8")
    assert "exactly as you ran it" in mend


@pytest.mark.portable
def test_todays_stopped_commands_with_their_exits_read_clean() -> None:
    """215: the three commands that stopped runs on 2026-11-21 for a missing `exit:` read clean
    with one, and each is still flagged without it: the script's rule didn't loosen."""
    stopped = (
        "cat .sdlc/work/008-reopen-drafts/build/round-1.gate.md (head)",
        "gh run view 123 --log-failed | grep FAILED",
        "uv run --quiet --script <path-to-clone>/scripts/sdlc.py vet",
    )
    for command in stopped:
        with_exit = f"## Evidence\n\n$ {command}\nsome output\nexit: 0\n"
        assert factory.read_evidence(with_exit, "r") == [], command
        without = f"## Evidence\n\n$ {command}\nsome output\n"
        assert factory.read_evidence(without, "r") == [f"r: `{command}` has no `exit:` line"]


def test_a_builders_read_needs_no_exit(tmp_path, capsys) -> None:
    """123 R6: the builder's report goes through the same parser: its gate shows its exit, a read
    after it shows only its output, and the run goes on to review."""
    root = _change(tmp_path)
    evidence = "$ ./check.sh\n12 passed\nexit: 0\n$ cat plan.md\n# Plan\n"
    _report(root, 1, f"Built.\n\n## Evidence\n\n{evidence}")
    out = _verdicts(root, capsys)
    assert (out["next"], out["problems"]) == ("review", []), out


def test_a_report_showing_each_command_and_its_exit_goes_on(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    fenced = "```\n$ ./check.sh\n12 passed\nexit: 0\n$ uv run pytest -q\n3 failed\nexit: 1\n```\n"
    _report(root, 1, f"Built.\n\n## Evidence\n\n{fenced}")
    out = _verdicts(root, capsys)
    assert (out["next"], out["problems"]) == ("review", []), "a failing exit is evidence too"


def test_only_the_newest_report_owes_evidence(tmp_path, capsys) -> None:
    """A run started before the rule keeps its old reports; the next one is checked."""
    root = _change(tmp_path)
    _report(root, 1, "Built before evidence was asked for.\n")
    _round(root, 1, code="CHANGES")
    _verified(root, 1, kept=["code: code fix 1"])
    _build_report(root, 2)
    assert _verdicts(root, capsys)["next"] == "review"


def test_the_behaviour_check_owes_evidence_too(tmp_path, capsys) -> None:
    root = _change(tmp_path)
    _round(root, 1)
    reply = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "behaviour.md"
    reply.write_text("VERDICT: PASS\n\n## Notes\n\nIt ran fine.\n")
    out = _verdicts(root, capsys)
    assert out["next"] == "stop"
    assert any("reviews/round-1/behaviour.md" in p for p in out["problems"]), out["problems"]


@pytest.mark.parametrize(
    "exit_line, missing",
    [
        ("exit: 2 (hook refusal; the command did not run)", False),
        ("exit: 0 # ok", False),
        ("exit: 1", False),
        ("exit: nonzero (task failed)", True),
        ("exit: not run (blocked by the guard hook)", True),
        ("exit: 2x", True),
    ],
)
def test_an_exit_with_a_note_after_its_code_is_an_exit(
    tmp_path, capsys, exit_line: str, missing: bool
) -> None:
    """232: a behaviour check's `exit:` with a note after its code is read; one with no code
    still names the missing exit, since the code is what the evidence proves."""
    root = _change(tmp_path)
    _round(root, 1)
    reply = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "behaviour.md"
    reply.write_text(f"VERDICT: PASS\n\n## Evidence\n\n$ ./check.sh\n{exit_line}\n")
    out = _verdicts(root, capsys)
    named = [p for p in out["problems"] if "`./check.sh` has no `exit:`" in p]
    assert bool(named) is missing, out["problems"]
    assert (out["next"] == "stop") is missing, out


def test_a_host_s_own_reviewers_are_kept_and_behaviour_is_one_it_can_name(tmp_path) -> None:
    (tmp_path / ".sdlc").mkdir()
    config = tmp_path / ".sdlc" / "factory.toml"
    config.write_text('reviewers = ["code", "test"]\n', encoding="utf-8")
    assert factory.load_config(tmp_path)[0]["reviewers"] == ["code", "test"]
    config.write_text('reviewers = ["behaviour"]\n', encoding="utf-8")
    cfg, warnings = factory.load_config(tmp_path)
    assert cfg["reviewers"] == ["behaviour"] and warnings == []
    assert factory.max_runs(factory.load_config(tmp_path / "none")[0]) == 29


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
    "an arbiter weighs each round's findings, the approver decides, at most 29 agent runs, agents "
    "in auto, all left uncommitted at stage: test?"
)


def _question(root: Path, capsys) -> str | None:
    _, out = _run(capsys, factory.cmd_start, root, "008", "build")
    return out["question"]


def test_start_words_the_build_question_without_a_spec(tmp_path, capsys) -> None:
    """The plain form, word for word as the skill held it: no gate, no sensitive list, no `[ui]`."""
    root = _change(tmp_path, 1, "plan")
    assert _question(root, capsys) == (
        f"Run the factory on {NAME}: the builder plans and builds it, with no gate configured, "
        "code, security, test and behaviour review it in up to 3 rounds, "
        + TAIL
        + " (yes / change the reviewers or rounds / no)"
    )


def test_the_build_question_names_the_base_branch_s_gate_and_light_depth(tmp_path, capsys):
    """The gate clause and the light parenthesis come from the base branch's config alone."""
    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    root = _change(tmp_path, 1, "plan", config=config)
    assert _question(root, capsys) == (
        f"Run the factory on {NAME}: the builder plans and builds it, the base branch's gate "
        "./check.sh runs on each build before any reviewer (up to 2 fixes a round), code, "
        "security, test and behaviour review it in up to 3 rounds (or code and behaviour in up "
        "to 2 rounds, plus one docs-only round when the last keeps only doc changes, when the "
        "diff touches no sensitive path), " + TAIL + " (yes / change the reviewers or rounds / no)"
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
        "reviewers, which start npm run dev, an arbiter"
    )
    assert (clause in _question(root, capsys)) is (missing is None)


def test_the_build_question_asks_to_write_a_spec_draft(tmp_path, capsys) -> None:
    root = _change(tmp_path, 2, "plan")
    assert _question(root, capsys) == (
        f"Write this spec and run the factory on {NAME}: the builder plans and builds it, with no "
        "gate configured, code, security, test and behaviour review it in up to 3 rounds, "
        + TAIL
        + " (yes / revise a requirement / change the reviewers or rounds / no)"
    )


def test_the_build_question_sends_an_escalated_change_back(tmp_path, capsys) -> None:
    root = _change(tmp_path, 1, "test")
    _escalated(root)
    assert _question(root, capsys) == (
        f"Send {NAME} back to the factory: decision.md kept as decision-1.md, the builder rebuilds "
        "from round 4 with the approver's reasons, with no gate configured, code, security, test "
        "and behaviour review it in up to 3 more rounds, an arbiter weighs each round's findings, "
        "the approver decides again, at most 29 agent runs, agents in auto, all left uncommitted "
        "at stage: test? (yes / change the reviewers or rounds / no)"
    )


def test_the_build_question_carries_on_an_upgraded_run(tmp_path, capsys) -> None:
    root, folder = _tier1_run(tmp_path, config='[review]\nsensitive = ["src/auth/"]\n')
    _upgraded(root, folder)
    assert _question(root, capsys) == (
        f"Write this spec and carry on {NAME}'s factory run as Tier 2: the builder, resumed, "
        "rewrites plan.md against it and builds round 2, with no gate configured, code, security, "
        "test and behaviour review it in up to 3 more rounds (or code, test and behaviour in up "
        "to 2 rounds, plus one docs-only round when the last keeps only doc changes, when the "
        "diff touches no sensitive path), an arbiter weighs each round's "
        "findings, the approver decides, at most 29 more agent runs, agents in auto, all left "
        "uncommitted at stage: test? (yes / revise a requirement / change the reviewers or "
        "rounds / no)"
    )


def test_no_build_question_for_a_refusal_or_a_tier_1_spec(tmp_path, capsys) -> None:
    root = _change(tmp_path, 2, "test")
    assert _question(root, capsys) is None, "a test change with no decision is refused"
    _, out = _run(capsys, factory.cmd_start, _change(tmp_path / "b", 1, "plan"), "008", "spec")
    assert out["refusals"] and out["question"] is None, "a Tier 1 change has no spec to ask about"
    code, out = _run(
        capsys, factory.cmd_start, _change(tmp_path / "c", branch="main-ish"), "008", "build"
    )
    assert code == 1 and out["question"] is None, "no worktree of its own"


def test_start_words_the_spec_question(tmp_path, capsys) -> None:
    """2026-11-18-10: the spec gate's question is the script's, as the build gate's is."""
    _, out = _run(capsys, factory.cmd_start, _change(tmp_path, 2, "plan"), "008", "spec")
    assert out["question"] == (
        f"Write this as .sdlc/work/{NAME}/spec.md and advance the change to stage: design? "
        "(yes / revise a requirement)"
    )


def test_no_build_question_without_a_base_branch(tmp_path, capsys) -> None:
    """125: the gate and depth clauses are the base branch's, so with none `start` refuses rather
    than word a question saying there is no gate."""
    root = _change(tmp_path, 1, "plan")
    _git(root, "branch", "-q", "-m", "main", "trunk")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 1 and out["question"] is None
    assert "no base branch: set [git] base in .sdlc/config.toml" in out["refusals"]


# ---------------------------------------------------------------- the build gate's preview (210)


def _preview(root: Path, capsys, purpose: str = "build") -> dict:
    _, out = _run(capsys, factory.cmd_start, root, "008", purpose)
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
        "(code and behaviour), plus one docs-only round; at most 29 agent runs"
    )
    for at, level in ((2, "full"), (3, "light")):
        models = out["models_at"][level]
        assert lines[at] == f"Models, {level}: " + ", ".join(f"{r} {m}" for r, m in models.items())
    assert set(out["models_at"]["full"]) == set(factory.ROLES)
    assert len(lines) == 4


def test_start_previews_no_gate(tmp_path, capsys) -> None:
    out = _preview(_change(tmp_path, 1, "plan"), capsys)
    assert out["preview"].splitlines()[0] == "Gate: no gate configured"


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


def test_no_preview_for_spec_or_a_refusal(tmp_path, capsys) -> None:
    out = _preview(_change(tmp_path, 2, "plan"), capsys, "spec")
    assert out["question"] and out["preview"] is None, "the draft doesn't exist yet"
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
    step = root / ".sdlc" / "work" / NAME / factory.STEP
    assert out["limit"] == 3 and factory.read_step(step.read_text("utf-8"))["limit"] == 3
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
    assert "nits" not in prompt


def test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full(tmp_path, capsys):
    """271 R11: with `[light] rounds` equal to `rounds`, or no sensitive list, neither the
    question nor the preview names a docs round, which can't happen there."""
    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    root = _change(tmp_path / "equal", 1, "plan", config=config)
    _on_base(root, "rounds = 2\n")
    out = _preview(root, capsys)
    assert "(or code and behaviour in up to 2 rounds when the diff touches no" in out["question"]
    assert "docs-only" not in out["question"] and "docs-only" not in out["preview"]
    out = _preview(_change(tmp_path / "unlisted", 1, "plan"), capsys)
    assert "docs-only" not in out["question"] and "docs-only" not in out["preview"]


def test_readme_names_the_docs_round() -> None:
    """271 R13: the *Depth follows risk* bullet says when a light run gets its docs round and
    when it exhausts."""
    text = " ".join((ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").split())
    bullet = text.split("**Depth follows risk.**")[1].split("### ")[0]
    assert "one docs-only round" in bullet and "the docs reviewer alone" in bullet
    assert "`[light] rounds` is below `rounds`" in bullet
    assert "exhausts" in bullet and "a docs round that strays" in bullet.lower()
