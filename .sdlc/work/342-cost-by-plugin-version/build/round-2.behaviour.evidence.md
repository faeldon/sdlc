# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6206c45c-ffa5-4b0b-bafd-af37068fc6a0
Task: review

### Call 1

Command:
    ls .sdlc/work/342-cost-by-plugin-version .sdlc/work/342-cost-by-plugin-version/reviews .sdlc/work/342-cost-by-plugin-version/reviews/round-1 .sdlc/work/342-cost-by-plugin-version/build; git status --short; git log --oneline -6
Exit: 0
Output:
    round-2.md

    .sdlc/work/342-cost-by-plugin-version/reviews:
    round-1

    .sdlc/work/342-cost-by-plugin-version/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    verified.md
     M docs/REFERENCE.md
     M scripts/retro.py
     M tests/test_retro.py
    ?? .sdlc/work/342-cost-by-plugin-version/
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module
    75ed319b The factory's hold and wait code has its own module
    62449782 File 2026-12-12-1
    fe2f2ed6 File 2026-12-11-17

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/.sdlc/work/342-cost-by-plugin-version && cat intent.md decisions.md build/round-2.gate.md build/round-2.md reviews/round-1/behaviour.md reviews/round-1/verified.md; ls runs; cat checks.md 2>/dev/null
Exit: 1
Output:
    $ S=<tmp>/tmp.C0JXi8VLx1; git -C $S/repo log -1 --format='%h %s' && git -C $S/repo diff --stat

    $ uv run --group dev pytest -q tests/test_retro.py::test_retro_splits_cost_per_change_by_plugin_version tests/test_retro.py::test_the_cost_section_shows_the_split_by_plugin_version
    - KEPT: code: C1: scripts/retro.py:920: `plugin=` is only the plugin version at close, but the docstrings, report label and REFERENCE.md present it as the version each change ran on. Say "the version at close" in all of them, drop the "only
    - KEPT: docs: C2: docs/REFERENCE.md:1682: the `per_version` sentence says it splits by the version each change ran on and never counts a change under a version it only partly ran on. Rewrite it to say version at close, so a change that span

    ## Notes

    - **The claim holds:** `scripts/closing.py:541` passes `sdlc.plugin_version()` alone to `runtime_trailer()`. That function puts at most that one value in `plugin=` (`scripts/metrics.py`). `docs/REFERENCE.md` under *Metrics* also says it is
    - **Overlap:** C1 and C2 cover the same REFERENCE.md sentence, so one edit there satisfies both. C2's suggested wording works for it. C1 also needs the edits in `scripts/retro.py` (the `_plugin_version()`, `_cost()` and `_cost_text()` docst
    - **Intent and open decisions:** the intent's Outcome line, "never under a version it only partly ran on", can't be met from recorded data. `decisions.md` already holds this as open defaults D1 and D2, both assuming split by version at clos
    - **Gate:** `build/round-1.gate.md` shows attempt 1 failing one test (`test_with_no_tracker_a_change_runs_where_gh_doesnt_exist`; 4761 passed, 61 skipped). Attempt 2 is PASS, `./round-check.sh`, scope `round`. I didn't see attempt 2's test
    - **What I ran:** `git status`, `git diff`, `grep`, `sed`, `ls` and `cat` on the change folder and the code. I ran no tests and no gate.
    arbiter.sessions
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md

### Call 3

Command:
    git diff
Exit: 0
Output:
    +    assert "By plugin version at close:\n\n" + head in cost
    +    assert cost.index("| Tier | Changes |") < cost.index(head)
    +    rows = cost.split(head, 1)[1].split("\n\n", 1)[0].splitlines()[2:]
    +    assert [r.split(" | ")[1] for r in rows] == [
    +        "1.10.0", "mixed", "unrecorded", "1.9.0", "1.10.0",
    +    ]  # fmt: skip
    +    assert "| 2 | 1.9.0 | 2 | 2 | 4 |" in rows
    +    (tmp_path / "bare").mkdir()
    +    bare = _repo(tmp_path / "bare")
    +    _close(bare, "001-reopen-drafts", trailers=FACTORY, texts={
    +        ".sdlc/work/001-reopen-drafts/runs/costs.jsonl": _row("s", 1.0, task="build") + "\n",
    +    })  # fmt: skip
    +    text = _part(_report(bare), "Cost")
    +    assert "No landed change with dollars recorded its plugin version at close." in text
    +    assert "| Tier | Plugin" not in text
    +
    +
     # ---------------------------------------------------------------- by way of building (176)

     WAYS = ("factory", "manual", "unknown")

### Call 4

Command:
    cat .sdlc/config.toml; grep -n "def cmd_retro\b\|add_parser(\"retro\"\|\"--metrics\"\|\"--insights\"\|def _evidence\|def cmd_retro(" -A6 scripts/sdlc.py scripts/retro.py | head -90; grep -n "only partly\|ran on\|By plugin version" -r scripts docs README.md skills tests/test_retro.py
Exit: 0
Output:
    scripts/retro.py-5315-    Markdown, or with `insights` each synthesis question and its figures (`retro_insights()`).
    scripts/retro.py-5316-    Writes nothing. It reads nothing outside the repo but, in the plugin's own repo with a host
    scripts/metrics.py:151:What a change ran on, on a line of its own:
    scripts/metrics.py:526:    """What a run's entries ran on, as `runtime` events: one for each distinct Claude Code version
    scripts/metrics.py:926:    the person's stages. `models` names the model each such session ran on, by the same id (the
    scripts/metrics.py:1838:    """What the change ran on as the `Sdlc-Runtime` line: the Claude Code versions and models of
    scripts/closing.py:304:    """The model each factory session ran on, by session id, from the change's `runs/costs.jsonl`
    scripts/retro.py:1627:    """One window's `Sdlc-Runtime` values, each with the changes that ran on it, and how many
    scripts/retro.py:1652:    """What the window's changes ran on against the last window's (`_previous_window()`, None
    scripts/retro.py:2480:        else "By plugin version at close:\n\n" + _table(
    scripts/ci_reading.py:4:remote-tracking ref (`refs/remotes/<release.remote>/<git.base>`), the commit CI ran on. `status`
    scripts/factory_records.py:1231:    """The model each factory session ran on, by session id, from the change's
    docs/REFERENCE.md:901:touched, and the command to run next; a change the factory ran on (its folder holds `runs/`) adds
    docs/REFERENCE.md:1491:`process.underneath` is what the changes ran on, from their `Sdlc-Runtime` (see *Metrics*), for
    docs/REFERENCE.md:2064:What the change ran on goes on the line after it, on every `Close` and `Drop` commit:
    docs/REFERENCE.md:2081:`runs/costs.jsonl` rows (`,`-joined when it ran on several), `unknown` for a run that recorded
    skills/release/SKILL.md:82:it ran on, beside `claude`, the one installed now), or that they never have. With two or more runs
    docs/FEATURES.md:189:- **`Sdlc-Runtime`**: the Claude Code versions, models and plugin version the change ran on. Specified: `scripts/metrics.py`. Depends on: `change`.
    tests/test_retro.py:4415:    assert "By plugin version at close:\n\n" + head in cost
    skills/dashboard/SKILL.md:14:questions, undone notes, findings and the command to run next; one the factory ran on adds its

### Call 5

Command:
    S=$(mktemp -d); mkdir $S/tools $S/base; W=<path-to-clone>/.claude/worktrees/342-cost-by-plugin-version
    cat > $S/tools/nohost.py <<'EOF'
    import re, sys, pathlib
    p = pathlib.Path(sys.argv[1]) / ".sdlc/config.toml"
    t = p.read_text().split("\n[retro]")[0]
    t = t.replace('target = "github"', 'target = "none"')
    p.write_text(t + "\n")
    EOF
    cat > $S/tools/cmp.py <<'EOF'
    import json, sys
    s = sys.argv[1]; w = sys.argv[2]
    a = json.load(open(f"{s}/{w}-old.json"))["cost"]; b = json.load(open(f"{s}/{w}-new.json"))["cost"]
    pv = b.pop("per_version")
    print("other cost keys equal:", a == b)
    print("per_change", {t: (g["n"], g["usd"]["median"]) for t, g in b["per_change"].items()})
    for t, vs in pv.items():
        print("tier", t, {v: (g["n"], g["usd"]["median"], g["usd"]["total"]) for v, g in vs.items()})
        for k in ("usd", "minutes"):
            print("  sums", k, round(sum(g[k]["total"] for g in vs.values()), 3), round(b["per_change"][t][k]["total"], 3))
        print("  n", sum(g["n"] for g in vs.values()), b["per_change"][t]["n"])
    EOF
    git clone -q $W $S/repo && cp -R $S/repo/scripts $S/repo/templates $S/repo/defaults $S/repo/guide $S/repo/.claude-plugin $S/base/ && git -C $W diff > $S/fix.diff && git -C $S/repo apply $S/fix.diff && echo "$S"; git -C $S/repo log --all --grep='^Retrospective 2026-12-1' --format='%h %s'
Exit: 0
Output:
    <tmp>/tmp.8LZbFHu8xG
    6fb91754 Retrospective 2026-12-11

### Call 6

Command:
    S=<tmp>/tmp.8LZbFHu8xG; python3 -I $S/tools/nohost.py $S/repo && git -C $S/repo checkout -q 6fb91754^ -- 2>/dev/null; git -C $S/repo log -1 --format='%h %s'; git -C $S/repo status --short
Exit: 0
Output:
    6e470b1a Close 339-tests-pruned-1-14
     M .sdlc/config.toml
     M docs/REFERENCE.md
     M scripts/retro.py
     M tests/test_retro.py

### Call 7

Command:
    S=<tmp>/tmp.8LZbFHu8xG; cd $S/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/scripts/sdlc.py retro --metrics > $S/now-new.json
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version

### Call 8

Command:
    S=<tmp>/tmp.8LZbFHu8xG; cd $S/repo && uv run --quiet --script $S/base/scripts/sdlc.py retro --metrics > $S/now-old.json
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version

### Call 9

Command:
    S=<tmp>/tmp.8LZbFHu8xG; python3 -I $S/tools/cmp.py $S now
Exit: 0
Output:
    other cost keys equal: True
    per_change {'2': (4, 11.0129)}
    tier 2 {'1.14.1': (4, 11.0129, 46.6552)}
      sums usd 46.655 46.655
      sums minutes 142.917 142.917
      n 4 4

### Call 10

Command:
    S=<tmp>/tmp.8LZbFHu8xG; cd $S/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/scripts/sdlc.py retro --report > $S/report.md
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version

### Call 11

Command:
    S=<tmp>/tmp.8LZbFHu8xG; grep -n -A24 '^## Cost' $S/report.md
Exit: 0
Output:
    193-
    194-By plugin version at close:
    195-
    196-| Tier | Plugin at close | Changes | Median dollars | Total dollars |
    197-|---|---|---|---|---|
    198-| 2 | 1.14.1 | 4 | 11.0129 | 46.6552 |
    199-
    200-Waste share: 0.1 of the dollars ($4.804 of $46.6552), 0.19 of the minutes, over 4 changes; by part: spec $8.0248 (5 runs), build $33.2712 (32 runs), rework $3.9167 (11 runs), mend $0.8872 (3 runs), land $0.5552 (2 runs).
    201-
    202-By role:
    203-
    204-| Role | Runs | Dollars | Minutes | Changes |
    205-|---|---|---|---|---|
    206-| approver | 4 | 1.1937 | 2.1887 | 4 |
    207-| arbiter | 2 | 0.5888 | 0.829 | 2 |
    208-| behaviour | 9 | 2.5612 | 16.5997 | 4 |
    209-| builder | 12 | 28.3311 | 82.5873 | 4 |
    210-| code | 6 | 1.856 | 4.7724 | 4 |
    211-| docs | 6 | 1.303 | 1.9773 | 4 |
    212-| security | 3 | 0.9349 | 1.1127 | 2 |

### Call 12

Command:
    S=<tmp>/tmp.8LZbFHu8xG; git clone -q $S/repo $S/past && git -C $S/past checkout -q 6fb91754^ && python3 -I $S/tools/nohost.py $S/past && git -C $S/past log -1 --format='%h %s'
Exit: 0
Output:
    b31696f4 Close 335-change-folder-paths-ignored

### Call 13

Command:
    S=<tmp>/tmp.8LZbFHu8xG; cd $S/past && uv run --quiet --script <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/scripts/sdlc.py retro --metrics > $S/past-new.json
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version

### Call 14

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_retro_splits_cost_per_change_by_plugin_version tests/test_retro.py::test_the_cost_section_shows_the_split_by_plugin_version
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 24.81s

### Call 15

Command:
    S=<tmp>/tmp.8LZbFHu8xG; cd $S/past && uv run --quiet --script $S/base/scripts/sdlc.py retro --metrics > $S/past-old.json
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version

### Call 16

Command:
    S=<tmp>/tmp.8LZbFHu8xG; python3 -I $S/tools/cmp.py $S past
Exit: 0
Output:
    other cost keys equal: True
    per_change {'2': (4, 11.0129)}
    tier 2 {'1.14.1': (4, 11.0129, 46.6552)}
      sums usd 46.655 46.655
      sums minutes 142.917 142.917
      n 4 4

### Call 17

Command:
    S=<tmp>/tmp.8LZbFHu8xG; git -C $S/past checkout -q -f -B main 6fb91754^ && python3 -I $S/tools/nohost.py $S/past && git -C $S/past log -1 --format='%h %s %D' main
Exit: 0
Output:
    b31696f4 Close 335-change-folder-paths-ignored HEAD -> main

### Call 18

Command:
    S=<tmp>/tmp.8LZbFHu8xG; cd $S/past && uv run --quiet --script <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/scripts/sdlc.py retro --metrics > $S/past-new.json
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version

### Call 19

Command:
    S=<tmp>/tmp.8LZbFHu8xG; cd $S/past && uv run --quiet --script $S/base/scripts/sdlc.py retro --metrics > $S/past-old.json
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version

### Call 20

Command:
    S=<tmp>/tmp.8LZbFHu8xG; python3 -I $S/tools/cmp.py $S past
Exit: 0
Output:
    other cost keys equal: True
    per_change {'1': (22, 4.6421), '2': (24, 9.7002)}
    tier 1 {'1.13.0': (21, 4.708, 109.8514), '1.14.1': (1, 2.4109, 2.4109)}
      sums usd 112.262 112.262
      sums minutes 575.439 575.439
      n 22 22
    tier 2 {'1.13.0': (21, 10.9275, 296.5088), '1.14.0': (2, 8.3205, 16.641), '1.14.1': (1, 7.3672, 7.3672)}
      sums usd 320.517 320.517
      sums minutes 1710.892 1710.892
      n 24 24

