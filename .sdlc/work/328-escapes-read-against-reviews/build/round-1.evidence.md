# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 840de7c3-2487-4873-8f76-2fc83169dfd2
Task: build

### Call 1

Command:
    ls .sdlc/work/328-escapes-read-against-reviews && cat .sdlc/work/328-escapes-read-against-reviews/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    `Sdlc-*` trailers. Run nothing that writes: `git log`, `git show` and the read-only `sdlc.py`
    commands only, never `retro` itself, which writes its report.

    Write the reading in `notes.md` as one table (escape id, bug title, introducing change, tier,
    depth, the finding on its paths and its answer) and then the three answers with their counts. Add
    the recurring classes to `.sdlc/REVIEW.md` alone; `guide/review.md` is the plugin's guide for
    every host and stays as it is (an improvement any repo could use is a seed, not this change's
    edit). Ticked items in `notes.md` are what this change did; each unticked one is a recommendation
    for the landing to file.

    Out of scope: changing any reviewer, arbiter or approver prompt, any question rule, or `retro`'s
    figures. Those are what the reading may recommend, each its own change.

    ## Open questions

    - None.
    ?? .sdlc/work/328-escapes-read-against-reviews/
    8b72e366 Retire 2026-12-08-38
    7c247c18 Retire 2026-11-22-44
    8808a7f0 Close 326-landing-step-memo

### Call 2

Command:
    ls .sdlc/work/328-escapes-read-against-reviews/runs; grep -n "def escapes" -A60 scripts/retro.py | head -120; ls .sdlc/retros | tail -5
Exit: 0
Output:
    1868-    if minutes is None:
    1869-        return "—"
    1870-    hours, mins = divmod(round(minutes), 60)
    1871-    return f"{hours}h {mins}m" if hours else f"{mins}m"
    1872-
    1873-
    1874-def _table(head: list[str], rows: list[list]) -> str:
    1875-    """A Markdown table, `—` for a missing value."""
    1876-    cell = lambda v: "—" if v is None else str(int(v) if v == int(v) else v) if isinstance(  # noqa: E731
    1877-        v, float) else str(v)  # fmt: skip
    1878-    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    1879-    return "\n".join([*lines, *("| " + " | ".join(cell(v) for v in r) + " |" for r in rows)])
    1880-
    1881-
    1882-# The spend measures as the report names them.
    2026-11-17.md
    2026-11-18.md
    2026-11-20.md
    2026-11-22.md
    2026-12-07.md

### Call 3

Command:
    cat .sdlc/work/328-escapes-read-against-reviews/runs/step.md; grep -n -i "escape" .sdlc/retros/2026-12-07.md | head -60
Exit: 0
Output:
    ROUND: 1
    LIMIT: 2
    REVIEWERS: code, behaviour
    SINCE: 2026-12-10T07:24:42Z
    DEPTH: light
    33:| Quality | headline | Escape rate | per change | 0.39 | 51 | 0.09 | up |  |
    37:| Autonomy | guardrail | Escape rate, factory | per change | 0.31 | 51 | 0.12 | up |  |
    38:| Autonomy | guardrail | Escape rate, by hand | per change | — | 0 | — | unknown | no manual change in the window |
    46:Quality and Simplicity are guarded by Speed's lead time, and Cost by Quality's escape rate.
    49:- Coverage, escape rate: 51 of 51 changes.
    75:### Quality: The escape rate rose from 0.09 to 0.39 per change. Read that cautiously: Claude Code and the plugin both changed underneath, and part of the rise is old changes getting bugs filed against them. The failure that keeps coming
    79:- Evidence: First, what changed underneath. Claude Code went from 2.1.311/2.1.323 (n 36 runs) to 2.1.323–2.1.332 (n 63), and the plugin from 1.10.0/1.11.0 (n 34) to 1.12.0 (n 51), so neither move can be put down to the process alone. The
    83:### Autonomy: The figures show agents settled most calls themselves, but spurious stops (1.39 per change) cost the most autonomy, and the factory's rising escape rate argues against landing more without a person.
    87:- Evidence: Claude Code (2.1.311 last window, 2.1.323–2.1.332 now, n 51) and the plugin (1.10.0/1.11.0 last window, 1.12.0 now, n 51) both changed this window, so no trend below can be put down to the process alone. All 51 closed changes
    88:- Recommendation: Break the 58 build-stage spurious stops down by cause and remove the most common kind. Leave the landing WAIT as it is, because escapes are rising.
    107:### Tradeoffs: Quality is paying for Autonomy and Speed. Fewer questions and shorter lead times came with about four times the escape rate and ten times the rework. Two things changed underneath this window: Claude Code moved from mostl
    111:- Evidence: Underneath, Claude Code and the plugin version changed (window 51 recorded, previous 34) and the models did not. All 51 changes were factory changes, so there is nothing by hand to compare against (by-hand rows are null: "no
    112:- Recommendation: Before taking away any more questions, match this window's 51 factory changes against the escapes and rework links that point at them. That shows whether the escapes come from the changes that got fewer questions or fr
    172:| Escape rate | 0.31 (51) | – (0) | – (0) |
    190:Escapes:

### Call 4

Command:
    grep -n "def _escapes\|def escape\|Introduced by\|untraced\|def _bugs" scripts/retro.py | head -30
Exit: 0
Output:
    1822:    def escapes(way: str) -> dict:
    3639:    `Introduced by:` names a change: `{change, reworks, days, via}`, the earlier change anywhere in
    4321:    # Each `Introduced by:` value's change in history, worked out once however many bugs name it.

### Call 5

Command:
    sed -n 180,230p .sdlc/retros/2026-12-07.md; sed -n 3620,3700p scripts/retro.py; sed -n 4290,4380p scripts/retro.py
Exit: 0
Output:
            row["bugs"] += 1
            row["escaped"].append(
                {"id": source.get("id"), "title": source.get("title"),
                 "severity": source.get("severity"), "paths": _bug_paths(source.get("paths"))}
            )  # fmt: skip
        for name, row in escapes.items():
            known = [p for b in row["escaped"] for p in b["paths"] or []]
            paths = known if any(b["paths"] is not None for b in row["escaped"]) else None
            seen = review(name)
            marked = [{**f, "on_paths": _on_paths(f["evidence"], paths)} for f in seen["findings"]]
            row["review"] = {**seen, "findings": marked}

        # The escape rate, this window's against the one before: bugs reported in a window and tied
        # to a change, over the changes closed in it, whenever they're fixed. Retired ones never.
        ever_fixed = [
            f
            for rec in history.values()
            for f in ((rec.get("metrics") or {}).get("fixes") or {}).values()
        ]
        attributed = [

### Call 6

Command:
    grep -n "^## \|^### \|escaped\|Introduced" .sdlc/retros/2026-12-07.md | head -60; wc -l .sdlc/retros/2026-12-07.md
Exit: 0
Output:
    14:## Window
    18:## Scorecard
    57:## Insights
    59:### Value: The last retrospective's recommendations mostly did not happen: 1 of 11 seeds and 1 of 5 milestones were done. The work mix leaned heavily to fixes, with almost half the changes being fixes and a quarter adding new capability.
    67:### Speed: Most of a factory change's lead time is spent finished and waiting to land, not being worked on. "Ready and waiting", the time from ready to the landing, is the single biggest lever at 43% of lead time; agents working are only
    75:### Quality: The escape rate rose from 0.09 to 0.39 per change. Read that cautiously: Claude Code and the plugin both changed underneath, and part of the rise is old changes getting bugs filed against them. The failure that keeps coming
    83:### Autonomy: The figures show agents settled most calls themselves, but spurious stops (1.39 per change) cost the most autonomy, and the factory's rising escape rate argues against landing more without a person.
    91:### Cost: About an eighth of the window's spend was waste, mostly rework and mend rounds rather than first builds; the rise in cost per change can't be put down to the process, because Claude Code (2.1.311 to 2.1.323–2.1.332) and the plu
    99:### Simplicity: Nine surface items have gone unused for three windows running and are now due to retire, but six of them belong to the by-hand path, and every change this window went through the factory, so only sdlc.py's groups, lookup
    107:### Tradeoffs: Quality is paying for Autonomy and Speed. Fewer questions and shorter lead times came with about four times the escape rate and ten times the rework. Two things changed underneath this window: Claude Code moved from mostl
    115:## Experience
    123:## Speed
    188:## Quality
    234:## Indicators
    400:## Autonomy
    412:## Cost
    445:## Spend
    535:## Simplicity
    559:## Hosts
         561 .sdlc/retros/2026-12-07.md

### Call 7

Command:
    awk 'NR<4290 && /^def /{l=NR": "$0} END{}; NR==4290{print l}' scripts/retro.py; sed -n 4240,4290p scripts/retro.py; grep -n "^def _review_at\|^def _on_paths\|^def _bug_paths" scripts/retro.py
Exit: 0
Output:
        return ran


    def bugs_retro(home: Path, cfg: dict, since: dict | None, changes: list[dict], today: date) -> dict:
        """What retro counts about bugs in its window: each reported one once, by id and its reported
        date (open in the register, fixed on a `Close` commit's `Sdlc-Fixes:`, retired on a `Retire`
        commit's `Sdlc-Retired:`), the fixed by severity, the retired by reason, the days from report
        to fix, the open ones by age, and the escapes: each introducing change with its tier, and how
        many no one attributed. Each escape and the window's rate (`by_way`) are also given by the
        introducing change's way (`_way()`). Read from the register and history alone."""
        trunk = cfg["git"]["base"]
        start = since["date"] if since else None
        words = sdlc.severities(home, cfg)
        open_bugs = sdlc.bug_entries(home, words)[0]
        fixed = []
        for rec in changes:
            for bug_id, f in ((rec.get("metrics") or {}).get("fixes") or {}).items():
    4530:def _bug_paths(raw: object) -> list[str] | None:
    4540:def _on_paths(evidence: str, paths: list[str] | None) -> bool | None:
    4553:def _review_at(home: Path, name: str, sha: str, counts: dict | None) -> dict:

### Call 8

Command:
    grep -n "bugs_retro(\|^def retro(\|^def _window\|def _since\|def last_retro" scripts/retro.py | head; git log --oneline --first-parent --grep="^Retrospective" -5
Exit: 0
Output:
    1791:    with its `missing_because`; and `escapes`, `bugs_retro()`'s rate by way. A median with `n` 0
    2904:    bugs = bugs_retro(home, cfg, since, changes, today)
    3447:def _window_trailers(home: Path, older: str | None, newer: str) -> list[dict]:
    3909:def retro(home: Path, cfg: dict, today: date | None = None) -> dict:
    4277:def bugs_retro(home: Path, cfg: dict, since: dict | None, changes: list[dict], today: date) -> dict:
    53830318 Retrospective 2026-12-07
    c4e14aa9 Retrospective 2026-11-22
    d5c8d837 Retrospective 2026-11-20
    40b6888d Retrospective 2026-11-18
    406010fb Retrospective 2026-11-17

### Call 9

Command:
    sed -n 2870,2910p scripts/retro.py; sed -n 3909,3960p scripts/retro.py
Exit: 0
Output:
            rec["files"] = len(files)
        problems += f["problems"]
        rework, questions, bugs = f["rework"], f["questions"], f["bugs"]
        a = sdlc.analyze(home, today)
        ideas = [
            i
            for i in sdlc.inbox_entries(home)
            if not (sdlc.is_building(i) or sdlc.is_nit(i) or sdlc.is_bug(i))
        ]
        direction = sdlc.direction_items(sdlc._direction_text(home, cfg))
        open_names = [f"{r['id']}-{r['slug']}" for r in a["open"]]
        direction["milestones"] = sdlc._milestone_verdicts(home, direction["items"], open_names, trunk)
        doc = sdlc.product_doc(home, cfg)
        product = (
            None if doc is None else _product(home, cfg, doc, changes, a["open"], direction, bases)
        )
        lookback = _lookback(home, trunk) if trunk else None
        process = f["process"]
        return {
            "since": since,

### Call 10

Command:
    mkdir -p /tmp/sdlc328 && cd /tmp/sdlc328 && rm -rf repo && git clone -q --shared <path-to-clone> repo && cd repo && git checkout -q 53830318^ && git log --oneline -1 && git branch -f main HEAD && git checkout -q main && git log -1 --format=%H
Exit: 0
Output:
    a8db9811 File 2026-12-07-1, 2026-12-07-2, 2026-12-07-3, 2026-12-07-4, 2026-12-07-5; Update 2026-12-04-61
    a8db981116cf5276420c243a86b385cc6b56598f
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 11

Command:
    mkdir -p /tmp/sdlc328/tools && cat > /tmp/sdlc328/tools/esc.py <<'EOF'
    import importlib.util, json, sys
    from datetime import date
    from pathlib import Path
    home = Path("/tmp/sdlc328/repo")
    spec = importlib.util.spec_from_file_location("sdlc", home / "scripts/sdlc.py")
    sdlc = importlib.util.module_from_spec(spec); sys.modules["sdlc"] = sdlc; spec.loader.exec_module(sdlc)
    retro = sdlc._load_retro() if hasattr(sdlc, "_load_retro") else None
    if retro is None:
        retro = sdlc.retro_module() if hasattr(sdlc, "retro_module") else None
    cfg = sdlc.load_config(home)
    trunk = cfg["git"]["base"]
    since = sdlc.last_retrospective(home, trunk)
    changes = sdlc.closed_changes(home, since["sha"], trunk)
    b = retro.bugs_retro(home, cfg, since, changes, date(2026, 12, 7))
    print(json.dumps({"since": since, "n": len(changes), "bugs": b}, default=str, indent=1))
    EOF
    cd /tmp/sdlc328/repo && grep -n "retro.py\|def _retro\b\|def retro_mod" scripts/sdlc.py | head
Exit: 0
Output:
    7506:    """This module's own names, read when retro.py uses them, so a test's stand-in reaches it."""
    7513:    """`scripts/retro.py`, the retrospective's readers, by path like `metrics.py`. Unlike it,
    7515:    spec = importlib.util.spec_from_file_location("sdlc_retro", PLUGIN_DIR / "scripts" / "retro.py")
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 12

Command:
    cd /tmp/sdlc328/repo && sed -n 7500,7530p scripts/sdlc.py
Exit: 0
Output:
    def _load_retro():
        """`scripts/retro.py`, the retrospective's readers, by path like `metrics.py`. Unlike it,
        retro reads this module's names as `sdlc.<name>`, through a live view of its globals."""
        spec = importlib.util.spec_from_file_location("sdlc_retro", PLUGIN_DIR / "scripts" / "retro.py")
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mod.sdlc = _Names(globals())
        return mod


    retro = _load_retro()


    def _load_closing():
        """`scripts/closing.py`, close, the push and the main lock, bound like retro: kept apart so
        `[review] sensitive` can name them without naming this whole file."""
        spec = importlib.util.spec_from_file_location(
            "sdlc_closing", PLUGIN_DIR / "scripts" / "closing.py"
        )
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 13

Command:
    cd /tmp/sdlc328 && sed -i '' 's/^retro = sdlc._load_retro.*/retro = sdlc.retro/; /^if retro is None/d; /^    retro = sdlc.retro_module/d' tools/esc.py && uv run --quiet --script repo/scripts/sdlc.py --help >/dev/null 2>&1; cd repo && uv run --quiet --with python-frontmatter --with tomli-w python -I ../tools/esc.py > ../esc.json 2>../esc.err; echo $?; tail -5 ../esc.err; head -c 1500 ../esc.json
Exit: 0
Output:
    1
    Traceback (most recent call last):
      File "/private/tmp/sdlc328/repo/../tools/esc.py", line 9, in <module>
        trunk = cfg["git"]["base"]
                ~~~^^^^^^^
    TypeError: tuple indices must be integers or slices, not str
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 14

Command:
    cd /tmp/sdlc328 && sed -i '' 's/^cfg = sdlc.load_config(home)/cfg = sdlc.load_config(home)[0]/' tools/esc.py && cd repo && uv run --quiet --with python-frontmatter --with tomli-w python -I ../tools/esc.py > ../esc.json 2>../esc.err; echo $?; tail -5 ../esc.err; python3 -c "
    import json;d=json.load(open('/tmp/sdlc328/esc.json'));b=d['bugs'];print(d['since'],d['n']);print([k for k in b]);
    e=b['escapes'];print(len(e), sum(r['bugs'] for r in e.values()), b.get('unattributed'))
    for n,r in e.items(): print(n,r['tier'],r['way'],r['bugs'],[x['id'] for x in r['escaped']])"
Exit: 1
Output:
    0
    Traceback (most recent call last):
      File "<string>", line 3, in <module>
    AttributeError: 'list' object has no attribute 'values'
    {'sha': 'c4e14aa9', 'date': '2026-11-22'} 51
    ['reported', 'fixed', 'retired', 'triaged', 'days_to_fix', 'open', 'escapes', 'unattributed', 'rate', 'important', 'important_unknown', 'review_sources', 'review_unknown', 'landing_catches']

### Call 15

Command:
    cd /tmp/sdlc328 && python3 -c "
    import json;d=json.load(open('esc.json'));b=d['bugs']
    e=b['escapes'];print(len(e), b['unattributed'], b['rate']); print(json.dumps(e[0],indent=1)[:3000])"
Exit: 0
Output:
        "scripts/sdlc.py",
        "plugins/factory/scripts/factory.py"
       ]
      }
     ],
     "review": {
      "state": "trailer",
      "counts": {
       "important": 0,
       "nit": 2,
       "correctness": 2,
       "contract": 0,
       "cost": 0,
       "context": 0
      },
      "findings": [],
      "problems": []
     }
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 16

Command:
    cd /tmp/sdlc328 && python3 -c "
    import json;d=json.load(open('esc.json'));b=d['bugs']
    for r in b['escapes']:
      print('##',r['change'],r['tier'],r['way'],r['review']['state'],r['review']['counts'])
      for x in r['escaped']: print('  ',x['id'],x['severity'],x['title'],x['paths'])
      for f in r['review']['findings']: print('    F',f.get('on_paths'),str(f)[:300])
    "
Exit: 0
Output:
       2026-12-04-29 med None ['plugins/factory/scripts/factory.py', 'plugins/factory/agents/builder.md']
       2026-12-04-40 med None ['plugins/factory/scripts/factory.py', 'plugins/factory/agents/reviewer-behaviour.md']
        F True {'id': 'F1', 'rank': 'nit', 'pass': 'correctness', 'title': '`cmd_agent()` calls `_record_evidence()` for every `EVIDENCE_ROLES` reply.', 'class': 'code review, round 1', 'disposition': 'minor', 'by': 'code', 'evidence': 'plugins
        F True {'id': 'F2', 'rank': 'nit', 'pass': 'correctness', 'title': '`cited_commands()` joins a continuation line only when the previous line ends in `\\`.', 'class': 'code review, round 1', 'disposition': 'minor', 'by': 'code', 'evidenc
        F True {'id': 'F3', 'rank': 'important', 'pass': 'contract', 'title': "`evidence_run_text()` writes every Bash call the session ran, not only the cited ones, with the last 20 lines of each call's output, into `build/*.evidence.md`.", 'c
        F False {'id': 'F4', 'rank': 'nit', 'pass': 'correctness', 'title': 'R10 names `holds()` among the readers that must be unchanged by the records, but `readings()` never calls it.', 'class': 'test review, round 1', 'disposition': 'minor'
        F False {'id': 'F5', 'rank': 'nit', 'pass': 'correctness', 'title': "R1's test covers the behaviour land-mend and both mends, but not the resolver's land-mend path if it also fills `${problems}`.", 'class': 'test review, round 1', 'disp
        F False {'id': 'F6', 'rank': 'nit', 'pass': 'correctness', 'title': 'the R2 test never asserts that the fixture holds a sub-agent call, so dropping the `parent_tool_use_id` filter could still pass if that entry were removed.', 'class':
        F False {'id': 'F7', 'rank': 'nit', 'pass': 'context', 'title': 'docs/REFERENCE.md:~890: the phrase "the factory\'s one exit rule" is terse for a host-facing doc.', 'class': 'docs review, round 1', 'disposition': 'minor', 'by': 'docs',
        F True {'id': 'F8', 'rank': 'nit', 'pass': 'correctness', 'title': '`cited_commands()` joins a continuation line only when the previous line ends in `\\`.', 'class': 'code review, round 2', 'disposition': 'minor', 'by': 'code', 'evidenc
        F True {'id': 'F9', 'rank': 'nit', 'pass': 'correctness', 'title': 'the `NAME=value` shape cuts an unquoted value at whitespace.', 'class': 'code review, round 2', 'disposition': 'minor', 'by': 'code', 'evidence': 'plugins/factory/scrip
        F False {'id': 'F10', 'rank': 'nit', 'pass': 'context', 'title': 'the "Shown, not said" paragraph has a line well over the wrap width, after the redaction clause was added.', 'class': 'docs review, round 2', 'disposition': 'minor', 'by'
        F False {'id': 'F11', 'rank': 'nit', 'pass': 'context', 'title': 'the redaction sentence names the command and output but not the `why` that `Exit: none (<why>)` prints; "each credential shape it holds" already covers the record\'s text
    ## 249-cited-part-of-a-command 1 factory file None
       2026-12-04-33 med None ['plugins/factory/agents/builder.md', 'plugins/factory/agents/resolver.md', 'plugins/factory/scripts/factory.py']
       2026-12-04-41 med None ['plugins/factory/scripts/factory.py']
       2026-12-04-44 low None ['plugins/factory/scripts/factory.py', 'plugins/factory/agents/builder.md', 'plugins/factory/agents/resolver.md']
        F False {'id': 'F1', 'rank': 'nit', 'pass': 'correctness', 'title': 'the new paragraph leaves a short, ragged line before "A reply with no record…", so the paragraph needs re-wrapping.', 'class': 'code review, round 1', 'disposition': '
        F False {'id': 'F2', 'rank': 'nit', 'pass': 'context', 'title': 'the new sentence leaves a short orphan line before "A reply with no record…", and it was not reflowed to match the neighbouring lines.', 'class': 'docs review, round 1', '
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 17

Command:
    cd /tmp/sdlc328/repo && for c in 014-ship-landing-edits 015-own-script-handoff 056-ship-reads-rare-branches 077-ship-resolves-conflicts 103-landing-does-what-ship-does 105-factory-run-records 107-board-needs-you 134-register-never-conflicts 145-escalations-that-clear 216-autopilot 227-docs-reviewer 237-share-the-machine 244-evidence-from-transcript 249-cited-part-of-a-command; do git log --first-parent --format="$c %h %cs %s" --grep="^Close $c\$" main | head -1; done; git log -1 --format='%cs' c4e14aa9
Exit: 0
Output:
    014-ship-landing-edits 77edb876 2026-10-25 Close 014-ship-landing-edits
    015-own-script-handoff 5f17f8e2 2026-10-25 Close 015-own-script-handoff
    056-ship-reads-rare-branches b7c6fb5a 2026-11-13 Close 056-ship-reads-rare-branches
    077-ship-resolves-conflicts 704bba65 2026-11-17 Close 077-ship-resolves-conflicts
    103-landing-does-what-ship-does 748d043f 2026-11-17 Close 103-landing-does-what-ship-does
    105-factory-run-records a56a9163 2026-11-17 Close 105-factory-run-records
    107-board-needs-you ed2b34eb 2026-11-17 Close 107-board-needs-you
    134-register-never-conflicts 10a8334f 2026-11-18 Close 134-register-never-conflicts
    145-escalations-that-clear 6fe3063b 2026-11-18 Close 145-escalations-that-clear
    216-autopilot 3bafdfd5 2026-11-21 Close 216-autopilot
    227-docs-reviewer 3deef3f0 2026-11-22 Close 227-docs-reviewer
    237-share-the-machine d8b6ca58 2026-12-02 Close 237-share-the-machine
    244-evidence-from-transcript ed5045b7 2026-12-04 Close 244-evidence-from-transcript
    249-cited-part-of-a-command dc06ef01 2026-12-04 Close 249-cited-part-of-a-command
    2026-11-22
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 18

Command:
    cd /tmp/sdlc328/repo && git merge-base --is-ancestor 3deef3f0 c4e14aa9 && echo 227-before; git log --first-parent --format='%h %cs %s' c4e14aa9..main | grep -c '^.* Close '; git log --first-parent --format='%h %cs %s' c4e14aa9..main | grep ' Close ' | tail -3
Exit: 0
Output:
    227-before
    51
    d8b6ca58 2026-12-02 Close 237-share-the-machine
    d188b58c 2026-11-26 Close 235-tests-robustness-nits
    570d3cb6 2026-11-23 Close 234-autopilot-first-run
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 19

Command:
    cd /tmp/sdlc328/repo && python3 -c "
    import json;d=json.load(open('../esc.json'));b=d['bugs']
    for k in ['reported','fixed','retired','open','unattributed','important','landing_catches']: print(k, json.dumps(b[k])[:600])"; grep -n "2026-12-04-24" .sdlc/work/inbox.md | head
Exit: 0
Output:
    reported {"high": 7, "med": 13, "low": 9}
    fixed {"high": 7, "med": 13, "low": 7}
    retired {}
    open [{"id": "2026-11-22-40", "title": "Ship case's never-reads-a-branch grader fails on the docs.md read preflight names", "severity": "low", "age_days": 15}, {"id": "2026-12-07-1", "title": "ship-behaviour's judge fails a run that wrote \
    unattributed 9
    important [{"change": "237-share-the-machine", "id": "F4", "pass": "correctness", "title": "the first `grep -q 'pytest -n \"${SDLC_CPUS:-auto}\"' docs/REFERENCE.md` returns 1 on this machine's grep, so `accept` would fail.", "class": "behav
    landing_catches {"caught": 0, "reviewed": 41}
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 20

Command:
    cat >> /tmp/sdlc328/tools/esc.py <<'EOF'
    rows = []
    for rec in changes:
        for bid, f in ((rec.get("metrics") or {}).get("fixes") or {}).items():
            rows.append({"id": bid, "fixer": rec["name"], **{k: str(v) for k, v in f.items()}})
    json.dump(rows, open("/tmp/sdlc328/fixed.json", "w"), indent=1)
    EOF
    cd /tmp/sdlc328/repo && uv run --quiet --with python-frontmatter --with tomli-w python -I ../tools/esc.py > ../esc.json 2>../esc.err; python3 -c "
    import json
    for r in json.load(open('/tmp/sdlc328/fixed.json')):
      if r.get('reported','')>='2026-11-22': print(r['id'],r.get('severity'),r.get('introduced_by'),'<-',r['fixer'], {k:v for k,v in r.items() if k not in ('id','fixer','severity','introduced_by','reported')})"
Exit: 0
Output:
    2026-12-04-18 high 014-ship-landing-edits <- 246-own-files-and-readable-escalations {'paths': 'scripts/sdlc.py,plugins/factory/scripts/factory.py'}
    2026-12-04-19 high 145-escalations-that-clear <- 246-own-files-and-readable-escalations {'paths': 'plugins/factory/scripts/factory.py'}
    2026-12-04-31 med 216-autopilot <- 253-autopilot-intent-lines {'paths': 'plugins/factory/scripts/autopilot.py,plugins/factory/agents/intent-writer.md'}
    2026-12-04-29 med 244-evidence-from-transcript <- 255-expected-exit-evidence {'paths': 'plugins/factory/scripts/factory.py,plugins/factory/agents/builder.md'}
    2026-12-04-30 med 056-ship-reads-rare-branches <- 254-stopped-run-assumed-decisions {'paths': 'scripts/sdlc.py,skills/ship/SKILL.md,skills/ship/factory.md'}
    2026-12-04-33 med 249-cited-part-of-a-command <- 259-evidence-citable-commands {'paths': 'plugins/factory/agents/builder.md,plugins/factory/agents/resolver.md,plugins/factory/scripts/factory.py'}
    2026-12-04-40 med 244-evidence-from-transcript <- 263-multiline-evidence {'paths': 'plugins/factory/scripts/factory.py,plugins/factory/agents/reviewer-behaviour.md'}
    2026-12-04-41 med 249-cited-part-of-a-command <- 263-multiline-evidence {'paths': 'plugins/factory/scripts/factory.py'}
    2026-12-04-44 low 249-cited-part-of-a-command <- 263-multiline-evidence {'paths': 'plugins/factory/scripts/factory.py,plugins/factory/agents/builder.md,plugins/factory/agents/resolver.md'}
    2026-12-04-46 low 105-factory-run-records <- 266-split-draft-fences {'paths': 'plugins/factory/scripts/factory.py'}
    2026-12-04-47 low unknown <- 268-train-retries-index-lock {'paths': 'plugins/factory/scripts/landing.py'}
    2026-12-04-39 low 107-board-needs-you <- 262-reconsider-note-clears {'paths': 'scripts/sdlc.py,plugins/factory/skills/decide/SKILL.md,plugins/factory/scripts/factory.py'}
    2026-12-04-45 med unknown <- 267-ship-cases-environment {'paths': 'evals/ship/case.yaml,evals/ship/scaffold.sh,evals/ship-open-finding,skills/ship/SKILL.md'}
    2026-12-04-28 low unknown <- 277-landing-rerun-keeps-changed-since {'paths': 'plugins/factory/scripts/landing.py'}
    2026-12-04-42 low unknown <- 264-mend-spent-way-on {'paths': 'plugins/factory/scripts/factory.py,plugins/factory/skills/build/SKILL.md'}
    2026-12-04-48 low 015-own-script-handoff <- 269-landing-ship-args-agree {'paths': 'plugins/factory/scripts/landing.py,scripts/sdlc.py,scripts/closing.py'}
    2026-12-04-59 med unknown <- 279-train-resolver-fixes {'paths': 'plugins/factory/agents/resolver.md,plugins/factory/agents/builder.md,plugins/factory/scripts/landing.py'}
    2026-12-04-60 med unknown <- 279-train-resolver-fixes {'paths': 'plugins/factory/scripts/landing.py'}
    2026-12-04-43 med 216-autopilot <- 265-autopilot-hands-back-held {'paths': 'plugins/factory/scripts/autopilot.py'}
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 21

Command:
    cd /tmp/sdlc328/repo && git log --first-parent --format='%h %cs %s' c4e14aa9..main | grep -i "File .*2026-12-04-2\b\|File 2026-12-04" | head; git log --first-parent --format='%h %s' c4e14aa9..main -S"2026-12-04-24" -- .sdlc/work/inbox.md | tail -2
Exit: 0
Output:
    3a0763ad 2026-12-04 File 2026-12-04-59, 2026-12-04-60
    6d1ba9fd 2026-12-04 File 2026-12-04-50
    342509a3 2026-12-04 File 2026-12-04-49
    c6362a0a 2026-12-04 File 2026-12-04-43, 2026-12-04-44, 2026-12-04-45, 2026-12-04-46, 2026-12-04-47, 2026-12-04-48
    0c940860 2026-12-04 File 2026-12-04-41, 2026-12-04-42
    43b77a12 2026-12-04 File 2026-12-04-40
    f4a60d25 2026-12-04 File 2026-12-04-39
    b34d2fff 2026-12-04 File 2026-12-04-34
    05f64781 2026-12-04 File 2026-12-04-33
    d6651f9f 2026-12-04 File 2026-12-04-32
    dc06ef01 Close 249-cited-part-of-a-command
    fb4aa2a4 File 2026-12-04-24
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 22

Command:
    cd /tmp/sdlc328/repo && for id in 2026-12-04-2 2026-12-04-3 2026-12-04-9 2026-12-04-11 2026-12-04-18 2026-12-04-19 2026-12-04-23 2026-12-04-24 2026-12-04-29 2026-12-04-30 2026-12-04-31 2026-12-04-33 2026-12-04-39 2026-12-04-40 2026-12-04-41 2026-12-04-43 2026-12-04-44 2026-12-04-46 2026-12-04-48 2026-11-22-40; do c=$(git log --first-parent --format=%h -S"- [ ] [bug] $id" main -- .sdlc/work/inbox.md | tail -1); [ -z "$c" ] && c=$(git log --first-parent --format=%h -S"$id" main -- .sdlc/work/inbox.md | tail -1); echo "=== $id ($c)"; git show $c:.sdlc/work/inbox.md | awk -v id="$id" 'index($0,id)&&/^- \[/{p=1} p&&/^- \[/&&!index($0,id){p=0} p' | cut -c1-400 | head -14; done > ../bugs.txt; wc -l ../bugs.txt; head -60 ../bugs.txt
Exit: 0
Output:
    === 2026-12-04-3 (ebd92503)
    === 2026-12-04-9 (f8f6bcc6)
    === 2026-12-04-11 (a9d3dbdd)
    === 2026-12-04-18 (eff948d4)
    === 2026-12-04-19 (870c2a8d)
    === 2026-12-04-23 (d570c771)
    === 2026-12-04-24 (fb4aa2a4)
    === 2026-12-04-29 (5b066179)
    === 2026-12-04-30 (5b066179)
    === 2026-12-04-31 (ada30d5b)
    === 2026-12-04-33 (05f64781)
    === 2026-12-04-39 (f4a60d25)
    === 2026-12-04-40 (43b77a12)
    === 2026-12-04-41 (0c940860)
    === 2026-12-04-43 (c6362a0a)
    === 2026-12-04-44 (c6362a0a)
    === 2026-12-04-46 (c6362a0a)
    === 2026-12-04-48 (c6362a0a)
    === 2026-11-22-40 (81783879)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 23

Command:
    cd /tmp/sdlc328/repo && git show fb4aa2a4:.sdlc/work/inbox.md | grep -n "2026-12-04-24" ; git show fb4aa2a4:.sdlc/work/inbox.md | grep -n -A12 "2026-12-04-24" | head -30
Exit: 0
Output:
    775:## [2026-12-04-24] [bug] The evidence check refuses a cited part of a piped or chained command
    775:## [2026-12-04-24] [bug] The evidence check refuses a cited part of a piped or chained command
    776-
    777-The evidence check in `evidence_problems()` (`plugins/factory/scripts/factory.py`) refuses a
    778-citation that is one part of a command the session ran: one stage of a `|` pipeline, or one
    779-command of a `;` or `&&` chain. The cited part should count as run. Agents routinely cite
    780-`grep ... file` for a session call `grep ... file | head -30`, or `ruff check ...` for
    781-`ruff check ... && ruff format --check ... && git status --short`, and each is read as never run.
    782-Seen four times on 2026-12-04, three of them on 248 (its round-1 builder, round-1 and round-2
    783-behaviour checks), the last stopping the run with `way: rerun` after its one mend, though every
    784-reviewer had passed. How to see it: `factory.py verdicts 248` on its round-2 `behaviour.md`.
    785-
    786-Severity: high
    787-Paths: plugins/factory/scripts/factory.py
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 24

Command:
    cd /tmp/sdlc328/repo && for id in 2026-12-04-2 2026-12-04-3 2026-12-04-9 2026-12-04-11 2026-12-04-18 2026-12-04-19 2026-12-04-23 2026-12-04-24 2026-12-04-29 2026-12-04-30 2026-12-04-31 2026-12-04-33 2026-12-04-39 2026-12-04-40 2026-12-04-41 2026-12-04-43 2026-12-04-44 2026-12-04-46 2026-12-04-48 2026-11-22-40; do c=$(git log --first-parent --format=%h -S"[$id]" main -- .sdlc/work/inbox.md | tail -1); git show $c:.sdlc/work/inbox.md | awk -v id="[$id]" '/^## /{p=index($0,id)>0} p'; done > ../bugs.txt; wc -l ../bugs.txt
Exit: 0
Output:
         258 ../bugs.txt
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 25

Command:
    cd /tmp/sdlc328/repo && for c in 014-ship-landing-edits 015-own-script-handoff 056-ship-reads-rare-branches 077-ship-resolves-conflicts 103-landing-does-what-ship-does 105-factory-run-records 107-board-needs-you 134-register-never-conflicts 145-escalations-that-clear 216-autopilot 227-docs-reviewer 237-share-the-machine 244-evidence-from-transcript 249-cited-part-of-a-command; do s=$(git log --first-parent --format=%h --grep="^Close $c\$" main | head -1); for d in .sdlc/work work; do f=$(git ls-tree -r --name-only $s^1 -- $d/$c 2>/dev/null | tr '\n' ' '); [ -n "$f" ] && echo "$c $s^1: $(echo $f | sed "s#$d/$c/##g")"; done; done
Exit: 1
Output:
    014-ship-landing-edits 77edb876^1: intent.md plan.md spec.md
    015-own-script-handoff 5f17f8e2^1: intent.md plan.md spec.md
    056-ship-reads-rare-branches b7c6fb5a^1: findings.md intent.md notes.md plan.md spec.md
    077-ship-resolves-conflicts 704bba65^1: findings.md intent.md plan.md spec.md
    103-landing-does-what-ship-does 748d043f^1: build/land-1.gate.md build/land-1.md build/round-1.files build/round-1.gate.md build/round-1.md decision.md decisions.md intent.md plan.md reviews/land-1/behaviour.md reviews/land-1/behaviour.unre
    105-factory-run-records a56a9163^1: build/land-1.gate.md build/land-1.md build/round-1.files build/round-1.gate.md build/round-1.md decision.md findings.md intent.md plan.md reviews/land-1/behaviour.md reviews/land-1/code.md reviews/round-1
    107-board-needs-you ed2b34eb^1: build/land-1.gate.md build/land-1.md build/round-1.files build/round-1.gate.md build/round-1.md build/round-2.files build/round-2.gate.md build/round-2.md decision.md decision.unread.md intent.md notes.md pla
    134-register-never-conflicts 10a8334f^1: build/round-1.files build/round-1.gate.md build/round-1.md conflicts.md decision.md decisions.md entries.md findings.md intent.md notes.md plan.md reviews/round-1/code.md reviews/round-1/test.md runs
    145-escalations-that-clear 6fe3063b^1: build/land-1.gate.md build/land-2.gate.md build/round-1.files build/round-1.gate.md build/round-1.md build/round-2.files build/round-2.gate.md build/round-2.md decision.md decisions.md findings.md inte
    216-autopilot 3bafdfd5^1: build/land-1.gate.md build/land-accept.md build/round-1.files build/round-1.gate.md build/round-1.md build/round-2.files build/round-2.gate.md build/round-2.md build/round-3.files build/round-3.gate.md build/round-
    227-docs-reviewer 3deef3f0^1: build/round-1.files build/round-1.gate.md build/round-1.md build/round-2.files build/round-2.gate.md build/round-2.md decision.md decisions.md findings.md intent.md plan.md reviews/land-1/behaviour.md reviews/r
    237-share-the-machine d8b6ca58^1: build/land-1.gate.md build/land-accept.md build/round-1.files build/round-1.gate.md build/round-1.md build/round-2.files build/round-2.gate.md build/round-2.md checks.md decision.md decisions.md findings.md
    244-evidence-from-transcript ed5045b7^1: build/land-1.ask.md build/land-1.md build/round-1.files build/round-1.gate.md build/round-1.md build/round-2.files build/round-2.gate.md build/round-2.md decision.md decisions.md entries.md findings.
    249-cited-part-of-a-command dc06ef01^1: build/land-1.gate.md build/round-1.behaviour.evidence.md build/round-1.evidence.md build/round-1.files build/round-1.gate.md build/round-1.md decision.md decisions.md findings.md intent.md reviews/rou

### Call 26

Command:
    cd /tmp/sdlc328/repo && for c in 014-ship-landing-edits 015-own-script-handoff 056-ship-reads-rare-branches 077-ship-resolves-conflicts 103-landing-does-what-ship-does 105-factory-run-records 107-board-needs-you 134-register-never-conflicts 145-escalations-that-clear 216-autopilot 227-docs-reviewer 237-share-the-machine 244-evidence-from-transcript 249-cited-part-of-a-command; do s=$(git log --first-parent --format=%h --grep="^Close $c\$" main | head -1); for f in $(git ls-tree -r --name-only $s^1 -- .sdlc/work/$c | grep -v '/runs/\|\.files$\|evidence.md$'); do o=../rev/$c/${f#.sdlc/work/$c/}; mkdir -p $(dirname $o); git show $s^1:$f > $o; done; git log -1 --format=%B $s | grep '^Sdlc-' > ../rev/$c/TRAILERS; done; du -sh ../rev/*
Exit: 0
Output:
    (eval):1: no such file or directory: ../rev/014-ship-landing-edits/TRAILERS
    (eval):1: no such file or directory: ../rev/015-own-script-handoff/TRAILERS
     36K	../rev/056-ship-reads-rare-branches
     36K	../rev/077-ship-resolves-conflicts
    100K	../rev/103-landing-does-what-ship-does
     84K	../rev/105-factory-run-records
    120K	../rev/107-board-needs-you
     88K	../rev/134-register-never-conflicts
    160K	../rev/145-escalations-that-clear
    280K	../rev/216-autopilot
    116K	../rev/227-docs-reviewer
    148K	../rev/237-share-the-machine
    184K	../rev/244-evidence-from-transcript
     56K	../rev/249-cited-part-of-a-command
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 27

Command:
    cd /tmp/sdlc328/rev/244-evidence-from-transcript && grep -n -i "continuation\|multi-line\|spans\|newline\|pipe\|chain\|&&\|non-zero\|exit 1\|expected\|NAME=value" reviews/*/*.md findings.md notes.md decision.md decisions.md | cut -c1-400 | head -60
Exit: 0
Output:
    reviews/round-1/security.md:29:- The calls are read from the stdout pipe of the `claude` subprocess, not the on-disk transcript the agent could write. Output is JSON-escaped inside one event line, so a command can't forge a `tool_use` or `t
    reviews/round-1/security.md:30:- Exit 0 comes only from `is_error: false`, and a non-zero exit only from the leading `Exit code <n>` that Claude Code itself adds.
    reviews/round-1/security.md:35:- No new subprocess, shell or dependency. Writes use `encoding="utf-8", newline="\n"`.
    reviews/round-1/test.md:9:  - R2: the portable test reads the recorded fixture. It covers a pass, a non-zero exit, a refusal, an echoed exit, a background call and a call with no result. It also checks that the sub-agent's call and non-Bash
    reviews/round-1/test.md:11:  - R4: the tests cover the vouched append and `## Run <k>`, the path mapping for all four reply kinds, and the round-trip with a multi-line command, a backtick, and `## ` and `$ ` lines in output. They also cover
    reviews/round-1/code.md:6:- NIT: plugins/factory/scripts/factory.py:139: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first line. Such a c
    reviews/round-2/code.md:5:- `plugins/factory/scripts/factory.py:1903`: `SECRET_SHAPES` and `redacted_calls()` now run on every call before the record is written. They cover PEM key blocks (including one cut off at the end of the output), `N
    reviews/round-2/code.md:11:- NIT: plugins/factory/scripts/factory.py:2038: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first line. Such a
    reviews/round-2/code.md:12:- NIT: plugins/factory/scripts/factory.py:1920: the `NAME=value` shape cuts an unquoted value at whitespace. A `Authorization: <redacted>
    reviews/round-2/security.md:8:- names holding `token`, `secret`, `password`, `passwd`, `api_key`, `private` or `credential`, written as `NAME=value`, `NAME: value` or `"name": "value"`
    findings.md:32:## F2. [nit] [correctness] `cited_commands()` joins a continuation line only when the previous line ends in `\`.
    findings.md:34:plugins/factory/scripts/factory.py:139: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first line. Such a cite reads as "neve
    findings.md:91:## F8. [nit] [correctness] `cited_commands()` joins a continuation line only when the previous line ends in `\`.
    findings.md:93:plugins/factory/scripts/factory.py:2038: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first line. Such a cite reads as "nev
    findings.md:101:## F9. [nit] [correctness] the `NAME=value` shape cuts an unquoted value at whitespace.
    findings.md:103:plugins/factory/scripts/factory.py:1920: the `NAME=value` shape cuts an unquoted value at whitespace. A `Authorization: <redacted>
    decision.md:8:- code (nit): `cited_commands()` cuts a multi-line cited command, such as a heredoc, at its first line.
    reviews/round-2/test.md:3:The security finding from round 1 is fixed. `SECRET_SHAPES` and `_redacted()` now redact credentials, and `redacted_calls()` runs them before `evidence_run_text()` and `_placeholders()` in the record write path. Th
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 28

Command:
    cd /tmp/sdlc328/rev/244-evidence-from-transcript && sed -n 1,40p decision.md; sed -n 28,40p findings.md; sed -n 1,30p findings.md | head -20; cat TRAILERS
Exit: 0
Output:
    Sdlc-Tool: Edit calls=3 errors=0 build=3
    Sdlc-Tool: Glob calls=4 errors=0 build=4
    Sdlc-Tool: Grep calls=16 errors=0 build=16
    Sdlc-Tool: Read calls=39 errors=0 build=39
    Sdlc-Tool: Write calls=3 errors=0 build=3
    Sdlc-Tool: Yield calls=1 errors=0 build=1
    Sdlc-Skill: sdlc-factory:build runs=1
    Sdlc-Rework: spec_edits=0 spec_lines=0 plan_edits=0 plan_lines=0 revise=0 reenter=0 check_fail_first=0 check_fail=0 ship_reruns=0 written=328 final=1150 rewrite=28 rounds=2 changes=1 escalate=1 blocking=0 defaults=4 defaults_open=0 defaults
    Sdlc-Review: behaviour changes=0 requests=0 dropped=0
    Sdlc-Review: code changes=0 requests=0 dropped=0
    Sdlc-Review: docs changes=0 requests=0 dropped=0
    Sdlc-Review: security changes=1 requests=1 dropped=0
    Sdlc-Review: test changes=0 requests=0 dropped=0
    Sdlc-Happy: intent=unknown design=unknown build=no test=unknown ship=unknown close=yes first=1 of=2
    Sdlc-Lead: lead=93 queued=4 agents=55 idle=18 ready_wait=8 landing=8 source=runs
    Sdlc-Runtime: claude=2.1.326,2.1.331 models=claude-opus-5-5,claude-sonnet-5-5,opus,sonnet plugin=1.12.0
    Sdlc-Spec: requirements=12 model=opus revisions=0 drift=0 drift_reqs=0 untestable=0 escalations=1 escalations_cited=0 restarts=0 restarts_cited=0
    Sdlc-Base: 6d3685638603237f0551f4a4fa54183b30341914
    Sdlc-Origin: host
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 29

Command:
    cd /tmp/sdlc328/repo && grep -n "def _autonomy" -A60 scripts/retro.py | grep -n "answered\|asked\|blocking\|look\|def \|ledger" | head -30
Exit: 0
Output:
    1:997:def _autonomy(home: Path, changes: list[dict]) -> tuple[dict, list[str]]:
    21:1017-    def get(part: str, key: str) -> int:
    24:1020-    asked = get("blocking", "answered") + get("defaults", "kept") + get("defaults", "changed")
    25:1021-    asked += get("looks", "seen") + get("looks", "checked")
    27:1023-    looked = get("looks", "seen") + get("looks", "checked")
    39:1035-        "asked": {
    40:1036-            "blocking": get("blocking", "answered"),
    42:1038-            "look": looked,
    43:1039-            "per_change": _share(asked, n),
    63:2268:def _autonomy_text(autonomy: dict | None, metrics: dict | None) -> str:
    69:2274-    esc, asked, kept = a["escalations"], a["asked"], a["kept_default"]
    70:2275-    auto, stops, looks = a["auto_landed"], a["spurious_stops"], a["looks"]
    78:2283-        f"- Questions answered: blocking {asked['blocking']}, defaults {asked['default']}, looks "
    79:2284-        f"{asked['look']} ({_num(asked['per_change'])} per change, over {asked['n']}).",
    86:2291-        f"- Looks: seen {looks['seen']}, checked {looks['checked']}, open {looks['open']} (seen "
    87:2292-        f"share {_num(looks['seen_share'])}, over {looks['n']}).",
    99:2304-def _cost_text(cost: dict | None) -> str:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 30

Command:
    cd /tmp/sdlc328/repo && sed -n 997,1020p scripts/retro.py
Exit: 0
Output:
        problems: list[str] = []
        found = []
        for rec in changes:
            counts = sdlc.factory_records.autonomy_counts(*_records_at(home, rec))
            if counts is not None:
                found.append((rec, counts))
            for rel in (counts or {}).get("unread") or []:
                problems.append(
                    f"{rec['name']}: {rel} holds no answer the script reads, so its escalations "
                    "aren't counted"
                )
        n = len(found)
        read = [c for _, c in found if not c["unread"]]
        esc = sum(c["escalations"] for c in read)

        def get(part: str, key: str) -> int:
            return sum(c[part][key] for _, c in found)

        asked = get("blocking", "answered") + get("defaults", "kept") + get("defaults", "changed")
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 31

Command:
    cd /tmp/sdlc328/repo && grep -n "def _records_at" -A25 scripts/retro.py | head -30; grep -n "def _way" -A10 scripts/retro.py | head -12
Exit: 0
Output:
    877-    return round(part / n, 2) if n else None
    878-
    879-
    880-def _cost_why(c: dict, waste: bool = False) -> str:
    881-    """Why a change's cost (174 R8), or with `waste` its waste (R9), isn't measured: no rows (by
    882-    hand, or a factory run that recorded none), rows from before purposes, or rows with no
    883-    dollars, which are never read as $0."""
    884-    if not c["rows"]:
    1432:def _way(c: dict) -> str:
    1433-    """A closed change's way of building, from `Sdlc-Mode` alone: `factory`, `manual`, or
    1434-    `unknown` when its `Close` commit records neither. Never guessed from its folder or branch."""
    1435-    mode = (c.get("metrics") or {}).get("mode")
    1436-    return mode if mode in ("factory", "manual") else "unknown"
    1437-
    1438-
    1439-# The parts of a change's lead time (`metrics.LEAD_PARTS`), as the report names them.
    1440-LEAD_NAMES = {
    1441-    "queued": "queued", "agents": "agents working", "idle": "idle",
    1442-    "ready_wait": "ready and waiting", "landing": "landing",
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 32

Command:
    cat > /tmp/sdlc328/tools/per.py <<'EOF'
    import importlib.util, json, sys
    from pathlib import Path
    home = Path("/tmp/sdlc328/repo")
    spec = importlib.util.spec_from_file_location("sdlc", home / "scripts/sdlc.py")
    sdlc = importlib.util.module_from_spec(spec); sys.modules["sdlc"] = sdlc; spec.loader.exec_module(sdlc)
    retro = sdlc.retro
    cfg = sdlc.load_config(home)[0]
    trunk = cfg["git"]["base"]
    allc = sdlc.closed_changes(home, None, trunk)
    words = sdlc.severities(home, cfg)
    bugs = []
    for rec in allc:
        for bid, f in ((rec.get("metrics") or {}).get("fixes") or {}).items():
            bugs.append({"id": bid, "by": str(f.get("introduced_by") or ""), "reported": str(f.get("reported") or "")})
    for b in sdlc.bug_entries(home, words)[0]:
        bugs.append({"id": b["id"], "by": str(b["introduced_by"] or ""), "reported": str(b["reported"] or "")})
    out = []
    for rec in allc:
        m = rec.get("metrics") or {}
        counts = sdlc.factory_records.autonomy_counts(*retro._records_at(home, rec))
        asked = None
        if counts is not None:
            g = lambda p, k: counts[p][k]
            asked = {"blocking": g("blocking", "answered"), "default": g("defaults", "kept") + g("defaults", "changed"),
                     "look": g("looks", "seen") + g("looks", "checked")}
        step = sdlc._git(home, "show", f"{rec['sha']}:{sdlc.work_rel(home)}/{rec['name']}/runs/step.md") or ""
        depth = next((l.split(":", 1)[1].strip() for l in step.splitlines() if l.startswith("DEPTH:")), None)
        esc = [b for b in bugs if b["by"] and b["by"] != "unknown" and sdlc.names_change(rec["name"], b["by"])]
        out.append({"name": rec["name"], "close": rec["close_date"], "tier": rec.get("tier"), "way": retro._way(rec),
                    "asked": asked, "depth": depth, "runtime": m.get("runtime"),
                    "escapes": [(b["id"], b["reported"]) for b in esc]})
    json.dump(out, open("/tmp/sdlc328/per.json", "w"), indent=1, default=str)
    print(len(out), len(bugs))
    EOF
    cd /tmp/sdlc328/repo && uv run --quiet --with python-frontmatter --with tomli-w python -I ../tools/per.py 2>&1 | tail -3
Exit: 0
Output:
    282 88
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 33

Command:
    cd /tmp/sdlc328 && python3 -c "
    import json
    d=json.load(open('per.json'))
    print(d[-1]['name'], d[-1]['runtime'], d[-1]['asked'], d[-1]['depth'])
    for r in d:
      if r['escapes']: print(r['name'], r['close'], r['way'], r['tier'], r['depth'], r['asked'], (r['runtime'] or {}), r['escapes'])
    " | head -70
Exit: 0
Output:
    103-landing-does-what-ship-does 2026-11-17 factory 2 None {'blocking': 0, 'default': 1, 'look': 0} {} [['2026-12-04-3', '2026-12-04']]
    105-factory-run-records 2026-11-17 factory 2 None {'blocking': 0, 'default': 0, 'look': 0} {} [['2026-12-04-46', '2026-12-04']]
    104-landing-follows-main 2026-11-17 factory 2 None {'blocking': 0, 'default': 3, 'look': 0} {} [['2026-11-19-30', '2026-11-19']]
    106-factory-reviewer-coverage 2026-11-17 factory 2 None {'blocking': 0, 'default': 3, 'look': 0} {} [['2026-11-17-85', '2026-11-17']]
    107-board-needs-you 2026-11-17 factory 2 None {'blocking': 0, 'default': 0, 'look': 0} {} [['2026-12-04-39', '2026-12-04']]
    109-landing-stops-only-for-cause 2026-11-17 factory 2 None {'blocking': 0, 'default': 0, 'look': 0} {} [['2026-11-17-90', '2026-11-17']]
    123-evidence-reads 2026-11-18 factory 2 None {'blocking': 0, 'default': 0, 'look': 0} {} [['2026-11-20-17', '2026-11-20']]
    134-register-never-conflicts 2026-11-18 factory 2 None {'blocking': 0, 'default': 0, 'look': 0} {} [['2026-12-04-11', '2026-12-04']]
    136-factory-rounds-that-catch-enough 2026-11-18 factory 2 None {'blocking': 0, 'default': 0, 'look': 0} {} [['2026-11-18-95', '2026-11-18']]
    137-approver-weighs-defaults 2026-11-18 factory 2 None {'blocking': 0, 'default': 0, 'look': 0} {} [['2026-11-19-79', '2026-11-19']]
    139-landing-train 2026-11-18 factory 2 None {'blocking': 0, 'default': 1, 'look': 0} {} [['2026-11-20-14', '2026-11-20']]
    145-escalations-that-clear 2026-11-18 factory 2 None {'blocking': 0, 'default': 0, 'look': 0} {} [['2026-12-04-19', '2026-12-04']]
    181-landing-nits-and-fixes 2026-11-19 factory 2 None {'blocking': 0, 'default': 0, 'look': 0} {'claude': '2.1.311', 'models': 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet', 'plugin': '1.10.0'} [['2026-11-19-50', '2026-11-19']]
    196-evidence-and-deleted-conflicts 2026-11-20 factory 1 full {'blocking': 0, 'default': 1, 'look': 1} {'claude': '2.1.311', 'models': 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet', 'plugin': '1.10.0'} [['2026-11-20-23', '2026-11-20']]
    216-autopilot 2026-11-21 factory 2 full {'blocking': 0, 'default': 9, 'look': 1} {'claude': '2.1.311', 'models': 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet', 'plugin': '1.11.0'} [['2026-12-04-23', '2026-12-04'], ['2026-12-04-31', '2026-
    227-docs-reviewer 2026-11-22 factory 2 light {'blocking': 0, 'default': 0, 'look': 0} {'claude': '2.1.311,2.1.323', 'models': 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet', 'plugin': '1.11.0'} [['2026-11-22-40', '2026-11-22']]
    237-share-the-machine 2026-12-02 factory 2 full {'blocking': 0, 'default': 2, 'look': 1} {'claude': '2.1.326,2.1.330', 'models': 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet', 'plugin': '1.12.0'} [['2026-12-04-2', '2026-12-04']]
    244-evidence-from-transcript 2026-12-04 factory 2 full {'blocking': 0, 'default': 0, 'look': 1} {'claude': '2.1.326,2.1.331', 'models': 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet', 'plugin': '1.12.0'} [['2026-12-04-24', '2026-12-04'], [
    249-cited-part-of-a-command 2026-12-04 factory 1 light {'blocking': 0, 'default': 0, 'look': 0} {'claude': '2.1.326,2.1.331', 'models': 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet', 'plugin': '1.12.0'} [['2026-12-04-33', '2026-12-04'], [
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 34

Command:
    cd /tmp/sdlc328 && grep -c "^Origin: host" bugs.txt; grep "^## \[" bugs.txt | wc -l; cd repo && git log --first-parent --format='%cs %s' c4e14aa9..main | grep -E '^[0-9-]+ File ' | awk '{print $1}' | sort | uniq -c
Exit: 0
Output:
    9
          20
       1 2026-11-23
      29 2026-12-04
       3 2026-12-05
       1 2026-12-07
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 35

Command:
    cd /tmp/sdlc328/repo && for s in 406010fb 40b6888d d5c8d837 c4e14aa9; do git log -1 --format="%h %cI" $s; done; cd .. && python3 -c "
    import json,datetime as dt
    d=json.load(open('per.json'))
    ret=['2026-11-17','2026-11-18','2026-11-20','2026-11-22']
    import subprocess
    # window membership by ancestry is better; approximate by close date and retro commit ancestry
    def win(r):
      c=r['close']
      return 'pre-11-17' if c<'2026-11-17' else ('11-17..11-22' if c<='2026-11-22' else '11-22..12-07')
    from collections import defaultdict
    agg=defaultdict(lambda:[0,0,0,0])
    for r in d:
      w=(win(r),r['way'])
      a=agg[w]; a[0]+=1; a[1]+=len(r['escapes'])
      cl=dt.date.fromisoformat(r['close'])
      a[2]+=sum(1 for _,rep in r['escapes'] if rep and (dt.date.fromisoformat(rep)-cl).days<=15)
    for k,v in sorted(agg.items()): print(k,v[:3])
    "
Exit: 0
Output:
    406010fb 2026-11-17T06:57:50+08:00
    40b6888d 2026-11-18T19:21:06+08:00
    d5c8d837 2026-11-20T12:21:33+08:00
    c4e14aa9 2026-11-22T16:30:06+08:00
    ('11-17..11-22', 'factory') [145, 19, 14]
    ('11-17..11-22', 'manual') [19, 2, 1]
    ('11-22..12-07', 'factory') [51, 7, 7]
    ('pre-11-17', 'manual') [67, 6, 2]
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 36

Command:
    cd /tmp/sdlc328 && python3 -c "
    import json,datetime as dt
    from collections import defaultdict
    d=json.load(open('per.json'))
    def e15(r):
      cl=dt.date.fromisoformat(r['close']); return sum(1 for _,rep in r['escapes'] if rep and (dt.date.fromisoformat(rep)-cl).days<=15)
    for key in ['plugin','claude']:
      agg=defaultdict(lambda:[0,0,0])
      for r in d:
        if r['way']!='factory': continue
        v=(r['runtime'] or {}).get(key,'unrecorded')
        if key=='claude' and v!='unrecorded':
          v='2.1.311 only' if set(v.split(','))=={'2.1.311'} else ('mixed 2.1.311+' if '2.1.311' in v else '2.1.323+')
        a=agg[v]; a[0]+=1; a[1]+=len(r['escapes']); a[2]+=e15(r)
      for k,v in sorted(agg.items()): print(key,k,v, round(v[2]/v[0],2))
    # first runtime-recorded change
    print(next(r['name'] for r in d if r['runtime']))
    "
Exit: 0
Output:
    plugin 1.10.0 [36, 2, 2] 0.06
    plugin 1.11.0 [26, 4, 4] 0.15
    plugin 1.12.0 [51, 7, 7] 0.14
    plugin unrecorded [83, 13, 8] 0.1
    claude 2.1.311 only [60, 5, 5] 0.08
    claude 2.1.323+ [51, 7, 7] 0.14
    claude mixed 2.1.311+ [2, 1, 1] 0.5
    claude unrecorded [83, 13, 8] 0.1
    170-trust-band
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 37

Command:
    cd /tmp/sdlc328 && python3 -c "
    import json
    from collections import Counter
    d=json.load(open('per.json'))
    f=[r for r in d if r['way']=='factory']
    print(Counter(((r['runtime'] or {}).get('plugin'),(r['runtime'] or {}).get('claude')) for r in f if r['runtime']))
    def q(r): a=r['asked']; return a['blocking']+a['default']+a['look']
    for label,pop in [('all factory',f),('window',[r for r in f if r['close']>'2026-11-22' or r['name']>='228']),('before window',[r for r in f if r['close']<'2026-11-22'])]:
      pop=[r for r in pop if r['asked'] is not None]
      w=[r for r in pop if r['escapes']]; wo=[r for r in pop if not r['escapes']]
      s=lambda g: (len(g), sum(map(q,g)), round(sum(map(q,g))/len(g),2) if g else None, sum(1 for r in g if q(r)==0))
      print(label,'with',s(w),'without',s(wo))
    "
Exit: 0
Output:
    Counter({('1.12.0', '2.1.332'): 37, ('1.10.0', '2.1.311'): 36, ('1.11.0', '2.1.311'): 24, ('1.12.0', '2.1.326,2.1.331'): 11, ('1.11.0', '2.1.311,2.1.323'): 2, ('1.12.0', '2.1.323'): 2, ('1.12.0', '2.1.326,2.1.330'): 1})
    all factory with (20, 25, 1.25, 11) without (176, 99, 0.56, 123)
    window with (3, 4, 1.33, 1) without (54, 11, 0.2, 46)
    before window with (16, 21, 1.31, 9) without (115, 79, 0.69, 74)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 38

Command:
    cd /tmp/sdlc328/repo && git log --first-parent --format='%s' c4e14aa9..main | sed -n 's/^Close //p' > ../window.txt; wc -l < ../window.txt; cd .. && python3 -c "
    import json
    d=json.load(open('per.json')); win=set(open('window.txt').read().split())
    f=[r for r in d if r['way']=='factory' and r['asked'] is not None]
    def q(r): a=r['asked']; return a['blocking']+a['default']+a['look']
    def s(g): return (len(g), sum(map(q,g)), round(sum(map(q,g))/len(g),2) if g else None, 'zero-asked', sum(1 for r in g if q(r)==0))
    pop=[r for r in f if r['name'] in win]
    print('window with',s([r for r in pop if r['escapes']]),'without',s([r for r in pop if not r['escapes']]))
    nw=[r for r in d if r['name'] in win and r['asked'] is None]; print('window no records',[r['name'] for r in nw])
    # introducers of this window's 20 escapes
    intro={'103-landing-does-what-ship-does','105-factory-run-records','107-board-needs-you','134-register-never-conflicts','145-escalations-that-clear','216-autopilot','227-docs-reviewer','237-share-the-machine','244-evidence-from-transcript','249-cited-part-of-a-command'}
    g=[r for r in f if r['name'] in intro]; print('intro', s(g), [(r['name'],q(r),r['tier'],r['depth']) for r in g])
    # tier-2-only comparison
    t2=[r for r in f if str(r['tier'])=='2']
    print('T2 with',s([r for r in t2 if r['escapes']]),'without',s([r for r in t2 if not r['escapes']]))
    t1=[r for r in f if str(r['tier'])=='1']
    print('T1 with',s([r for r in t1 if r['escapes']]),'without',s([r for r in t1 if not r['escapes']]))
    print('tier of window', __import__('collections').Counter(str(r['tier']) for r in d if r['name'] in win))
    "
Exit: 0
Output:
          51
    window with (3, 4, 1.33, 'zero-asked', 1) without (48, 11, 0.23, 'zero-asked', 40)
    window no records []
    intro (10, 15, 1.5, 'zero-asked', 6) [('103-landing-does-what-ship-does', 1, 2, None), ('105-factory-run-records', 0, 2, None), ('107-board-needs-you', 0, 2, None), ('134-register-never-conflicts', 0, 2, None), ('145-escalations-that-clear'
    T2 with (18, 23, 1.28, 'zero-asked', 10) without (82, 50, 0.61, 'zero-asked', 59)
    T1 with (2, 2, 1.0, 'zero-asked', 1) without (94, 49, 0.52, 'zero-asked', 64)
    tier of window Counter({'1': 28, '2': 23})
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 39

Command:
    cd /tmp/sdlc328/rev && grep -n -i "subprocess\|conftest\|no_memory\|in-process\|out of process\|stub" 237-share-the-machine/reviews/*/*.md 237-share-the-machine/{findings,decision,decisions}.md | cut -c1-350 | head -30; echo ====249; grep -n -i "pipe\|;\|&&\|earlier\|stale\|latest\|last run\|tail" 249-cited-part-of-a-command/reviews/*/*.md 249-cited-part-of-a-command/{decision,decisions}.md | cut -c1-350 | head -40
Exit: 0
Output:
    237-share-the-machine/reviews/round-2/behaviour.md:24:(M AGENTS.md, check.sh, docs/CONTRIBUTING.md, docs/REFERENCE.md, plugins/factory/README.md, factory.py, pyproject.toml, scripts/sdlc.py, tests/conftest.py, tests/factory_helpers.py; HEAD
    237-share-the-machine/reviews/round-2/test.md:11:  - R6, R7: `test_no_memory_reading_never_waits`, plus `test_a_test_never_reads_this_machines_memory`.
    ====249
    249-cited-part-of-a-command/reviews/round-1/docs.md:9:- Done well: the README states the safety limit, that `pytest … | tail` never passes a failed pytest, in the same place as the rule. It uses the same wording as the docstrings, and nothi
    249-cited-part-of-a-command/decision.md:10:- CONFIRM: D2: The build leaves the builder, resolver and behaviour prompts unchanged, because they already ask for the exact, unpiped call. The intent's Affected list names no prompt, and `test_th
    249-cited-part-of-a-command/decision.md:11:- CONFIRM: D3: The build matches a cited part with or without a `2>&1` on the call, so `pytest -q t.py` cites `pytest -q t.py 2>&1 | tail`. The intent doesn't mention `2>&1`, and the reviewers acce
    249-cited-part-of-a-command/reviews/round-1/code.md:8:  - `_part_exit()` keeps the guarantee that a failed `pytest … | tail` is never passed. The tests cover pipelines, `;`, `||`, mixed chains and the exit-masked cases.
    249-cited-part-of-a-command/reviews/round-1/code.md:11:- Correctness: every requirement in the intent has code and a test. I traced `a || b`, `a && b || c`, `a || b && c` and `x; a && b` through `_part_exit()` by hand, and each gave the rig
    249-cited-part-of-a-command/reviews/round-1/behaviour.md:5:- **Roles outside the builder and resolver:** a cited command counts as run when it is one stage of a `|` pipeline, or one command of a `;`, `&&` or `||` chain, in a call the sessio
    249-cited-part-of-a-command/reviews/round-1/behaviour.md:6:- **Builder and resolver:** a cited part is accepted only where the call's exit speaks for it. That means the last stage of a pipeline, or any command of an `&&` run that exited 0.
    249-cited-part-of-a-command/reviews/round-1/behaviour.md:7:- **Hidden failure:** a `pytest … | tail` that exited 0 is refused with the new "ran only as part of … whose exit doesn't tell for it" message.
    249-cited-part-of-a-command/decisions.md:3:- [x] D1 (builder round 1, default): A behaviour check's cited `pytest …` that ran only inside `pytest … | tail` counts as run, as the intent's draft answer says. Going ahead unless told otherwise.
    249-cited-part-of-a-command/decisions.md:4:  - OPTION: counts — matches how behaviour checks are judged today: their exits never stop a run, only commands that never ran or have no exit; a failure hidden by the pipe can't be seen
    249-cited-part-of-a-command/decisions.md:8:  - OPTION: unchanged — the prompts already say "exactly as you ran it" and "unpiped" (pinned by `test_the_evidence_prompts_ask_for_citations`); no extra cost on every run
    249-cited-part-of-a-command/decisions.md:10:  - WHY: the prompts already ask for it; this change makes the script tolerant where they slip
    249-cited-part-of-a-command/decisions.md:11:- [x] D3 (builder round 1, default): A cited part matches with or without a `2>&1` the call had (`pytest -q t.py` cites `pytest -q t.py 2>&1 | tail`). Going ahead unless told otherwise. → decided:
    249-cited-part-of-a-command/decisions.md:12:  - OPTION: drop `2>&1` when matching — it only merges output, so it doesn't change which command ran; agents leave it out when they cite
    249-cited-part-of-a-command/decisions.md:13:  - OPTION: match the part exactly — simpler, but the commonest piped call (`… 2>&1 | tail`) would still be "never ran it" for a behaviour check
    249-cited-part-of-a-command/decisions.md:14:  - WHY: the call shape the intent names, `pytest … | tail`, nearly always has `2>&1`
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 40

Command:
    cd /tmp/sdlc328/rev/249-cited-part-of-a-command && sed -n 1,12p decisions.md | cut -c1-700; sed -n 1,30p decision.md | cut -c1-500; cat intent.md | sed -n '/## Outcome/,/## Open/p' | head -40
Exit: 0
Output:
    - The evidence is still judged against the session's own record, never the reply's `exit:` lines
      (244).
    - A failed command must not pass behind a pipeline: `pytest … | tail` exits 0 when pytest failed.
      For `RUNS_THE_CHANGE` roles, a cited part is accepted only when the call's exit is that part's:
      the last stage of a pipeline, or any command of an `&&` chain that exited 0 as a whole.
    - Splitting respects quotes: a `|` inside `grep "a\|b"` is not a split point.
    - The no-record fallback (`read_evidence()`) is unchanged.

    ## Approach

    Add a helper that splits a call's command into its parts at unquoted `|`, `;`, `&&` and `||`
    (`shlex` tokenising, falling back to the whole command when it can't tokenise). In
    `evidence_problems()`, when a cited key matches no call, look for a call one of whose parts has
    that key. For roles outside `RUNS_THE_CHANGE` such a match counts as run. For the builder and the
    resolver it counts only where the call's exit speaks for that part (the last part of a pipeline, or
    the only part, or any part of an all-`&&` chain that exited 0); otherwise it is refused with a new
    message saying why ("ran only as part of `…`, whose exit doesn't tell for it: run it on its own").
    Tests for each shape, the quoted `|`, and the failed-pipeline case, with 248's round-2
    `behaviour.md` as the fixture to check against.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 41

Command:
    cd /tmp/sdlc328/rev/244-evidence-from-transcript && grep -n -i "exact\|part of\|a part\|absence\|grep exits\|exit 1\|negat\|non-zero\|nonzero\|failed run\|last run" reviews/*/*.md decisions.md spec.md notes.md intent.md | cut -c1-400 | head -40
Exit: 0
Output:
    intent.md:50:  command's last run exited 1, or the session never ran it.
    intent.md:51:- **Every evidence stop and mend names the exact command and the rule it broke.**
    intent.md:80:- Is the first slice (the mend names its problems) its own change, landed first, or part of this
    intent.md:82:- ~~What counts as a citation: the exact command string, a prefix, or an id the script gives each
    intent.md:83:  call?~~ Resolved: the exact command, whitespace collapsed, never a prefix (spec R8).
    intent.md:87:  non-zero exits are findings, not stops (spec R7).
    spec.md:57:- `` `<cmd>`: its last run has no exit (<why>) ``;
    spec.md:58:- for the builder and the resolver only, `` `<cmd>`: its last run exited <n> `` when `<n>` isn't 0.
    spec.md:60:A behaviour check's non-zero exit is its finding, never a problem. `test_a_typed_exit_never_passes` fails if a builder reply citing `./check.sh` with a typed `exit: 0` passes when the record's last run of `./check.sh` exited 1. `
    spec.md:62:R8. **What counts as a citation.** A citation matches a call only when the two are equal once runs of whitespace are collapsed. Both sides have been through `_own_folder()` and `_placeholders()` already. A prefix never matches, a
    spec.md:64:R9. **Today's parser is the fallback.** With no record, or an unvouched one, `evidence_problems()` returns exactly `read_evidence(text, where)`, so a reply filed before this change, or one whose record failed, is judged as before
    spec.md:70:R12. **The agents cite; they don't transcribe.** `agents/builder.md`, `agents/resolver.md` and `agents/reviewer-behaviour.md` ask for `## Evidence` as one `$ <command>` line per command a claim rests on, written exactly as it was
    spec.md:74:**Where the calls come from.** The stream `_claude()` already captures is the session's transcript as it ran: the same `tool_use` and `tool_result` entries Claude Code writes to disk, for exactly this run. A `--resume` streams on
    spec.md:80:- a non-zero exit;
    spec.md:87:Exit 0 is read only from `is_error: false`. A non-zero exit is read only from the leading `Exit code <n>` line. Anything else gives no exit, never a guessed one.
    spec.md:89:**Judging (R7, R8).** `evidence_problems()` takes the reply's path and role. It finds the record with `evidence_record()`, checks it with `vouched()`, and then either checks citations or calls `read_evidence()`. The builder and t
    spec.md:91:**The mend (R1).** For the builder and the behaviour reviewer, the problems are filtered by the reply's path, as the arbiter's already are (`p.startswith(where)`). The new `evidence` part reads roughly: "The script can't accept y
    spec.md:93:**The change-over.** A run in flight across the update has replies with no record. `read_evidence()` judges those exactly as today (R9). A new reply that still carries `exit:` lines and output is accepted: those lines are ignored
    spec.md:119:- **A non-zero exit as a stop for the behaviour check.** Its failing command is the evidence for its CHANGE.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 42

Command:
    cd /tmp/sdlc328/rev/216-autopilot && grep -n -i "own code\|its own\|factory.py.*land\|mixed\|serves\|origin:\|intent-writer\|stage: build\|stage: test\|held\|hold_causes\|hand.*back" reviews/*/*.md decision*.md decisions.md notes.md | cut -c1-330 | head -50
Exit: 0
Output:
    reviews/round-4/code.md:5:- **D8 (sensitive paths guarded):** `_default_guards()` (`autopilot.py:205`) adds the base branch's `[review] sensitive` paths to the policy and review docs and `irreversible`. It reads them from the base branch, s
    decision-1.md:12:- ESCALATED: D3: a spent debt or risk budget stops new waves, intents and trains, but changes already opened go on to `stage: test`. This is budget policy, and R27 and the dry run disagree.
    decision-1.md:17:- ESCALATED: D8: whether the default `guards` include `[review] sensitive`. This is security policy, and in this repo the sensitive paths include the run's own code.
    decision-1.md:25:- Look first at `plugins/factory/scripts/autopilot.py`, `autopilot_running()` and `take_markers()` in `factory.py`, and the sensitive paths `landing.py` and `closing.py`.
    reviews/round-4/test.md:6:  - `factory.py` takes the markers out of its own environment as it starts (`take_markers()`). Only `loop_env()` puts them back, for a loop's own children.
    reviews/round-4/test.md:10:- **Real subprocess path:** `test_a_real_step_passes_by_autopilot_and_an_agents_env_never_does` runs a real `run_step`. `answer --by autopilot` is refused with the lock free, refused under `agent_env()` while the
    reviews/round-4/test.md:16:  - The same test checks that a seed whose `Issue:` line can't be read is held, and that no intent agent ran for it.
    reviews/round-4/security.md:9:- Both path lists are read from the base branch through `factory._irreversible()` and `factory._sensitive()`, so a change can't loosen its own guards.
    reviews/round-4/security.md:19:**D10: what `--by autopilot` protects against. Documented as decided.** AGENTS.md, the factory README and the skill now say the marker stops a process from inheriting it by accident. They also say it is not a
    reviews/round-4/security.md:24:- `plugins/factory/scripts/factory.py`, which holds `take_markers()`, `autopilot_running()`, `agent_env()`, `land-check` and the records ledger;
    decision.md:14:- Then check `_default_guards()` (D8, sensitive paths held by default) and the `candidates()`/`open_wave()` handling of seeds that carry an `Issue:` line (D9, named in `--seeds` only, opened with `closes:`).
    decision.md:26:- UNDONE: pre-existing: plugins/factory/scripts/factory.py:4292: `_claude()` passes `TRAIN_RUN_ENV` on to the agent sessions a `train --run` starts (`train-resolve`, `land-fix`, which edit). So an agent's own `factory.py trai
    notes.md:17:  is taken on to `stage: test`, which the spec's dry run (`debt = 1`) asks for; a spent dollar cap
    notes.md:50:  both loop markers out of its own env as it starts (`take_markers()`), and only `loop_env()`, used
    notes.md:61:- [x] pre-existing: plugins/factory/scripts/factory.py:4292: `_claude()` passes `TRAIN_RUN_ENV` on to the agent sessions a `train --run` starts (`train-resolve`, `land-fix`, which edit). So an agent's own `factory.py train …` pa
    decisions.md:11:- [x] D3 (builder round 1, default): A spent debt or risk budget stops new waves, intents and trains, but changes already opened go on to `stage: test`; a spent dollar cap or hours starts no agent session at all. Going ahead
    decisions.md:35:  - WHY: the intent says autopilot never lands a change that breaks a guard, and can't loosen the run it's in. Sensitive paths are where a weakening is exploitable, and in this repo they include the run's own code.
    decisions.md:11:- [x] D3 (builder round 1, default): A spent debt or risk budget stops new waves, intents and trains, but changes already opened go on to `stage: test`; a spent dollar cap or hours starts no agent session at all. Going ahead
    decisions.md:35:  - WHY: the intent says autopilot never lands a change that breaks a guard, and can't loosen the run it's in. Sensitive paths are where a weakening is exploitable, and in this repo they include the run's own code.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 43

Command:
    cd /tmp/sdlc328/rev && echo ==145; grep -n -i "backtick\|REASON_RE\|unread\|no reason\|parse" 145-escalations-that-clear/reviews/*/*.md 145-escalations-that-clear/decision*.md | cut -c1-300 | head -12; echo ==134; grep -n -i "uncommitted\|working tree\|another session\|whole\|concurrent\|dirty\|stag" 134-register-never-conflicts/reviews/*/*.md 134-register-never-conflicts/{decision,decisions,notes,findings}.md | cut -c1-300 | head -15; echo ==107; grep -n -i "reconsider" 107-board-needs-you/reviews/*/*.md 107-board-needs-you/{decision,notes}.md | cut -c1-300 | head; echo ==105; grep -n -i "fence\|split_draft\|split" 105-factory-run-records/reviews/*/*.md 105-factory-run-records/{decision,findings}.md | cut -c1-300 | head; echo ==103; grep -n -i "recover" 103-landing-does-what-ship-does/reviews/*/*.md 103-landing-does-what-ship-does/{decision,decisions}.md | cut -c1-300 | head
Exit: 0
Output:
    107-board-needs-you/reviews/land-1/code.md:15:- `FACTORY_RECONSIDER` is pinned to `factory.RECONSIDER` in `tests/test_metrics.py`.
    107-board-needs-you/decision.md:16:- **Then `needs_of()` and `answered()` in `scripts/sdlc.py`.** They are the one set of rules that picks a card's column. Check them against R4 and R5: an empty ledger must give `read the escalation`, and a
    ==105
    105-factory-run-records/decision.md:19:- **`factory.py`: `split_draft()`'s fence tracker (`FENCE_MARK_RE`) and `cmd_decisions()`'s rewrite of a superseded line.** The rewrite must touch only the target line, and a rerun must change nothing.
    105-factory-run-records/decision.md:23:- IMPACT: minor — factory users get a new `write-spec` command, a `(supersedes D<n>)` form for defaults, and spec drafts that come through whole even with fenced code. `check --strict` stops flagging a
    105-factory-run-records/reviews/round-1/code.md:8:- **R1–R3:** `split_draft`, `_file_draft`, `agent --task spec` and `cmd_write_spec` match the spec. The fence tracker follows CommonMark: a fence closes only on the same character, at least
    105-factory-run-records/reviews/round-1/code.md:9:- **R5–R7:** `_supersede_refusal` covers all five cases, and its order of checks is sound. Marking happens only for a new line, so a rerun is idempotent because the text is already known. Th
    105-factory-run-records/reviews/round-1/code.md:15:- When the reply has no frontmatter but does hold a question separator, `split_draft` treats that `---` as the frontmatter's opening. The spec names this edge and the supervisor's scaffold
    ==103
    103-landing-does-what-ship-does/reviews/round-1/behaviour.misfiled.md:11:- R14: the skill description and README no longer say checks, cases and notes are shipped by hand. The remaining "by hand" mentions are about a change built by hand, o
    103-landing-does-what-ship-does/reviews/land-1/code.md:7:- **Requirements.** R1–R14 each have code and a test I could point to. I read `land_parts`, `land_message` (with `TICKED_RE`, `read_proposals` and `unrecovered`), `cmd_cases`, `cmd_ac
    103-landing-does-what-ship-does/reviews/land-1/code.md:10:- **Optional.** `unrecovered()` accepts a directory, a glob or a comma-separated list as covering a path. That is lenient. A test where a different directory leaves an irreversible p
    103-landing-does-what-ship-does/reviews/land-1/code.md:14:  - Every refusal for checks, cases and recovery comes before the first write in `cmd_land`.
    103-landing-does-what-ship-does/reviews/land-1/behaviour.unread.md:5:- The spec's end-to-end path is R13: a batch of three changes lands through `factory.py` alone. The three changes are one with `checks.md`, one with an undone note and one
    103-landing-does-what-ship-does/reviews/land-1/behaviour.unread.md:21:$ uv run --group dev pytest -q tests/test_land.py -k "factory_alone or recovery or carries_drops"
    103-landing-does-what-ship-does/reviews/round-1/code.md:6:  - This breaks R8's "a rerun writes no second seed and no second tick", and the recovery path R13 relies on.
    103-landing-does-what-ship-does/reviews/round-1/code.md:22:- **Optional:** `unrecovered()` accepts a glob or comma-separated subjects. That is lenient, and a test with an irreversible path covered only by a different directory would pin it.
    103-landing-does-what-ship-does/decision.md:7:- The reviewer's optional note, not a CHANGE: `unrecovered()` accepts a glob or a comma-separated list of subjects. That is lenient, and no test pins a `RECOVER` line whose glob covers a differe
    103-landing-does-what-ship-does/decision.md:15:3. `cmd_land`. Every refusal (R7 and the missing-`RECOVER` exclusion) should come before `_dispose()`, and `_dispose()` should write nothing twice on a rerun.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 44

Command:
    cd /tmp/sdlc328/rev && echo ==056; sed -n '/^## F1/,/^## F2/p' 056-ship-reads-rare-branches/findings.md | cut -c1-400; grep -n -i "decision.md\|factory.md" 056-ship-reads-rare-branches/{findings,notes}.md | cut -c1-250 | head; echo ==077; sed -n '/^## F4/,$p' 077-ship-resolves-conflicts/findings.md | cut -c1-500 | head -20; grep -n -i "unstaged\|stage\|git add" 077-ship-resolves-conflicts/findings.md | cut -c1-250|head; echo ==227; grep -n -i "grader\|eval\|never-reads" 227-docs-reviewer/reviews/*/*.md 227-docs-reviewer/decision.md | cut -c1-250 | head
Exit: 0
Output:
    test keeps what `preflight` names in step with the files, so only the pointer prose can drift.

    Evidence: tests/test_skills.py:716
    Class: a check intersected with what exists can't see what's missing (R9 covers full paths only)
    Disposition: recorded
    056-ship-reads-rare-branches/notes.md:14:| `factory.md` | 27 | 1,719 |
    ==077
    ## F4. [nit] [correctness] A merge that empties one of the branch's commits stops the resolution

    If merging a conflict leaves a commit with no changes of its own (the change made an edit the base
    also made), `git rebase --continue` refuses with "No changes", `resolve --continue` reports "the
    rebase won't go on", and conflict.md's second-refusal rule has ship abort and stop. Nothing is
    lost, but ship stops for nothing. The fix is `git rebase --skip` on that one answer, which needs
    care: the skipped commit may be the aside commit, which finish() then mustn't reset.

    Evidence: scripts/sdlc.py cmd_resolve's continue branch ("the rebase won't go on")
    Class: an edge of git's rebase the tests don't reach
    Disposition: recorded
    ==227
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 45

Command:
    grep -n "^## \|^### " .sdlc/REVIEW.md; awk '/ways this repo.s code fails/{p=1} p' .sdlc/REVIEW.md | head -80
Exit: 0
Output:
      step before it, and test it on the staged state, not the conflicted one.

    - **A finding counted for the wrong reviewer.** A factory agent's finding (`By:` a factory role)
      counted in a `Sdlc-Findings` key that means ship's review, or ship's own counted as an agent's:
      the retro would read a factory review as the person's. Every key but `agents=` counts no `By:`
      or `By: fresh` alone, and `AGENT_ROLES` is `factory.py`'s `REVIEWERS`; pinned by
      `test_the_trailer_never_counts_an_agent_finding` and `test_finding_by_names_every_factory_reviewer`
      (`tests/test_findings.py`).
    - **A doc's claim the change made false.** A sentence in `AGENTS.md`, `docs/REFERENCE.md`,
      `docs/CONTRIBUTING.md` or a README that names the function, the command or the rule this diff
      changed, and still says what it did before. Grep the docs for each name the diff touches.

    ## Pass 2 — Contract

    Does the change stay inside the invariants in `AGENTS.md` (`[docs] policy`), under
    *Invariants the tests enforce*? Check each one the diff comes near. If the change genuinely
    *needs* one to move, that's an edit to the policy with its own reasoning in `spec.md`, not a quiet
    exception.

    Two apply everywhere:

### Call 46

Command:
    ls templates/; cat templates/notes.md 2>/dev/null; git log --first-parent -3 --format=%h --grep="^Close" | head -1 | xargs -I{} git show {}^1 --stat | grep notes.md | head
Exit: 0
Output:
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.
     .sdlc/work/326-landing-step-memo/notes.md          |   20 +

### Call 47

Command:
    cd /tmp/sdlc328/repo && for id in 2026-11-22-37 2026-11-23-1 2026-12-04-28 2026-12-04-42 2026-12-04-45 2026-12-04-47 2026-12-04-59 2026-12-04-60 2026-12-07-1; do c=$(git log --first-parent --format=%h -S"[$id]" main -- .sdlc/work/inbox.md | tail -1); git show $c:.sdlc/work/inbox.md | grep -F "[$id]" | head -1; done
Exit: 0
Output:
    ## [2026-11-22-37] [bug] The board keeps a stale sdlc.py after a landing, and every card errors
    ## [2026-11-23-1] [bug] Land excludes a change whose RECOVER line covers its paths with a brace list or a note after a glob
    ## [2026-12-04-28] [bug] A landing rerun after a failed commit drops "Changed since its last review"
    ## [2026-12-04-42] [bug] A stop whose one mend is spent tells the person to rerun the build, which reads the same reply and stops again
    ## [2026-12-04-45] [bug] Ship's skill cases hit the environment the same way on two different changes
    ## [2026-12-04-47] [bug] A transient git index.lock during a train's commit is recorded as a refusal the loop won't retry
    ## [2026-12-04-59] [bug] The landing resolver's `sed -i -E` leaves `<file>-E` backups on macOS, which stop the train
    ## [2026-12-04-60] [bug] A train change marked failed stays failed after the fix its own refusal names, so the only way on is to eject it
    ## [2026-12-07-1] [bug] ship-behaviour's judge fails a run that wrote "Behaviour check: ran"
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 48

Command:
    cd /tmp/sdlc328/repo && for c in 014-ship-landing-edits 015-own-script-handoff; do s=$(git log --first-parent --format=%h --grep="^Close $c\$" main | head -1); git ls-tree -r --name-only $s^1 | grep "$c/intent.md" | head -1 | xargs -I{} git show $s^1:{} | grep -m1 '^tier'; git log -1 --format=%B $s | grep -c '^Sdlc-'; done
Exit: 0
Output:
    tier: 2
    10
    tier: 2
    10
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 49

Command:
    cd /tmp/sdlc328 && grep -rn "DROPPED" rev/*/reviews/*/verified.md | cut -c1-250; grep -n "D8" rev/216-autopilot/decisions.md | cut -c1-600; python3 -c "
    import json
    r=[x for x in json.load(open('fixed.json')) if x.get('reported','')>='2026-11-22']
    print(len(r), sum(1 for x in r if x['id'].startswith('2026-12-04')))"
Exit: 0
Output:
    rev/103-landing-does-what-ship-does/reviews/round-1/verified.md:1:- DROPPED: code: C1: plugins/factory/scripts/factory.py:2500: rerun after ship refuses is refused when checks and a carried seed exist — `accept_build` hashes only `_changed_
    31:- [x] D8 (security round 1, default): Should the default `[autopilot] guards` also include `[review] sensitive`? Assuming yes. The spec's default is policy doc, review doc and `[review] irreversible`, so a change touching a sensitive pat
    27 25
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 50

Command:
    cd /tmp/sdlc328 && sed -n 31p rev/216-autopilot/decisions.md | grep -o "→.*" | cut -c1-300; grep -n "D8" rev/216-autopilot/decision.md | cut -c1-300
Exit: 0
Output:
    → decided: the assumed default, confirmed
    3:**Why:** Round 4 is all `VERDICT: PASS` from code, test, security and behaviour. The full gate is green (3947 passed, 29 skipped). The three defaults the reviewers raised as unbuilt (D8, D9, D10) are now built and tested. Every ledger lin
    14:- Then check `_default_guards()` (D8, sensitive paths held by default) and the `candidates()`/`open_wave()` handling of seeds that carry an `Issue:` line (D9, named in `--seeds` only, opened with `closes:`).
    17:- `spec.md` R19 still gives the default guards as the docs plus `irreversible`. D8 adds `[review] sensitive`, so the spec text is out of date.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews

### Call 51

Command:
    grep -rln "REVIEW.md" tests/ | head; awk 'length > 100 {print FILENAME": "FNR": "length}' .sdlc/REVIEW.md
Exit: 0
Output:
    tests/test_retro.py
    tests/test_archive.py
    tests/test_board.py
    tests/test_readiness.py
    tests/test_setup_lifecycle.py
    tests/test_playbook.py
    tests/test_config_resolution.py
    tests/test_autopilot.py
    tests/test_defaults.py
    tests/test_feature_map.py
    .sdlc/REVIEW.md: 64: 101

### Call 52

Command:
    grep -n "def acceptance" -A30 scripts/sdlc.py | grep -n "cwd\|tmp\|clean\|status" | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 53

Command:
    uv run --quiet --script scripts/sdlc.py --help 2>&1 | grep -o "accept[^,]*" | head -3
Exit: 0
Output:
    accept
    accept
    acceptance checks in checks.md

### Call 54

Command:
    tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF '**A reader of what an agent writes, built for one shape.**' && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF '**A state an off-path end leaves that no step clears.**' && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "**A commit that stages what the change didn't write.**" && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "**Two versions of the plugin's code in one run.**"
Exit: 0
Output:
    (Bash completed with no output)

### Call 55

Command:
    git diff --quiet HEAD -- guide/review.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 56

Command:
    uv run --group dev pytest -q tests/test_defaults.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 106ms
    ........................................................................ [ 52%]
    .................................................................        [100%]
    137 passed in 2.50s

### Call 57

Command:
    rm -rf /tmp/sdlc328 && cd <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews && git status --short
Exit: 0
Output:
     M .sdlc/REVIEW.md
    ?? .sdlc/work/328-escapes-read-against-reviews/

