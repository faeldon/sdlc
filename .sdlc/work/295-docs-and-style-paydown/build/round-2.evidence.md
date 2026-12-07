# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1d352725-7488-422f-b339-bba0fe2c53a6
Task: rework

### Call 1

Command:
    sed -n 415,432p plugins/factory/skills/build/SKILL.md; grep -n "restart_first" skills/update/SKILL.md | head -3; awk 'length>100{print FILENAME":"NR": "length}' plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:81: 125
    plugins/factory/skills/land/SKILL.md:82: 113
    plugins/factory/skills/land/SKILL.md:90: 170
    plugins/factory/skills/land/SKILL.md:92: 101
    plugins/factory/skills/land/SKILL.md:108: 123
    plugins/factory/skills/land/SKILL.md:140: 952
    plugins/factory/skills/land/SKILL.md:148: 104
    plugins/factory/skills/land/SKILL.md:158: 113
    plugins/factory/skills/land/SKILL.md:178: 119
    plugins/factory/skills/land/SKILL.md:200: 111
    plugins/factory/skills/land/SKILL.md:221: 102
    plugins/factory/skills/land/SKILL.md:230: 127
    plugins/factory/skills/land/SKILL.md:243: 110
    plugins/factory/skills/land/SKILL.md:265: 101
    plugins/factory/skills/land/SKILL.md:296: 108
    plugins/factory/skills/land/SKILL.md:298: 115
    plugins/factory/skills/land/SKILL.md:304: 101
    plugins/factory/skills/land/SKILL.md:338: 126
    plugins/factory/skills/land/SKILL.md:353: 155
    plugins/factory/skills/land/SKILL.md:357: 111

### Call 2

Command:
    sed -n 104,118p plugins/factory/skills/land/SKILL.md; echo ---; sed -n 174,184p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    run twice, each run being paid. Then run `land-check <NNN…>` again over the batch, so its signals,
    `shown` and question carry each result: under a change's cases, each that failed with its graders
    and where its traces are, each that hit the environment, and a skip with why; and the question,
    `its failed or skipped skills' cases approved as shown`, whose yes approves them as `/sdlc:ship`'s
    `wrong` answers one.

    **With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    asking`, and go to Step 3 with `--by auto`. A signal is anything the plugin's rules don't let it
    ---
      `Skill evals:` line ship reads (a skipped run says why, and is no stop):
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases <NNN>`

    Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it
    exits before the next. The loop runs neither before a commit. After it, as stacked, the loop runs a change's acceptance
    checks itself while its `checks.md` is the file this yes covered (`train --begin` records its
    hash and each check); a `checks.md` changed since runs unattended only when every added or edited
    command passes the script's read-only list and the approver judges it harmless, and otherwise
    stops at `accept` for you.

    **Each fix the person asked for** (`yes, with a change`), one for each change they named: write

### Call 3

Command:
    cp plugins/factory/skills/land/SKILL.md /tmp/t295/land.before && python3 /tmp/t295/refill.py plugins/factory/skills/land/SKILL.md "108-109 178-182" && python3 /tmp/t295/same.py /tmp/t295/land.before plugins/factory/skills/land/SKILL.md && git diff -U0 plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -107,2 +107,4 @@ its rerun too), one the sandbox spoiled, or a skipped run is no stop here but a
    -shows. When the person declines that prompt, record the decline in these words, never theirs,
    -behind its own prompt: `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases
    +shows. A run takes minutes, so run it with the Bash tool's `run_in_background` and read its JSON
    +when it exits, before the next step. When the person declines that prompt, record the decline in
    +these words, never theirs, behind its own prompt:
    +`uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py cases
    @@ -176,5 +178,6 @@ holds, so the harness asks before each run, for each change in the batch in orde
    -The loop runs neither before a commit. After it, as stacked, the loop runs a change's acceptance
    -checks itself while its `checks.md` is the file this yes covered (`train --begin` records its
    -hash and each check); a `checks.md` changed since runs unattended only when every added or edited
    -command passes the script's read-only list and the approver judges it harmless, and otherwise
    -stops at `accept` for you.
    +Each can take minutes: run it with the Bash tool's `run_in_background`, and read its JSON when it
    +exits before the next. The loop runs neither before a commit. After it, as stacked, the loop runs a
    +change's acceptance checks itself while its `checks.md` is the file this yes covered
    +(`train --begin` records its hash and each check); a `checks.md` changed since runs unattended only
    +when every added or edited command passes the script's read-only list and the approver judges it
    +harmless, and otherwise stops at `accept` for you.

### Call 4

Command:
    python3 - <<'EOF'
    p="scripts/sdlc.py"; s=open(p).read()
    a="    # /sdlc:update handles that through `update --installed`'s `restart_first`.\n"
    b="    # /sdlc:update handles that through `update`'s `restart_first`.\n"
    assert s.count(a)==1; open(p,"w",newline="\n").write(s.replace(a,b))
    p="plugins/factory/skills/build/SKILL.md"; s=open(p).read()
    a="""uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
    ```

    """
    b="""uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed <id>
    ```

    The repo's setup command it may run can take minutes, so run it with `run_in_background` and read
    its JSON when it exits, before carrying on.

    """
    assert s.count(a)==1; open(p,"w",newline="\n").write(s.replace(a,b))
    EOF
    grep -n "SETUP_TIMEOUT\b" plugins/factory/scripts/factory.py | head -3; grep -n "def update_report" -A3 scripts/sdlc.py | head; grep -n '"restart_first"' scripts/sdlc.py
Exit: 0
Output:
    8563:SETUP_TIMEOUT = 15 * 60
    8576:            stdin=subprocess.DEVNULL, timeout=SETUP_TIMEOUT, env=child_env(),
    8579:        return {"command": command, "exit": None, "output": f"timed out after {SETUP_TIMEOUT}s"}
    10833:def update_report(root: Path, home: Path) -> dict:
    10834-    """`update`'s JSON: the check made now (and cached), every install found, the ones in other
    10835-    repos (`elsewhere`), whether to restart first, and this host's steps, in the order they run.
    10836-    No steps while everything here is current, or the plugin is read in place."""
    10816:    out |= {"restart_first": None, "reason": None}
    10830:    return out | {"restart_first": _older(out["running"], top["version"])}
    10845:        "restart_first": None,
    10868:        report["restart_first"] = _older(running, top["version"])

### Call 5

Command:
    sed -i '' 's/^- `\.sdlc\/work\/NNN/&/' /dev/null; python3 - <<'EOF'
    p=".sdlc/work/295-docs-and-style-paydown/plan.md"; s=open(p).read()
    a="""- `plugins/factory/skills/build/SKILL.md`: the `gate` step says to run it with
      `run_in_background` and read its JSON when it exits (2026-12-07-22)."""
    b="""- `plugins/factory/skills/build/SKILL.md`: the `gate` and `open-seed` steps say to run them with
      `run_in_background` and read their JSON when they exit (2026-12-07-22; `open-seed` runs the
      host's `worktree_setup`, allowed 15 minutes, added in round 2)."""
    assert s.count(a)==1; open(p,"w",newline="\n").write(s.replace(a,b))
    EOF
    uv run --group dev ruff check scripts/sdlc.py && uv run --group dev ruff format --check scripts/sdlc.py && uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_playbook.py tests/test_evals.py tests/test_update.py && uv run --quiet --script scripts/sdlc.py accept 295
Exit: 0
Output:
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The gate, open-seed, cases and accept steps say to run in the background",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'can take minutes, so run it with `run_in_background` and read its JSON when it exits, before carrying on' && \\\ntr -s '[:space:]' ' ' < plugins/fac
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }
    [This command modified 1 file you've previously read: .sdlc/work/295-docs-and-style-paydown/plan.md. Call Read before editing.]

## Run 2

Session: 1d352725-7488-422f-b339-bba0fe2c53a6
Task: mend

### Call 1

Command:
    uv run --group dev ruff check scripts/sdlc.py && uv run --group dev ruff format --check scripts/sdlc.py && uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_playbook.py tests/test_evals.py tests/test_update.py && uv run --quiet --script scripts/sdlc.py accept 295
Exit: 0
Output:
          "command": "test \"$(grep -c 'fmt: skip' tests/test_train.py)\" -le 3 && \\\ntest \"$(grep -c 'fmt: skip' tests/test_autopilot.py)\" -le 3",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The gate, open-seed, cases and accept steps say to run in the background",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'can take minutes, so run it with `run_in_background` and read its JSON when it exits, before carrying on' && \\\ntr -s '[:space:]' ' ' < plugins/fac
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

