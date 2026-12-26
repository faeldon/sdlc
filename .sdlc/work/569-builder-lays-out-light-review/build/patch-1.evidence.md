# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: da84fdd8-cd7e-4bef-aef0-e655305c5474
Task: patch

### Call 1

Command:
    sed -n 1040,1110p plugins/factory/scripts/factory.py; grep -n "models.*base\|base.*models\|def _run_fields\|def load_config\|differ\|warn" plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    1103:        warnings.append(
    1108:        warnings.append(
    1112:    return cfg, warnings
    1144:    """`[models]`, the base branch's (`load_config()`): a change can't pick its own agents'
    1145:    models, and a setting committed on the base branch reaches a change whose worktree predates
    1146:    it. Each bad entry is a warning that leaves the role's rule (`model_for()`)."""
    1149:    out, warnings = {}, []
    1152:            warnings.append(f"unknown role {role!r} in models: one of {', '.join(ROLES)}")
    1154:            warnings.append(f"models.{role} must be a model name")
    1157:    return out, warnings
    1163:    warning that leaves the default."""
    1167:    warnings = []
    1170:            warnings.append(f"unknown key {key!r} in effort: one of {', '.join(EFFORT_KEYS)}")
    1172:            warnings.append(
    1178:    return out, warnings
    1200:    out, warnings = dict(DEFAULTS["land"]), []
    1216:            warnings.append(
    1220:    return out, warnings
    1238:def _removed_warnings(root: Path, data: dict | None, text: str) -> list[str]:
    1239:    """One warning for each of `REMOVED_KEYS` a `factory.toml` still sets (475 R3), naming the

### Call 2

Command:
    grep -n "def _base_factory\|def _depth_keys" plugins/factory/scripts/factory.py; sed -n "$(grep -n 'def _base_factory' plugins/factory/scripts/factory.py | cut -d: -f1),+25p" plugins/factory/scripts/factory.py; sed -n "$(grep -n 'def _depth_keys' plugins/factory/scripts/factory.py | cut -d: -f1),+40p" plugins/factory/scripts/factory.py; sed -n 1007,1030p plugins/factory/scripts/factory.py
Exit: 0
Output:
        branch's file is read once a call, each table's reader asking the same (`git_memo()`, 310)."""
        with git_memo():
            return _load_config(root, text)


    def _load_config(root: Path, text: str | None) -> tuple[dict, list[str]]:
        light = DEFAULTS["light"]
        cfg = {
            "reviewers": list(DEFAULTS["reviewers"]),
            "rounds": DEFAULTS["rounds"],
            # `chosen`: whether `[light] reviewers` was set, so a Tier 2's default isn't applied over
            # a host's own list (`light_reviewers()`).
            "light": {
                "reviewers": list(light["reviewers"]),
                "rounds": light["rounds"],
                "chosen": False,
            },
            "models": {},
        }
        cfg["mode"], warnings = _mode(root)

### Call 3

Command:
    grep -rn "load_config(.*text" plugins/factory/scripts/ tests/ | head -20; grep -n "factory.load_config\|load_config(" tests/*.py | wc -l
Exit: 0
Output:
    plugins/factory/scripts/factory.py:1007:def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
    plugins/factory/scripts/factory.py:1013:        return _load_config(root, text)
    plugins/factory/scripts/factory.py:1016:def _load_config(root: Path, text: str | None) -> tuple[dict, list[str]]:
    plugins/factory/scripts/factory.py:1491:    return load_config(root, text=text)[0]
    tests/test_hand_gate.py:837:        assert ours == factory.load_config(repo)[0]["machine"], text
         264

### Call 4

Command:
    grep -n "src/secret" tests/test_factory_depth.py | head -5; grep -n "^def _verdicts\|^def _touch\|^def _light_round" -A8 tests/test_factory_depth.py tests/factory_helpers.py | head -40; grep -n "read from the base branch" plugins/factory/README.md docs/REFERENCE.md | head
Exit: 0
Output:
    --
    tests/factory_helpers.py:253:def _touch(root: Path, path: str) -> None:
    tests/factory_helpers.py-254-    (root / path).parent.mkdir(parents=True, exist_ok=True)
    tests/factory_helpers.py-255-    (root / path).write_text("x\n")
    tests/factory_helpers.py-256-
    tests/factory_helpers.py-257-
    tests/factory_helpers.py-258-def _report(root: Path, n: int, text: str) -> None:
    tests/factory_helpers.py-259-    """A builder report written as-is, evidence or not."""
    tests/factory_helpers.py-260-    folder = root / ".sdlc" / "work" / NAME / "build"
    tests/factory_helpers.py-261-    folder.mkdir(parents=True, exist_ok=True)
    plugins/factory/README.md:1410:[machine]                                  # the machine's budget, read from the base branch
    plugins/factory/README.md:1425:[patch]                                    # a patch round's review, read from the base branch
    plugins/factory/README.md:1430:                                           # credential, read from the base branch
    plugins/factory/README.md:1437:                                           # read from the base branch
    plugins/factory/README.md:1441:                                           # max or default (no flag), read from the base branch
    plugins/factory/README.md:1446:[land]                                     # /sdlc-factory:land, read from the base branch
    plugins/factory/README.md:1456:[autopilot]                                # /sdlc-factory:autopilot, read from the base branch
    plugins/factory/README.md:1486:[ui]                                       # a front end, read from the base branch; unset, no
    plugins/factory/README.md:1499:`[autopilot]` and `[ui]` are read from the base branch's copy of the file, never a change's own, so
    docs/REFERENCE.md:106:timeout = 300                               # the default: seconds one acceptance check may run, 1 to 1800; read from the base branch

### Call 5

Command:
    sed -n 1390,1408p plugins/factory/README.md; sed -n 1495,1506p plugins/factory/README.md; grep -rln "factory.toml" tests/ | head -40
Exit: 0
Output:
    tests/test_train.py
    tests/test_factory_agent.py
    tests/test_patch_round.py
    tests/test_factory_depth.py
    tests/test_preflight.py
    tests/test_factory_park.py
    tests/test_factory_ui.py
    tests/test_holding.py
    tests/test_setup_lifecycle.py
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_machine.py
    tests/test_hand_gate.py
    tests/test_factory_loop.py
    tests/test_land.py
    tests/test_skills.py
    tests/test_factory_seed.py
    tests/fixtures/evidence-561-behaviour.evidence.md
    tests/fixtures/board/build.sh
    tests/fixtures/board/serve.sh

### Call 6

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_change_s_own_factory_toml_never_narrows_its_review_panel 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: ['code', 'docs']
    E       assert ('light' == 'light'
    E
    E           light and 'behaviour' in ['code', 'docs'])
    1 failed in 1.17s

### Call 7

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_change_s_own_factory_toml_never_narrows_its_review_panel 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    1 passed in 0.35s

### Call 8

Command:
    sed -n 1050,1062p plugins/factory/scripts/factory.py
Exit: 0
Output:
        warnings += removed
        path = root / CONFIG_FILE
        if text is None:
            if not path.is_file():
                return cfg, warnings
            text = path.read_text(encoding="utf-8")
        try:
            data = tomllib.loads(text)
        except tomllib.TOMLDecodeError as e:
            return cfg, [*warnings, f"{CONFIG_FILE} won't parse: {e}"]
        if not removed:
            warnings += _removed_warnings(root, data, text)
        warnings += [

### Call 9

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_change_s_own_factory_toml_never_narrows_its_review_panel 2>&1 | grep -E "^E |passed|failed" | head
Exit: 0
Output:
    1 passed in 0.43s

### Call 10

Command:
    grep -ln "reviewers = \|\[light\]" tests/*.py
Exit: 0
Output:
    tests/test_factory_depth.py
    tests/test_factory_docs.py
    tests/test_factory_loop.py
    tests/test_factory_seed.py
    tests/test_factory_ui.py
    tests/test_holding.py

### Call 11

Command:
    echo "SDLC_CPUS=${SDLC_CPUS}"; uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_factory_depth.py tests/test_factory_docs.py tests/test_factory_loop.py tests/test_factory_seed.py tests/test_factory_ui.py tests/test_holding.py tests/test_factory_agent.py tests/test_land.py tests/test_board.py tests/test_train.py tests/test_patch_round.py 2>&1 | grep -E "^FAILED|passed|failed"
Exit: 0
Output:
    SDLC_CPUS=1
    Command did not complete within its 900s timeout and was moved to the background (ID: bzs97g5y3). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-569-builder-lays-out-light-revie

### Call 12

Command:
    grep -n "needs_node\|def _render\|def _page\|node_render\|builder skipped" tests/test_board.py | head -40; grep -n "builder skipped" scripts/board.html scripts/board.py
Exit: 0
Output:
    3153:@needs_node
    3354:@needs_node
    3551:@needs_node
    3653:@needs_node
    3730:@needs_node
    3742:@needs_node
    4429:@needs_node
    4480:@needs_node
    4776:@needs_node
    5032:@needs_node
    5062:@needs_node
    5362:@needs_node
    5397:@needs_node
    5652:@needs_node
    5679:@needs_node
    6057:@needs_node
    6077:@needs_node
    6159:@needs_node
    scripts/board.html:923:        s.name === "review" ? [s.title ? `builder skipped ${s.title}` : null, reviewsSaid(r)].filter(Boolean).join(" · ")
    scripts/board.py:1032:                label += f", builder skipped {', '.join(s['role'] for s in skipped)}"

### Call 13

Command:
    sed -n 950,1040p tests/test_board.py; sed -n 900,935p scripts/board.html
Exit: 0
Output:
        pastRow(r, `B${r.round}`, i + 1 < all.length || now !== null));
      if (build && now !== null) {
        // The round under way: the track's own five steps, its live one marked, the approve step said
        // on the `→ now:` line; the review step's title leads with the builder's skips (569 R11).
        const r = (c.rounds || []).find((x) => x.round === now);
        rows.push(h("div", { class: "round-row" }, h("span", { class: "r", title: build.limit ? `of ${build.limit}` : null }, `B${now}`),
          build.steps.filter((s) => s.name !== "approve").map((s) => stepCell(s.state, s.label,
            s.name === "review" ? [s.title ? `builder skipped ${s.title}` : null, reviewsSaid(r)].filter(Boolean).join(" · ")
              : s.name === "gate" && r ? `gate: ${r.gate || "no vouched record"}` : null))));
      }
      // A patch round's rows (516 R13) between the build's and the landing's, the one under way marked.
      for (const r of c.patch_rounds || []) rows.push(patchRow(r, `P${r.round}`, c.patching));
      const land = p && p.kind === "land" ? p : null;
      const live = p ? p.steps.find((s) => s.state !== "done" && s.state !== "todo") : null;
      for (const r of c.land_rounds || []) {
        rows.push(pastRow(r, `L${r.round}`, false, land && land.round === r.round ? live : null));
      }
      const parts = rows.length ? [h("div", { class: "round-rows" }, rows)] : [];
      const builds = patchBuilds(c);
      if (builds) parts.push(builds);

### Call 14

Command:
    cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-569-builder-lays-out-light-review/da84fdd8-cd7e-4bef-aef0-e655305c5474/tasks/bzs97g5y3.output
Exit: 0
Output:
    SDLC_CPUS=1
    FAILED tests/test_factory_depth.py::test_a_set_light_list_is_kept_at_either_tier
    FAILED tests/test_factory_depth.py::test_a_host_s_own_reviewers_are_kept_and_behaviour_is_one_it_can_name
    FAILED tests/test_factory_depth.py::test_a_change_that_drops_the_base_floor_can_skip_no_reviewer
    FAILED tests/test_factory_docs.py::test_docs_is_never_chosen_in_a_reviewers_list
    FAILED tests/test_factory_docs.py::test_the_round_expects_docs_whatever_the_lists_say
    FAILED tests/test_factory_loop.py::test_config_defaults_and_its_warnings - As...
    FAILED tests/test_factory_loop.py::test_light_is_a_table_checked_like_the_top_level
    FAILED tests/test_factory_loop.py::test_an_answer_no_reviewer_is_called_for_reviews_in_full
    FAILED tests/test_factory_ui.py::test_ui_reviewers_are_never_chosen_and_the_table_is_the_base_branch_s
    9 failed, 2128 passed, 88 skipped in 910.39s (0:15:10)

    [exited with code 0]

### Call 15

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_set_light_list_is_kept_at_either_tier tests/test_factory_depth.py::test_a_host_s_own_reviewers_are_kept_and_behaviour_is_one_it_can_name tests/test_factory_docs.py::test_docs_is_never_chosen_in_a_reviewers_list tests/test_factory_docs.py::test_the_round_expects_docs_whatever_the_lists_say tests/test_factory_loop.py::test_config_defaults_and_its_warnings tests/test_factory_loop.py::test_light_is_a_table_checked_like_the_top_level tests/test_factory_loop.py::test_an_answer_no_reviewer_is_called_for_reviews_in_full tests/test_factory_ui.py::test_ui_reviewers_are_never_chosen_and_the_table_is_the_base_branch_s 2>&1 | grep -E "^E  |^tests/.*Error|^____" | head -60
Exit: 0
Output:
    E
    E         Differing items:
    E         {'chosen': False} != {'chosen': True}
    E         {'reviewers': ['code']} != {'reviewers': ['test']}
    E         {'rounds': 2} != {'rounds': 1}
    E         Use -v to get more diff)
    tests/test_factory_loop.py:121: AssertionError
    ___________ test_an_answer_no_reviewer_is_called_for_reviews_in_full ___________
    E       AssertionError: assert ['code', 'sec...iour', 'docs'] == ['security', 'docs']
    E
    E         At index 0 diff: 'code' != 'security'
    E         Left contains 3 more items, first extra item: 'test'
    E         Use -v to get more diff
    tests/test_factory_loop.py:2239: AssertionError
    ____ test_ui_reviewers_are_never_chosen_and_the_table_is_the_base_branch_s _____
    E       AssertionError: assert ['code', 'sec..., 'behaviour'] == ['code']
    E
    E         Left contains 3 more items, first extra item: 'security'
    E         Use -v to get more diff
    tests/test_factory_ui.py:82: AssertionError

### Call 16

Command:
    sed -n 176,192p tests/test_factory_depth.py; echo ----; sed -n 355,375p tests/test_factory_depth.py
Exit: 0
Output:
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
        (tmp_path / ".sdlc").mkdir()
        config = tmp_path / ".sdlc" / "factory.toml"
        config.write_text('reviewers = ["code", "test"]\n', encoding="utf-8")
        assert factory.load_config(tmp_path)[0]["reviewers"] == ["code", "test"]
        config.write_text('reviewers = ["behaviour"]\n', encoding="utf-8")
        cfg, warnings = factory.load_config(tmp_path)
        assert cfg["reviewers"] == ["behaviour"] and warnings == []

### Call 17

Command:
    sed -n 60,125p tests/test_factory_loop.py
Exit: 0
Output:
        _git(root, "add", ".sdlc/factory.toml")
        _git(root, "commit", "-q", "-m", "a change turns its own redaction off")
        cfg, warnings = factory.load_config(root)
        assert cfg["evidence"] == {"redact": [HOST_PATTERN]}, "never the change's own"
        assert any(w.startswith("evidence is read from the base branch") for w in warnings), warnings
        for table in ("redact = 'x'", "redact = [1]", "[evidence.redact]"):
            _, found = factory._evidence_table(tomllib.loads(f"[evidence]\n{table}\n")["evidence"])
            assert found and found[0].startswith("evidence"), (table, found)


    def test_light_is_a_table_checked_like_the_top_level(tmp_path: Path) -> None:
        (tmp_path / ".sdlc").mkdir(exist_ok=True)
        config = tmp_path / ".sdlc" / "factory.toml"
        config.write_text('[light]\nreviewers = ["test"]\nrounds = 1\n', encoding="utf-8")
        cfg, warnings = factory.load_config(tmp_path)
        assert cfg["light"] == {"reviewers": ["test"], "rounds": 1, "chosen": True} and warnings == []
        config.write_text('[light]\nreviewers = ["nobody"]\nrounds = 0\nloops = 2\n', encoding="utf-8")
        cfg, warnings = factory.load_config(tmp_path)
        assert cfg["light"] == {"reviewers": ["code"], "rounds": 2, "chosen": False}, (
            "a bad value keeps the default"

### Call 18

Command:
    sed -n 125,140p tests/test_factory_loop.py; echo ----; sed -n 2215,2245p tests/test_factory_loop.py; echo ----; sed -n 70,95p tests/test_factory_docs.py; echo ----; sed -n 230,250p tests/test_factory_docs.py; echo -----; sed -n 70,100p tests/test_factory_ui.py; sed -n 375,385p tests/test_factory_depth.py
Exit: 0
Output:
        """R9: `fixture` is a path inside the checkout, unset by default; anything else is a warning
        that leaves it unset."""
        assert factory.DEFAULTS["ui"]["fixture"] is None
        table, wrong = factory._ui_table({"fixture": "tests/fixtures/board/changes"})
        assert (table["fixture"], wrong) == ("tests/fixtures/board/changes", [])
        for bad in (3, ["a"], "", "/etc/board", "tests/../../elsewhere", "..", "C:/board"):
            table, wrong = factory._ui_table({"fixture": bad})
            assert table["fixture"] is None and len(wrong) == 1, bad
            assert "ui.fixture" in wrong[0], bad
        assert "fixture" in factory._ui_table("nonsense")[1][0], "the table's message names it"
        assert cfg["reviewers"] == ["behaviour"] and warnings == []


    @pytest.mark.parametrize(
        "patterns",
        [["src/secret/"], ["*.toml"], ["check.sh", ".claude/*"], ["src/*/key.py"], []],
    )
    def test_the_risk_matcher_is_sdlc_s_own(patterns: list[str]) -> None:
        paths = ["src/secret/key.py", "check.sh", ".claude/settings.json", "pyproject.toml", "a.py"]
        assert factory.risk_paths(paths, patterns) == sdlc.risk_paths(paths, patterns)

### Call 19

Command:
    grep -n "^from\|^import\|^    _on_main\|factory_helpers import" tests/test_factory_depth.py tests/test_factory_loop.py tests/test_factory_docs.py tests/test_factory_ui.py | head -30; grep -n "^def _git\|^NAME" tests/factory_helpers.py; grep -rn "_on_base" tests/*.py | grep -v "test_factory_depth.py" | head
Exit: 0
Output:
    tests/test_factory_loop.py:16:import pytest
    tests/test_factory_loop.py:17:from factory_helpers import (
    tests/test_factory_loop.py:35:    _on_main,
    tests/test_factory_loop.py:53:from test_evidence_record import HOST_PATTERN, base_redacts
    tests/test_factory_loop.py:2341:    _on_main(root, UI_TOML)
    tests/test_factory_docs.py:8:from __future__ import annotations
    tests/test_factory_docs.py:10:import re
    tests/test_factory_docs.py:11:from pathlib import Path
    tests/test_factory_docs.py:13:import frontmatter
    tests/test_factory_docs.py:14:import pytest
    tests/test_factory_docs.py:15:from factory_helpers import (
    tests/test_factory_ui.py:7:from __future__ import annotations
    tests/test_factory_ui.py:9:import json
    tests/test_factory_ui.py:10:import os
    tests/test_factory_ui.py:11:import subprocess
    tests/test_factory_ui.py:12:import sys
    31:NAME = "008-reopen-drafts"
    61:def _git(root: Path, *args: str) -> str:
    tests/test_pr_reading.py:584:    real = sdlc._ended_on_base
    tests/test_pr_reading.py:585:    monkeypatch.setattr(sdlc, "_ended_on_base", lambda *a: asked.append(a) or real(*a))

### Call 20

Command:
    grep -n "^def _on_main" -A14 tests/factory_helpers.py
Exit: 0
Output:
    283:def _on_main(root: Path, factory_toml: str) -> None:
    284-    """Commit `factory_toml` as the base branch's `.sdlc/factory.toml`, back on the change after."""
    285-    _git(root, "checkout", "-q", "main")
    286-    (root / ".sdlc").mkdir(exist_ok=True)
    287-    (root / ".sdlc" / "factory.toml").write_text(factory_toml, encoding="utf-8")
    288-    _git(root, "add", ".sdlc/factory.toml")
    289-    _git(root, "commit", "-q", "-m", "factory")
    290-    _git(root, "checkout", "-q", NAME)
    291-
    292-
    293-# ---------------------------------------------------------------- the gate
    294-
    295-
    296-def _gate_config(root: Path, command: str, extra: str = "") -> None:
    297-    """Commit `[commands] check` on `main`, the base branch, and go back to the change's branch,

### Call 21

Command:
    sed -n 352,365p tests/test_factory_depth.py
Exit: 0
Output:
        words = f"reviews/round-1/behaviour.md: {factory.evidence.RAN_NOTHING}"
        assert any(p.startswith(words) for p in out["problems"]), out["problems"]
        _recorded(reply, "## Evidence\n\n$ npm run e2e\n")
        assert _verdicts(root, capsys)["next"] != "stop"


    def test_a_host_s_own_reviewers_are_kept_and_behaviour_is_one_it_can_name(tmp_path) -> None:
        (tmp_path / ".sdlc").mkdir()
        config = tmp_path / ".sdlc" / "factory.toml"
        config.write_text('reviewers = ["code", "test"]\n', encoding="utf-8")
        assert factory.load_config(tmp_path)[0]["reviewers"] == ["code", "test"]
        config.write_text('reviewers = ["behaviour"]\n', encoding="utf-8")
        cfg, warnings = factory.load_config(tmp_path)
        assert cfg["reviewers"] == ["behaviour"] and warnings == []

### Call 22

Command:
    sed -n 15,35p tests/test_factory_docs.py
Exit: 0
Output:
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

### Call 23

Command:
    sed -n 17,40p tests/test_factory_loop.py; grep -n "^from factory_helpers" -A30 tests/test_factory_ui.py | head -32
Exit: 0
Output:
    27-    _verdicts,
    28-    _verified,
    29-    factory,
    30-)
    31-
    32-# ---------------------------------------------------------------- the [ui] table and its reviewers
    33-
    34-
    35-UI = '[ui]\nserve = "serve {port}"\nshoot = "shoot {url} {out}"\npaths = ["web/"]\n'
    36-
    37-
    38-def test_without_a_complete_ui_table_no_ui_review_runs(tmp_path, capsys) -> None:
    39-    root = _change(tmp_path)
    40-    _on_main(root, '[ui]\nserve = "serve {port}"\npaths = ["web/"]\n')
    41-    _touch(root, "web/page.html")
    42-    _build_report(root, 1)
    43-    out = _verdicts(root, capsys)
    44-    assert out["missing"] == [*FULL, "docs"], "no shoot command: no UI review"
    45-    cfg = factory.load_config(root)[0]
    46-    assert not factory.ui_complete(cfg["ui"]) and factory.max_runs(cfg) == 29

### Call 24

Command:
    grep -n "def test_a_change_that_drops_the_base_floor" -A16 tests/test_factory_depth.py
Exit: 0
Output:
    1050:def test_a_change_that_drops_the_base_floor_can_skip_no_reviewer(tmp_path, capsys) -> None:
    1051-    """569 R4: the change's own `[light] reviewers = ["behaviour"]` drops the base branch's floor,
    1052-    `code`, so its builder's skip of `behaviour` is refused with its fixed why and the run never
    1053-    stands with no reviewer."""
    1054-    root = _tests_only(tmp_path)
    1055-    own = root / ".sdlc" / "factory.toml"
    1056-    own.write_text('[light]\nreviewers = ["behaviour"]\n', encoding="utf-8")
    1057-    _panel_round(root, 1, SKIP_BEHAVIOUR)
    1058-    out = _verdicts(root, capsys)
    1059-    assert out["depth"] == "light" and "behaviour" in out["reviewers"], out["reviewers"]
    1060-    assert out["panel"]["skipped"] == []
    1061-    assert out["panel"]["refused"] == [
    1062-        {"role": "behaviour", "why": "the run's light panel lacks the base branch's floor"}
    1063-    ]
    1064-    assert "lacks the base branch's floor (code)" in out["panel"]["why"], out["panel"]["why"]
    1065-
    1066-

### Call 25

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_set_light_list_is_kept_at_either_tier tests/test_factory_depth.py::test_a_host_s_own_reviewers_are_kept_and_behaviour_is_one_it_can_name tests/test_factory_depth.py::test_a_change_that_drops_the_base_floor_can_skip_no_reviewer tests/test_factory_depth.py::test_a_change_s_own_factory_toml_never_narrows_its_review_panel tests/test_factory_docs.py::test_docs_is_never_chosen_in_a_reviewers_list tests/test_factory_docs.py::test_the_round_expects_docs_whatever_the_lists_say tests/test_factory_loop.py::test_config_defaults_and_its_warnings tests/test_factory_loop.py::test_light_is_a_table_checked_like_the_top_level tests/test_factory_loop.py::test_an_answer_no_reviewer_is_called_for_reviews_in_full tests/test_factory_ui.py::test_ui_reviewers_are_never_chosen_and_the_table_is_the_base_branch_s 2>&1 | grep -E "^E  |^____|passed|failed" | head -40
Exit: 0
Output:
    _________________ test_a_set_light_list_is_kept_at_either_tier _________________
    E       AssertionError: never one the full depth lacks
    E       assert ['code', 'tes...iour', 'docs'] == ['code', 'docs']
    E
    E         At index 1 diff: 'test' != 'docs'
    E         Left contains 2 more items, first extra item: 'behaviour'
    E         Use -v to get more diff
    1 failed, 9 passed in 1.64s

### Call 26

Command:
    sed -n 174,190p tests/test_factory_depth.py
Exit: 0
Output:
    def test_a_set_light_list_is_kept_at_either_tier(tmp_path, capsys) -> None:
        """R4, R5: a host's own `[light] reviewers` is used as set, and the Tier 2 default adds
        `test` only when the full depth runs it."""
        root = _light_round(tmp_path / "set", 2)
        _on_base(root, '[light]\nreviewers = ["code"]\n')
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

### Call 27

Command:
    grep -n "_light_round(.*, '.*reviewers\|_light_round(.*\[light\]" tests/*.py; uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_set_light_list_is_kept_at_either_tier 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 3.10s

### Call 28

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_change_s_own_factory_toml_never_narrows_its_review_panel 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: ['code', 'docs']
    E       assert ('light' == 'light'
    E
    E           light and 'behaviour' in ['code', 'docs'])

### Call 29

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_change_s_own_factory_toml_never_narrows_its_review_panel tests/test_factory_depth.py::test_a_change_that_drops_the_base_floor_can_skip_no_reviewer 2>&1 | tail -1
Exit: 0
Output:
    2 passed in 0.54s

### Call 30

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_change_that_drops_the_base_floor_can_skip_no_reviewer 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       assert [{'role': 'be...ure changed"}] == []
    E
    E         Left contains one more item: {'role': 'behaviour', 'why': "only a test's fixture changed"}

### Call 31

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_change_that_drops_the_base_floor_can_skip_no_reviewer 2>&1 | tail -1; grep -n "def _run_cards\|def _nodes\|def _text\b\|def _text(" tests/test_board.py; sed -n "$(grep -n 'def _run_cards' tests/test_board.py | cut -d: -f1),+30p" tests/test_board.py
Exit: 0
Output:
        "needs": [], "pending": [], "rounds": [], "assumed": [], "cost": None, "progress": None,
        "next": "/sdlc-factory:build 008", "run": None, "gate": None, "stalled": None, "findings": [],
    }  # fmt: skip
    YOURS = {"icon": "flag", "words": "Escalated", "more": 0, "path": "straight", "hover": "Escalated",
             "detail": [], "problems": [], "command": "/sdlc-factory:decide 008"}  # fmt: skip


    def _card(ident: str, column: str, **more: object) -> dict:
        """A change's card as `/state.json` holds it, in `column`."""
        name = f"{ident}-change"
        return {**CARD, "change": name, "id": ident, "slug": "change", "title": f"{ident} — Change",
                "column": column, "files": [], "file_notes": {}, **more}  # fmt: skip


    def _state(*changes: dict, **more: object) -> dict:
        """What `/state.json` serves for these cards, with nothing else open unless `more` says."""
        return {"repo": "drafts", "repo_id": "d1", "trunk": "main", "at": READ_AT,
                "reload_error": None, "changes": list(changes), "autopilot": None, "gate_queue": [],
                "machine": None, "instructions": [], "register": None, "seed_drafts": [],
                "deploys": [], **more}  # fmt: skip

### Call 32

Command:
    grep -n "roundRows" tests/test_board.py | head; grep -n "function stepCell\|function reviewsSaid" -A10 scripts/board.html | head -30
Exit: 0
Output:
    7164:    got = _run_cards("[roundRows(input[0]), roundRows(input[1])]", [card_two, landing])
    7185:        "roundRows(input)",
    8094:    got = _run_cards("roundRows(input)", c)
    8103:    plain = _run_cards("roundRows(input)", {**c, "patching": None})
    848:function stepCell(state, label, title) {
    849-  return h("span", { class: `step ${state}`, title: title || null }, `${STEP_WORDS[state] || ""}${label}`);
    850-}
    851-
    852-// A round's reviews, each reviewer's verdict, as the reviews cell's title.
    853:function reviewsSaid(r) {
    854-  const said = Object.entries(r ? r.reviews : {}).map(([role, v]) => `${role}: ${v.verdict === "CHANGES"
    855-    ? `CHANGES ${v.changes}` : v.verdict === "UNRUN" ? "unrun, its commands were refused for the machine's room" : v.verdict}`);
    856-  return said.length ? said.join(", ") : "no reply yet";
    857-}
    858-
    859-// A round's row from its records alone: a build round's build, gate, reviews, arbitrate and
    860-// rework, a landing round's gate, reviews and arbitrate; `live`, the landing's step under way in
    861-// this round, marks its own cell in the track's words.
    862-function pastRow(r, label, reworked, live) {
    863-  const n = Object.keys(r.reviews).length;

### Call 33

Command:
    sed -n 4425,4470p tests/test_board.py
Exit: 0
Output:
        card = _cards(repo)["030-draft-land"]
        assert (card["checks"], card["accept"]) == (2, None)
        attempt = "## Attempt {n}\n\nVerdict: {v}\nBuild: abc\n\n- It holds: exit 0, passed\n"
        _write(folder / "build" / "land-accept.md", "ACCEPT: FAIL\n\n" + attempt.format(n=1, v="PASS")
               + "\n" + attempt.format(n=2, v="FAIL"))  # fmt: skip
        assert _cards(repo)["030-draft-land"]["accept"] == "FAIL"
        _write(folder / "build" / "land-accept.md", "ACCEPT: PASS\n\n## Attempt 1\n\nBuild: abc\n")
        assert _cards(repo)["030-draft-land"]["accept"] is None


    @pytest.mark.parametrize(
        "command, verdict, summary",
        [("echo 3309 passed in 9s; echo done", "PASS", "3309 passed in 9s"),
         ("echo boom; echo; exit 1", "FAIL", "boom"),
         ("echo all fine", "PASS", None)],
        ids=["green-count", "red-no-count", "green-no-count"],
    )  # fmt: skip
    def test_the_gate_badge_names_its_command_and_result(repo, capsys, command, verdict, summary):
        """187 R19: beside `gate green` / `gate red`, the card says what the gate ran and how it
        ended: the runner's count line, or on red with none the output's last line."""

### Call 34

Command:
    grep -n "^ROUND_ONE" -A8 tests/test_board.py; grep -n '"kind": "build"' tests/test_board.py | head -5
Exit: 0
Output:
    7110:ROUND_ONE = {"round": 1, "built": True, "gate": "PASS",
    7111-             "reviews": {"code": {"verdict": "CHANGES", "changes": 2},
    7112-                         "test": {"verdict": "PASS", "changes": 0}},
    7113-             "verified": {"kept": 1, "dropped": 1}}  # fmt: skip
    7114-
    7115-
    7116-def _track(names: tuple[str, ...], at: int, label: str | None = None) -> list[dict]:
    7117-    return [
    7118-        {
    984:    p = {"kind": "build", "fraction": None, "elapsed": None, "steps": []}
    1462:    p = {"kind": "build", "fraction": 0.42, "elapsed": 16, "typical": 38, "steps": [],
    1478:    p = {"kind": "build", "fraction": 0.5, "elapsed": 16, "typical": 32, "steps": [],
    2588:    early = {"kind": "build", "step": "build", "steps": [], "fraction": None,
    3367:        [land, {**land, "kind": "build"},

### Call 35

Command:
    uv run --group dev pytest -q -p no:xdist -rs tests/test_board.py::test_the_review_cell_s_hover_leads_with_what_the_builder_skipped 2>&1 | grep -E "^E  |passed|failed|SKIP" | head
Exit: 0
Output:
    1 passed in 0.57s

### Call 36

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_board.py::test_the_review_cell_s_hover_leads_with_what_the_builder_skipped 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: code: CHANGES 2, test: PASS
    E       assert 'code: CHANGES 2, test: PASS' == 'builder skip...2, test: PASS'
    E

### Call 37

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_board.py::test_the_review_cell_s_hover_leads_with_what_the_builder_skipped tests/test_board.py::test_the_review_step_names_the_reviewers_the_builder_skipped 2>&1 | tail -1
Exit: 0
Output:
    2 passed in 0.43s

### Call 38

Command:
    cat .sdlc/work/569-builder-lays-out-light-review/notes.md; grep -rn "\[effort\]\`, \`\[land\]\|are read from the base branch's copy\|change's own .*reviewers\|own \`factory.toml\`" docs/ README.md plugins/factory/README.md plugins/factory/agents plugins/factory/skills | head
Exit: 0
Output:
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

    ## Built

    R15's `by_panel` reads each window change's records through `run_records.pipeline_counts()`, as
    `_pipeline()` already does for the same changes, so a retrospective now reads them twice. Fine for
    a window's few dozen changes; left as it is rather than threading one reading through both.

    - [ ] `scripts/retro.py`: read each closed change's `pipeline_counts()` once per retrospective
      and hand it to both `_pipeline()` and the escape rate's `by_panel`, instead of reading it in
      each.
    - [ ] `tests/test_run_records.py`: the `skipped_reviews()` cases are shapes the builder
      invented, since no real `- SKIP REVIEW:` reply exists yet; once the first light runs have
      them, add a few from a change folder's `build/` (round 1's code nit).

    - [ ] pre-existing: plugins/factory/scripts/factory.py:1066: `[light]` and the top-level `reviewers` are read from the change's own `.sdlc/factory.toml`. `[models]`, `[mode]`, `[ui]` and others are read from the base branch, with a warning
    plugins/factory/README.md:796:  nothing, nor does any skip while the change's own `factory.toml` leaves out a reviewer the base
    plugins/factory/README.md:1498:`mode`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`, `[land]`,
    plugins/factory/README.md:1499:`[autopilot]` and `[ui]` are read from the base branch's copy of the file, never a change's own, so

### Call 39

Command:
    sed -n 1494,1503p plugins/factory/README.md
Exit: 0
Output:
    # fixture = "fixtures/demo"                # data in the checkout serve is given, as {fixture}
    ```

    `mode`, `[machine]`, `[park]`, `[evidence]`, `[models]`, `[effort]`, `[land]`,
    `[autopilot]` and `[ui]` are read from the base branch's copy of the file, never a change's own, so
    a change can't widen what its agents may do unasked, give its own steps more of the machine, give
    its own park a longer deadline, turn its own records' redaction
    off, pick its own agents' models or effort, or choose the command a UI review starts, and a setting
    committed on the base branch reaches every open change at once, its worktree made before it or not.
    `[evidence] redact` is for a host whose `[commands] check` refuses a pattern in its tracked text: a

### Call 40

Command:
    sed -n 1396,1400p plugins/factory/README.md; grep -rn "factory.toml" docs/REFERENCE.md | head -10; grep -n "reviewers\b.*factory.toml\|factory.toml.*reviewers" README.md docs/*.md plugins/factory/skills/*/SKILL.md plugins/factory/agents/*.md | head
Exit: 0
Output:
    reviewers = ["code", "security", "test", "behaviour"]   # the full depth: which reviewers run
    rounds = 3                                 # review rounds before the approver decides anyway (1-5)
    mode = "auto"                              # the permission mode agent sessions run in, read from
                                               # the base branch; one of acceptEdits, auto,
                                               # bypassPermissions, manual, dontAsk, plan
    docs/REFERENCE.md:290:- **`ui`**: the base branch's `.sdlc/factory.toml` holds a complete `[ui]` (`serve`, `shoot` and
    docs/REFERENCE.md:594:`.sdlc/factory.toml`, a pool of slots that every heavy step the factory starts takes a weight from
    docs/REFERENCE.md:674:fail. It is opt-in, set in the base branch's `.sdlc/factory.toml` alone, so a change can't turn it
    docs/REFERENCE.md:968:| `deprecated` | a factory key the base branch's `.sdlc/factory.toml` sets, still read until a later release | drafts removing its line, in `report` |
    docs/REFERENCE.md:982:`.sdlc/factory.toml`, never a change's own, for the top-level keys the factory is dropping or has
    docs/REFERENCE.md:992:`.sdlc/factory.toml`, but only while the file is the committed one less exactly such lines. A
    docs/REFERENCE.md:993:repo with no `factory.toml`, or one setting none of the keys, sees nothing. The factory's own
    docs/REFERENCE.md:1683:read from the base branch's `.sdlc/factory.toml`, *The machine's share*; `gate_jobs` is no longer
    docs/REFERENCE.md:2960:own (`runs/<agent>.sessions` in the change's folder; its permission mode is `.sdlc/factory.toml`'s
    docs/REFERENCE.md:2964:a batch with no risk signal (`[land] auto` in `.sdlc/factory.toml`, read from the base branch,
    plugins/factory/skills/build/SKILL.md:97:The two print the run's shape: `.sdlc/factory.toml`'s reviewers and rounds at the full depth
    plugins/factory/skills/build/SKILL.md:292:Changing the reviewers or rounds is an edit to `.sdlc/factory.toml`, and `start` run again for
    plugins/factory/skills/eval/SKILL.md:3:description: Replay the factory's reviewers on the diffs that let real bugs through — every escaped bug the register and the Close commits trace to a change — and score which reviewer would have caught

### Call 41

Command:
    sed -n 288,296p plugins/factory/skills/build/SKILL.md; wc -c plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py agent <NNN> --task spec --revise <R1>
    ```

    Changing the reviewers or rounds is an edit to `.sdlc/factory.toml`, and `start` run again for
    its new `question`.

    ## Step 3 — Run it

       31499 plugins/factory/skills/build/SKILL.md

### Call 42

Command:
    python3 -c "
    a='Changing the reviewers or rounds is an edit to \`.sdlc/factory.toml\`, and \`start\` run again for\nits new \`question\`.'
    b='Reviewers are the base branch\'s \`.sdlc/factory.toml\`\'s, rounds this checkout\'s; after an edit\nrun \`start\` again.'
    print(len(a.encode()),len(b.encode()))"
Exit: 0
Output:
    114 112

### Call 43

Command:
    grep -rn "Changing the reviewers or rounds\|start\` run again for" tests/ plugins/ | head; sed -n 95,100p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    Every command about a change runs in its worktree, which `factory.py` finds from the main checkout.
    The two print the run's shape: `.sdlc/factory.toml`'s reviewers and rounds at the full depth
    (`factory.reviewers`, `factory.rounds`) and the light one (`factory.light`, with `start`'s
    `light.reviewers` this change's own), each role's model (`factory.models`), and the base
    branch's `[ui]` (`ui`: `serve`, `shoot`, `paths` and `fixture`). The diff sets the depth after the

### Call 44

Command:
    grep -rln "PERSON" .sdlc/work/569-builder-lays-out-light-review/ ; grep -rn "PERSON" .sdlc/work/569-builder-lays-out-light-review/ | grep -v "^.*reviews/" | head
Exit: 0
Output:
    .sdlc/work/569-builder-lays-out-light-review/decision.md
    .sdlc/work/569-builder-lays-out-light-review/build/round-1.md
    .sdlc/work/569-builder-lays-out-light-review/spec.md
    .sdlc/work/569-builder-lays-out-light-review/build/round-1.evidence.md
    .sdlc/work/569-builder-lays-out-light-review/runs/spec-draft.md
    .sdlc/work/569-builder-lays-out-light-review/spec.md:85:**The line and its parser.** The builder already ends its report with fixed lines (`- UNTESTABLE:`, `- PERSON:`, `- BUILT:`). The skip line is one more, in the same shape: `- SKIP REVI
    .sdlc/work/569-builder-lays-out-light-review/decision.md:28:## PERSON
    .sdlc/work/569-builder-lays-out-light-review/decision.md:29:- PERSON: on the next light run whose builder skips a reviewer, check that the board's review step reads `reviews k/n, builder skipped …` with the reasons on hover — the maintainer
    .sdlc/work/569-builder-lays-out-light-review/build/round-1.md:103:- PERSON: on the next light run whose builder skips a reviewer, check that the board's review step reads `reviews k/n, builder skipped …` with the reasons on hover, the maint
    .sdlc/work/569-builder-lays-out-light-review/build/round-1.evidence.md:858:    grep -n "UNTESTABLE\|PERSON:\|^## \|^\*\*" plugins/factory/agents/builder.md | head -40; grep -n "^## \|^### \|Why these defaults\|\[light\]\|round-<N>\|Rounds t
    .sdlc/work/569-builder-lays-out-light-review/build/round-1.evidence.md:3371:    git grep -n "by_approval\|Introduced by a change approved by\|DEPTH: \|ROLE: \|round-<N>.answered.md\|UNTESTABLE: R<n>\|- PERSON: \[before build\]" -- README.md
    .sdlc/work/569-builder-lays-out-light-review/build/round-1.evidence.md:3379:    plugins/factory/README.md:727:  is marked `- PERSON: [before build] <step>`: `decisions` files it as a blocking line,
    .sdlc/work/569-builder-lays-out-light-review/build/round-1.evidence.md:3384:    plugins/factory/agents/builder.md:310:mark it right after `- PERSON:`: `- PERSON: [before build] <what, who runs it>`. That one stops
    .sdlc/work/569-builder-lays-out-light-review/runs/spec-draft.md:85:**The line and its parser.** The builder already ends its report with fixed lines (`- UNTESTABLE:`, `- PERSON:`, `- BUILT:`). The skip line is one more, in the same shape: `

### Call 45

Command:
    grep -n "^## \|^### " .sdlc/work/569-builder-lays-out-light-review/plan.md; tail -5 .sdlc/work/569-builder-lays-out-light-review/plan.md
Exit: 0
Output:
    15:## Files to change
    59:## Work order
    75:## Tests
    103:## Rollback
    110:## Deviations from the spec
    - R1: `- SKIP REVIEW: none` (or `n/a`) is read as no line, as `- UNTESTABLE: none` is, never as
      an unreadable list; and a reason with no separator after the reviewer is unreadable too, so a
      word the reviewer's name runs into is never taken as one.
    - R13: the build preview's light line names the skippable reviewers too (`less any of behaviour
      its builder skips`), so the dialog's preview and its details never disagree.

### Call 46

Command:
    cat >> .sdlc/work/569-builder-lays-out-light-review/plan.md <<'EOF'

    ## Patch round 1

    - D8: `factory.py`'s `_base_panel()`, called from `_load_config()` on every path (no file in the
      checkout, one that won't parse, one that reads), sets `reviewers` and `[light]` to the base
      branch's `factory.toml` as `[models]` is, and warns when this checkout's differ; `rounds` stays
      the checkout's. Tests that set either in the checkout alone now commit it on the base too
      (`_on_base()`, moved to `tests/factory_helpers.py`); the new
      `test_a_change_s_own_factory_toml_never_narrows_its_review_panel` pins both depths. The round-2
      floor guard in `panel_reading()` stays, tested by handing it such a config directly.
    - D9: `tests/test_board.py`'s `test_the_review_cell_s_hover_leads_with_what_the_builder_skipped`
      renders the round's review cell through node; the board check leaves the person's steps.
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 47

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_depth.py::test_a_change_s_own_factory_toml_never_narrows_its_review_panel tests/test_factory_depth.py::test_a_change_that_drops_the_base_floor_can_skip_no_reviewer tests/test_factory_depth.py::test_a_set_light_list_is_kept_at_either_tier tests/test_factory_depth.py::test_a_host_s_own_reviewers_are_kept_and_behaviour_is_one_it_can_name tests/test_factory_docs.py::test_docs_is_never_chosen_in_a_reviewers_list tests/test_factory_docs.py::test_the_round_expects_docs_whatever_the_lists_say tests/test_factory_loop.py::test_config_defaults_and_its_warnings tests/test_factory_loop.py::test_light_is_a_table_checked_like_the_top_level tests/test_factory_loop.py::test_an_answer_no_reviewer_is_called_for_reviews_in_full tests/test_factory_ui.py::test_ui_reviewers_are_never_chosen_and_the_table_is_the_base_branch_s tests/test_board.py::test_the_review_cell_s_hover_leads_with_what_the_builder_skipped tests/test_board.py::test_the_review_step_names_the_reviewers_the_builder_skipped tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 2.00s

### Call 48

Command:
    uv run --group dev ruff check .
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 49

Command:
    uv run --group dev ruff format --check .
Exit: none (Claude Code never ran it: The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. Th)
Output:
    The server-side auto mode classifier gave no verdict for Bash: another call in this response was changed after auto mode reviewed it, or could not be confirmed unchanged, so this call's review no longer applies. This is not a judgment that

### Call 50

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 51

Command:
    uv run --group dev ruff format --check .
Exit: 1
Output:
        -         progress = {"kind": "build", "round": 1, "limit": 2, "fraction": None, "elapsed": None,
        -                     "steps": [{"name": "build", "state": "done", "label": "build"}, step]}
        -         got = _run_cards("roundRows(input)", {**CARD, "progress": progress,
        -                                               "rounds": [ROUND_ONE], "land_rounds": []})
    987 +         progress = {
    988 +             "kind": "build",
    989 +             "round": 1,
    990 +             "limit": 2,
    991 +             "fraction": None,
    992 +             "elapsed": None,
    993 +             "steps": [{"name": "build", "state": "done", "label": "build"}, step],
    994 +         }
    995 +         got = _run_cards(
    996 +             "roundRows(input)",
    997 +             {**CARD, "progress": progress, "rounds": [ROUND_ONE], "land_rounds": []},
    998 +         )
    999 |         [cell] = [n for n in _nodes(got, "span") if "reviews" in _text(n)]
        |

    1 file would be reformatted, 509 files already formatted

### Call 52

Command:
    uv run --group dev ruff format tests/test_board.py
Exit: 0
Output:
    1 file reformatted
    [This command modified 1 file you've previously read: tests/test_board.py. Call Read before editing.]

### Call 53

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    510 files already formatted

### Call 54

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_board.py::test_the_review_cell_s_hover_leads_with_what_the_builder_skipped
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.48s

### Call 55

Command:
    uv run --quiet --script scripts/sdlc.py accept 569
Exit: 0
Output:
        },
        {
          "name": "The build skill quotes the question's skip clause",
          "command": "f=plugins/factory/skills/build/SKILL.md && grep -qF 'less any of <skippable> its' \"$f\" && grep -qF \"builder's first report skips with a reason, plus one docs-only round\" \"$f\"",
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "2dfe62a80f3a61c7df5c7b6841ff0a79481f8abe",
      "problems": [],
      "warnings": []
    }

### Call 56

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 569
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/569-builder-lays-out-light-review/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 57

Command:
    grep -rn "are read from the base branch's copy\|change's own .sdlc/factory.toml\|Reviewers are the base branch's" plugins/factory/README.md plugins/factory/skills docs README.md
Exit: 0
Output:
    plugins/factory/README.md:1498:`[land]`, `[autopilot]` and `[ui]` are read from the base branch's copy of the file, never a
    plugins/factory/skills/build/SKILL.md:292:Reviewers are the base branch's `.sdlc/factory.toml`'s, rounds this checkout's; after an edit

