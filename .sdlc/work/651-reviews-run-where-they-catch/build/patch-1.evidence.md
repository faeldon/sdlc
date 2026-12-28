# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7a3da204-1c4a-4948-8d06-49e98999227e
Task: patch

### Call 1

Command:
    grep -n "R5\|R6\|R7\|R8" .sdlc/work/651-reviews-run-where-they-catch/spec.md | cut -c1-400; echo ---; grep -n "D1" -A8 .sdlc/work/651-reviews-run-where-they-catch/decisions.md | head -20; echo ---; grep -n "def raised_roles\|def no_review_why\|def train_round_reviewers\|def reviewed_by\|raised_roles(\|train_round_reviewers(\|no_review_why(\|reviewed_by(" plugins/factory/scripts/*.py
Exit: 0
Output:
    10:- [x] D3 (approver round 2, look): `landing.py` and `train.py` round rules R5 to R7 — a sensitive-path patch round with no security read. This is D1's choice, shown as its own look so the person decides it in `/sdlc-factory:decide`. → de
    11-  - RISK: medium: builder code on a sensitive path could land after the yes with only the gate behind it.
    ---
    plugins/factory/scripts/patch_round.py:130:def raised_roles(ask: dict, ledger: list[dict]) -> list[str]:
    plugins/factory/scripts/patch_round.py:143:def no_review_why(ask: dict, paths: list[str]) -> str | None:
    plugins/factory/scripts/patch_round.py:228:    that raised what it offers (`raised_roles()`, 651 R8). At `stage: test` for a READY
    plugins/factory/scripts/patch_round.py:282:    roles = raised_roles(offered, list(ledger.values()))
    plugins/factory/scripts/patch_round.py:292:def reviewed_by(patch: dict) -> str:
    plugins/factory/scripts/patch_round.py:313:    review = f"reviewed {reviewed_by(patch)}{when} (none if it changes no code)"
    plugins/factory/scripts/patch_round.py:340:        f"Review: {reviewed_by(patch)}, on a sensitive path or past "
    plugins/factory/scripts/patch_round.py:414:    (`raised_roles()`), or the run's full panel when none did (651 R5), and none on a round with no
    plugins/factory/scripts/patch_round.py:415:    code to read (`no_review_why()`, R7); `done` once the report reads,
    plugins/factory/scripts/patch_round.py:473:    if none := no_review_why(ask, paths):
    plugins/factory/scripts/patch_round.py:478:        (raised_roles(ask, factory.read_ledger(folder)) or list(cfg["reviewers"])) if due else []
    plugins/factory/scripts/patch_round.py:515:    builder's report reads: its reviewers (`train_round_reviewers()`), none on a round with no
    plugins/factory/scripts/patch_round.py:516:    code to read or on a red alone (`no_review_why()`, 651 R7), each reply counted
    plugins/factory/scripts/patch_round.py:529:    if none := no_review_why(ask, paths):
    plugins/factory/scripts/patch_round.py:536:        roles = train_round_reviewers(raised_roles(ask, factory.read_ledger(folder)), joins)
    plugins/factory/scripts/patch_round.py:642:def train_round_reviewers(raised: list[str], docs_joins: bool) -> list[str]:
    plugins/factory/scripts/patch_round.py:644:    the roles that raised the kept lines it builds (`raised_roles()`), and `docs` where the docs

### Call 2

Command:
    sed -n 55,95p .sdlc/work/651-reviews-run-where-they-catch/spec.md; echo ======; sed -n 100,175p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
        which `mended()` and `reasked()` skip."""
        path = folder / factory.run_records.MENDED
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        return {role for role, _, rnd in (ln.partition(" ") for ln in lines) if rnd == f"patch-{k}"}


    def patch_fixes(folder: Path, k: int) -> int:
        """How many times patch round `k`'s builder was sent its red gate (`build/patch-<k>.fixes`)."""
        path = factory.patch_path(folder, k, "fixes")
        return len(path.read_text(encoding="utf-8").split()) if path.is_file() else 0


    def patch_reviews(folder: Path, k: int, roles: list[str]) -> dict[str, dict]:
        """Patch round `k`'s replies by role, each `{verdict, changes}` as `opening()` reads it, its
        verdict None when it reads none."""
        found = {}
        for role in roles:
            path = factory.patch_path(folder, k, "reviews") / f"{role}.md"
            if not path.is_file():
                continue

### Call 3

Command:
    sed -n 220,350p plugins/factory/scripts/patch_round.py; echo =====; sed -n 405,560p plugins/factory/scripts/patch_round.py; echo ====; sed -n 636,665p plugins/factory/scripts/patch_round.py
Exit: 0
Output:
        full panel because a review is due, nor a role for its paths or its red alone. Pure."""
        roles = {*raised, *(["docs"] if docs_joins else [])}
        return [r for r in factory.run_records.REVIEWERS if r in roles]


    def train_rounds(root: Path, folder: Path, began: str | None) -> dict[int, dict]:
        """The patch rounds the landing train begun at `began` opened on change `folder` (581 R11),
        their ask records by round, oldest first: counted across the train's moves of the base."""
        if not began:
            return {}
        asks = factory.patch_asks(root, folder)
        return {k: asks[k] for k in sorted(asks) if asks[k]["opened"] == began}


    def done_record(root: Path, folder: Path, k: int) -> dict | None:
        """A done round's record (581 R8, R12): `{kept, tree, tip}`, its `KEPT:` lines as `<role>:
        <change>` each, its `DONE-TREE:` and whether it was gated at the tip alone (`GATE: tip`, 614
        R6), or None when round `k` isn't done."""
        path = factory.patch_path(folder, k, "done")
        if not factory.vouched(root, folder, path):

### Call 4

Command:
    grep -n "PATCHED_SAID\|PATCHED_KEPT_SAID\|RED_ONLY_WHY\|NO_CODE_WHY" plugins/factory/scripts/*.py | cut -c1-160; grep -n "raised what\|answers a red\|red alone" plugins/factory/README.md docs/*.md plugins/factory/skills/*/SKILL.md plugins/factory/skills/*/*.md | cut -c1-200
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:4462:NO_CODE_WHY = "it changes nothing outside the change folders, so there is no code to read"
    plugins/factory/scripts/factory.py:4463:RED_ONLY_WHY = "it answers a red gate and builds no kept line, which the gate itself judges"
    plugins/factory/scripts/landing.py:1881:    review keeps changes, patched in place (`PATCHED_SAID`, 581 R16), a conflict resolved by one
    plugins/factory/scripts/landing.py:1961:        f"gated once at the tip ({REUSE_SAID}; {PATCHED_SAID.format(n=factory.TRAIN_PATCHES)}; "
    plugins/factory/scripts/landing.py:1965:        f"{PATCHED_KEPT_SAID.format(n=factory.TRAIN_PATCHES)})"
    plugins/factory/scripts/landing.py:1994:PATCHED_SAID = (
    plugins/factory/scripts/landing.py:2001:PATCHED_KEPT_SAID = (
    plugins/factory/scripts/patch_round.py:145:    change folders is empty (`NO_CODE_WHY`), or a train opened it for a red gate and it builds no
    plugins/factory/scripts/patch_round.py:146:    kept line (`RED_ONLY_WHY`)."""
    plugins/factory/scripts/patch_round.py:148:        return factory.NO_CODE_WHY
    plugins/factory/scripts/patch_round.py:150:        return factory.RED_ONLY_WHY
    plugins/factory/README.md:338:  that answers a red alone, or changes no code, 651) run together, its arbiter weighs what they
    plugins/factory/README.md:1054:a `[review] sensitive` path or passes `[patch] review_lines`, by the reviewers that raised what it

### Call 5

Command:
    sed -n 1990,2010p plugins/factory/scripts/landing.py; echo ---; sed -n 330,342p plugins/factory/README.md; echo ---; sed -n 1048,1062p plugins/factory/README.md; echo ---; grep -n "def cmd_patch_verdicts\|patch_verdicts(root" -A6 plugins/factory/scripts/*.py | grep -n "cfg" | head; grep -n "651" plugins/factory/README.md | cut -c1-140
Exit: 0
Stages: 0 0
Output:
    a `[review] sensitive` path or passes `[patch] review_lines`, by the reviewers that raised what it
    builds (each kept line's role, and the role whose line each answer answers), or the run's full
    panel when none did (your words alone, a carried fix, a builder's or an approver's question); a
    round that changes nothing outside the change folders is never reviewed (651). Then
    `patch-verdicts --record` ends it, `done` or `stop`. No arbiter runs: changes a reviewer asks for
    stop the round, and the next one offers them as kept. A kept line is offered to every round until
    one that names it is done, so the round after one that stopped may find some already built, and
    its report says so. No approver runs either: `decision.md`,
    `spec.md`, the stage and every archived decision stay as they were, and autopilot never opens or
    ---
    10:plugins/factory/scripts/factory.py:11736:        state = patch_round.patch_verdicts(root, folder, cfg)
    17:plugins/factory/scripts/patch_round.py:408:def patch_verdicts(root: Path, folder: Path, cfg: dict) -> dict:
    33:plugins/factory/scripts/patch_round.py:924:    out = patch_verdicts(root, folder, cfg)
    41:plugins/factory/scripts/patch_round.py:940:    v = patch_verdicts(root, folder, cfg)
    338:  that answers a red alone, or changes no code, 651) run together, its arbiter weighs what they
    974:  at either tier, since it caught nothing there (651). The tier never picks the depth. **The
    1057:round that changes nothing outside the change folders is never reviewed (651). Then
    1345:server, so a round's two start together. **A review whose page didn't change is left out** (651):
    1994:- **The landing's behaviour review runs only where it can catch something** (651): after every
    1999:- **The light depth runs no test reviewer** (651), at either tier: it caught nothing there in the

### Call 6

Command:
    sed -n 11725,11738p plugins/factory/scripts/factory.py; sed -n 918,926p plugins/factory/scripts/patch_round.py; grep -n "def test_a_patch_round_is_reviewed_by_the_roles_it_answers\|def test_a_train_round_is_reviewed_by_its_kept_roles\|def test_an_empty_or_gate_fault_patch_round_is_not_reviewed\|def test_the_patch_texts_say_who_reviews\|def _sensitive_cfg\|sensitive = " tests/test_patch_round.py | head
Exit: 0
Stages: 0 0
Output:
        start with its path, the rule `evidence_mend()` keeps (290 R3)."""
        if task in LAND_TASKS:
            state = landing.land_verdict(root, folder, cfg, land_round(folder))
        if task in PATCH_TASKS:
            state = patch_round.patch_verdicts(root, folder, cfg)
        where = target.relative_to(folder).as_posix()
        return [p for p in state["problems"] if p.startswith(where)]
        folder, refusal = factory.find_change(root, ident)
        if refusal:
            return factory.emit({"refusals": [refusal]}, 1)
        if record and factory.autopilot_running(root):
            return factory.emit({"refusals": [factory.NO_PATCH_AUTOPILOT]}, 1)
        cfg, _ = factory.load_config(root)
        out = patch_verdicts(root, folder, cfg)
        if record and out["next"] in ("done", "stop") and not out["recorded"] and out["round"]:
            if why := _record_patch_end(root, folder, out):
    354:    root = _ready(tmp_path, extra='[review]\nsensitive = ["src/secret/"]\n')
    1125:def test_a_patch_round_is_reviewed_by_the_roles_it_answers(
    1155:def test_a_train_round_is_reviewed_by_its_kept_roles(
    1180:def test_an_empty_or_gate_fault_patch_round_is_not_reviewed(

### Call 7

Command:
    sed -n 1080,1260p tests/test_patch_round.py; sed -n 345,380p tests/test_patch_round.py
Exit: 0
Output:
        assert due(root, cfg, ["src/secret/k.py"], 1)[0] is True
        assert due(root, cfg, ["src/a.py"], 5) == (False, "it changes 5 lines and no sensitive path")
        assert due(root, cfg, ["src/a.py"], 6)[0] is True
        assert due(root, cfg, ["img.png"], None)[0] is True, "a binary file counts as past"
        assert due(root, {"patch": {"review_lines": 0}}, ["src/a.py"], 1)[0] is True

        base = factory.worktree_tree(root)
        (root / "src").mkdir()
        (root / "src" / "a.py").write_text("a\nb\nc\n", encoding="utf-8")
        (root / "img.png").write_bytes(b"\x89PNG\0\0\1")
        now = factory.worktree_tree(root)
        assert factory.patch_round.patch_lines(root, base, now) is None, "the binary file"
        (root / "img.png").unlink()
        assert factory.patch_round.patch_lines(root, base, factory.worktree_tree(root)) == 3


    # ---------------------------------------------------------------- R14: the steps


    def test_patch_verdicts_walks_a_round_to_done_and_to_each_stop(

### Call 8

Command:
    grep -n "^def _ready\|^def _on_main\|^def _src\|^def _train_round\|^def _reviewed" -A22 tests/test_patch_round.py | head -130
Exit: 0
Stages: 0 0
Output:
    815-    read = factory.patch_round.review_build(root, folder)
    816-    where = factory.patch_path(folder, 1, "reviews")
    817-    where.mkdir(parents=True, exist_ok=True)
    818-    for role in roles:
    819-        said = (asks or {}).get(role)
    820-        text = f"VERDICT: CHANGES\n- CHANGE: {said}\n" if said else "VERDICT: PASS\n"
    821-        (where / f"{role}.md").write_text(text, encoding="utf-8")
    822-        assert (
    823-            factory.patch_round.record_review_build(root, folder, where / f"{role}.md", read)
    824-            is None
    825-        )
    826-
    827-
    828-def _arbitrated(root: Path, text: str) -> Path:
    829-    """The arbiter's `verified.md` for round 1, as `cmd_agent` writes and records it (581 R8)."""
    830-    folder = _folder(root)
    831-    target = factory.patch_path(folder, 1, "reviews") / factory.run_records.VERIFIED
    832-    target.write_text(text, encoding="utf-8")
    833-    read = factory.patch_round.review_build(root, folder)
    834-    assert factory.patch_round.record_review_build(root, folder, target, read) is None

### Call 9

Command:
    grep -n "^reviewers = \|\"reviewers = \|'reviewers = " tests/test_patch_round.py tests/test_factory_depth.py | head -5; grep -n "^def _on_main\|^def _gate_config" -A12 tests/test_patch_round.py tests/factory_helpers.py | head -40
Exit: 0
Stages: 0 0
Output:
    tests/factory_helpers.py-309-    _git(root, "checkout", "-q", NAME)
    tests/factory_helpers.py-310-
    tests/factory_helpers.py-311-
    tests/factory_helpers.py-312-def _on_base(root: Path, factory_toml: str) -> None:
    tests/factory_helpers.py-313-    """`factory_toml` committed on the base branch too (`_on_main()`), where `reviewers`, `[light]`
    tests/factory_helpers.py-314-    (569 D8), `[models]` and the rest of what shapes a run are read from, and left in the change's
    --
    tests/factory_helpers.py:325:def _gate_config(root: Path, command: str, extra: str = "") -> None:
    tests/factory_helpers.py-326-    """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,
    tests/factory_helpers.py-327-    whose own checkout then has no config of its own."""
    tests/factory_helpers.py-328-    _git(root, "checkout", "-q", "main")
    tests/factory_helpers.py-329-    (root / ".sdlc").mkdir(exist_ok=True)
    tests/factory_helpers.py-330-    text = f"[commands]\ncheck = {json.dumps(command)}\n{extra}"
    tests/factory_helpers.py-331-    (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
    tests/factory_helpers.py-332-    _git(root, "add", ".sdlc/config.toml")
    tests/factory_helpers.py-333-    _git(root, "commit", "-q", "-m", "gate")
    tests/factory_helpers.py-334-    _git(root, "checkout", "-q", NAME)
    tests/factory_helpers.py-335-
    tests/factory_helpers.py-336-
    tests/factory_helpers.py-337-def _gate(root, capsys) -> tuple[int, dict]:

### Call 10

Command:
    sed -n 312,324p tests/factory_helpers.py; grep -n "^from\|^import\|factory_helpers import" -A3 tests/test_patch_round.py | head -20
Exit: 0
Stages: 0 0
Output:
    # ---------------------------------------------------------------- the gate


    5:from __future__ import annotations
    6-
    7:import hashlib
    8:import json
    9:import re
    10:import uuid
    11:from pathlib import Path
    12-
    13:import pytest
    14:import test_evidence_record as evidence_tests
    15:import test_train as trains
    16:from factory_helpers import (
    17-    NAME,
    18-    RECONSIDERED,
    19-    _change,

### Call 11

Command:
    grep -n "_on_base\|^def terms\|    _on_main,$" tests/test_patch_round.py | head -5; sed -n 16,34p tests/test_patch_round.py
Exit: 0
Output:
    784:def terms(monkeypatch) -> dict:
    1234:    _on_base(unlisted, 'reviewers = ["code", "test"]\n')
    from factory_helpers import (
        NAME,
        RECONSIDERED,
        _change,
        _escalated,
        _gate_config,
        _git,
        _on_main,
        _run,
        factory,
    )

    # A patch round is the person's (R10): this suite may run inside a builder's own session.
    pytestmark = pytest.mark.usefixtures("as_the_person")
    ROOT = Path(__file__).resolve().parents[1]
    CHANGED = "- [x] D1 (code round 1, default): Page at 50? → decided: 100\n"
    LEDGER = "# Decisions\n\n" + CHANGED
    WORDS = "- [x] R1 (person, patch): name the flag keep_drafts\n"

### Call 12

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k security_read 2>&1 | grep -E "^E  |passed|failed|test_patch_round.py:[0-9]+:" | cut -c1-220 | head -6
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'review', 'why': None, ...}
    E       assert ('review', ['code']) == ('review', ['..., 'security'])
    E
    E         At index 1 diff: ['code'] != ['code', 'security']
    E         Use -v to get more diff
    tests/test_patch_round.py:1231: AssertionError

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text(encoding="utf-8")
    reps = [
    ('''def patch_review_due(
        root: Path, cfg: dict, paths: list[str], lines: int | None
    ) -> tuple[bool, str]:
        """Whether a patch round's diff is reviewed (R13), and why: its `paths` match the base
        branch's `[review] sensitive`, or its `lines` (`patch_lines()`, None past any limit) exceed the
        base branch's `[patch] review_lines`, 0 meaning always. The change's own `factory.toml` is
        never read for it."""
        base = factory._base(root)
        hit = factory.risk_paths(paths, factory._sensitive(root, base)) if base else []
        if hit:
    ''', '''def sensitive_hit(root: Path, paths: list[str]) -> list[str]:
        """The base branch's `[review] sensitive` patterns a patch round's `paths` match (R13)."""
        base = factory._base(root)
        return factory.risk_paths(paths, factory._sensitive(root, base)) if base else []


    def patch_review_due(
        root: Path, cfg: dict, paths: list[str], lines: int | None, hit: list[str] | None = None
    ) -> tuple[bool, str]:
        """Whether a patch round's diff is reviewed (R13), and why: its `paths` match the base
        branch's `[review] sensitive` (`hit`, read when not given), or its `lines` (`patch_lines()`,
        None past any limit) exceed the base branch's `[patch] review_lines`, 0 meaning always. The
        change's own `factory.toml` is never read for it."""
        if hit is None:
            hit = sensitive_hit(root, paths)
        if hit:
    '''),
    ('''    return [r for r in factory.run_records.REVIEWERS if r in roles]


    def no_review_why(ask: dict, paths: list[str]) -> str | None:
        """Why a patch round runs no reviewer whatever is due (651 R7), or None: its diff outside the
        change folders is empty (`NO_CODE_WHY`), or a train opened it for a red gate and it builds no
        kept line (`RED_ONLY_WHY`)."""
        if not paths:
            return factory.NO_CODE_WHY
        if ask["cause"] == "gate" and not ask["kept"]:
            return factory.RED_ONLY_WHY
        return None
    ''', '''    return [r for r in factory.run_records.REVIEWERS if r in roles]


    def with_security(roles: list[str], panel: list[str], sensitive: bool) -> list[str]:
        """A due patch round's `roles` with `security` added when it touches a `[review] sensitive`
        path and the run's `panel` holds it (651 D1), in `REVIEWERS` order: code written after the
        landing's yes is never judged by the gate alone there. Pure."""
        if not sensitive or "security" not in panel:
            return roles
        return [r for r in factory.run_records.REVIEWERS if r in {*roles, "security"}]


    def red_only(ask: dict) -> bool:
        """Whether a train opened the round for a red gate and it builds no kept line (651 R7)."""
        return ask["cause"] == "gate" and not ask["kept"]


    def no_review_why(ask: dict, paths: list[str], sensitive: bool = False) -> str | None:
        """Why a patch round runs no reviewer whatever is due (651 R7), or None: its diff outside the
        change folders is empty (`NO_CODE_WHY`), or it answers a red alone (`red_only()`) and touches
        no `[review] sensitive` path (`RED_ONLY_WHY`), which on one is read by security (D1)."""
        if not paths:
            return factory.NO_CODE_WHY
        if red_only(ask) and not sensitive:
            return factory.RED_ONLY_WHY
        return None
    '''),
    ('''    if none := no_review_why(ask, paths):
            out["review"] = {"due": False, "why": none, "roles": []}
            return {**out, "next": "done"}
        due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now))
        roles = (
            (raised_roles(ask, factory.read_ledger(folder)) or list(cfg["reviewers"])) if due else []
        )
    ''', '''    hit = sensitive_hit(root, paths)
        if none := no_review_why(ask, paths, bool(hit)):
            out["review"] = {"due": False, "why": none, "roles": []}
            return {**out, "next": "done"}
        due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now), hit)
        raised = raised_roles(ask, factory.read_ledger(folder)) or list(cfg["reviewers"])
        roles = with_security(raised, cfg["reviewers"], bool(hit)) if due else []
    '''),
    ('''    if none := no_review_why(ask, paths):
            due, why, roles = False, none, []
        else:
            due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now))
            base = factory._base(root)
            docs = factory.reviewed_docs(root, base) if base else []
            joins = factory.docs_review(docs, [], paths, root)
            roles = train_round_reviewers(raised_roles(ask, factory.read_ledger(folder)), joins)
    ''', '''    hit = sensitive_hit(root, paths)
        if none := no_review_why(ask, paths, bool(hit)):
            due, why, roles = False, none, []
        elif red_only(ask):
            due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now), hit)
            roles = with_security([], cfg["reviewers"], True)
        else:
            due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now), hit)
            base = factory._base(root)
            docs = factory.reviewed_docs(root, base) if base else []
            joins = factory.docs_review(docs, [], paths, root)
            raised = train_round_reviewers(raised_roles(ask, factory.read_ledger(folder)), joins)
            roles = with_security(raised, cfg["reviewers"], bool(hit))
    '''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:80]
        s = s.replace(o, n)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k "security_read or reviewed_by or not_reviewed or kept_roles or due_on_a_sensitive" 2>&1 | grep -E "^E  |passed|failed|test_patch_round.py:[0-9]+:" | cut -c1-220 | head -8
Exit: 0
Stages: 0 0 0 0
Output:
    5 passed, 48 deselected in 6.96s

### Call 14

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k "say_who_reviews" 2>&1 | grep -E "^E  |passed|failed|test_patch_round.py:[0-9]+:" | cut -c1-300 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'folder': '<tmp>/pytest-of-jafaeldo...test-3565/test_the_patch_question_and_pr0/sensitive/repo/.sdlc/work/008-reopen-drafts', 'for':
    E       assert ('by code, which raised what it builds, and security on its sensitive path' in "Patch 008-reopen-drafts in patch round 1: the builder, resumed, builds the answers D1, the base branch's round check ...ode, which raised what it
    tests/test_patch_round.py:1278: AssertionError
    1 failed, 52 deselected in 10.09s

### Call 15

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py")
    s = p.read_text(encoding="utf-8")
    reps = [
    ('''    roles = raised_roles(offered, list(ledger.values()))
        out = {
            "round": rnd, "answers": answers, "kept": kept, "carried": carried,
            "words_required": not (answers or kept or carried), "running": running,
            "review": {"sensitive": sensitive, "lines": factory._patch_cfg(root)[0]["review_lines"],
                       "roles": roles},
        }  # fmt: skip''', '''    roles = raised_roles(offered, list(ledger.values()))
        panel = factory.load_config(root)[0]["reviewers"]
        out = {
            "round": rnd, "answers": answers, "kept": kept, "carried": carried,
            "words_required": not (answers or kept or carried), "running": running,
            "review": {"sensitive": sensitive, "lines": factory._patch_cfg(root)[0]["review_lines"],
                       "roles": roles,
                       "security": bool(roles) and with_security(roles, panel, sensitive) != roles},
        }  # fmt: skip'''),
    ('''    """Who reviews a patch round `patch_offer()` offers (651 R8): the roles that raised what it
        builds, or the run's full panel when none did."""
        roles = patch["review"].get("roles") or []
        if roles:
            return f"by {factory._listed(roles)}, which raised what it builds"
    ''', '''    """Who reviews a patch round `patch_offer()` offers (651 R8): the roles that raised what it
        builds, and security where it touches a sensitive path (D1), or the run's full panel when
        none did."""
        roles = patch["review"].get("roles") or []
        if roles:
            more = ", and security on its sensitive path" if patch["review"].get("security") else ""
            return f"by {factory._listed(roles)}, which raised what it builds{more}"
    '''),
    ('''    `{round, answers, kept, carried, words_required, review, running}`, `review`'s `roles` those
        that raised what it offers (`raised_roles()`, 651 R8). At''', '''    `{round, answers, kept, carried, words_required, review, running}`, `review`'s `roles` those
        that raised what it offers (`raised_roles()`, 651 R8) and its `security` whether a sensitive
        path adds that reviewer (`with_security()`, D1). At'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:80]
        s = s.replace(o, n)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k "say_who_reviews" 2>&1 | grep -E "^E  |passed|failed|test_patch_round.py:[0-9]+:" | cut -c1-300 | head -4
Exit: 0
Stages: 0 0 0 0
Output:
    1 passed, 52 deselected in 0.47s

### Call 16

Command:
    grep -rn "raised what it builds\|answers a red alone" tests/ docs/ plugins/factory/skills plugins/factory/README.md | cut -c1-220
Exit: 0
Stages: 0 0
Output:
    tests/test_train.py:974:        "reviewers that raised what it builds (none for one that answers a red alone or changes "
    tests/test_patch_round.py:1225:    beside the roles that raised what it builds, while the run's panel holds it: a person's round
    tests/test_patch_round.py:1227:    answers a red alone, which off a sensitive path runs none."""
    tests/test_patch_round.py:1263:    assert "reviewed by code, which raised what it builds" in said, said
    tests/test_patch_round.py:1265:    assert "Review: by code, which raised what it builds" in out["preview"], out["preview"]
    tests/test_patch_round.py:1270:        "reviewed by the run's full panel, since no reviewer raised what it builds"
    tests/test_patch_round.py:1277:    said = "by code, which raised what it builds, and security on its sensitive path"
    tests/test_land.py:1458:    "raised what it builds (none for one that answers a red alone or changes no code); the train "
    tests/test_land.py:1549:        "reviewers that raised what it builds (none for one that answers a red alone or changes "
    tests/test_land.py:1587:        "reviewers that raised what it builds (none for one that answers a red alone or changes "
    tests/test_land.py:1630:        "change, each reviewed by the reviewers that raised what it builds (none for one that "
    plugins/factory/README.md:338:  that answers a red alone, or changes no code, 651) run together, its arbiter weighs what they

### Call 17

Command:
    sed -n 1450,1465p tests/test_land.py; sed -n 1540,1556p tests/test_land.py; sed -n 1582,1592p tests/test_land.py; sed -n 1624,1636p tests/test_land.py; sed -n 966,980p tests/test_train.py
Exit: 0
Output:
            "a loop, or a patch that changes these terms), brought up to date "
            "as often as main moves while landing, up to 3 times (a move that touches only the "
            "register rebased as each change closes, never gated or reviewed again), and closed in "
            "order, pushed as "
            "git.push says? (yes / yes, with a change / leave one out / no)"
        assert plain == (
            "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
            "shown, or the one you give, "
            "committed, stacked in this order on main, gated once at the tip (a change alone on the "
            "base reusing its round gate where that passed on the tree that lands, running only "
            "what a round check left out; a red tip bisected and the change at fault patched in "
            "place by the builder; a change whose landing review keeps changes patched in place "
            "too; up to 3 patch rounds a change, each gated and, beside its gate, reviewed by the "
            "reviewers that raised what it builds (none for one that answers a red alone or changes "
            "no code); the train stopping for you on a fourth round, a loop, or a patch that "
            "changes these terms; a conflict resolved by one landing agent and reviewed again), "
            "a marshal agent able to change this order (each change kept after what it depends on), "
            "put back a change that can't land on these terms, or stop the train for you, "
            "brought up to date as often as main moves while "
            "landing, up to 4 times (a move that touches only the register rebased as each "

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(path, reps):
        p = Path(path); s = p.read_text(encoding="utf-8")
        for o, n, count in reps:
            assert s.count(o) == count, (path, o[:70], s.count(o))
            s = s.replace(o, n)
        open(p, "w", encoding="utf-8", newline="\n").write(s)
    a_old = ('''raised what it builds (none for one that answers a red alone or changes no code); the train "''')
    a_new = ('''raised what it builds and, on a sensitive path, security (none for one that changes no "
        "code, or answers a red alone off a sensitive path); the train "''')
    b_old = '''        "reviewers that raised what it builds (none for one that answers a red alone or changes "
            "no code); the train'''
    b_new = '''        "reviewers that raised what it builds and, on a sensitive path, security (none for one "
            "that changes no code, or answers a red alone off a sensitive path); the train'''
    c_old = '''        "change, each reviewed by the reviewers that raised what it builds (none for one that "
            "changes no code); the train'''
    c_new = '''        "change, each reviewed by the reviewers that raised what it builds and, on a sensitive "
            "path, security (none for one that changes no code); the train'''
    fix("tests/test_land.py", [(a_old, a_new, 1), (b_old, b_new, 2), (c_old, c_new, 1)])
    fix("tests/test_train.py", [(b_old, b_new, 1)])
    EOF
    timeout 600 uv run --group dev pytest -q tests/test_land.py tests/test_train.py -k "question or asked or ONE or terms" -p no:randomly 2>&1 | grep -E "passed|failed|^FAILED" | head
Exit: 0
Stages: 1 0 0
Output:
                "base reusing its round gate where that passed on the tree that lands, running only "
                "base reusing its round gate where that passed on the tree that lands, running only "
    FAILED tests/test_land.py::test_the_landing_question_names_the_marshal_for_two_or_more
    FAILED tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds
    FAILED tests/test_train.py::test_the_question_says_the_batch_is_stacked_and_gated_once
    3 failed, 99 passed, 756 deselected in 138.17s (0:02:18)

### Call 19

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); s = p.read_text(encoding="utf-8")
    reps = [
    ('''    "gated and, beside its gate, reviewed by the reviewers that raised what it builds (none for "
        "one that answers a red alone or changes no code); the train stopping for you on a fourth "
        "round, a loop, or a patch that changes these terms"''',
    '''    "gated and, beside its gate, reviewed by the reviewers that raised what it builds and, on a "
        "sensitive path, security (none for one that changes no code, or answers a red alone off a "
        "sensitive path); the train stopping for you on a fourth round, a loop, or a patch that "
        "changes these terms"'''),
    ('''    "rounds a change, each reviewed by the reviewers that raised what it builds (none for one "
        "that changes no code); the train stopping for you on a fourth round, a loop, or a patch "
        "that changes these terms"''',
    '''    "rounds a change, each reviewed by the reviewers that raised what it builds and, on a "
        "sensitive path, security (none for one that changes no code); the train stopping for you "
        "on a fourth round, a loop, or a patch that changes these terms"'''),
    ]
    for o, n in reps:
        if s.count(o) != 1:
            print("MISS", o[:60]); continue
        s = s.replace(o, n)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    sed -n 1993,2008p plugins/factory/scripts/landing.py
Exit: 0
Output:
    # the short form's line.
    PATCHED_SAID = (
        "a red tip bisected and the change at fault patched in place by the builder; a change whose "
        "landing review keeps changes patched in place too; up to {n} patch rounds a change, each "
        "gated and, beside its gate, reviewed by the reviewers that raised what it builds and, on a "
        "sensitive path, security (none for one that changes no code, or answers a red alone off a "
        "sensitive path); the train stopping for you on a fourth round, a loop, or a patch that "
        "changes these terms"
    )
    PATCHED_KEPT_SAID = (
        "a change whose landing review keeps changes patched in place by the builder; up to {n} patch "
        "rounds a change, each reviewed by the reviewers that raised what it builds and, on a "
        "sensitive path, security (none for one that changes no code); the train stopping for you "
        "on a fourth round, a loop, or a patch that changes these terms"
    )
    PATCHED_SHORT = "A red or a kept change is patched in place, up to {n} rounds a change."

### Call 20

Command:
    timeout 600 uv run --group dev pytest -q tests/test_land.py tests/test_train.py -k "question or asked or ONE or terms" 2>&1 | grep -E "^E  |passed|failed|^FAILED" | cut -c1-250 | head
Exit: 0
Stages: 0 0 0 0
Output:
    102 passed, 756 deselected in 131.06s (0:02:11)

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md"); s = p.read_text(encoding="utf-8")
    reps = [
    ('''  the reviewers whose kept lines it builds (and the docs reviewer where it joins; none on a round
      that answers a red alone, or changes no code, 651) run together,''',
    '''  the reviewers whose kept lines it builds (and the docs reviewer where it joins, and security on a
      `[review] sensitive` path; none on a round that changes no code, or answers a red alone off a
      sensitive path, 651) run together,'''),
    ('''builds (each kept line's role, and the role whose line each answer answers), or the run's full
    panel when none did (your words alone, a carried fix, a builder's or an approver's question); a
    round that changes nothing outside the change folders is never reviewed (651).''',
    '''builds (each kept line's role, and the role whose line each answer answers), with the security
    reviewer added on a sensitive path while the run's panel holds it, or the run's full panel when
    none did (your words alone, a carried fix, a builder's or an approver's question); a round that
    changes nothing outside the change folders is never reviewed (651).'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:60]
        s = s.replace(o, n)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    git grep -n "raised what it builds\|kept lines it builds\|red gate and builds no kept" -- docs plugins/factory/README.md plugins/factory/skills plugins/factory/prompts plugins/factory/agents scripts | cut -c1-200
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1873:builder patches it, its gate and the reviewers whose kept lines it builds run together, and the done round
    plugins/factory/README.md:337:  the reviewers whose kept lines it builds (and the docs reviewer where it joins, and security on a
    plugins/factory/README.md:1079:| `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds (`agent --task patch-review`), started together, each r

### Call 22

Command:
    sed -n 1870,1876p docs/REFERENCE.md; sed -n 1079p plugins/factory/README.md; grep -n "RED_ONLY_WHY\|answers a red gate" plugins/factory/scripts/factory.py | head -3
Exit: 0
Stages: 0 0
Output:
    train patches in place: the landing's scripts never edit code, but under the person's yes, or an
    auto batch's, a change the gate found at fault, or whose landing review kept changes, keeps its
    place, and the train opens a patch round on it (`build/patch-<k>.ask.md`, `OPENED-BY: train`): its
    builder patches it, its gate and the reviewers whose kept lines it builds run together, and the done round
    is amended into its landing commit before the train moves on; the tip is gated again. Up to 3
    rounds a change; a fourth, a loop (the same failure again, a finding kept again, a round undoing
    another) or a round that changes the terms the landing showed stops the train for the person, an
    | `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds (`agent --task patch-review`), started together, each reply counted for the build its session read and only as `agent` wrote i
    4463:RED_ONLY_WHY = "it answers a red gate and builds no kept line, which the gate itself judges"

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def fix(path, o, n):
        p = Path(path); s = p.read_text(encoding="utf-8")
        assert s.count(o) == 1, o[:60]
        open(p, "w", encoding="utf-8", newline="\n").write(s.replace(o, n))
    fix("docs/REFERENCE.md",
    '''place, and the train opens a patch round on it (`build/patch-<k>.ask.md`, `OPENED-BY: train`): its
    builder patches it, its gate and the reviewers whose kept lines it builds run together, and the done round
    is amended into its landing commit before the train moves on; the tip is gated again.''',
    '''place, and the train opens a patch round on it (`build/patch-<k>.ask.md`, `OPENED-BY: train`): its
    builder patches it, its gate and the reviewers whose kept lines it builds (and security on a
    `[review] sensitive` path) run together, and the done round is amended into its landing commit
    before the train moves on; the tip is gated again.''')
    fix("plugins/factory/README.md",
    "each of its reviewers, the roles whose kept lines it builds (`agent --task patch-review`)",
    "each of its reviewers, the roles whose kept lines it builds and security on a sensitive path (`agent --task patch-review`)")
    EOF
    git diff -U0 docs/REFERENCE.md | head -30
Exit: 0
Stages: 0 0
Output:
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index c0a10062..ae150b98 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -1873,2 +1873,3 @@ place, and the train opens a patch round on it (`build/patch-<k>.ask.md`, `OPENE
    -builder patches it, its gate and its reviewers by what it changes run together, and the done round
    -is amended into its landing commit before the train moves on; the tip is gated again. Up to 3
    +builder patches it, its gate and the reviewers whose kept lines it builds (and security on a
    +`[review] sensitive` path) run together, and the done round is amended into its landing commit
    +before the train moves on; the tip is gated again. Up to 3

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/patch_round.py"); s = p.read_text(encoding="utf-8")
    reps = [
    ('''    (`raised_roles()`), or the run's full panel when none did (651 R5), and none on a round with no
        code to read (`no_review_why()`, R7); `done` once the report reads,''',
    '''    (`raised_roles()`), or the run's full panel when none did (651 R5), security added on a
        sensitive path (`with_security()`, D1), and none on a round with no code to read
        (`no_review_why()`, R7); `done` once the report reads,'''),
    ('''    builder's report reads: its reviewers (`train_round_reviewers()`), none on a round with no
        code to read or on a red alone (`no_review_why()`, 651 R7), each reply counted''',
    '''    builder's report reads: its reviewers (`train_round_reviewers()`), security added on a
        sensitive path (`with_security()`, 651 D1), security alone on a red alone there, none on a
        round with no code to read or on a red alone elsewhere (`no_review_why()`, R7), each reply
        counted'''),
    ('''    full panel because a review is due, nor a role for its paths or its red alone. Pure."""''',
    '''    full panel because a review is due, nor a role for its paths or its red alone, but for
        security on a sensitive path, which its caller adds (`with_security()`, D1). Pure."""'''),
    ]
    for o, n in reps:
        assert s.count(o) == 1, o[:60]
        s = s.replace(o, n)
    open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -2
Exit: 1
Stages: 1
Output:
    1630 |         "landing review keeps changes patched in place by the builder; up to 3 patch rounds a "
    1631 |         "change, each reviewed by the reviewers that raised what it builds and, on a sensitive "
    1632 |         "path, security (none for one that changes no code); the train stopping for you on a fourth round, "
         |                                                                                                     ^^^^^^^^
    1633 |         "a loop, or a patch that changes these terms), brought up to date "
    1634 |         "as often as main moves while landing, up to 3 times (a move that touches only the "
         |

    E501 Line too long (148 > 100)
       --> tests/test_train.py:975:101
        |
    973 | …d, beside its gate, reviewed by the "
    974 | …nsitive path, security (none for one "
    975 | …a sensitive path); the train stopping for you on a fourth round, a loop, or a patch that "
        |                                            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    976 | …anding agent and reviewed again), "
    977 | …hange kept after what it depends on), "
        |

    Found 4 errors.

### Call 25

Command:
    python3 - <<'EOF'
    import re
    from pathlib import Path
    for path in ("tests/test_land.py", "tests/test_train.py"):
        p = Path(path); s = p.read_text(encoding="utf-8")
        s, a = re.subn(r'^( +)"(that changes no code, or answers a red alone off a sensitive path\); )(the train stopping[^\n]*)$',
                       lambda m: f'{m[1]}"{m[2]}"\n{m[1]}"{m[3]}', s, flags=re.M)
        s, b = re.subn(r'^( +)"(path, security \(none for one that changes no code\); )(the train stopping[^\n]*)$',
                       lambda m: f'{m[1]}"{m[2]}"\n{m[1]}"{m[3]}', s, flags=re.M)
        print(path, a, b)
        open(p, "w", encoding="utf-8", newline="\n").write(s)
    EOF
    uv run --group dev ruff check . && uv run --group dev ruff format --check . | tail -2
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py 2 1
    tests/test_train.py 1 0
    All checks passed!
    573 files already formatted
    [This command modified 2 files you've previously read: tests/test_train.py, tests/test_land.py. Call Read before editing.]

### Call 26

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k "security_read or say_who_reviews" 2>&1 | grep -E "^E  |passed|failed|test_patch_round.py:[0-9]+:" | cut -c1-200 | head -8
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'review', 'why': None, ...}
    E       assert ('review', ['code']) == ('review', ['..., 'security'])
    E
    E         At index 1 diff: ['code'] != ['code', 'security']
    E         Use -v to get more diff
    tests/test_patch_round.py:1231: AssertionError
    E       AssertionError: {'change': '008-reopen-drafts', 'folder': '<tmp>/pytest-of-jafaeldo...test-3572/test_the_patch_question_and_pr0/sensitive/rep
    E       assert ('by code, which raised what it builds, and security on its sensitive path' in "Patch 008-reopen-drafts in patch round 1: the builder, resumed, builds the answers D1, the base branch's

### Call 27

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k "security_read" 2>&1 | grep -E "^E  |passed|failed|test_patch_round.py:[0-9]+:" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: security only while the panel holds it
    E       assert ['code', 'security'] == ['code']
    E
    E         Left contains one more item: 'security'

### Call 28

Command:
    timeout 600 uv run --group dev pytest -q tests/test_patch_round.py -k "security_read" 2>&1 | grep -E "^E  |passed|failed|test_patch_round.py:[0-9]+:" | cut -c1-200 | head -4
Exit: 0
Stages: 1 0 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'round': 1, 'next': 'done', 'why': None, ...}
    E       assert ('done', [], []) == ('check', ['s... ['security'])
    E
    E         At index 0 diff: 'done' != 'check'

### Call 29

Command:
    timeout 880 uv run --group dev pytest -q tests/test_patch_round.py tests/test_train_lifecycle.py tests/test_modules.py 2>&1 | grep -E "^E  |passed|failed|^FAILED" | cut -c1-200 | head -8; grep -ln "git_calls\|git-call\|calls_git" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    306 passed in 89.57s (0:01:29)
    tests/factory_helpers.py
    tests/in_process.py
    tests/test_git_harness.py
    tests/test_git_reads.py
    tests/test_land.py
    tests/test_train.py

### Call 30

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 651 > /tmp/651-check-p1.log 2>&1; echo "exit: $?" >> /tmp/651-check-p1.log
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b07dhicd3. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-651-reviews-run-where-they-catch/7a3da204-1c4a-4948-8d06-49e98999227e/tasks/b07d

### Call 31

Command:
    for i in $(seq 140); do grep -q "^exit:" /tmp/651-check-p1.log && break; sleep 6; done; grep -E "passed|failed|^FAILED|Validation|^exit:|couldn't run" /tmp/651-check-p1.log | tail -8
Exit: 0
Output:
    The remote gate couldn't run: the gate mirror's .github/workflows/gate.yml differs from this tree's: see docs/CONTRIBUTING.md, *The round gate off this machine*. The gate to run here: ./check.sh --round.
    651-reviews-run-where-they-catch: [commands] round_remote couldn't run (exit 75), so [commands] check runs here
    All checks passed!
    8 passed, 724 deselected in 1.44s
    11057 passed, 94 skipped in 641.97s (0:10:41)
    ✔ Validation passed
    ✔ Validation passed
    exit: 0

