# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f9d446c0-b8c5-495d-ad8c-c9bf6da21353
Task: review

### Call 1

Command:
    ls .sdlc/work/640-stop-names-its-own-way-on .sdlc/work/640-stop-names-its-own-way-on/build; sed -n 350,375p plugins/factory/README.md; cat .sdlc/work/640-stop-names-its-own-way-on/checks.md
Exit: 1
Output:
      never clear until a done patch round names them (an `unbuilt` signal). The same holds
      for an answer the build doesn't follow, a fix an earlier landing carried
      (`runs/land-fix-carried`), a running patch round, whose signal says to wait for it, and one that
      stopped. A train that ejects or stops a
      change puts it back at its commit as it was before the train, its landing records back in its
      folder and the code of each round the train patched carried onto it (where a round's code
      won't apply, `--eject` refuses and `--stop` says so, the branch left where it was, and each
      names the `git -C <worktree> reset --keep <sha>` that puts it back by hand; `--eject`'s then
      names `--eject` again). A running or stopped
      round's edits, and anything else uncommitted outside the change's folder, come back uncommitted
      on that commit, never committed, their tree named in the train's state before the branch moves
      and in the output's `edits`; where they won't apply there, nothing moves, and the refusal names
      each path for you to change or discard before running `--eject` again, or, after `--stop`, to
      set aside or discard before that same reset by hand. A done patch round on it is
      amended into that commit (`Patched (patch-<k>): …`) when
      the next train names `commit` for it, before the train records its pre-train commit, so a later
      put-back keeps it. A train state written before this held a fix the landing no longer makes:
      its reading stops, naming it, and `train --stop` carries it for a patch round. A
      landing command's refusal (a stray file, a refused commit) stops the train at that change; a
    [31m[bat error][0m: '.sdlc/work/640-stop-names-its-own-way-on/checks.md': No such file or directory (os error 2)

### Call 2

Command:
    grep -n "_left_way_on\|_rounds_way_on\|reset --keep" plugins/factory/scripts/train.py | head -40
Exit: 0
Stages: 0 0
Output:
    26:to its pre-train commit by `git reset --keep`, its landing records amended into its commit first
    418:    it, 422), `git reset --keep`, its records from the
    475:            why = f"git reset --keep {back[:12]} refused: {done.stderr.strip()[-300:]}"
    477:        undo = f"git reset --keep {kept}"
    487:            why = f"{why}: git reset --keep {kept[:12]} restores it"
    531:    index and the worktree, so `reset --keep` and a done round's `apply --index` find them clean
    714:                        + _rounds_way_on(caller, tree, num, back, head))  # fmt: skip
    721:                        + _left_way_on(caller, tree, num, back))  # fmt: skip
    725:def _left_way_on(caller: str, tree: Path, num: str, back: str) -> str:
    731:                f"git -C {tree} reset --keep {back[:12]}")  # fmt: skip
    735:def _rounds_way_on(caller: str, tree: Path, num: str, back: str, head: str) -> str:
    740:               f"with git -C {tree} reset --keep {back[:12]}, carrying what you keep of them "
    1030:            "from": head, "undo": f"git -C {tree} reset --keep {head}", "state": None,

### Call 3

Command:
    sed -n 695,760p plugins/factory/scripts/train.py; git diff HEAD --stat | tail -5; git status --short | head; tail -15 .sdlc/work/640-stop-names-its-own-way-on/build/round-2.gate.md
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/train.py
     M plugins/factory/skills/land/resume.md
     M tests/test_train.py
    ?? .sdlc/work/640-stop-names-its-own-way-on/
        Hosts not read for: hooks (1), skills (9)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/640-stop-names-its-own-way-on/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 4

Command:
    git diff HEAD -- plugins/factory/README.md | head -40; uv run --group dev pytest tests/test_train.py -q -n 2 -k "way_on or eject or stop or apply or left" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    -  folder and the code of each round the train patched carried onto it (where that won't apply,
    -  `--eject` refuses and `--stop` says so, the branch left where it was). A running or stopped
    +  folder and the code of each round the train patched carried onto it (where a round's code
    +  won't apply, `--eject` refuses and `--stop` says so, the branch left where it was, and each
    +  names the `git -C <worktree> reset --keep <sha>` that puts it back by hand; `--eject`'s then
    +  names `--eject` again). A running or stopped
       round's edits, and anything else uncommitted outside the change's folder, come back uncommitted
       on that commit, never committed, their tree named in the train's state before the branch moves
       and in the output's `edits`; where they won't apply there, nothing moves, and the refusal names
    -  each path for you to keep or discard before running `--eject` again. A done patch round on it is
    +  each path for you to change or discard before running `--eject` again, or, after `--stop`, to
    +  set aside or discard before that same reset by hand. A done patch round on it is
       amended into that commit (`Patched (patch-<k>): …`) when
       the next train names `commit` for it, before the train records its pre-train commit, so a later
       put-back keeps it. A train state written before this held a fix the landing no longer makes:
    bringing up nodes...

    ........................................................................ [ 96%]
    ...                                                                      [100%]
    75 passed in 110.63s (0:01:50)

