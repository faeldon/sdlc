# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7cbe4125-526e-488c-b73e-a777f09d61a0
Task: land-review

### Call 1

Command:
    ls .sdlc/work/262-reconsider-note-clears .sdlc/work/262-reconsider-note-clears/build; cat .sdlc/work/262-reconsider-note-clears/intent.md; cat .sdlc/work/262-reconsider-note-clears/checks.md; git diff 3a0763ad0aee0d6c3d829f59dda58a5d6dc35755...HEAD --stat
Exit: 0
Output:
     .../runs/land-times.jsonl                          |    5 +
     .../262-reconsider-note-clears/runs/land-train.md  |    4 +
     .sdlc/work/262-reconsider-note-clears/runs/mended  |    1 +
     .../runs/resolver.sessions                         |    2 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .sdlc/work/262-reconsider-note-clears/runs/step.md |    6 +
     docs/REFERENCE.md                                  |    7 +-
     plugins/factory/README.md                          |    2 +-
     plugins/factory/agents/approver.md                 |    3 +-
     plugins/factory/scripts/factory.py                 |   24 +-
     plugins/factory/skills/decide/SKILL.md             |    4 +-
     scripts/factory_records.py                         |   37 +-
     scripts/sdlc.py                                    |   15 +-
     tests/test_board.py                                |   15 +-
     tests/test_factory_decisions.py                    |   64 +
     tests/test_metrics.py                              |    4 +-
     tests/test_modules.py                              |    3 +
     43 files changed, 2384 insertions(+), 22 deletions(-)

### Call 2

Command:
    cat .sdlc/work/262-reconsider-note-clears/build/land-2.md; ls .sdlc/work/262-reconsider-note-clears/build/*gate*; git diff 3a0763ad0aee0d6c3d829f59dda58a5d6dc35755...HEAD -- scripts plugins/factory/scripts
Exit: 0
Output:
         unshipped = {**rec, "shipping": None}
         return (
    @@ -11972,6 +11979,8 @@ def cli_status(root: Path, home: Path, args) -> int:
         for rec in a["open"] + a["ready"]:
             rec["behind"] = behind_trunk(home, f"{rec['id']}-{rec['slug']}", a["trunk"])
         now = datetime.now(UTC).timestamp()
    +    # Read once, not per change: each read is a `git show` of the base branch.
    +    deadline = _park_deadline_at(home, a["trunk"])
         for rec in a["open"]:
             touched = last_touched(root, rec, a["trunk"])
             rec["touched_ago"] = None if touched is None else now - touched
    @@ -11985,7 +11994,7 @@ def cli_status(root: Path, home: Path, args) -> int:
             # A park the run left at `build` (222 R16), shown under its line and, past its deadline,
             # a need.
             rec["parked"] = (
    -            factory_records.park(Path(root, rec["dir"]), _park_deadline_at(home, a["trunk"]))
    +            factory_records.park(Path(root, rec["dir"]), deadline)
                 if rec["stage"] == "build"
                 else None
             )

### Call 3

Command:
    head -20 .sdlc/work/262-reconsider-note-clears/build/round-1.gate.md; uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_modules.py tests/test_board.py -k "reconsider or pinned or copies or modules" 2>&1 | tail -5
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh
    Build: 7fc357c924fabbaa
    Exit: 0
    Seconds: 363.8
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 94%]
    ....                                                                     [100%]
    76 passed, 500 deselected in 30.89s

## Run 2

Session: 02b4ec66-9687-4bf7-8e66-c64120f4700e
Task: land-mend

### Call 1

Command:
    cat .sdlc/work/262-reconsider-note-clears/build/land-2.md
Exit: 0
Output:
    **`scripts/factory_records.py`**
    - From 274 (the earlier change in the train), the `OPTION_RE` and `WHY_RE` copies and their comment.
    - From 262 (this change), `RECONSIDER_LOOK = "reconsider the approach"`, placed right after `RECONSIDER`.
    - The two sets of additions don't overlap. The rest of 262's functions, `reconsider_look()` and its uses, are in the file.

    **`tests/test_modules.py`**
    - In `RECORD_NAMES`, 274's names (`OPTION_RE`, `WHY_RE`, `sub_lines`, `open_ledger`, `confirmed_defaults`) sit alongside 262's (`RECONSIDER_LOOK`, `reconsider_look`).
    - Nothing was dropped from either side.

    I couldn't keep nothing; every intent holds as built.

    ## Noticed and left alone
    Nothing.

    ## Evidence

    $ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' scripts/factory_records.py tests/test_modules.py
    $ uv run --group dev pytest -q tests/test_modules.py
    $ uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_board.py

### Call 2

Command:
    ls .sdlc/work/262-reconsider-note-clears/build/*gate*
Exit: 0
Output:
    .sdlc/work/262-reconsider-note-clears/build/round-1.gate.md

### Call 3

Command:
    cat .sdlc/work/262-reconsider-note-clears/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/262-reconsider-note-clears/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 4

Command:
    git diff 3a0763ad0aee0d6c3d829f59dda58a5d6dc35755...HEAD -- scripts plugins/factory/scripts
Exit: 0
Output:
         unshipped = {**rec, "shipping": None}
         return (
    @@ -11972,6 +11979,8 @@ def cli_status(root: Path, home: Path, args) -> int:
         for rec in a["open"] + a["ready"]:
             rec["behind"] = behind_trunk(home, f"{rec['id']}-{rec['slug']}", a["trunk"])
         now = datetime.now(UTC).timestamp()
    +    # Read once, not per change: each read is a `git show` of the base branch.
    +    deadline = _park_deadline_at(home, a["trunk"])
         for rec in a["open"]:
             touched = last_touched(root, rec, a["trunk"])
             rec["touched_ago"] = None if touched is None else now - touched
    @@ -11985,7 +11994,7 @@ def cli_status(root: Path, home: Path, args) -> int:
             # A park the run left at `build` (222 R16), shown under its line and, past its deadline,
             # a need.
             rec["parked"] = (
    -            factory_records.park(Path(root, rec["dir"]), _park_deadline_at(home, a["trunk"]))
    +            factory_records.park(Path(root, rec["dir"]), deadline)
                 if rec["stage"] == "build"
                 else None
             )

### Call 5

Command:
    sed -n 470,535p scripts/factory_records.py
Exit: 0
Output:
                item = {"id": m.group(2), "by": m.group(3), "text": m.group(5)}
                found["pending" if m.group(4) == "blocking" else "assumed"].append(item)
        found["reasons"] = [
            r | {"filed": r["kind"] == "gate" or r["text"] in filed,
                 "cleared": r["kind"] == "look" and r["text"] in seen}
            for r in given
        ]  # fmt: skip
        # The approver's Reconsider section is one more look (262): it asks for the approach to be
        # reconsidered only until the person acknowledges that look.
        note = reconsider_look("\n".join(lines))
        found["reconsider"] = note is not None and note not in seen
        if garbled:
            found["problems"].append(GARBLED_LEDGER)
        found["specifying"] = specifying(folder)
        return found


    def sub_lines(lines: list[str]) -> tuple[list[dict], str | None]:
        """The run of `OPTION_RE` and `WHY_RE` lines `lines` starts with, as options in their order
        and the first why; the first line that is neither ends it. A copy of `factory.py`'s."""

### Call 6

Command:
    uv run --group dev pytest -q tests/test_modules.py tests/test_factory_decisions.py tests/test_board.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 37%]
    ...................................ss................................... [ 50%]
    s.sssssss...................s............................s.............. [ 62%]
    ...........sssssss.............sssss........s......s.....s....s...s..... [ 75%]
    ........................................................................ [ 87%]
    ........................................................................ [100%]
    547 passed, 29 skipped in 317.86s (0:05:17)

