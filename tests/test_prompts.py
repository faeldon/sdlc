"""The factory's agent prompts: every task's prompt, on fixtures, is the text in its recorded copy,
the text the script sent when its prompts moved into `plugins/factory/prompts/` (164) as each
change since has re-recorded it, and a prompt file that doesn't match what the script fills is
refused before any session starts.

The recorded copies in `tests/prompts/` are snapshots: re-recorded (`SDLC_RECORD_PROMPTS=1`)
whenever a prompt is meant to change, and reviewed in the diff, since a recorded run fails after
writing them, never passing for a checked one (502 R14). The golden test runs against any copy of
the script named by `SDLC_FACTORY_UNDER_TEST`, so it can be rerun against the base branch's own: a
copy recorded from changed code that differs from the base's output fails there. Each case calls
`_task()` or `_land_task()` on a change folder with a crafted loop state, the git and train
boundaries fixed, so the only values that vary by run are the temp root and the script's own
path, each replaced by a mark before comparing.
"""

from __future__ import annotations

import importlib.util
import json
import os
import shlex
import shutil
from collections.abc import Callable
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
UNDER_TEST = os.environ.get("SDLC_FACTORY_UNDER_TEST")
SCRIPT = Path(UNDER_TEST) if UNDER_TEST else ROOT / "plugins" / "factory" / "scripts" / "factory.py"
RECORDED = Path(__file__).resolve().parent / "prompts"
PROMPTS = ROOT / "plugins" / "factory" / "prompts"
NAME = "008-reopen-drafts"
# The tests of the files themselves: the script before the move has none to test.
needs_files = pytest.mark.skipif(bool(UNDER_TEST), reason="a script under test has no prompt files")


def _load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


factory = _load("factory_prompts_under_test", SCRIPT)

INTENT = """\
---
id: 008
slug: reopen-drafts
tier: 2
stage: build
idea: 2026-11-01-3
fixes: [2026-11-02-1]
---

# 008 — Reopen saved drafts
"""

UPGRADE = {
    "round": 2,
    "decision": "D3",
    "question": "Upgrade to Tier 2?",
    "answer": "upgrade to Tier 2: drafts need a retention policy",
}
REVIEWS = {
    "code": {"verdict": "CHANGES", "changes": ["src/a.py:1: rename a", "src/b.py:2: split b"]},
    "test": {"verdict": "PASS", "changes": []},
    "behaviour": {"verdict": "CHANGES", "changes": ["the drafts list is empty after a reload"]},
}
KEPT = {"kept": [{"role": "code", "change": "src/a.py:1: rename a"}]}
HANDED = [
    {"role": "code", "text": "src/c.py:3: a clearer name {key S high}"},
    {"role": "test", "text": "tests/t.py:9: one assert a line"},
]
LEDGER = [
    {"id": "D1", "kind": "default", "open": True, "decided": False, "answer": None,
     "source": "builder round 1", "options": [{"option": "50"}, {"option": "100"}],
     "text": "Page at 50?", "superseded_by": None},
    {"id": "D2", "kind": "default", "open": True, "decided": False, "answer": None,
     "source": "code round 1", "options": [], "text": "Log the draft id?", "superseded_by": None},
]  # fmt: skip
TRAIN_INTENT = "---\nid: {n}\ntier: {tier}\n---\n\n# {n} — {title}\n"
SHAS = {"007-keep-tabs": "7777777", NAME: "8888888", "009-trim-logs": "9999999"}


class Case:
    """One fixture: a change folder under `tmp_path` and the boundaries a prompt reads, fixed."""

    def __init__(self, tmp_path: Path, monkeypatch) -> None:
        self.root = tmp_path / "repo"
        self.folder = self.root / ".sdlc" / "work" / NAME
        self.folder.mkdir(parents=True)
        (self.folder / "intent.md").write_text(INTENT, encoding="utf-8", newline="\n")
        self.mp = monkeypatch
        self.ledger: list[dict] = []
        self.preamble = False
        self.verdict = {"next": "mend", "mend": [], "problems": []}
        mp = monkeypatch
        mp.setattr(factory, "_base", lambda root: "main")
        mp.setattr(factory, "_changed_paths", lambda root, base: ["db/migrate/1.sql", "src/a.py"])
        mp.setattr(factory, "_irreversible", lambda root, base: [])
        mp.setattr(factory, "_conflicted", lambda root: ["src/a.py", "src/b.py"])
        mp.setattr(factory, "_git", self._git)
        mp.setattr(factory, "read_train", lambda root: None)
        mp.setattr(factory, "current_branch", lambda root: NAME)
        mp.setattr(factory, "load_config", lambda root: ({}, []))
        mp.setattr(factory, "named_nits", lambda root, folder, text=None: ["2026-11-03-2"])
        mp.setattr(factory, "read_ledger", lambda folder: self.ledger)
        mp.setattr(factory, "recorded_closes", lambda folder: [])
        mp.setattr(factory, "preamble", lambda path: self.preamble)
        mp.setattr(factory.train, "train_names", self._train_names)
        mp.setattr(factory, "deleted_sides", lambda root: [])
        mp.setattr(factory, "split_sides", lambda root: [])
        mp.setattr(factory.landing, "land_verdict", lambda root, folder, cfg, n: self.verdict)
        # 371: no register to offer nits from, unless a case gives some.
        self.offered: list[dict] = []
        mp.setattr(factory, "offered_nits", lambda *a: (self.offered, None), raising=False)
        mp.setattr(factory, "autopilot_running", lambda root: False)
        # 569 R14: no sensitive list, so no build prompt offers its light panel's skips.
        mp.setattr(factory, "_sensitive", lambda root, base: [])

    def _git(self, root: Path, *args: str) -> str:
        if args[0] == "merge-base":
            return "f0f0f0f"
        if args[0] == "worktree":
            return ""  # 371: `main_checkout()` for the spec's offer, the root itself.
        if args[0] == "show":
            pre, _, path = args[1].partition(":")
            name = next(n for n, sha in SHAS.items() if sha == pre)
            tier = "1" if name.startswith("009") else "2"
            title = {"007-keep-tabs": "Keep tabs", NAME: "Reopen saved drafts"}.get(name, "Trim")
            return TRAIN_INTENT.format(n=name[:3], tier=tier, title=title)
        raise AssertionError(args)

    def _train_names(self, root: Path, folder: Path):
        changes = {n: {"pre": sha} for n, sha in SHAS.items()}
        changes["010-gone"] = {"pre": "1010101", "ejected": True}
        return {"order": [*SHAS, "010-gone"], "changes": changes}, changes[folder.name]

    def write(self, rel: str, text: str) -> None:
        path = self.folder / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8", newline="\n")

    def task(self, state: dict, task: str, role: str, decided: str | None = None, **kw) -> str:
        planned = factory._task(self.root, self.folder, state, task, role, decided, **kw)
        assert not isinstance(planned, str), planned
        return planned[0]

    def land(self, task: str, role: str) -> str:
        self.write("reviews/land-1/.keep", "")
        planned = factory._land_task(self.root, self.folder, task, role)
        assert not isinstance(planned, str), planned
        return planned[0]


def _build_skip(c: Case) -> str:
    """569 R14: a run's first build where the base branch lists sensitive paths and the default
    light panel has reviewers to skip: the prompt ends with the `skip` part naming them."""
    c.mp.setattr(factory, "_sensitive", lambda root, base: ["src/secret/"])
    light = {"reviewers": ["code"], "rounds": 2, "chosen": False}
    cfg = {"reviewers": ["code", "security", "test", "behaviour"], "light": light}
    c.mp.setattr(factory, "base_config", lambda root: cfg, raising=False)
    return c.task(_state(), "build", "builder")


def _build_report_again(c: Case) -> str:
    """643: a build after the round's build session failed with no report: the session resumed,
    told to give its report again."""
    (c.folder / "runs").mkdir()
    (c.folder / "runs" / "builder.sessions").write_text("s-b\n", encoding="utf-8")
    c.mp.setattr(factory, "failed_build", lambda root, folder, session, rnd: session == "s-b")
    return c.task(_state(), "build", "builder")


def _state(**over) -> dict:
    state = {
        "next": "build", "round": 1, "missing": [], "rounds": [], "reworked": None,
        "settled": [], "untouched": [], "repeats": [], "handed": [], "exhausted": False,
        "built": 1, "problems": [], "upgraded": None, "restart": None, "stuck": [],
        "untestable": [], "mend": [],
    }  # fmt: skip
    return {**state, **over}


def _reviewed(rnd: int, **over) -> dict:
    """A state at round `rnd`, every round before it reviewed by every reviewer in `REVIEWS`."""
    rounds = [{"round": r, "reviews": REVIEWS, "verified": KEPT} for r in range(1, rnd + 1)]
    return _state(round=rnd, rounds=rounds, **over)


def _spec_revise(c: Case) -> str:
    c.write(
        "decisions.md", "# Decisions\n\n- [x] R1 (person, revise): drop R3, it's out of scope\n"
    )
    return c.task(_state(next="spec"), "spec", "spec-writer", revise="R1")


def _restart(c: Case, reconsider: bool, words: bool) -> str:
    tail = (
        "\n## Reconsider the approach\n\nTry a queue.\n\n## Notes\n\nOld.\n" if reconsider else ""
    )
    c.write("decision-1.md", f"DECISION: ESCALATE\n- LOOK: the queue\n{tail}")
    c.write("decisions.md", "# Decisions\n\n- [x] R2 (person, restart): keep the old table\n")
    restart = {"round": 3, "archive": "decision-1.md", "words": "R2" if words else None}
    return c.task(_state(round=3, restart=restart), "build", "builder")


def _review_reworked(c: Case, kept: bool) -> str:
    rounds = [{"round": 1, "reviews": REVIEWS, "verified": KEPT if kept else {"kept": []}}]
    state = _state(next="review", round=2, rounds=rounds, missing=["code"])
    state.update(reworked=["src/a.py"], settled=["D1: 50"])
    return c.task(state, "review", "code")


def _review_answered(c: Case) -> str:
    """257 R10: a round only D1's answer wrote, reviewed narrowed: told the answer and its delta."""
    c.ledger = [{**LEDGER[0], "decided": True, "open": False, "answer": "soft"}]
    rounds = [{"round": 1, "reviews": REVIEWS, "verified": {"kept": []}}]
    answered = {"round": 2, "narrowed": True, "why": "", "decisions": ["D1"],
                "delta": ["src/a.py"], "reviewers": ["code"]}  # fmt: skip
    state = _state(next="review", round=2, rounds=rounds, missing=["code"], answered=answered)
    state.update(reworked=["src/a.py"], settled=["D1: 50"])
    return c.task(state, "review", "code")


def _review_earlier(c: Case) -> str:
    """230 R4: the code reviewer of round 2 is named the nits it raised in round 1, weighed, but
    the one handed to the builder, which the handed part names."""
    nits = [
        {"text": "src/c.py:3: a clearer name", "theme": "key", "cost": "S", "value": "high"},
        {"text": "src/d.py:4: split it", "theme": "refactor", "cost": "M", "value": "med"},
        {"text": "src/e.py:5: unweighed", "theme": None, "cost": None, "value": None},
    ]
    reviews = {**REVIEWS, "code": {**REVIEWS["code"], "nits": nits}}
    rounds = [{"round": 1, "reviews": reviews, "verified": KEPT, "complete": True}]
    handed = [{"role": "code", "text": "src/c.py:3: a clearer name"}]
    state = _state(next="review", round=2, rounds=rounds, missing=["code"], handed=handed)
    return c.task(state, "review", "code")


def _approve(c: Case, **over) -> str:
    return c.task(_reviewed(2, next="approve", **over), "approve", "approver")


def _approve_irreversible(c: Case) -> str:
    c.mp.setattr(factory, "_irreversible", lambda root, base: ["db/migrate/**"])
    return _approve(c)


MERGE_BASE_WARNING = (
    "checks.md: ## Unchanged: names git merge-base, which takes in the changes below it once a "
    'landing train stacks the change, so it can fail as stacked: compare against "$SDLC_BASE", '
    "the commit the change's own work sits on"
)


def _approve_checks_base(c: Case, code: int = 0, warnings: tuple[str, ...] = (MERGE_BASE_WARNING,),
                         written: bool = True) -> str:  # fmt: skip
    """511 R8: a change whose acceptance checks carry warnings, as `sdlc.py checks` reads them."""
    if written:
        c.write("checks.md", "# Checks\n\n> x.\n\n## Unchanged\n\n```sh\ngit merge-base\n```\n")
    asked = []

    def sdlc(args, cwd, **kw):
        asked.append(args)
        return code, {"warnings": list(warnings)} if code == 0 else None, ""

    c.mp.setattr(factory, "_sdlc", sdlc)
    told = _approve(c)
    assert asked == ([["checks", NAME]] if written else []), asked
    return told


def _approve_defaults(c: Case, bare: bool, **over) -> str:
    c.ledger = LEDGER if bare else LEDGER[:1]
    return _approve(c, **over)


def _approve_defaults_unfollowed(c: Case) -> str:
    """693 R1, R5: a change that closes an issue is weighed as any change, and a reviewer's
    default no builder report says it built is named for the approver to escalate."""
    c.write("intent.md", INTENT.replace("idea: ", "closes: [12]\nidea: "))
    c.ledger = [LEDGER[0], {**LEDGER[1], "text": "Redact the draft id? Assuming yes, add it.",
                            "options": LEDGER[0]["options"]}]  # fmt: skip
    return _approve(c, sensitive=["src/auth.py"])


def _decided(c: Case, source: str) -> str:
    c.ledger = [{**LEDGER[0], "decided": True, "open": False, "answer": "50", "source": source}]
    return c.task(_reviewed(1, next="rework"), "decided", "builder", "D1")


# 274: lines the person decided approving a version, and a builder report naming another.
VERSIONED = [
    {**LEDGER[0], "decided": True, "open": False, "answer": "approved @ fig-v12",
     "decided_by": "person", "version": "fig-v12", "source": "builder round 1"},
    {**LEDGER[1], "id": "D3", "decided": True, "open": False, "answer": "approved @ r41",
     "decided_by": "person", "version": "r41"},
]  # fmt: skip


def _decided_version(c: Case) -> str:
    c.ledger = VERSIONED[:1]
    return c.task(_reviewed(1, next="rework"), "decided", "builder", "D1")


def _rework_versions(c: Case) -> str:
    c.ledger = VERSIONED
    return c.task(_reviewed(1, next="rework"), "rework", "builder")


def _review_versions(c: Case, role: str = "code", reviewers: tuple = ("code", "test")) -> str:
    c.ledger = VERSIONED
    c.write("build/round-1.md", "Built.\n- VERSION: D1: fig-v10\n")
    state = _state(next="review", missing=list(reviewers), reviewers=list(reviewers))
    return c.task(state, "review", role)


def _mend_confirm(c: Case) -> str:
    """202 R3: a READY resting on defaults it may not carry is asked again, naming each."""
    problems = [
        factory.run_state.uncarried_text("D1", "no `- CONFIRM:` line"),
        factory.run_state.uncarried_text("D2", factory.NOT_BUILT_WHY),
    ]
    state = _reviewed(1, next="stop", problems=problems, mend=["approver"])
    return c.task(state, "mend", "approver")


def _mend_reason(c: Case) -> str:
    """246 R12: an ESCALATE with no reason the script reads is asked again for its reasons."""
    state = _reviewed(1, next="stop", problems=[factory.NO_REASON], mend=["approver"])
    return c.task(state, "mend", "approver")


def _mend_risk(c: Case) -> str:
    """465 R5: a look with no risk the script reads is asked again, told the exact line."""
    problems = [factory.run_state.no_risk_text("the copy — it reads flat")]
    state = _reviewed(1, next="stop", problems=problems, mend=["approver"])
    return c.task(state, "mend", "approver")


def _mend(c: Case, role: str) -> str:
    problems = ["reviews/round-1/verified.md: C2 answered twice", "build/round-1.md: no evidence",
                "reviews/round-1/behaviour.md: `npm test` has no `exit:` line"]  # fmt: skip
    c.preamble = role == "code"
    state = _reviewed(1, next="stop", problems=problems, mend=[role])
    return c.task(state, "mend", role)


def _mend_unanswered(c: Case, role: str) -> str:
    """301: a reply holding no answer line at all, the reviewer's verdict or the approver's
    decision run on after prose, is asked again for one, told which the script found."""
    if role == "approver":
        c.write("decision.md", "Every round passed. DECISION: READY\n")
        problems = [factory.run_records.NO_DECISION]
    else:
        c.write(f"reviews/round-1/{role}.md", "I'll start by reading the diff.\n")
        problems = [factory._no_verdict(1, role)]
    state = _reviewed(1, next="stop", problems=problems, mend=[role])
    return c.task(state, "mend", role)


def _mend_reviewer(c: Case, why: str) -> str:
    """419: a reviewer's CHANGES with no change (`no-change`), or a reply whose session's commands
    were refused for the machine's room (`unrun`), resumed and asked for its whole reply again."""
    rel = "reviews/round-1/code.md"
    if why == "no-change":
        c.write(rel, "VERDICT: CHANGES\n\nThe tests are thin.\n")
        problems = [factory._bare_changes(1, "code")]
    else:
        c.write(rel, "VERDICT: PASS\n")
        problems = [factory.unrun_problem(rel, "3 of 3 commands refused for room")]
    state = _reviewed(1, next="stop", problems=problems, mend=["code"])
    return c.task(state, "mend", "code")


def _reask(c: Case, role: str) -> str:
    """264 R5: a role whose reply still won't read after its mend, asked afresh: its own task's
    prompt for the round, then what the script found, as its mend words it."""
    problems = ["build/round-1.md: no evidence",
                "reviews/round-1/behaviour.md: `npm test` has no `exit:` line"]  # fmt: skip
    c.preamble = role == "code"
    state = _reviewed(1, next="stop", way="reask", reask=[role], problems=problems)
    return c.task(state, "reask", role)


def _land_reask(c: Case, role: str) -> str:
    """264 R8: a landing reply still unread after its mend, asked afresh in a fresh session."""
    c.preamble = role == "code"
    problems = ["reviews/land-1/behaviour.md: `npm test` has no `exit:` line"]
    c.verdict = {"next": "reask", "reask": [role], "mend": [], "problems": problems}
    return c.land("land-reask", role)


def _train_resolve_deleted(c: Case) -> str:
    """A modify/delete conflict: this change deleted src/b.py, which it split into two files."""
    deleted = {"path": "src/b.py", "side": "this change", "stage": 2, "base": "f0f0f0f",
               "kept": "HEAD", "commit": "8888888",
               "moved": ["src/b1.py", "src/b2.py"]}  # fmt: skip
    c.mp.setattr(factory, "deleted_sides", lambda root: [deleted])
    return c.land("train-resolve", "resolver")


def _train_resolve_split(c: Case) -> str:
    """761: a conflict in src/a.py, whose lines one side moved into src/a_moved.py."""
    split = {"path": "src/a.py", "moved": ["src/a_moved.py"]}
    c.mp.setattr(factory, "split_sides", lambda root: [split])
    return c.land("train-resolve", "resolver")


def _resolve(c: Case, gone: bool) -> str:
    files = ["src/a.py", factory.INBOX.as_posix()] if gone else ["src/a.py"]
    c.mp.setattr(factory, "_conflicted", lambda root: files)
    return c.land("resolve", "builder")


def _land_review(c: Case, how: str) -> str:
    if how == "resolved":
        c.write("runs/land-resolved", "")
    if how == "replayed":  # 289 R7: no resolver ran, so no build/land-<n>.md to read
        c.write("runs/land-resolved", f"land-1\nREADME.md\n{factory.train.REPLAYED}\n")
    return c.land("land-review", "code")


def _land_arbitrate(c: Case) -> str:
    c.write("reviews/land-1/code.md", "VERDICT: CHANGES\n- CHANGE: src/a.py:1: rename a\n")
    c.write("reviews/land-1/test.md", "VERDICT: PASS\n")
    return c.land("land-arbitrate", "arbiter")


def _marshal(c: Case, why: str) -> str:
    """596 R4: the marshal's call on this change in a train of three, one of them landed: the
    plan, or a red tip's fault call with the red's output and an earlier red of 007's own."""
    names = ["007-keep-tabs", NAME, "009-trim-logs"]
    for name in names:
        folder = c.root / ".sdlc" / "work" / name
        folder.mkdir(parents=True, exist_ok=True)
        if name != NAME:
            (folder / "intent.md").write_text(f"# {name[:3]} — {name[4:]}\n", encoding="utf-8")
    (c.root / ".sdlc" / "work" / "007-keep-tabs" / "build").mkdir()
    (c.root / ".sdlc" / "work" / "007-keep-tabs" / "build" / "round-1.gate.md").write_text("")
    red = {"file": f"{NAME}/build/land-1.gate.md", "attempt": 2}
    calls = [{"k": 1, "why": "plan", "change": "007-keep-tabs", "failure": None,
              "ruling": "CONTINUE", "outcome": "acted"}]  # fmt: skip
    calls.append({"k": 2 if why == "fault" else 1, "why": why, "change": NAME, "outcome": None,
                  "failure": f"gate {red['file']} attempt 2" if why == "fault" else None,
                  "ruling": None, **({"red": red} if why == "fault" else {})})  # fmt: skip
    if why == "plan":
        calls = calls[1:]
    # 604 R15: a change ready since the train began, which may join.
    newer = c.root / ".sdlc" / "work" / "010-sort-tabs"
    newer.mkdir(parents=True, exist_ok=True)
    (newer / "intent.md").write_text("---\nstage: test\n---\n\n# 010 — sort-tabs\n", "utf-8")
    ready = [
        {
            "change": "010-sort-tabs",
            "worktree": str(c.root),
            "depends_on": ["007"],
            "paths": {"src/tabs.py", "README.md"},
            "decision": "READY",
            "overlaps": [],
        }
    ]
    c.mp.setattr(factory.parking, "ready", lambda root: ready)
    c.mp.setattr(factory.train, "_landing_commit", lambda tree, name: None)
    state = {
        "base": "main", "by": "person", "ready_at_begin": ["006-landed", *names],
        "order": ["006-landed", *names],
        "changes": {
            "006-landed": {"worktree": str(c.root), "landed": "abc"},
            **{n: {"worktree": str(c.root), "depends_on": ["007"] if n == NAME else []}
               for n in names},
        },
        "marshal": {"plan": "settled", "calls": calls},
        "failures": [{"key": f"gate {red['file']} attempt 1", "cause": "gate", "hit": NAME,
                      "after": None}] if why == "fault" else [],
    }  # fmt: skip
    tails = {"round-1.gate.md": ["FAILED tests/test_tabs.py::test_keep"]}
    c.mp.setattr(factory, "read_train", lambda root: state)
    c.mp.setattr(factory.train, "_own_paths", lambda state, trees, n: {"src/a.py", "README.md"})
    c.mp.setattr(factory.train, "_size_said", lambda state, trees, n: "+12 -3")
    c.mp.setattr(factory, "vouched", lambda root, folder, path: True)
    c.mp.setattr(factory, "read_gate_file", lambda path: {"attempts": [
        {"verdict": "FAIL", "tail": tails.get(path.name, ["FAILED tests/test_a.py::test_one"])},
        {"verdict": "FAIL", "tail": ["FAILED tests/test_a.py::test_one", "1 failed"]},
    ]})  # fmt: skip
    lines = [{"id": "I1", "words": "land 007 before the others", "names": ["007"]}]
    c.mp.setattr(factory, "open_instructions", lambda root, base=None: (lines, []))
    planned = factory._land_task(c.root, c.folder, "marshal", "marshal")
    assert not isinstance(planned, str), planned
    return planned[0]


def _land_checks(c: Case) -> str:
    approved = [{"name": "Its file", "command": "test -f src/a.py"}]
    edited = {"name": "Says it", "command": "grep -q 'keep' src/a.py"}
    cleared = {"step": "checks", "why": "", "approved": approved, "current": [*approved, edited],
               "changed": [edited], "removed": []}  # fmt: skip
    c.mp.setattr(factory.landing, "checks_clearance", lambda root, folder, mine: cleared)
    return c.land("land-checks", "approver")


def _land_mend(c: Case, role: str) -> str:
    c.preamble = role == "code"
    problems = ["reviews/land-1/verified.md: C1 answered twice", "reviews/round-1/verified.md: x",
                "reviews/land-1/behaviour.md: `npm test` has no `exit:` line"]  # fmt: skip
    c.verdict = {"next": "mend", "mend": [role], "problems": problems}
    return c.land("land-mend", role)


PATCH_ASK = {
    "answers": ["D1"], "kept": [{"round": "land-1", "role": "code", "change": "src/a.py:1: x"}],
    "directions": ["R1"], "base": "b" * 40, "untracked": [],
    "opened": None, "cause": None, "gate": None, "terms": {},
    "paired_above": None, "paired_below": None,
}  # fmt: skip
# 581 R4: a round a landing train opened, for the red its bisection laid on the change, and for
# the changes its landing arbiter kept.
TRAIN_GATE_ASK = {
    **PATCH_ASK, "answers": [], "kept": [], "directions": [], "opened": "2026-12-26T01:00:00Z",
    "cause": "gate", "gate": {"file": f"{NAME}/build/land-1.gate.md", "attempt": 2},
}  # fmt: skip
TRAIN_KEPT_ASK = {
    **PATCH_ASK, "answers": [], "directions": [], "opened": "2026-12-26T01:00:00Z",
    "cause": "review",
}  # fmt: skip
# 614 R6: the upper round of a pair, for the same red, beside the lower change's own round.
TRAIN_PAIRED_ASK = {**TRAIN_GATE_ASK, "paired_below": "007-keep-tabs"}


def _patch(
    c: Case, task: str, role: str, problems: tuple = (), ask: dict = PATCH_ASK, **said
) -> str:
    """456 R11: a patch round's prompts, each at the step `patch-verdicts` names, round 1 sent an
    answer, a kept line and the person's words; `ask` and `said`, a train's round (581)."""
    step = factory.PATCH_TASK_STEP[task]
    reading = {"change": NAME, "round": 1, "next": step, "why": None, "problems": list(problems),
               "missing": ["code"], "mend": [role], "review": None,
               "recorded": False, "train": False, **said}  # fmt: skip
    c.mp.setattr(factory.patch_round, "patch_verdicts", lambda root, folder, cfg: reading)
    c.mp.setattr(factory, "patch_asks", lambda root, folder: {1: ask})
    c.mp.setattr(
        factory.patch_round, "_patch_diff", lambda root, base: ("c" * 40, ["src/a.py", "src/b.py"])
    )
    c.ledger = [{**LEDGER[0], "text": "Page at 50?", "answer": "100", "decided": True,
                 "open": False}]  # fmt: skip
    c.write("decisions.md", "# Decisions\n\n- [x] R1 (person, patch): name the flag keep_drafts\n")
    return c.task({"round": None}, task, role)


def _patch_paired(c: Case) -> str:
    """614 R6: a pair's upper round, told which lines of the red the lower change's own round
    fixes, from the `FAULT` that proved both, and that its gate is the tip's."""
    c.write("build/land-1.gate.md", "GATE: FAIL\n")
    call = {
        "outcome": "acted",
        "kind": "FAULT",
        "faults": ["007-keep-tabs", NAME],
        "proofs": {"007-keep-tabs": ["FAIL tests/test_tabs.py::test_keep - assert 1 == 2"]},
    }
    c.mp.setattr(factory, "read_train", lambda root: {"marshal": {"calls": [call]}})
    return _patch(c, "patch", "builder", ask=TRAIN_PAIRED_ASK, train=True)


def _patch_arbitrate(c: Case) -> str:
    """581 R8: a train round's arbiter, told the round's diff and each change a reviewer asked."""
    c.write("reviews/patch-1/code.md", "VERDICT: CHANGES\n- CHANGE: src/a.py:1: rename a\n")
    review = {"due": False, "why": None, "roles": ["code"]}
    return _patch(c, "patch-arbitrate", "arbiter", ask=TRAIN_GATE_ASK, train=True, review=review)


DIRECTIONS = (
    "# Decisions\n\n- [x] R1 (person, direction): keep the screen in this change, in mock mode\n"
    "- [x] R2 (person, direction): name the flag `mock`\n"
)


def _direct(c: Case) -> str:
    """273 R2, R6: the builder resumed with two directions and an answer it asked again."""
    c.write("decisions.md", DIRECTIONS)
    directions = factory.read_directions(c.folder)
    state = _reviewed(1, next="direct", built=1, directions=directions)
    state["again"] = [{"id": "D1", "answer": "50"}]
    return c.task(state, "direct", "builder")


def _directed(c: Case, task: str, state: dict, role: str) -> str:
    """273 R8: a reviewer, the arbiter or the approver told the direction the build was sent (R1,
    a vouched record names it), never the one still to send (R2)."""
    c.write("decisions.md", DIRECTIONS)
    c.mp.setattr(factory, "directed_ids", lambda root, folder, lo, hi=None: ["R1"])
    return c.task(state, task, role)


BRIEF = ".sdlc/reports/autopilot/20261121T000000Z/briefs/"


def _spec_nits(c: Case) -> str:
    """371 R10: a first spec draft told the open nits on the intent's paths."""
    c.offered = [
        {"id": "2026-11-03-4", "title": "The list logs twice", "theme": "drafts", "cost": "S",
         "value": "low", "paths": ["src/a.py"]},
        {"id": "2026-11-03-5", "title": "Stale comment", "theme": "docs", "cost": "M",
         "value": "med", "paths": ["src/", "docs/a.md"]},
    ]  # fmt: skip
    return c.task(_state(next="spec"), "spec", "spec-writer")


def _spec_notes(c: Case) -> str:
    """486 R2, R4: a first spec draft told the design notes in the change's checkout."""
    notes = c.root / ".sdlc" / "reports" / "notes.md"
    notes.parent.mkdir(parents=True)
    notes.write_text("# Design notes\n\nOne table.\n", encoding="utf-8", newline="\n")
    return c.task(_state(next="spec"), "spec", "spec-writer")


# A check the read-only list refuses (652 R6), as `verdicts` gives it in `off_list`.
OFF_LIST = [{"name": "Joined", "command": "tr -s '[:space:]' ' ' < README.md |\n  grep -qF 'a b'",
             "why": "`<` outside single quotes"}]  # fmt: skip


def _arbitrate_trial(c: Case) -> str:
    """769 R12: a round the code-review trial took in, its record filed, asks for each code
    answer's mark."""
    state = _reviewed(1, next="arbitrate")
    state["rounds"][0]["trial"] = {"filed": True, "settled": False}
    return c.task(state, "arbitrate", "arbiter")


def _autopilot(c: Case, task: str, state: dict, role: str) -> str:
    """`task`'s prompt as `agent` sends it under autopilot: its own, then the autopilot part."""
    return c.task(state, task, role) + "\n\n" + factory.autopilot_part(task, ".sdlc/SDLC.md")


CASES: dict[str, Callable[[Case], str]] = {
    "spec": lambda c: c.task(_state(next="spec"), "spec", "spec-writer"),
    "spec-upgraded": lambda c: c.task(_state(next="spec", upgraded=UPGRADE), "spec", "spec-writer"),
    "spec-revise": _spec_revise,
    "spec-nits": _spec_nits,
    "spec-notes": _spec_notes,
    "spec-recheck": lambda c: c.task(_state(next="spec"), "spec", "spec-writer", recheck=True),
    "spec-seed": lambda c: factory.seed_spec_prompt(
        c.root, c.root / ".sdlc" / "reports" / "seeds" / "2026-12-04-34", None, False
    ),
    "build": lambda c: c.task(_state(), "build", "builder"),
    "build-restart": lambda c: _restart(c, reconsider=False, words=False),
    "build-restart-reconsider": lambda c: _restart(c, reconsider=True, words=False),
    "build-restart-words": lambda c: _restart(c, reconsider=False, words=True),
    "build-restart-reconsider-words": lambda c: _restart(c, reconsider=True, words=True),
    "build-upgraded": lambda c: c.task(_state(round=2, upgraded=UPGRADE), "build", "builder"),
    "build-skip": _build_skip,
    "build-report-again": _build_report_again,
    "fix": lambda c: c.task(_state(next="fix", round=2), "fix", "builder"),
    "fix-checks": lambda c: c.task(
        _state(next="fix", round=2, gate={"current": "FAIL"}, off_list=OFF_LIST), "fix", "builder"
    ),
    "review": lambda c: c.task(_state(next="review", missing=["code"]), "review", "code"),
    "review-upgraded": lambda c: c.task(
        _state(next="review", round=2, missing=["code"], upgraded=UPGRADE), "review", "code"
    ),
    "review-reworked": lambda c: _review_reworked(c, kept=False),
    "review-reworked-kept": lambda c: _review_reworked(c, kept=True),
    "review-handed": lambda c: c.task(
        _state(next="review", round=2, missing=["code"], handed=HANDED), "review", "code"
    ),
    "review-earlier": _review_earlier,
    "review-answered": _review_answered,
    "arbitrate": lambda c: c.task(
        _reviewed(1, next="arbitrate", untouched=["src/z.py"], repeats=["code: x"]),
        "arbitrate",
        "arbiter",
    ),
    "arbitrate-trial": _arbitrate_trial,
    "rework": lambda c: c.task(_reviewed(1, next="rework"), "rework", "builder"),
    "rework-handed": lambda c: c.task(
        _reviewed(1, next="rework", handed=HANDED), "rework", "builder"
    ),
    "rework-docs": lambda c: c.task(
        _reviewed(1, next="rework", docs_round=True), "rework", "builder"
    ),
    # 693 R4: a reviewer's default no report since says it built.
    "rework-defaults": lambda c: (
        setattr(c, "ledger", LEDGER),
        c.task(_reviewed(1, next="rework"), "rework", "builder"),
    )[1],
    "approve": lambda c: _approve(c),
    "approve-upgraded": lambda c: _approve(c, upgraded=UPGRADE),
    "approve-stuck": lambda c: _approve(c, stuck=["code: src/a.py:1: rename a"]),
    "approve-untestable": lambda c: _approve(c, untestable=["R4: judged by eye"]),
    "approve-person": lambda c: _approve(
        c, person=["R4: run the paid eval suite, the maintainer", "upload the logo, the person"]
    ),
    "approve-exhausted": lambda c: _approve(c, exhausted=True),
    "approve-defaults": lambda c: _approve_defaults(c, bare=False),
    "approve-defaults-bare": lambda c: _approve_defaults(c, bare=True),
    "approve-defaults-unfollowed": _approve_defaults_unfollowed,
    "approve-irreversible": _approve_irreversible,
    "approve-checks-base": _approve_checks_base,
    "direct": _direct,
    "review-directed": lambda c: _directed(
        c, "review", _state(next="review", missing=["code"]), "code"
    ),
    "arbitrate-directed": lambda c: _directed(
        c, "arbitrate", _reviewed(1, next="arbitrate"), "arbiter"
    ),
    "approve-directed": lambda c: _directed(c, "approve", _reviewed(2, next="approve"), "approver"),
    "decided-builder": lambda c: _decided(c, "builder round 1"),
    "decided-other": lambda c: _decided(c, "code round 1"),
    "decided-version": _decided_version,
    "rework-versions": _rework_versions,
    "review-versions": _review_versions,
    "mend-approver": lambda c: _mend(c, "approver"),
    "mend-confirm": _mend_confirm,
    "mend-reason": _mend_reason,
    "mend-risk": _mend_risk,
    "mend-arbiter": lambda c: _mend(c, "arbiter"),
    "mend-verdict": lambda c: _mend(c, "code"),
    "mend-no-verdict": lambda c: _mend_unanswered(c, "code"),
    "mend-no-decision": lambda c: _mend_unanswered(c, "approver"),
    "mend-no-change": lambda c: _mend_reviewer(c, "no-change"),
    "mend-unrun": lambda c: _mend_reviewer(c, "unrun"),
    "mend-builder": lambda c: _mend(c, "builder"),
    "mend-behaviour": lambda c: _mend(c, "behaviour"),
    "reask-builder": lambda c: _reask(c, "builder"),
    "reask-verdict": lambda c: _reask(c, "code"),
    "land-reask-evidence": lambda c: _land_reask(c, "behaviour"),
    "resolve": lambda c: _resolve(c, gone=False),
    "resolve-inbox": lambda c: _resolve(c, gone=True),
    "train-resolve": lambda c: c.land("train-resolve", "resolver"),
    "train-resolve-deleted": _train_resolve_deleted,
    "train-resolve-split": _train_resolve_split,
    "land-review": lambda c: _land_review(c, "clean"),
    "land-review-resolved": lambda c: _land_review(c, "resolved"),
    "land-review-replayed": lambda c: _land_review(c, "replayed"),
    "land-arbitrate": _land_arbitrate,
    "land-checks": _land_checks,
    "marshal-plan": lambda c: _marshal(c, "plan"),
    "marshal-fault": lambda c: _marshal(c, "fault"),
    "land-mend-arbiter": lambda c: _land_mend(c, "arbiter"),
    "land-mend-verdict": lambda c: _land_mend(c, "code"),
    "land-mend-evidence": lambda c: _land_mend(c, "behaviour"),
    "patch": lambda c: _patch(c, "patch", "builder"),
    "patch-fix": lambda c: _patch(c, "patch-fix", "builder"),
    "patch-review": lambda c: _patch(c, "patch-review", "code"),
    "patch-train": lambda c: _patch(c, "patch", "builder", ask=TRAIN_GATE_ASK, train=True),
    "patch-paired": _patch_paired,
    "patch-review-train": lambda c: _patch(
        c, "patch-review", "code", ask=TRAIN_KEPT_ASK, train=True, next="check"
    ),
    "patch-arbitrate": _patch_arbitrate,
    "patch-mend-builder": lambda c: _patch(
        c, "patch-mend", "builder", ("build/patch-1.md: `npm test` has no `exit:` line",)
    ),
    # 660 R6: a report naming no `- BUILT:` line for an answer the round was given.
    "patch-mend-built": lambda c: (
        c.write("build/patch-1.md", "Patched.\n\n## Evidence\n\nRan it.\n"),
        _patch(
            c,
            "patch-mend",
            "builder",
            ("build/patch-1.md: names no - BUILT: line for D1, answers patch round 1 was given",),
        ),
    )[1],
    "patch-mend-verdict": lambda c: (
        c.write("reviews/patch-1/code.md", "It looks fine to me.\n"),
        _patch(c, "patch-mend", "code", ("reviews/patch-1/code.md: no verdict reads",)),
    )[1],
    # 216 R20: under autopilot alone, the spec-writer, builder and approver are asked for the
    # contracts they'd break or relax; and autopilot's own two agents, the planner and the
    # intent-writer, each told its brief.
    "spec-autopilot": lambda c: _autopilot(c, "spec", _state(next="spec"), "spec-writer"),
    "build-autopilot": lambda c: _autopilot(c, "build", _state(), "builder"),
    "approve-autopilot": lambda c: _autopilot(
        c, "approve", _reviewed(2, next="approve"), "approver"
    ),  # fmt: skip
    "autopilot-wave": lambda c: factory.autopilot_prompt("wave", BRIEF + "wave.md", None, "x"),
    "autopilot-intent": lambda c: factory.autopilot_prompt(
        "intent", BRIEF + "intent-2026-11-21-3.md", "2026-11-21-3", ".sdlc/templates/intent.md"
    ),
}


def _marked(text: str, root: Path) -> str:
    """`text` with what varies by run marked: the script's own path, then the temp root."""
    script = factory.FACTORY_SCRIPT.as_posix()
    text = text.replace(shlex.quote(script), "<factory-script>").replace(script, "<factory-script>")
    return text.replace(str(root), "<root>").replace(root.as_posix(), "<root>")


def _render(name: str, tmp_path: Path, monkeypatch) -> str:
    case = Case(tmp_path / name, monkeypatch)
    return _marked(CASES[name](case), case.root)


def _check_recorded(told: str, path: Path, record: bool) -> None:
    """`told` against its recorded copy at `path`; with `record`, the copy written from `told`
    first and the test failed, so a recorded run never reads as a passing one: the new copy is
    reviewed in the diff, then the suite run again without it (502 R14)."""
    if record:
        path.parent.mkdir(exist_ok=True)
        path.write_text(told, encoding="utf-8", newline="\n")
        pytest.fail(f"recorded {path.name}: review it in the diff, then run again unrecorded")
    assert told == path.read_text(encoding="utf-8")


@pytest.mark.parametrize("name", sorted(CASES))
def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
    """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
    told = _render(name, tmp_path, monkeypatch)
    record = bool(os.environ.get("SDLC_RECORD_PROMPTS"))
    _check_recorded(told, RECORDED / f"{name}.txt", record)


def test_a_recorded_copy_fails_the_run_that_wrote_it(tmp_path) -> None:
    """502 R14: record mode writes the copy and then fails, saying so; unrecorded, a copy that
    matches passes and one that differs fails."""
    path = tmp_path / "prompts" / "case.txt"
    with pytest.raises(pytest.fail.Exception, match="recorded case.txt: review it in the diff"):
        _check_recorded("the prompt\n", path, True)
    assert path.read_text(encoding="utf-8") == "the prompt\n"
    _check_recorded("the prompt\n", path, False)
    with pytest.raises(AssertionError):
        _check_recorded("another prompt\n", path, False)


def test_every_recorded_copy_is_a_case() -> None:
    """A recorded copy no case renders is a branch the golden test no longer covers."""
    assert sorted(p.stem for p in RECORDED.glob("*.txt")) == sorted(CASES)


# ---------------------------------------------------------------- the files themselves


# Sentences only a prompt says: one from each file, found in the script's source only if a prompt
# was left in code.
PROSE = (
    "Address every KEPT line",
    "keeping what both sides meant",
    "it waits for a gate slot",
    "Draft spec.md for this change",
    "Build it, test first.",
    "fix what it shows, then report",
    "Raise again, word for word",
    "any that are still true",
    "Untouched: ",
    "propose its disposition at landing",
    "is decided in decisions.md",
    "The script can't accept your evidence",
    "can't read your verdict",
    "can't read your decision",
    "The script couldn't read your answers",
    "Your draft is missing one of these",
    "A landing train stacks",
    "Review landing round",
    "Arbitrate landing round",
    "from the commit this round rebased the change onto",
    "Weigh each open default",
    "These have no options yet",
    "Change folder: ",
    "You are autopilot's planner",
    "You are autopilot's intent-writer",
    "never break or relax one yourself",
    "Your review covers what that answer changed",
    "This is the docs-only round",
    "approved these versions in decisions.md",
    "build from that version, and name it",
    "don't name the version the person approved",
    "so you are asked once more, in a fresh session",
    "the supervisor's own reading",
)


@needs_files
def test_no_prompt_prose_in_the_script() -> None:
    """164 R1: no sentence a prompt sends is left in `factory.py`. Each sentence named is one a
    prompt file still sends (605), so a prompt reworded can't leave an entry that checks nothing."""
    source = SCRIPT.read_text(encoding="utf-8")
    assert [p for p in PROSE if p in source] == []
    sent = " ".join(p.read_text(encoding="utf-8") for p in PROMPTS.glob("*.md"))
    assert [p for p in PROSE if p not in sent] == []


@needs_files
def test_every_prompt_part_is_rendered(tmp_path, monkeypatch) -> None:
    """164 R4: every part of every file is sent by some golden case, and every file and part on
    disk is one the script declares: an agent's (`PROMPT_PARTS`), or one a session reads and the
    script never sends (`SESSION_PROMPTS`, 485 R14), never both."""
    seen = set()
    real = factory.prompt_part

    def spy(name: str, key: str, /, **values) -> str:
        seen.add((name, key))
        return real(name, key, **values)

    monkeypatch.setattr(factory, "prompt_part", spy)
    for name in CASES:
        _render(name, tmp_path, monkeypatch)
    declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
    assert declared - seen == set()
    stems = sorted([*factory.PROMPT_PARTS, *factory.SESSION_PROMPTS])
    assert sorted(p.stem for p in PROMPTS.glob("*.md")) == stems
    assert "orienting" in factory.SESSION_PROMPTS
    assert not set(factory.SESSION_PROMPTS) & set(factory.PROMPT_PARTS)
    for name in factory.PROMPT_PARTS:
        assert not isinstance(factory._prompt_file(name), str), name


def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:
    """A copy of the prompts folder with `old` in `name`'s file replaced by `new`, read in place
    of the plugin's own."""
    copy = tmp_path / "prompts"
    shutil.copytree(PROMPTS, copy)
    path = copy / f"{name}.md"
    text = path.read_text(encoding="utf-8")
    assert old in text, old
    path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
    monkeypatch.setattr(factory, "PROMPTS_DIR", copy)


FAKE_CLAUDE = """\
#!/usr/bin/env python3
import json, os, sys
with open(os.environ["FAKE_CLAUDE_LOG"], "a", encoding="utf-8") as f:
    f.write(json.dumps(sys.argv[1:]) + "\\n")
print(json.dumps({"type": "result", "is_error": False, "result": "ok"}))
"""


def _repo(tmp_path: Path) -> Path:
    """A change at the start of its build, on its branch, as `cmd_agent` reads one."""
    import subprocess

    root = tmp_path / "repo"
    folder = root / ".sdlc" / "work" / NAME
    folder.mkdir(parents=True)
    (folder / "intent.md").write_text(INTENT.replace("stage: build", "stage: design"), "utf-8")
    for artifact in ("spec.md", "plan.md"):
        (folder / artifact).write_text(f"# 008 — {artifact}\n\nWritten.\n", encoding="utf-8")
    for args in (["init", "-q", "-b", "main"], ["add", "-A"], ["commit", "-q", "-m", "init"],
                 ["checkout", "-q", "-b", NAME]):  # fmt: skip
        subprocess.run(["git", "-C", str(root), *args], check=True, capture_output=True)
    return root


@needs_files
@pytest.mark.parametrize(
    "name, old, new, why",
    [
        ("build", "## upgraded\n", "## upgrade\n", "part upgrade"),
        ("build", "## first\n", "## first\n\nx\n\n## extra\n", "part extra"),
        ("build", "Build round ${round} to the spec", "Build round ${rounds} to", "${rounds}"),
        ("common", "check ${ident}`", "check`", "${ident}"),
        ("build", "Build it, test first.", "Build it: $5, test first.", "$"),
    ],
    ids=["missing-part", "extra-part", "unfilled-placeholder", "unnamed-placeholder", "stray-$"],
)
def test_a_prompt_file_that_doesnt_match_is_refused(
    tmp_path, monkeypatch, capsys, name, old, new, why
) -> None:
    """164 R5: a prompt file whose parts or placeholders don't match what the script fills is
    refused by `agent` with exit 1, naming the file and the part, and no session starts."""
    root = _repo(tmp_path)
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
    (bin_dir / "claude").chmod(0o755)
    log = tmp_path / "claude.jsonl"
    monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
    monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
    _doctored(tmp_path, monkeypatch, name, old, new)
    code = factory.cmd_agent(root, "008", "build", None, None)
    refusal = json.loads(capsys.readouterr().out)["refusals"][0]
    assert code == 1 and f"prompts/{name}.md" in refusal and why in refusal, refusal
    assert not log.exists(), "no session starts on a prompt file that doesn't match"


@needs_files
@pytest.mark.parametrize("name", ["mend", "land-review"])
def test_land_mend_is_refused_on_either_of_its_files(tmp_path, monkeypatch, name) -> None:
    """Nit 2026-11-19-8: `land-mend` sends parts of two files, `mend.md` and `land-review.md`, and
    a part missing from either refuses it, naming that file, before anything else is read."""
    assert factory.prompt_refusal("land-mend") is None
    part = "## evidence\n" if name == "mend" else "## clean\n"
    _doctored(tmp_path, monkeypatch, name, part, "## evidences\n")
    refusal = factory.prompt_refusal("land-mend")
    assert refusal and refusal.startswith(f"prompts/{name}.md, part "), refusal


@needs_files
def test_a_missing_prompt_file_is_a_refusal(tmp_path, monkeypatch) -> None:
    """164 R5: a prompt file gone is a refusal, never a traceback."""
    monkeypatch.setattr(factory, "PROMPTS_DIR", tmp_path / "nowhere")
    case = Case(tmp_path, monkeypatch)
    refused = factory._task(case.root, case.folder, _state(), "build", "builder", None)
    assert isinstance(refused, str) and "prompts/build.md" in refused, refused


UNFOLLOWED_D2 = "D2 (code round 1): Log the draft id?"


@needs_files
@pytest.mark.parametrize("case", ["named", "none", "docs"])
def test_a_rework_prompt_names_each_unfollowed_default(tmp_path, monkeypatch, case) -> None:
    """693 R4: a rework prompt names each default the build doesn't follow yet, by id, source and
    question, in `rework.md`'s `defaults` part; never with none listed, nor in a docs round."""
    c = Case(tmp_path, monkeypatch)
    c.ledger = [LEDGER[0]] if case == "none" else LEDGER
    told = c.task(_reviewed(1, next="rework", docs_round=case == "docs"), "rework", "builder")
    part = factory.prompt_part("rework", "defaults", defaults=UNFOLLOWED_D2)
    if case == "named":
        assert part in told and "D2" in told, told
    else:
        assert "(supersedes D<n>)" not in told and "D2 (code round 1)" not in told, told


@needs_files
def test_filled_text_is_never_read_as_a_placeholder(tmp_path, monkeypatch) -> None:
    """164 R6: the person's words and the agents' text reach the prompt as they are, `$`, `${x}`,
    braces and backticks included."""
    words = "cost it at $5, not ${round} or $$ {x} `y`"
    case = Case(tmp_path, monkeypatch)
    case.write("decisions.md", f"# Decisions\n\n- [x] R1 (person, revise): {words}\n")
    told = case.task(_state(next="spec"), "spec", "spec-writer", revise="R1")
    assert told == f"Revise your draft, as the person asks: {words}"
    handed = [{"role": "code", "text": words}]
    told = case.task(_reviewed(1, next="rework", handed=handed), "rework", "builder")
    assert f"- code: {words}\n" in told


@needs_files
@pytest.mark.portable
def test_a_crlf_prompt_file_gives_the_same_prompt(tmp_path, monkeypatch) -> None:
    """164 R7: a prompt file checked out with CRLF line ends gives the prompt an LF one does."""
    copy = tmp_path / "prompts"
    shutil.copytree(PROMPTS, copy)
    for path in copy.glob("*.md"):
        path.write_bytes(path.read_bytes().replace(b"\n", b"\r\n"))
    monkeypatch.setattr(factory, "PROMPTS_DIR", copy)
    for name in ("build-restart-reconsider-words", "arbitrate", "train-resolve"):
        told = _render(name, tmp_path, monkeypatch)
        assert "\r" not in told
        assert told == (RECORDED / f"{name}.txt").read_text(encoding="utf-8")


@needs_files
def test_prompts_are_read_from_the_plugin_alone(tmp_path, monkeypatch) -> None:
    """164 R8: a host's `.sdlc/templates/prompts/` or a `prompts/` in the worktree is never read."""
    case = Case(tmp_path, monkeypatch)
    for where in (".sdlc/templates/prompts", "prompts"):
        (case.root / where).mkdir(parents=True)
        (case.root / where / "build.md").write_text("# build\n\n## first\n\nHijacked.\n", "utf-8")
    monkeypatch.chdir(case.root)
    told = _marked(case.task(_state(), "build", "builder"), case.root)
    assert told == (RECORDED / "build.txt").read_text(encoding="utf-8")
    assert factory.PROMPTS_DIR == factory.FACTORY_ROOT / "prompts"


@needs_files
def test_prompt_files_hold_no_path() -> None:
    """164 R9: no prompt file holds a machine path: each is filled in at run time."""
    import re

    script = factory.FACTORY_SCRIPT.as_posix()
    for path in PROMPTS.glob("*.md"):
        text = path.read_text(encoding="utf-8")
        assert not re.search(r"/Users/|/home/|\b[A-Za-z]:[\\/]", text), path.name
        assert script not in text and str(factory.FACTORY_ROOT) not in text, path.name


def test_the_factory_readme_names_the_prompts_folder() -> None:
    """164 R11: the factory's README says where its prompts live."""
    readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
    assert "plugins/factory/prompts/" in readme


# ---------------------------------------------------------------- the versions a person approved


@needs_files
def test_a_decided_version_reaches_the_builders_prompt(tmp_path, monkeypatch) -> None:
    """274 R4: a line decided `@ <version>` tells the builder the version and asks for its
    `- VERSION:` line; a line with none sends today's prompt."""
    told = _decided_version(Case(tmp_path / "v", monkeypatch))
    assert "D1 approved version fig-v12" in told, told
    assert "`- VERSION: D1: <the version you built from>`" in told, told
    plain = _render("decided-builder", tmp_path, monkeypatch)
    assert plain == (RECORDED / "decided-builder.txt").read_text(encoding="utf-8")
    assert "VERSION" not in plain


def _builder_prompts(c: Case) -> dict[str, str]:
    """Every builder prompt of a run, each from a fresh folder under the case's own."""
    return {
        "build": c.task(_state(), "build", "builder"),
        "restart": _restart(c, reconsider=False, words=False),
        "upgraded": c.task(_state(round=2, upgraded=UPGRADE), "build", "builder"),
        "fix": c.task(_state(next="fix", round=2), "fix", "builder"),
        "rework": c.task(_reviewed(1, next="rework"), "rework", "builder"),
        "decided": c.task(_reviewed(1, next="rework"), "decided", "builder", "D1"),
    }


@needs_files
def test_every_builder_prompt_names_the_approved_versions(tmp_path, monkeypatch) -> None:
    """274 R5: each builder prompt of a run whose ledger approved versions lists them in id order
    and asks for a `- VERSION:` line each; no reviewer's, arbiter's or approver's does."""
    c = Case(tmp_path, monkeypatch)
    c.ledger = list(reversed(VERSIONED))
    for task, told in _builder_prompts(c).items():
        assert "approved these versions in decisions.md: D1 @ fig-v12; D3 @ r41." in told, task
        assert "`- VERSION: D<n>: <the version you built from>`" in told, task
    others = [
        c.task(_state(next="review", missing=["code"]), "review", "code"),
        c.task(_reviewed(1, next="arbitrate"), "arbitrate", "arbiter"),
        c.task(_reviewed(2, next="approve"), "approve", "approver"),
    ]
    assert [t for t in others if "approved these versions" in t] == []


@needs_files
def test_a_ledger_with_no_version_sends_todays_prompt(tmp_path, monkeypatch) -> None:
    """274 R5: a ledger whose decided lines carry no version sends the build, upgraded, fix and
    rework prompts as their recorded copies have them, and the restart and decided ones naming no
    version."""
    c = Case(tmp_path, monkeypatch)
    c.ledger = [{**VERSIONED[0], "answer": "approved", "version": None}]
    told = _builder_prompts(c)
    for task, name in {"build": "build", "upgraded": "build-upgraded", "fix": "fix",
                       "rework": "rework"}.items():  # fmt: skip
        recorded = (RECORDED / f"{name}.txt").read_text(encoding="utf-8")
        assert _marked(told[task], c.root) == recorded, task
    assert "VERSION" not in told["restart"] + told["decided"]


@needs_files
def test_a_version_mismatch_reaches_one_reviewer_as_a_change(tmp_path, monkeypatch) -> None:
    """274 R7: with a mismatch, `code` is told when it reviews the round, else the first expected
    reviewer in `REVIEWERS` order; no other reviewer is, and a round with none is unchanged."""
    said = "D1: approved @ fig-v12, round 1's report names fig-v10"
    full = ("code", "security", "test", "behaviour")
    told = {r: _review_versions(Case(tmp_path / r, monkeypatch), r, full) for r in full}
    assert [r for r, t in told.items() if said in t] == ["code"], told
    assert "- CHANGE:" in told["code"]
    light = ("test", "security")
    told = {r: _review_versions(Case(tmp_path / f"l-{r}", monkeypatch), r, light) for r in light}
    assert [r for r, t in told.items() if said in t] == ["security"], told
    c = Case(tmp_path / "none", monkeypatch)
    c.ledger = VERSIONED[:1]
    c.write("build/round-1.md", "Built.\n- VERSION: D1: fig-v12\n")
    state = _state(next="review", missing=["code"], reviewers=["code"])
    told = _marked(c.task(state, "review", "code"), c.root)
    assert told == (RECORDED / "review.txt").read_text(encoding="utf-8")


@needs_files
def test_an_answered_round_tells_the_mismatch_to_its_own_reviewers(tmp_path, monkeypatch) -> None:
    """274 R7: a round only answers wrote (257) is reviewed by the answered round's reviewers, so
    the one told a version mismatch is picked from those, never from the run's full list."""
    said = "D1: approved @ fig-v12, round 1's report names fig-v10"
    answered = {"round": 2, "narrowed": True, "why": "", "decisions": ["D1"],
                "delta": ["src/a.py"], "reviewers": ["test"]}  # fmt: skip
    told = {}
    for role in ("code", "test"):
        c = Case(tmp_path / role, monkeypatch)
        c.ledger = VERSIONED
        c.write("build/round-1.md", "Built.\n- VERSION: D1: fig-v10\n")
        state = _state(next="review", round=2, missing=["code", "test"],
                       reviewers=["code", "test"], answered=answered)  # fmt: skip
        told[role] = c.task(state, "review", role)
    assert [r for r, t in told.items() if said in t] == ["test"], told


def test_the_approver_is_told_of_merge_base_checks_only_when_warned(tmp_path, monkeypatch) -> None:
    """511 R8: the approve prompt names each warned check and `"$SDLC_BASE"`; a change with no
    `checks.md`, no warning, or a `checks` call that fails gets no part, and is never refused."""

    def told(name: str, render, **over) -> str:
        case = Case(tmp_path / name, monkeypatch)
        return _marked(render(case, **over), case.root)

    warned = told("warned", _approve_checks_base)
    assert MERGE_BASE_WARNING in warned and '"$SDLC_BASE"' in warned, warned
    plain = told("plain", _approve)
    assert "SDLC_BASE" not in plain, plain
    for name, over in (("none", {"written": False}), ("unwarned", {"warnings": ()}),
                       ("failed", {"code": 1})):  # fmt: skip
        assert told(name, _approve_checks_base, **over) == plain, name


def test_every_shell_role_s_prompt_says_how_to_run_the_old_code(tmp_path, monkeypatch) -> None:
    """747 R8: every session of a role that may not edit but has a shell (`SHELL_ROLES`) is told,
    last, how to run the code from before the change, the fork filled in (`git merge-base`'s,
    here `f0f0f0f`, in a build or patch round, the rebase's at the landing): each golden case and
    each such role's review at the three places it runs, the landing's built as `agent` builds
    it, through `_task()`; and no other role's prompt holds the part."""
    roles: list[str] = []
    real = factory._task

    def task(root, folder, state, name, role, *args, **kw):
        roles.append(role)
        return real(root, folder, state, name, role, *args, **kw)

    def land(self: Case, name: str, role: str) -> str:
        self.write("reviews/land-1/.keep", "")
        return self.task(_state(), name, role)

    monkeypatch.setattr(factory, "_task", task)
    monkeypatch.setattr(Case, "land", land)
    part = factory.prompt_part("common", "before", fork="f0f0f0f")
    builds = dict(CASES)
    for role in factory.SHELL_ROLES:
        if role == "arbiter":
            continue
        builds[f"747-review-{role}"] = lambda c, r=role: c.task(
            _state(next="review", missing=[r]), "review", r
        )
        builds[f"747-land-review-{role}"] = lambda c, r=role: c.land("land-review", r)
        builds[f"747-patch-review-{role}"] = lambda c, r=role: _patch(
            c, "patch-review", r, missing=[r]
        )
    told_to = set()
    for name, build in sorted(builds.items()):
        roles.clear()
        told = build(Case(tmp_path / name, monkeypatch))
        if not isinstance(told, str):
            continue
        if set(roles) & set(factory.SHELL_ROLES):
            assert told.endswith("\n\n" + part), name
            told_to |= set(roles)
        else:
            assert "git archive" not in told, name
    assert set(factory.SHELL_ROLES) <= told_to, told_to
