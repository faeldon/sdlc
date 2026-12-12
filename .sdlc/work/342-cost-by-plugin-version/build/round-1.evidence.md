# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e147a6ac-fa85-4d2c-8abb-2f072c88a7ba
Task: build

### Call 1

Command:
    ls .sdlc/work/342-cost-by-plugin-version && cat .sdlc/work/342-cost-by-plugin-version/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    In `scripts/retro.py`, `_cost()` already holds each landed change's `rec` and `usd`. Read each
    change's plugin version from `rec["metrics"]["runtime"]["plugin"]`, split on `,` as
    `_underneath_side()` does. One value is the version, more than one is `mixed`, and none is
    `unrecorded`. Group the landed changes with dollars by `(tier, version)` and give each group the
    same shape `per_change` has (`n`, `usd` median and total, `minutes` median and total), under a new
    `per_version` key. In `_cost_text()` (the `## Cost` renderer), add a table with Tier, Plugin,
    Changes, Median dollars and Total dollars, sorted by tier and then version, after the tier table,
    or a line when there's nothing to show. Add tests in `tests/test_retro.py`:
    - a window with changes on two versions, one mixed and one unrecorded, gives the right groups and
      medians;
    - `per_change` is unchanged by the new key;
    - the report shows the table.

    Update `docs/REFERENCE.md`'s *Retrospectives* description of `cost` if it lists its keys. If a
    feature map lists retro's JSON keys, update `docs/FEATURES.md` too.
    ?? .sdlc/work/342-cost-by-plugin-version/
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module

### Call 2

Command:
    grep -n "_cost\|per_change\|_underneath_side\|def _median\|def median" scripts/retro.py | head -40; ls .sdlc/work/342-cost-by-plugin-version/runs
Exit: 0
Output:
    1651:    def median(values: list) -> float | None:
    1695:            "per_change": round(len(rework) / len(changes), 2) if changes else None,
    1770:def _median(values: list):
    1790:    totals came from transcripts) and dollars (over `landed`, `_cost()`'s, with dollars), each
    1815:                "missing_because": _coverage(spent, lambda c: c["usd"] is not None, _cost_why)[
    2138:    none with no change closed. `cost` is `_cost()`'s: its waste line names the runs recorded
    2278:        f"({_num(land['gates']['per_change'])} per change).",
    2281:        f"({_num(land['bisections']['per_change'])} per change), over {n}.",
    2283:        f"({_num(land['base_moves']['per_change'])} per change), in "
    2286:        f"({_num(land['accept_stops']['per_change'])} per change), in "
    2366:        f"({_num(esc['per_change'])} per change).",
    2368:        f"{asked['look']} ({_num(asked['per_change'])} per change, over {asked['n']}).",
    2374:        f"{stops['changes']} of {stops['n']} changes ({_num(stops['per_change'])} per change)"
    2410:def _cost_text(cost: dict | None) -> str:
    2434:                for t, r in sorted(cost["per_change"].items())
    2437:        if cost["per_change"]
    2538:    `cost`'s (`_cost()`) two do. The coverage lines follow the window's sentence, in `{{window}}`.
    2577:            [[process["rework"][k] for k in ("links", "reworked", "per_change", "questions")]],
    2648:            cost=_cost_text(cost),
    builder.sessions

### Call 3

Command:
    sed -n 880,980p scripts/retro.py && sed -n 1585,1640p scripts/retro.py && sed -n 1765,1785p scripts/retro.py && sed -n 2380,2460p scripts/retro.py
Exit: 0
Output:
        )
        w = cost["waste"]
        parts = ", ".join(f"{p} ${r['usd']} ({r['runs']} runs)" for p, r in w["parts"].items()
                          if r["runs"])  # fmt: skip
        waste = (
            f"Waste share: {_num(w['share'])} of the dollars (${w['usd']} of ${w['of_usd']}), "
            f"{_num(w['minutes_share'])} of the minutes, over {w['n']} changes"
            + (f"; by part: {parts}." if parts else ".")
        )

        def split(name: str, rows: dict) -> str:
            if not rows:
                return f"By {name}: no runs recorded."
            return f"By {name}:\n\n" + _table(
                [name.capitalize(), "Runs", "Dollars", "Minutes", "Changes"],
                [[k, r["runs"], r["usd"], r["minutes"], r["changes"]] for k, r in rows.items()],
            )

        return "\n\n".join([tiers, waste, split("role", cost["by_role"]),
                             split("model", cost["by_model"])])  # fmt: skip

### Call 4

Command:
    grep -n "per_change\|def test.*cost\|_cost(" tests/test_retro.py | head -40; grep -n "per_change\|Cost" docs/REFERENCE.md docs/FEATURES.md | head
Exit: 0
Output:
    4647:    assert landing["gates"] == {"total": 3, "per_change": 1.5}
    4650:    assert landing["bisections"] == {"total": 1, "per_change": 0.5}
    4651:    assert landing["base_moves"] == {"total": 4, "per_change": 2.0, "changes": 2}
    4652:    assert landing["accept_stops"] == {"total": 2, "changes": 1, "per_change": 1.0}
    4953:def test_bisections_and_accept_stops_carry_per_change_null_over_none(tmp_path: Path) -> None:
    4954:    """184 R18: with no factory landing, `per_change` is null on both, never 0."""
    4958:    assert landing["bisections"] == {"total": 0, "per_change": None}
    4959:    assert landing["accept_stops"] == {"total": 0, "changes": 0, "per_change": None}
    4996:def test_report_figures_runs_cost_once(tmp_path: Path, monkeypatch) -> None:
    5279:def test_the_pillar_sections_show_autonomy_pipeline_and_cost(tmp_path: Path) -> None:
    docs/FEATURES.md:129:- **`Cost: S`**: one sitting and a few lines. Specified: `guide/process.md`. Depends on: `nit`.
    docs/FEATURES.md:130:- **`Cost: M`**: a test or several files. Specified: `guide/process.md`. Depends on: `nit`.
    docs/REFERENCE.md:400:  block by block: a pillar's `##` (Value, Speed, Quality, Autonomy, Cost, Simplicity, Tradeoffs)
    docs/REFERENCE.md:632:tagged `[nit]`, each with `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by: NNN-slug (pass)`
    docs/REFERENCE.md:741:nit, whose `Cost:` and `Value:` rank it), and an `Origin: host` line when it was found using the
    docs/REFERENCE.md:1630:`DECISION: ESCALATE`s, current and archived (`total`), the changes with any, and `per_change`; a
    docs/REFERENCE.md:1633:or changed and `look`s they cleared, and `per_change`. `kept_default`: `rate` is kept over kept
    docs/REFERENCE.md:1642:and `per_change`; then `by_cause`, the mends by the cause the factory recorded for each in
    docs/REFERENCE.md:1680:`gate-fix`, `mend`, `rerun`, `ejected` and `dropped` are waste. `per_change` gives each tier's
    docs/REFERENCE.md:1690:`cost per landed change` and `waste share` rest, and its *Cost* section shows the figures.

### Call 5

Command:
    sed -n 1672,1695p docs/REFERENCE.md && sed -n 4250,4360p tests/test_retro.py && sed -n 5279,5330p tests/test_retro.py
Exit: 0
Output:
        monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
        text = _report(root)
        simplicity = _part(text, "Simplicity").lower()
        for word in ("surface", "retire", "footprint", "growth"):
            assert word in simplicity, word
        assert "| Share of the surface used |" in _part(text, "Scorecard")


    def test_an_override_from_before_still_renders_every_placeholder(tmp_path: Path) -> None:
        """184 R10: the template as it stood before still renders, every placeholder filled, and its
        `{{window}}` keeps the Value band, the coverage lines and the by-way table."""
        root = _repo(tmp_path)
        _factory_window(root)
        (root / ".sdlc" / "templates").mkdir(parents=True)
        (root / ".sdlc" / "templates" / "retro.md").write_text(OLD_TEMPLATE, encoding="utf-8")
        text = _report(root)
        assert "{{" not in text
        window = _part(text, "Window")
        for said in ("Work mix:", "Coverage, lead time", "| By way of building |"):
            assert said in window, said

### Call 6

Command:
    grep -n "Sdlc-Runtime" tests/test_retro.py | head -5; grep -n "Runtime\|runtime" scripts/metrics.py | head -20; grep -n "^def _factory\|^def _close\|^def _report\|^def _part\|^def _retro" tests/test_retro.py
Exit: 0
Output:
    526:    """What a run's entries ran on, as `runtime` events: one for each distinct Claude Code version
    542:                found.append({"ts": ts, "kind": "runtime", key: value})
    683:    return {"events": [run, *edits, *_runtime(entries)], "agents": agents}
    1077:            events.extend(_runtime([e for e, k in zip(entries, keep, strict=True) if k]))
    1221:        if event["kind"] == "runtime":  # what ran, not a moment: it moves no clock either
    1833:# The longest a value of `Sdlc-Runtime` may be: a version or a model's name, never a sentence.
    1837:def runtime_trailer(events: list[dict], role_models, plugin: str | None) -> str | None:
    1838:    """What the change ran on as the `Sdlc-Runtime` line: the Claude Code versions and models of
    1839:    its `runtime` events, the factory roles' models (`role_models`, from `runs/costs.jsonl`) and
    1849:    ran = [e for e in events if e.get("kind") == "runtime"]
    1857:    return f"Sdlc-Runtime: {_pairs(fields)}" if fields else None
    81:def _close(
    156:def _retro(root: Path) -> dict:
    2116:def _retro_report_at(root: Path, day: str, report: str) -> None:
    3079:def _retrospective(root: Path, day: str, direction: str, register: str | None = None) -> None:
    3660:def _factory(root: Path, name: str, files: dict[str, str], **kw) -> None:
    4895:def _factory_texts(name: str, rows: list[dict], asks: int = 0, garbled: bool = False) -> dict:
    5223:def _part(text: str, heading: str) -> str:
    5227:def _factory_window(root: Path) -> None:
    5232:def _report(root: Path) -> str:

### Call 7

Command:
    sed -n 81,125p tests/test_retro.py; sed -n 3655,3680p tests/test_retro.py; sed -n 4010,4020p tests/test_retro.py; sed -n 5220,5240p tests/test_retro.py; grep -n "^def _row" -A15 tests/test_retro.py
Exit: 0
Output:
    2076-        ("src/drafts.py::save", "commits", 5),
    2077-        ("src/drafts.py::save", "lines", 40),
    2078-        ("cycles", "", 2),
    --
    4175:def _row(session: str, cost: float | None, purpose: str | None = "build", **kw) -> str:
    4176-    """One `costs.jsonl` row as `factory.py agent` writes it: `cost` the session's running total."""
    4177-    row = {
    4178-        "session": session,
    4179-        "role": kw.pop("role", "builder"),
    4180-        "model": kw.pop("model", "opus"),
    4181-        "duration_ms": kw.pop("ms", 60000),
    4182-        **({"purpose": purpose} if purpose else {}),
    4183-        **kw,
    4184-    }
    4185-    return json.dumps(row if cost is None else {**row, "cost_usd": cost})  # fmt: skip
    4186-
    4187-
    4188-RESUMED = "\n".join([
    4189-    _row("b", 0.5, task="build", round=1),
    4190-    _row("b", 0.75, "rework", task="rework", round=1),

### Call 8

Command:
    sed -n 4361,4365p tests/test_retro.py
Exit: 0
Output:
    # ---------------------------------------------------------------- by way of building (176)

    WAYS = ("factory", "manual", "unknown")

### Call 9

Command:
    grep -n "^import\|^from" tests/test_retro.py; grep -n "^def _repo" -A8 tests/test_retro.py; grep -n "^def _table" -A20 scripts/retro.py
Exit: 0
Output:
    1875-    """A Markdown table, `—` for a missing value."""
    1876-    cell = lambda v: "—" if v is None else str(int(v) if v == int(v) else v) if isinstance(  # noqa: E731
    1877-        v, float) else str(v)  # fmt: skip
    1878-    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    1879-    return "\n".join([*lines, *("| " + " | ".join(cell(v) for v in r) + " |" for r in rows)])
    1880-
    1881-
    1882-# The spend measures as the report names them.
    1883-SPEND_NAMES = {
    1884-    "comment_share": "comment share",
    1885-    "out_per_line": "out tokens per code line",
    1886-    "tools_per_line": "tool calls per code line",
    1887-}
    1888-
    1889-
    1890-def _spend_text(spend: dict | None, closed: int) -> str:
    1891-    """`## Spend`: how many changes the token and call figures rest on and why the rest don't,
    1892-    each tier's medians, the changes over twice theirs, and the tools most called and failed."""
    1893-    if spend is None:
    1894-        return "Not counted."

### Call 10

Command:
    python3 - <<'EOF'
    p='tests/test_retro.py'
    s=open(p).read()
    s=s.replace('''    def group(n: int, usd: list[float]) -> dict:
            med = statistics.median(usd)
            return {"n": n, "usd": {"median": med, "total": sum(usd)},
                    "minutes": {"median": 1.0, "total": float(n)}}  # fmt: skip

        assert cost["per_version"] == {
            "2": {"1.9.0": group(2, [1.0, 3.0]), "1.10.0": group(1, [2.0])},
            "1": {"mixed": group(1, [0.5]), "unrecorded": group(1, [0.25])},
        }
        assert cost["per_change"] == {"2": group(3, [1.0, 3.0, 2.0]), "1": group(2, [0.5, 0.25])}''','''    def group(n: int, median: float, total: float) -> dict:
            return {"n": n, "usd": {"median": median, "total": total},
                    "minutes": {"median": 1.0, "total": float(n)}}  # fmt: skip

        assert cost["per_version"] == {
            "2": {"1.9.0": group(2, 2.0, 4.0), "1.10.0": group(1, 2.0, 2.0)},
            "1": {"mixed": group(1, 0.5, 0.5), "unrecorded": group(1, 0.25, 0.25)},
        }
        assert cost["per_change"] == {"2": group(3, 2.0, 6.0), "1": group(2, 0.375, 0.75)}''')
    s=s.replace('''    rows = [line for line in cost.splitlines() if re.match(r"\\| \\d \\| [\\w.]+ \\| \\d", line)]
        assert [r.split(" | ")[1] for r in rows] == ["mixed", "unrecorded", "1.9.0", "1.10.0"]
        assert "| 2 | 1.9.0 | 2 | 2.0 | 4.0 |" in cost
        bare = _repo(tmp_path / "bare")''','''    rows = cost.split("| Tier | Plugin |", 1)[1].split("\\n\\n", 1)[0].splitlines()[2:]
        assert [r.split(" | ")[1] for r in rows] == ["mixed", "unrecorded", "1.9.0", "1.10.0"]
        assert "| 2 | 1.9.0 | 2 | 2 | 4 |" in rows
        (tmp_path / "bare").mkdir()
        bare = _repo(tmp_path / "bare")''')
    open(p,'w').write(s)
    EOF
    grep -n "statistics\|bare = _repo\|Plugin |\", 1" tests/test_retro.py
Exit: 0
Output:
    4408:    rows = cost.split("| Tier | Plugin |", 1)[1].split("\n\n", 1)[0].splitlines()[2:]
    4412:    bare = _repo(tmp_path / "bare")

### Call 11

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "plugin_version" 2>&1 | tail -15
Exit: 0
Output:
        def test_the_cost_section_shows_the_split_by_plugin_version(tmp_path: Path) -> None:
            """342: the report's Cost section has the version table after the tier table, sorted by tier
            and then version, or one line when no change recorded its version."""
            root = _repo(tmp_path)
            _versions_window(root)
            cost = _part(_report(root), "Cost")
    >       assert "| Tier | Plugin | Changes | Median dollars | Total dollars |" in cost
    E       AssertionError: assert '| Tier | Plugin | Changes | Median dollars | Total dollars |' in '\n| Tier | Changes | Median dollars | Total dollars | Median agent minutes | Total agent minutes |\n|---|---|---|---|...|\n\nBy model:\n\n| Mo

    tests/test_retro.py:4406: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_retro_splits_cost_per_change_by_plugin_version
    FAILED tests/test_retro.py::test_the_cost_section_shows_the_split_by_plugin_version
    2 failed, 309 deselected in 12.39s

### Call 12

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "splits_cost_per_change_by_plugin" 2>&1 | grep -E "^E" | head -5
Exit: 0
Output:
    E       KeyError: 'per_version'

### Call 13

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''    landed = [c for c in read if not c["dropped"]]
        per_change: dict[str, dict] = {}
        for c in landed:
            if c["usd"] is not None:
                per_change.setdefault(str(c["rec"]["tier"]), []).append(c)
        for tier, group in per_change.items():
            usd, minutes = [c["usd"] for c in group], [c["minutes"] for c in group]
            per_change[tier] = {
                "n": len(group),
                "usd": {"median": round(statistics.median(usd), 4), "total": round(sum(usd), 4)},
                "minutes": {
                    "median": round(statistics.median(minutes), 4), "total": round(sum(minutes), 4),
                },
            }  # fmt: skip
    '''
    new='''    landed = [c for c in read if not c["dropped"]]
        per_change: dict[str, dict] = {}
        per_version: dict[str, dict] = {}
        for c in landed:
            if c["usd"] is not None:
                tier = str(c["rec"]["tier"])
                per_change.setdefault(tier, []).append(c)
                per_version.setdefault(tier, {}).setdefault(_plugin_version(c["rec"]), []).append(c)
        per_change = {tier: _cost_group(group) for tier, group in per_change.items()}
        per_version = {
            tier: {v: _cost_group(vs[v]) for v in sorted(vs, key=_version_order)}
            for tier, vs in per_version.items()
        }
    '''
    assert old in s
    s=s.replace(old,new)
    s=s.replace('''        "per_change": per_change,
            **_coverage(landed, lambda c: c["usd"] is not None, _cost_why),''','''        "per_change": per_change,
            "per_version": per_version,
            **_coverage(landed, lambda c: c["usd"] is not None, _cost_why),''')
    helpers='''def _cost_group(group: list[dict]) -> dict:
        """A group of landed changes with dollars as `per_change` and `per_version` give it: its `n`,
        and the median and total of its dollars and agent-minutes."""
        usd, minutes = [c["usd"] for c in group], [c["minutes"] for c in group]
        return {
            "n": len(group),
            "usd": {"median": round(statistics.median(usd), 4), "total": round(sum(usd), 4)},
            "minutes": {
                "median": round(statistics.median(minutes), 4), "total": round(sum(minutes), 4),
            },
        }  # fmt: skip


    def _plugin_version(rec: dict) -> str:
        """The plugin version a change ran on, from its `Sdlc-Runtime` `plugin=` (split on `,` as
        `_underneath_side()` splits it): the one version, `mixed` with more than one, `unrecorded`
        with none, so no change is counted under a version it only partly ran on."""
        m = rec.get("metrics") or {}
        ran = m.get("runtime") if isinstance(m.get("runtime"), dict) else {}
        found = {v for v in str(ran.get("plugin") or "").split(",") if v}
        return found.pop() if len(found) == 1 else "mixed" if found else "unrecorded"


    def _version_order(version: str) -> tuple:
        """`per_version`'s order within a tier: versions by their numbers (1.9.0 before 1.10.0), then
        `mixed`, then `unrecorded`."""
        if version in ("mixed", "unrecorded"):
            return (1, version == "unrecorded", ())
        parts = re.split(r"[.+-]", version)
        return (0, False, tuple((0, int(p), "") if p.isdigit() else (1, 0, p) for p in parts))


    def _cost(home: Path, changes: list[dict], dropped: list[dict]) -> dict:'''
    s=s.replace('def _cost(home: Path, changes: list[dict], dropped: list[dict]) -> dict:',helpers,1)
    s=s.replace('''    per landed change by tier, over the landed changes with dollars; the waste share''','''    per landed change by tier, over the landed changes with dollars, and by tier and the plugin
        version each ran on (`per_version`, `_plugin_version()`); the waste share''')
    open(p,'w').write(s)
    EOF
    grep -n "^import re\|^import statistics" scripts/retro.py; sed -n 935,945p scripts/retro.py
Exit: 0
Output:
    29:import re
    30:import statistics
        parts = re.split(r"[.+-]", version)
        return (0, False, tuple((0, int(p), "") if p.isdigit() else (1, 0, p) for p in parts))


    def _cost(home: Path, changes: list[dict], dropped: list[dict]) -> dict:
        """The Cost pillar's figures (174 R7–R9), from each closed change's own commit and each
        dropped change's tip, through `factory_records.spend_rows()` alone: dollars and agent-minutes
        per landed change by tier, over the landed changes with dollars, and by tier and the plugin
        version each ran on (`per_version`, `_plugin_version()`); the waste share and its parts,
        over the changes (landed and dropped) with dollars and no row from before purposes; spend by
        role and model, every run; the rows with no dollars (`unknown`) and with no purpose

### Call 14

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''        if cost["per_change"]
            else "No landed change reported dollars."
        )
        w = cost["waste"]'''
    new='''        if cost["per_change"]
            else "No landed change reported dollars."
        )
        versions = cost.get("per_version") or {}  # a report from before 342 has none
        recorded = any(v != "unrecorded" for vs in versions.values() for v in vs)
        by_version = (
            "By plugin version:\\n\\n" + _table(
                ["Tier", "Plugin", "Changes", "Median dollars", "Total dollars"],
                [[t, v, r["n"], r["usd"]["median"], r["usd"]["total"]]
                 for t, vs in sorted(versions.items()) for v, r in vs.items()],
            )
            if recorded
            else "No landed change with dollars recorded its plugin version."
        )  # fmt: skip
        w = cost["waste"]'''
    assert old in s
    s=s.replace(old,new)
    old2='''    return "\\n\\n".join([tiers, waste, split("role", cost["by_role"]),'''
    assert old2 in s
    s=s.replace(old2,'''    return "\\n\\n".join([tiers, by_version, waste, split("role", cost["by_role"]),''')
    s=s.replace('''    """`## Cost`: dollars and agent-minutes per landed change by tier, the waste share with its
        parts, and spend by role and by model, each with its `n`."""''','''    """`## Cost`: dollars and agent-minutes per landed change by tier, then dollars by tier and
        plugin version (or a line when no change recorded one), the waste share with its parts, and
        spend by role and by model, each with its `n`."""''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "plugin_version" 2>&1 | tail -3
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 309 deselected in 12.97s

### Call 15

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    old='''    by_version = (
            "By plugin version:\\n\\n" + _table('''
    new='''    by_version = (
            ""
            if not cost["per_change"]
            else "By plugin version:\\n\\n" + _table('''
    assert old in s
    s=s.replace(old,new)
    s=s.replace('''    return "\\n\\n".join([tiers, by_version, waste, split("role", cost["by_role"]),
                             split("model", cost["by_model"])])  # fmt: skip''','''    return "\\n\\n".join(p for p in [tiers, by_version, waste, split("role", cost["by_role"]),
                                        split("model", cost["by_model"])] if p)  # fmt: skip''')
    open(p,'w').write(s)
    EOF
    grep -n 'by_version, waste' scripts/retro.py; grep -rn "per_change" tests/*.py | grep -v test_retro | head
Exit: 0
Output:
    2504:    return "\n\n".join(p for p in [tiers, by_version, waste, split("role", cost["by_role"]),

### Call 16

Command:
    uv run --group dev pytest -q -n auto tests/test_retro.py tests/test_feature_map.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 22%]
    ........................................................................ [ 44%]
    ........................................................................ [ 67%]
    ........................................................................ [ 89%]
    .................................                                        [100%]
    321 passed in 179.52s (0:02:59)

### Call 17

Command:
    grep -n "by_role\|waste\b\|\`cost\`" docs/FEATURES.md docs/PROCESS.md | head
Exit: 0
Output:
    docs/FEATURES.md:138:- **`cost`**: could it be simpler, reuse more, or cost less to run. Specified: `guide/review.md`. Depends on: `finding`.

### Call 18

Command:
    sed -n 1688,1700p docs/REFERENCE.md
Exit: 0
Output:
    `by_model` split every run's dollars and minutes; `unknown` counts the rows with no dollars and
    `untagged` the rows with no purpose. A change with no dollars is in no figure, never a $0: `cost`
    and `waste` each carry `coverage` and `missing_because`, under `built by hand`, `no agent runs
    recorded`, `no cost reported`, and, for `waste`, `runs recorded before purposes`. `changes`, each
    change's own figures, is printed only with `--metrics`. The report's *Coverage* lines say how far
    `cost per landed change` and `waste share` rest, and its *Cost* section shows the figures.

    Its `pipeline` is where the factory's pipeline spends time and takes risks, read from the records
    each factory run left in its change's own commit (the gate records `build/round-<N>.gate.md` and
    `build/land-<n>.gate.md`, `runs/step.md`, `runs/land-step.md`, `runs/land-train.md`,
    `runs/land-times.jsonl`, `runs/ejections.jsonl`, `build/land-accept.md` and `conflicts.md`) and
    from its `Sdlc-Landed`. `factory` and `by_hand` are as in `autonomy`; a change built by hand is in
    no other figure. Every figure carries `n`, and a rate, share, median or percentile is null when

### Call 19

Command:
    uv run --group dev ruff check scripts/retro.py tests/test_retro.py && uv run --group dev ruff format --check scripts/retro.py tests/test_retro.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 20

Command:
    grep -ln "REFERENCE.md" tests/*.py | tr '\n' ' '
Exit: 0
Output:
    tests/test_config_resolution.py tests/test_defaults.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_feature_map.py tests/test_findings.py tests/test_holding.py tests/test_host_cases.py tests/test_modules.py tests/test_ni

### Call 21

Command:
    uv run --group dev pytest -q -n auto tests/test_defaults.py tests/test_factory_docs.py tests/test_modules.py tests/test_nothing_local.py tests/test_skills.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 26%]
    ........................................................................ [ 34%]
    ........................................................................ [ 43%]
    ........................................................................ [ 52%]
    ........................................................................ [ 61%]
    ........................................................................ [ 69%]
    ........................................................................ [ 78%]
    ........................................................................ [ 87%]
    ........................................................................ [ 96%]
    .................................                                        [100%]
    825 passed in 13.68s

## Run 2

Session: e147a6ac-fa85-4d2c-8abb-2f072c88a7ba
Task: fix

### Call 1

Command:
    grep -v "^\.\+\s*\[" .sdlc/work/342-cost-by-plugin-version/build/round-1.gate.md | tail -60
Exit: 0
Output:
        E             "coverage": "none: no transcripts for this repo",
        E             "trailers": [
        E               "Sdlc-Mode: manual",
        E               "Sdlc-Coverage: none: no transcripts for this repo",
        E               "Sdlc-Totals: elapsed=558 required=3 target=4 allowance=1",
        E               "Sdlc-Rework: final=0",
        E               "Sdlc-Happy: intent=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0",
        E               "Sdlc-Lead: lead=0 ready_wait=0 source=git",
        E               "Sdlc-Runtime: plugin=1.14.1"
        E             ]
        E           }
        E         }
        E
        E       assert 1 == 0
        E        +  where 1 = CompletedProcess(args=['uv', 'run', '--quiet', '--script', '<path-to-clone>/.claude/worktrees/...\n      "Sdlc-Lead: lead=0 ready_wait=0 source=git",\n      "Sdlc-Runtime: plugin=1.14.1"\n    ]\n  }\n}\n', stderr='

        tests/test_adoption.py:454: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist
        1 failed, 4761 passed, 61 skipped in 1269.00s (0:21:09)

### Call 2

Command:
    grep -c "" .sdlc/work/342-cost-by-plugin-version/build/round-1.gate.md; grep -n "Attempt\|^## \|Scope\|Command" .sdlc/work/342-cost-by-plugin-version/build/round-1.gate.md | head; sed -n 400,456p tests/test_adoption.py; git config --show-origin --get commit.gpgsign; git config --show-origin --get gpg.program; which gpg
Exit: 0
Output:
        made = _run(root, "new", "plain", "--worktree", path=path)
        assert made.returncode == 0, made.stderr
        tree = root / ".claude" / "worktrees" / "001-plain"
        intent = tree / ".sdlc" / "work" / "001-plain" / "intent.md"
        intent.write_text(
            intent.read_text(encoding="utf-8").replace("impact:\n", "impact: none\n", 1),
            encoding="utf-8",
        )
        synced = _run(tree, "sync", path=path)
        assert synced.returncode == 0, synced.stderr
        assert json.loads(synced.stdout)["nothing to sync"] == "archive.target is none"
        assert _run(tree, "ship", "001", path=path).returncode == 0
        _git(tree, "add", ".sdlc")
        _git(tree, "commit", "-q", "-m", "ship 001")
        closed = _run(root, "close", "001", path=path)
        assert closed.returncode == 0, closed.stdout + closed.stderr
        assert json.loads(closed.stdout)["archive"]["kept_because"] == "archive.target is none"

    file:<home>/.gitconfig	false
    /opt/homebrew/bin/gpg

### Call 3

Command:
    git config --show-origin --list | grep -i "gpg\|sign"; env | grep -i "^GIT_" ; cat round-check.sh 2>/dev/null | head -40; sed -n 1,12p .sdlc/work/342-cost-by-plugin-version/build/round-1.gate.md
Exit: 0
Output:
      if [[ -n "$path" ]]; then
        tests+=("$path")
      fi
    done <<< "$picked"
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" "${tests[@]}"

    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory
    GATE: FAIL

    ## Attempt 1

    Verdict: FAIL
    Command: ./round-check.sh
    Scope: round
    Build: 47d8bc8c4f7570c6
    Exit: 1
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 1276.4
    Waited: 231.8

### Call 4

Command:
    grep -rn "gpg\|\"-S\"\|signing" scripts/*.py | head; ls -la ~/.gitconfig; git log -3 --format='%h %ci %G? %s' main
Exit: 0
Output:
    scripts/board.py:39:`factory_records.seed_drafts()`: a card the page puts in Designing, never a change, and never a
    scripts/board.py:664:    """A card under Designing whose spec is being drafted (319): at `plan` or `design`, its
    scripts/sdlc.py:6770:BY_STAGE = {"plan": "planned", "design": "designing", "build": "building", "ready": "ready"}
    scripts/sdlc.py:6783:    else by how far it has got: Planned, Designing or Building (a
    scripts/sdlc.py:6786:    Designing, its `stage:` line untouched). The one rule: the board and `status` both call it."""
    scripts/sdlc.py:6796:        return "designing"
    scripts/sdlc.py:12011:    ("planned", "Planned"), ("designing", "Designing"), ("building", "Building"),
    -rw-r--r--@ 1 jafaeldon  staff  493 Dec 12 14:17 <home>/.gitconfig
    207a4a8a 2026-12-12 14:17:31 +0800 U The no-tracker adoption test reads no global git config, so a person's commit signing can't fail it
    6e470b1a 2026-12-12 08:07:07 +0800 N Close 339-tests-pruned-1-14
    35ebb7ac 2026-12-12 07:52:55 +0800 N The slow and drifted tests are pruned again

### Call 5

Command:
    uv run --group dev pytest -q tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 6.14s

