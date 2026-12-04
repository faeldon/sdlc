"""A seed built in one answer (261): `seed` prepares a private draft folder, the spec-writer drafts
a Tier 2's spec there, `start` asks the one question, and `open-seed`, after the yes, opens the
change through `sdlc.py new` and writes what was shown.

Each test builds a scratch host on `main` with a register, and runs the real `sdlc.py` through
`factory._sdlc()`, as the skill does; agents are stand-ins for `_claude()`.
"""

from __future__ import annotations

import hashlib
import json
from datetime import date
from pathlib import Path

import pytest
from factory_helpers import ROOT, _git, _run, factory, needs_uv, sdlc

IDEA = "2026-12-04-34"
BUG = "2026-12-04-35"
FILED = "2026-12-04-36"
BAD_ISSUE = "2026-12-04-37"
REGISTER = f"""\
# Inbox

> The register.

## [{IDEA}] [idea] Keep reopened drafts

Reopened drafts vanish on reload.

## [{BUG}] [bug] The drafts list crashes

Severity: high
Origin: host

It crashes.

## [{FILED}] [idea] Show kept drafts

Issue: #12, #15

List them.

## [{BAD_ISSUE}] [idea] Trim the drafts list

Issue: soon

Trim it.
"""


def _host(tmp_path: Path, config: str = "") -> Path:
    """A host on `main` with the register above and a `.gitignore` for worktrees, committed."""
    root = tmp_path / "host"
    (root / ".sdlc" / "work").mkdir(parents=True)
    (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
    (root / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    if config:
        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    _git(root, "init", "-q", "-b", "main")
    _git(root, "add", "-A")
    _git(root, "commit", "-q", "-m", "init")
    return root


def _tree(root: Path) -> dict[str, bytes]:
    """Every file under `root` but git's own, by its posix path."""
    return {
        p.relative_to(root).as_posix(): p.read_bytes()
        for p in root.rglob("*")
        if p.is_file() and ".git" not in p.relative_to(root).parts
    }


def _git_state(root: Path) -> dict:
    return {
        "status": _git(root, "status", "--porcelain", "--untracked-files=all"),
        "branches": _git(root, "branch", "--list"),
        "worktrees": _git(root, "worktree", "list", "--porcelain"),
        "head": _git(root, "rev-parse", "HEAD"),
    }


SEEDS = ".sdlc/reports/seeds"
# The one file outside a seed folder the seed path may write: `_reports()`'s `.gitignore`, which
# keeps everything under `.sdlc/reports/` out of git.
REPORTS_IGNORE = ".sdlc/reports/.gitignore"


def _outside(before: dict, after: dict, seed: str) -> dict:
    """The files written, changed or removed outside the seed's folder."""
    inside = f"{SEEDS}/{seed}/"
    keys = (before.keys() | after.keys()) - {REPORTS_IGNORE}
    return {
        k: k in after for k in keys if not k.startswith(inside) and before.get(k) != after.get(k)
    }


# ---------------------------------------------------------------- R1, R2, R12: seed


@needs_uv
def test_seed_prepares_a_private_folder_and_nothing_else(tmp_path, capsys) -> None:
    """R1: `seed` writes `entry.md` in its folder, and nothing else in the checkout or git."""
    root = _host(tmp_path)
    git, files = _git_state(root), _tree(root)
    code, out = _run(capsys, factory.cmd_seed, root, BUG)
    assert code == 0 and out["refusals"] == [], out
    assert out["seed"] == BUG and out["folder"] == f"{SEEDS}/{BUG}"
    assert (out["kind"], out["title"]) == ("bug", "The drafts list crashes")
    assert (out["closes"], out["fixes"], out["origin"]) == ([], [BUG], "host")
    assert out["intent_template"].endswith("templates/intent.md")
    assert out["outcomes"] is None, "no product doc"
    assert (out["ids_from"], out["base"]) == ("local", "main")
    folder = root / SEEDS / BUG
    entry = (folder / "entry.md").read_text(encoding="utf-8")
    assert (
        entry.startswith(f"## [{BUG}] [bug] The drafts list crashes\n") and "It crashes." in entry
    )
    assert f"[{FILED}]" not in entry, "only its own entry"
    assert _git_state(root) == git
    assert _outside(files, _tree(root), BUG) == {}
    assert sorted(p.name for p in folder.iterdir()) == ["entry.md"]

    _, out = _run(capsys, factory.cmd_seed, root, FILED)
    assert (out["closes"], out["fixes"], out["origin"]) == ([12, 15], [], "self"), out


def _refusal_case(root: Path, case: str) -> tuple[Path, str]:
    """Set the host up for refusal `case`; the checkout `seed` runs from and the seed it names."""
    if case == "unknown":
        return root, "2026-01-01-1"
    if case == "taken":
        tree = root.parent / "wt"
        _git(root, "worktree", "add", "-q", "-b", "009-keep-drafts", str(tree))
        folder = tree / ".sdlc" / "work" / "009-keep-drafts"
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(
            f"---\nid: 009\nslug: keep-drafts\ntier: 1\nstage: plan\nidea: {IDEA}\n---\n\n"
            "# 009 — Keep drafts\n",
            encoding="utf-8",
        )
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "009")
        return root, IDEA
    if case == "issue":
        return root, BAD_ISSUE
    if case == "worktree":
        tree = root.parent / "wt"
        _git(root, "worktree", "add", "-q", "-b", "elsewhere", str(tree))
        return tree, IDEA
    if case == "off-base":
        _git(root, "checkout", "-q", "-b", "side")
        return root, IDEA
    if case == "batch":
        return root, f"{IDEA};{BUG}"
    return root, IDEA


@needs_uv
@pytest.mark.parametrize(
    "case, config, why",
    [
        ("unknown", "", "isn't among"),
        ("taken", "", "isn't among"),
        ("issue", "", "Issue:"),
        ("worktree", "", "main checkout"),
        ("off-base", "", "base branch"),
        ("ignored", "", "/sdlc:intent"),
        ("setup", '[commands]\nworktree_setup = "make deps"\n', "/sdlc:intent"),
        ("batch", "", "/sdlc:intent"),
    ],
)
def test_seed_refuses_each_case_writing_nothing(tmp_path, capsys, case, config, why) -> None:
    """R2: each refusal exits 1, writes nothing, and names its way on."""
    root = _host(tmp_path, config)
    if case == "ignored":
        # A host that ignores the folder never tracked it: `check-ignore` reads the index.
        (root / ".gitignore").write_text(".claude/worktrees/\n.sdlc/work/\n", encoding="utf-8")
        _git(root, "rm", "-q", "--cached", ".sdlc/work/inbox.md")
        _git(root, "commit", "-qam", "ignore the work folder")
    where, seed = _refusal_case(root, case)
    git, files = _git_state(root), _tree(root)
    code, out = _run(capsys, factory.cmd_seed, where, seed)
    assert code == 1 and out["refusals"], out
    assert any(why in r for r in out["refusals"]), out["refusals"]
    if case in ("ignored", "setup", "batch"):
        assert any("yes, for the factory" in r for r in out["refusals"]), out["refusals"]
    assert _git_state(root) == git
    assert _tree(root) == files, "nothing written, the reports folder included"


@needs_uv
def test_discard_removes_only_the_seed_folder(tmp_path, capsys) -> None:
    """R12: `--discard` removes the seed's folder and nothing else; refused once `opened`."""
    root = _host(tmp_path)
    _run(capsys, factory.cmd_seed, root, IDEA)
    _run(capsys, factory.cmd_seed, root, BUG)
    (root / SEEDS / IDEA / "intent.md").write_text("---\ntier: 1\n---\n", encoding="utf-8")
    files = _tree(root)
    code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
    assert code == 0 and out["discarded"] is True, out
    assert not (root / SEEDS / IDEA).exists()
    after = _tree(root)
    assert {k for k in files if k not in after} == {
        f"{SEEDS}/{IDEA}/entry.md",
        f"{SEEDS}/{IDEA}/intent.md",
    }
    assert {k: v for k, v in files.items() if k in after} == after, "nothing else changed"
    assert (root / ".sdlc" / "work" / "inbox.md").read_text(encoding="utf-8") == REGISTER
    code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
    assert code == 0 and out["discarded"] is False, "nothing to discard is no refusal"
    (root / SEEDS / BUG / "opened").write_text("010-drafts-crash\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_seed, root, BUG, True)
    assert code == 1 and "open-seed" in out["refusals"][0], out
    assert (root / SEEDS / BUG / "entry.md").is_file()


# ---------------------------------------------------------------- R3: the seed's spec-writer


def _draft(tier: int = 2, slug: str = "keep-drafts", serves: str = "none") -> str:
    """A draft intent as the supervisor writes it into the seed folder."""
    approach = "\n## Approach\n\nKeep them.\n" if tier == 1 else ""
    return (
        f"---\nid: NNN\nslug: {slug}\ntier: {tier}\nstage: plan\ndepends_on:\n"
        f"serves: {serves}\norigin: self\nidea: {IDEA}\n---\n\n"
        "# NNN — Keep reopened drafts\n\n## Problem\n\nReopened drafts vanish on reload.\n\n"
        f"## Outcome\n\n- A reopened draft survives a reload.\n{approach}"
    )


SPEC_REPLY = (
    "Here is the draft.\n\n---\nid: NNN\nslug: keep-drafts\nkind: spec\n---\n\n"
    "# NNN — Keep reopened drafts · spec\n\n## Requirements\n\nR1. A reopened draft survives.\n\n"
    "## Design\n\nOne table.\n---\n\n- Resolved: none.\n"
)


def _seeded(tmp_path: Path, capsys, tier: int = 2, seed: str = IDEA) -> tuple[Path, Path]:
    """A host with `seed` prepared and its draft intent written; the host and the seed folder."""
    root = _host(tmp_path)
    code, out = _run(capsys, factory.cmd_seed, root, seed)
    assert code == 0, out
    folder = root / SEEDS / seed
    (folder / "intent.md").write_text(_draft(tier), encoding="utf-8", newline="\n")
    return root, folder


class Session:
    """A stand-in for `_claude()`: records each call's argv and cwd, replies `reply`."""

    def __init__(self, reply: str = SPEC_REPLY) -> None:
        self.reply, self.calls = reply, []

    def __call__(self, argv, cwd):
        self.calls.append({"argv": argv, "cwd": cwd})
        return 0, [self.reply], None, {"cost_usd": 0.5, "input_tokens": 10}, []


@needs_uv
def test_seed_spec_runs_in_the_main_checkout_and_files_in_the_seed_folder(
    tmp_path, capsys, monkeypatch
) -> None:
    """R3: the spec-writer runs in the main checkout before any change exists, told the seed
    folder and that it isn't opened; its reply, session and figures go to the folder's `runs/`;
    `--revise` and `--recheck` resume it; a missing folder, draft or Tier 2 runs no agent."""
    root, folder = _seeded(tmp_path, capsys)
    session = Session()
    monkeypatch.setattr(factory, "_claude", session)
    git = _git_state(root)
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    assert code == 0, out
    [call] = session.calls
    assert Path(call["cwd"]).resolve() == root.resolve()
    argv = call["argv"]
    assert argv[4] == "sdlc-factory:spec-writer" and "--session-id" in argv
    assert argv[2] == factory.seed_spec_prompt(root, folder, None, False)
    assert f"{SEEDS}/{IDEA}" in argv[2] and factory.prompt_part("spec", "seed") in argv[2]
    assert out["to"] == f"{SEEDS}/{IDEA}/runs/spec-draft.md"
    assert out["questions"] == f"{SEEDS}/{IDEA}/runs/spec-questions.md"
    assert out["preamble"] == "Here is the draft."
    assert out["preview"] == "## Requirements\n\nR1. A reopened draft survives."
    draft = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
    assert draft.startswith("---\nid: NNN\n") and "One table." in draft
    sessions = (folder / "runs" / "spec-writer.sessions").read_text(encoding="utf-8").split()
    assert len(sessions) == 1
    [row] = factory.cost_rows(folder)
    assert (row["role"], row["purpose"], row["cost_usd"]) == ("spec-writer", "spec", 0.5)
    assert _git_state(root) == git, "no branch, worktree, commit or tracked change"

    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] R1 (person, revise): drop the table\n", encoding="utf-8"
    )
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
    assert code == 0, out
    argv = session.calls[-1]["argv"]
    assert argv[2] == factory.prompt_part("spec", "revise", words="drop the table")
    assert argv[-2:] == ["--resume", sessions[0]]
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, True)
    assert code == 0 and session.calls[-1]["argv"][2] == factory.prompt_part("spec", "recheck")
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, "R2", False)
    assert code == 1 and "R2" in out["refusals"][0]

    calls = len(session.calls)
    _run(capsys, factory.cmd_seed, root, BUG)
    code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
    assert code == 1 and "intent.md" in out["refusals"][0], out
    (root / SEEDS / BUG / "intent.md").write_text(_draft(1), encoding="utf-8")
    code, out = _run(capsys, factory.cmd_seed_spec, root, BUG, None, False)
    assert code == 1 and "Tier 2" in out["refusals"][0], out
    code, out = _run(capsys, factory.cmd_seed_spec, root, FILED, None, False)
    assert code == 1 and "seed " + FILED in out["refusals"][0], out
    assert len(session.calls) == calls, "a refusal runs no agent"


@needs_uv
def test_seed_spec_scaffold_matches_render_template(tmp_path, capsys, monkeypatch) -> None:
    """R3: the scaffold the spec-writer fills is the spec template as `sdlc.py`'s
    `render_template()` renders it, `NNN` kept, with the draft's slug and title and today."""
    root, folder = _seeded(tmp_path, capsys)
    monkeypatch.setattr(factory, "_claude", Session())
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    assert code == 0, out
    stamp = date.today().isoformat()
    want, _ = sdlc.render_template(root, "spec.md", "NNN", "keep-drafts", stamp,
                                   "Keep reopened drafts")  # fmt: skip
    assert (folder / "spec.md").read_text(encoding="utf-8") == want


def test_agent_takes_a_seed_only_for_the_spec(tmp_path, monkeypatch) -> None:
    """`agent <seed id>` reaches the seed form for `--task spec` alone."""
    seen = []
    monkeypatch.setattr(factory, "cmd_seed_spec", lambda *a: seen.append(a) or 0)
    args = factory.argparse.Namespace(
        id=IDEA, task="spec", seed=None, role=None, decision=None, revise="R1", recheck=False
    )
    assert factory.cli_agent(tmp_path, args) == 0 and seen == [(tmp_path, IDEA, "R1", False)]
    args.task = "build"
    with pytest.raises(factory.UsageError, match="only --task spec"):
        factory.cli_agent(tmp_path, args)


# ---------------------------------------------------------------- R4, R5, R13: start


def _start(tier: int = 2) -> dict:
    """`start`'s run fields, as the seed form gives them, without a repo."""
    cfg, _ = factory.load_config(Path("/nonexistent"))
    light = {**cfg["light"], "reviewers": factory.light_reviewers(cfg, tier)}
    return {**cfg, "light": light, "max_runs": factory.max_runs(cfg), "seed": IDEA,
            "tier": tier, "slug": "keep-drafts", "spec": tier == 2, "base": "main"}  # fmt: skip


OUTCOMES = [{"id": "O1", "name": "First closed change"}, {"id": "O3", "name": "Few stops"}]


@pytest.mark.portable
def test_seed_question_names_tier_serving_origin_issue_and_spend() -> None:
    """R4: the question opens the seed as a change of its tier, names what it serves and where it
    came from, the issue with GitHub numbering, the worktree, a Tier 2's spec and its spend, and
    then asks `build_question()`'s run clauses, unchanged."""
    start, check, sensitive = _start(2), "./check.sh", ["src/secret/"]
    serving = factory.serving_clause("[O3]", OUTCOMES)
    q = factory.seed_question(start, check, sensitive, serving, "self", "github")
    assert q.startswith(
        f"Open {IDEA} as Tier 2 change NNN-keep-drafts (NNN if still free when created), "
        "serving O3 (Few stops), found here, opening its GitHub issue with this title and "
        "intent, in a new worktree and branch off main, write this spec (the spec-writer's draft "
        "run already spent), and run the factory on it: the builder plans and builds it, the "
        "base branch's gate ./check.sh runs"
    ), q
    clauses = factory.run_clauses(start, check, sensitive)
    assert clauses in q and q.endswith(
        f"{clauses} (yes / edit the intent / revise a requirement / change the tier)"
    )
    assert (
        clauses
        == factory.build_question({**start, "change": "008-x"}, check, sensitive)
        .split("plans and builds it", 1)[1]
        .rsplit(" (yes", 1)[0]
    ), "the run clauses, unchanged"

    start = _start(1)
    q = factory.seed_question(start, None, [], None, "host", "local")
    assert q.startswith(
        f"Open {IDEA} as Tier 1 change NNN-keep-drafts (NNN if still free when created), "
        "found in a host, in a new worktree and branch off main, and run the factory on it"
    ), q
    assert "GitHub" not in q and "spec" not in q.split("run the factory")[0]
    assert q.endswith("(yes / edit the intent / change the tier / no)")
    assert factory.serving_clause("none", OUTCOMES) == "serving no outcome"
    assert factory.serving_clause("[O1, O3]", OUTCOMES) == (
        "serving O1 (First closed change) and O3 (Few stops)"
    )
    assert factory.serving_clause("[O3]", None) is None, "no product doc: no clause"


@pytest.mark.portable
@pytest.mark.parametrize("tier", [1, 2])
def test_seed_question_offers_two_to_four_answers(tier) -> None:
    q = factory.seed_question(_start(tier), "./check.sh", [], "serving no outcome", "self", "local")
    answers = q.rsplit(" (", 1)[1].rstrip(")").split(" / ")
    assert 2 <= len(answers) <= 4 and answers[0] == "yes", answers


DRAFTED_SPEC = (
    "---\nid: NNN\nslug: keep-drafts\nkind: spec\n---\n\n# NNN — Keep reopened drafts · spec\n\n"
    "## Requirements\n\nR1. A reopened draft survives.\n\n## Design\n\nOne table.\n"
)


@needs_uv
def test_seed_start_writes_only_shown(tmp_path, capsys) -> None:
    """R5: `start` in the seed form writes only `shown`, the hashes of what it showed; R4: its
    JSON holds the run's fields, the seed's, and the question and preview the script words."""
    root, folder = _seeded(tmp_path, capsys)
    (folder / "runs").mkdir()
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 1 and "--task spec" in out["refusals"][0], "a Tier 2 needs its spec draft"
    assert not (folder / "shown").exists()
    (folder / "runs" / "spec-draft.md").write_text(DRAFTED_SPEC, encoding="utf-8", newline="\n")
    git, files = _git_state(root), _tree(root)
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0 and out["refusals"] == [], out
    after = _tree(root)
    assert {k for k in after if files.get(k) != after[k]} == {f"{SEEDS}/{IDEA}/shown"}
    assert set(files) <= set(after) and _git_state(root) == git
    shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
    sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
    assert shown == {
        "intent": sha(folder / "intent.md"),
        "spec": sha(folder / "runs" / "spec-draft.md"),
    }
    assert (out["seed"], out["tier"], out["slug"], out["spec"]) == (IDEA, 2, "keep-drafts", True)
    for key in ("reviewers", "rounds", "light", "models_at", "max_runs", "mode", "ui", "base"):
        assert key in out, key
    assert "change" not in out or out["change"] is None
    assert out["question"] == factory.seed_question(out, None, [], None, "self", "local")
    preview = out["preview"]
    assert preview.startswith("id: NNN\nslug: keep-drafts\ntier: 2\n"), preview
    for part in (
        "## Problem\n\nReopened drafts",
        "## Outcome\n\n- A reopened",
        "## Requirements\n\nR1. A reopened draft survives.",
        "Gate: no gate configured",
    ):
        assert part in preview, part  # fmt: skip
    assert "One table." not in preview, "the Requirements alone of the spec"

    (folder / "intent.md").write_text(_draft(1), encoding="utf-8", newline="\n")
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0 and out["spec"] is False and "Requirements" not in out["preview"], out
    assert json.loads((folder / "shown").read_text(encoding="utf-8"))["spec"] is None
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "spec")
    assert code == 1 and out["refusals"], "a seed starts only a build"


def test_start_routes_a_seed_to_its_form(tmp_path, monkeypatch) -> None:
    seen = []
    monkeypatch.setattr(factory, "cmd_seed_start", lambda *a: seen.append(a) or 0)
    args = factory.argparse.Namespace(id=IDEA, purpose="build")
    assert factory.cli_start(tmp_path, args) == 0 and seen == [(tmp_path, IDEA, "build")]


def test_start_by_number_has_no_seed_clause(tmp_path, capsys) -> None:
    """R13: a change by number starts exactly as before: no `seed` key, `build_question()`'s
    question."""
    from factory_helpers import _change

    root = _change(tmp_path, tier=2, stage="design")
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0 and "seed" not in out, out
    assert out["question"] == factory.build_question(out, None, [])
    assert out["question"].startswith("Run the factory on 008-reopen-drafts: the builder plans")


# ---------------------------------------------------------------- R7 to R11: open-seed


SCAFFOLD = (
    "---\nid: 012\nslug: keep-drafts\ntier: 1\nimpact:\nstage: plan\ncreated: 2026-12-04\n"
    "opened: 2026-12-04T09:38Z\nupdated: 2026-12-04\nidea:\ndepends_on:\n---\n\n"
    "# 012 — Keep reopened drafts\n\n## Problem\n\n<what is wrong>\n\n"
    "## Outcome\n\n<what is true>\n"
)


def _body(text: str) -> str:
    """Everything after a file's frontmatter, byte for byte."""
    lines = text.splitlines(keepends=True)
    end = next(i for i, ln in enumerate(lines) if i and ln.strip() == "---")
    return "".join(lines[end + 1 :])


@pytest.mark.portable
def test_seeded_intent_sets_lines_in_place_and_keeps_the_body() -> None:
    """R7: the scaffold's frontmatter line for line (`id: 012` as written), the approved lines
    set in place, no `opened_by:`, then the draft's body with its heading numbered."""
    values = {"idea": IDEA, "serves": "[O3]", "origin": "host", "depends_on": "[009]",
              "closes": "[12, 15]", "fixes": f"[{IDEA}]"}  # fmt: skip
    text = factory.seeded_intent(SCAFFOLD, _draft(1, serves="[O3]"), values, "012")
    head = text.split("\n---\n", 1)[0].splitlines()
    assert head[:9] == SCAFFOLD.splitlines()[:9], "the scaffold's lines kept, in order"
    assert head[1] == "id: 012"
    for key, value in values.items():
        assert f"{key}: {value}" in head, key
    assert not any(line.startswith("opened_by:") for line in head)
    assert _body(text) == _body(_draft(1)).replace("# NNN — ", "# 012 — ", 1)
    assert _body(text).count("# 012") == 1


def _opened(tmp_path: Path, capsys, monkeypatch, tier: int = 1, seed: str = IDEA) -> tuple:
    """A seed drafted, its spec drafted for a Tier 2 (a stand-in session), shown by `start`."""
    root, folder = _seeded(tmp_path, capsys, tier, seed)
    if tier == 2:
        monkeypatch.setattr(factory, "_claude", Session())
        code, out = _run(capsys, factory.cmd_seed_spec, root, seed, None, False)
        assert code == 0, out
    code, out = _run(capsys, factory.cmd_seed_start, root, seed, "build")
    assert code == 0, out
    return root, folder


def _change_of(root: Path, name: str) -> tuple[Path, Path]:
    tree = next(p for p, b in factory.worktrees(root) if b == name)
    return tree, tree / ".sdlc" / "work" / name


@needs_uv
def test_open_seed_writes_the_approved_intent(tmp_path, capsys, monkeypatch) -> None:
    """R7: `open-seed` runs `new` and writes the draft as the change's `intent.md`: `new`'s
    frontmatter with the approved lines set, the body byte for byte, the heading numbered."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 1, FILED)
    draft = (folder / "intent.md").read_text(encoding="utf-8")
    code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
    assert code == 0 and out["refusals"] == [], out
    name = out["change"]
    number = name.split("-")[0]
    assert name.endswith("-keep-drafts")
    tree, change = _change_of(root, name)
    assert Path(out["worktree"]).resolve() == tree.resolve()
    text = (change / "intent.md").read_text(encoding="utf-8")
    assert text.startswith(f"---\nid: {number}\nslug: keep-drafts\ntier: 1\n"), text
    meta = factory.frontmatter(text)
    assert (meta["idea"], meta["closes"], meta["serves"], meta["origin"]) == (
        FILED,
        "[12, 15]",
        "none",
        "self",
    )
    assert "fixes" not in meta and "opened_by" not in meta, "an idea fixes nothing"
    assert meta["stage"] == "plan" and meta["opened"], "new's own lines kept"
    assert _body(text) == _body(draft).replace("# NNN — ", f"# {number} — ", 1)


@needs_uv
def test_open_seed_refuses_a_draft_changed_since_shown(tmp_path, capsys, monkeypatch) -> None:
    """R7: a draft edited after `start` showed it, or never shown, makes no change."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 2)
    git = _git_state(root)
    spec = folder / "runs" / "spec-draft.md"
    spec.write_text(spec.read_text(encoding="utf-8") + "R9. Unseen.\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and "spec" in out["refusals"][0] and "changed" in out["refusals"][0], out
    intent = folder / "intent.md"
    intent.write_text(intent.read_text(encoding="utf-8") + "\nMore.\n", encoding="utf-8")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and any("intent.md" in r for r in out["refusals"]), out
    (folder / "shown").unlink()
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and "start" in out["refusals"][0], out
    assert _git_state(root) == git and not (folder / "opened").exists()


@needs_uv
def test_open_seed_refuses_a_seed_taken_since_shown(tmp_path, capsys, monkeypatch) -> None:
    """Design, edge cases: another change takes the seed between `start` and the yes, so
    `open-seed` reads `next_up` again and refuses, running no `new` and keeping the folder."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 1)
    _refusal_case(root, "taken")
    ran = []
    real_sdlc = factory._sdlc

    def sdlc_spy(args, cwd):
        ran.append(args[0])
        return real_sdlc(args, cwd)

    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 1 and "no longer an open seed" in out["refusals"][0], out
    assert "new" not in ran and ran == ["status"], ran
    assert not (folder / "opened").exists() and (folder / "intent.md").is_file()


@needs_uv
def test_seeded_spec_differs_from_the_shown_draft_only_in_frontmatter_and_number(
    tmp_path, capsys, monkeypatch
) -> None:
    """R8: the moved spec draft is the shown one with the change's scaffold frontmatter and its
    number, and the unchanged `write-spec` copies it into `spec.md`."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 2)
    shown = (folder / "runs" / "spec-draft.md").read_text(encoding="utf-8")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0, out
    name = out["change"]
    number = name.split("-")[0]
    tree, change = _change_of(root, name)
    scaffold = (change / "spec.md").read_text(encoding="utf-8")
    code, wrote = _run(capsys, factory.cmd_write_spec, tree, number)
    assert code == 0, wrote
    spec = (change / "spec.md").read_text(encoding="utf-8")
    assert factory._frontmatter_lines(spec) == factory._frontmatter_lines(scaffold)
    assert _body(spec) == _body(shown).replace("# NNN — ", f"# {number} — ", 1)
    assert not (change / "runs" / "spec-draft.md").read_text(encoding="utf-8").count("# NNN")


@needs_uv
def test_seed_spend_is_counted_in_the_change(tmp_path, capsys, monkeypatch) -> None:
    """R9: the spec-writer's session, figures, questions and the revisions' words move into the
    change, so its cost counts the run and a later `--revise` id follows on."""
    root, folder = _seeded(tmp_path, capsys)
    monkeypatch.setattr(factory, "_claude", Session())
    _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    (folder / "decisions.md").write_text(
        "# Decisions\n\n- [x] R1 (person, revise): drop the table\n", encoding="utf-8"
    )
    _run(capsys, factory.cmd_seed_spec, root, IDEA, "R1", False)
    moved = {rel: (folder / rel).read_bytes() for rel in
             ("runs/spec-writer.sessions", "runs/costs.jsonl", "runs/spec-questions.md",
              "decisions.md")}  # fmt: skip
    _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0, out
    tree, change = _change_of(root, out["change"])
    assert {rel: (change / rel).read_bytes() for rel in moved} == moved
    _run(capsys, factory.cmd_write_spec, tree, out["change"][:3])
    _run(capsys, factory.cmd_stage, tree, out["change"][:3], "design")
    code, staged = _run(capsys, factory.cmd_stage, tree, out["change"][:3], "test")
    assert code == 0 and staged["cost"]["runs"] == 2, staged
    assert staged["cost"]["by_role"] == {"spec-writer": 0.5}


@needs_uv
def test_open_seed_reports_head_and_removes_the_seed_folder_last(
    tmp_path, capsys, monkeypatch
) -> None:
    """R10: the closes are recorded in the ledger, `sync` runs and is reported, `head` is the new
    worktree's, and the seed folder is gone."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 1, FILED)
    order = []
    real_sdlc, real_rm = factory._sdlc, factory.shutil.rmtree

    def sdlc_spy(args, cwd):
        order.append(args[0])
        return real_sdlc(args, cwd)

    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    monkeypatch.setattr(
        factory.shutil, "rmtree", lambda p, *a, **k: order.append("rm") or real_rm(p)
    )
    code, out = _run(capsys, factory.cmd_open_seed, root, FILED)
    assert code == 0, out
    tree, change = _change_of(root, out["change"])
    assert out["head"] == _git(tree, "rev-parse", "--short", "HEAD")
    assert out["issue"] is None and out["sync"] is not None
    assert factory.recorded_closes(change) == ["[12, 15]"]
    assert order[-3:] == ["new", "sync", "rm"], order
    assert not folder.exists()


@needs_uv
def test_open_seed_rerun_never_runs_new_twice(tmp_path, capsys, monkeypatch) -> None:
    """R11: a stop after `new` leaves `opened`; a rerun skips `new` and finishes the opening."""
    root, folder = _opened(tmp_path, capsys, monkeypatch, 2)
    news = []
    real_sdlc, real_seeded = factory._sdlc, factory.seeded_intent

    def sdlc_spy(args, cwd):
        news.extend(args[:1] if args[0] == "new" else [])
        return real_sdlc(args, cwd)

    def stop(*a, **k):
        raise KeyboardInterrupt("stopped after new")

    monkeypatch.setattr(factory, "_sdlc", sdlc_spy)
    monkeypatch.setattr(factory, "seeded_intent", stop)
    with pytest.raises(KeyboardInterrupt):
        factory.cmd_open_seed(root, IDEA)
    capsys.readouterr()
    name = (folder / "opened").read_text(encoding="utf-8").split()[0]
    assert news == ["new"] and (folder / "intent.md").is_file()
    code, out = _run(capsys, factory.cmd_seed, root, IDEA, True)
    assert code == 1, "an opened seed is never discarded"
    monkeypatch.setattr(factory, "seeded_intent", real_seeded)
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0 and out["change"] == name, out
    assert news == ["new"], "new ran once"
    _, change = _change_of(root, name)
    assert "# NNN" not in (change / "intent.md").read_text(encoding="utf-8")
    assert (change / "runs" / "spec-draft.md").is_file() and not folder.exists()


# ---------------------------------------------------------------- R6: nothing public before the yes


GITHUB = '[archive]\ntarget = "github"\n\n[git]\npush = []\n'


@needs_uv
def test_nothing_public_before_the_yes(tmp_path, capsys, monkeypatch, gh) -> None:
    """R6: in a host numbered by GitHub issues, `seed`, the spec-writer and `start` call no `gh`,
    make no branch, worktree or commit, write no `.sdlc/last-id` and leave the register as it
    was; the question says the yes opens the issue, and only `open-seed` opens it."""
    root = _host(tmp_path, GITHUB)
    _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
    register = (root / ".sdlc" / "work" / "inbox.md").read_bytes()
    git = _git_state(root)
    code, out = _run(capsys, factory.cmd_seed, root, IDEA)
    assert code == 0 and out["ids_from"] == "github", out
    folder = root / SEEDS / IDEA
    (folder / "intent.md").write_text(_draft(2), encoding="utf-8", newline="\n")
    monkeypatch.setattr(factory, "_claude", Session())
    code, out = _run(capsys, factory.cmd_seed_spec, root, IDEA, None, False)
    assert code == 0, out
    code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
    assert code == 0 and "opening its GitHub issue with this title and intent" in out["question"]
    assert gh()["calls"] == [], "no gh before the yes"
    assert _git_state(root) == git
    assert not (root / ".sdlc" / "last-id").exists()
    assert (root / ".sdlc" / "work" / "inbox.md").read_bytes() == register

    monkeypatch.setenv("FAKE_GH_START", "41")
    code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
    assert code == 0 and out["change"].endswith("-keep-drafts"), out
    [issue] = gh()["issues"]
    assert out["issue"] and int(out["change"].split("-")[0]) == issue["number"] > 41, out
    assert (root / ".sdlc" / "work" / "inbox.md").read_bytes() == register


@pytest.mark.portable
def test_seed_copies_are_autopilots(tmp_path) -> None:
    """The seed path's copies of autopilot's readings: the `# NNN` heading, `new`'s closing line
    and a register entry's text."""
    ap = factory._load_autopilot()
    assert factory.NNN_HEADING_RE.pattern == ap.NNN_HEADING_RE.pattern
    assert factory.CREATED_RE.pattern == ap.CREATED_RE.pattern
    assert factory.ORIGIN_LINE_RE.pattern == ap.ORIGIN_LINE_RE.pattern
    (tmp_path / ".sdlc" / "work").mkdir(parents=True)
    (tmp_path / ".sdlc" / "work" / "inbox.md").write_text(REGISTER, encoding="utf-8")
    for seed in (IDEA, BUG, FILED, "2026-01-01-1"):
        assert factory.entry_text(tmp_path, seed) == ap.seed_text(tmp_path, seed), seed


# ---------------------------------------------------------------- R14, R16: the skill and docs


SKILL = ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md"
RUN = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'


def _bash_commands(text: str) -> list[tuple[int, str]]:
    """Each line of each ```bash block, with its offset in `text`."""
    found, at, inside = [], 0, False
    for line in text.splitlines(keepends=True):
        if line.strip().startswith("```"):
            inside = line.strip() == "```bash" if not inside else False
        elif inside:
            found.append((at, line.strip()))
        at += len(line)
    return found


@pytest.mark.portable
def test_build_skill_opens_a_seed_behind_its_one_wait() -> None:
    """R14: the build skill takes a register id, runs `seed` (and its `--discard`) only before its
    one WAIT heading and `open-seed` only after it, with a rule for each."""
    text = SKILL.read_text(encoding="utf-8")
    waits = [m for m in factory.re.finditer(r"^#+ .*WAIT.*$", text, factory.re.M)]
    assert len(waits) == 1
    wait = waits[0].start()
    runs = _bash_commands(text)
    seeds = [at for at, cmd in runs if cmd.startswith(f"{RUN} seed ")]
    opens = [at for at, cmd in runs if cmd.startswith(f"{RUN} open-seed ")]
    assert seeds and all(at < wait for at in seeds), "seed runs before the WAIT alone"
    assert any(f"{RUN} seed <id> --discard" in cmd for _, cmd in runs)
    assert opens and all(at > wait for at in opens), "open-seed runs after the WAIT alone"
    head = text.split("\n---\n", 1)[0]
    assert "register id" in head.split("argument-hint:", 1)[1].splitlines()[0]
    for name in ("seed", "open-seed"):
        assert f"'Bash({RUN} {name} *)'" in head, name
    assert "seed" in factory.re.search(r"^description: (.*)$", head, factory.re.M).group(1)


@pytest.mark.portable
def test_seed_commands_are_documented() -> None:
    """R16: AGENTS.md names the seed draft folder among the writes before a WAIT, and the factory
    README names both commands and the folder."""
    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    assert ".sdlc/reports/seeds/" in agents and "open-seed" in agents
    for word in ("`seed`", "`open-seed`", ".sdlc/reports/seeds/"):
        assert word in readme, word
