"""The docs reviewer (227): its place in the roster, the docs it reads from the base branch, the
rule that calls it into a round, and the prompt that names its docs and stale lines.

`factory.py` is loaded by path, once, in `factory_helpers.py`. Each test builds a scratch repo
on a change branch with its folder, as `/sdlc:intent` leaves one, so nothing here runs an agent.
"""

from __future__ import annotations

import re
from pathlib import Path

import frontmatter
import pytest
from factory_helpers import (
    LISTED,
    NAME,
    ROOT,
    _build_report,
    _change,
    _git,
    _review,
    _run,
    _touch,
    _verdicts,
    _verified,
    factory,
    sdlc,
)


def _docs_on_main(root: Path, docs: str, *files: tuple[str, str]) -> None:
    """Commit a `[docs]` table on the base branch's `.sdlc/config.toml`, and `files`, then bring the
    change's branch up to it."""
    _git(root, "checkout", "-q", "main")
    config = root / ".sdlc" / "config.toml"
    config.parent.mkdir(exist_ok=True)
    before = config.read_text(encoding="utf-8") if config.is_file() else ""
    config.write_text(before + docs, encoding="utf-8")
    for path, text in files:
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text, encoding="utf-8")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "docs")
    _git(root, "checkout", "-q", NAME)
    _git(root, "merge", "-q", "--ff-only", "main")


def _joins(root: Path) -> bool:
    base = factory._base(root)
    docs = factory.reviewed_docs(root, base)
    return factory.docs_review(docs, [], factory._changed_paths(root, base), root)


# ---------------------------------------------------------------- R1–R3: the roster


def test_docs_is_a_reviewer_on_sonnet() -> None:
    """R1: in every copy of the roster, on sonnet unless `models` says otherwise."""
    assert (
        "docs" in factory.run_records.REVIEWERS
        and "docs" in factory.ROLES
        and "docs" in factory.SCALED
    )
    assert sdlc.AGENT_ROLES == factory.run_records.REVIEWERS
    cfg = factory.load_config(Path("/nonexistent"))[0]
    assert factory.model_for("docs", cfg, 2, "full") == "sonnet"
    assert factory.model_for("docs", {**cfg, "models": {"docs": "opus"}}, 2, "full") == "opus"
    agent = (ROOT / "plugins" / "factory" / "agents" / "reviewer-docs.md").read_text("utf-8")
    assert "model: sonnet" in agent and "tools: Read, Grep, Glob, Bash, PowerShell\n" in agent


def test_an_untagged_docs_finding_is_context() -> None:
    """R2."""
    assert factory.finding_pass("docs", "docs/a.md:3: x") == ("context", "docs/a.md:3: x")


def test_docs_is_never_chosen_in_a_reviewers_list(tmp_path) -> None:
    """R3: named in either list, it warns and is dropped."""
    root = _change(tmp_path)
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text(
        'reviewers = ["code", "docs"]\n[light]\nreviewers = ["docs", "code"]\n', encoding="utf-8"
    )
    cfg, warnings = factory.load_config(root)
    assert cfg["reviewers"] == ["code"] and cfg["light"]["reviewers"] == ["code"]
    assert "'docs' joins on its own, never in reviewers" in warnings
    assert "'docs' joins on its own, never in light.reviewers" in warnings


def test_a_light_run_that_ran_docs_stays_light(tmp_path, capsys) -> None:
    """R3: `docs` never makes a run's depth full."""
    root = _change(tmp_path, 1, config=LISTED)
    _touch(root, "src/a.py")
    _build_report(root, 1)
    light = ["code", "behaviour", "docs"]
    out = _verdicts(root, capsys)
    assert (out["depth"], out["missing"]) == ("light", light)
    for role in light:
        _review(root, 1, role, "VERDICT: CHANGES", f"src/a.py:1: {role} fix")
    _verified(root, 1, kept=[f"{r}: src/a.py:1: {r} fix" for r in light])
    _build_report(root, 2)
    out = _verdicts(root, capsys)
    assert out["depth"] == "light", "the docs review never makes a run full"
    assert out["missing"] == light


# ---------------------------------------------------------------- R5: the list


def test_with_nothing_set_the_list_is_today_s_context_default(tmp_path) -> None:
    """R5: the copy is pinned to `sdlc.py`'s default, and a host with no `[docs]` gets it."""
    assert tuple(sdlc.CONFIG_KEYS["docs"]["context"]) == factory.CONTEXT_DEFAULT
    root = _change(tmp_path)
    assert factory._docs_at(root, "main") == (list(factory.CONTEXT_DEFAULT), [])


def test_a_reviewed_folder_names_every_file_under_it(tmp_path) -> None:
    """R5: an entry ending in `/` is a folder; any other a glob."""
    root = _change(tmp_path)
    _docs_on_main(
        root,
        '[docs]\ncontext = ["AGENTS.md"]\nreviewed = ["site/", "docs/*.md"]\n',
        ("AGENTS.md", "agents\n"),
        ("site/a.md", "a\n"),
        ("site/deep/b.md", "b\n"),
        ("docs/c.md", "c\n"),
        ("docs/c.txt", "c\n"),
    )
    assert factory._docs_at(root, "main") == (["AGENTS.md"], ["site/", "docs/*.md"])
    assert factory.reviewed_docs(root, "main") == [
        "AGENTS.md",
        "docs/c.md",
        "site/a.md",
        "site/deep/b.md",
    ]


def test_a_change_can_t_take_its_own_docs_out_of_review(tmp_path) -> None:
    """R5: the checkout's `[docs]` is never read."""
    root = _change(tmp_path)
    _docs_on_main(root, '[docs]\nreviewed = ["site/"]\n', ("site/a.md", "a\n"))
    (root / ".sdlc" / "config.toml").write_text("[docs]\nreviewed = []\n", encoding="utf-8")
    assert factory._docs_at(root, "main")[1] == ["site/"]
    assert "site/a.md" in factory.reviewed_docs(root, "main")


# ---------------------------------------------------------------- R4, R11: the join


def test_a_changed_reviewed_doc_calls_it_in(tmp_path) -> None:
    """R4 (a): even under `tests/`, a reviewed doc that changed."""
    root = _change(tmp_path)
    _docs_on_main(root, '[docs]\nreviewed = ["tests/docs/"]\n', ("tests/docs/a.md", "a\n"))
    _touch(root, "tests/docs/a.md")
    assert _joins(root)


SITE = '[docs]\nreviewed = ["site/*.md"]\n'


def test_a_doc_naming_a_changed_path_calls_it_in(tmp_path) -> None:
    """R4 (b): by its path, or by its file name alone; a reviewed doc that names neither leaves a
    test-only diff alone. The doc is no `CLAUDE.md` or `AGENTS.md`, which (c) calls in for any
    path below it, the repo's root included (502 R18)."""
    for name, text, touched, joins in (
        ("path", "Run tests/test_a.py first.\n", "tests/test_a.py", True),
        ("file", "Run test_b.py first.\n", "tests/unit/test_b.py", True),
        ("neither", "Run the suite first.\n", "tests/test_c.py", False),
    ):
        root = _change(tmp_path / name)
        _docs_on_main(root, SITE, ("site/a.md", text))
        _touch(root, touched)
        assert _joins(root) is joins, name


def test_a_claude_md_above_a_changed_path_calls_it_in(tmp_path) -> None:
    """R4 (c)."""
    root = _change(tmp_path)
    _docs_on_main(root, "", ("tests/CLAUDE.md", "how the tests run\n"))
    _touch(root, "tests/test_a.py")
    assert _joins(root)


def test_a_run_that_ran_docs_keeps_running_it(tmp_path) -> None:
    """R4 (d): a rework that touches only `tests/` keeps the review."""
    root = _change(tmp_path)
    _touch(root, "tests/test_a.py")
    base = factory._base(root)
    changed = factory._changed_paths(root, base)
    docs = factory.reviewed_docs(root, base)
    assert not factory.docs_review(docs, [], changed, root)
    rounds = [{"round": 1, "reviews": {"code": {}, "docs": {}}}]
    assert factory.docs_review(docs, rounds, changed, root)


@pytest.mark.parametrize(
    ("docs", "files", "touched", "joins"),
    [
        ("", (), "src/a.py", True),
        ("", (), "tests/test_a.py", False),
        (SITE, (("site/a.md", "Run test_a.py.\n"),), "tests/unit/test_a.py", True),
        (SITE, (("site/a.md", "Run the suite.\n"),), "tests/unit/test_a.py", False),
        ("", (("tests/CLAUDE.md", "the tests\n"),), "tests/test_a.py", True),
        ('[docs]\nreviewed = ["tests/docs/"]\n', (("tests/docs/a.md", "a\n"),), "tests/docs/a.md",
         True),
        ('[docs]\nreviewed = ["site/*.md"]\n', (("site/a.md", "see tests/test_b.py\n"),),
         "tests/test_b.py", True),
    ],
)  # fmt: skip
def test_ship_and_the_factory_join_by_the_same_rule(tmp_path, docs, files, touched, joins) -> None:
    """R4, R9: `factory.py`'s `docs_review()` and `sdlc.py`'s `_docs_applies()` are copies of one
    rule, clauses (a), (b), (c) and (e), each over its own reading of the base branch's list; this
    pins them in step."""
    root = _change(tmp_path)
    _docs_on_main(root, docs, *files)
    _touch(root, touched)
    base = factory._base(root)
    changed = factory._changed_paths(root, base)
    in_factory = factory.docs_review(factory.reviewed_docs(root, base), [], changed, root)
    at_ship = sdlc._docs_applies(root, sdlc._docs_list_at(root, base), changed) is None
    assert (in_factory, at_ship) == (joins, joins)


def test_a_path_outside_tests_calls_it_in(tmp_path) -> None:
    """R4 (e): `src/a.py`, which no doc names, joins; `tests/test_a.py` alone, or the change
    folder alone, doesn't."""
    root = _change(tmp_path)
    assert not _joins(root), "the change folder alone"
    _touch(root, "tests/test_a.py")
    assert not _joins(root), "only a test no doc names, with no CLAUDE.md above it"
    _touch(root, "src/a.py")
    assert _joins(root)


def test_the_round_expects_docs_whatever_the_lists_say(tmp_path, capsys) -> None:
    """R4, R11: a host whose `reviewers` is `code` alone still has its docs checked, and a round
    is complete only with the docs review."""
    root = _change(tmp_path)
    (root / ".sdlc").mkdir(exist_ok=True)
    (root / ".sdlc" / "factory.toml").write_text('reviewers = ["code"]\n', encoding="utf-8")
    _touch(root, "src/a.py")
    _build_report(root, 1)
    out = _verdicts(root, capsys)
    assert out["missing"] == ["code", "docs"]
    _review(root, 1, "code", "VERDICT: PASS")
    assert _verdicts(root, capsys)["missing"] == ["docs"], "incomplete without it"


# ---------------------------------------------------------------- R6, R7: the prompt


def test_the_prompt_names_the_docs_and_their_stale_lines(tmp_path) -> None:
    """R6: the listed docs that exist, and each doc line naming a path the diff deletes or
    renames."""
    root = _change(tmp_path)
    _docs_on_main(
        root,
        '[docs]\ncontext = ["AGENTS.md", "CLAUDE.md"]\nreviewed = ["site/"]\n',
        ("AGENTS.md", "intro\nsee src/old.py for it\n"),
        ("site/a.md", "src/gone.py\n"),
        ("src/old.py", "def old():\n    return 1\n"),
        ("src/gone.py", "GONE = 'a different file'\n"),
    )
    _git(root, "mv", "src/old.py", "src/new.py")
    _git(root, "rm", "-q", "src/gone.py")
    text = factory.docs_prompt(root, "main")
    assert text.startswith(" Docs: AGENTS.md, site/a.md.")
    assert "AGENTS.md:2 names src/old.py, renamed to src/new.py" in text
    assert "site/a.md:1 names src/gone.py, deleted" in text
    assert "CLAUDE.md" not in text, "a listed doc that doesn't exist isn't named"
    root = _change(tmp_path / "two")
    assert factory.docs_prompt(root, "main").endswith("Stale lines: none.")


DOCS_TEXT = " Docs: AGENTS.md. Stale lines: AGENTS.md:2 names src/old.py, renamed to src/new.py."


@pytest.mark.parametrize(
    "task, role",
    [("review", "docs"), ("land-review", "docs"), ("reask", "docs"), ("land-reask", "docs"),
     ("review", "code")],
    ids=["review", "land-review", "reask", "land-reask", "code"],
)  # fmt: skip
def test_the_docs_reviewers_session_prompt_names_its_docs(
    tmp_path, capsys, monkeypatch, task, role
) -> None:
    """514 R3, R4: each task that reviews ends the docs reviewer's session prompt, as `agent`
    hands it to `claude -p`, with the base branch's docs and the lines the diff left stale; the
    code reviewer's names neither. `review` runs the real `_task()`; the landing's and the reasks'
    stand in for it, as `tests/test_machine.py`'s `_agent_task()` does, since the text is added
    after it. The expected text is written out, never built by `docs_prompt()`."""
    root = _change(tmp_path)
    _docs_on_main(
        root,
        '[docs]\ncontext = ["AGENTS.md"]\n',
        ("AGENTS.md", "intro\nsee src/old.py for it\n"),
        ("src/old.py", "def old():\n    return 1\n"),
    )
    _git(root, "mv", "src/old.py", "src/new.py")
    _build_report(root, 1)
    folder = root / ".sdlc" / "work" / NAME
    if task != "review":
        rel = "land-1" if task.startswith("land") else "round-1"
        (folder / "reviews" / rel).mkdir(parents=True, exist_ok=True)
        target = folder / "reviews" / rel / f"{role}.md"
        monkeypatch.setattr(factory, "_task", lambda *a, **k: ("Review it.", target, False))
    calls = []
    reply = (0, ["VERDICT: PASS"], None, None)
    monkeypatch.setattr(factory, "_claude", lambda argv, cwd: calls.append(argv) or reply)
    _run(capsys, factory.cmd_agent, root, "008", task, role, None)
    [argv] = calls
    prompt = argv[argv.index("-p") + 1]
    if role == "docs":
        assert prompt.endswith(DOCS_TEXT), prompt
    else:
        assert " Docs: " not in prompt and "Stale lines:" not in prompt, prompt


def test_the_code_reviewer_has_no_context_pass() -> None:
    """R7: the two never raise the same line."""
    agent = (ROOT / "plugins" / "factory" / "agents" / "reviewer-code.md").read_text("utf-8")
    assert "**Context.**" not in agent and "[docs] context" not in agent
    assert "`[context]`" not in agent


# ---------------------------------------------------------------- R12: the docs that say so


def _read(rel: str) -> str:
    return " ".join((ROOT / rel).read_text(encoding="utf-8").split())


def test_reference_names_every_docs_key() -> None:
    """R12.2: every `[docs]` key `config` knows is named, as `docs.<key>` or in the `[docs]`
    example, and `docs.reviewed` both ways."""
    text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    example = text.split("\n[docs]\n", 1)[1].split("\n\n", 1)[0]
    named = [k for k in sdlc.CONFIG_KEYS["docs"] if f"docs.{k}" in text or f"\n{k} = " in example]
    assert named == list(sdlc.CONFIG_KEYS["docs"])
    assert "`docs.reviewed`" in text and "\nreviewed = [" in example


def test_the_factory_readme_has_a_row_for_every_reviewer() -> None:
    """R12.3."""
    rows = {
        line.split("|")[1].strip(): line
        for line in (ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").splitlines()
        if line.startswith("| `")
    }
    assert [r for r in factory.run_records.REVIEWERS if f"`reviewer-{r}`" not in rows] == []
    docs = rows["`reviewer-docs`"]
    assert "sonnet" in docs and "joins on its own" in docs, docs
    assert "context docs" not in rows["`reviewer-code`"], "the code reviewer reads no docs now"


def test_the_build_skill_says_docs_joins_on_its_own() -> None:
    """R12.5."""
    assert "`docs`, which joins on its own" in _read("plugins/factory/skills/build/SKILL.md")


def test_agents_md_names_every_core_agent() -> None:
    """R12.6: each `agents/*.md` as `sdlc:<stem>`."""
    text = _read("AGENTS.md")
    stems = [p.stem for p in sorted((ROOT / "agents").glob("*.md"))]
    assert "docs" in stems and [s for s in stems if f"sdlc:{s}" not in text] == []
    assert "four more core agents, `sdlc:security`, `sdlc:docs`, `sdlc:ui` and `sdlc:ux`" in text


def _tree_path(path: str) -> re.Pattern:
    """A path in the README's tree as a pattern, each `<…>` in it standing for any name."""
    parts = re.split(r"(<[^>]+>)", path)
    return re.compile("".join(".+" if p.startswith("<") else re.escape(p) for p in parts if p))


def test_the_readme_names_every_run_record() -> None:
    """507 R9: the tree under the README's `## What it leaves in the change's folder` names every
    record path `run_records.py` defines inside a change's folder, each top-level `Path` whose first
    part is `runs` or `build`; a tree path's `<…>` stands for any name, so `runs/<agent>.sessions`
    names `runs/builder.sessions`."""
    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    section = readme.split("\n## What it leaves in the change's folder\n", 1)[1]
    tree = section.split("```\n", 2)[1]
    named = [_tree_path(m.group(1)) for m in re.finditer(r"^  (\S+)", tree, re.M)]
    records = {
        name: value.as_posix()
        for name, value in vars(factory.run_records).items()
        if name.isupper() and isinstance(value, Path) and value.parts[:1] in (("runs",), ("build",))
    }
    assert len(records) > 10, records
    missing = sorted(f"{name} ({rel})" for name, rel in records.items()
                     if not any(n.fullmatch(rel) for n in named))  # fmt: skip
    assert not missing, f"the README's tree leaves out {missing}"


def test_the_readme_names_every_way() -> None:
    """264 R15: the factory README's account of a stopped run, its `stop` row and its
    `runs/stopped.md` line, names every way `WAYS` holds."""
    lines = (ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").splitlines()
    # 456 R14: the patch round's table, after the loop's, has a `stop` row of its own.
    loop = "\n".join(lines).split("<!-- patch steps -->")[0].splitlines()
    [row] = [line for line in loop if line.startswith("| `stop` |")]
    at = next(i for i, line in enumerate(lines) if line.strip().startswith("runs/stopped.md"))
    record = " ".join(lines[at : at + 3])
    assert [w for w in factory.WAYS if f"`{w}`" not in row] == [], row
    assert [w for w in factory.WAYS if w not in record] == [], record


# ---------------------------------------------------------------- a person's direction (273)


def test_the_direction_part_says_a_departure_is_a_blocking_decision() -> None:
    """273 R9, 517 R16: the `direction` part and the builder's own file both say a direction that
    departs from a numbered requirement is a blocking decision, `change R<n> to:` (or `drop R<n>`)
    first and `keep R<n>` second, never `follow R<k> over R<n>`, and never an edit of `spec.md`."""
    part = factory._prompt_file("common")["direction"]
    builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
    section = builder.split("## Decisions that aren't yours", 1)[1].split("\n## ", 1)[0]
    for text in (part, " ".join(section.split())):
        assert "its first option `change R<n> to: <the requirement, reworded" in text, text
        assert "or `drop R<n>` when the direction removes it" in text, text
        assert "its second `keep R<n>`" in text, text
        assert "follow R<k> over R<n>" not in text, text
        assert "[blocking]" in text and "never edits spec.md" in text.replace("`", "")
        assert "Tier 1's Approach" in text


def test_the_build_skill_writes_directions_as_the_persons_line() -> None:
    """273 R10, 378 R15: the build skill has the person's words written as their direction line,
    by `tell`, and runs the step that sends them."""
    skill = _skill_text(BUILD_SKILL)
    assert "- [x] R<n> (person, direction): <their words>" in skill
    assert "factory.py agent <NNN> --task direct\n" in skill
    # 508: the section is `words.md`'s, a side file whose sections are `## `.
    words = (BUILD_SKILL.parent / "words.md").read_text(encoding="utf-8")
    assert "\n## Words for a running change\n" in words and "/sdlc-factory:decide" in skill


def test_the_docs_name_round_check() -> None:
    """321 R13: the reference's `[commands]` example and *Three commands, three questions*, and
    the factory README, each name `round_check`."""
    text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    example = text.split("\n[commands]\n", 1)[1].split("\n\n", 1)[0]
    assert "\nround_check = " in example, example
    questions = text.split("**Three commands, three questions.**", 1)[1].split("\n\n", 1)[0]
    assert "round_check" in questions, questions
    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    assert "round_check" in readme


def test_the_docs_name_the_landing_probe() -> None:
    """365 R13: the factory README, the reference and AGENTS.md each name `[land] probe` and the
    `SDLC-PROBE:` lines it answers with."""
    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "docs" / "REFERENCE.md",
                 ROOT / "AGENTS.md"):  # fmt: skip
        text = " ".join(path.read_text(encoding="utf-8").split())
        assert "[land] probe" in text and "SDLC-PROBE:" in text, path.name
    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    block = readme.split("\n[land]", 1)[1].split("\n\n", 1)[0]
    assert '# probe = "' in block, block


# ---------------------------------------------------------------- directions and findings (378)

FACTORY = ROOT / "plugins" / "factory"
BUILD_SKILL = FACTORY / "skills" / "build" / "SKILL.md"
SCRIPT = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'


def _joined(path: Path) -> str:
    """A file's text with its lines joined and its spaces squeezed, so a rewrap reads alike."""
    return " ".join(path.read_text(encoding="utf-8").split())


def _skill_text(skill: Path) -> str:
    """A skill as it runs (508): its `SKILL.md` and every file beside it, as
    `tests/test_skills.py`'s `_skill_text()` joins them."""
    side = sorted(p for p in skill.parent.glob("*.md") if p.name != "SKILL.md")
    return "\n".join(p.read_text(encoding="utf-8") for p in [skill, *side])


def test_the_direction_part_offers_a_requirement_for_added_scope() -> None:
    """378 R13, 517 R16: the builder's direction prompt, and its own file, raise added scope at
    Tier 2 as a blocking decision whose first option is `add a requirement:`, and keep the
    contradiction rule, offered as `change R<n> to:`, never `follow R<k> over R<n>`."""
    told = factory.direction_text({"directions": [{"id": "R1", "words": "add an archive page"}]})
    for text in (told, _joined(FACTORY / "agents" / "builder.md")):
        assert "Tier 2" in text and "first option is `add a requirement:" in text, text
        assert "`change R<n> to:" in text and "follow R<k> over R<n>" not in text, text


def test_the_direction_part_names_a_clarified_line() -> None:
    """497 R9: the builder's direction part says a direction is the person's word, given or
    approved as shown, and names the `CLARIFIED FROM` line under one; no directed part of the
    reviewer's, arbiter's or approver's prompt still says "in their own words"."""
    told = factory.direction_text({"directions": [{"id": "R1", "words": "add an archive page"}]})
    assert "CLARIFIED FROM" in told and "approved by them as shown" in told, told
    assert "in their own words" not in told, told
    for name in ("review", "arbitrate", "approve"):
        part = factory._prompt_file(name)["directed"]
        assert "in words they gave or approved as shown" in part, (name, part)
        assert "in their own words" not in part, (name, part)


def test_every_raising_prompt_names_the_finding_line() -> None:
    """378 R13: the builder and every reviewer, the behaviour check among them, say when to write
    a `- FINDING:` line, and that it stops nothing."""
    files = [FACTORY / "agents" / "builder.md", *sorted((FACTORY / "agents").glob("reviewer-*.md"))]
    assert FACTORY / "agents" / "reviewer-behaviour.md" in files
    for path in files:
        text = _joined(path)
        assert "`- FINDING: <what you found" in text and "stops nothing" in text, path.name


def test_the_build_skill_tells_directions_through_the_script() -> None:
    """378 R15: a direction is `Write`n to `runs/tell.md` and written by `tell --to direction`,
    never by `Edit` on decisions.md; a finding is reported once, without a stop, and answered by
    `tell --to <D>`."""
    text = " ".join(_skill_text(BUILD_SKILL).split())
    words = _joined(BUILD_SKILL.parent / "words.md").split("## Words for a running change", 1)[1]
    assert "runs/tell.md" in words and f"{SCRIPT} tell <NNN> --to direction" in words
    assert "Never `Edit` `decisions.md` for a direction" in words
    assert "with `Edit` at the end" not in words
    assert "**Findings.**" in text and "the first time a reading lists it" in text
    assert "without stopping the run" in text and f"{SCRIPT} tell <NNN> --to <D>" in text


def test_the_build_skill_names_the_rewrite_step() -> None:
    """517 R17: the `rewrite` step runs `rewrite`, then `decided`; an answer that changes or drops
    a requirement starts with exactly `change R<n> to:` or `drop R<n>`, its words clarified and a
    drop never; the lookup line names both and the step; `rewrite` is a step of the loop."""
    text = " ".join(_skill_text(BUILD_SKILL).split())
    assert "- **`rewrite`**:" in text
    assert f"{SCRIPT} rewrite <NNN> && {SCRIPT} agent <NNN> --task decided --decision <D>" in text
    assert "**An answer that changes or drops a requirement.**" in text
    assert "`→ decided: change R<n> to:" in text and "`→ decided: drop R<n>" in text
    assert "clarify only the words after `change R<n> to:`, and never a `drop R<n>`" in text
    skill = " ".join(BUILD_SKILL.read_text(encoding="utf-8").split())
    lookup = skill.split("**When the person's answer to a `decide` question", 1)[1]
    lookup = lookup.split("read `answers.md`", 1)[0]
    assert "`change R<n> to:`" in lookup and "`drop R<n>`" in lookup, lookup
    assert "`rewrite`" in lookup, lookup
    rule = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py rewrite *)'
    assert rule in frontmatter.load(BUILD_SKILL)["allowed-tools"]
    assert factory.CHANGE_ANSWER_RE.match("change R2 to: it lists drafts")
    assert factory.DROP_ANSWER_RE.match("drop R2") and "rewrite" in factory.STEPS


def test_the_build_skill_names_the_amend_step() -> None:
    """378 R15, R16: the `amend` step runs `amend`, then `decided`; an answer that adds a
    requirement starts with exactly `add a requirement:`; `amend` is a step of the loop."""
    text = " ".join(_skill_text(BUILD_SKILL).split())
    assert "- **`amend`**:" in text
    assert f"{SCRIPT} amend <NNN> && {SCRIPT} agent <NNN> --task decided --decision <D>" in text
    assert "`→ decided: add a requirement:" in text
    assert factory.AMEND_ANSWER_RE.match("add a requirement: it lists drafts")
    assert "amend" in factory.STEPS
