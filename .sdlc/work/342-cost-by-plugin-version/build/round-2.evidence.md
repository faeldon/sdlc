# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e147a6ac-fa85-4d2c-8abb-2f072c88a7ba
Task: rework

### Call 1

Command:
    cat .sdlc/work/342-cost-by-plugin-version/reviews/round-1/verified.md; cat .sdlc/work/342-cost-by-plugin-version/decisions.md 2>/dev/null; sed -n 535,545p scripts/closing.py
Exit: 0
Output:
    - [ ] D1 (code round 1, default): The intent assumes `Sdlc-Runtime` names the version each change ran on, but it names only the version at close, so its "never under a version it only partly ran on" can't be met from recorded data. Split by
      - OPTION: split by version at close, labelled as such — works on all the history there is and stays Tier 1; a change that spanned a release is credited to the later version
      - OPTION: also record every plugin version a change's runs used, in a later change — meets the intent's outcome; it extends the metrics trailer contract, only helps changes closed afterwards, and needs a per-run record that `runs/costs.js
      - OPTION: hold this change until that record exists — no table that can be misread; the retrospective's question stays unanswered for now
      - WHY: the split still answers most of the seed's question with no new contract, provided the report doesn't claim more than the data holds
    - [ ] D2 (docs round 1, default): The intent says a change that ran on more than one plugin version is counted as `mixed`, never under a version it only partly ran on, but the history records only the version at close. Keep the split by clo
      - OPTION: Keep the split by version at close and document it (recommended) — no change to the trailer's contract, and it works on history already closed. A change that spanned an upgrade is credited to the later version, which can blur th
      - OPTION: Record every version a change ran on, in a follow-up change — meets the intent for changes closed afterwards. It needs a new source for the versions and touches the `Sdlc-Runtime` contract, and older history stays version-at-clo
      - WHY: The intent assumes `plugin=` can name several versions, and `runtime_trailer()` is given only one.
                if errors:
                    summary["errors"] = errors
            # What ran underneath: Claude Code's versions and the models, from the events and the
            # factory roles' rows, and this plugin's version. A failure drops only this line.
            try:
                models = _agent_models(main, branch, folder).values()
                ran = sdlc.metrics.runtime_trailer(events, list(models), sdlc.plugin_version())
            except Exception:
                summary["coverage"] += " runtime=failed"
                ran = None
            spec = _spec_trailer(main, branch, folder, text, tier, summary)

### Call 2

Command:
    grep -n "plugin version\|partly ran\|each ran on\|By plugin" scripts/retro.py tests/test_retro.py docs/REFERENCE.md
Exit: 0
Output:
    scripts/retro.py:921:    """The plugin version a change ran on, from its `Sdlc-Runtime` `plugin=` (split on `,` as
    scripts/retro.py:923:    with none, so no change is counted under a version it only partly ran on."""
    scripts/retro.py:943:    version each ran on (`per_version`, `_plugin_version()`); the waste share and its parts,
    scripts/retro.py:2445:    plugin version (or a line when no change recorded one), the waste share with its parts, and
    scripts/retro.py:2479:        else "By plugin version:\n\n" + _table(
    scripts/retro.py:2485:        else "No landed change with dollars recorded its plugin version."
    tests/test_retro.py:4363:    """Five landed changes with dollars, by the plugin version each ran on: two Tier 2 on 1.9.0
    tests/test_retro.py:4382:    """342: `per_version` gives each tier's plugin versions the shape `per_change` has, over the
    tests/test_retro.py:4417:    assert "No landed change with dollars recorded its plugin version." in text
    docs/REFERENCE.md:494:   `git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"`, from
    docs/REFERENCE.md:523:committed with the rest. It holds the plugin version, the config keys that version knew, a hash
    docs/REFERENCE.md:1682:dollars. `per_version` splits the same changes by tier and then by the plugin version each ran
    docs/REFERENCE.md:1685:only partly ran on. `waste` gives the waste's `usd` and `minutes`, what they are of, their `share` and
    docs/REFERENCE.md:1693:`cost per landed change` and `waste share` rest, and its *Cost* section shows the figures, the split by plugin version as a table after the

### Call 3

Command:
    sed -n 1680,1695p docs/REFERENCE.md; sed -n 918,926p scripts/retro.py; sed -n 2440,2490p scripts/retro.py
Exit: 0
Output:
            if cost["per_change"]
            else "No landed change reported dollars."
        )
        versions = cost.get("per_version") or {}  # a report from before 342 has none
        recorded = any(v != "unrecorded" for vs in versions.values() for v in vs)
        by_version = (
            ""
            if not cost["per_change"]
            else "By plugin version:\n\n" + _table(
                ["Tier", "Plugin", "Changes", "Median dollars", "Total dollars"],
                [[t, v, r["n"], r["usd"]["median"], r["usd"]["total"]]
                 for t, vs in sorted(versions.items()) for v, r in vs.items()],
            )
            if recorded
            else "No landed change with dollars recorded its plugin version."
        )  # fmt: skip
        w = cost["waste"]
        parts = ", ".join(f"{p} ${r['usd']} ({r['runs']} runs)" for p, r in w["parts"].items()
                          if r["runs"])  # fmt: skip
        waste = (

### Call 4

Command:
    sed -n 4360,4420p tests/test_retro.py
Exit: 0
Output:
    def test_the_cost_section_shows_the_split_by_plugin_version(tmp_path: Path) -> None:
        """342: the report's Cost section has the version table after the tier table, sorted by tier
        and then version, or one line when no change recorded its version."""
        root = _repo(tmp_path)
        _versions_window(root)
        cost = _part(_report(root), "Cost")
        assert "| Tier | Plugin | Changes | Median dollars | Total dollars |" in cost
        assert cost.index("| Tier | Changes |") < cost.index("| Tier | Plugin |")
        rows = cost.split("| Tier | Plugin |", 1)[1].split("\n\n", 1)[0].splitlines()[2:]
        assert [r.split(" | ")[1] for r in rows] == ["mixed", "unrecorded", "1.9.0", "1.10.0"]
        assert "| 2 | 1.9.0 | 2 | 2 | 4 |" in rows
        (tmp_path / "bare").mkdir()
        bare = _repo(tmp_path / "bare")
        _close(bare, "001-reopen-drafts", trailers=FACTORY, texts={
            ".sdlc/work/001-reopen-drafts/runs/costs.jsonl": _row("s", 1.0, task="build") + "\n",
        })  # fmt: skip
        text = _part(_report(bare), "Cost")
        assert "No landed change with dollars recorded its plugin version." in text
        assert "| Tier | Plugin |" not in text

### Call 5

Command:
    python3 - <<'EOF'
    p='tests/test_retro.py'
    s=open(p).read()
    rep=[('''    """Five landed changes with dollars, by the plugin version each ran on: two Tier 2 on 1.9.0
        (1.00 and 3.00), one Tier 2 on 1.10.0 (2.00), one Tier 1 on 1.9.0 and 1.10.0 (0.50), and one
        Tier 1 that recorded none (0.25); and one Tier 1 on 1.10.0 with no dollars, in no group."""''',
    '''    """Six landed changes with dollars, by the plugin version each closed with: two Tier 2 on
        1.9.0 (1.00 and 3.00), one Tier 2 on 1.10.0 (2.00), one Tier 1 whose line names 1.9.0 and
        1.10.0 (0.50; close never writes one, but a line edited by hand can), one Tier 1 that recorded
        none (0.25), and one Tier 1 on 1.10.0 (0.75), beside `mixed` and `unrecorded` in its tier;
        and one Tier 1 on 1.10.0 with no dollars, in no group."""'''),
    ('''    costed("006-draft-colours", None, "plugin=1.10.0", 1)
    ''','''    costed("006-draft-colours", None, "plugin=1.10.0", 1)
        costed("007-draft-fonts", 0.75, "plugin=1.10.0", 1)
    '''),
    ('''    """342: `per_version` gives each tier's plugin versions the shape `per_change` has, over the
        landed changes with dollars; a change on two versions is `mixed`, one with none
        `unrecorded`; and `per_change` keeps its values."""''',
    '''    """342: `per_version` gives each tier's plugin versions at close the shape `per_change` has,
        over the landed changes with dollars, numbered versions first, then `mixed` (a line naming
        two) and `unrecorded` (none); and `per_change` keeps its values."""'''),
    ('''        "1": {"mixed": group(1, 0.5, 0.5), "unrecorded": group(1, 0.25, 0.25)},
        }
        assert cost["per_change"] == {"2": group(3, 2.0, 6.0), "1": group(2, 0.375, 0.75)}''',
    '''        "1": {
                "1.10.0": group(1, 0.75, 0.75), "mixed": group(1, 0.5, 0.5),
                "unrecorded": group(1, 0.25, 0.25),
            },
        }  # fmt: skip
        assert list(cost["per_version"]["1"]) == ["1.10.0", "mixed", "unrecorded"]
        assert cost["per_change"] == {"2": group(3, 2.0, 6.0), "1": group(3, 0.5, 1.5)}'''),
    ('''    """342: the report's Cost section has the version table after the tier table, sorted by tier
        and then version, or one line when no change recorded its version."""''',
    '''    """342: the report's Cost section has the table by plugin version at close after the tier
        table, sorted by tier and then version, numbered versions before `mixed` and `unrecorded`, or
        one line when no change recorded its version."""'''),
    ('''    assert "| Tier | Plugin | Changes | Median dollars | Total dollars |" in cost
        assert cost.index("| Tier | Changes |") < cost.index("| Tier | Plugin |")
        rows = cost.split("| Tier | Plugin |", 1)[1].split("\\n\\n", 1)[0].splitlines()[2:]
        assert [r.split(" | ")[1] for r in rows] == ["mixed", "unrecorded", "1.9.0", "1.10.0"]''',
    '''    head = "| Tier | Plugin at close | Changes | Median dollars | Total dollars |"
        assert "By plugin version at close:\\n\\n" + head in cost
        assert cost.index("| Tier | Changes |") < cost.index(head)
        rows = cost.split(head, 1)[1].split("\\n\\n", 1)[0].splitlines()[2:]
        assert [r.split(" | ")[1] for r in rows] == [
            "1.10.0", "mixed", "unrecorded", "1.9.0", "1.10.0",
        ]  # fmt: skip'''),
    ('''    assert "No landed change with dollars recorded its plugin version." in text
        assert "| Tier | Plugin |" not in text''',
    '''    assert "No landed change with dollars recorded its plugin version at close." in text
        assert "| Tier | Plugin" not in text'''),
    ]
    for a,b in rep:
        assert a in s, a[:60]
        s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k plugin_version 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_the_cost_section_shows_the_split_by_plugin_version
    1 failed, 1 passed, 309 deselected in 26.32s

### Call 6

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    rep=[('''    """The plugin version a change ran on, from its `Sdlc-Runtime` `plugin=` (split on `,` as
        `_underneath_side()` splits it): the one version, `mixed` with more than one, `unrecorded`
        with none, so no change is counted under a version it only partly ran on."""''',
    '''    """The plugin version a change was closed with, its `Sdlc-Runtime` `plugin=` (split on `,` as
        `_underneath_side()` splits it): the version at close alone, so a change that spanned an
        upgrade counts under the later one. One value is the version, more than one (a line close
        doesn't write) `mixed`, and none `unrecorded`."""'''),
    ('''    per landed change by tier, over the landed changes with dollars, and by tier and the plugin
        version each ran on (`per_version`, `_plugin_version()`); the waste share''',
    '''    per landed change by tier, over the landed changes with dollars, and by tier and the plugin
        version each was closed with (`per_version`, `_plugin_version()`); the waste share'''),
    ('''then dollars by tier and
        plugin version (or a line when no change recorded one)''',
    '''then dollars by tier and
        plugin version at close (or a line when no change recorded one)'''),
    ('''        else "By plugin version:\\n\\n" + _table(
                ["Tier", "Plugin", "Changes", "Median dollars", "Total dollars"],''',
    '''        else "By plugin version at close:\\n\\n" + _table(
                ["Tier", "Plugin at close", "Changes", "Median dollars", "Total dollars"],'''),
    ('''        else "No landed change with dollars recorded its plugin version."''',
    '''        else "No landed change with dollars recorded its plugin version at close."'''),
    ]
    for a,b in rep:
        assert a in s, a[:60]
        s=s.replace(a,b)
    open(p,'w').write(s)

    p='docs/REFERENCE.md'
    s=open(p).read()
    a='''dollars. `per_version` splits the same changes by tier and then by the plugin version each ran
    on, its `Sdlc-Runtime` `plugin=`, each group in `per_change`'s shape: a change that ran on more
    than one version is `mixed`, and one that recorded none `unrecorded`, never under a version it
    only partly ran on. `waste` gives the waste's `usd` and `minutes`, what they are of, their `share` and
    `minutes_share`'''
    b='''dollars. `per_version` splits the same changes by tier and then by the plugin version each was
    closed with, its `Sdlc-Runtime` `plugin=` (see *Metrics*), each group in `per_change`'s shape.
    That is the version at close alone, so a change that spanned an upgrade counts under the later
    one. A line naming more than one version, which close doesn't write, is `mixed`, and a change
    that recorded none is `unrecorded`. `waste` gives the waste's `usd` and `minutes`, what they are
    of, their `share` and `minutes_share`'''
    assert a in s
    s=s.replace(a,b)
    a='''`cost per landed change` and `waste share` rest, and its *Cost* section shows the figures, the split by plugin version as a table after the
    tier's, or a line when no change recorded its version.'''
    b='''`cost per landed change` and `waste share` rest, and its *Cost* section shows the figures, the
    split by plugin version at close as a table after the tier's, or a line when no change recorded
    its version.'''
    assert a in s
    s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    sed -n 1678,1698p docs/REFERENCE.md | awk '{print length": "$0}' | sort -rn | head -3
Exit: 0
Output:
    114: of, their `share` and `minutes_share` (null with nothing to divide by), `n`, and every part's `usd`, `minutes` and
    97: recorded`, `no cost reported`, and, for `waste`, `runs recorded before purposes`. `changes`, each
    97: Its `pipeline` is where the factory's pipeline spends time and takes risks, read from the records

### Call 7

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    a='''that recorded none is `unrecorded`. `waste` gives the waste's `usd` and `minutes`, what they are
    of, their `share` and `minutes_share` (null with nothing to divide by), `n`, and every part's `usd`, `minutes` and
    `runs`, over'''
    b='''that recorded none is `unrecorded`. `waste` gives the waste's `usd` and `minutes`, what they are
    of, their `share` and `minutes_share` (null with nothing to divide by), `n`, and every part's
    `usd`, `minutes` and `runs`, over'''
    assert a in s
    s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
    sed -n 1678,1700p docs/REFERENCE.md
Exit: 0
Output:
    `n`, and the median and total of `usd` and `minutes`, over the landed changes that report
    dollars. `per_version` splits the same changes by tier and then by the plugin version each was
    closed with, its `Sdlc-Runtime` `plugin=` (see *Metrics*), each group in `per_change`'s shape.
    That is the version at close alone, so a change that spanned an upgrade counts under the later
    one. A line naming more than one version, which close doesn't write, is `mixed`, and a change
    that recorded none is `unrecorded`. `waste` gives the waste's `usd` and `minutes`, what they are
    of, their `share` and `minutes_share` (null with nothing to divide by), `n`, and every part's
    `usd`, `minutes` and `runs`, over the changes, landed and dropped, with dollars and no untagged row. `by_role` and
    `by_model` split every run's dollars and minutes; `unknown` counts the rows with no dollars and
    `untagged` the rows with no purpose. A change with no dollars is in no figure, never a $0: `cost`
    and `waste` each carry `coverage` and `missing_because`, under `built by hand`, `no agent runs
    recorded`, `no cost reported`, and, for `waste`, `runs recorded before purposes`. `changes`, each
    change's own figures, is printed only with `--metrics`. The report's *Coverage* lines say how far
    `cost per landed change` and `waste share` rest, and its *Cost* section shows the figures, the
    split by plugin version at close as a table after the tier's, or a line when no change recorded
    its version.

    Its `pipeline` is where the factory's pipeline spends time and takes risks, read from the records
    each factory run left in its change's own commit (the gate records `build/round-<N>.gate.md` and
    `build/land-<n>.gate.md`, `runs/step.md`, `runs/land-step.md`, `runs/land-train.md`,

### Call 8

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "plugin_version or cost or pillar_sections"
Exit: 0
Output:
    ..........                                                               [100%]
    10 passed, 301 deselected in 101.93s (0:01:41)

### Call 9

Command:
    git diff --stat && git diff docs/REFERENCE.md
Exit: 0
Output:
    -`untagged` the rows with no purpose. A change with no dollars is in no figure, never a $0: `cost`
    +dollars. `per_version` splits the same changes by tier and then by the plugin version each was
    +closed with, its `Sdlc-Runtime` `plugin=` (see *Metrics*), each group in `per_change`'s shape.
    +That is the version at close alone, so a change that spanned an upgrade counts under the later
    +one. A line naming more than one version, which close doesn't write, is `mixed`, and a change
    +that recorded none is `unrecorded`. `waste` gives the waste's `usd` and `minutes`, what they are
    +of, their `share` and `minutes_share` (null with nothing to divide by), `n`, and every part's
    +`usd`, `minutes` and `runs`, over the changes, landed and dropped, with dollars and no untagged
    +row. `by_role` and `by_model` split every run's dollars and minutes; `unknown` counts the rows
    +with no dollars and `untagged` the rows with no purpose. A change with no dollars is in no figure, never a $0: `cost`
     and `waste` each carry `coverage` and `missing_because`, under `built by hand`, `no agent runs
     recorded`, `no cost reported`, and, for `waste`, `runs recorded before purposes`. `changes`, each
     change's own figures, is printed only with `--metrics`. The report's *Coverage* lines say how far
    -`cost per landed change` and `waste share` rest, and its *Cost* section shows the figures.
    +`cost per landed change` and `waste share` rest, and its *Cost* section shows the figures, the
    +split by plugin version at close as a table after the tier's, or a line when no change recorded
    +its version.

     Its `pipeline` is where the factory's pipeline spends time and takes risks, read from the records
     each factory run left in its change's own commit (the gate records `build/round-<N>.gate.md` and

### Call 10

Command:
    uv run --group dev ruff check scripts/retro.py tests/test_retro.py && uv run --group dev ruff format --check scripts/retro.py tests/test_retro.py
Exit: 1
Output:
    942 |     dropped change's tip, through `factory_records.spend_rows()` alone: dollars and agent-minutes
    943 |     per landed change by tier, over the landed changes with dollars, and by tier and the plugin
    944 |     version each was closed with (`per_version`, `_plugin_version()`); the waste share and its parts,
        |                                                                                                     ^
    945 |     over the changes (landed and dropped) with dollars and no row from before purposes; spend by
    946 |     role and model, every run; the rows with no dollars (`unknown`) and with no purpose
        |

    E501 Line too long (104 > 100)
        --> scripts/retro.py:2446:101
         |
    2444 | def _cost_text(cost: dict | None) -> str:
    2445 |     """`## Cost`: dollars and agent-minutes per landed change by tier, then dollars by tier and
    2446 |     plugin version at close (or a line when no change recorded one), the waste share with its parts, and
         |                                                                                                     ^^^^
    2447 |     spend by role and by model, each with its `n`."""
    2448 |     if cost is None:
         |

    Found 2 errors.

### Call 11

Command:
    uv run --group dev pytest -q -n auto tests/test_defaults.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 40%]
    ........................................................................ [ 80%]
    ..................................                                       [100%]
    178 passed in 6.68s

### Call 12

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    rep=[('''    version each was closed with (`per_version`, `_plugin_version()`); the waste share and its parts,
        over the changes (landed and dropped) with dollars and no row from before purposes; spend by
        role and model,''','''    version each was closed with (`per_version`, `_plugin_version()`); the waste share and its
        parts, over the changes (landed and dropped) with dollars and no row from before purposes;
        spend by role and model,'''),
    ('''    plugin version at close (or a line when no change recorded one), the waste share with its parts, and
        spend by role and by model, each with its `n`."""''','''    plugin version at close (or a line when no change recorded one), the waste share with its
        parts, and spend by role and by model, each with its `n`."""''')]
    for a,b in rep:
        assert a in s, a[:50]
        s=s.replace(a,b)
    open(p,'w').write(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    uv run --group dev ruff check scripts/retro.py tests/test_retro.py && uv run --group dev ruff format --check scripts/retro.py tests/test_retro.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted
    [This command modified 1 file you've previously read: scripts/retro.py. Call Read before editing.]

### Call 14

Command:
    uv run --group dev pytest -q -n auto tests/test_retro.py -k "plugin_version or cost or pillar_sections"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 30.58s

