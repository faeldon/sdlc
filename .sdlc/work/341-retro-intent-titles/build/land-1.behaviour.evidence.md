# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: de791b7b-99f4-4c32-9fba-4220253ed6d0
Task: land-review

### Call 1

Command:
    ls .sdlc/work/341-retro-intent-titles .sdlc/work/341-retro-intent-titles/*/; git diff --stat a67aa3366f84d3a20071ba08bf248aa17aa7a0f4...HEAD
Exit: 0
Output:
     .../runs/reviewer-test.sessions                    |    2 +
     .../341-retro-intent-titles/runs/spec-draft.md     |  119 +
     .../341-retro-intent-titles/runs/spec-questions.md |   10 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/341-retro-intent-titles/runs/step.md    |    6 +
     .sdlc/work/341-retro-intent-titles/spec.md         |  119 +
     docs/FEATURES.md                                   |    1 +
     docs/REFERENCE.md                                  |   21 +-
     docs/RETRO-SCORECARD.md                            |    6 +-
     scripts/retro.py                                   |  105 +-
     scripts/sdlc.py                                    |   36 +-
     skills/intent/SKILL.md                             |   18 +-
     skills/retro/SKILL.md                              |   32 +-
     templates/direction.md                             |   15 +-
     tests/test_autopilot.py                            |    3 +-
     tests/test_next_up.py                              |   40 +
     tests/test_retro.py                                |  289 ++-
     tests/test_sdlc.py                                 |   16 +
     tests/test_skills.py                               |   32 +
     57 files changed, 5702 insertions(+), 66 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles; cat .sdlc/work/341-retro-intent-titles/checks.md 2>/dev/null || echo NO-CHECKS; cat .sdlc/work/341-retro-intent-titles/build/land-1.gate.md | head -40; git log --oneline -8; git status --short | head
Exit: 0
Output:
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
          ❯ agents: sdlc:ux

        Hosts not read for: hooks (1), skills (17)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/341-retro-intent-titles. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.
    ca4aa17f A retrospective's proposed intent titles are recorded and followed through
    a67aa336 Three tests drift from the helpers and the list they check
    31851de9 File 2026-12-12-8, 2026-12-12-9
    207a4a8a The no-tracker adoption test reads no global git config, so a person's commit signing can't fail it
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module
    75ed319b The factory's hold and wait code has its own module
     M .sdlc/work/341-retro-intent-titles/runs/land-step.md
     M .sdlc/work/341-retro-intent-titles/runs/land-times.jsonl
     M .sdlc/work/341-retro-intent-titles/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/341-retro-intent-titles/build/land-1.gate.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles; git diff a67aa3366f84d3a20071ba08bf248aa17aa7a0f4...HEAD -- scripts templates skills docs/REFERENCE.md docs/RETRO-SCORECARD.md docs/FEATURES.md .sdlc/setup.json
Exit: 0
Output:
       "templates": {
         "changelog.md": "sha256:48b581908d580275",
         "checks.md": "sha256:d2cbc1875958c570",
    -    "direction.md": "sha256:c5ad891b8c064f84",
    +    "direction.md": "sha256:d20b7597c9e2f776",
         "findings.md": "sha256:3184b40a834fcc2f",
         "inbox.md": "sha256:77c328fccf86dfd3",
         "intent.md": "sha256:bfb0464c4b5e5f71",
    diff --git a/docs/FEATURES.md b/docs/FEATURES.md
    index 8ce657ea..c1bd8e03 100644
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -61,6 +61,7 @@ graph LR
     - **`finding`**: one thing a review raised about a change, ranked important, nit or pre-existing, with its evidence and what was done about it. Specified: `templates/findings.md`. Depends on: `findings.md`.
     - **`nit`**: a finding approved unfixed, kept in the register with its cost and value, so later changes pay it down. Specified: `guide/process.md`. Depends on: `finding`, `seed`.
     - **`impact`**: what a change does to someone holding the previous release, settled at ship; a release takes the highest. Specified: `guide/process.md`. Depends on: `change`.
    +- **`proposed:`**: the proposed intents a change opens, on its intent (`proposed: [I3]`), written by `/sdlc:intent I3` from a `- I3.` line of the direction doc, which the next retrospective's follow-through reads to score the proposal. Spe
     - **`origin:`**: where a change's finding came from, on its intent: `host`, found using the plugin in another repo, or `self`, found working on this one; never which repo, and unknown with no line. Specified: `scripts/sdlc.py`. Depends on:
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles; grep -n "def cmd_retro\b\|def cmd_retro_commit\|def retro(\|add_parser(\"retro\|retro-commit\|def report_path\|write_text" scripts/retro.py | head -50
Exit: 0
Output:
    7:is not pure, and it is never run on its own: `sdlc.py retro` and `sdlc.py retro-commit` are its
    1913:    """The report `retro-commit` writes for `today`, as a repo path."""
    1918:    """The insights draft the retro skill writes for `today` after its yes, which `retro-commit`
    1925:    rating answer verbatim, which `retro-commit` renders into the report and removes, never
    3975:def retro(home: Path, cfg: dict, today: date | None = None) -> dict:
    5326:def cmd_retro(
    5330:    (their medians are always there), or with `report` the report `retro-commit` would write, as
    5337:        # A draft there is previewed as `retro-commit` would render it; nothing is written.
    5376:def cmd_retro_commit(root: Path, today: date | None = None) -> int:
    5424:        refusals.append(f"{report_at} already exists: retro-commit writes the report itself")
    5474:    path.write_text(

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles; git diff a67aa3366f84d3a20071ba08bf248aa17aa7a0f4...HEAD -- scripts
Exit: 0
Output:
         one's `id`, `name`, `title` and `serves`, and a milestone's `seeds`, the register ids its
         `Groups:` line names that are still open in the register (`ref_matches()`), in its order; and
    -    the doc's `problems`. A struck item is never listed; with no doc, every list is empty."""
    +    the doc's `problems`. Its open proposed intents apart, under `intents`, each `{id, title}`,
    +    for `/sdlc:intent I<n>` (341 R2). A struck item is never listed; with no doc, every list is
    +    empty."""
         doc = direction_items(_direction_text(home, cfg))
         entries = [e for e in inbox_entries(home) if not is_nit(e) and e.get("id")]
    -    out: dict[str, list] = {"goals": [], "milestones": [], "problems": list(doc["problems"])}
    +    out: dict[str, list] = {"goals": [], "milestones": [], "intents": [],
    +                            "problems": list(doc["problems"])}  # fmt: skip
         for item in doc["items"]:
             if item["status"] != "open":
                 continue
    +        if item["kind"] == "intent":
    +            out["intents"].append({"id": item["id"], "title": item["title"]})
    +            continue
             row = {k: item[k] for k in ("id", "name", "title", "serves")}
             if item["kind"] == "milestone":
                 seeds = [e["id"] for ref in item["groups"]["seeds"] for e in entries

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles; git diff a67aa3366f84d3a20071ba08bf248aa17aa7a0f4...HEAD -- templates skills docs/REFERENCE.md docs/RETRO-SCORECARD.md
Exit: 0
Output:
     > Groups: 009
    +>
    +> - I1. Drafts survive a crash
     > ```
     >
     > A goal ends with the outcomes in the product doc it answers to, and a milestone's `Serves:` line
    @@ -56,6 +58,13 @@ met, ending with the outcomes it answers to, `(O1, O3)`; a closed one struck,
     before ids) it groups, and a `Serves:` line naming the goal it reaches (and so its outcomes) or the
     outcomes themselves. In the order they should land.>

    +## Proposed intents
    +
    +<Each intent title this retrospective proposes for `/sdlc:intent`, as `- I<n>. <title>`, carried
    +from one retrospective to the next until a retrospective strikes it: `- ~~I<n>. …~~ Done:
    +<change>` once the change `/sdlc:intent I<n>` opened is scored done, else `Dropped: <reason>` or
    +`Revised → I<m>: <reason>`. "None proposed" is an answer.>
    +
     ## Next major release

     <What the next release that changes what its users do would contain, and why it is major (see the

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles; sed -n 5320,5500p scripts/retro.py; cat .sdlc/config.toml; ls .sdlc; git log --grep='^Retrospective ' --format='%h %s' -3
Exit: 0
Output:
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]
    __pycache__
    comment-health.py
    config.toml
    deprecations.toml
    DIRECTION.md
    evidence.py
    factory.toml
    function-heat.py
    PRODUCT.md
    retros
    REVIEW.md
    round-tests.py
    SDLC.md
    setup.json
    work
    6fb91754 Retrospective 2026-12-11
    53830318 Retrospective 2026-12-07
    c4e14aa9 Retrospective 2026-11-22

### Call 8

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles; uv run --quiet --script scripts/sdlc.py new --help; grep -n "intent\b\|^##" .sdlc/DIRECTION.md | head -30; mktemp -d
Exit: 0
Output:
    139:### ~~M29. A factory run stops only for what needs its person, and a ready change lands without waiting~~ Done: 290 and 308; spurious stops 1.23 from 1.39, ready-and-waiting 13% of lead time from 43%; the rest is M31's
    141:### ~~M30. The factory's evidence and autopilot code each have their own module~~ Done: 292, 293 and 312
    143:### ~~M26. The factory's new code has its own module~~ Revised → M30: the evidence code kept failing, so it moves first
    145:### ~~M27. The factory's questions and waits are explained~~ Revised → M29: the stops are counted now; the next step is removing the commonest, and the ready wait
    147:### ~~M20. A landing stages only what its change owns~~ Done: 198 and 199; 198 fixed 2026-11-20-27
    149:### ~~M21. The gate stays quick as the suite grows~~ Revised → M24: its seeds shipped, but the round median rose to 261.5 seconds
    151:### ~~M22. A default the person keeps never stops them~~ Done: 202 and 203; 24 of 26 defaults kept, the approver on Sonnet with no rise in escapes
    153:### ~~M23. The scorecard reads true~~ Done: 204; 2026-11-20-31 retired
    155:### ~~M16. The deep review can name the risky code~~ Done: 153
    157:### ~~M17. Agents' test runs share the machine with the gate~~ Done: 155
    159:### ~~M18. The skills' cases tell what a skill did~~ Done: 156; no `wrong` grader answers this window
    161:### ~~M19. The suite and the nits stay small~~ Done: 191, 173, 192 and 166
    163:### ~~M10. A Tier 2 change stops within its target~~ Done: 069; factory Tier 2 at 4 stops (n=34), hand-built still 8 (n=9)
    165:### ~~M11. The review knows the window's escapes~~ Done: 078; escapes 2 of 86
    167:### ~~M12. Each rule is said once~~ Done: 090
    169:### ~~M14. A review reads only the code it touches~~ Revised → M16: 068 shipped; the risky code is what the review must name next
    171:### ~~M15. Every goal answers to an outcome~~ Done: 092
    173:## Next major release
    179:## Dropped findings
    <tmp>/tmp.u9eypK6G3b

### Call 9

Command:
    cat > <tmp>/tmp.u9eypK6G3b/e2e.sh <<'EOF'
    set -u
    S=<tmp>/tmp.u9eypK6G3b
    WT=<path-to-clone>/.claude/worktrees/341-retro-intent-titles
    rm -rf "$S/clone"
    git clone -q --no-local "$WT" "$S/clone" && cd "$S/clone" || exit 1
    git checkout -q -B main HEAD
    git remote remove origin
    git config user.name t; git config user.email t@example.com; git config commit.gpgsign false
    python3 - <<'PY'
    import re
    p=".sdlc/config.toml"; t=open(p).read()
    t=t[:t.index("[retro]")].replace('target = "github"','target = "none"')
    open(p,"w",newline="\n").write(t)
    PY
    git commit -qam scratch-config
    sd() { uv run --quiet --script "$S/clone/scripts/sdlc.py" "$@"; }
    show() { sd retro --json | python3 -c 'import json,sys; f=json.load(sys.stdin)["follow_through"]; print(json.dumps({k:f[k] for k in ("since","n","share","intents","missing")}))'; }
    echo "== 1 older retrospective"; show
    sd retro --report | grep -o 'Follow-through on.*'
    echo "== 2 record proposals through retro-commit"
    python3 - <<'PY'
    p=".sdlc/DIRECTION.md"; t=open(p).read()
    block="## Proposed intents\n\n- I1. Drafts survive a crash\n- I2. Drafts sync on save\n- I3. Drafts can be reopened\n- I4. Drafts are archived\n\n"
    assert "## Next major release" in t
    open(p,"w",newline="\n").write(t.replace("## Next major release",block+"## Next major release"))
    PY
    sd retro-commit; echo "exit=$?"
    git log --oneline -1; git show --stat --format= HEAD; git status --short
    echo "== status direction.intents"
    sd status --json | python3 -c 'import json,sys; d=json.load(sys.stdin)["direction"]; print(d["intents"]); print([g["id"] for g in d["goals"]], d["problems"])'
    echo "== 3 refusal when an open id is dropped"
    cp .sdlc/DIRECTION.md "$S/dir.bak"
    grep -v '^- I4\.' "$S/dir.bak" > .sdlc/DIRECTION.md
    sd retro-commit; echo "exit=$?"
    cp "$S/dir.bak" .sdlc/DIRECTION.md
    echo "== 4 open changes"
    sd new crash-safe --tier 1 >/dev/null; echo "new exit=$?"
    sd new reopen-twin --tier 1 --title "Drafts can be reopened" >/dev/null; echo "new exit=$?"
    f=$(echo .sdlc/work/*-crash-safe/intent.md)
    python3 - "$f" <<'PY'
    import sys
    p=sys.argv[1]; t=open(p).read()
    assert "\ndepends_on:" in t
    open(p,"w",newline="\n").write(t.replace("\ndepends_on:","\nproposed: [I1]\ndepends_on:",1))
    PY
    sed -n 1,14p "$f"
    show
    sd retro --report | grep -o 'Follow-through on.*'
    EOF
    bash <tmp>/tmp.u9eypK6G3b/e2e.sh
Exit: 0
Output:
    proposed: [I1]
    depends_on:
    ---

    usage: sdlc.py [-h]
                   {status,new,vet,ship,next,undone,bugs,inbox-commit,intake,closes,preflight,mark-triaged,needs-info,next-entry,nits,groups,checks,findings,accept,gate,cases,run-cases,drop,upgrade,base,resolve,close,sync,lookup,config,readines
                   ...
    sdlc.py: error: unrecognized arguments: --json
    Traceback (most recent call last):
      File "<string>", line 1, in <module>
      File "/opt/homebrew/anaconda3/lib/python3.9/json/__init__.py", line 293, in load
        return loads(fp.read(),
      File "/opt/homebrew/anaconda3/lib/python3.9/json/__init__.py", line 346, in loads
        return _default_decoder.decode(s)
      File "/opt/homebrew/anaconda3/lib/python3.9/json/decoder.py", line 337, in decode
        obj, end = self.raw_decode(s, idx=_w(s, 0).end())
      File "/opt/homebrew/anaconda3/lib/python3.9/json/decoder.py", line 355, in raw_decode
        raise JSONDecodeError("Expecting value", s, err.value) from None
    json.decoder.JSONDecodeError: Expecting value: line 1 column 1 (char 0)
    Follow-through on the retrospective of 2026-12-12: 4 of 8 done or dropped (50%), seeds 0 of 0, milestones 3 of 4 and intents 1 of 4.

### Call 10

Command:
    cd <tmp>/tmp.u9eypK6G3b && sed -i '' 's/sd retro --json |/sd retro |/' e2e.sh && cat >> e2e.sh <<'EOF'
    echo "== 5 rows"
    rows() { sd retro | python3 -c 'import json,sys; f=json.load(sys.stdin)["follow_through"]; print(f["since"],f["n"],f["share"],f["missing"]); [print(r) for r in f["intents"]["rows"]]'; }
    rows
    echo "== 6 struck Done / Dropped, and a removed line"
    python3 - <<'PY'
    p=".sdlc/DIRECTION.md"; t=open(p).read()
    t=t.replace("- I2. Drafts sync on save","- ~~I2. Drafts sync on save~~ Done: 052").replace("- I3. Drafts can be reopened","- ~~I3. Drafts can be reopened~~ Dropped: not wanted").replace("- I4. Drafts are archived\n","")
    open(p,"w",newline="\n").write(t)
    PY
    rows
    git checkout -q .sdlc/DIRECTION.md
    echo "== 7 a closed change and an open one stamped dropped"
    git add .sdlc && git commit -qm open-changes
    d=$(cd .sdlc/work && ls -d *-crash-safe); 
    git rm -rq ".sdlc/work/$d" && git commit -qm "Close $d"
    g=$(echo .sdlc/work/*-reopen-twin/intent.md)
    python3 - "$g" <<'PY'
    import sys,re
    p=sys.argv[1]; t=open(p).read()
    t=t.replace("\ndepends_on:","\nproposed: [I4]\ndepends_on:",1)
    t=re.sub(r"(?m)^stage: .*$","stage: dropped",t)
    open(p,"w",newline="\n").write(t)
    PY
    rows
    EOF
    bash <tmp>/tmp.u9eypK6G3b/e2e.sh
Exit: 0
Output:
    stage: plan
    created: 2026-12-12
    opened: 2026-12-12T09:35Z
    updated: 2026-12-12
    idea:
    proposed: [I1]
    depends_on:
    ---

    {"since": "2026-12-12", "n": 8, "share": 0.5, "intents": {"n": 4, "done": 1, "dropped": 0, "carried": 3, "vanished": 0, "rows": [{"id": "I1", "title": "Drafts survive a crash", "verdict": "done", "change": "342-crash-safe"}, {"id": "I2", "t
    Follow-through on the retrospective of 2026-12-12: 4 of 8 done or dropped (50%), seeds 0 of 0, milestones 3 of 4 and intents 1 of 4.
    == 5 rows
    2026-12-12 8 0.5 []
    {'id': 'I1', 'title': 'Drafts survive a crash', 'verdict': 'done', 'change': '342-crash-safe'}
    {'id': 'I2', 'title': 'Drafts sync on save', 'verdict': 'carried'}
    {'id': 'I3', 'title': 'Drafts can be reopened', 'verdict': 'carried', 'same_title': ['343-reopen-twin']}
    {'id': 'I4', 'title': 'Drafts are archived', 'verdict': 'carried'}
    == 6 struck Done / Dropped, and a removed line
    Command did not complete within its 400s timeout and was moved to the background (ID: boeqkq8pk). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/de791b7b
    Session cwd remains <path-to-clone>/.claude/worktrees/341-retro-intent-titles; directory changes made by the backgrounded command do not apply to subsequent commands.

### Call 11

Command:
    O=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/de791b7b-99f4-4c32-9fba-4220253ed6d0/tasks/boeqkq8pk.output; for i in $(seq 115); do pgrep -f tmp.u9eypK6G3b/e2e.sh >/dev/null || break; sleep 5; done; sed -n '/== 5 rows/,$p' $O; pgrep -fl tmp.u9eypK6G3b
Exit: 1
Output:
    == 5 rows
    2026-12-12 8 0.5 []
    {'id': 'I1', 'title': 'Drafts survive a crash', 'verdict': 'done', 'change': '342-crash-safe'}
    {'id': 'I2', 'title': 'Drafts sync on save', 'verdict': 'carried'}
    {'id': 'I3', 'title': 'Drafts can be reopened', 'verdict': 'carried', 'same_title': ['343-reopen-twin']}
    {'id': 'I4', 'title': 'Drafts are archived', 'verdict': 'carried'}
    == 6 struck Done / Dropped, and a removed line
    2026-12-12 8 0.75 []
    {'id': 'I1', 'title': 'Drafts survive a crash', 'verdict': 'done', 'change': '342-crash-safe'}
    {'id': 'I2', 'title': 'Drafts sync on save', 'verdict': 'done'}
    {'id': 'I3', 'title': 'Drafts can be reopened', 'verdict': 'dropped', 'same_title': ['343-reopen-twin']}
    {'id': 'I4', 'title': 'Drafts are archived', 'verdict': 'vanished'}
    == 7 a closed change and an open one stamped dropped
    2026-12-12 8 0.62 []
    {'id': 'I1', 'title': 'Drafts survive a crash', 'verdict': 'done', 'change': '342-crash-safe'}
    {'id': 'I2', 'title': 'Drafts sync on save', 'verdict': 'carried'}
    {'id': 'I3', 'title': 'Drafts can be reopened', 'verdict': 'carried'}
    {'id': 'I4', 'title': 'Drafts are archived', 'verdict': 'dropped', 'change': '343-reopen-twin'}

    [exited with code 0]

### Call 12

Command:
    cd <tmp>/tmp.u9eypK6G3b && python3 - <<'PY'
    t=open("e2e.sh").read()
    a,b=t.split('echo "== 4 open changes"\n')
    head=a[:a.index('rm -rf')]
    funcs=a[a.index('sd() {'):a.index('echo "== 1 older')]
    b=b.replace("\nshow\n","\n",1)
    open("part-a.sh","w").write(a)
    open("part-b.sh","w").write(head+'cd "$S/clone" || exit 1\n'+funcs+'echo "== 4 open changes"\n'+b)
    PY
    cat part-b.sh
Exit: 0
Output:
    p=".sdlc/DIRECTION.md"; t=open(p).read()
    t=t.replace("- I2. Drafts sync on save","- ~~I2. Drafts sync on save~~ Done: 052").replace("- I3. Drafts can be reopened","- ~~I3. Drafts can be reopened~~ Dropped: not wanted").replace("- I4. Drafts are archived\n","")
    open(p,"w",newline="\n").write(t)
    PY
    rows
    git checkout -q .sdlc/DIRECTION.md
    echo "== 7 a closed change and an open one stamped dropped"
    git add .sdlc && git commit -qm open-changes
    d=$(cd .sdlc/work && ls -d *-crash-safe);
    git rm -rq ".sdlc/work/$d" && git commit -qm "Close $d"
    g=$(echo .sdlc/work/*-reopen-twin/intent.md)
    python3 - "$g" <<'PY'
    import sys,re
    p=sys.argv[1]; t=open(p).read()
    t=t.replace("\ndepends_on:","\nproposed: [I4]\ndepends_on:",1)
    t=re.sub(r"(?m)^stage: .*$","stage: dropped",t)
    open(p,"w",newline="\n").write(t)
    PY
    rows
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/341-retro-intent-titles

### Call 13

Command:
    bash <tmp>/tmp.u9eypK6G3b/part-a.sh
Exit: 0
Output:
    exit=0
    a7743522 Retrospective 2026-12-12
     .sdlc/DIRECTION.md         |   7 ++
     .sdlc/retros/2026-12-12.md | 297 +++++++++++++++++++++++++++++++++++++++++++++
     2 files changed, 304 insertions(+)
    == status direction.intents
    [{'id': 'I1', 'title': 'Drafts survive a crash'}, {'id': 'I2', 'title': 'Drafts sync on save'}, {'id': 'I3', 'title': 'Drafts can be reopened'}, {'id': 'I4', 'title': 'Drafts are archived'}]
    ['G7', 'G8', 'G9', 'G10'] []
    == 3 refusal when an open id is dropped
    {
      "commit": "Retrospective 2026-12-12",
      "paths": [],
      "refusals": [
        ".sdlc/retros/2026-12-12.md already exists: retro-commit writes the report itself",
        "Retrospective 2026-12-12 is already on main (a7743522): one a day",
        "I4 was open and the new direction doc drops it: carry it, or strike it with Done, Dropped or Revised"
      ],
      "done": []
    }
    exit=1

### Call 14

Command:
    bash <tmp>/tmp.u9eypK6G3b/part-b.sh
Exit: 0
Output:
    Follow-through on the retrospective of 2026-12-12: 4 of 8 done or dropped (50%), seeds 0 of 0, milestones 3 of 4 and intents 1 of 4.
    == 5 rows
    2026-12-12 8 0.5 []
    {'id': 'I1', 'title': 'Drafts survive a crash', 'verdict': 'done', 'change': '342-crash-safe'}
    {'id': 'I2', 'title': 'Drafts sync on save', 'verdict': 'carried'}
    {'id': 'I3', 'title': 'Drafts can be reopened', 'verdict': 'carried', 'same_title': ['343-reopen-twin']}
    {'id': 'I4', 'title': 'Drafts are archived', 'verdict': 'carried'}
    == 6 struck Done / Dropped, and a removed line
    2026-12-12 8 0.75 []
    {'id': 'I1', 'title': 'Drafts survive a crash', 'verdict': 'done', 'change': '342-crash-safe'}
    {'id': 'I2', 'title': 'Drafts sync on save', 'verdict': 'done'}
    {'id': 'I3', 'title': 'Drafts can be reopened', 'verdict': 'dropped', 'same_title': ['343-reopen-twin']}
    {'id': 'I4', 'title': 'Drafts are archived', 'verdict': 'vanished'}
    == 7 a closed change and an open one stamped dropped
    2026-12-12 8 0.62 []
    {'id': 'I1', 'title': 'Drafts survive a crash', 'verdict': 'done', 'change': '342-crash-safe'}
    {'id': 'I2', 'title': 'Drafts sync on save', 'verdict': 'carried'}
    {'id': 'I3', 'title': 'Drafts can be reopened', 'verdict': 'carried'}
    {'id': 'I4', 'title': 'Drafts are archived', 'verdict': 'dropped', 'change': '343-reopen-twin'}

### Call 15

Command:
    uv run --group dev pytest -q -n 4 tests/test_skills.py::test_intent_skill_writes_proposed tests/test_skills.py::test_retro_skill_records_intent_titles tests/test_next_up.py::test_proposed_intents_leave_goals_and_milestones_alone tests/test_retro.py::test_retro_commit_refuses_dropping_an_open_proposed_intent tests/test_retro.py::test_a_matching_title_is_a_question_not_a_count
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 5.94s

### Call 16

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/341-retro-intent-titles/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

