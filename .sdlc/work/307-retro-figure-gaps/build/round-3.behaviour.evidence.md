# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7a9d0451-850c-44dd-b3ac-ec83d881dd59
Task: review

### Call 1

Command:
    ls .sdlc/work/307-retro-figure-gaps .sdlc/work/307-retro-figure-gaps/build .sdlc/work/307-retro-figure-gaps/reviews/* && git log --oneline -8 && git status --short
Exit: 0
Output:
    de576a95 The landing reads a wrapped recovery line, vouches the records it trusts, and closes five small gaps
    4e8fa754 Close 306-status-seed-groups
    3ea01c94 Status names build only for a seed no draft holds, and a theme's group takes its bugs and nits
    e9ff2b25 Close 299-module-tidy-up
    01bdb9bd The factory's modules are all under the Windows rules and the heat indicator, and the park's copies read their source
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/spec/SKILL.md
     M tests/test_archive.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_sdlc.py
     M tests/test_skills.py
     M tests/test_surface.py
    ?? .sdlc/work/307-retro-figure-gaps/

### Call 2

Command:
    ls .sdlc/work/307-retro-figure-gaps/checks.md; cat .sdlc/work/307-retro-figure-gaps/build/round-3.restart.md .sdlc/work/307-retro-figure-gaps/build/round-3.files .sdlc/work/307-retro-figure-gaps/decision-1.md
Exit: 0
Output:
    - ESCALATED: D1: This is a scope call. R8's parenthetical and the Design limit the fallback to `spec_counts()` returning None, and the build follows that. The intent's Outcome and R8's opening words ("no spec-writer draft") read more broadl

    **For the person at ship**

    - **Your step (R7):** run the paid `run-cases` for the `spec` skill's case and check that it passes. It doesn't replace a test the repo could run: `test_spec_marks_the_spec_after_its_wait` and the rule coverage tests check the skill's text.
    - **Look first:** `_spec_trailer()` in `scripts/closing.py`, the sensitive path. The security review found that a failure there still only adds `spec=failed` and can't block a close.
    - **Then:** `cmd_mark_spec()` and `hand_spec_counts()` in `scripts/sdlc.py`.
    - **Published interfaces, as the approved spec has them:**
      - The `mark-spec` command and the `spec_hash:` frontmatter line (R5, R6; *Contracts touched*: Mechanism vs. judgment, Frontmatter).
      - The drift fields on a hand spec's `Sdlc-Spec` trailer (R8, R9; *Contracts touched*: Metrics trailers).
      - The `autopilot_overturned` and `read_on` fields in `retro`'s output (R12, R18; the Retrospectives entry under *Contracts touched* covers the first).
    - **R16 wording:** the code labels a read in an `if` or `while` test, a `for` iterable or a `match` subject as `every run`. R16's literal "no ancestor" wording would call these `branch`. The test reviewer judged the code right about what <term>
    - **Checked by named tests only:** the counting of autopilot's calls (R11, R12) and a hand spec's drift read from history (R10) were not exercised end to end.

    - IMPACT: minor — adds the `mark-spec` command, drift figures for hand-written specs, an autopilot-overturned figure and `read_on` on surface keys, and nobody has to do anything differently.

    **Undone items**

    - UNDONE: A Tier 2 spec written by hand with `/sdlc:spec` and then built by the factory has a `decision.md`, so `factory_records.spec_counts()` gives a dict (with `draft: None`), never None, and R8's fallback to `hand_spec_counts()` doesn't
    - UNDONE: `autopilot.py`'s `note()` passes each line through `factory._placeholders()`, so an answer holding a path reads differently in `runs/autopilot.md` than on the ledger; a person who re-ticks such a line with autopilot's same answer

### Call 3

Command:
    git diff -U6 scripts/closing.py scripts/sdlc.py scripts/retro.py && grep -n "def spec_counts" -A60 scripts/factory_records.py && grep -n "def spec_line" -A60 scripts/metrics.py; grep -n "def test_a_hand_spec_the_factory_built_gets_drift" -B40 -A40 tests/test_archive.py; ls $TMPDIR/*/e2e.sh
Exit: 0
Output:
    --- a/scripts/retro.py
    +++ b/scripts/retro.py
    @@ -71,12 +71,16 @@ SLOW_OVER = 10

     SLOW_LEAST = 1.0


     # The autonomy figure no record holds: see `UNMEASURED`.
     OVERTURNED = "an approver's settled call the person overturned"
    +# What autopilot's overturned figure (307) can't see: a call reversed after it landed.
    +AUTOPILOT_OVERTURN_MISSING = (
    +    "a later change's reversal of a landed call: no record names the call it reverses"
    +)


     # Signals the process doc names that history doesn't record, and what would record them.
     UNMEASURED = [
         {
    ...
    </persisted-output>

### Call 4

Command:
    ls -t /private/var/folders/*/*/T/tmp.*/e2e.sh /tmp/tmp.*/e2e.sh $TMPDIR/tmp.*/e2e.sh 2>/dev/null | head
Exit: 0
Output:
    (eval):1: no matches found: /tmp/tmp.*/e2e.sh

### Call 5

Command:
    ls -t $TMPDIR /tmp/claude*/ 2>/dev/null | head -20; find /private/var/folders "${TMPDIR:-/tmp}" /private/tmp -maxdepth 6 -name e2e.sh 2>/dev/null | head
Exit: 0
Output:
    uv-0c4317d0381c355a.lock
    uv-d5eb9f3dfb72b199.lock
    uv-739f0463b0058a93.lock
    tmp.GB7KU1CdWE
    uv-14e393b5f9893b5e.lock
    uv-3ab776274fb2402b.lock
    uv-16f8150cdcf763f3.lock
    uv-c30c9b86b2593b15.lock
    uv-4cf715de1d3b843a.lock
    uv-687521678e7f6ab2.lock
    <tmp>/tmp.11JJSO5bRk/e2e.sh
    <tmp>/tmp.tAUzPbep5j/e2e.sh
    /private/tmp/behaviour309r2.6NkxAP/e2e.sh
    /private/tmp/behaviour309.jaYtuu/e2e.sh
    /private/tmp/b294.22ph4p/e2e.sh
    /private/tmp/b302.Ae5JpW/e2e.sh
    /private/tmp/b302.1s1HBS/e2e.sh
    /private/tmp/b302r2.2LIG8L/e2e.sh
    /private/tmp/behaviour309.wvdwIF/e2e.sh
    /private/tmp/b302land.pbUAbv/e2e.sh

### Call 6

Command:
    grep -n "def test_a_hand_spec_the_factory_built_gets_drift\|def _hand_spec\|def test_a_hand_spec_with" -A45 tests/test_archive.py; grep -n "def with_hand_spec\|def hand_spec_counts\|def cmd_mark_spec" -A50 scripts/sdlc.py; grep -n "AUTOPILOT_CALL\|AUTOPILOT_NOTES\|def _autopilot_calls\|DECIDED_AUTOPILOT" -A25 scripts/factory_records.py; grep -n "def autonomy_counts" -A30 scripts/factory_records.py
Exit: 0
Output:
    907-    if decision is None:
    908-        return None
    909-    archives = sorted(
    910-        path
    911-        for path in (listing("") or "").splitlines()
    912-        if "/" not in path and ARCHIVE_RE.match(path)
    913-    )
    914-    escalations, unread = 0, []
    915-    for rel, text in [(DECISION_FILE, decision), *((p, show(p)) for p in archives)]:
    916-        answer = opening((text or "").splitlines(), DECISION_RE)
    917-        if answer is None:
    918-            unread.append(rel)
    919-        elif answer[1].group(1) == "ESCALATE":
    920-            escalations += 1
    921-    defaults = dict.fromkeys(
    922-        ("kept", "changed", "confirmed", "settled", "superseded", "open", "autopilot"), 0
    923-    )
    924-    blocking = {"answered": 0, "open": 0, "autopilot": 0}
    925-    looks = {"seen": 0, "checked": 0, "open": 0, "autopilot": 0}
    926-    by_id = {}

### Call 7

Command:
    ls templates; cat templates/findings.md templates/spec.md; grep -n "def cmd_ship" -A70 scripts/sdlc.py | head -130; grep -n "def _milestone_follow\|Groups:\|def direction_milestones\|M_RE\|MILESTONE.*RE = " scripts/sdlc.py | head -20; grep -n "FACTORY_FILES = \|HAND_FILES = " -A20 tests/test_archive.py; grep -n "direction" docs/REFERENCE.md | head
Exit: 0
Output:
    2929-def test_a_hand_spec_with_a_recorded_hash_gets_drift(tmp_path, gh, capsys, monkeypatch, same):
    2930-    """307 R8: a spec written by hand and marked by `mark-spec` gets `model=hand` with drift,
    2931-    against the marked blob when the landed spec differs, and as 0 when it is the same."""
    2932-    monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
    2933-    root = _repo(tmp_path)
    2934-    approved = SPEC if same else SPEC.replace("R2. Two holds.", "R2. Two holds, and more.")
    2935-    _tier2_shipped(root, HAND_FILES, approved=approved)
    2936-    code, out = _close(root, capsys, "001")
    2937-    assert code == 0, out
    2938-    want = (
    48:direction = ".sdlc/DIRECTION.md"            # the default: goals and milestones, rewritten by /sdlc:retro
    371:and so does `direction.md`, the sections `/sdlc:retro` fills. The plugin's are generic. A repo's
    641:changes are done, from the main checkout's `.sdlc/work/inbox.md` and direction doc. A
    1157:direction doc's goals and milestones: an outcome ends struck as `Done`, `Dropped: <reason>` or
    1176:doc's outcome lines as well as the direction doc; it never edits the doc's prose.
    1364:`vanished` (gone with neither); and the milestones open in its direction doc, `done` when struck
    1645:`/sdlc:retro` makes five passes over that (cost, architecture, process, product, direction),
    1647:approval rewrites the direction doc (`docs.direction`), the product doc's outcome lines when there
    1648:is one, and appends the seeds. It also re-ranks the register for the new direction: the same
    1764:Goals and milestones in the direction doc keep ids across retrospectives (`- G1. …`, `### M1. …`

### Call 8

Command:
    uv run --quiet --script scripts/sdlc.py new --help; uv run --quiet --script scripts/sdlc.py close --help; uv run --quiet --script scripts/sdlc.py retro --help; sed -n 7835,7870p scripts/sdlc.py; sed -n 1,60p templates/direction.md
Exit: 0
Output:
    ## Where we are

    <Two or three sentences on the state of the repo as of this retrospective: what the changes since
    the last one added up to, what the releases shipped, and what the counts say about how the loops
    are running.>

    ## Goals

    <Each goal as `- G<n>. <what it's for>`, stated so a later retrospective can say whether it was
    met, ending with the outcomes it answers to, `(O1, O3)`; a closed one struck,
    `- ~~G<n>. …~~ Done: …`. Three open at most: a list of ten goals sets no direction.>

    ## Milestones

    <Each milestone as its own `### M<n>. Name` heading: what is true when it's done, then one
    `Groups:` line naming the changes (NNN) and inbox entries (by id, or "their title" for one from
    before ids) it groups, and a `Serves:` line naming the goal it reaches (and so its outcomes) or the
    outcomes themselves. In the order they should land.>

    ## Next major release

### Call 9

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/e2e.sh" <<'EOF'
    #!/bin/bash
    # usage: e2e.sh <worktree> <scratch>
    W=$1; H=$2/host
    export GIT_AUTHOR_NAME=t GIT_AUTHOR_EMAIL=t@example.invalid GIT_COMMITTER_NAME=t GIT_COMMITTER_EMAIL=t@example.invalid
    sd() { uv run --quiet --script "$W/scripts/sdlc.py" "$@"; }
    mkdir -p "$H/.sdlc/work" && cd "$H" || exit 1
    git init -q -b main
    printf '.claude/worktrees/\n' > .gitignore
    printf '# Ideas\n\n## [2026-10-02-1] [bug] Saving twice\n\nWhy.\nSeverity: high\n' > .sdlc/work/inbox.md
    printf '# Direction\n\n## Goals\n\n- G1. No one loses a draft\n\n## Milestones\n\n### M1. Drafts save once\n\nGroups: 2026-10-02-1\nServes: G1\n' > .sdlc/DIRECTION.md
    git add -A && git commit -q -m init || exit 1
    sd new reopen-drafts --tier 2 --worktree >/dev/null || exit 1
    T=$H/.claude/worktrees/001-reopen-drafts; F=$T/.sdlc/work/001-reopen-drafts
    cd "$T" || exit 1
    printf -- '---\nid: 001\nslug: reopen-drafts\ntier: 2\nimpact: none\nstage: build\ncreated: 2026-12-08\nupdated: 2026-12-08\nfixes: [2026-10-02-1]\n---\n\n# 001 — Reopen drafts\n\n## Problem\n\nTwice.\n\n## Outcome\n\nOnce.\n' > "$F/intent.md"
    printf -- '---\nid: 001\nslug: reopen-drafts\nkind: spec\n---\n\n# 001 spec\n\n## Requirements\n\n1. **R1.** One draft.\n2. **R2.** Two holds.\n' > "$F/spec.md"
    printf -- '---\nid: 001\nslug: reopen-drafts\nkind: plan\n---\n\n# 001 plan\n\n## Steps\n\n1. Do it.\n' > "$F/plan.md"
    echo "=== mark-spec"; sd mark-spec 001; echo "exit $?"
    echo "hash-object: $(git hash-object "$F/spec.md")"; grep -E '^(id|spec_hash):' "$F/intent.md"
    sed -i '' 's/Two holds\./Two holds, and more./' "$F/spec.md"
    printf 'DECISION: READY\n\nShip it.\n' > "$F/decision.md"
    printf '# Decisions\n\n- [x] D1 (builder round 1, default): which? → decided by autopilot: a\n- [x] D2 (builder round 1, default): where? → decided: c\n- [x] D3 (builder round 1, default): when? → superseded by D2\n' > "$F/decisions.md"
    mkdir -p "$F/runs"
    printf -- '- 2026-12-08T10:00Z decided by autopilot: D1 (default): a\n- 2026-12-08T10:00Z decided by autopilot: D2 (default): b\n- 2026-12-08T10:00Z decided by autopilot: D3 (default): d\n' > "$F/runs/autopilot.md"
    printf '# Findings\n\n> Nothing to fix.\n> Behaviour check: skipped, no command\n> Docs review: skipped, scratch\n' > "$F/findings.md"
    echo 'x = 1' > lib.py
    echo "=== ship"; sd ship 001 --add lib.py >/dev/null; echo "exit $?"
    git commit -q -m "Reopen drafts"
    cd "$H" || exit 1
    echo "=== close"; sd close 001 >"$2/close.json"; echo "exit $?"
    git log -1 --format=%B main | grep -E '^(Close|Sdlc-Spec|Sdlc-Fixes|Sdlc-Coverage)'
    show() { sd retro > "$2/$1.json"; python3 -I -c 'import json,sys
    d=json.load(open(sys.argv[1]))
    print("milestones", json.dumps(d["direction"]["milestones"]))
    print("autopilot_overturned", json.dumps(d["autonomy"]["autopilot_overturned"]))
    print("spec", json.dumps(d.get("spec")))' "$2/$1.json"; }
    S2=$2
    show() { sd retro > "$S2/$1.json"; python3 -I -c 'import json,sys
    d=json.load(open(sys.argv[1]))
    print("milestones", json.dumps(d["direction"]["milestones"]))
    print("autopilot_overturned", json.dumps(d["autonomy"]["autopilot_overturned"]))
    def find(o):
        if isinstance(o, dict):
            if "drift" in o or o.get("source") == "history": print("spec row", json.dumps(o))
            for v in o.values(): find(v)
        elif isinstance(o, list):
            for v in o: find(v)
    find(d)' "$S2/$1.json"; }
    echo "=== retro"; show first
    echo "=== report"; sd retro --report | grep -E "Autopilot's calls|every run"
    echo "=== retro with the Close commit's Sdlc-Spec line removed (history path)"
    git log -1 --format=%B main | grep -v '^Sdlc-Spec:' > "$S2/msg"
    git commit -q --amend --allow-empty -F "$S2/msg"
    show second
    EOF
    bash "$S/e2e.sh" "$PWD" "$S"
Exit: 0
Output:
    exit 0
    hash-object: dd6921d5fcf563279290631d1c81212779019478
    id: 001
    spec_hash: dd6921d5fcf563279290631d1c81212779019478
    === ship
    exit 0
    === close
    exit 0
    Close 001-reopen-drafts
    Sdlc-Coverage: none: no transcripts for this repo lead=none
    Sdlc-Spec: requirements=2 model=hand drift=2 drift_reqs=1 drift_ids=R2 untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0
    Sdlc-Fixes: 2026-10-02-1 severity=high reported=2026-10-02 introduced_by=unknown paths=unknown
    === retro
    milestones {"M1": [{"entry": "2026-10-02-1", "kind": "seed", "verdict": "shipped", "change": "001-reopen-drafts", "date": "2026-12-08"}]}
    autopilot_overturned {"overturned": 1, "stood": 1, "n": 2, "rate": 0.5, "unread": 1, "missing": "a later change's reversal of a landed call: no record names the call it reverses"}
    === report
    - Autopilot's calls overturned: 1 of 2 (rate 0.5); stood 1, unread 1.
    === retro with the Close commit's Sdlc-Spec line removed (history path)
    milestones {"M1": [{"entry": "2026-10-02-1", "kind": "seed", "verdict": "shipped", "change": "001-reopen-drafts", "date": "2026-12-08"}]}
    autopilot_overturned {"overturned": 1, "stood": 1, "n": 2, "rate": 0.5, "unread": 1, "missing": "a later change's reversal of a landed call: no record names the call it reverses"}

### Call 10

Command:
    grep -n "def spec_view" -A75 scripts/retro.py
Exit: 0
Output:
    1201-        "by_tier": grouped(lambda r: r["tier"]),
    1202-        "by_band": dict(
    1203-            sorted(
    1204-                grouped(lambda r: _spec_band(r.get("requirements"))).items(),
    1205-                key=lambda kv: [b[0] for b in SPEC_BANDS].index(kv[0]),
    1206-            )
    1207-        ),  # fmt: skip
    1208-        "by_model": grouped(lambda r: str(r["model"]) if r.get("model") else None),
    1209-        "changes": [{k: v for k, v in r.items() if k != "tier"} for r in rows],
    1210-    }
    1211-
    1212-
    1213-# The causes a train ejects for (`landing.py`'s `_record_ejection()`), each counted, 0 included.
    1214-EJECT_CAUSES = ("gate", "review", "refusal", "stop")
    1215-
    1216-
    1217-def _spread(values: list[float]) -> dict:
    1218-    """`values`' count, median and nearest-rank 85th percentile, each null with none."""
    1219-    ordered = sorted(values)
    1220-    return {

### Call 11

Command:
    S=$(mktemp -d) && sed 's/sd retro > /sd retro --metrics > /' <path-placeholder 2>/dev/null; true
Exit: 0
Output:
    (eval):1: no such file or directory: path-placeholder

### Call 12

Command:
    S=$(mktemp -d) && sed 's/sd retro > /sd retro --metrics > /' <tmp>/tmp.jDf0OYPSgk/e2e.sh > "$S/e2e.sh" && bash "$S/e2e.sh" "$PWD" "$S"
Exit: 0
Output:
    spec_hash: dd6921d5fcf563279290631d1c81212779019478
    === ship
    exit 0
    === close
    exit 0
    Close 001-reopen-drafts
    Sdlc-Coverage: none: no transcripts for this repo lead=none
    Sdlc-Spec: requirements=2 model=hand drift=2 drift_reqs=1 drift_ids=R2 untestable=0 escalations=0 escalations_cited=0 restarts=0 restarts_cited=0
    Sdlc-Fixes: 2026-10-02-1 severity=high reported=2026-10-02 introduced_by=unknown paths=unknown
    === retro
    milestones {"M1": [{"entry": "2026-10-02-1", "kind": "seed", "verdict": "shipped", "change": "001-reopen-drafts", "date": "2026-12-08"}]}
    autopilot_overturned {"overturned": 1, "stood": 1, "n": 2, "rate": 0.5, "unread": 1, "missing": "a later change's reversal of a landed call: no record names the call it reverses"}
    spec row {"requirements": 2, "model": "hand", "drift": 2, "drift_reqs": 1, "drift_ids": "R2", "untestable": 0, "escalations": 0, "escalations_cited": 0, "restarts": 0, "restarts_cited": 0}
    spec row {"name": "001-reopen-drafts", "source": "trailer", "requirements": 2, "model": "hand", "drift": 2, "drift_reqs": 1, "drift_ids": "R2", "untestable": 0, "escalations": 0, "escalations_cited": 0, "restarts": 0, "restarts_cited": 0}
    === report
    - Autopilot's calls overturned: 1 of 2 (rate 0.5); stood 1, unread 1.
    === retro with the Close commit's Sdlc-Spec line removed (history path)
    milestones {"M1": [{"entry": "2026-10-02-1", "kind": "seed", "verdict": "shipped", "change": "001-reopen-drafts", "date": "2026-12-08"}]}
    autopilot_overturned {"overturned": 1, "stood": 1, "n": 2, "rate": 0.5, "unread": 1, "missing": "a later change's reversal of a landed call: no record names the call it reverses"}
    spec row {"name": "001-reopen-drafts", "source": "history", "requirements": 2, "model": "hand", "drift": 2, "drift_reqs": 1, "drift_ids": "R2", "untestable": 0, "escalations": 0, "escalations_cited": 0, "restarts": 0, "restarts_cited": 0}

### Call 13

Command:
    S=$(mktemp -d) && git clone -q "$PWD" "$S/clone" && git -C "$S/clone" checkout -q -B main && cp scripts/*.py "$S/clone/scripts/" && printf '[commands]\ncheck = "./check.sh"\n[docs]\npolicy = "AGENTS.md"\n[release]\nversion_files = ["pyproject.toml"]\n' > "$S/clone/.sdlc/config.toml" && W="$PWD" && (cd "$S/clone" && uv run --quiet --script "$W/scripts/sdlc.py" retro --report > "$S/report.md") && grep -nE "Autopilot's calls|every run" "$S/report.md"
Exit: 0
Output:
    191:- Autopilot's calls overturned: 0 of 0 (rate —); stood 0, unread 0.
    300:The plugin's surface used: 0.65 (skills 0.43, commands 0.31, keys 0.93); keys read on every run 18, only on a branch 24.

### Call 14

Command:
    uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_surface.py tests/test_archive.py tests/test_sdlc.py tests/test_skills.py tests/test_modules.py -k "fixed or titled_group or grouped_seed or seed_named_by_id or mark_spec or marks_the_spec or hand_spec or spec_line or autonomy or autopilot_note or scan or reader_of_it or every_key_has_a_reader or read_on or when_they_are_read"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ...............................................                          [100%]
    47 passed in 23.40s

