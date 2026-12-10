# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 45b94bb3-dbb9-46ce-bd42-d74d01c9afe5
Task: review

### Call 1

Command:
    ls -R .sdlc/work/328-escapes-read-against-reviews; git log --oneline -8; git status --short; git diff --stat main...HEAD
Exit: 0
Output:
    round-1.gate.md
    round-1.md

    .sdlc/work/328-escapes-read-against-reviews/runs:
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    8b72e366 Retire 2026-12-08-38
    7c247c18 Retire 2026-11-22-44
    8808a7f0 Close 326-landing-step-memo
    c6a6844a Each landing step asks git each fact once
    d47a56b8 Close 325-cases-from-base-tree
    42a1adb3 A host's cases scope and runner run from the base branch's own tree
    10083026 Close 323-checks-rerun-docs
    482ce153 Who runs a host's command and who reruns a change's checks, said truly everywhere
     M .sdlc/REVIEW.md
    ?? .sdlc/work/328-escapes-read-against-reviews/

### Call 2

Command:
    cd .sdlc/work/328-escapes-read-against-reviews; for f in intent.md checks.md notes.md build/round-1.gate.md build/round-1.md build/round-1.files runs/step.md; do echo "=== $f"; cat $f; done
Exit: 0
Output:
    **Checks added (`checks.md`):** one greps `.sdlc/REVIEW.md` for the four bullet titles; one confirms `guide/review.md` is unchanged. I ran both blocks and both pass. The doc tests also pass: `tests/test_defaults.py` and `tests/test_nothing_

    No decisions raised.

    - UNTESTABLE: none

    ## Evidence

    $ tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF '**A reader of what an agent writes, built for one shape.**' && tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF '**A state an off-path end leaves that no step clears.**' && tr -s '[:sp
    $ git diff --quiet HEAD -- guide/review.md
    $ uv run --group dev pytest -q tests/test_defaults.py tests/test_nothing_local.py
    === build/round-1.files
    2755e1dc3fb58edcd83d4793a4c401dc295e26dc3417b9997a4cc21bea56598e  .sdlc/REVIEW.md
    === runs/step.md
    STEP: review
    ROUND: 1
    LIMIT: 2
    REVIEWERS: code, behaviour, docs
    SINCE: 2026-12-10T07:50:39Z
    DEPTH: light

### Call 3

Command:
    git diff main
Exit: 0
Output:
    +  stop, not `minor`. The most frequent escape of 2026-11-22 to 2026-12-07: nine, from
    +  `244-evidence-from-transcript`, `249-cited-part-of-a-command` and three earlier factory changes.
    +- **A state an off-path end leaves that no step clears.** A run that ends off its main path (held
    +  by autopilot, stopped before the approver, escalated then answered, marked failed in a train)
    +  leaves a stage, a `Needs you` reason or an unticked default that only the main path's next step
    +  would clear, so `status`, the board or ship goes on showing or skipping it. For each new stop,
    +  hold or escalation, find the step that clears it on every way out, and the test that takes that
    +  way.
    +- **A commit that stages what the change didn't write.** Ship, land or close stages a file or the
    +  tree whole (everything uncommitted, untracked files included; the register as the main checkout
    +  holds it), and takes what another session or a tool left there: an untracked lock file, another
    +  session's half-filed seed. Stage only what the change or the step itself wrote, and refuse
    +  naming the rest.
    +- **Two versions of the plugin's code in one run.** A long-lived process (autopilot's loop, the
    +  board, a landing run from the base branch) keeps one version in memory while the steps it starts
    +  load another from disk: a change's own `sdlc.py` called by the base branch's `landing.py`, or a
    +  landed edit to `factory.py` run by the next step of the loop that landed it. Look for each
    +  process that outlives a landing, and what it calls by path afterwards.

     ## Pass 2 — Contract

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews && grep -n "def bugs_retro\|def escapes\|def _escapes\|def autonomy\|def _rework\|def closed_changes\|def retro(\|def bind\|def _bind" scripts/retro.py scripts/sdlc.py scripts/factory_records.py; git log main --format='%h %H %ad %s' --date=iso --grep='^Retrospective 2026-'
Exit: 0
Output:
    scripts/sdlc.py:7358:def closed_changes(
    scripts/factory_records.py:954:def autonomy_counts(show, listing) -> dict | None:
    scripts/retro.py:1822:    def escapes(way: str) -> dict:
    scripts/retro.py:3629:def _rework(
    scripts/retro.py:3909:def retro(home: Path, cfg: dict, today: date | None = None) -> dict:
    scripts/retro.py:4277:def bugs_retro(home: Path, cfg: dict, since: dict | None, changes: list[dict], today: date) -> dict:
    53830318 53830318f3da2f9168b8d86907c657fba1ea4477 2026-12-07 09:29:26 +0800 Retrospective 2026-12-07
    c4e14aa9 c4e14aa985b0ef9707e9bb68087156836a5d1650 2026-11-22 16:30:06 +0800 Retrospective 2026-11-22
    d5c8d837 d5c8d8377f0b6ae415c3fb9174234d3f1f8881f7 2026-11-20 12:21:33 +0800 Retrospective 2026-11-20
    40b6888d 40b6888da35eef59422273145b0dffb34af2c33d 2026-11-18 19:21:06 +0800 Retrospective 2026-11-18
    406010fb 406010fb40a894396e4425eaacc64f6a387141ee 2026-11-17 06:57:50 +0800 Retrospective 2026-11-17
    e2ab45ca e2ab45ca03f4a0b2697f7c30e09fd4b9c24e0b23 2026-11-04 16:36:55 +0800 Retrospective 2026-11-04
    97c84880 97c8488029e4c8efde6ceb547a7672aafc01c795 2026-10-26 20:59:51 +0800 Retrospective 2026-10-26
    a9ad7ee4 a9ad7ee4354cbce820ec9cc0658b053c2fef897a 2026-10-24 19:10:11 +0800 Retrospective 2026-10-24

### Call 5

Command:
    sed -n 1700,1900p scripts/retro.py; sed -n 4260,4380p scripts/retro.py; sed -n 3909,3975p scripts/retro.py; ls .sdlc/retros | tail -5
Exit: 0
Output:
            "today": today.isoformat(),
            "changes": changes,
            "dropped": dropped,
            "dropped_at_counts": dict(Counter(d.get("dropped_at", "unknown") for d in dropped)),
            "dropped_cost": dropped_cost(dropped),
            "problems": problems,
            "rework": rework,
            "rework_questions": questions,
            "open": [
                {
                    "name": f"{r['id']}-{r['slug']}",
                    "title": sdlc.TITLE_ID_RE.sub("", r["title"]),
                    "tier": r["tier"],
                    "stage": r["stage"],
                    "age_days": r.get("age_days"),
    2026-11-17.md
    2026-11-18.md
    2026-11-20.md
    2026-11-22.md
    2026-12-07.md

### Call 6

Command:
    grep -n "retro.py\|def _retro\|def load_config\|def _way\|def report_figures" scripts/sdlc.py scripts/retro.py | head -30; sed -n 4380,4440p scripts/retro.py
Exit: 0
Output:
                important_unknown += 1
                continue
            if seen["problems"]:  # what parsed is listed, but the count isn't known
                important_unknown += 1
            important += [
                {"change": rec["name"], **{k: f[k] for k in ("id", "pass", "title", "class",
                                                             "disposition", "by")}}
                for f in seen["findings"]
                if f["rank"] == "important"
            ]  # fmt: skip
        sources, review_unknown = _review_sources(changes, review)
        catches = _landing_catches(changes, review)

        def by_severity(rows: list[dict] | list[str]) -> dict[str, int]:
            counts = Counter(r if isinstance(r, str) else r.get("severity") or "unset" for r in rows)
            order = [w for w in words if counts[w]] + sorted(k for k in counts if k not in words)
            return {k: counts[k] for k in order}

        return {
            "reported": by_severity(list(reported.values())),

### Call 7

Command:
    S=$(mktemp -d) && echo $S && git clone -q <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews $S/clone && git -C $S/clone checkout -q -B main 53830318^ && sed -n 8170,8215p <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews/scripts/sdlc.py; sed -n 2874,2930p <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews/scripts/retro.py
Exit: 0
Output:
        ways = by_way(changes, process["lead"], cost.pop("_landed"), bugs, since, today)
        pipeline = _pipeline(home, changes, previous)
        shown = _surface(home, cfg, changes, since) if surface else None
        last = _last_rows(home, since)
        card = scorecard(
            process, autonomy, ways, cost, workarounds, shown if sdlc._own_repo(home) else None,
            last["scorecard"],
        )  # fmt: skip
        return {
            "since": since, "changes": changes, "dropped": dropped, "bases": bases, "rows": rows,
            "paths": paths, "diffs": diffs, "rework": rework, "questions": questions, "bugs": bugs,
            "previous": previous, "value": value, "process": process,
            "metrics": metrics_summary(changes, cfg["metrics"]["stop_allowance"]),
            "cost": cost, "by_way": ways, "autonomy": autonomy, "spec": spec,
            "pipeline": pipeline, "workarounds": workarounds,
            "spend": _spend(home, cfg, changes, diffs), "surface": shown, "scorecard": card,
            "experience_last": last["experience"],
            "hosts": hosts_figures(home, since),
            "problems": [*unread, *unnamed, *unknown],
        }  # fmt: skip

### Call 8

Command:
    sed -n 1,15p scripts/sdlc.py; sed -n 954,1000p scripts/factory_records.py; grep -n "def _autonomy" -A40 scripts/retro.py; sed -n 1486,1500p scripts/retro.py; sed -n 7358,7440p scripts/sdlc.py
Exit: 0
Output:
                    _git(home, "show", "-s", "--format=%B", drop_sha)
                )
                found.append(rec)
        return found


    def _release_tag(rel: dict, version: str) -> tuple[str | None, str | None]:
        """The tag `release.tag` names for `version`, or why it can't: a host's template is input,
        and bad input is reported rather than raised."""
        try:
            return rel["tag"].format(version=version), None
        except (KeyError, IndexError, ValueError):
            return None, f"release.tag {rel['tag']!r} may hold only {{version}}"


    def _adoption_commit(home: Path) -> str | None:
        """The commit that first added `.sdlc/config.toml`: where the repo took the plugin up. The
        oldest add, `log`'s last line, since `-1 --reverse` limits before it reverses."""
        out = _git(home, "log", "--diff-filter=A", "--format=%h", "--", f"{HOST_DIR}/config.toml")
        return out.splitlines()[-1] if out else None

### Call 9

Command:
    cat > <tmp>/tmp.uvY6Yj1SZ1/read.py <<'EOF'
    import importlib.util, sys, collections
    from datetime import date
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("s", sys.argv[1]); s = importlib.util.module_from_spec(spec)
    sys.dont_write_bytecode = True
    spec.loader.exec_module(s)
    r = s.retro
    home = Path(sys.argv[2]); cfg = s.load_config(home)[0]
    since = s.last_retrospective(home, "main")
    win = s.closed_changes(home, since["sha"], "main")
    allc = s.closed_changes(home, None, "main")
    b = r.bugs_retro(home, cfg, since, win, date(2026, 12, 7))
    print("window", len(win), "factory", sum(r._way(c) == "factory" for c in win), "rate", b["rate"]["window"], b["rate"]["previous"])
    wn = {c["name"] for c in win}
    def asked(c):
        k = s.factory_records.autonomy_counts(*r._records_at(home, c))
        if k is None: return None
        return k["blocking"]["answered"] + k["defaults"]["kept"] + k["defaults"]["changed"] + k["looks"]["seen"] + k["looks"]["checked"]
    byname = {c["name"]: c for c in allc}
    total = 0
    for n, row in sorted(b["escapes"].items()):
        c = byname[n]
        total += row["bugs"]
        print(n, row["bugs"], row["tier"], row["way"], "inwin" if n in wn else "older", c["close_date"], "asked", asked(c), [e["id"] for e in row["escaped"]])
    print("total", total, "unattributed", b.get("unattributed"))
    # per-change questions, with and without escapes
    every = collections.Counter()
    for x in [*s.bug_entries(home, s.severities(home, cfg))[0]]:
        if x["introduced_by"] not in (None, "", "unknown"): every[x["introduced_by"]] += 0
    attr = []
    for c in allc:
        for f in ((c.get("metrics") or {}).get("fixes") or {}).values(): attr.append(f)
    attr += s.bug_entries(home, s.severities(home, cfg))[0]
    per = collections.defaultdict(list)
    for f in attr:
        by = f.get("introduced_by")
        if by and by != "unknown":
            n = next((n for n in byname if s.names_change(n, str(by))), None)
            if n: per[n].append(str(f.get("reported")))
    fac = [(c, asked(c)) for c in allc if r._way(c) == "factory"]
    def show(label, rows):
        for has in (True, False):
            sub = [a for c, a in rows if bool(per.get(c["name"])) == has and a is not None]
            print(label, "with" if has else "without", len(sub), round(sum(sub)/len(sub), 2) if sub else None, "zero", sum(a == 0 for a in sub))
    show("window", [x for x in fac if x[0]["name"] in wn])
    for t in (1, 2):
        show(f"tier{t}", [x for x in fac if str(x[0]["tier"]) == str(t)])
    groups = collections.defaultdict(list)
    for c, _ in fac:
        rt = (c.get("metrics") or {}).get("runtime") or {}
        groups[str(rt.get("plugin") or rt.get("sdlc") or "unrec") if rt else "unrec"].append(c)
    def within(c):
        return sum(1 for d in per.get(c["name"], []) if d != "unknown" and (date.fromisoformat(d) - date.fromisoformat(c["close_date"])).days <= 15)
    for k, cs in sorted(groups.items()):
        e = sum(len(per.get(c["name"], [])) for c in cs); w = sum(within(c) for c in cs)
        print("ver", k, len(cs), e, w, collections.Counter(str(((c.get("metrics") or {}).get("runtime") or {}).get("claude")) for c in cs))
    print("runtime sample", (win[-1].get("metrics") or {}).get("runtime"))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 10

Command:
    uv run --no-project --quiet --with python-frontmatter --with PyYAML python <tmp>/tmp.uvY6Yj1SZ1/read.py <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews/scripts/sdlc.py <tmp>/tmp.uvY6Yj1SZ1/clone
Exit: 1
Output:
    window 51 factory 51 rate {'escapes': 20, 'changes': 51, 'rate': 0.39, 'by_way': {'factory': {'escapes': 16, 'changes': 51, 'rate': 0.31}, 'manual': {'escapes': 4, 'changes': 0, 'rate': None}, 'unknown': {'escapes': 0, 'changes': 0, 'rate':
    Traceback (most recent call last):
      File "<tmp>/tmp.uvY6Yj1SZ1/read.py", line 21, in <module>
        for n, row in sorted(b["escapes"].items()):
                             ^^^^^^^^^^^^^^^^^^
    AttributeError: 'list' object has no attribute 'items'

### Call 11

Command:
    sed -n 4440,4500p scripts/retro.py
Exit: 0
Output:
        change whose commit carries `Sdlc-Findings` too. A change whose findings.md wasn't read is
        counted in `unknown`, never as a review that found nothing."""
        order = ("ship", "fresh", *sdlc.SHIP_PASSES, *sdlc.AGENT_ROLES)
        rows: dict[str, dict] = {}
        unknown = 0
        for rec in changes:
            seen = review(rec["name"])
            if seen["state"] != "file":
                unknown += 1
                continue
            found = {f.get("by") or "ship" for f in seen["findings"]}
            if rec.get("findings") is not None:
                found.add("ship")
            for source in found:
                row = rows.setdefault(source, {"changes": 0, **dict.fromkeys(REVIEW_KINDS, 0)})
                row["changes"] += 1
            for f in seen["findings"]:
                row = rows[f.get("by") or "ship"]
                row[f["rank"]] += 1
                row["wrong"] += f["disposition"] == "wrong"

### Call 12

Command:
    uv run --no-project --quiet --with python-frontmatter --with PyYAML python -c 'import sys,pathlib; p=pathlib.Path(sys.argv[1]); p.write_text(p.read_text().replace("sorted(b[\"escapes\"].items()):", "[(x[\"change\"], x) for x in b[\"escapes\"]]:"), newline="\n")' <tmp>/tmp.uvY6Yj1SZ1/read.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 13

Command:
    grep -n 'x\["change"\]' <tmp>/tmp.uvY6Yj1SZ1/read.py
Exit: 0
Output:
    21:for n, row in [(x["change"], x) for x in b["escapes"]]:

### Call 14

Command:
    uv run --no-project --quiet --with python-frontmatter --with PyYAML python <tmp>/tmp.uvY6Yj1SZ1/read.py <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews/scripts/sdlc.py <tmp>/tmp.uvY6Yj1SZ1/clone
Exit: 0
Output:
    107-board-needs-you 1 2 factory older 2026-11-17 asked 0 ['2026-12-04-39']
    134-register-never-conflicts 1 2 factory older 2026-11-18 asked 0 ['2026-12-04-11']
    145-escalations-that-clear 1 2 factory older 2026-11-18 asked 0 ['2026-12-04-19']
    216-autopilot 3 2 factory older 2026-11-21 asked 10 ['2026-12-04-23', '2026-12-04-31', '2026-12-04-43']
    227-docs-reviewer 1 2 factory older 2026-11-22 asked 0 ['2026-11-22-40']
    237-share-the-machine 1 2 factory inwin 2026-12-02 asked 3 ['2026-12-04-2']
    244-evidence-from-transcript 3 2 factory inwin 2026-12-04 asked 1 ['2026-12-04-24', '2026-12-04-29', '2026-12-04-40']
    249-cited-part-of-a-command 3 1 factory inwin 2026-12-04 asked 0 ['2026-12-04-33', '2026-12-04-41', '2026-12-04-44']
    total 20 unattributed 9
    window with 3 1.33 zero 1
    window without 48 0.23 zero 40
    tier1 with 2 1.0 zero 1
    tier1 without 94 0.52 zero 64
    tier2 with 18 1.28 zero 10
    tier2 without 82 0.61 zero 59
    ver 1.10.0 36 2 2 Counter({'2.1.311': 36})
    ver 1.11.0 26 4 4 Counter({'2.1.311': 24, '2.1.311,2.1.323': 2})
    ver 1.12.0 51 7 7 Counter({'2.1.332': 37, '2.1.326,2.1.331': 11, '2.1.323': 2, '2.1.326,2.1.330': 1})
    ver unrec 83 13 8 Counter({'None': 83})
    runtime sample {'claude': '2.1.332', 'models': 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet', 'plugin': '1.12.0'}

### Call 15

Command:
    cat > <tmp>/tmp.uvY6Yj1SZ1/recs.py <<'EOF'
    import subprocess, sys, re
    repo = sys.argv[1]
    def git(*a):
        return subprocess.run(["git", "-C", repo, *a], capture_output=True, encoding="utf-8", errors="replace").stdout
    log = git("log", "main", "--first-parent", "--format=%H %s")
    close = {l.split(" ", 2)[2]: l.split()[0] for l in log.splitlines() if l.split(" ", 1)[1].startswith("Close ")}
    names = "014-ship-landing-edits 015-own-script-handoff 056-ship-reads-rare-branches 077-ship-resolves-conflicts 103-landing-does-what-ship-does 105-factory-run-records 107-board-needs-you 134-register-never-conflicts 145-escalations-that-clear 216-autopilot 227-docs-reviewer 237-share-the-machine 244-evidence-from-transcript 249-cited-part-of-a-command".split()
    for n in names:
        at = close[n] + "^"
        d = f".sdlc/work/{n}"
        files = git("ls-tree", "-r", "--name-only", at, d).split()
        tier = re.search(r"^tier: *(\S+)", git("show", f"{at}:{d}/intent.md"), re.M)
        depth = re.search(r"^DEPTH: *(\S+)", git("show", f"{at}:{d}/runs/step.md"), re.M)
        dropped = [(f[len(d)+1:], l[:120]) for f in files if f.endswith(".md") for l in git("show", f"{at}:{f}").splitlines() if l.startswith("- DROPPED:")]
        print(n, "tier", tier and tier[1], "depth", depth and depth[1], "findings.md", f"{d}/findings.md" in files, "dropped", dropped)
    for n, pat in [("244-evidence-from-transcript", r"first line|\bF2\b|\bF8\b"), ("249-cited-part-of-a-command", r"\bD2\b"), ("216-autopilot", r"\bD8\b"), ("077-ship-resolves-conflicts", r"\bF4\b")]:
        at = close[n] + "^"
        d = f".sdlc/work/{n}"
        for f in git("ls-tree", "-r", "--name-only", at, d).split():
            if re.search(r"(findings|decisions|decision|verified|code)\.md$", f):
                for l in git("show", f"{at}:{f}").splitlines():
                    if re.search(pat, l):
                        print(f[len(".sdlc/work/"):], "|", l[:420])
    bugs = {}
    for l in git("log", "main", "--format=%H %s").splitlines():
        pass
    text = git("show", "main:.sdlc/work/inbox.md")
    heads = re.split(r"^## ", text, flags=re.M)
    for h in heads:
        if "[bug]" in h.split("\n")[0] and ("2026-12-04-" in h.split("\n")[0] or "2026-11-22-4" in h.split("\n")[0]):
            print("BUG", h.split("\n")[0][:60], "| host" if re.search(r"Origin: *host", h) else "| -", re.findall(r"Introduced by: *(\S+)", h))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 16

Command:
    uv run --no-project --quiet python <tmp>/tmp.uvY6Yj1SZ1/recs.py <tmp>/tmp.uvY6Yj1SZ1/clone
Exit: 0
Output:
    244-evidence-from-transcript/decision.md | - code (nit): `cited_commands()` cuts a multi-line cited command, such as a heredoc, at its first line.
    244-evidence-from-transcript/findings.md | ## F2. [nit] [correctness] `cited_commands()` joins a continuation line only when the previous line ends in `\`.
    244-evidence-from-transcript/findings.md | plugins/factory/scripts/factory.py:139: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first line
    244-evidence-from-transcript/findings.md | ## F8. [nit] [correctness] `cited_commands()` joins a continuation line only when the previous line ends in `\`.
    244-evidence-from-transcript/findings.md | plugins/factory/scripts/factory.py:2038: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first lin
    244-evidence-from-transcript/reviews/round-1/code.md | - NIT: plugins/factory/scripts/factory.py:139: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cu
    244-evidence-from-transcript/reviews/round-2/code.md | - NIT: plugins/factory/scripts/factory.py:2038: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is c
    249-cited-part-of-a-command/decision.md | - CONFIRM: D2: The build leaves the builder, resolver and behaviour prompts unchanged, because they already ask for the exact, unpiped call. The intent's Affected list names no prompt, and `test_the
    249-cited-part-of-a-command/decisions.md | - [x] D2 (builder round 1, default): Leave the builder, resolver and behaviour prompts unchanged: no new line asking them to cite the call exactly as they ran it. Going ahead unless told otherwise.
    216-autopilot/decision.md | **Why:** Round 4 is all `VERDICT: PASS` from code, test, security and behaviour. The full gate is green (3947 passed, 29 skipped). The three defaults the reviewers raised as unbuilt (D8, D9, D10) are now built an
    216-autopilot/decision.md | - Then check `_default_guards()` (D8, sensitive paths held by default) and the `candidates()`/`open_wave()` handling of seeds that carry an `Issue:` line (D9, named in `--seeds` only, opened with `closes:`).
    216-autopilot/decision.md | - `spec.md` R19 still gives the default guards as the docs plus `irreversible`. D8 adds `[review] sensitive`, so the spec text is out of date.
    216-autopilot/decisions.md | - [x] D8 (security round 1, default): Should the default `[autopilot] guards` also include `[review] sensitive`? Assuming yes. The spec's default is policy doc, review doc and `[review] irreversible`, so a chang
    216-autopilot/findings.md | ## F12. [nit] [correctness] R19 still gives the default guards as the docs plus `irreversible`, but D8 added `sensitive`.
    216-autopilot/findings.md | `.sdlc/work/216-autopilot/spec.md`: R19 still gives the default guards as the docs plus `irreversible`, but D8 added `sensitive`. The spec should be brought in line with the ledger
    216-autopilot/reviews/round-4/code.md | Round 4 built the D8, D9 and D10 answers from `decisions.md`, and each is done. The gate record `build/round-4.gate.md` reads `GATE: PASS`. I read the code and the tests, and ran 9 named tests, which
    216-autopilot/reviews/round-4/code.md | - **D8 (sensitive paths guarded):** `_default_guards()` (`autopilot.py:205`) adds the base branch's `[review] sensitive` paths to the policy and review docs and `irreversible`. It reads them from the
    216-autopilot/reviews/round-4/code.md | - NIT: `.sdlc/work/216-autopilot/spec.md`: R19 still gives the default guards as the docs plus `irreversible`, but D8 added `sensitive`. The spec should be brought in line with the ledger {docs S low}
    077-ship-resolves-conflicts/findings.md | ## F4. [nit] [correctness] A merge that empties one of the branch's commits stops the resolution
    BUG [2026-11-22-40] [bug] Ship case's never-reads-a-branch grade | - ['227-docs-reviewer']

### Call 17

Command:
    S=<tmp>/tmp.uvY6Yj1SZ1/clone; git -C $S show main:.sdlc/work/inbox.md | grep -n -B2 -A8 '2026-12-04-18\]' | head -40; git -C $S log main -1 --format='%h %s' -- .sdlc/work/inbox.md; for n in 014-ship-landing-edits 015-own-script-handoff; do h=$(git -C $S log main --format=%h --grep="^Close $n\$"); echo "== $n $h"; git -C $S show $h^:.sdlc/work/$n/intent.md | head -12; git -C $S show -s --format=%B $h | grep Sdlc; done
Exit: 0
Output:
    Sdlc-Totals: elapsed=28 agent=14 response=14 away=0 blocked=0 stops=8 required=5 target=6 allowance=1 permission=2 ship_runs=2 reenter=0 in=140 cache_create=101132 cache_read=14181076 out=47591
    Sdlc-Stage: intent segments=1 elapsed=4 agent=2 response=2 response_median=1 away=0 blocked=0 gate=1 question=1 extra=0 permission=1 reply=approve checks=0 checks_failed=0 edits=code:1 in=26 cache_create=13329 cache_read=2065346 out=6764
    Sdlc-Stage: design segments=1 elapsed=8 agent=2 response=6 response_median=3 away=0 blocked=0 gate=1 question=0 extra=1 permission=0 reply=approve checks=0 checks_failed=0 edits=code:1 in=20 cache_create=15001 cache_read=1686645 out=10238
    Sdlc-Stage: build segments=1 elapsed=7 agent=5 response=2 response_median=2 away=0 blocked=0 gate=1 question=0 extra=0 permission=1 reply=approve checks=1 checks_failed=0 edits=code:6,doc:8,plan:1,test:1 in=48 cache_create=37210 cache_read=
    Sdlc-Stage: ship segments=1 elapsed=8 agent=5 response=3 response_median=0 away=0 blocked=0 gate=1 question=0 extra=1 permission=0 reply=approve checks=2 checks_failed=0 edits=code:1,test:1 in=38 cache_create=31750 cache_read=4376630 out=10
    Sdlc-Stage: close segments=1 elapsed=0 agent=0 response=0 response_median=0 away=0 blocked=0 gate=1 question=0 extra=0 permission=0 reply=approve checks=0 checks_failed=0 edits=- in=8 cache_create=3842 cache_read=813398 out=583
    Sdlc-Rework: spec_edits=0 spec_lines=0 plan_edits=1 plan_lines=63 revise=1 reenter=0 check_fail_first=0 check_fail=0 ship_reruns=1 written=477 final=227 rewrite=210
    Sdlc-Happy: intent=yes design=yes build=yes test=unknown ship=no close=yes first=4 of=5
    == 015-own-script-handoff 5f17f8e2
    fatal: path '.sdlc/work/015-own-script-handoff/intent.md' does not exist in '5f17f8e2^'
    Sdlc-Mode: manual
    Sdlc-Coverage: transcripts=13 stages=intent,design,build,ship,close
    Sdlc-Totals: elapsed=28 agent=13 response=11 away=0 blocked=0 stops=8 required=5 target=6 allowance=1 permission=2 ship_runs=1 reenter=0 in=80 cache_create=61675 cache_read=11485456 out=41078
    Sdlc-Stage: intent segments=1 elapsed=6 agent=1 response=5 response_median=2 away=0 blocked=0 gate=1 question=1 extra=0 permission=1 reply=approve checks=0 checks_failed=0 edits=code:1 in=16 cache_create=9885 cache_read=1985034 out=6079
    Sdlc-Stage: design segments=1 elapsed=5 agent=2 response=4 response_median=2 away=0 blocked=0 gate=1 question=0 extra=1 permission=0 reply=approve checks=0 checks_failed=0 edits=code:1 in=10 cache_create=6506 cache_read=1190155 out=10474
    Sdlc-Stage: build segments=1 elapsed=7 agent=4 response=0 response_median=0 away=0 blocked=0 gate=1 question=0 extra=0 permission=1 reply=approve checks=1 checks_failed=0 edits=code:5,doc:3,plan:1,test:2 in=20 cache_create=24170 cache_read=
    Sdlc-Stage: ship segments=1 elapsed=9 agent=6 response=3 response_median=1 away=0 blocked=0 gate=1 question=0 extra=1 permission=0 reply=approve checks=3 checks_failed=0 edits=code:1,test:1 in=28 cache_create=17916 cache_read=4458116 out=10
    Sdlc-Stage: close segments=1 elapsed=0 agent=0 response=0 response_median=0 away=0 blocked=0 gate=1 question=0 extra=0 permission=0 reply=approve checks=0 checks_failed=0 edits=- in=6 cache_create=3198 cache_read=702915 out=466
    Sdlc-Rework: spec_edits=0 spec_lines=0 plan_edits=1 plan_lines=59 revise=1 reenter=0 check_fail_first=0 check_fail=0 ship_reruns=0 written=498 final=248 rewrite=200
    Sdlc-Happy: intent=yes design=yes build=yes test=unknown ship=no close=yes first=4 of=5

### Call 18

Command:
    S=<tmp>/tmp.uvY6Yj1SZ1/clone; for h in 77edb876 5f17f8e2; do git -C $S ls-tree -r --name-only $h^ | grep -E '^work/01[45]-'; git -C $S grep -h '^tier:' $h^ -- 'work/014-*/intent.md' 'work/015-*/intent.md'; git -C $S show -s --format=%B $h^ | grep Sdlc-; done; git -C $S grep -c 'Introduced by:' main -- .sdlc; git -C $S log main --format='%h %s' --grep='^File 2026-12-04' 
Exit: 0
Output:
    d6651f9f File 2026-12-04-32
    ada30d5b File 2026-12-04-31
    5b066179 File 2026-12-04-29, 2026-12-04-30
    fb4aa2a4 File 2026-12-04-24
    d570c771 File 2026-12-04-23
    870c2a8d File 2026-12-04-19
    eff948d4 File 2026-12-04-18
    29f9b418 File 2026-12-04-17
    5d0fc446 File 2026-12-04-16
    1482c77d File 2026-12-04-15
    f19f9e30 File 2026-12-04-14
    bdd01e57 File 2026-12-04-13
    6b3f4347 File 2026-12-04-12
    a9d3dbdd File 2026-12-04-11
    eaeeb13b File 2026-12-04-10
    f8f6bcc6 File 2026-12-04-9
    782746d7 File 2026-12-04-8
    ebd92503 File 2026-12-04-3
    62bcafd4 File 2026-12-04-2
    c2fbaec0 File 2026-12-04-1

### Call 19

Command:
    cat > <tmp>/tmp.uvY6Yj1SZ1/orig.py <<'EOF'
    import subprocess, sys, re
    repo = sys.argv[1]
    def git(*a):
        return subprocess.run(["git", "-C", repo, *a], capture_output=True, encoding="utf-8", errors="replace").stdout
    seen = {}
    for sha in git("log", "main", "--reverse", "--format=%H", "--grep=^File 2026-1").split():
        text = git("show", f"{sha}:.sdlc/work/inbox.md")
        for block in re.split(r"\n(?=\s*(?:- |## |### ))", text):
            m = re.search(r"(2026-(?:11-2[2-9]|12-0\d)-\d+)", block.split("\n")[0])
            if m and "[bug]" in block.split("\n")[0]:
                seen[m[1]] = block
    ids = "12-04-18 12-04-48 12-04-30 12-04-9 12-04-3 12-04-46 12-04-39 12-04-11 12-04-19 12-04-23 12-04-31 12-04-43 11-22-40 12-04-2 12-04-24 12-04-29 12-04-40 12-04-33 12-04-41 12-04-44".split()
    found = [i for i in ids if "2026-" + i in seen]
    host = [i for i in found if re.search(r"Origin:\s*host", seen["2026-" + i])]
    print("found", len(found), "of", len(ids), "host", len(host), host)
    print(seen.get("2026-12-04-40", "")[:600])
    for n, ids_ in [("244-evidence-from-transcript", ("F2", "F8")), ("077-ship-resolves-conflicts", ("F4",))]:
        sha = git("log", "main", "--format=%H", f"--grep=^Close {n}$").strip()
        text = git("show", f"{sha}^:.sdlc/work/{n}/findings.md")
        for block in re.split(r"\n(?=## )", text):
            if block.split(".")[0].replace("## ", "") in ids_:
                print(n, block)
    EOF
    uv run --no-project --quiet python <tmp>/tmp.uvY6Yj1SZ1/orig.py <tmp>/tmp.uvY6Yj1SZ1/clone
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2038: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first line. Such a cite reads as "never ran". The me

    Evidence: plugins/factory/scripts/factory.py:2038
    Class: code review, round 2
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: code

    077-ship-resolves-conflicts ## F4. [nit] [correctness] A merge that empties one of the branch's commits stops the resolution

    If merging a conflict leaves a commit with no changes of its own (the change made an edit the base
    also made), `git rebase --continue` refuses with "No changes", `resolve --continue` reports "the
    rebase won't go on", and conflict.md's second-refusal rule has ship abort and stop. Nothing is
    lost, but ship stops for nothing. The fix is `git rebase --skip` on that one answer, which needs
    care: the skipped commit may be the aside commit, which finish() then mustn't reset.

    Evidence: scripts/sdlc.py cmd_resolve's continue branch ("the rebase won't go on")
    Class: an edge of git's rebase the tests don't reach
    Disposition: recorded

### Call 20

Command:
    cat >> <tmp>/tmp.uvY6Yj1SZ1/read.py <<'EOF'
    older = [c for c, _ in fac if "2026-11-17" <= c["close_date"] <= "2026-11-22" and c["name"] not in wn]
    print("older", len(older), sum(len(per.get(c["name"], [])) for c in older), sum(within(c) for c in older))
    rep = {}
    for f in attr + [f for c in allc for f in ((c.get("metrics") or {}).get("fixes") or {}).values()]:
        pass
    ids = {}
    for c in win:
        for i, f in ((c.get("metrics") or {}).get("fixes") or {}).items():
            if str(f.get("reported")) >= since["date"]: ids[i] = 1
    for x in s.bug_entries(home, s.severities(home, cfg))[0]:
        if str(x["reported"]) >= since["date"]: ids[x["id"]] = 1
    print("reported", sum(b["reported"].values()), "known ids", len(ids), "on 12-04", sum(i.startswith("2026-12-04") for i in ids))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 21

Command:
    uv run --no-project --quiet --with python-frontmatter --with PyYAML python <tmp>/tmp.uvY6Yj1SZ1/read.py <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews/scripts/sdlc.py <tmp>/tmp.uvY6Yj1SZ1/clone
Exit: 0
Output:
    145-escalations-that-clear 1 2 factory older 2026-11-18 asked 0 ['2026-12-04-19']
    216-autopilot 3 2 factory older 2026-11-21 asked 10 ['2026-12-04-23', '2026-12-04-31', '2026-12-04-43']
    227-docs-reviewer 1 2 factory older 2026-11-22 asked 0 ['2026-11-22-40']
    237-share-the-machine 1 2 factory inwin 2026-12-02 asked 3 ['2026-12-04-2']
    244-evidence-from-transcript 3 2 factory inwin 2026-12-04 asked 1 ['2026-12-04-24', '2026-12-04-29', '2026-12-04-40']
    249-cited-part-of-a-command 3 1 factory inwin 2026-12-04 asked 0 ['2026-12-04-33', '2026-12-04-41', '2026-12-04-44']
    total 20 unattributed 9
    window with 3 1.33 zero 1
    window without 48 0.23 zero 40
    tier1 with 2 1.0 zero 1
    tier1 without 94 0.52 zero 64
    tier2 with 18 1.28 zero 10
    tier2 without 82 0.61 zero 59
    ver 1.10.0 36 2 2 Counter({'2.1.311': 36})
    ver 1.11.0 26 4 4 Counter({'2.1.311': 24, '2.1.311,2.1.323': 2})
    ver 1.12.0 51 7 7 Counter({'2.1.332': 37, '2.1.326,2.1.331': 11, '2.1.323': 2, '2.1.326,2.1.330': 1})
    ver unrec 83 13 8 Counter({'None': 83})
    runtime sample {'claude': '2.1.332', 'models': 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet', 'plugin': '1.12.0'}
    older 145 19 14
    reported 29 known ids 29 on 12-04 25

### Call 22

Command:
    uv run --group dev pytest -q tests/test_defaults.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 52%]
    .................................................................        [100%]
    137 passed in 1.09s

### Call 23

Command:
    git -C <path-to-clone>/.claude/worktrees/328-escapes-read-against-reviews status --short
Exit: 0
Output:
     M .sdlc/REVIEW.md
    ?? .sdlc/work/328-escapes-read-against-reviews/

## Run 2

Session: 16bed5b4-c9e3-46d4-a7fe-b02517f55b52
Task: mend

### Call 1

Command:
    ls -R .sdlc/work/328-escapes-read-against-reviews; git log --oneline -5; git status --short; git diff main...HEAD --stat
Exit: 0
Output:
    .sdlc/work/328-escapes-read-against-reviews/reviews/round-1:
    behaviour.md
    code.md
    docs.md

    .sdlc/work/328-escapes-read-against-reviews/runs:
    builder.sessions
    costs.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    stopped.md
    8b72e366 Retire 2026-12-08-38
    7c247c18 Retire 2026-11-22-44
    8808a7f0 Close 326-landing-step-memo
    c6a6844a Each landing step asks git each fact once
    d47a56b8 Close 325-cases-from-base-tree
     M .sdlc/REVIEW.md
    ?? .sdlc/work/328-escapes-read-against-reviews/

### Call 2

Command:
    git diff
Exit: 0
Output:
    +  stop, not `minor`. The most frequent escape of 2026-11-22 to 2026-12-07: nine, from
    +  `244-evidence-from-transcript`, `249-cited-part-of-a-command` and three earlier factory changes.
    +- **A state an off-path end leaves that no step clears.** A run that ends off its main path (held
    +  by autopilot, stopped before the approver, escalated then answered, marked failed in a train)
    +  leaves a stage, a `Needs you` reason or an unticked default that only the main path's next step
    +  would clear, so `status`, the board or ship goes on showing or skipping it. For each new stop,
    +  hold or escalation, find the step that clears it on every way out, and the test that takes that
    +  way.
    +- **A commit that stages what the change didn't write.** Ship, land or close stages a file or the
    +  tree whole (everything uncommitted, untracked files included; the register as the main checkout
    +  holds it), and takes what another session or a tool left there: an untracked lock file, another
    +  session's half-filed seed. Stage only what the change or the step itself wrote, and refuse
    +  naming the rest.
    +- **Two versions of the plugin's code in one run.** A long-lived process (autopilot's loop, the
    +  board, a landing run from the base branch) keeps one version in memory while the steps it starts
    +  load another from disk: a change's own `sdlc.py` called by the base branch's `landing.py`, or a
    +  landed edit to `factory.py` run by the next step of the loop that landed it. Look for each
    +  process that outlives a landing, and what it calls by path afterwards.

     ## Pass 2 — Contract

### Call 3

Command:
    grep -nE "^def (bugs_retro|escapes|_bind|bind|_escapes|bugs|retro_bounds|autonomy)|bugs_retro\(|escapes\(" scripts/retro.py | head -40; grep -nE "def _retro_module|def _load_retro|retro\.py|def closed_changes|def retro\b|def retro\(" scripts/sdlc.py | head -30; git log main --format='%H %ci %s' --grep='^Retrospective ' | head -4
Exit: 0
Output:
    1791:    with its `missing_because`; and `escapes`, `bugs_retro()`'s rate by way. A median with `n` 0
    1822:    def escapes(way: str) -> dict:
    1840:        "escapes": {way: escapes(way) for way in WAYS},
    2904:    bugs = bugs_retro(home, cfg, since, changes, today)
    4277:def bugs_retro(home: Path, cfg: dict, since: dict | None, changes: list[dict], today: date) -> dict:
    7358:def closed_changes(
    8175:    """This module's own names, read when retro.py uses them, so a test's stand-in reaches it."""
    8181:def _load_retro():
    8182:    """`scripts/retro.py`, the retrospective's readers, by path like `metrics.py`. Unlike it,
    8184:    spec = importlib.util.spec_from_file_location("sdlc_retro", PLUGIN_DIR / "scripts" / "retro.py")
    53830318f3da2f9168b8d86907c657fba1ea4477 2026-12-07 09:29:26 +0800 Retrospective 2026-12-07
    c4e14aa985b0ef9707e9bb68087156836a5d1650 2026-11-22 16:30:06 +0800 Retrospective 2026-11-22
    d5c8d8377f0b6ae415c3fb9174234d3f1f8881f7 2026-11-20 12:21:33 +0800 Retrospective 2026-11-20
    40b6888da35eef59422273145b0dffb34af2c33d 2026-11-18 19:21:06 +0800 Retrospective 2026-11-18

### Call 4

Command:
    mktemp -d
Exit: 0
Output:
    <tmp>/tmp.C5gn1EQpx1

### Call 5

Command:
    git clone --quiet --no-checkout . <tmp>/tmp.C5gn1EQpx1/clone && git -C <tmp>/tmp.C5gn1EQpx1/clone checkout --quiet -B main 53830318f3da2f9168b8d86907c657fba1ea4477^
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    grep -n -A45 "^def _autonomy(\|^def _way(" scripts/retro.py; grep -n -A30 "^def autonomy_counts(" scripts/factory_records.py; grep -nE "^def (load_config|last_retrospective|closed_changes|names_change|bug_entries)" -A8 scripts/sdlc.py
Exit: 0
Output:
    --
    7358:def closed_changes(
    7359-    home: Path, since: str | None, trunk: str | None, read: bool = True
    7360-) -> list[dict]:
    7361-    """Every change closed on the base branch `trunk` after `since` (all of it when None), oldest
    7362-    first, from history alone: each `Close NNN-slug` commit on the base's first-parent line names
    7363-    one, and its parent, the change's own commit, holds the intent. First parent only: close
    7364-    fast-forwards, so the base's own line is every change in order. `read=False` skips the
    7365-    intents, for a count. Each record adds the `Close` commit's sha and date (`close_sha`,
    7366-    `close_date`); `sha` is the change's own commit. The release loop reads it from the last tag,
    --
    8371:def last_retrospective(home: Path, trunk: str | None) -> dict | None:
    8372-    """The newest retrospective, the boundary of the next one."""
    8373-    return next(iter(retrospectives(home, trunk)), None)
    8374-
    8375-
    8376-def _release_tags(home: Path, cfg: dict, since: dict | None) -> list[dict]:
    8377-    """The release tags on the base branch after the last retrospective, oldest first."""
    8378-    trunk = cfg["git"]["base"]
    8379-    if not trunk:

### Call 7

Command:
    cat > <tmp>/tmp.C5gn1EQpx1/count.py <<'EOF'
    import importlib.util, sys, re, collections, subprocess
    from datetime import date
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("s", sys.argv[1]); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
    home = Path(sys.argv[2]); cfg = s.load_config(home)[0]; R = s.retro
    since = s.last_retrospective(home, "main")
    changes = s.closed_changes(home, since["sha"], "main")
    bugs = R.bugs_retro(home, cfg, since, changes, date(2026, 12, 7))
    print("since", since["date"], "window changes", len(changes), "unattributed", bugs["unattributed"])
    print("rate", {k: v for k, v in bugs.items() if k in ("rate", "escape_rate")})
    esc = bugs["escapes"]
    items = esc.items() if isinstance(esc, dict) else [(e["change"], e) for e in esc]
    names = {c["name"] for c in changes}
    hist = {c["name"]: c for c in s.closed_changes(home, None, "main")}
    open_bugs = {b["id"]: b for b in s.bug_entries(home, s.severities(home, cfg))[0]}
    total = inwin = 0
    for name, row in sorted(items):
        total += row["bugs"]; inwin += row["bugs"] if name in names else 0
        print(name, row["tier"], row["way"], "inwindow" if name in names else "older", hist[name]["close_date"], [b["id"] for b in row["escaped"]])
    print("escapes", total, "from window", inwin)

    def asked(rec):
        c = s.factory_records.autonomy_counts(*R._records_at(home, rec))
        if c is None: return None
        return c["blocking"]["answered"] + c["defaults"]["kept"] + c["defaults"]["changed"] + c["looks"]["seen"] + c["looks"]["checked"]

    attributed = collections.Counter(); dated = collections.defaultdict(list)
    ever = [(i, f) for r in hist.values() for i, f in ((r.get("metrics") or {}).get("fixes") or {}).items()]
    for i, f in ever + list(open_bugs.items()):
        by = str(f.get("introduced_by") or "")
        if by in ("", "unknown", "None"): continue
        n = next((n for n in hist if s.names_change(n, by)), None)
        if n: attributed[n] += 1; dated[n].append(str(f.get("reported")))
    asks = {n: asked(r) for n, r in hist.items()}
    fac = [n for n in hist if asks[n] is not None]
    winesc = {n for n, _ in items}
    def mean(g): return (len(g), round(sum(asks[n] for n in g) / len(g), 2) if g else None, sum(asks[n] == 0 for n in g))
    wf = [n for n in fac if n in names]
    print("window factory with/without (n, per change, asked nothing)", mean([n for n in wf if attributed[n]]), mean([n for n in wf if not attributed[n]]))
    for t in ("2", "1"):
        g = [n for n in fac if str(hist[n]["tier"]) == t]
        print("tier", t, mean([n for n in g if attributed[n]]), mean([n for n in g if not attributed[n]]))
    print("introducers factory", mean([n for n in winesc if n in fac]), "tier2 introducers", sum(str(hist[n]["tier"]) == "2" for n in winesc), len(winesc), "window tier2", sum(str(c["tier"]) == "2" for c in changes))
    def within(n):
        return sum((d := s._days_between(hist[n]["close_date"], x)) is not None and d <= 15 for x in dated[n])
    rows = collections.defaultdict(list)
    for n in fac:
        rt = (hist[n].get("metrics") or {}).get("runtime") or {}
        rows[str(rt.get("plugin") or rt.get("sdlc") or (rt if not rt else sorted(rt.items())))].append(n)
    for k, g in sorted(rows.items()):
        print("runtime", k[:200], len(g), sum(attributed[n] for n in g), sum(within(n) for n in g))
    old = [n for n in fac if "2026-11-17" <= hist[n]["close_date"] <= "2026-11-22" and n not in names]
    for label, g in (("window", wf), ("11-17..22", old)):
        print(label, len(g), sum(attributed[n] for n in g), sum(within(n) for n in g))
    EOF
    uv run --no-project --quiet --with python-frontmatter --with PyYAML python <tmp>/tmp.C5gn1EQpx1/count.py "$PWD"/scripts/sdlc.py <tmp>/tmp.C5gn1EQpx1/clone
Exit: 0
Output:
    105-factory-run-records 2 factory older 2026-11-17 ['2026-12-04-46']
    107-board-needs-you 2 factory older 2026-11-17 ['2026-12-04-39']
    134-register-never-conflicts 2 factory older 2026-11-18 ['2026-12-04-11']
    145-escalations-that-clear 2 factory older 2026-11-18 ['2026-12-04-19']
    216-autopilot 2 factory older 2026-11-21 ['2026-12-04-23', '2026-12-04-31', '2026-12-04-43']
    227-docs-reviewer 2 factory older 2026-11-22 ['2026-11-22-40']
    237-share-the-machine 2 factory inwindow 2026-12-02 ['2026-12-04-2']
    244-evidence-from-transcript 2 factory inwindow 2026-12-04 ['2026-12-04-24', '2026-12-04-29', '2026-12-04-40']
    249-cited-part-of-a-command 1 factory inwindow 2026-12-04 ['2026-12-04-33', '2026-12-04-41', '2026-12-04-44']
    escapes 20 from window 7
    window factory with/without (n, per change, asked nothing) (3, 1.33, 1) (48, 0.23, 40)
    tier 2 (18, 1.28, 10) (82, 0.61, 59)
    tier 1 (2, 1.0, 1) (94, 0.52, 64)
    introducers factory (10, 1.5, 6) tier2 introducers 11 14 window tier2 23
    runtime 1.10.0 36 2 2
    runtime 1.11.0 26 4 4
    runtime 1.12.0 51 7 7
    runtime {} 83 13 8
    window 51 7 7
    11-17..22 145 19 14

### Call 8

Command:
    cat > <tmp>/tmp.C5gn1EQpx1/records.py <<'EOF'
    import importlib.util, sys, re, collections, subprocess
    from datetime import date
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("s", sys.argv[1]); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
    home = Path(sys.argv[2]); cfg = s.load_config(home)[0]
    def git(*a):
        return subprocess.run(["git", "-C", str(home), *a], capture_output=True, encoding="utf-8", errors="replace").stdout
    hist = {c["name"]: c for c in s.closed_changes(home, None, "main")}
    print("runtime sample", hist["244-evidence-from-transcript"]["metrics"].get("runtime"))
    combos = collections.Counter(str(sorted((c.get("metrics") or {}).get("runtime", {}).items())) for c in hist.values() if (c.get("metrics") or {}).get("mode") == "factory")
    for k, v in sorted(combos.items()): print(v, k)
    intro = "014 015 056 077 103 105 107 134 145 216 227 237 244 249".split()
    for num in intro:
        name = next(n for n in hist if n.startswith(num + "-")); sha = hist[name]["sha"]
        files = git("ls-tree", "-r", "--name-only", sha, "--", f".sdlc/work/{name}", f"work/{name}").split()
        intent = next((f for f in files if f.endswith("/intent.md")), None)
        tier = re.search(r"^tier:\s*(\S+)", git("show", f"{sha}:{intent}"), re.M) if intent else None
        step = next((f for f in files if f.endswith("runs/step.md")), None)
        depth = re.search(r"DEPTH:\s*(\S+)", git("show", f"{sha}:{step}")) if step else None
        dropped = []
        for f in files:
            if f.endswith(".md"):
                dropped += [f"{f.split(name + '/')[1]}: {l[:90]}" for l in git("show", f"{sha}:{f}").splitlines() if l.startswith("- DROPPED:")]
        print(name, "tier", tier and tier[1], "depth", depth and depth[1], "findings.md", any(f.endswith("findings.md") for f in files), "dropped", dropped)
    bugs = s.bug_entries(home, s.severities(home, cfg))[0]
    win = {b["id"]: b for b in bugs if b["reported"] and b["reported"] >= "2026-11-22"}
    for r in hist.values():
        for i, f in ((r.get("metrics") or {}).get("fixes") or {}).items():
            if str(f.get("reported")) >= "2026-11-22" and str(f.get("reported")) != "unknown": win.setdefault(i, f)
    print("reported", len(win), "of 12-04", sum(i.startswith("2026-12-04") for i in win))
    ids = "12-04-18 12-04-48 12-04-30 12-04-9 12-04-3 12-04-46 12-04-39 12-04-11 12-04-19 12-04-23 12-04-31 12-04-43 11-22-40 12-04-2 12-04-24 12-04-29 12-04-40 12-04-33 12-04-41 12-04-44".split()
    reg = git("log", "main", "-p", "--format=", "--", ".sdlc/work/inbox.md")
    origin = {}
    blocks = re.split(r"\n(?=\+(?:- |## ))", reg)
    for i in ids:
        full = "2026-" + i
        for b in blocks:
            if re.match(r"\+(?:- |## ).*" + re.escape(full) + r"(?!\d)", b):
                m = re.search(r"Origin:\s*(\S+)", b)
                if m: origin[full] = m[1]; break
    print("origins", len(origin), collections.Counter(origin.values()))
    EOF
    uv run --no-project --quiet --with python-frontmatter --with PyYAML python <tmp>/tmp.C5gn1EQpx1/records.py "$PWD"/scripts/sdlc.py <tmp>/tmp.C5gn1EQpx1/clone
Exit: 0
Output:
    1 [('claude', '2.1.326,2.1.330'), ('models', 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet'), ('plugin', '1.12.0')]
    11 [('claude', '2.1.326,2.1.331'), ('models', 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet'), ('plugin', '1.12.0')]
    37 [('claude', '2.1.332'), ('models', 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet'), ('plugin', '1.12.0')]
    83 []
    014-ship-landing-edits tier 2 depth None findings.md False dropped []
    015-own-script-handoff tier 2 depth None findings.md False dropped []
    056-ship-reads-rare-branches tier 2 depth None findings.md True dropped []
    077-ship-resolves-conflicts tier 2 depth None findings.md True dropped []
    103-landing-does-what-ship-does tier 2 depth None findings.md False dropped ['reviews/round-1/verified.md: - DROPPED: code: C1: plugins/factory/scripts/factory.py:2500: rerun after ship refuses is ']
    105-factory-run-records tier 2 depth None findings.md True dropped []
    107-board-needs-you tier 2 depth None findings.md False dropped []
    134-register-never-conflicts tier 2 depth None findings.md True dropped []
    145-escalations-that-clear tier 2 depth None findings.md True dropped []
    216-autopilot tier 2 depth full findings.md True dropped []
    227-docs-reviewer tier 2 depth light findings.md True dropped []
    237-share-the-machine tier 2 depth full findings.md True dropped []
    244-evidence-from-transcript tier 2 depth full findings.md True dropped []
    249-cited-part-of-a-command tier 1 depth light findings.md True dropped []
    reported 31 of 12-04 25
    origins 11 Counter({'host': 10, 'host`': 1})

### Call 9

Command:
    cat > <tmp>/tmp.C5gn1EQpx1/lines.py <<'EOF'
    import importlib.util, sys, re, collections, subprocess
    from datetime import date
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("s", sys.argv[1]); s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
    home = Path(sys.argv[2]); cfg = s.load_config(home)[0]
    def git(*a):
        return subprocess.run(["git", "-C", str(home), *a], capture_output=True, encoding="utf-8", errors="replace").stdout
    since = s.last_retrospective(home, "main")
    changes = s.closed_changes(home, since["sha"], "main")
    bugs = s.retro.bugs_retro(home, cfg, since, changes, date(2026, 12, 7))
    print({k: bugs[k] for k in bugs if k in ("reported",)})
    ids = [b["id"] for r in (bugs["escapes"].values() if isinstance(bugs["escapes"], dict) else bugs["escapes"]) for b in r["escaped"]]
    found = collections.Counter(); host = []
    for i in ids:
        sha = git("log", "main", "--format=%H", f"--grep=^File .*{i}\\b").split()
        if not sha: print("no File commit", i); continue
        added = git("show", "--format=", sha[-1], "--", ".sdlc/work/inbox.md").splitlines()
        on = False
        for l in added:
            if not l.startswith("+"): continue
            t = l[1:]
            if re.match(r"(- |#{2,3} )", t): on = i in t
            if on and "Origin:" in t: found[t.split("Origin:")[1].strip()[:20]] += 1; break
    print("origins", found)
    hist = {c["name"]: c for c in s.closed_changes(home, None, "main")}
    for num, pat in (("244", r"\bF2\b|\bF8\b"), ("077", r"\bF4\b"), ("249", r"\bD2\b"), ("216", r"\bD8\b")):
        name = next(n for n in hist if n.startswith(num + "-")); sha = hist[name]["sha"]
        for f in git("ls-tree", "-r", "--name-only", sha, "--", f".sdlc/work/{name}").split():
            if f.endswith(("findings.md", "decisions.md")):
                for l in git("show", f"{sha}:{f}").splitlines():
                    if re.search(pat, l): print(num, f.rsplit("/", 1)[1], l[:330])
    EOF
    uv run --no-project --quiet --with python-frontmatter --with PyYAML python <tmp>/tmp.C5gn1EQpx1/lines.py "$PWD"/scripts/sdlc.py <tmp>/tmp.C5gn1EQpx1/clone
Exit: 0
Output:
    {'reported': {'high': 7, 'med': 13, 'low': 9}}
    origins Counter({'host': 9, "host` isn't carried ": 1})
    244 findings.md ## F2. [nit] [correctness] `cited_commands()` joins a continuation line only when the previous line ends in `\`.
    244 findings.md ## F8. [nit] [correctness] `cited_commands()` joins a continuation line only when the previous line ends in `\`.
    077 findings.md ## F4. [nit] [correctness] A merge that empties one of the branch's commits stops the resolution
    249 decisions.md - [x] D2 (builder round 1, default): Leave the builder, resolver and behaviour prompts unchanged: no new line asking them to cite the call exactly as they ran it. Going ahead unless told otherwise. → decided: the assumed de
    216 decisions.md - [x] D8 (security round 1, default): Should the default `[autopilot] guards` also include `[review] sensitive`? Assuming yes. The spec's default is policy doc, review doc and `[review] irreversible`, so a change touching a
    216 findings.md ## F12. [nit] [correctness] R19 still gives the default guards as the docs plus `irreversible`, but D8 added `sensitive`.
    216 findings.md `.sdlc/work/216-autopilot/spec.md`: R19 still gives the default guards as the docs plus `irreversible`, but D8 added `sensitive`. The spec should be brought in line with the ledger

### Call 10

Command:
    cat > <tmp>/tmp.C5gn1EQpx1/more.py <<'EOF'
    import re, subprocess, sys
    home = sys.argv[1]
    def git(*a):
        return subprocess.run(["git", "-C", home, *a], capture_output=True, encoding="utf-8", errors="replace").stdout
    for sha in git("log", "main", "--format=%H", "--grep=^File 2026-12-0[4]").split():
        lines = git("show", "--format=", sha, "--", ".sdlc/work/inbox.md").splitlines()
        for n, l in enumerate(lines):
            if "host` isn't carried" in l:
                start = max(i for i in range(n + 1) if re.match(r"\+(- |#{2,3} )", lines[i]))
                end = next((i for i in range(start + 1, len(lines)) if re.match(r"\+(- |#{2,3} )", lines[i])), len(lines))
                print("\n".join(lines[start:end]))
    for num, heads in (("244-evidence-from-transcript", ("## F2.", "## F8.")), ("077-ship-resolves-conflicts", ("## F4.",))):
        sha = git("log", "main", "--first-parent", "--format=%H", f"--grep=^Close {num}$").split()[0]
        text = git("show", f"{sha}^1:.sdlc/work/{num}/findings.md")
        for h in heads:
            i = text.index(h); j = text.find("\n## ", i + 1)
            print(num, text[i : j if j > 0 else None])
    EOF
    uv run --no-project --quiet python <tmp>/tmp.C5gn1EQpx1/more.py <tmp>/tmp.C5gn1EQpx1/clone
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2038: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first line. Such a cite reads as "never ran". The me

    Evidence: plugins/factory/scripts/factory.py:2038
    Class: code review, round 2
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: code

    077-ship-resolves-conflicts ## F4. [nit] [correctness] A merge that empties one of the branch's commits stops the resolution

    If merging a conflict leaves a commit with no changes of its own (the change made an edit the base
    also made), `git rebase --continue` refuses with "No changes", `resolve --continue` reports "the
    rebase won't go on", and conflict.md's second-refusal rule has ship abort and stop. Nothing is
    lost, but ship stops for nothing. The fix is `git rebase --skip` on that one answer, which needs
    care: the skipped commit may be the aside commit, which finish() then mustn't reset.

    Evidence: scripts/sdlc.py cmd_resolve's continue branch ("the rebase won't go on")
    Class: an edge of git's rebase the tests don't reach
    Disposition: recorded

### Call 11

Command:
    uv run --group dev pytest -q tests/test_defaults.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 52%]
    .................................................................        [100%]
    137 passed in 1.13s

### Call 12

Command:
    uv run --no-project --quiet --with python-frontmatter --with PyYAML python <tmp>/tmp.C5gn1EQpx1/count.py "$PWD"/scripts/sdlc.py <tmp>/tmp.C5gn1EQpx1/clone
Exit: 0
Output:
    105-factory-run-records 2 factory older 2026-11-17 ['2026-12-04-46']
    107-board-needs-you 2 factory older 2026-11-17 ['2026-12-04-39']
    134-register-never-conflicts 2 factory older 2026-11-18 ['2026-12-04-11']
    145-escalations-that-clear 2 factory older 2026-11-18 ['2026-12-04-19']
    216-autopilot 2 factory older 2026-11-21 ['2026-12-04-23', '2026-12-04-31', '2026-12-04-43']
    227-docs-reviewer 2 factory older 2026-11-22 ['2026-11-22-40']
    237-share-the-machine 2 factory inwindow 2026-12-02 ['2026-12-04-2']
    244-evidence-from-transcript 2 factory inwindow 2026-12-04 ['2026-12-04-24', '2026-12-04-29', '2026-12-04-40']
    249-cited-part-of-a-command 1 factory inwindow 2026-12-04 ['2026-12-04-33', '2026-12-04-41', '2026-12-04-44']
    escapes 20 from window 7
    window factory with/without (n, per change, asked nothing) (3, 1.33, 1) (48, 0.23, 40)
    tier 2 (18, 1.28, 10) (82, 0.61, 59)
    tier 1 (2, 1.0, 1) (94, 0.52, 64)
    introducers factory (10, 1.5, 6) tier2 introducers 11 14 window tier2 23
    runtime 1.10.0 36 2 2
    runtime 1.11.0 26 4 4
    runtime 1.12.0 51 7 7
    runtime {} 83 13 8
    window 51 7 7
    11-17..22 145 19 14

### Call 13

Command:
    uv run --no-project --quiet --with python-frontmatter --with PyYAML python <tmp>/tmp.C5gn1EQpx1/records.py "$PWD"/scripts/sdlc.py <tmp>/tmp.C5gn1EQpx1/clone
Exit: 0
Output:
    1 [('claude', '2.1.326,2.1.330'), ('models', 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet'), ('plugin', '1.12.0')]
    11 [('claude', '2.1.326,2.1.331'), ('models', 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet'), ('plugin', '1.12.0')]
    37 [('claude', '2.1.332'), ('models', 'claude-opus-5-5,claude-sonnet-5-5,opus,sonnet'), ('plugin', '1.12.0')]
    83 []
    014-ship-landing-edits tier 2 depth None findings.md False dropped []
    015-own-script-handoff tier 2 depth None findings.md False dropped []
    056-ship-reads-rare-branches tier 2 depth None findings.md True dropped []
    077-ship-resolves-conflicts tier 2 depth None findings.md True dropped []
    103-landing-does-what-ship-does tier 2 depth None findings.md False dropped ['reviews/round-1/verified.md: - DROPPED: code: C1: plugins/factory/scripts/factory.py:2500: rerun after ship refuses is ']
    105-factory-run-records tier 2 depth None findings.md True dropped []
    107-board-needs-you tier 2 depth None findings.md False dropped []
    134-register-never-conflicts tier 2 depth None findings.md True dropped []
    145-escalations-that-clear tier 2 depth None findings.md True dropped []
    216-autopilot tier 2 depth full findings.md True dropped []
    227-docs-reviewer tier 2 depth light findings.md True dropped []
    237-share-the-machine tier 2 depth full findings.md True dropped []
    244-evidence-from-transcript tier 2 depth full findings.md True dropped []
    249-cited-part-of-a-command tier 1 depth light findings.md True dropped []
    reported 31 of 12-04 25
    origins 11 Counter({'host': 10, 'host`': 1})

### Call 14

Command:
    uv run --no-project --quiet --with python-frontmatter --with PyYAML python <tmp>/tmp.C5gn1EQpx1/lines.py "$PWD"/scripts/sdlc.py <tmp>/tmp.C5gn1EQpx1/clone
Exit: 0
Output:
    {'reported': {'high': 7, 'med': 13, 'low': 9}}
    origins Counter({'host': 9, "host` isn't carried ": 1})
    244 findings.md ## F2. [nit] [correctness] `cited_commands()` joins a continuation line only when the previous line ends in `\`.
    244 findings.md ## F8. [nit] [correctness] `cited_commands()` joins a continuation line only when the previous line ends in `\`.
    077 findings.md ## F4. [nit] [correctness] A merge that empties one of the branch's commits stops the resolution
    249 decisions.md - [x] D2 (builder round 1, default): Leave the builder, resolver and behaviour prompts unchanged: no new line asking them to cite the call exactly as they ran it. Going ahead unless told otherwise. → decided: the assumed de
    216 decisions.md - [x] D8 (security round 1, default): Should the default `[autopilot] guards` also include `[review] sensitive`? Assuming yes. The spec's default is policy doc, review doc and `[review] irreversible`, so a change touching a
    216 findings.md ## F12. [nit] [correctness] R19 still gives the default guards as the docs plus `irreversible`, but D8 added `sensitive`.
    216 findings.md `.sdlc/work/216-autopilot/spec.md`: R19 still gives the default guards as the docs plus `irreversible`, but D8 added `sensitive`. The spec should be brought in line with the ledger

### Call 15

Command:
    uv run --no-project --quiet python <tmp>/tmp.C5gn1EQpx1/more.py <tmp>/tmp.C5gn1EQpx1/clone
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2038: `cited_commands()` joins a continuation line only when the previous line ends in `\`. A cited multi-line command, such as a heredoc, is cut at its first line. Such a cite reads as "never ran". The me

    Evidence: plugins/factory/scripts/factory.py:2038
    Class: code review, round 2
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: code

    077-ship-resolves-conflicts ## F4. [nit] [correctness] A merge that empties one of the branch's commits stops the resolution

    If merging a conflict leaves a commit with no changes of its own (the change made an edit the base
    also made), `git rebase --continue` refuses with "No changes", `resolve --continue` reports "the
    rebase won't go on", and conflict.md's second-refusal rule has ship abort and stop. Nothing is
    lost, but ship stops for nothing. The fix is `git rebase --skip` on that one answer, which needs
    care: the skipped commit may be the aside commit, which finish() then mustn't reset.

    Evidence: scripts/sdlc.py cmd_resolve's continue branch ("the rebase won't go on")
    Class: an edge of git's rebase the tests don't reach
    Disposition: recorded

### Call 16

Command:
    git -C <tmp>/tmp.C5gn1EQpx1/clone grep -h -e "^- \[.\] D8 " "main^{/^Close 216-autopilot\$}^1" -- .sdlc/work/216-autopilot/decisions.md
Exit: 128
Output:
    fatal: unable to resolve revision: main^{/^Close 216-autopilot$}^1

### Call 17

Command:
    git -C <tmp>/tmp.C5gn1EQpx1/clone grep -h -e "^- \[.\] D8 " "main^{/^Close 216-autopilot}^1" -- .sdlc/work/216-autopilot/decisions.md
Exit: 0
Output:
    - [x] D8 (security round 1, default): Should the default `[autopilot] guards` also include `[review] sensitive`? Assuming yes. The spec's default is policy doc, review doc and `[review] irreversible`, so a change touching a sensitive path l

### Call 18

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/REVIEW.md
    ?? .sdlc/work/328-escapes-read-against-reviews/

### Call 19

Command:
    git diff
Exit: 0
Output:
    +  stop, not `minor`. The most frequent escape of 2026-11-22 to 2026-12-07: nine, from
    +  `244-evidence-from-transcript`, `249-cited-part-of-a-command` and three earlier factory changes.
    +- **A state an off-path end leaves that no step clears.** A run that ends off its main path (held
    +  by autopilot, stopped before the approver, escalated then answered, marked failed in a train)
    +  leaves a stage, a `Needs you` reason or an unticked default that only the main path's next step
    +  would clear, so `status`, the board or ship goes on showing or skipping it. For each new stop,
    +  hold or escalation, find the step that clears it on every way out, and the test that takes that
    +  way.
    +- **A commit that stages what the change didn't write.** Ship, land or close stages a file or the
    +  tree whole (everything uncommitted, untracked files included; the register as the main checkout
    +  holds it), and takes what another session or a tool left there: an untracked lock file, another
    +  session's half-filed seed. Stage only what the change or the step itself wrote, and refuse
    +  naming the rest.
    +- **Two versions of the plugin's code in one run.** A long-lived process (autopilot's loop, the
    +  board, a landing run from the base branch) keeps one version in memory while the steps it starts
    +  load another from disk: a change's own `sdlc.py` called by the base branch's `landing.py`, or a
    +  landed edit to `factory.py` run by the next step of the loop that landed it. Look for each
    +  process that outlives a landing, and what it calls by path afterwards.

     ## Pass 2 — Contract

### Call 20

Command:
    uv run --group dev pytest -q tests/test_defaults.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 52%]
    .................................................................        [100%]
    137 passed in 1.10s

