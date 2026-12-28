"""The short approval questions (499): `start --for build` and `land-check` give `question`, the
short form a person reads, `details`, the long builder's text up to its answers, and `typed`, the
answers left out of the dialog. Each form is built here two ways: through `start` itself on a
fixture repo where one is cheap, and from a `start`-shaped dict through the same builders
`start` and `land-check` call, for the forms whose fixtures live in other files."""

from __future__ import annotations

import re
from pathlib import Path

import pytest
from factory_helpers import (
    NAME,
    ROOT,
    _change,
    _escalated,
    _load,
    _on_main,
    _run,
    _tier1_run,
    _upgraded,
    factory,
)

metrics = _load("short_questions_metrics", ROOT / "scripts" / "metrics.py")

DET = "show the details"
WAIT_HOLDS = {"change": "288-open-one", "why": "depends_on"}
SAME = {"path": "src/run_state.py", "unread": False, "layout_only": False, "touched": ["read"],
        "named": ["read"], "sensitive": False, "added": 3, "removed": 1, "lines": 90}  # fmt: skip
OTHER = {**SAME, "path": "src/evidence.py", "touched": [], "named": []}
WAIT_SAME = {"change": "289-open-two", "why": "edits src/run_state.py", "hold": False,
             "overlap": [SAME]}  # fmt: skip
WAIT_OTHER = {"change": "290-open-three", "why": "edits src/evidence.py", "hold": False,
              "overlap": [OTHER]}  # fmt: skip
PATCH = {"round": 1, "answers": [{"id": "D1"}, {"id": "D3"}], "kept": [], "carried": None,
         "words_required": False, "running": False,
         "review": {"sensitive": False, "lines": 40}}  # fmt: skip


def _start(tier: int = 1, **more) -> dict:
    """`start`'s output as the build or seed form reads it, without a repo."""
    cfg, _ = factory.load_config(Path("/nonexistent"))
    light = {**cfg["light"], "reviewers": factory.light_reviewers(cfg, tier)}
    models = {r: "opus" for r in factory.ROLES}
    return {**cfg, "light": light, "max_runs": factory.max_runs(cfg), "change": NAME,
            "seed": "2026-12-20-36", "ids": None, "slug": "keep-drafts", "tier": tier,
            "spec": False, "base": "main", "models_at": {"light": models, "full": models},
            "hold_only": False, **more}  # fmt: skip


def _build(start: dict, check: str | None = None, waits: list[dict] | None = None) -> dict:
    """The fields `start` gives a change's build: the long question, held when `waits`, and the
    short form, as `cmd_start()` joins them."""
    long = factory.build_question(start, check, [])
    opening, eye = factory.build_short(start, check)
    hold = None
    if waits:
        long, hold = factory.holding.held_question(long, waits, NAME, seed=False, run="r")
        eye += factory.holding.held_lines(waits, hold)
    return {**factory.ask_fields(long, opening, eye, hold), "long": long, "hold": hold}


def _seed(start: dict, ids_from=None, setup=None, waits=None) -> dict:
    """The fields `start` gives a seed, as `cmd_seed_start()` joins them."""
    long = factory.seed_question(start, None, [], None, "self", ids_from, setup=setup)
    opening, eye = factory.seed_short(start, None, ids_from, setup)
    hold = None
    if waits:
        long, hold = factory.holding.held_question(
            long, waits, "NNN-keep-drafts", seed=True, spec_on_release=start["hold_only"]
        )
        eye += factory.holding.held_lines(waits, hold)
    return {**factory.ask_fields(long, opening, eye, hold), "long": long, "hold": hold}


def _patch(patch: dict, check: str | None = "./check.sh") -> dict:
    long = factory.patch_round.patch_question(NAME, patch, check)
    fields = factory.ask_fields(long, *factory.patch_short(NAME, patch, check))
    return {**fields, "long": long, "hold": None}


def _entry(name: str, **parts) -> dict:
    empty = {"checks": [], "cases": {}, "undone": [], "assumed": [], "recover": [], "nits": [],
             "signals": []}  # fmt: skip
    return {"change": name, **empty, **parts}


def _land(batch: list[dict], gated: bool = True) -> dict:
    long = factory.landing.land_question(batch, "main", gated=gated)
    fields = factory.ask_fields(long, *factory.landing.land_short(batch, "main", gated))
    return {**fields, "long": long, "hold": None}


RESTART = {"archive": "decision-1.md", "round": 4}
WHY = ["the run's rounds ran out"]
FORMS = {
    "plain": lambda: _build(_start()),
    "spec draft": lambda: _build(_start(2, spec=True)),
    "restart": lambda: _build(_start(restart=RESTART)),
    "restart, Fable recommended": lambda: _build(
        _start(restart=RESTART, fable={"offered": True, "recommended": True, "why": WHY})
    ),  # fmt: skip
    "restart, Fable offered": lambda: _build(
        _start(restart=RESTART, fable={"offered": True, "recommended": False, "why": []})
    ),  # fmt: skip
    "upgraded": lambda: _build(_start(2, upgraded={"round": 2, "decision": "D1", "answer": "x"})),
    "reask": lambda: _build(_start(reask={"round": 1, "roles": ["code", "builder"]})),
    "Fable chosen": lambda: _build(
        _start(
            models_at={
                "full": {**{r: "opus" for r in factory.ROLES}, "builder": factory.FABLE},
                "light": {r: "opus" for r in factory.ROLES},
            }
        )
    ),  # fmt: skip
    "held, hold first": lambda: _build(_start(), waits=[WAIT_HOLDS, WAIT_SAME]),
    "held, spec draft": lambda: _build(_start(2, spec=True), waits=[WAIT_HOLDS]),
    "held, overlaps only": lambda: _build(_start(), waits=[WAIT_SAME, WAIT_OTHER]),
    "patch": lambda: _patch(PATCH),
    "patch, words required": lambda: _patch({**PATCH, "answers": [], "words_required": True}, None),
    "patch, running": lambda: _patch({**PATCH, "running": True}),
    "seed, Tier 1": lambda: _seed(_start(1)),
    "seed, Tier 2": lambda: _seed(_start(2, spec=True)),
    "seed, Tier 2 held": lambda: _seed(_start(2, spec=True), waits=[WAIT_HOLDS]),
    "seed, hold_only": lambda: _seed(_start(2, spec=True, hold_only=True), waits=[WAIT_HOLDS]),
    "seed, overlaps only": lambda: _seed(_start(1), waits=[WAIT_OTHER]),
    "landing": lambda: _land(
        [_entry("497-a"), _entry("498-b", signals=["the approver escalated"])]
    ),
    "landing, ungated": lambda: _land([_entry("497-a")], gated=False),
}


def _answers(long: str) -> list[str]:
    return long.rpartition(" (")[2].removesuffix(")").split(" / ")


def _dialog(question: str) -> list[str]:
    return question.splitlines()[-1].rpartition(" (")[2].removesuffix(")").split(" / ")


# ---------------------------------------------------------------- R1: two texts, one call


@pytest.mark.parametrize("form", FORMS)
def test_the_details_are_todays_text_up_to_its_answers(form) -> None:
    """R1: `details` is the long builder's text up to its ` (<answers>)`, byte for byte, so every
    clause of today's text is in it."""
    got = FORMS[form]()
    assert got["details"] == got["long"].rpartition(" (")[0]
    body = got["long"].rpartition(" (")[0]
    missing = [c for c in re.split(r", |; |: ", body) if c not in got["details"]]
    assert not missing, missing


# ---------------------------------------------------------------- R2: the short form's shape


def _parts(question: str) -> dict:
    """`question` read as R2's parts, failing on any other line."""
    lines = question.split("\n")
    opening, last, middle = lines[0], lines[-1], lines[1:-1]
    assert opening.startswith("Yes ") and opening.endswith("."), opening
    assert last.startswith(f"{factory.SHORT_ASK} (") and last.endswith(")"), last
    eye = [ln for ln in middle if ln.startswith("⚠ ")]
    typed = [ln for ln in middle if ln.startswith("Also, typed: ")]
    assert len(typed) <= 1, typed
    assert middle == eye + typed, f"a line R2 doesn't name: {middle}"
    return {"opening": opening, "eye": eye, "typed": typed, "ask": last}


@pytest.mark.parametrize("form", FORMS)
def test_the_short_form_has_r2s_shape(form) -> None:
    """R2: one `Yes ` line, `⚠ ` lines, at most one `Also, typed:` line naming each typed answer
    but `no`, then `SHORT_ASK` and the dialog's answers; metrics reads it as a question."""
    got = FORMS[form]()
    parts = _parts(got["question"])
    named = [t for t in got["typed"] if t != "no"]
    if named:
        line = " ".join(parts["typed"])
        assert all(f"`{t}`" in line for t in named), (named, got["question"])
    else:
        assert parts["typed"] == [], parts["typed"]
    assert metrics._ends_with_question(got["question"]), got["question"]


# ---------------------------------------------------------------- R5: at most four answers


@pytest.mark.parametrize("form", FORMS)
def test_at_most_four_answers_with_show_the_details(form) -> None:
    """R5: today's answers keep, `show the details` added: the `yes` answers first, then it, then
    the rest, the first four the dialog's and the rest typed, with the hold's own typed answers
    kept typed; every `hold.typed` entry is in `typed`."""
    got = FORMS[form]()
    dialog, hold = _dialog(got["question"]), got["hold"] or {}
    assert len(dialog) <= 4 and DET in dialog, dialog
    today = _answers(got["long"])
    own = [t for t in hold.get("typed", []) if t in (hold.get("answer"), hold.get("plain"))]
    today += [t for t in hold.get("typed", []) if t not in own and t not in today]
    kept = [a for a in today if a not in own]
    expected = [a for a in kept if a.startswith("yes")] + [DET]
    expected += [a for a in kept if not a.startswith("yes")] + own
    assert dialog + got["typed"] == expected, (dialog, got["typed"])
    assert set(hold.get("typed", [])) <= set(got["typed"]), (hold, got["typed"])


@pytest.mark.parametrize("form, dialog, typed", [
    ("plain", ["yes", DET, "change the reviewers or rounds", "no"], []),
    ("seed, Tier 2", ["yes", DET, "edit the intent", "revise a requirement"],
     ["change the tier"]),
    ("seed, Tier 1", ["yes", DET, "edit the intent", "change the tier"], ["no"]),
    ("landing", ["yes", "yes, with a change", DET, "leave one out"], ["no"]),
    ("patch, words required", ["yes, <words>", DET, "no"], []),
])  # fmt: skip
def test_the_answers_the_spec_names(form, dialog, typed) -> None:
    """R5's own cases: `no` leaves the Tier 1 seed's and landing's dialogs, a Tier 2 seed's
    `change the tier` goes to `typed`, a patch round needing words keeps `no`."""
    got = FORMS[form]()
    assert (_dialog(got["question"]), got["typed"]) == (dialog, typed)


# ---------------------------------------------------------------- R3: the same every run stays out


FULL_CONFIG = (
    '[commands]\ncheck = "./check.sh"\nround_check = "./check.sh --quick"\n'
    'worktree_setup = "make setup"\n\n[review]\nsensitive = ["src/auth/"]\n\n'
    '[archive]\nids_from = "github"\n'
)
UI_TABLE = '[ui]\nserve = "npm run dev"\nshoot = "shot {url} {out}"\npaths = ["web/"]\n'


def _same_every_run(start: dict, question: str) -> None:
    """None of R3's terms in `question`, and at most 70 words."""
    for term in ("./check.sh", factory.DOCS_ROUND_CLAUSE.strip(", "), "npm run dev",
                 "read-only list", f"at most {start['max_runs']}", "agent runs",
                 f"agents in {start['mode']}", "when the diff touches no"):  # fmt: skip
        assert term not in question, (term, question)
    for name in start["reviewers"]:
        assert not re.search(rf"\b{re.escape(name)}\b", question), (name, question)
    assert not re.search(r"\d+ (more )?rounds?\b", question), question
    assert len(question.split()) <= 70, (len(question.split()), question)


def test_a_build_leaves_out_what_is_the_same_on_every_run(tmp_path, capsys) -> None:
    """R3: on a base setting everything a clause reads, the build's short form names none of it,
    in at most 70 words, while its details still do."""
    root = _change(tmp_path, 1, "plan", config=FULL_CONFIG)
    _on_main(root, UI_TABLE)
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0, out
    _same_every_run(out, out["question"])
    for term in ("./check.sh", "read-only list", "npm run dev", "docs-only"):
        assert term in out["details"], term


@pytest.mark.parametrize("mode", ["bypassPermissions", "dontAsk"])
def test_a_widening_mode_stays_in_the_details(mode) -> None:
    """D1 (confirmed): a `mode` that widens what agents may do is the same on every run of the
    repo, so neither the build's nor the seed's short form warns of it; the details name it."""
    start = _start(2, spec=True, mode=mode)
    for got in (_build(start), _seed(start)):
        assert mode not in got["question"], got["question"]
        assert f"agents in {mode}" in got["details"], got["details"]


def test_a_tier_2_seed_leaves_out_what_is_the_same_on_every_run() -> None:
    """R3, for the Tier 2 seed: its short form, with GitHub ids and a setup command, names none of
    the run's terms in at most 70 words; the setup command is its one fact."""
    start = _start(2, spec=True, ui={"serve": "npm run dev", "shoot": "s", "paths": ["web/"]})
    long = factory.seed_question(start, "./check.sh", ["src/auth/"], "serving O1 (Few stops)",
                                 "self", "github", setup="make setup")  # fmt: skip
    opening, eye = factory.seed_short(start, "./check.sh", "github", "make setup")
    question = factory.ask_fields(long, opening, eye)["question"]
    _same_every_run(start, question)
    assert "`make setup`" in question and "GitHub issue" in question, question


# ---------------------------------------------------------------- R4: what needs the eye


FACTS = [
    ("restart", ["decision-1.md", "round 4"]),
    ("upgraded", ["as Tier 2", "round 2"]),
    ("spec draft", ["writes this spec"]),
    ("patch", ["patch round 1", "D1, D3"]),
    ("plain", ["⚠ No gate configured"]),
    ("Fable chosen", [f"the builder on Fable ({factory.FABLE_SPEND})"]),
    ("reask", ["A paid run", "the code reviewer and the builder", "round 1's reply"]),
    ("restart, Fable recommended", ["Recommended: yes, on Fable", WHY[0], factory.FABLE_SPEND]),
    ("restart, Fable offered", ["Or yes, on Fable", factory.FABLE_SPEND]),
    ("held, hold first", ["⚠ Waits on 288-open-one (depends_on), not yet closed.",
                          "`yes, build once 288 land` sets depends_on: and starts this run",
                          "in the same code as 289-open-two's read",
                          "the landing train absorbs it"]),
    ("held, overlaps only", ["Overlaps 290-open-three", "not in the same code",
                             "`yes, build once 289 land`", "Recommended: yes"]),
    ("seed, Tier 2", ["2026-12-20-36", "Tier 2", "NNN-keep-drafts",
                      "a new worktree and branch off main"]),
    ("landing", ["497-a, 498-b", "⚠ 498-b: the approver escalated."]),
    ("landing, ungated", ["⚠ Not gated, since main names no [commands] check."]),
]  # fmt: skip


@pytest.mark.parametrize("form, facts", FACTS, ids=[f for f, _ in FACTS])
def test_each_fact_is_in_the_short_form(form, facts) -> None:
    """R4: each fact a run has is in `question`, never only in `details`."""
    question = FORMS[form]()["question"]
    missing = [f for f in facts if f not in question]
    assert not missing, (missing, question)


def test_a_seeds_own_facts_are_in_the_short_form() -> None:
    """R4, a seed's: every id, the GitHub issue a yes opens, each nit taken in beyond the group
    and the setup command its yes runs."""
    start = _start(1, ids=["2026-12-20-36", "2026-12-20-37"], nits_beyond=["2026-12-20-9"])
    question = _seed(start, "github", "make setup")["question"]
    for fact in ("2026-12-20-36 and 2026-12-20-37", "and its GitHub issue",
                 "⚠ Takes nit 2026-12-20-9 in from the register.",
                 "⚠ Runs `make setup` from the main checkout"):  # fmt: skip
        assert fact in question, (fact, question)


def test_a_landings_signals_and_cases_are_in_the_short_form() -> None:
    """R4, a landing's: each change's signals on one line led by its name, joined by `; `, and
    the skills' cases' total ceiling."""
    batch = [_entry("497-a", signals=["unreviewed: 2 paths", "the approver escalated"],
                    cases={"scope": ["c"], "cap_usd": 5}),
             _entry("498-b", cases={"scope": ["c"], "cap_usd": 3})]  # fmt: skip
    question = _land(batch)["question"]
    assert "⚠ 497-a: unreviewed: 2 paths; the approver escalated." in question, question
    assert "at most $8" in question and "⚠ 498-b" not in question, question


@pytest.mark.parametrize("stage", ["plan", "test"])
def test_start_gives_the_three_keys(tmp_path, capsys, stage) -> None:
    """R1, R5 through `start` itself: a plain build and an escalated change's restart each give
    `details` as the long builder words it for the same output, a short `question` of R2's shape
    and `typed`; with refusals, none of the three."""
    root = _change(tmp_path, 1, stage)
    if stage == "test":
        _escalated(root)
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0, out
    long = factory.build_question(out, None, [])
    assert out["details"] == long.rpartition(" (")[0]
    _parts(out["question"])
    dialog, typed = factory.dialog_answers(_answers(long))
    assert (_dialog(out["question"]), out["typed"]) == (dialog, typed)
    refused = _change(tmp_path / "refused", 2, "test")
    code, out = _run(capsys, factory.cmd_start, refused, "008", "build")
    assert code == 1 and (out["question"], out["details"], out["typed"]) == (None, None, None)


def test_an_upgraded_run_through_start(tmp_path, capsys) -> None:
    """R1, R4 through `start`: an upgraded run's details are today's, its short form names the
    round it builds."""
    root, folder = _tier1_run(tmp_path)
    _upgraded(root, folder)
    code, out = _run(capsys, factory.cmd_start, root, "008", "build")
    assert code == 0, out
    assert out["details"] == factory.build_question(out, None, []).rpartition(" (")[0]
    assert "round 2" in out["question"] and "as Tier 2" in out["question"], out["question"]


@pytest.mark.parametrize("gated", [True, False], ids=["gated", "ungated"])
def test_a_landings_short_form_says_it_patches_in_place(gated) -> None:
    """581 R16: the landing's short form says, as its yes covers, that a red or a kept change is
    patched in place, and how many rounds a change gets; the details say the whole clause."""
    fields = _land([_entry("497-a"), _entry("498-b")], gated=gated)
    said = "A red or a kept change is patched in place, up to 3 rounds a change."
    assert said in fields["question"].splitlines()[0], fields["question"]
    assert "a change whose landing review keeps changes patched in place" in fields["long"]
