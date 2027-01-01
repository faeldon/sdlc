# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: faf8ffa0-39e5-4b11-8780-fe72ef9208eb
Task: review

### Call 1

Command:
    cat .sdlc/work/811-query-change-records/spec.md | head -150; ls .sdlc/work/811-query-change-records .sdlc/work/811-query-change-records/build; cat .sdlc/work/811-query-change-records/build/round-*.gate.md | tail -30; git status --short | head
Exit: 0
Stages: 0 0
Output:
    Changed: d85d2919e8b5b6347134be1ec439b4c4d9a74878d3ae846c5c7ce5c0a45357c5
    Build: 036bc24647288e2f
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 437.4s, ended 2027-01-01T03:07:48Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check
     M .sdlc/setup.json
     M docs/CONTRIBUTING.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/retro.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M skills/retro/SKILL.md
     M skills/survey/SKILL.md
     M tests/test_config_resolution.py

### Call 2

Command:
    cat .sdlc/work/811-query-change-records/build/round-2.directed.md | head -30; grep -n "tier" scripts/change_records.py | head -20; grep -n "host" tests/test_change_records.py | head -40; cat .sdlc/work/811-query-change-records/checks.md | head -80
Exit: 0
Stages: 0 0
Output:
    R17: `records` runs a query the model writes, so it stays out of `READ_ONLY` (and so out of
    `ALLOW_RULES`, built from it) and out of every skill; only adding it there could fail this.

    ```sh
    grep -qF 'ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]' scripts/sdlc.py
    grep -qzE 'READ_ONLY = \(([^)]|[[:space:]])*"status"' scripts/sdlc.py
    grep -czE 'READ_ONLY = \(([^)]|[[:space:]])*"records"' scripts/sdlc.py | grep -qx 0
    grep -rhoF 'sdlc.py records' skills plugins/factory/skills | grep -c . | grep -qx 0
    ```

    ## The docs name it

    R18: the reference names the command, its file and the guards key; only a deletion of that text
    could fail it.

    ```sh
    grep -qzE 'sdlc\.py[[:space:]]+records' docs/REFERENCE.md
    grep -qF 'sdlc-records.sqlite' docs/REFERENCE.md
    grep -qF 'retro.guards' docs/REFERENCE.md
    ```

### Call 3

Command:
    grep -n "tier" scripts/retro.py | head -20; grep -n "def test.*\(tier\|host\|null\)" tests/test_change_records.py; SDLC_CPUS=2 uv run --group dev pytest tests/test_change_records.py -q -n 2 2>&1 | tail -5; bash -c 'set -e; grep -qF "records.read_gate_attempts(" scripts/change_records.py; grep -qF "records.parse_costs(" scripts/change_records.py; grep -cF "## Attempt" scripts/change_records.py | grep -qx 0; grep -cF "Verdict:" scripts/change_records.py | grep -qx 0; grep -qF sdlc-records.sqlite docs/REFERENCE.md; grep -qF retro.guards docs/REFERENCE.md; echo ok'
Exit: 0
Output:
    1723:            tier = str(c["rec"]["tier"])
    1724:            per_change.setdefault(tier, []).append(c)
    1725:            per_version.setdefault(tier, {}).setdefault(_plugin_version(c["rec"]), []).append(c)
    1726:    per_change = {tier: _cost_group(group) for tier, group in per_change.items()}
    1728:        tier: {v: _cost_group(vs[v]) for v in sorted(vs, key=_version_order)}
    1729:        for tier, vs in per_version.items()
    1777:                "tier": c["rec"]["tier"],
    1980:    for a change it can't read: one with no `spec.md` is under `missing_because`. Grouped by tier,
    1987:        if str(rec.get("tier")) != "2":
    2008:        rows.append({"name": rec["name"], "source": source, "tier": str(rec.get("tier")),
    2033:        "by_tier": grouped(lambda r: r["tier"]),
    2041:        "changes": [{k: v for k, v in r.items() if k != "tier"} for r in rows],
    2666:    """The `Drop` trailers in range summed by the stage each change reached, and by tier and way of
    447:def test_a_change_with_no_tier_has_a_null_tier(tmp_path: Path, capsys) -> None:
    bringing up nodes...
    bringing up nodes...

    .............................                                            [100%]
    29 passed in 5.31s
    ok

### Call 4

Command:
    sed -n 440,475p tests/test_change_records.py; grep -n "tier" scripts/change_records.py scripts/retro.py | grep -n "str(" | head; grep -n '"tier"' scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    9:scripts/retro.py:1723:            tier = str(c["rec"]["tier"])
    17:scripts/retro.py:1987:        if str(rec.get("tier")) != "2":
    18:scripts/retro.py:2008:        rows.append({"name": rec["name"], "source": source, "tier": str(rec.get("tier")),
    25:scripts/retro.py:2834:        groups.setdefault((str(c["tier"]), _way(c)), []).append(lead["lead"])
    29:scripts/retro.py:3015:    by_tier = lambda rows: {str(t): [c for c in rows if c["tier"] == t]  # noqa: E731
    33:scripts/retro.py:3023:        tiers[str(c["tier"])] += 1
    34:scripts/retro.py:3031:            "tiers": dict(sorted(Counter(str(c["tier"]) for c in changes).items())),
    50:scripts/retro.py:3942:        "tier": None if rec.get("tier") is None else str(rec["tier"]), "way": _way(rec),
    70:scripts/retro.py:6517:        "tiers": dict(Counter(str(c["tier"]) for c in changes)),
    77:scripts/retro.py:7568:    tier = str(rec.get("tier"))
    1723:            tier = str(c["rec"]["tier"])
    1777:                "tier": c["rec"]["tier"],
    1987:        if str(rec.get("tier")) != "2":
    2008:        rows.append({"name": rec["name"], "source": source, "tier": str(rec.get("tier")),
    2033:        "by_tier": grouped(lambda r: r["tier"]),
    2041:        "changes": [{k: v for k, v in r.items() if k != "tier"} for r in rows],
    2834:        groups.setdefault((str(c["tier"]), _way(c)), []).append(lead["lead"])
    2839:            "tier": tier, "way": way, "n": len(leads), "median": statistics.median(leads),
    2882:        [[r["tier"], r["way"], r["n"], _hm(r["median"]), _hm(r["p85"])] for r in lead["groups"]],
    3015:    by_tier = lambda rows: {str(t): [c for c in rows if c["tier"] == t]  # noqa: E731

