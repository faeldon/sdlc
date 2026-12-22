# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7539083f-5509-4db8-ac1b-6eb269a5f63a
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/531-instruct-skill; ls .sdlc/work/531-instruct-skill .sdlc/work/531-instruct-skill/build .sdlc/work/531-instruct-skill/reviews; git log --oneline -5; git status --short; echo $SDLC_CPUS
Exit: 0
Output:
    65d9b065 Close can land a change through a pull request
    cdb5faf7 File 2026-12-22-27
    b460631d Close 529-check-timeout-says-so
    23500ff9 An acceptance check's time limit is the repo's to set, and a check that runs out says it timed out
     M AGENTS.md
     M docs/FEATURES.md
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/prompts/orienting.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/words.md
     M scripts/board.html
     M scripts/retro.py
     M tests/test_board.py
     M tests/test_skills.py
     M tests/test_supervisor.py
    ?? .sdlc/work/531-instruct-skill/
    ?? plugins/factory/skills/instruct/
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/531-instruct-skill/.sdlc/work/531-instruct-skill; cat intent.md spec.md checks.md build/round-1.gate.md; ls runs; cat decisions.md 2>/dev/null
Exit: 1
Output:
        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-test.sessions
    reviewer-ui.sessions
    reviewer-ux.sessions
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/531-instruct-skill; git diff; cat plugins/factory/skills/instruct/*.md
Exit: 0
Output:
    --- a/AGENTS.md
    +++ b/AGENTS.md
    @@ -445,7 +445,7 @@ Changing a skill or the script usually means satisfying these, so know them befo
       description is >80 chars and says when *not* to use it; `disable-model-invocation: true` and
       `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
       `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, and the factory's
    -  `build`, `eval`, `review`, `land` and `decide`) have exactly one heading containing
    +  `build`, `eval`, `review`, `land`, `decide` and `instruct`) have exactly one heading containing
       `WAIT`, in `SKILL.md`, which asks its literal question in an `AskUserQuestion` dialog (2–4
       answers, publish's `no` first, only a chosen yes approves), its yes options carrying what the yes
       writes as their `preview` (cut past 40 lines to its approving part, naming where the rest is;
    diff --git a/docs/FEATURES.md b/docs/FEATURES.md
    index 9e9787b2..de58722e 100644
    --- a/docs/FEATURES.md
    +++ b/docs/FEATURES.md
    @@ -80,7 +80,7 @@ graph LR
     - **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (unevaluated). Specified: `plugins/factory/README.md`. Depends on: `change
     - **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person.
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/531-instruct-skill; ls plugins/factory/skills/instruct; grep -n "def cmd_instruct\b" -A140 plugins/factory/scripts/factory.py; grep -n "def cmd_instruct_set\|def instruct_\|def cmd_instruct\|def read_instructions\|\"instruct\"\|add_parser(\"instruct" -A3 plugins/factory/scripts/factory.py | head -150
Exit: 0
Output:
    --
    7754:def cmd_instruct_hook(root: Path) -> int:
    7755-    """`instruct --hook` (485 R12, 508 R13), the factory's `SessionStart` hook after a context
    7756-    summary: plain text, never JSON, for the session's context. In an agent's session
    7757-    (`AGENT_SESSION_ENV`) nothing. Else a line naming `orienting.md` by its path in the running
    --
    7793:def cmd_instruct_close(root: Path, ident: str) -> int:
    7794-    """`instruct --close S<n>` (434 R5): append a `close` row, `why: said`, for an open line;
    7795-    refused, writing nothing, in an agent's session, or for an id with no line or one closed."""
    7796-    if why := _agent_refusal("instruct --close"):
    --
    7816:def cmd_instruct_list(root: Path) -> int:
    7817-    """`instruct --list` (434 R7): every open line, as JSON, and any problem reading the ledger.
    7818-    Writes nothing and takes no lock."""
    7819-    lines, problems = open_instructions(root)
    --
    7824:    "instruct",
    7825-    "record the person's instruction about the queue, from .sdlc/reports/instruction.md",
    7826-    exclusive(
    7827-        arg("--close", metavar="S<n>", help="close an open line, as the person says"),

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/531-instruct-skill; git diff -- plugins scripts tests
Exit: 0
Output:
    +    root, tree = _scene(tmp_path)
    +    for text in ("", " \n"):
    +        _words(root)
    +        for write in (_check, _name, _from):
    +            write(root, text)
    +        code, out = _instruct(capsys, tree)
    +        assert code == 0 and out["refusals"] == [], out
    +        row = _rows(root)[-1]
    +        assert (row["check"], row["name"], row["clarified_from"]) == (None, None, None), row
    +    _name(root, "Land 288 alone")
    +    _check(root, "")
    +    code, out = _set(capsys, tree, "S1")
    +    assert code == 0 and out["refusals"] == [], out
    +    row = _rows(root)[-1]
    +    assert row["name"] == "Land 288 alone" and "check" not in row and "rank" not in row, row
    +    _name(root, "")
    +    _check(root, "count them")
    +    assert _set(capsys, tree, "S1", "2")[0] == 0
    +    row = _rows(root)[-1]
    +    assert (row["check"], row["rank"]) == ("count them", 2) and "name" not in row, row

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/531-instruct-skill; git diff -- docs; grep -rn "Focus priorities\|Words about the queue" --include=* -r AGENTS.md docs plugins scripts tests; grep -n "^###\|^## " plugins/factory/prompts/orienting.md | tail -20; grep -n "instruct" plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    15:### What to read
    33:### Status is one input
    41:### Counted and read
    50:### The order of picks
    107:### One change or several
    119:### Landing now or waiting
    143:### Noise to filter
    150:## The person's session
    152:### When to update
    159:### The update
    187:### When nothing changed
    192:### Standing instructions
    199:### How to check
    209:### Claude Code's own features
    217:### After a summary
    35:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct *)'
    96:ledger (*Words about the queue*, in `words.md`) with `instruct --list`, and act on what they say:
    97:a hold through `hold`, never through the ledger itself. `start`'s `instructions` gives the lines
    101:a finding, or says something about the queue (an instruction, its rank, name or check, or that it is
    108:ranked instructions. It says how to read and judge; this skill still says what to run.

### Call 7

Command:
    uv run --group dev pytest -q -rs tests/test_skills.py -k "instruct or stay_under_their_budgets or skills_were_found" tests/test_supervisor.py::test_an_empty_file_sets_nothing_and_refuses_nothing tests/test_board.py::test_the_focus_panel_shows_a_row_a_line tests/test_board.py::test_the_bands_keep_their_place
Exit: 0
Output:
    ............................                                             [100%]
    28 passed, 565 deselected in 39.55s

### Call 8

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py config >/dev/null && uv run --quiet --script plugins/factory/scripts/factory.py instruct --list
Exit: 0
Output:
            "2026-12-22-20",
            "2026-12-22-19",
            "2026-12-22-21",
            "2026-12-22-22",
            "2026-12-22-23",
            "2026-12-22-24",
            "2026-12-22-25",
            "2026-12-22-26"
          ],
          "until": null,
          "points": [],
          "stale": false,
          "rank": 1,
          "check": "`sdlc.py status --all` lists none of 2026-12-22-13, -14, -15, -16, -17, -20 or 527's PR-mode nits (2026-12-22-19, -21 to -26) as open, and each has a Close commit on main.",
          "name": "Build the PR landing feature in full",
          "clarified_from": null
        }
      ],
      "problems": []
    }

### Call 9

Command:
    uv run --group dev pytest -q -rs tests/test_feature_map.py tests/test_surface.py
Exit: 0
Output:
    ...................................................                      [100%]
    51 passed in 13.94s

