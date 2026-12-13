# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3bf4bb1e-5bee-461d-b216-8ef61a97d253
Task: review

### Call 1

Command:
    cd .sdlc/work/357-setup-retired-factory-keys && ls -R . && cat intent.md spec.md decisions.md checks.md
Exit: 1
Output:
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

    - [ ] D1 (builder round 1, default): When does core drop `FACTORY_KEYS["gate_jobs"]`? Going ahead with: it stays past 1.16.0 until a later release removes it by hand, unless told otherwise.
      - OPTION: keep until a later release removes it by hand — hosts on 1.16.0+ still get a `breaking` entry; it isn't tracked in deprecations.toml
      - OPTION: add a deprecations.toml shim entry with a `remove_in` (e.g. 1.18.0) — release enforces its removal; one more shim to carry
      - WHY: the spec's *Contracts touched* leaves which release drops the note to the person, and this entry is a note about a retired key, not a shim
    cat: checks.md: No such file or directory

### Call 2

Command:
    cd .sdlc/work/357-setup-retired-factory-keys; cat build/round-2.gate.md build/round-2.md build/round-2.files reviews/round-1/behaviour.md reviews/round-1/verified.md; git -C ../../.. status --short
Exit: 0
Output:
    - KEPT: code: C1: `scripts/sdlc.py`, `_factory_removed()`: it compares the committed blob with the working file byte for byte. Under `core.autocrlf=true` (LF blob, CRLF checkout) an exact removal never matches. `drift` then has no entry, an
    - KEPT: test: C2: `tests/test_setup_lifecycle.py`, the R2 test: `complete is False` can't fail, because the `repo` fixture is incomplete without any factory key. Assert it on a set-up fixture that is complete before `gate_jobs` reaches the
    - KEPT: test: C3: `tests/test_setup_lifecycle.py`, the R6 test: no case has a working `factory.toml` that differs from the committed one when `proposed` is built, so building it from the committed text would still pass. Add an uncommitted l

    ## Notes
    - I ran no tests. All three were settled by reading the diff, `_factory_state()`, `_factory_drift()`, `_factory_removed()`, `cmd_readiness()`, `drift_pending()` and the fixtures.
    - C1: the working side is read with `read_bytes()` and the committed side with `git show`, which applies no checkout conversion, and nothing normalises either one. I did not reproduce it under `core.autocrlf=true`; the case C1 asks for woul
    - C2: the `repo` fixture's config holds only `commands.check`, so `docs.process` and `docs.review` are missing. I did not check that `evals/scaffold.sh set-up` stays complete under this test's fake `plugin` fixture. The builder should confi
    - The gate record (`build/round-1.gate.md`) is green with `Scope: round`. I did not run the gate.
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

### Call 3

Command:
    git diff $(git merge-base HEAD main) -- scripts skills plugins/factory/scripts docs AGENTS.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/357-setup-retired-factory-keys && git diff $(git merge-base HEAD main) -- scripts skills plugins/factory/scripts docs AGENTS.md plugins/factory/README.md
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

### Call 5

Command:
    W="$PWD"; S=$(mktemp -d) && cd "$S" && git init -q -b main host && cd host && git config user.email t@example.com && git config user.name t && git config core.autocrlf true && mkdir .sdlc && printf '# factory\n  gate_jobs = 3  # most gates\n\n[machine]\n# slots = 4\n' > .sdlc/factory.toml && printf '[git]\nbase = "main"\n' > .sdlc/config.toml && git add -A && git commit -qm init && rm .sdlc/factory.toml && git checkout -q .sdlc/factory.toml && od -c .sdlc/factory.toml | head -3 && printf 'mode = "auto"\r\n' > extra && cat extra .sdlc/factory.toml > f && cp f .sdlc/factory.toml && rm f extra && echo DRIFT-BEFORE && uv run --quiet --script "$W"/scripts/sdlc.py drift && uv run --quiet --script "$W"/plugins/factory/scripts/factory.py config && git checkout -q .sdlc/factory.toml && printf '# factory\r\n\r\n[machine]\r\n# slots = 4\r\n' > .sdlc/factory.toml && echo DRIFT-AFTER && uv run --quiet --script "$W"/scripts/sdlc.py drift && uv run --quiet --script "$W"/scripts/sdlc.py readiness
Exit: 0
Output:
          "Bash(uv run --quiet --script */scripts/sdlc.py preflight *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py nits *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py findings *)",
          "Bash(uv run --quiet --script */scripts/sdlc.py groups *)"
        ]
      },
      "attribution": {
        "value": null,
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

### Call 6

Command:
    uv run --group dev pytest -q -n 4 tests/test_setup_lifecycle.py tests/test_machine.py tests/test_skills.py -k "factory or gate_jobs or key_line"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 42%]
    ........................................................................ [ 84%]
    ..........................                                               [100%]
    170 passed in 38.17s

### Call 7

Command:
    git diff tests/test_setup_lifecycle.py; ls .sdlc/work/357-setup-retired-factory-keys/
Exit: 0
Output:
    +    (repo / FACTORY).unlink()
    +    _git(repo, "checkout", "--", FACTORY)
    +    assert b"\r\n" in (repo / FACTORY).read_bytes(), "the checkout is CRLF"
    +    (entry,) = _factory_entries(sdlc.drift(repo))
    +    assert entry["proposed"] == "# the budget\r\n\r\n[machine]\r\nslots = 8\r\n"
    +    (repo / FACTORY).write_bytes(entry["proposed"].encode("utf-8"))
    +    assert not _factory_entries(sdlc.drift(repo))
    +    assert FACTORY in sdlc.setup_uncommitted(repo)
    +
    +
     # ── R8: reset ───────────────────────────────────────────────────────────────────────────────


    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs
    spec.md

### Call 8

Command:
    git status --short
Exit: 0
Output:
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

