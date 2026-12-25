# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: edfd1a85-24a3-4480-a0cd-b9b393619d9f
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/570-grill-and-split-ideas/.sdlc/work/570-grill-and-split-ideas && ls -R . | head -50 && cat intent.md && cat spec.md 2>/dev/null | head -150; cat checks.md; cat build/round-1.gate.md | head -30; cat decisions.md 2>/dev/null | head -30
Exit: 0
Output:
    tr -s '[:space:]' ' ' < NOTICE | grep -qF "is the idea behind Matt Pocock's grilling skill. No text of that skill is used." &&
    ! grep -qi 'pocock' skills/idea/grill.md
    ```
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Worktree: 9562eece6abb42fb5ffb8040517e070fb9fd975a
    Untracked: 11
    Build: 771fdbe4d159177a
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 682.6s, ended 2026-12-25T10:40:39Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/570-grill-and-split-ideas && cat skills/idea/SKILL.md skills/idea/grill.md; git status --short | head -30; grep -n -i 'idea' docs/FEATURES.md | head; grep -n 'sdlc:idea' docs/PROCESS.md README.md; grep -n -i 'grill\|Explore' docs/REFERENCE.md NOTICE
Exit: 0
Output:
     M skills/idea/SKILL.md
     M tests/test_bugs.py
     M tests/test_evals.py
     M tests/test_skills.py
    ?? .sdlc/work/570-grill-and-split-ideas/
    ?? evals/idea-grill/
    ?? skills/idea/grill.md
    55:- **`seed`**: an entry in the register, tagged `[idea]`, `[bug]` or `[nit]`: a change request no change has taken up yet. Specified: `docs/REFERENCE.md`. Depends on: `inbox.md`.
    75:- **`filed notes`**: the design notes of an idea or bug with more to it than its entry says, drafted by `/sdlc:idea` or `/sdlc:bug` when it is filed, shown in the filing question, and kept in `.sdlc/reports/notes/<id>.md` in the main che
    101:- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch, and keeps its design notes when there is more to say. An unclear idea nobody d
    105:- **`/sdlc:triage`**: reads the issues people filed and proposes a verdict for each: an idea, a bug, an open change's `closes:`, or closed. Specified: `skills/triage/SKILL.md`. Depends on: `seed`, `Sdlc-Triaged`.
    198:- **`product doc`**: the product's outcomes and the evidence the retro scores them by, and its Horizon of long-term ideas, which nothing counts. Specified: `defaults/PRODUCT.md`. Depends on: `outcome`.
    docs/PROCESS.md:96:  idea["/sdlc:idea<br/>calls: config, entries, status, next-entry, inbox-commit<br/>offers a grilling: Explore agents look facts up"] --> widea["WAIT: /sdlc:idea"]
    README.md:21:| `/sdlc:idea` | when you think of something for later: file it in the inbox, or edit or retire one (`--retire <id> <reason>` retires one straight away); an unclear idea is offered a grilling first, and one better as several se
    README.md:127:not ready to be a change go in `.sdlc/work/inbox.md`, where `/sdlc:idea` files them from any
    docs/REFERENCE.md:50:explore = "/db:explore"                     # a skill or command for looking at the system itself
    docs/REFERENCE.md:1159:where nothing was discussed, a line under the heading saying which. After a grilling, which
    docs/REFERENCE.md:1161:apart: each decision the person settled is the person's, each fact an Explore agent found is
    NOTICE:9:skills/idea/grill.md is written for this plugin. Its method (the decisions an idea leaves open,
    NOTICE:11:Matt Pocock's grilling skill. No text of that skill is used.

### Call 3

Command:
    sed -n 5,12p NOTICE; sed -n 1155,1166p docs/REFERENCE.md; grep -n -iE 'write|AskUserQuestion|work.edits|--from|inbox-commit|pocock' skills/idea/grill.md; export SDLC_CPUS=2; uv run --group dev pytest -q -n 2 tests/test_skills.py -k "idea" tests/test_bugs.py tests/test_evals.py -k "idea or notes or after_line" 2>&1 | tail -8
Exit: 0
Output:
    laid out as a tree and settled in rounds, each with a recommended answer) is the idea behind
    Matt Pocock's grilling skill. No text of that skill is used.


    **Design notes, kept when an entry is filed.** An entry is short and committed; the discussion
    behind it is neither. When there is more than the entry says, `/sdlc:idea` and `/sdlc:bug` draft
    design notes with it: what was decided and turned down, and why, or the supervisor's own reading
    where nothing was discussed, a line under the heading saying which. After a grilling, which
    `/sdlc:idea` offers for an unclear idea nobody discussed, the notes keep three kinds of line
    apart: each decision the person settled is the person's, each fact an Explore agent found is
    marked as looked up, with its path, and each decision still open is marked open, its
    recommendation never written as the person's. The filing question shows them
    whole, and after the yes they are written to `.sdlc/reports/notes/<id>.md` in the main checkout,
    the folder `sdlc.py config`'s `work.notes` names. They are never committed, never on an issue, and
    read by neither `status`, the board nor the retrospective, so they stay on the machine that filed
    bringing up nodes...
    bringing up nodes...

    .........................................................                [100%]
    57 passed in 1.92s

