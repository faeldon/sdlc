# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6a8b4442-c1a8-42cc-9735-587f38ee7496
Task: build

### Call 1

Command:
    ls .sdlc/work/628-tune-lists-every-risk-weight && cat .sdlc/work/628-tune-lists-every-risk-weight/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - The order is fixed and pinned by the test, so a report diff between two runs shows only what
      changed.
    - `RETIRED_RISK`'s keys stay unlisted, and their retirement warning stays `autopilot_config()`'s.

    ## Approach

    In `autopilot.py`, a function or constant gives the default risk weights as `autopilot_config()`
    builds them today: every `landing.SIGNAL_KINDS` kind at `run_records.RISK_OTHER`, `RISK_WEIGHTS`
    over them, then `RISK_FACTORS`, in that order. `autopilot_config()` uses it in place of its inline
    `base_risk` and `{**base_risk, **RISK_FACTORS}`, so the accepted kinds and the defaults are one
    dict. `tuning._keys()`'s autopilot branch lists `autopilot.risk_weights.<k>` over that dict, in its
    order, rather than over `RISK_WEIGHTS`. `test_tune_lists_every_key_once` builds its expected names
    from the same dict, and a new test fails if a `SIGNAL_KINDS` kind or a `RISK_FACTORS` factor is
    missing from `tune`'s keys, if any key's `default` differs from what `autopilot_config()` resolves
    for an empty table, or if a `RETIRED_RISK` key is listed. The README's line on
    `[autopilot.risk_weights]` says tune lists every kind it weighs.
    ?? .sdlc/work/628-tune-lists-every-risk-weight/
    213d9395 Close 616-factory-tunes-its-settings
    cd5a1037 The factory tunes its own settings from what its runs show
    1ea9d32d File 2026-12-27-14, 2026-12-27-15

### Call 2

Command:
    grep -n "risk\|RISK\|SIGNAL_KINDS" plugins/factory/scripts/tuning.py | head -50; grep -n "RISK_WEIGHTS\|RISK_FACTORS\|RETIRED_RISK\|base_risk\|SIGNAL_KINDS\|RISK_OTHER" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    5:`effort.<key>` for each effort key; and autopilot's keys with its debt and risk weights. Never a
    72:    "autopilot.debt", "autopilot.risk", "autopilot.debt_weights.*", "autopilot.risk_weights.*",
    150:                ("risk_weights", ap.RISK_WEIGHTS),
    73:RISK_WEIGHTS = {"sensitive": 3, "impact": 3, "escalated": 3, "resolved": 2, "unbuilt": 3,
    77:RETIRED_RISK = ("fixed", "kept")
    78:RISK_FACTORS = {"pushed": 2.0, "stacked": 1.5}
    181:    risk weights over `DEBT_WEIGHTS` and `RISK_WEIGHTS`, and what was wrong with it: a change in
    205:    kinds = {*factory.landing.SIGNAL_KINDS, *RISK_FACTORS}
    206:    base_risk = {
    207:        **{k: factory.run_records.RISK_OTHER for k in factory.landing.SIGNAL_KINDS},
    208:        **RISK_WEIGHTS,
    210:    retired = {k: v for k, v in risk.items() if k in RETIRED_RISK}
    216:    risk = {k: v for k, v in risk.items() if k not in RETIRED_RISK}
    217:    cfg["risk_weights"], more = _weights({**base_risk, **RISK_FACTORS}, risk, "risk_weights", kinds)

### Call 3

Command:
    sed -n 60,90p plugins/factory/scripts/autopilot.py; sed -n 175,260p plugins/factory/scripts/autopilot.py; sed -n 1,20p plugins/factory/scripts/tuning.py; sed -n 120,190p plugins/factory/scripts/tuning.py
Exit: 0
Output:
        """The facts `[light]`'s values don't show, by key, each only while it holds."""
        notes: dict[str, list[str]] = {}
        if not (factory._sensitive(main, base) if base else []):
            for key in ("light.reviewers", "light.rounds"):
                notes.setdefault(key, []).append(FULL_DEPTH_NOTE)
        if not cfg["light"].get("chosen"):
            notes.setdefault("light.reviewers", []).append(LIGHT_UNSET_NOTE)
        return {key: "; ".join(said) for key, said in notes.items()}


    def _read_change(main: Path, name: str, commit: str) -> dict:
        """A closed change's records at its own commit, by `run_records`' readers: `counts` None for
        one built by hand, and nothing else read."""
        folder = f"{factory.work_rel(main)}/{name}"

        def show(rel: str) -> str | None:
            return factory._git(main, "show", f"{commit}:{folder}/{rel}")

        def listing(rel: str) -> str:
            listed = factory._git(main, "ls-tree", "-r", "--name-only", commit, f"{folder}/{rel}")

### Call 4

Command:
    grep -n "SIGNAL_KINDS" -A8 plugins/factory/scripts/landing.py | head -30; grep -n "RISK_OTHER =" plugins/factory/scripts/../../../scripts/run_records.py; grep -n "def test_tune_lists_every_key_once" -A40 tests/test_factory_tune.py; grep -rn "risk_weights\|RISK_WEIGHTS" plugins/factory/README.md docs README.md | head
Exit: 0
Stages: 0 0
Output:
    158-    assert _key(out, "autopilot.debt_weights.spec")["value"] == 3
    159-    assert _key(out, "light.reviewers")["value"] == ["code"]
    160-    for entry in out["keys"]:
    161-        assert {"key", "value", "default", "set", "guards_review", "figures"} <= set(entry)
    162-
    163-
    164-# What R3 lists, by pattern: each key it matches can lighten a review.
    165-LIGHTENS = (
    166-    "reviewers", "rounds", "light.reviewers", "light.rounds", "models.*", "effort.*",
    167-    "patch.review_lines", "land.auto", "land.behind", "land.probe", "ui.serve", "ui.paths",
    168-    "ui.shoot", "ui.pages", "ui.widths", "autopilot.enabled", "autopilot.guards",
    169-    "autopilot.debt", "autopilot.risk", "autopilot.debt_weights.*", "autopilot.risk_weights.*",
    170-)  # fmt: skip
    171-
    172-
    173-def test_tune_marks_the_keys_that_can_lighten_a_review(tmp_path: Path, capsys) -> None:
    174-    """R3: `guards_review` is true for exactly R3's keys, and a bool for every key."""
    175-    out = _tune(_repo(tmp_path), capsys)
    plugins/factory/README.md:1669:[autopilot.risk_weights]                   # each landed change's signal kinds; any other is 1
    plugins/factory/README.md:1867:(`[autopilot.risk_weights]`, from `land-check`'s `signal_kinds`), times `pushed` and `stacked`.

### Call 5

Command:
    grep -n "def _expected_keys" -A30 tests/test_factory_tune.py; sed -n 1660,1680p plugins/factory/README.md; sed -n 1860,1870p plugins/factory/README.md; grep -n "tune" plugins/factory/README.md | head -30
Exit: 0
Stages: 0 0
Output:
    stacked = 1.5                              # times this when its train held more than one

    recommending `upgrade to Tier 2`. A change held once its decision is in, READY or ESCALATE,
    is still handed back at `stage: test`, as the supervisor's own run leaves one, so
    `/sdlc-factory:land` takes it for your landing, its hold a signal there, so the landing always asks;
    a move the hold couldn't make is retried as the run ends.

    **The budgets** are the script's, never a model's: review debt sums its calls' weights
    (`[autopilot.debt_weights]`), and change risk sums each landed change's signal kinds' weights
    (`[autopilot.risk_weights]`, from `land-check`'s `signal_kinds`), times `pushed` and `stacked`.
    Once either reaches its limit nothing new starts (no wave, no intent, no train) and what is in
    flight is taken on to `stage: test` and left there unlanded; once the dollar cap or the hours are
    spent, no agent session starts at all. `--begin` keeps a digest of every file of the code the
    426:A third, **`/sdlc-factory:tune`**, runs no agent: it puts each `.sdlc/factory.toml` setting beside
    1566:split by role and by model, so you can see where the spend goes before you ship and tune
    1731:`/sdlc-factory:tune`, from the main checkout, puts each of these settings beside what the factory's
    1732:own run records show, and proposes edits behind one question. `factory.py tune` prints the
    1740:in `LIGHTENS_REVIEW`, judged by its effect) starts `lightens review:`. After the yes, `tune
    1744:or `/sdlc:bug` line for you to type. `/sdlc:setup tune` tunes `.sdlc/config.toml` the same way.
    1998:The settings beside what the runs show (`tune`: the window, each key's figures, `few` and the keys

### Call 6

Command:
    sed -n 1728,1745p plugins/factory/README.md; grep -n "def _tune\b\|def _key\b\|def _repo\b\|^import\|^from\|^factory" tests/test_factory_tune.py | head
Exit: 0
Stages: 0 0
Output:
    and the skill proposes nothing from it. The keys with figures today are the panel and its rounds
    at each depth (each reviewer's lines the arbiter kept and dropped), each role's model and effort
    (its spend per change), `[machine] slots` (the waits and the cores used against the share),
    `[land] batch` and `moves`, and `[autopilot] debt`. A proposal that would lighten a review (a key
    in `LIGHTENS_REVIEW`, judged by its effect) starts `lightens review:`. After the yes, `tune
    --commit` commits `.sdlc/factory.toml` alone through `sdlc.py setup-commit`, under setup's
    subject, or through its pull request where `[git] land` is `"pr"`: the base branch's file is the
    one every run reads. A seed for code a setting needs, or a gap in the plugin, is a `/sdlc:idea`
    or `/sdlc:bug` line for you to type. `/sdlc:setup tune` tunes `.sdlc/config.toml` the same way.

    9:from __future__ import annotations
    11:import fnmatch
    12:import json
    13:import re
    14:from pathlib import Path
    16:import frontmatter
    17:import pytest
    18:from factory_helpers import ROOT, factory
    19:from test_retro import _close, _config, _factory, _git, _repo
    31:def _tune(root: Path, capsys) -> dict:

### Call 7

Command:
    sed -n 20,60p tests/test_factory_tune.py; sed -n 173,200p tests/test_factory_tune.py
Exit: 0
Output:
    # ---------------------------------------------------------------- the figures' shape (R4, R13)


    def test_a_figure_is_unmeasured_never_zero(tmp_path: Path, capsys) -> None:
        """R4: a window of changes built by hand has no figure: every row null with `n` 0 and why,
        never a 0."""
        root = _repo(tmp_path)
        _close(root, "001-keep-one-draft")
        _close(root, "002-draft-titles")
        out = _tune(root, capsys)
        assert (out["window"]["factory"], out["window"]["by_hand"]) == (0, 2)
        rows = _rows(out)
        assert rows
        for row in rows:
            assert row["value"] is None and row["n"] == 0 and row["unmeasured"], row
            assert "few" not in row, row


    def test_a_figure_over_too_few_changes_says_few(tmp_path: Path, capsys) -> None:

### Call 8

Command:
    python3 - <<'EOF'
    p="tests/test_factory_tune.py"
    s=open(p).read()
    s=s.replace('''            names += [f"autopilot.risk_weights.{k}" for k in factory.autopilot.RISK_WEIGHTS]''','''            names += [f"autopilot.risk_weights.{k}" for k in factory.autopilot.risk_defaults()]''')
    anchor='''# What R3 lists, by pattern'''
    new='''def test_tune_lists_every_risk_weight_autopilot_reads(tmp_path: Path, capsys) -> None:
        """628: every landing signal kind and risk factor once, each default what `autopilot_config()`
        resolves with no `[autopilot.risk_weights]` table, and never a retired kind."""
        root = _repo(tmp_path)
        _factory_toml(root, "[autopilot.risk_weights]\\ndeploy = 4\\nstacked = 2.5\\n")
        out = _tune(root, capsys)
        prefix = "autopilot.risk_weights."
        risk = [k for k in out["keys"] if k["key"].startswith(prefix)]
        names = [k["key"].removeprefix(prefix) for k in risk]
        assert len(set(names)) == len(names)
        assert set(names) == {*factory.landing.SIGNAL_KINDS, *factory.autopilot.RISK_FACTORS}
        assert not set(names) & set(factory.autopilot.RETIRED_RISK)
        empty, _ = factory.autopilot.autopilot_config(_repo(tmp_path / "empty"))
        assert {k: e["default"] for k, e in zip(names, risk, strict=True)} == empty["risk_weights"]
        assert (_key(out, f"{prefix}deploy")["value"], _key(out, f"{prefix}deploy")["set"]) == (4, True)
        assert _key(out, f"{prefix}deploy")["default"] == factory.run_records.RISK_OTHER
        assert _key(out, f"{prefix}stacked")["value"] == 2.5
        assert all(k["guards_review"] is True for k in risk)


    '''
    s=s.replace(anchor,new+anchor,1)
    open(p,"w",newline="\\n").write(s)
    EOF
    grep -n "^def _repo" -A12 tests/test_retro.py | head -20
Exit: 0
Stages: 0 0
Output:
    77:def _repo(tmp_path: Path) -> Path:
    78-    root = tmp_path / "repo"
    79-    root.mkdir()
    80-    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    81-    _git(root, "init", "-q", "-b", "main")
    82-    _git(root, "add", "-A")
    83-    _git(root, "commit", "-q", "-m", "init")
    84-    return root
    85-
    86-
    87-def _close(
    88-    root: Path,
    89-    name: str,
    --
    7104:def _report(root: Path) -> str:
    7105-    return sdlc.retro.retro_report(root, sdlc.load_config(root)[0], date(2026, 10, 24))
    7106-
    7107-
    7108-def test_the_report_s_sections_come_in_order(tmp_path: Path) -> None:
    7109-    """184 R1: the template's `##` sections, in order, each with its one placeholder, and none

### Call 9

Command:
    python3 - <<'EOF'
    p="tests/test_factory_tune.py"
    s=open(p).read()
    s=s.replace('''            names += [f"autopilot.risk_weights.{k}" for k in factory.autopilot.RISK_WEIGHTS]''','''            names += [f"autopilot.risk_weights.{k}" for k in factory.autopilot.risk_defaults()]''')
    anchor='''# What R3 lists, by pattern'''
    new='''def test_tune_lists_every_risk_weight_autopilot_reads(tmp_path: Path, capsys) -> None:
        """628: every landing signal kind and risk factor once, each default what `autopilot_config()`
        resolves with no `[autopilot.risk_weights]` table, and never a retired kind."""
        root = _repo(tmp_path)
        empty, _ = factory.autopilot.autopilot_config(root)
        _factory_toml(root, "[autopilot.risk_weights]\\ndeploy = 4\\nstacked = 2.5\\n")
        out = _tune(root, capsys)
        prefix = "autopilot.risk_weights."
        risk = [k for k in out["keys"] if k["key"].startswith(prefix)]
        names = [k["key"].removeprefix(prefix) for k in risk]
        assert len(set(names)) == len(names)
        assert set(names) == {*factory.landing.SIGNAL_KINDS, *factory.autopilot.RISK_FACTORS}
        assert not set(names) & set(factory.autopilot.RETIRED_RISK)
        assert {k: e["default"] for k, e in zip(names, risk, strict=True)} == empty["risk_weights"]
        deploy = _key(out, f"{prefix}deploy")
        assert (deploy["value"], deploy["default"], deploy["set"]) == (
            4, factory.run_records.RISK_OTHER, True,
        )  # fmt: skip
        assert _key(out, f"{prefix}stacked")["value"] == 2.5
        assert all(k["guards_review"] is True for k in risk)


    '''
    s=s.replace(anchor,new+anchor,1)
    open(p,"w",newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_tune.py -k "every_key_once or every_risk_weight or lighten" 2>&1 | tail -15
Exit: 0
Stages: 5 0
Output:
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 18ms

    no tests ran in 0.01s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py -k "every_key_once or every_risk_weight or lighten" 2>&1 | tail -30
Exit: 0
Stages: 5 0
Output:
    no tests ran in 0.01s

### Call 11

Command:
    uv run --group dev pytest tests/test_factory_tune.py -k "every_key_once or every_risk_weight or lighten" 2>&1 | head -40; cat pyproject.toml | grep -n addopts -A3
Exit: 0
Output:
    ============================= test session starts ==============================
    platform darwin -- Python 3.12.12, pytest-9.1.1, pluggy-1.7.0
    rootdir: <path-to-clone>/.claude/worktrees/628-tune-lists-every-risk-weight
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    collected 0 items

    ============================ no tests ran in 0.01s =============================

### Call 12

Command:
    grep -n "pytest" -A10 pyproject.toml | head -30; ls tests/conftest.py && grep -n "ignore\|collect" tests/conftest.py | head
Exit: 0
Stages: 0 0
Output:
    18-  "playwright>=1.49",
    19-  "ruff>=0.6",
    20-  "python-frontmatter>=1.1",
    21-  "PyYAML>=6.0",
    22-]
    23-
    24-[tool.uv]
    25-package = false
    26-
    27-[tool.ruff]
    --
    34:[tool.pytest.ini_options]
    35-testpaths = ["tests"]
    36-# The Windows CI job runs only these: a test that must pass there too is marked, so the job's
    37-# reach is written down rather than implied.
    tests/conftest.py
    126:def pytest_collection_modifyitems(config, items) -> None:
    180:    Nor does git's default global ignore or attributes file, which it reads whatever config it
    185:    for name in ("ignore", "attributes"):
    189:        f"[core]\n\texcludesFile = {(folder / 'ignore').as_posix()}\n"

### Call 13

Command:
    sed -n 100,160p tests/conftest.py
Exit: 0
Output:
                    items[:] = [i for i in items if i.nodeid in named]
            return
        if not config.getoption("round") and not rest:
            return
        if rest and config.getoption("round"):
            raise pytest.UsageError("--round and --rest split the suite: give one")
        import round_gate

        kept, dropped = round_gate.deselect(items, os.environ.get("SDLC_CHANGED"), config.rootpath)
        if rest:
            kept, dropped = dropped, kept
        if dropped:
            config.hook.pytest_deselected(items=dropped)
            items[:] = kept


    def pytest_sessionfinish(session, exitstatus) -> None:
        """Under `--rest`, a round that left nothing out leaves nothing to run: pytest's exit 5 (no
        tests) is then a pass, and only then (484 R8). Under `--failed`, exit 5 is a pass when the red
        record named ids, none of which exists here: the tests that failed at the tip aren't in this

### Call 14

Command:
    ls -la tests/test_factory_tune.py; uv run --group dev pytest --collect-only -q tests/test_factory_tune.py 2>&1 | tail -5; uv run --group dev pytest --collect-only -q tests/test_sdlc.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    -rw-r--r--@ 1 <term>  staff  0 27 Dec 13:47 tests/test_factory_tune.py

    no tests collected in 0.01s

    356 tests collected in 0.64s

### Call 15

Command:
    git show HEAD:tests/test_factory_tune.py > tests/test_factory_tune.py && python3 - <<'EOF'
    p="tests/test_factory_tune.py"
    s=open(p).read()
    old='''            names += [f"autopilot.risk_weights.{k}" for k in factory.autopilot.RISK_WEIGHTS]'''
    assert old in s
    s=s.replace(old,'''            names += [f"autopilot.risk_weights.{k}" for k in factory.autopilot.risk_defaults()]''')
    anchor='''# What R3 lists, by pattern'''
    assert anchor in s
    new='''def test_tune_lists_every_risk_weight_autopilot_reads(tmp_path: Path, capsys) -> None:
        """628: every landing signal kind and risk factor once, each default what `autopilot_config()`
        resolves with no `[autopilot.risk_weights]` table, and never a retired kind."""
        root = _repo(tmp_path)
        empty, _ = factory.autopilot.autopilot_config(root)
        _factory_toml(root, "[autopilot.risk_weights]\\ndeploy = 4\\nstacked = 2.5\\n")
        out = _tune(root, capsys)
        prefix = "autopilot.risk_weights."
        risk = [k for k in out["keys"] if k["key"].startswith(prefix)]
        names = [k["key"].removeprefix(prefix) for k in risk]
        assert len(set(names)) == len(names)
        assert set(names) == {*factory.landing.SIGNAL_KINDS, *factory.autopilot.RISK_FACTORS}
        assert not set(names) & set(factory.autopilot.RETIRED_RISK)
        assert {k: e["default"] for k, e in zip(names, risk, strict=True)} == empty["risk_weights"]
        deploy = _key(out, f"{prefix}deploy")
        assert (deploy["value"], deploy["default"], deploy["set"]) == (
            4, factory.run_records.RISK_OTHER, True,
        )  # fmt: skip
        assert _key(out, f"{prefix}stacked")["value"] == 2.5
        assert all(k["guards_review"] is True for k in risk)


    '''
    s=s.replace(anchor,new+anchor,1)
    with open(p,"w",newline="\n") as f: f.write(s)
    EOF
    git diff --stat; uv run --group dev pytest -q tests/test_factory_tune.py -k "every_key_once or every_risk_weight or lighten" 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
     tests/test_factory_tune.py | 24 +++++++++++++++++++++++-
     1 file changed, 23 insertions(+), 1 deletion(-)
    E               AttributeError: module 'factory_autopilot' has no attribute 'risk_defaults'

    tests/test_factory_tune.py:127: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_tune.py::test_tune_lists_every_key_once - Attribute...
    FAILED tests/test_factory_tune.py::test_tune_lists_every_risk_weight_autopilot_reads
    FAILED tests/test_factory_tune.py::test_tune_marks_the_keys_that_can_lighten_a_review
    3 failed, 16 deselected in 1.99s

### Call 16

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py -k "every_risk_weight" 2>&1 | grep -E "^E" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'escalated',...unbuilt', ...} == {'assumed', '...s', 'ci', ...}
    E
    E         Extra items in the right set:
    E         'stacked'
    E         'auto_off'

### Call 17

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py 2>&1 | tail -3; grep -ln "autopilot_config\|risk_weights" tests/*.py
Exit: 0
Output:
    ...................                                                      [100%]
    19 passed in 10.11s
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_factory_tune.py
    tests/test_land_pr.py
    tests/test_modules.py

### Call 18

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-4}" tests/test_autopilot.py -k "risk or config or weight" 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed in 0.67s

### Call 19

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py -k "every_key_once or every_risk_weight" 2>&1 | grep -E "^E |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['reviewers',...builder', ...] == ['reviewers',...builder', ...]
    E
    E         At index 60 diff: 'autopilot.risk_weights.impact' != 'autopilot.risk_weights.irreversible'
    E         Right contains 21 more items, first extra item: 'autopilot.risk_weights.unreviewed'
    E         Use -v to get more diff
    E       AssertionError: assert {'escalated',...unbuilt', ...} == {'assumed', '...s', 'ci', ...}

### Call 20

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py tests/test_autopilot.py -n 4 2>&1 | grep -E "^FAILED|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_autopilot.py::test_a_retired_risk_weight_is_a_warning - ass...
    1 failed, 208 passed in 25.78s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py -k "every_risk_weight" 2>&1 | grep -E "^E |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {'sensitive':... 'ci': 1, ...} == {'sensitive':... 'ci': 1, ...}
    E
    E         Omitting 21 identical items, use -vv to show
    E         Differing items:

### Call 22

Command:
    git grep -n "RISK_WEIGHTS\|risk_weights\|risk weight" -- README.md docs plugins/factory/README.md plugins/factory/skills | grep -v "^plugins/factory/scripts"
Exit: 0
Stages: 0 0
Output:
    plugins/factory/README.md:1669:[autopilot.risk_weights]                   # each landed change's signal kinds; any other is 1
    plugins/factory/README.md:1867:(`[autopilot.risk_weights]`, from `land-check`'s `signal_kinds`), times `pushed` and `stacked`.

### Call 23

Command:
    python3 - <<'EOF'
    p="plugins/factory/README.md"
    s=open(p).read()
    old="""the newest `TUNE_WINDOW` (30) closed changes."""
    assert s.count(old)==1
    s=s.replace(old, old+""" Its keys include every `[autopilot.risk_weights]` kind autopilot
    weighs, each landing signal kind and `pushed` and `stacked`, not only the ones the example below
    sets.""")
    with open(p,"w",newline="\n") as f: f.write(s)
    p="plugins/factory/scripts/tuning.py"
    s=open(p).read()
    old="""`effort.<key>` for each effort key; and autopilot's keys with its debt and risk weights. Never a
    removed key."""
    assert old in s
    s=s.replace(old,"""`effort.<key>` for each effort key; and autopilot's keys with its debt weights and every risk
    weight `autopilot.risk_defaults()` gives, each landing signal kind and factor (628). Never a
    removed key.""")
    with open(p,"w",newline="\n") as f: f.write(s)
    EOF
    sed -n 1,10p plugins/factory/scripts/tuning.py; sed -n 1731,1740p plugins/factory/README.md
Exit: 0
Output:
    """tuning — the factory's settings beside what its runs show, apart from `factory.py` (616).

    `factory.py tune` prints every key `.sdlc/factory.toml` takes, once, in a fixed order: the
    top-level keys of `DEFAULTS` and its tables' keys, dotted; `models.<role>` for each role and
    `effort.<key>` for each effort key; and autopilot's keys with its debt weights and every risk
    weight `autopilot.risk_defaults()` gives, each landing signal kind and factor (628). Never a
    removed key. Each has its `value` as the factory resolves it now, its `default`, `set` (whether the
    main checkout's file sets it, the file `/sdlc-factory:tune` edits), `guards_review` (whether a
    change to it can lighten a review or a landing check: the keys `LIGHTENS_REVIEW` matches, never a
    claim that a given edit does) and its `figures`, with a `note` while a fact its value doesn't show
    `/sdlc-factory:tune`, from the main checkout, puts each of these settings beside what the factory's
    own run records show, and proposes edits behind one question. `factory.py tune` prints the
    figures, read-only: every key once, its value, its default, whether your file sets it, whether
    changing it could lighten a review, and each figure with the `n` changes it was taken over, over
    the newest `TUNE_WINDOW` (30) closed changes. Its keys include every `[autopilot.risk_weights]` kind autopilot
    weighs, each landing signal kind and `pushed` and `stacked`, not only the ones the example below
    sets. A figure over fewer than `TUNE_FEW` (5) is `few`,
    and the skill proposes nothing from it. The keys with figures today are the panel and its rounds
    at each depth (each reviewer's lines the arbiter kept and dropped), each role's model and effort
    (its spend per change), `[machine] slots` (the waits and the cores used against the share),

### Call 24

Command:
    git diff plugins/factory/README.md plugins/factory/scripts/tuning.py; git status --short
Exit: 0
Output:
    -`effort.<key>` for each effort key; and autopilot's keys with its debt and risk weights. Never a
    +`effort.<key>` for each effort key; and autopilot's keys with its debt weights and every risk
    +weight `autopilot.risk_defaults()` gives, each landing signal kind and factor (628). Never a
     removed key. Each has its `value` as the factory resolves it now, its `default`, `set` (whether the
     main checkout's file sets it, the file `/sdlc-factory:tune` edits), `guards_review` (whether a
     change to it can lighten a review or a landing check: the keys `LIGHTENS_REVIEW` matches, never a
    @@ -147,7 +148,7 @@ def _settings(cfg: dict, auto: dict) -> list[tuple[str, object, object]]:
                 out += [(f"autopilot.{k}", auto[k], v) for k, v in ap.CONFIG.items()]
                 for table, weights in (
                     ("debt_weights", ap.DEBT_WEIGHTS),
    -                ("risk_weights", ap.RISK_WEIGHTS),
    +                ("risk_weights", ap.risk_defaults()),
                 ):
                     out += [(f"autopilot.{table}.{k}", auto[table][k], v) for k, v in weights.items()]
             elif isinstance(default, dict):
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/tuning.py
     M tests/test_factory_tune.py
    ?? .sdlc/work/628-tune-lists-every-risk-weight/

### Call 25

Command:
    uv run --group dev ruff check plugins/factory/scripts/autopilot.py plugins/factory/scripts/tuning.py tests/test_factory_tune.py && uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py plugins/factory/scripts/tuning.py tests/test_factory_tune.py
Exit: 0
Output:
    All checks passed!
    3 files already formatted

### Call 26

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 628 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/628-tune-lists-every-risk-weight/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    628-tune-lists-every-risk-weight: the remote gate warns: the gate mirror's Actions budget runs out in about 0.5 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

### Call 27

Command:
    ls .sdlc/work/628-tune-lists-every-risk-weight/build 2>/dev/null; git status --short
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/tuning.py
     M tests/test_factory_tune.py
    ?? .sdlc/work/628-tune-lists-every-risk-weight/

## Run 2

Session: 6a8b4442-c1a8-42cc-9735-587f38ee7496
Task: mend
Replaced: 2cce4c6d2370a4fe

### Call 1

Command:
    uv run --group dev pytest -q tests/test_factory_tune.py
Exit: 0
Output:
    ...................                                                      [100%]
    19 passed in 9.18s

### Call 2

Command:
    uv run --group dev pytest -q -n 4 tests/test_autopilot.py -k "risk or config or weight"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 0.36s

### Call 3

Command:
    uv run --group dev ruff check plugins/factory/scripts/autopilot.py plugins/factory/scripts/tuning.py tests/test_factory_tune.py
Exit: 0
Output:
    All checks passed!

### Call 4

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/autopilot.py plugins/factory/scripts/tuning.py tests/test_factory_tune.py
Exit: 0
Output:
    3 files already formatted

### Call 5

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 628
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/628-tune-lists-every-risk-weight/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    628-tune-lists-every-risk-weight: the remote gate warns: the gate mirror's Actions budget runs out in about 0.5 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $162 would carry it there

