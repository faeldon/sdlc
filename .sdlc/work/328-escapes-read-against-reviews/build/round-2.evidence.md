# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 840de7c3-2487-4873-8f76-2fc83169dfd2
Task: rework

### Call 1

Command:
    mkdir -p /tmp/sdlc328/tools && cd /tmp/sdlc328 && git clone -q --shared <path-to-clone> repo && cd repo && git checkout -q -B main 53830318^ && cat > ../tools/per.py <<'EOF'
    import importlib.util, json, sys
    from pathlib import Path
    home = Path("/tmp/sdlc328/repo")
    spec = importlib.util.spec_from_file_location("sdlc", home / "scripts/sdlc.py")
    sdlc = importlib.util.module_from_spec(spec); sys.modules["sdlc"] = sdlc; spec.loader.exec_module(sdlc)
    retro = sdlc.retro
    cfg = sdlc.load_config(home)[0]
    allc = sdlc.closed_changes(home, None, cfg["git"]["base"])
    bugs = []
    for rec in allc:
        for bid, f in ((rec.get("metrics") or {}).get("fixes") or {}).items():
            bugs.append({"id": bid, "by": str(f.get("introduced_by") or ""), "reported": str(f.get("reported") or "")})
    for b in sdlc.bug_entries(home, sdlc.severities(home, cfg))[0]:
        bugs.append({"id": b["id"], "by": str(b["introduced_by"] or ""), "reported": str(b["reported"] or "")})
    out = []
    for rec in allc:
        esc = [b for b in bugs if b["by"] and b["by"] != "unknown" and sdlc.names_change(rec["name"], b["by"])]
        out.append({"name": rec["name"], "close": rec["close_date"], "way": retro._way(rec),
                    "runtime": (rec.get("metrics") or {}).get("runtime"), "escapes": [b["reported"] for b in esc]})
    json.dump(out, open("/tmp/sdlc328/per.json", "w"), default=str)
    EOF
    uv run --quiet --with python-frontmatter --with tomli-w python -I ../tools/per.py && cd .. && python3 -c "
    import json,datetime as dt
    from collections import defaultdict
    end=dt.date(2026,12,7)
    d=[r for r in json.load(open('per.json')) if r['way']=='factory']
    def v(r): return (r['runtime'] or {}).get('plugin','unrecorded')
    for k in (3,7,15):
      agg=defaultdict(lambda:[0,0])
      for r in d:
        cl=dt.date.fromisoformat(r['close'])
        if (end-cl).days<k: continue
        a=agg[v(r)]; a[0]+=1; a[1]+=sum(1 for rep in r['escapes'] if rep and (dt.date.fromisoformat(rep)-cl).days<=k)
      print(k,{x:(y[1],y[0],round(y[1]/y[0],2)) for x,y in sorted(agg.items())})
    c=[(end-dt.date.fromisoformat(r['close'])).days for r in d if v(r)=='1.12.0']
    print('1.12 exposure days', sorted(c))
    # 1.12 escapes by days after close
    for r in d:
      if v(r)=='1.12.0' and r['escapes']: print(r['name'],r['close'],r['escapes'])
    "
Exit: 0
Output:
    3 {'1.10.0': (2, 36, 0.06), '1.11.0': (1, 26, 0.04), '1.12.0': (7, 36, 0.19), 'unrecorded': (8, 83, 0.1)}
    7 {'1.10.0': (2, 36, 0.06), '1.11.0': (1, 26, 0.04), '1.12.0': (0, 2, 0.0), 'unrecorded': (8, 83, 0.1)}
    15 {'1.10.0': (2, 36, 0.06), '1.11.0': (4, 26, 0.15), 'unrecorded': (8, 83, 0.1)}
    1.12 exposure days [0, 0, 0, 1, 1, 1, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 5, 11, 14]
    237-share-the-machine 2026-12-02 ['2026-12-04']
    244-evidence-from-transcript 2026-12-04 ['2026-12-04', '2026-12-04', '2026-12-04']
    249-cited-part-of-a-command 2026-12-04 ['2026-12-04', '2026-12-04', '2026-12-04']
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 2

Command:
    grep -n "Retro: report the escape rate" -A3 .sdlc/work/328-escapes-read-against-reviews/notes.md; grep -n "fourfold\|not by version\|0.10–0.13\|aged alike" .sdlc/work/328-escapes-read-against-reviews/notes.md
Exit: 0
Output:
    177:- [ ] Retro: report the escape rate by the window the introducing change closed in, beside the
    178-      window the bug was reported in, and how many escapes came from changes older than the window.
    179-      The 0.39 counted 13 escapes from changes closed before it, and read as a fourfold rise.
    180-- [ ] Retro: count a finding "on an escape's paths" only when it names the bug or its rule, not
    179:      The 0.39 counted 13 escapes from changes closed before it, and read as a fourfold rise.

### Call 3

Command:
    awk 'length > 100 && !/^\|/ {print FILENAME": "FNR": "length}' .sdlc/REVIEW.md .sdlc/work/328-escapes-read-against-reviews/notes.md; sed -n 66,82p .sdlc/REVIEW.md
Exit: 0
Output:
    .sdlc/REVIEW.md: 64: 101
    .sdlc/work/328-escapes-read-against-reviews/notes.md: 83: 116
    - **A doc's claim the change made false.** A sentence in `AGENTS.md`, `docs/REFERENCE.md`,
      `docs/CONTRIBUTING.md` or a README that names the function, the command or the rule this diff
      changed, and still says what it did before. Grep the docs for each name the diff touches.
    - **A reader of what an agent writes, built for one shape.** Code in `plugins/factory/scripts/`
      (`evidence.py`, `factory.py`, `landing.py`) that judges or parses an agent's reply (the evidence
      check's citations, an approver's `- RECOVER:` and `- ESCALATED:` lines, a spec draft's split)
      matches the shape the spec imagined, one line at a time, and an agent writes another: a `;`
      chain or a pipe, a command over several lines, an expected non-zero exit, a line in backticks,
      an item with indented steps, a fence inside notes. The reply is refused, so the run spends its
      one mend and stops, or the part is dropped without a word. Look for tests built from real replies
      in several shapes, not one, and for each refusal saying how to fix the reply in one try. A fault
      the mend can't fix stops the run: raise it as a CHANGE, never as a nit. The most frequent escape
      of 2026-11-22 to 2026-12-07: nine, from
      `244-evidence-from-transcript`, `249-cited-part-of-a-command` and three earlier factory changes.
    - **A state an off-path end leaves that no step clears.** A run that ends off its main path (held
      by autopilot, stopped before the approver, escalated then answered, marked failed in a train)
      leaves a stage, a `Needs you` reason or an unticked default that only the main path's next step

### Call 4

Command:
    sed -n 83p .sdlc/work/328-escapes-read-against-reviews/notes.md
Exit: 0
Output:
      neither a CHANGE nor carried (2026-12-04-3), an edge noted as needing no change (2026-12-04-46), and two reviewers

### Call 5

Command:
    sed -n 80,86p .sdlc/work/328-escapes-read-against-reviews/notes.md; rm -rf /tmp/sdlc328
Exit: 0
Output:
    - Nearby and let through: **6**. A builder default confirmed at the landing (2026-12-04-44, the
      same D2), a reviewer's default the person confirmed on an escalation, which guarded the run's
      own code only in part (2026-12-04-23, D8), a nit `recorded` (2026-12-04-9), an optional note
      neither a CHANGE nor carried (2026-12-04-3), an edge noted as needing no change (2026-12-04-46),
      and two reviewers affirming the very claim the bug disproves (2026-12-04-2).
    - None: **10**, three of them rules the spec itself set (2026-12-04-24, -29, -39).
    - Dropped by an arbiter: **0**. The introducers' rounds hold one `- DROPPED:` line (103's C1, a

### Call 6

Command:
    tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF '**A reader of what an agent writes, built for one shape.**' && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF '**A state an off-path end leaves that no step clears.**' && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "**A commit that stages what the change didn't write.**" && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "**Two versions of the plugin's code in one run.**"
Exit: 0
Output:
    (Bash completed with no output)

### Call 7

Command:
    uv run --group dev pytest -q tests/test_defaults.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 52%]
    .................................................................        [100%]
    137 passed in 1.01s

