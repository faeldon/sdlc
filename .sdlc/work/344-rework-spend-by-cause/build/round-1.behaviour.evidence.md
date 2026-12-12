# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 39611079-9106-4b16-b60f-dc2306fcacb7
Task: review

### Call 1

Command:
    ls -R .sdlc/work/344-rework-spend-by-cause && git log --oneline -8 && git status --short
Exit: 0
Output:
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module
    75ed319b The factory's hold and wait code has its own module
    62449782 File 2026-12-12-1
    fe2f2ed6 File 2026-12-11-17
    493a98b0 Close 337-evidence-cwd-per-call
    0d49e1d7 The evidence check knows where each call ran, and a reask that ran nothing is named
     M docs/REFERENCE.md
     M docs/RETRO-SCORECARD.md
     M scripts/factory_records.py
     M scripts/retro.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/344-rework-spend-by-cause/

### Call 2

Command:
    git diff
Exit: 0
Output:
     `by_model` split every run's dollars and minutes; `unknown` counts the rows with no dollars and
     `untagged` the rows with no purpose. A change with no dollars is in no figure, never a $0: `cost`
     and `waste` each carry `coverage` and `missing_because`, under `built by hand`, `no agent runs
    -recorded`, `no cost reported`, and, for `waste`, `runs recorded before purposes`. `changes`, each
    -change's own figures, is printed only with `--metrics`. The report's *Coverage* lines say how far
    -`cost per landed change` and `waste share` rest, and its *Cost* section shows the figures.
    +recorded`, `no cost reported`, and, for `waste`, `runs recorded before purposes`.
    +`waste.rework_causes` splits the `rework` part by what sent the build back, from the records alone:
    +a `rework` run is shared among the reviewer roles of its round's `- KEPT:` lines in
    +`reviews/round-<N>/verified.md`, by line count (`- DROPPED:` lines never count, and a role no
    +reviewer has is `other`); a later round's `decided` run is wholly `answer` (a ledger answer, the
    +person's or autopilot's) and its `direct` run `direction`; and a later round's `build`, `review`
    +and `arbitrate` runs are shared equally among the `rework`, `decided` and `direct` runs that sent
    +the round before back. What the records can't say is `unattributed`, never dropped. Shares are
    +whole micro-dollars and ten-thousandths of a minute, leftovers to the largest remainders, so they
    +sum to the run. Its `causes` give each cause's `usd`, `minutes`, `runs`, `rounds` (each change's
    +round sent back that gave it a share) and `changes`, over the same changes as `waste`; its `n` is
    +those with a rework run, and a change is measured when none of its rework is `unattributed`, else
    ...
    </persisted-output>

### Call 3

Command:
    cat .sdlc/config.toml; grep -n "def cmd_retro\b" -A90 scripts/retro.py | head -150; grep -n "def _records_at" -A40 scripts/retro.py
Exit: 0
Output:
    886-def _cost_why(c: dict, waste: bool = False) -> str:
    887-    """Why a change's cost (174 R8), or with `waste` its waste (R9), isn't measured: no rows (by
    888-    hand, or a factory run that recorded none), rows from before purposes, or rows with no
    889-    dollars, which are never read as $0."""
    890-    if not c["rows"]:
    891-        factory = (c["rec"].get("metrics") or {}).get("mode") == "factory"
    892-        return "no agent runs recorded" if factory else "built by hand"
    893-    if waste and c["untagged"]:
    894-        return "runs recorded before purposes"
    895-    return "no cost reported"
    896-
    897-
    898-def _sums(rows: list[dict]) -> dict:
    899-    """Rows' dollars (a row with none adds nothing), minutes and count."""
    900-    return {
    901-        "usd": round(sum(r["usd"] or 0 for r in rows), 4),
    902-        "minutes": round(sum(r["minutes"] for r in rows), 4),
    903-        "runs": len(rows),
    904-    }
    905-

### Call 4

Command:
    mktemp -d /tmp/behav344.XXXXXX
Exit: 0
Output:
    /tmp/behav344.V6m8EI

### Call 5

Command:
    git clone -q <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause /tmp/behav344.V6m8EI/repo && git -C /tmp/behav344.V6m8EI/repo checkout -q -B main origin/main && git -C /tmp/behav344.V6m8EI/repo log --oneline -3
Exit: 0
Output:
    ac8072a8 File 2026-12-12-12
    69340d64 File 2026-12-12-11
    31851de9 File 2026-12-12-8, 2026-12-12-9

### Call 6

Command:
    cd /tmp/behav344.V6m8EI/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause/scripts/sdlc.py retro --report > /tmp/behav344.V6m8EI/report.md
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause

### Call 7

Command:
    cd /tmp/behav344.V6m8EI/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause/scripts/sdlc.py retro --insights > /tmp/behav344.V6m8EI/insights.json
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause

### Call 8

Command:
    grep -n -i -E "^## |rework|waste share|Window|closed" /tmp/behav344.V6m8EI/report.md | head -80
Exit: 0
Output:
    82:| Week of | Tiers | Ways | Classes | Closed |
    92:Over the window: agent 12h 48m, the person's response 3h 54m, away 8h 31m, blocked 3h 47m. Agent share of agent, response and away: 0.51.
    109:| Closed per week | – (4) | – (0) | – (0) |
    116:- Round gates, this window: median 367s, 85th percentile 424.6s, over 6; slot wait median 0s, 85th percentile 234.6s, over 6.
    117:- Landing gates, this window: median 343.3s, 85th percentile 419.7s, over 3; slot wait median 0s, 85th percentile 0s, over 3.
    118:- Round check gates, this window: median 367s, 85th percentile 424.6s, over 6; slot wait median 0s, 85th percentile 234.6s, over 6.
    130:## Quality
    148:Rework:
    150:| Declared links | Changes reworked | Links per closed change | Questions |
    172:## Indicators
    428:## Autonomy
    441:## Cost
    447:Waste share: 0.1 of the dollars ($4.804 of $46.6552), 0.19 of the minutes, over 4 changes; by part: spec $8.0248 (5 runs), build $33.2712 (32 runs), rework $3.9167 (11 runs), mend $0.8872 (3 runs), land $0.5552 (2 runs).
    449:Rework by cause: test $1.4801 (2 rounds, 11 runs), answer $1.2214 (2 rounds, 9 runs), code $1.2152 (2 rounds, 11 runs); n 2.
    472:## Spend
    474:4 of the 4 changes closed recorded their tool calls and words; the token and call figures rest on those alone, and comment lines come from every change's diff.
    528:## Simplicity
    541:Retire candidates, unused in 3 measured windows (3 read): skill sdlc:spec, skill sdlc-factory:spec, command sdlc.py:findings, command sdlc.py:groups, command sdlc.py:lookup, command sdlc.py:mark-spec, command sdlc.py:next, command facto
    545:The surface's growth by release: no release in the window.
    547:## Hosts

### Call 9

Command:
    python3 -I -c "
    import json
    d = json.load(open('/tmp/behav344.V6m8EI/insights.json'))
    items = d if isinstance(d, list) else d.get('insights', d.get('questions', d))
    for b in items:
        data = b.get('data', {})
        if 'cost' in data:
            w = data['cost']['waste']
            rc = w['rework_causes']
            print(json.dumps({'rework_part': w['parts']['rework'], 'waste_n': w['n'], 'rework_causes': rc}, indent=1))
            print('sum usd', round(sum(c['usd'] for c in rc['causes'].values()), 4))
            print('sum minutes', round(sum(c['minutes'] for c in rc['causes'].values()), 4))
    "
Exit: 0
Output:
       },
       "answer": {
        "usd": 1.2214,
        "minutes": 8.8384,
        "runs": 9,
        "rounds": 2,
        "changes": 2
       }
      },
      "n": 2,
      "coverage": {
       "measured": 2,
       "of": 2,
       "greyed": false
      },
      "missing_because": {}
     }
    }
    sum usd 3.9167
    sum minutes 22.7597

### Call 10

Command:
    grep -n -A40 -E "^def (_repo|_close|_factory|_retro|_row|_drop)\b" tests/test_retro.py | head -200; sed -n 1,40p tests/test_retro.py
Exit: 0
Output:
    import pytest

    ROOT = Path(__file__).resolve().parents[1]


    def _load():
        spec = importlib.util.spec_from_file_location("sdlc_retro", ROOT / "scripts" / "sdlc.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        return mod


    sdlc = _load()

    INTENT = """\
    ---
    id: {id}
    slug: {slug}
    tier: {tier}

### Call 11

Command:
    cat > /tmp/behav344.V6m8EI/mk.py <<'EOF'
    import importlib.util, sys
    from pathlib import Path

    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("t", sys.argv[1])
    t = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(t)
    base = Path(sys.argv[2])
    base.mkdir()
    root = t._repo(base)
    t._factory(root, "001-reopen-drafts", {
        "runs/costs.jsonl": t._row("b", 0.1, "rework", task="rework", round=1) + "\n",
        "reviews/round-1/verified.md": t._verified(
            "- KEPT: code: one", "- KEPT: test: two", "- KEPT: docs: three"),
    }, trailers=t.FACTORY)
    EOF
    cd <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause && uv run --quiet --group dev python /tmp/behav344.V6m8EI/mk.py "$PWD"/tests/test_retro.py /tmp/behav344.V6m8EI/split
Exit: 0
Output:
    (Bash completed with no output)

### Call 12

Command:
    cd /tmp/behav344.V6m8EI/split/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause/scripts/sdlc.py retro > /tmp/behav344.V6m8EI/split.json
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause

### Call 13

Command:
    python3 -I -c "
    import json
    w = json.load(open('/tmp/behav344.V6m8EI/split.json'))['cost']['waste']
    rc = w['rework_causes']['causes']
    print(w['parts']['rework'])
    print(rc)
    print('causes usd sum', round(sum(c['usd'] for c in rc.values()), 4), 'vs rework.usd', w['parts']['rework']['usd'])
    "
Exit: 0
Output:
    {'usd': 0.1, 'minutes': 1.0, 'runs': 1}
    {'code': {'usd': 0.0333, 'minutes': 0.3334, 'runs': 1, 'rounds': 1, 'changes': 1}, 'test': {'usd': 0.0333, 'minutes': 0.3333, 'runs': 1, 'rounds': 1, 'changes': 1}, 'docs': {'usd': 0.0333, 'minutes': 0.3333, 'runs': 1, 'rounds': 1, 'changes
    causes usd sum 0.0999 vs rework.usd 0.1

### Call 14

Command:
    grep -n -E '"usd": round\(sum\(s\["usd"\]|def _rework_causes' scripts/retro.py
Exit: 0
Output:
    907:def _rework_causes(weighed: list[dict]) -> dict:
    921:                "usd": round(sum(s["usd"][cause] for _, s in shares), 4),

### Call 15

Command:
    grep -n -E "^## Cost|^Waste share|^Rework by cause|Coverage, rework by cause" /tmp/behav344.V6m8EI/report.md
Exit: 0
Output:
    52:- Coverage, rework by cause: 2 of 2 changes.
    441:## Cost
    447:Waste share: 0.1 of the dollars ($4.804 of $46.6552), 0.19 of the minutes, over 4 changes; by part: spec $8.0248 (5 runs), build $33.2712 (32 runs), rework $3.9167 (11 runs), mend $0.8872 (3 runs), land $0.5552 (2 runs).
    449:Rework by cause: test $1.4801 (2 rounds, 11 runs), answer $1.2214 (2 rounds, 9 runs), code $1.2152 (2 rounds, 11 runs); n 2.

## Run 2

Session: d669a6b0-3069-42a5-a895-eb139138c79a
Task: mend
Replaced: ebd27f9c70b76165

### Call 1

Command:
    ls -R .sdlc/work/344-rework-spend-by-cause; git log --oneline -8; git status --short
Exit: 0
Output:
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    stopped.md
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module
    75ed319b The factory's hold and wait code has its own module
    62449782 File 2026-12-12-1
    fe2f2ed6 File 2026-12-11-17
    493a98b0 Close 337-evidence-cwd-per-call
    0d49e1d7 The evidence check knows where each call ran, and a reask that ran nothing is named
     M docs/REFERENCE.md
     M docs/RETRO-SCORECARD.md
     M scripts/factory_records.py
     M scripts/retro.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/344-rework-spend-by-cause/

### Call 2

Command:
    git diff; ls .sdlc/work/344-rework-spend-by-cause/checks.md 2>&1
Exit: 1
Output:
    +            _row("d", 0.3, "rework", task="rework", round=1) + "\n",
    +    })  # fmt: skip
    +    _close(root, "004-draft-dates", trailers=FACTORY, texts={
    +        ".sdlc/work/004-draft-dates/runs/costs.jsonl": _row("e", 0.2, task="build", round=1) + "\n",
    +    })  # fmt: skip
    +    _close(root, "005-by-hand")
    +
    +
    +def test_retro_splits_rework_spend_by_cause(tmp_path: Path) -> None:
    +    """344 R7, R12: `cost.waste.rework_causes` gives each cause's dollars, minutes, runs, rounds
    +    and changes, adding up to the rework part, with `n` and coverage over the weighed changes with
    +    a rework run; none with no rework; and retro writes nothing."""
    +    root = _repo(tmp_path)
    +    _rework_window(root)
    +    before = _state(root)
    +    waste = _retro(root)["cost"]["waste"]
    +    assert _state(root) == before
    +    block = waste["rework_causes"]
    +    assert block["causes"] == {
    +        "code": {"us

### Call 3

Command:
    git diff -- scripts/factory_records.py scripts/retro.py
Exit: 0
Output:
    +def _rework_text(block: dict | None) -> str:
    +    """The *Rework by cause* line (344 R9): each cause's dollars, rounds and runs, highest
    +    dollars first, `other` and `unattributed` last, then the block's `n`."""
    +    if not block:
    +        return "Rework by cause: not given."
    +    if not block["causes"]:
    +        return f"Rework by cause: no rework runs; n {block['n']}."
    +    last = ("other", "unattributed")
    +    rank = {c: last.index(c) + 1 if c in last else 0 for c in block["causes"]}
    +    ranked = sorted(block["causes"].items(), key=lambda kv: (rank[kv[0]], -kv[1]["usd"]))
    +    said = ", ".join(f"{c} ${r['usd']} ({r['rounds']} rounds, {r['runs']} runs)"
    +                     for c, r in ranked)  # fmt: skip
    +    return f"Rework by cause: {said}; n {block['n']}."
    +
    +
     WORKAROUND_NAMES = {
         "outside": "Commits outside the loop",
         "hand_record": "Records edited by hand",

### Call 4

Command:
    git diff -- tests/test_retro.py tests/test_modules.py
Exit: 0
Output:
    +        "Rework by cause: code $1.0 (1 rounds, 2 runs), answer $0.6 (1 rounds, 2 runs), "
    +        "test $0.5 (1 rounds, 2 runs), unattributed $0.5 (1 rounds, 1 runs); n 2."
    +    ), paras[at + 1]
    +    assert "- Coverage, rework by cause: 1 of 2 changes; missing: no arbiter record 1." in text
    +
    +
    +def test_the_cost_bundle_carries_rework_causes(tmp_path: Path) -> None:
    +    """344 R10: the Cost pillar's insight bundle carries `cost.waste.rework_causes`."""
    +    root = _repo(tmp_path)
    +    _rework_window(root)
    +    out = sdlc.retro._lean_out(_retro(root), metrics=False)
    +    question = {"pillar": "Cost", "title": "Where is spend wasted?"}
    +    data = sdlc.retro.insight_bundles(out, [question], own=False)[0]["data"]
    +    assert data["cost"]["waste"]["rework_causes"] == out["cost"]["waste"]["rework_causes"]
    +    assert data["cost"]["waste"]["rework_causes"]["causes"]["code"]["usd"] == 1.0
    +
    +
     def test_retro_prints_each_changes_cost_only_with_metrics(tmp_path: Path, capsys) -> None:
         """174 R7: `cost.changes` is each change's own figures, printed only with `--metrics`."""
         root = _repo(tmp_path)

### Call 5

Command:
    cat .sdlc/config.toml; grep -n "def cmd_retro\b" -A90 scripts/retro.py | head -150; grep -n "def _records_at" -A40 scripts/retro.py
Exit: 0
Output:
    886-def _cost_why(c: dict, waste: bool = False) -> str:
    887-    """Why a change's cost (174 R8), or with `waste` its waste (R9), isn't measured: no rows (by
    888-    hand, or a factory run that recorded none), rows from before purposes, or rows with no
    889-    dollars, which are never read as $0."""
    890-    if not c["rows"]:
    891-        factory = (c["rec"].get("metrics") or {}).get("mode") == "factory"
    892-        return "no agent runs recorded" if factory else "built by hand"
    893-    if waste and c["untagged"]:
    894-        return "runs recorded before purposes"
    895-    return "no cost reported"
    896-
    897-
    898-def _sums(rows: list[dict]) -> dict:
    899-    """Rows' dollars (a row with none adds nothing), minutes and count."""
    900-    return {
    901-        "usd": round(sum(r["usd"] or 0 for r in rows), 4),
    902-        "minutes": round(sum(r["minutes"] for r in rows), 4),
    903-        "runs": len(rows),
    904-    }
    905-

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py retro --report
Exit: 0
Output:
    From 2026-12-11 to 2026-12-12: 4 changes closed (tier 2: 4), 0 dropped. 4 of them were measured, and the timed views rest on those alone; 0 weren't.

    ## Scorecard

    Work mix: debt 4 (100%), of 4 classed changes; 0 not classed.

    Time to users: no change in the window was released; 4 not yet released. 0 releases in the window.

    Follow-through on the retrospective of 2026-12-11: 7 of 13 done or dropped (54%), seeds 4 of 9 and milestones 3 of 4; intent titles aren't recorded.

    Outcomes moved: scored by the retrospective's product pass, in the direction doc, not here.

    | Pillar | Role | Figure | Unit | Value | n | Last retrospective | Trend | Note |
    |---|---|---|---|---|---|---|---|---|
    | Speed | headline | Median lead time, factory | minutes | 398.5 | 4 | 176 | unknown |  |
    | Speed | headline | Median lead time, by hand | minutes | — | 0 | 337 | unknown | no manual change in the window |
    | Speed | guardrail | Rework links per closed change | per change | 0 | 4 | 0.04 | unknown |  |
    ...
    </persisted-output>

### Call 7

Command:
    grep -n -i -B3 -A3 "rework by cause\|^Waste share" <home>/.claude/projects/-Users-<user>-projects-personal-sdlc--claude-worktrees-344-rework-spend-by-cause/d669a6b0-3069-42a5-a895-eb139138c79a/tool-results/bqtq28pz2.txt; mktemp -d /tmp/behav344.XXXXXX
Exit: 0
Output:
    49-- Coverage, spend: 4 of 4 changes.
    50-- Coverage, cost per landed change: 4 of 4 changes.
    51-- Coverage, waste share: 4 of 4 changes.
    52:- Coverage, rework by cause: 2 of 2 changes.
    53-- What changed underneath, against the last window: Claude Code 2.1.332 against 2.1.332 (unchanged); models claude-haiku-5-5, claude-opus-5-5, claude-sonnet-5-5, opus, sonnet against claude-opus-5-5, claude-sonnet-5-5, opus, sonnet (chan
    54-- Unmeasured signals: findings caught at ship vs. found later; a test a newer one repeats; a test that passes for the wrong reason; an approver's settled call the person overturned; a factory stop that cleared with nothing changed; a cha
    55-
    --
    444-|---|---|---|---|---|---|
    445-| 2 | 4 | 11.0129 | 46.6552 | 34.5424 | 142.9175 |
    446-
    447:Waste share: 0.1 of the dollars ($4.804 of $46.6552), 0.19 of the minutes, over 4 changes; by part: spec $8.0248 (5 runs), build $33.2712 (32 runs), rework $3.9167 (11 runs), mend $0.8872 (3 runs), land $0.5552 (2 runs).
    448-
    449:Rework by cause: test $1.4801 (2 rounds, 11 runs), answer $1.2214 (2 rounds, 9 runs), code $1.2152 (2 rounds, 11 runs); n 2.
    450-
    451-By role:
    452-
    /tmp/behav344.nYGrhi

### Call 8

Command:
    cat > /tmp/behav344.nYGrhi/sum.py <<'EOF'
    import json, subprocess

    def run(*args):
        cmd = ["uv", "run", "--quiet", "--script", "scripts/sdlc.py", *args]
        return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout

    before = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout
    out = json.loads(run("retro", "--insights"))
    after = subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout
    def find(o):
        if isinstance(o, dict):
            if "rework_causes" in o:
                yield o
            for v in o.values():
                yield from find(v)
        elif isinstance(o, list):
            for v in o:
                yield from find(v)

    waste = next(find(out))
    block, part = waste["rework_causes"], waste["parts"]["rework"]
    print(json.dumps(block, indent=2))
    print("rework part", part)
    for key in ("usd", "minutes"):
        print(key, "causes", round(sum(c[key] for c in block["causes"].values()), 4), "part", part[key])
    print("tree unchanged", before == after)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    python3 /tmp/behav344.nYGrhi/sum.py
Exit: 0
Output:
        "answer": {
          "usd": 1.2214,
          "minutes": 8.8384,
          "runs": 9,
          "rounds": 2,
          "changes": 2
        }
      },
      "n": 2,
      "coverage": {
        "measured": 2,
        "of": 2,
        "greyed": false
      },
      "missing_because": {}
    }
    rework part {'usd': 3.9167, 'minutes': 22.7597, 'runs': 11}
    usd causes 3.9167 part 3.9167
    minutes causes 22.7597 part 22.7597
    tree unchanged True

### Call 10

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py -k "rework or cost or waste or greys_a_thin_headline or row_counts_in_one_part or largest_remainder"
Exit: 0
Output:
    ......................                                                   [100%]
    22 passed, 297 deselected in 62.17s (0:01:02)

### Call 11

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_retro.py::test_an_answer_or_direction_run_counts_wholly_under_its_cause tests/test_retro.py::test_a_later_rounds_review_is_shared_by_the_runs_that_sent_it_back
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.09s

### Call 12

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py
Exit: 0
Output:
    ........................................................................ [ 51%]
    ....................................................................     [100%]
    140 passed in 42.30s

### Call 13

Command:
    cat > /tmp/behav344.nYGrhi/lines.py <<'EOF'
    import subprocess

    cmd = ["uv", "run", "--quiet", "--script", "scripts/sdlc.py", "retro", "--report"]
    text = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    for line in text.splitlines():
        if line.startswith(("Waste share:", "Rework by cause:")) or "rework by cause" in line:
            print(line)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 14

Command:
    python3 /tmp/behav344.nYGrhi/lines.py
Exit: 0
Output:
    - Coverage, rework by cause: 3 of 3 changes.
    Waste share: 0.14 of the dollars ($8.3205 of $60.3103), 0.2 of the minutes, over 6 changes; by part: spec $9.4486 (6 runs), build $41.3828 (44 runs), rework $6.9442 (16 runs), mend $1.3763 (4 runs), land $1.1585 (4 runs).
    Rework by cause: test $4.003 (3 rounds, 16 runs), answer $1.2214 (2 rounds, 9 runs), code $1.2152 (2 rounds, 11 runs), docs $0.5046 (1 rounds, 5 runs); n 3.

### Call 15

Command:
    python3 /tmp/behav344.nYGrhi/sum.py
Exit: 0
Output:
        "answer": {
          "usd": 1.2214,
          "minutes": 8.8384,
          "runs": 9,
          "rounds": 2,
          "changes": 2
        }
      },
      "n": 3,
      "coverage": {
        "measured": 3,
        "of": 3,
        "greyed": false
      },
      "missing_because": {}
    }
    rework part {'usd': 6.9442, 'minutes': 44.7169, 'runs': 16}
    usd causes 6.9442 part 6.9442
    minutes causes 44.7169 part 44.7169
    tree unchanged True

