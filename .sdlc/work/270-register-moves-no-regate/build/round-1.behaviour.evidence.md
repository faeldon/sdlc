# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 08872ae4-0390-48cf-9583-379d656f7c26
Task: review

### Call 1

Command:
    cd .sdlc/work/270-register-moves-no-regate && ls; cat intent.md; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30; git log --oneline -3; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1)
Exit: 0
Output:
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
    dca251e Close 276-stop-on-agent-ledger-edit
    78227d5 A factory run stops when an agent edits decisions.md or spec.md
    191b1c4 Close 274-decision-records-version
     AGENTS.md                            |   5 +-
     docs/REFERENCE.md                    |   3 +-
     plugins/factory/README.md            |   4 +-
     plugins/factory/scripts/landing.py   |  73 ++++++++++++++++----
     plugins/factory/skills/land/SKILL.md |   5 +-
     tests/test_land.py                   |  92 ++++++++++++++++++++++++-
     tests/test_train.py                  | 127 +++++++++++++++++++++++++++++++++--
     7 files changed, 281 insertions(+), 28 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/270-register-moves-no-regate && rg -n -F "up to <moves> times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order" plugins/factory/skills/land/SKILL.md; grep -n "^## \|^- R" .sdlc/work/270-register-moves-no-regate/spec.md | head -40; uv run --group dev pytest tests/test_train.py tests/test_land.py -q -k "register" 2>&1 | tail -8
Exit: 0
Output:
    137:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as shown, its skills' cases run as sh
    16:## Requirements
    46:## Design
    71:- REFERENCE.md line 810 lists how often the base moved out of `[land] moves`; it gets "register-only moves aside".
    78:## Contracts touched
    92:## Alternatives rejected
    101:## Verification
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........                                                                 [100%]
    8 passed, 301 deselected in 81.49s (0:01:21)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/270-register-moves-no-regate && git diff main -- plugins/factory/scripts/landing.py | head -200
Exit: 0
Output:
         `ungated`, `ejected` with each one's `reason` and `cause`), the undo of each ejection it
         made, and `done` or `stopped`. A stop that names a change is recorded in its
         `runs/land-step.md` (R2), with its reason and the way on, unless the command that failed
    @@ -2974,13 +3018,14 @@ def _run_end(main: Path, reading: dict, undos: list[dict], stopped: dict | None
         if state is not None:
             summary = {
                 "landed": [n for n in state["order"] if state["changes"][n].get("landed")],
    -            "live": train_live(state), "moves": state["moves"], "gates": len(state["gates"]),
    +            "live": train_live(state), "moves": state["moves"],
    +            "register_moves": state.get("register_moves", 0), "gates": len(state["gates"]),
                 "ungated": _ungated(main, state["base"]),
                 "ejected": [{"change": e["change"], "reason": e["reason"],
                              "cause": e.get("cause") or "refusal"} for e in state["ejections"]],
             }  # fmt: skip
         else:
    -        keys = ("landed", "live", "moves", "gates", "ungated", "ejected")
    +        keys = ("landed", "live", "moves", "register_moves", "gates", "ungated", "ejected")
             summary = {k: reading.get(k) for k in keys}
         out = {**summary, "undos": undos}
         if stopped is None:

### Call 4

Command:
    git diff $(git merge-base HEAD main) -- plugins/factory/scripts/landing.py | grep -c "_commit_failed"; git log --oneline -3 main | cat; git status --short | head
Exit: 0
Output:
    0
    71fc8c2 Close 277-landing-rerun-keeps-changed-since
    ab865e7 A landing rerun after a failed commit keeps "Changed since its last review"
    98a9a27 Close 272-handback-step-verdicts-names
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/270-register-moves-no-regate/

## Run 2

Session: f748b8d0-222b-4397-b82b-51aba5e9e00c
Task: mend

### Call 1

Command:
    cat .sdlc/work/270-register-moves-no-regate/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/270-register-moves-no-regate/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    git diff $(git merge-base HEAD main) -- plugins/factory/scripts/landing.py
Exit: 0
Output:
         `ungated`, `ejected` with each one's `reason` and `cause`), the undo of each ejection it
         made, and `done` or `stopped`. A stop that names a change is recorded in its
         `runs/land-step.md` (R2), with its reason and the way on, unless the command that failed
    @@ -2970,13 +3018,14 @@ def _run_end(main: Path, reading: dict, undos: list[dict], stopped: dict | None
         if state is not None:
             summary = {
                 "landed": [n for n in state["order"] if state["changes"][n].get("landed")],
    -            "live": train_live(state), "moves": state["moves"], "gates": len(state["gates"]),
    +            "live": train_live(state), "moves": state["moves"],
    +            "register_moves": state.get("register_moves", 0), "gates": len(state["gates"]),
                 "ungated": _ungated(main, state["base"]),
                 "ejected": [{"change": e["change"], "reason": e["reason"],
                              "cause": e.get("cause") or "refusal"} for e in state["ejections"]],
             }  # fmt: skip
         else:
    -        keys = ("landed", "live", "moves", "gates", "ungated", "ejected")
    +        keys = ("landed", "live", "moves", "register_moves", "gates", "ungated", "ejected")
             summary = {k: reading.get(k) for k in keys}
         out = {**summary, "undos": undos}
         if stopped is None:

### Call 3

Command:
    git status --short
Exit: 0
Output:
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/land/SKILL.md
     M tests/test_land.py
     M tests/test_train.py
    ?? .sdlc/work/270-register-moves-no-regate/

### Call 4

Command:
    grep -n "register" tests/test_train.py | head -30
Exit: 0
Output:
    423:        "landing, up to 4 times (a move that touches only the register rebased as each "
    1374:    closes, stops the train, C back at its pre-train commit. The register beside a code path is
    1375:    never a register-only move."""
    1424:# ------------------------------------------------- a move of the register alone (270)
    1436:def test_a_register_only_move_is_told_from_any_other(tmp_path, monkeypatch) -> None:
    1437:    """270 R1: a move is the register's alone when the base's new tip descends from the tip the
    1438:    train expected, their trees differ in the register or nowhere, and no live change's own
    1439:    commits touch the register; anything else, git failing included, is not."""
    1441:    only = factory.landing.register_only
    1453:    carrying = _commit(root, {INBOX: filed + "z\n"}, "a change's own register edit")
    1456:    assert only(root, old, new, live) is False, "a live change carries the register"
    1463:def test_a_register_only_move_lands_with_no_new_gate(tmp_path, capsys) -> None:
    1481:    assert (last["moves"], last["register_moves"]) == (0, 2), last
    1483:    assert (ended["moves"], ended["register_moves"]) == (0, 2), ended
    1499:    register = (root / INBOX).read_text(encoding="utf-8")
    1500:    assert "Late 1" in register and "Late 2" in register
    1504:def test_a_change_carrying_the_register_re_stacks_on_a_register_move(tmp_path, capsys) -> None:
    1505:    """270 R6: B's own commit edits the register, so even a `File` commit alone, before B's close,
    1506:    is followed as any move: B re-stacks, where only `resolve --onto` handles the register."""
    1523:    assert more[-1].get("register_moves") == 0, more[-1]

### Call 5

Command:
    ls .sdlc/work/270-register-moves-no-regate; sed -n 1,60p .sdlc/work/270-register-moves-no-regate/checks.md
Exit: 0
Output:
    intent.md
    plan.md
    reviews
    runs
    spec.md
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    > found it. `sdlc.py` reads each section's name and that block, nothing else.

    ## The land skill quotes the register-move clause in its question

    The skill's Step 2 quotes the script's question as text no test reads, so only an edit taking the
    clause out could fail this (R7).

    ```sh
    rg -q -F "up to <moves> times (a move that touches only the register rebased as each change closes, never gated or reviewed again), and closed in order" plugins/factory/skills/land/SKILL.md
    ```

### Call 6

Command:
    uv run --group dev pytest tests/test_train.py -q -k "register_only or register_move or carrying_the_register"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 187 deselected in 44.66s

### Call 7

Command:
    grep -n -F "a move that touches only the register" plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    137:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as shown, its skills' cases run as sh

