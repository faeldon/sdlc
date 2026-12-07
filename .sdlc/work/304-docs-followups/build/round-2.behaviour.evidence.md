# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2ccfc1af-43b6-4505-8cd6-5e032b3e44f3
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups; git status --short; ls -R .sdlc/work/304-docs-followups; git log --oneline -5; git merge-base HEAD main
Exit: 0
Output:
    code.md
    docs.md
    verified.md

    .sdlc/work/304-docs-followups/runs:
    arbiter.sessions
    builder.sessions
    costs.jsonl
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32
    7deadbbe File 2026-12-07-31
    a85a773a File 2026-12-07-30
    6b28d3baa4fcf95c245a0fb683b8d16617ab87b5

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups/.sdlc/work/304-docs-followups; cat intent.md checks.md notes.md plan.md build/round-2.md build/round-2.gate.md reviews/round-1/behaviour.md
Exit: 0
Output:
    - **Rewrap:** in all three files, the words, block starts and fenced blocks match `HEAD`; the word comparison ignores `>` quote markers.
    - **Line length:** the lines still over 100 characters are in code fences, table rows or the skill's frontmatter.
    - **The `awk` runs:** `awk` here counts bytes, so the lines it prints hold multibyte characters. The character count in `verify.py` does not list them as over 100.
    - **Own-script list:** CONTRIBUTING's sentence now names the nine commands, and its new test passes.
    - **Agent prompts:** all nine name `/sdlc-factory:land`. The `/sdlc:ship` left at `builder.md:88` is the quoted `checks.md` template text, which `notes.md` records as a follow-up.
    - **Gate:** the round's gate record shows attempt 1 failing on one REFERENCE wording test and attempt 2 passing. That test passes now.

    **Checks in `checks.md` (read, not run)**
    - **"The three docs' prose stays within 100 columns":** I expect it to pass, since every line over 100 characters falls in one of the places it skips.
    - **"The factory's agents name the landing…":** I expect it to pass. Each of the nine files names `/sdlc-factory:land`, and none of the rejected phrases remains. It does not catch the two false claims above.

    ## Evidence

    $ python3 -I <tmp>/tmp.qkB1EvDitl/verify.py
    $ awk '/^[ \t]*```/{open=!open; next} length($0)>100 && !open && !/^[ \t]*\|/{print FILENAME":"FNR}' docs/REFERENCE.md plugins/factory/README.md
    $ awk '/^[ \t]*```/{open=!open; next} length($0)>100 && !open && !/^[ \t]*\|/{print FILENAME":"FNR}' plugins/factory/skills/build/SKILL.md
    $ uv run --group dev pytest -q tests/test_registry.py::test_contributing_names_every_own_script_command tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths tests/test_skills.py::test_the_script_gates_each_build
    $ cd <path-to-clone> && grep -nE 'sdlc:ship|sdlc-factory:land' plugins/factory/agents/*.md; grep -n -A14 '^OWN_SCRIPT_CMDS' scripts/sdlc.py
    $ grep -niE 'review|sdlc:reviewer' plugins/factory/skills/land/SKILL.md
    $ grep -nE 'reviews the diff again|with its own review|review rounds stand in' plugins/factory/agents/arbiter.md plugins/factory/agents/approver.md plugins/factory/skills/land/SKILL.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups; git diff; ls .sdlc/work/304-docs-followups/decisions.md
Exit: 1
Output:
    -file of its folder, and is in Building again. A change built by hand moves on from its `stage:`
    -line by what it has touched: to Building once its branch or worktree changes a path outside
    -`.sdlc/work/`, to Ready once ship's review has written its `findings.md` or its gate run by hand is
    -green on the build as it stands (below), never while that record is current and red, with a
    -`gate green` or `gate red` badge while it is current, and beside it what the gate ran and how it
    -ended, from the record: its command, the last line of its output holding a test runner's count (on
    -red with none, its last line), and its exit, as `./check.sh: 3309 passed, exit 0`. A card with
    -acceptance checks says how many (`acceptance: 2`), and once a factory landing has run them, how its
    -last run went (`acceptance: 2, passed`).
    +counts as an answer. The stage is the only mark that the person has answered a stop or a blocking
    +decision, so a change they shipped, dropped or put back to `build` leaves Needs you for the column
    +that answer leads to, whatever the run's files still say; one sent back to the factory keeps its old
    +decision as `decision-<n>.md`, a file of its folder, and is in Building again. A change built by
    +hand moves on from its `stage:` line by what it has touched: to Building once its branch or worktree
    +changes a path outside `.sdlc/work/`, to Ready once ship's review has written its `findings.md` or
    +its gate run by hand is green on the build as it stands (below), never while that record is current
    +and red, with a `gate green` or `gate red` badge while it is current, and beside it what the gate
    +ran and how it ended, from the record: its command, the last line of its output holding a test
    +runner's count (on red with none, its last line), and its exit, as `./check.sh: 3309 passed, exit
    +0`. A card with acceptance checks says how many (`acceptance: 2`), and o

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups; git diff plugins/factory/agents/ tests/; ls .sdlc/work/304-docs-followups; 
Exit: 0
Output:
         assert (
             "<reviewers> review it in up to <rounds> rounds (or <light reviewers> in up to "
             "<light rounds>, plus one docs-only round when the last keeps only doc changes, when the "
    @@ -1637,7 +1637,8 @@ def test_the_script_gates_each_build_before_any_reviewer() -> None:
         step3 = build.content.split("## Step 3")[1].split("## Step 4")[0]
         assert step3.index("**`gate`**") < step3.index("**`fix`**") < step3.index("**`review`**")
         assert "factory.py gate <NNN>" in step3 and "agent <NNN> --task fix" in step3
    -    wait = " ".join(build.content.split("## Step 2")[1].split("## Step 3")[0].split())
    +    step2 = build.content.split("## Step 2")[1].split("## Step 3")[0]
    +    wait = " ".join(w for w in step2.split() if w != ">")  # the quoted question, unwrapped
         clause = (
             "the builder plans and builds it, the base branch's gate <command> runs on each build "
             "before any reviewer (up to 2 fixes a round), <reviewers> review it"
    build
    checks.md
    intent.md
    notes.md
    plan.md
    reviews
    runs

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups; grep -niE 'review|risk signal|by=auto|decision\.md|ESCALATE' plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    129:change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
    130:unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
    132:complete build round's reviewers read its files as they now stand. The script decides both;
    141:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as show
    147:exactly as printed, as the `preview` of each yes option, so what the yes files and confirms is in
    148:the dialog itself, not only above it. A preview past 40 lines keeps its approving part and ends
    152:right after what the preview holds, and stop.
    243:  `replayed`, so only `resolve <NNN> --continue` runs. A resolved conflict is reviewed again by
    244:  every reviewer at the run's depth, and **a change in a batch that passed itself closes only once that review
    247:  a train of one included, on the commit that lands, before any reviewer reads any change,
    253:  path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]
    266:- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
    267:  each missing reviewer, started together (`agent <NNN> --task land-review --role <role>`), the
    272:  that fails is the landing round's to read, an ejection with `cause` `review`.
    280:  is above it on the fixed commit, so the tip's gate and every reviewer at the run's depth read it.
    283:  and the review as for any fix; with no such answer, an empty fix still stops.
    291:  only the register it rebases each change as it closes, with no new gate or review.
    294:`cause` (`review`: a landing review that kept a change, a reply still unreadable after its one
    372:  the train's landing agent, reviewed again.
    375:- Writing or editing a review, a verification or a decision an agent didn't return.

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups; S=$(mktemp -d); cat > $S/v.py <<'EOF'
    import re, subprocess
    def show(f): return subprocess.run(["git","show","HEAD:"+f],capture_output=True,text=True,encoding="utf-8").stdout
    def words(t): return [w for w in t.split() if w != ">"]
    for f in ("docs/REFERENCE.md","plugins/factory/README.md","plugins/factory/skills/build/SKILL.md"):
        new=open(f,encoding="utf-8").read(); old=show(f)
        print(f,"words same:",words(old)==words(new))
    for a in "builder approver arbiter reviewer-code reviewer-docs reviewer-behaviour reviewer-test reviewer-ui reviewer-ux".split():
        t=open(f"plugins/factory/agents/{a}.md",encoding="utf-8").read()
        flat=" ".join(t.split())
        bad=re.findall(r"reads (?:it|your evidence|what you dropped) at `/sdlc:ship`|leave at `/sdlc:ship`|person at `/sdlc:ship`|`/sdlc:ship` (?:reruns it|reviews the diff|runs them)|and `/sdlc:ship` shows it|reviews the diff again either way|landing shows it with its own review",flat)
        body=t.split("---",2)[2]
        print(a,"land" , "/sdlc-factory:land" in t,"bad",bad,"long",[l[:40] for l in body.split("\n") if len(l)>100])
    EOF
    python3 -I $S/v.py; echo $S
Exit: 0
Output:
    docs/REFERENCE.md words same: True
    plugins/factory/README.md words same: True
    plugins/factory/skills/build/SKILL.md words same: True
    builder land True bad [] long ['<the command, asserting inside itself: g', '- DECISION: [default] (supersedes D2) Ke', '- DECISION: [blocking] Upgrade to Tier 2', '- DECISION: [blocking] Move R3 to Verifi']
    approver land True bad [] long []
    arbiter land True bad [] long []
    reviewer-code land True bad [] long []
    reviewer-docs land True bad [] long []
    reviewer-behaviour land True bad [] long []
    reviewer-test land True bad [] long []
    reviewer-ui land True bad [] long []
    reviewer-ux land True bad [] long ['- CHANGE: web/drafts.tsx:30: with no dra']
    <tmp>/tmp.YqnYUW8Ucn

### Call 7

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups; uv run --group dev pytest -q tests/test_registry.py::test_contributing_names_every_own_script_command tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths tests/test_skills.py::test_the_script_gates_each_build_before_any_reviewer
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 0.18s

### Call 8

Command:
    python3 -I <tmp>/tmp.YqnYUW8Ucn/v.py
Exit: 0
Output:
    docs/REFERENCE.md words same: True
    plugins/factory/README.md words same: True
    plugins/factory/skills/build/SKILL.md words same: True
    builder land True bad [] long ['<the command, asserting inside itself: g', '- DECISION: [default] (supersedes D2) Ke', '- DECISION: [blocking] Upgrade to Tier 2', '- DECISION: [blocking] Move R3 to Verifi']
    approver land True bad [] long []
    arbiter land True bad [] long []
    reviewer-code land True bad [] long []
    reviewer-docs land True bad [] long []
    reviewer-behaviour land True bad [] long []
    reviewer-test land True bad [] long []
    reviewer-ui land True bad [] long []
    reviewer-ux land True bad [] long ['- CHANGE: web/drafts.tsx:30: with no dra']

### Call 9

Command:
    grep -nE "review rounds stand in|the WAIT approves itself|an ESCALATE" plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    21:approval. The factory's review rounds stand in for ship's review: the reviewers checked each
    118:**With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    120:decide alone: a sensitive or irreversible path, `impact: major` or none proposed, an ESCALATE, a

