# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6af5f7db-f548-4bae-b59b-0861f57e3842
Task: land-review

### Call 1

Command:
    git diff d455872fbd19952d5d4154185cee69f3b12563d1...HEAD --stat; ls -R .sdlc/work/357-setup-retired-factory-keys; echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    code.md
    docs.md
    test.md

    .sdlc/work/357-setup-retired-factory-keys/runs:
    approver.sessions
    arbiter.sessions
    builder.sessions
    costs.jsonl
    land-step.md
    land-times.jsonl
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    cpus=1

### Call 2

Command:
    cat .sdlc/work/357-setup-retired-factory-keys/intent.md .sdlc/work/357-setup-retired-factory-keys/spec.md .sdlc/work/357-setup-retired-factory-keys/decisions.md
Exit: 0
Output:
    - **Putting factory keys into `RETIRED_KEYS` under a `factory.` prefix.** `RETIRED_KEYS` is keyed by `config.toml` section, and drift walks `config.toml` to match against it. Mixing in a second file's keys would have the config walk call a
    - **Gating the check on `factory_enabled()`.** That reads each person's own Claude Code settings, so two teammates would get different `drift` and `complete` answers for the same commit. A file the factory reads still matters to a host that
    - **Rewriting `factory.toml` through a TOML library.** It drops comments and reorders keys, which the intent rules out. A line scan removes only the key's line.
    - **Reading the checkout's `factory.toml`, as drift does for `config.toml`.** A change's worktree could hide or invent a key, and the factory never reads it there.
    - **Dropping the factory's warning in favour of setup.** A host that never runs setup would lose the only notice it gets.
    - **Proposing `[machine] slots = <n>` as the replacement.** Unset, the pool is the usable cores, which is right for most hosts. Writing a number would pin one machine's core count into a shared file.

    ## Verification

    - `./check.sh`: ruff clean, format clean, every test passing (the new ones included), and `claude plugin validate --strict` passing.
    - `uv run --group dev pytest -q tests/test_setup_lifecycle.py tests/test_machine.py tests/test_skills.py -n auto`: all pass.
    - By hand, in a scratch host with the factory: commit `gate_jobs = 3` to `.sdlc/factory.toml` on `main`, then run `uv run --quiet --script <path-to-clone>/scripts/sdlc.py drift`. Healthy output has one `report` entry with `class: "deprecate
    - The person runs `/sdlc:setup` in that host. The Step 4 dialog shows the one-line diff. After yes, the file has lost only that line, `drift` has no factory entry, and the suggested commit names `.sdlc/factory.toml`.

    # Decisions

    - [x] D1 (builder round 1, default): When does core drop `FACTORY_KEYS["gate_jobs"]`? Going ahead with: it stays past 1.16.0 until a later release removes it by hand, unless told otherwise. → decided: the assumed default, confirmed
      - OPTION: keep until a later release removes it by hand — hosts on 1.16.0+ still get a `breaking` entry; it isn't tracked in deprecations.toml
      - OPTION: add a deprecations.toml shim entry with a `remove_in` (e.g. 1.18.0) — release enforces its removal; one more shim to carry
      - WHY: the spec's *Contracts touched* leaves which release drops the note to the person, and this entry is a note about a retired key, not a shim

### Call 3

Command:
    cat .sdlc/work/357-setup-retired-factory-keys/build/round-2.gate.md | head -40; ls .sdlc/work/357-setup-retired-factory-keys/checks.md; git log --oneline d455872..HEAD; git status --short
Exit: 0
Output:
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
          ❯ agents: sdlc:ux

        Hosts not read for: hooks (1), skills (17)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    ls: .sdlc/work/357-setup-retired-factory-keys/checks.md: No such file or directory
    b62352df Setup proposes removing a factory key the plugin has retired
     M .sdlc/work/357-setup-retired-factory-keys/runs/land-step.md
     M .sdlc/work/357-setup-retired-factory-keys/runs/land-times.jsonl
     M .sdlc/work/357-setup-retired-factory-keys/runs/reviewer-behaviour.sessions

### Call 4

Command:
    git diff d455872fbd19952d5d4154185cee69f3b12563d1...HEAD -- scripts skills plugins docs AGENTS.md tests
Exit: 0
Output:
    +dropping (`FACTORY_KEYS`, `_factory_drift()`, its copy of `DEPRECATED_KEYS` and `key_line()`
    +pinned), and appends the hand gate's line to the factory's records ledger in the git common
     dir (`_vouch()`, its line `factory_records.py`'s copy, pinned), and writes the hand gate's ticket in
     the gate queue there while it waits (`_hand_slot()`, 309), the two files core writes for the factory
     to read, and reads the queue's tickets and the person's urgent marks, for the hand gate, `status`
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index 506e6676..736dd8c2 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -547,6 +547,7 @@ recorded hash, and sorts what it finds:
     | `differs` | no record to say who changed it (set up before the record existed) | shows both, in `report` |
     | `own`, `edited`, `host-removed` | yours: written, reworded or taken out | leaves it |
     | `current` | the same | nothing |
    +| `deprecated` | a factory key the base branch's `.sdlc/factory.toml` sets, still read until a later release | drafts removing its line, in `report` |

     Whitespace alone is never drift. `breaking` is kept apart from all of that: what the plugin would
     now misread. That is a config key a release retired (`RETIRED_KEYS` in `sdlc.py` names its
    @@ -559,6 +560,20 @@ with. `report` also lists config
    ...
    </persisted-output>

### Call 5

Command:
    git diff d455872fbd19952d5d4154185cee69f3b12563d1...HEAD -- scripts skills plugins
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

### Call 6

Command:
    git diff d455872fbd19952d5d4154185cee69f3b12563d1...HEAD -- docs tests
Exit: 0
Output:
     # ── R8: reset ───────────────────────────────────────────────────────────────────────────────


    diff --git a/tests/test_skills.py b/tests/test_skills.py
    index b8ed0941..def680d0 100644
    --- a/tests/test_skills.py
    +++ b/tests/test_skills.py
    @@ -2796,3 +2796,12 @@ def test_intent_skill_writes_proposed() -> None:
         )
         assert "`proposed: [I<n>]`" in steps["3"]
         assert "`proposed: [I<n>]`" in steps["5"]
    +
    +
    +def test_setup_drafts_a_factory_key_removal() -> None:
    +    """357 R8: drift's `factory` entry is drafted as its `proposed` edit to `factory.toml`, the one
    +    `deprecated` report class drafted unasked, behind Step 4, and Step 5 writes it."""
    +    drafts = _steps("setup", "drafts.md")["3"]
    +    for said in ("`.sdlc/factory.toml`", "`deprecated`", "`proposed`", "its `fix`"):
    +        assert said in drafts, said
    +    assert "a `factory` entry's `proposed`" in _steps("setup")["5"]

### Call 7

Command:
    ROOT="$PWD"; mkdir /tmp/beh357-l1 && cd /tmp/beh357-l1 && sh "$ROOT/evals/scaffold.sh" set-up && git branch --show-current && ls -a .sdlc && git status --short
Exit: 0
Output:
    main
    .
    ..
    config.toml
    REVIEW.md
    SDLC.md
    setup.json
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys

### Call 8

Command:
    cd /tmp/beh357-l1 && printf '# the budget\ngate_jobs = 3   # two gates swapped\n\n[machine]\nslots = 8\n' > .sdlc/factory.toml && git add .sdlc/factory.toml && git commit -qm factory && git log --oneline | head -3
Exit: 0
Output:
    a3291c6 factory
    38c5000 Record the setup
    6cb9754 Set up for the plugin
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys

### Call 9

Command:
    cd /tmp/beh357-l1 && uv run --quiet --script <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/scripts/sdlc.py drift
Exit: 0
Output:
          "proposed": "# the budget\n\n[machine]\nslots = 8\n",
          "detail": "deprecated: 1.16.0 stops reading it",
          "class": "deprecated",
          "fix": "remove the line: [machine] slots replaces it"
        }
      ],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/guide/review.md"
        }
      }
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys

### Call 10

Command:
    cd /tmp/beh357-l1 && uv run --quiet --script <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/plugins/factory/scripts/factory.py config
Exit: 0
Output:
      },
      "gate_jobs": 3,
      "machine": {
        "slots": 8,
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
        "gate_jobs is deprecated (.sdlc/factory.toml on main, line 2: gate_jobs = 3   # two gates swapped): [machine] slots sets the machine's budget, and a gate's weight in it is the plugin's; gate_jobs still bounds the gates at once, until 1.
      ]
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys

### Call 11

Command:
    cat .sdlc/work/357-setup-retired-factory-keys/findings.md .sdlc/work/357-setup-retired-factory-keys/reviews/round-2/behaviour.md
Exit: 0
Output:
    The end-to-end path from the spec's Verification works in a fresh scratch host with `core.autocrlf=true` and a CRLF checkout of `factory.toml`, holding an indented `gate_jobs = 3` with a trailing comment.

    - **`drift` before the removal:** one `report` entry, `class: "deprecated"`, line 2, the line as written, `until: "1.16.0"`. `proposed` kept an uncommitted `mode = "auto"` line, the comments and `[machine]`, kept the CRLF endings, and dropp
    - **`factory.py config`:** the warning named `.sdlc/factory.toml on main`, line 2, the line, `[machine] slots` and 1.16.0.
    - **After the removal:** I made the edit with `printf`, standing in for setup's `Edit`. `drift` then had no factory entry, and `readiness`'s `uncommitted` listed `.sdlc/factory.toml`. This is the case the kept code change asked for.
    - **Kept test changes:**
      - R2 now asserts `complete` is true and then false on the `set-up` fixture.
      - R6 now puts an uncommitted line in the base checkout and asserts `proposed` keeps it.
      - The new autocrlf R7 case is there.
    - **Named tests:** the factory, `gate_jobs` and `key_line` tests passed (170).
    - **`checks.md`:** the change has none, so there is no check to assess.
    - **Suite:** `build/round-2.gate.md` is green, with `Scope: round`.
    - **Not run:** the `/sdlc:setup` dialog, which the spec leaves to the person. I also did not run the retired path (1.16.0 and later) by hand.

    ## Evidence

    $ W="$PWD"; S=$(mktemp -d) && cd "$S" && git init -q -b main host && cd host && git config user.email t@example.com && git config user.name t && git config core.autocrlf true && mkdir .sdlc && printf '# factory\n  gate_jobs = 3  # most gate

    $ uv run --group dev pytest -q -n 4 tests/test_setup_lifecycle.py tests/test_machine.py tests/test_skills.py -k "factory or gate_jobs or key_line"

### Call 12

Command:
    printf '# the budget\n\n[machine]\nslots = 8\n' > /tmp/beh357-l1/.sdlc/factory.toml && cd /tmp/beh357-l1 && git diff --stat && uv run --quiet --script <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/scripts/sdlc.py drift
Exit: 0
Output:
        "manifest": "1.14.1",
        "plugin": "1.14.1"
      },
      "breaking": [],
      "refresh": [],
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/guide/review.md"
        }
      }
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys

### Call 13

Command:
    cd /tmp/beh357-l1 && uv run --quiet --script <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/scripts/sdlc.py readiness
Exit: 0
Output:
          "Bash(uv run --quiet --script */scripts/sdlc.py nits *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py findings *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py groups *)"
        ],
        "missing": []
      },
      "attribution": {
        "value": false,
        "merge": null
      },
      "defaults": {
        "process": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/defaults/SDLC.md",
        "review": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/defaults/REVIEW.md",
        "project": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/defaults/PROJECT.md",
        "product": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/defaults/PRODUCT.md",
        "health": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/defaults/HEALTH.md"
      },
      "issue_forms": {}
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys

### Call 14

Command:
    cd /tmp/beh357-l1 && git checkout -q .sdlc/factory.toml && git worktree add -q -b 001-x .claude/worktrees/001-x && cd .claude/worktrees/001-x && uv run --quiet --script <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/scripts/sdlc.py drift
Exit: 0
Output:
          "until": "1.16.0",
          "detail": "deprecated: 1.16.0 stops reading it",
          "class": "deprecated",
          "fix": "remove the line: [machine] slots replaces it; run /sdlc:setup from the main checkout, on main, to have it removed"
        }
      ],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys/guide/review.md"
        }
      }
    }
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys

### Call 15

Command:
    uv run --group dev pytest -q -n 1 tests/test_setup_lifecycle.py tests/test_machine.py tests/test_skills.py -k "factory or gate_jobs or key_line"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 42%]
    ........................................................................ [ 84%]
    ..........................                                               [100%]
    170 passed in 4.84s

