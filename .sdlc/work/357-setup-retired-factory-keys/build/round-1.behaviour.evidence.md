# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7f0f3880-baff-41ac-b032-7a0897784aab
Task: review

### Call 1

Command:
    ls -R .sdlc/work/357-setup-retired-factory-keys && git log --oneline -8 && git status --short && git diff --stat main...HEAD
Exit: 0
Output:
    step.md
    667805c6 Close 355-machine-budget
    7ba33d9e One machine budget for the factory instead of separate contention knobs
    8e44abdb File 2026-12-13-12
    d9f37a6a Close 354-evidence-redact-host-patterns
    cc6ad9c5 A host can name what evidence records redact, so its own content check never ejects a change for a command the builder ran
    c02ef28b Close 352-evidence-heredoc-parts
    095c6763 A cited command from a call that holds a heredoc counts as run
    c6d53b20 Close 353-tests-ignore-global-git-config
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/sdlc.py
     M skills/setup/SKILL.md
     M skills/setup/drafts.md
     M tests/test_machine.py
     M tests/test_setup_lifecycle.py
     M tests/test_skills.py
    ?? .sdlc/work/357-setup-retired-factory-keys/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/.sdlc/work/357-setup-retired-factory-keys && cat intent.md spec.md; cat build/round-1.gate.md; cat decisions.md; ls -a . 
Exit: 0
Output:
        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    # Decisions

    - [ ] D1 (builder round 1, default): When does core drop `FACTORY_KEYS["gate_jobs"]`? Going ahead with: it stays past 1.16.0 until a later release removes it by hand, unless told otherwise.
      - OPTION: keep until a later release removes it by hand — hosts on 1.16.0+ still get a `breaking` entry; it isn't tracked in deprecations.toml
      - OPTION: add a deprecations.toml shim entry with a `remove_in` (e.g. 1.18.0) — release enforces its removal; one more shim to carry
      - WHY: the spec's *Contracts touched* leaves which release drops the note to the person, and this entry is a note about a retired key, not a shim
    .
    ..
    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

### Call 3

Command:
    git diff -- scripts plugins skills docs AGENTS.md
Exit: 0
Output:
    -  that changed under an override (`changed`). For the process and review docs, which hold only
    +  that changed under an override (`changed`), a `factory` key the base branch's
    +  `.sdlc/factory.toml` sets that a later release stops reading (`deprecated`). For the process and review docs, which hold only
       this repo's answers (`layout: answers`), only two: the plugin's guide changed since the record
       (`guide-changed`, a note to read, never a refresh), and a block whose heading the guide has
       nowhere (`unknown`), which no reader can place.
    @@ -210,7 +212,12 @@ title: it says what the plugin reads from the doc, which whoever edits it later
       `/sdlc:uninstall` leaves them.
     - **What the plugin update changed** (`drift`), on a repo already set up. Show `breaking` first,
       each with what it breaks and its `fix`: a retired key is edited to the key that replaced it, an
    -  override lacking a heading or key gets it back (or a `reset`). Then each `refresh` doc as one
    +  override lacking a heading or key gets it back (or a `reset`). A `factory` entry, in `breaking`
    +  or `report` (`deprecated`, the one `report` class drafted without being asked), is drafted as
    +  its `proposed` edit to `.sdlc/factory.toml`, shown as a diff from the file to it: its key's one
    +  line (`line`, `text`) taken out, every other line as written, and its `fix` saying what that
    +  changes. One with no `proposed` (`drift` ran in a change's worktree, or the key isn't a plain
    +  top-level line) is shown with its `fix` and no edit. Then each `refresh` doc as one
       diff from the host's text to its `proposed`, naming each block taken and whether the plugin
       `added`, `refreshed` or `removed` it. Then `report`, with no edit drafted: for a `conflict`,
       both texts side by side, for the human to merge by hand or leave; for `differs`, that there is

### Call 4

Command:
    W=<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys; S=$(mktemp -d); echo "$S"; cd "$S" && git init -q -b main host && cd host && git config user.email t@example.com && git config user.name t && mkdir .sdlc && printf '# factory\n  gate_jobs = 3  # most gates\n\n[machine]\n# slots = 4\n' > .sdlc/factory.toml && printf '[git]\nbase = "main"\n' > .sdlc/config.toml && git add -A && git commit -qm init && uv run --quiet --script $W/scripts/sdlc.py drift
Exit: 0
Output:
      "breaking": [],
      "refresh": [],
      "report": [
        {
          "what": "factory",
          "where": ".sdlc/factory.toml: gate_jobs",
          "line": 2,
          "text": "  gate_jobs = 3  # most gates",
          "now": "[machine] slots",
          "until": "1.16.0",
          "path": ".sdlc/factory.toml",
          "proposed": "# factory\n\n[machine]\n# slots = 4\n",
          "detail": "deprecated: 1.16.0 stops reading it",
          "class": "deprecated",
          "fix": "remove the line: [machine] slots replaces it"
        }
      ],
      "docs": {}
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys

### Call 5

Command:
    cd <tmp>/tmp.ubtM3rAuIO/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/plugins/factory/scripts/factory.py config
Exit: 0
Output:
      },
      "gate_jobs": 3,
      "machine": {
        "slots": 10,
        "gate_jobs": 3,
        "gate_weight": 2
      },
      "park": {
        "exit": null,
        "deadline": 60,
        "retry": 5
      },
      "evidence": {
        "redact": []
      },
      "warnings": [
        "gate_jobs is deprecated (.sdlc/factory.toml on main, line 2: gate_jobs = 3  # most gates): [machine] slots sets the machine's budget, and a gate's weight in it is the plugin's; gate_jobs still bounds the gates at once, until 1.16.0 sto
      ]
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys

### Call 6

Command:
    cd <tmp>/tmp.ubtM3rAuIO/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/scripts/sdlc.py readiness; printf '# factory\n\n[machine]\n# slots = 4\n' > .sdlc/factory.toml && uv run --quiet --script <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/scripts/sdlc.py drift && uv run --quiet --script <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/scripts/sdlc.py readiness; git diff
Exit: 0
Output:
      "defaults": {
        "process": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/defaults/SDLC.md",
        "review": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/defaults/REVIEW.md",
        "project": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/defaults/PROJECT.md",
        "product": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/defaults/PRODUCT.md",
        "health": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/defaults/HEALTH.md"
      },
      "issue_forms": {}
    }
    diff --git a/.sdlc/factory.toml b/.sdlc/factory.toml
    index 8a6aaba..3969135 100644
    --- a/.sdlc/factory.toml
    +++ b/.sdlc/factory.toml
    @@ -1,5 +1,4 @@
     # factory
    -  gate_jobs = 3  # most gates

     [machine]
     # slots = 4
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys

### Call 7

Command:
    cd <tmp>/tmp.ubtM3rAuIO/host && git checkout -q .sdlc/factory.toml && git worktree add -q ../wt -b other && cd ../wt && uv run --quiet --script <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/scripts/sdlc.py drift && cd ../host && printf '# factory\ngate_jobs = 1\n' > .sdlc/factory.toml && git commit -qam one && uv run --quiet --script <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/scripts/sdlc.py drift
Exit: 0
Output:
      "breaking": [],
      "refresh": [],
      "report": [
        {
          "what": "factory",
          "where": ".sdlc/factory.toml: gate_jobs",
          "line": 2,
          "text": "gate_jobs = 1",
          "now": "[machine] slots",
          "until": "1.16.0",
          "path": ".sdlc/factory.toml",
          "proposed": "# factory\n",
          "detail": "deprecated: 1.16.0 stops reading it",
          "class": "deprecated",
          "fix": "remove the line: 1 is the default, so removing it changes nothing"
        }
      ],
      "docs": {}
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys

### Call 8

Command:
    SDLC_CPUS=${SDLC_CPUS:-2} uv run --group dev pytest -q -n 2 tests/test_setup_lifecycle.py -k "factory" 
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .....                                                                    [100%]
    5 passed in 42.29s

### Call 9

Command:
    cd <tmp>/tmp.ubtM3rAuIO/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/plugins/factory/scripts/factory.py config | grep 'gate_jobs is deprecated'
Exit: 0
Output:
        "gate_jobs is deprecated (.sdlc/factory.toml on main, line 2: gate_jobs = 1): remove the line: 1 is the default, so it changes nothing, and [machine] slots sets the machine's budget, until 1.16.0 stops reading it"
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys

### Call 10

Command:
    uv run --group dev pytest -q -n 2 tests/test_machine.py -k "gate_jobs or factory_keys or key_line"; git status --short
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .........................                                                [100%]
    25 passed in 1.66s
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/sdlc.py
     M skills/setup/SKILL.md
     M skills/setup/drafts.md
     M tests/test_machine.py
     M tests/test_setup_lifecycle.py
     M tests/test_skills.py
    ?? .sdlc/work/357-setup-retired-factory-keys/

### Call 11

Command:
    grep -n "drift_pending\|def setup_nudge\|setup matches this\|complete\b.*=\|\"complete\"" scripts/sdlc.py | head -40; grep -n -A14 "^def drift_pending" scripts/sdlc.py; grep -n -B30 "setup matches this plugin" scripts/sdlc.py | head -70; grep -n -A30 "^def setup_nudge" scripts/sdlc.py; grep -n "readiness\|complete\|drift" skills/setup/SKILL.md | head -30
Exit: 0
Output:
    11710-# `claude plugin list` reports: read by the update check (`scripts/updates.py`), upstream bugs
    11711-# (`scripts/upstream.py`) and the retrospective, so they stay here, where each reads them.
    11712-UPDATE_TIMEOUT = 10  # seconds, for `git ls-remote` and for `claude plugin list`, each
    11713-# The plugins one release carries, in the order their steps run, and the marketplace they're from.
    11714-UPDATE_PLUGINS = ("sdlc", "sdlc-factory")
    3:description: Set a repo up for the sdlc plugin, or check that it still is, and after a plugin update refresh what the update changed under it — first asks whether it's a lightweight repo or a product, run by one person or a team, tracked
    14:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py readiness *)'
    17:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py drift *)'
    36:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py readiness && \
    38:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py drift && \
    42:`readiness` lists each item with `ok`, `missing`, `warn` or `n/a`, and says `complete` when
    43:there is nothing to draft: every item answered and nothing in `drift`'s `breaking`, `refresh`
    48:resolved now; `drift` what the plugin changed under the docs setup copied. `readiness`'s
    56:**With `complete` true and no argument, say the repo is set up, list `unset` as the commands a
    61:**Otherwise** (not `complete`, or the argument `product`, `project` or `reset`), `Read`
    62:`${CLAUDE_PLUGIN_ROOT}/skills/setup/drafts.md` now. `drafts.md` holds what `drift`'s lists mean,
    94:Then record what setup offered, so the next `drift` compares against it. `--created` names each
    101:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py readiness && \
    105:Every item written should now be `ok`, `drift` included unless the human left a `refresh` out. One that isn't is a draft that didn't do what it said: say
    125:commit for every path in `uncommitted` as `readiness` now gives it:

### Call 12

Command:
    uv run --group dev pytest -q -n 2 tests/test_setup_lifecycle.py tests/test_machine.py tests/test_skills.py -k "factory or gate_jobs or key_line"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 42%]
    ........................................................................ [ 85%]
    ........................                                                 [100%]
    168 passed in 2.61s

