# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9ebf5479-04f6-4a12-87d9-d8f25caa200f
Task: rework

### Call 1

Command:
    cat .sdlc/work/552-cut-supervisor-prose/reviews/round-1/verified.md; cat .sdlc/work/552-cut-supervisor-prose/decisions.md; sed -n 346,362p plugins/factory/README.md; sed -n 172,186p plugins/factory/skills/build/SKILL.md; grep -n "S4. Ask" -A20 plugins/factory/skills/build/seed.md; grep -n "^def seed_preview" -A60 plugins/factory/scripts/factory.py; grep -n "^def _preview_cut" -A25 plugins/factory/scripts/factory.py; git status --short
Exit: 75
Output:
    552-cut-supervisor-prose: the machine's slots stayed short for 303.6s, so the command didn't run

### Call 2

Command:
    grep -n "^def seed_preview" -A60 plugins/factory/scripts/factory.py; grep -n "^def _preview_cut" -A25 plugins/factory/scripts/factory.py; grep -n "seed_question\|def build_question" -A45 plugins/factory/scripts/factory.py | sed -n 1,120p
Exit: 0
Output:
    12486-    claims the number), each nit its drafts take in beyond the group (`nits_beyond`, 371 R13),
    12487-    what it serves and where it came from as `/sdlc:intent` asks them, the
    12488-    GitHub issue a yes opens, the worktree and the `setup` command that runs on it, as
    12489-    configured, a Tier 2's spec and its spend so far, then `build_question()`'s run clauses,
    12490-    unchanged. A Tier 2 offers `revise a requirement` and leaves `no` to a dismissed dialog; a
    12491-    Tier 1 offers `no`."""
    12492-    tier, base = start["tier"], start["base"]
    12493-    seeds = _listed(start.get("ids") or [start["seed"]])
    12494-    parts = [f"Open {seeds} as Tier {tier} change NNN-{start['slug']} (NNN if still free when "
    12495-             "created)"]  # fmt: skip
    12496-    if beyond := start.get("nits_beyond"):
    12497-        # Each nit taken in beyond the group, which the yes takes off the register (371 R13).
    12498-        parts.append(f"taking in nit{'s' if len(beyond) > 1 else ''} {_listed(beyond)} from "
    12499-                     "the register")  # fmt: skip
    12500-    if serving:
    12501-        parts.append(serving)
    12502-    parts.append("found in a host" if origin == "host" else "found here")
    12503-    question = ", ".join(parts)
    12504-    if ids_from == "github":
    12505-        question += ", opening its GitHub issue with this title and intent"

### Call 3

Command:
    wc -c plugins/factory/skills/build/SKILL.md && cat plugins/factory/skills/build/*.md | wc -c && git grep -nE "how far behind|\(\`behind\`\)" -- docs README.md AGENTS.md plugins && git status --short
Exit: 0
Output:
       31466 plugins/factory/skills/build/SKILL.md
       58167
    docs/REFERENCE.md:1425:size, open questions, undone notes, findings, and how far behind `main` it is. Its size is a line
    plugins/factory/README.md:354:  and shows what moved and the undo, or, for a run it holds, how far behind the base it is. Only the change's own branch moves; never a stash, a merge of the base or a force. A
    plugins/factory/README.md:1391:                                           # signals a change (`behind`)
    plugins/factory/skills/build/SKILL.md:180:`from` → `head` and its `undo`, or, when it `held`, that the run resumes `<behind>` (`behind`)
     M docs/FEATURES.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/build/answers.md
     M plugins/factory/skills/build/hold.md
     M plugins/factory/skills/build/park.md
     M plugins/factory/skills/build/patch-round.md
     M plugins/factory/skills/build/rerun.md
     M plugins/factory/skills/build/seed.md
     M plugins/factory/skills/build/words.md
     M tests/test_skills.py
    ?? .sdlc/work/552-cut-supervisor-prose/

### Call 4

Command:
    python3 - <<'PY'
    from pathlib import Path
    def sub(f,a,b):
        p=Path(f);t=p.read_text();assert t.count(a)==1,(f,a);p.write_text(t.replace(a,b))
    R="plugins/factory/README.md"
    sub(R,"""  and shows what moved and the undo, or, for a run it holds, how far behind the base it is. Only the change's own branch moves; never a stash, a merge of the base or a force. A
      real conflict""","""  and shows what moved and the undo, or, for a run it holds, how far behind the base it is. Only the
      change's own branch moves; never a stash, a merge of the base or a force. A
      real conflict""")
    T="tests/test_skills.py"
    sub(T,"cut left 2,521 and 57,870.","cut left 2,521 and 58,167.")
    sub(T,"cut to 31,387 bytes.","cut to 31,466 bytes.")
    P=".sdlc/work/552-cut-supervisor-prose/plan.md"
    sub(P,"31,387","31,466"); sub(P,"57,870","58,167")
    PY
    git diff -U0 plugins/factory/README.md
Exit: 0
Output:
    -  and the undo. Only the change's own branch moves; never a stash, a merge of the base or a force. A
    +  and shows what moved and the undo, or, for a run it holds, how far behind the base it is. Only the
    +  change's own branch moves; never a stash, a merge of the base or a force. A
    @@ -978,8 +978,8 @@ take your words on their command line.
    -session reads, not one `factory.py` hands an agent: the build and land skills name it, and it says
    -how the supervisor reads where things stand (`status`, `sweep`, `train`, `instruct --list` and each
    -instruction's how-to-check words), picks what comes next, weighs one change or several before a
    -seed or an intent and landing now or waiting, and gives
    -you an update after every turn that did work, in the layout of `/sdlc:status`'s report, which
    -defines it: your ranked instructions, where things stand, and what's next for you. A context summary cuts a skill's text, so the one hook in
    -the factory's `hooks/hooks.json` runs `factory.py instruct --hook` at a session's start after a summary
    -(the `compact` matcher): it prints the file whole, then the open instructions, ranked first, into
    +session reads, not one `factory.py` hands an agent: the build and land skills name it. It holds the
    +supervisor's goal, the reads that start each update (`status`, `sweep`, `train`, `instruct --list`
    +and each instruction's how-to-check words), when to give one, and the few facts only the session
    +knows, such as a background task it started. You get an update after every turn that did work, in the
    +layout of `/sdlc:status`'s report, which defines it and the order of picks: your ranked
    +instructions, where things stand, and what's next for you. A context summary cuts a skill's text, so
    +the one hook in the factory's `hooks/hooks.json` runs `factory.py instruct --hook` at a session's
    +start after a summary (the `compact` matcher): it prints the file whole, then the open instructions, ranked first, into

### Call 5

Command:
    uv run --group dev python /tmp/552-rewrap.py
Exit: 0
Output:
    as built | exit 0 | want 0 |
    rewrapped | exit 0 | want 0 |
    a read gone | exit 1 | want 1 | gone: factory.py sweep

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py accept 552
Exit: 0
Output:
        },
        {
          "name": "Prose alone",
          "command": "test -n \"$SDLC_BASE\" || exit 1\ngit diff --quiet \"$SDLC_BASE\" -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land || exit 1\ngit ls-files --others --exclude-standard -- scripts plugins/factory/
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "c94c4dee61767cdb9587839debd86ea5ade43c61",
      "problems": [],
      "warnings": []
    }

### Call 7

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 8

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    476 files already formatted

### Call 9

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_holding.py tests/test_surface.py tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    ........................................................................ [  7%]
    ........................................................................ [ 15%]
    ........................................................................ [ 23%]
    ........................................................................ [ 31%]
    ........................................................................ [ 39%]
    ........................................................................ [ 47%]
    ........................................................................ [ 55%]
    ........................................................................ [ 63%]
    ........................................................................ [ 71%]
    ........................................................................ [ 79%]
    ........................................................................ [ 87%]
    ........................................................................ [ 95%]
    ...........................................                              [100%]
    907 passed in 240.46s (0:04:00)

### Call 10

Command:
    ! git grep -n "shows how far behind it was" -- docs README.md AGENTS.md plugins
Exit: 75
Output:
    552-cut-supervisor-prose: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 11

Command:
    ! git grep -n "shows how far behind it was" -- docs README.md AGENTS.md plugins
Exit: 75
Output:
    552-cut-supervisor-prose: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 12

Command:
    ! git grep -n "shows how far behind it was" -- docs README.md AGENTS.md plugins
Exit: 75
Output:
    552-cut-supervisor-prose: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 13

Command:
    ! git grep -n "shows how far behind it was" -- docs README.md AGENTS.md plugins
Exit: 75
Output:
    552-cut-supervisor-prose: the machine's slots stayed short for 303.1s, so the command didn't run

