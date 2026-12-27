# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4f2ea11d-2c89-44b2-bd14-5a0663140bc3
Task: land-review

### Call 1

Command:
    ls .sdlc/work/631-tunes-point-to-each-other .sdlc/work/631-tunes-point-to-each-other/build; cat .sdlc/work/631-tunes-point-to-each-other/intent.md; git diff db310cc5782a8bbd10bb6b80d7329ea200d50f2e...HEAD --stat
Exit: 0
Output:
     .../runs/marshal-1.checked.md                      |    5 +
     .../runs/marshal-1.md                              |    9 +
     .../runs/marshal.sessions                          |    1 +
     .../631-tunes-point-to-each-other/runs/owed.md     |    5 +
     .../runs/ready-waits.jsonl                         |    1 +
     .../runs/reviewer-behaviour.sessions               |    2 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/session-start.jsonl                       |   10 +
     .../631-tunes-point-to-each-other/runs/step.md     |    6 +
     docs/FEATURES.md                                   |    2 +-
     docs/REFERENCE.md                                  |    4 +-
     plugins/factory/README.md                          |    5 +
     plugins/factory/scripts/factory.py                 |   12 +-
     plugins/factory/scripts/tuning.py                  |   47 +-
     plugins/factory/skills/tune/SKILL.md               |   12 +-
     skills/retro/SKILL.md                              |   17 +-
     tests/test_factory_tune.py                         |  135 ++-
     tests/test_skills.py                               |   24 +-
     48 files changed, 2438 insertions(+), 25 deletions(-)

### Call 2

Command:
    cat .sdlc/work/631-tunes-point-to-each-other/build/land-1.gate.md; ls .sdlc/work/631-tunes-point-to-each-other/checks.md 2>&1; git diff db310cc...HEAD -- plugins/factory/scripts skills plugins/factory/skills; uv run --script plugins/factory/scripts/factory.py tune 2>&1 | head -60
Exit: 0
Stages: 120 0
Output:
          ❯ agents: sdlc:insight
          ❯ agents: sdlc:reviewer
          ❯ agents: sdlc:security
          ❯ agents: sdlc:ui
          ❯ agents: sdlc:ux

        Hosts not read for: hooks (1), skills (18)
        Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

        Plugin directory checks for <path-to-clone>/.claude/worktrees/631-tunes-point-to-each-other. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That fi

        About these checks:

    ...
    </persisted-output>

### Call 3

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py tune 2>&1 | head -c 3500; echo; git diff db310cc...HEAD -- plugins/factory/scripts/tuning.py plugins/factory/scripts/factory.py | head -150
Exit: 0
Stages: 0 0
Output:
    +    if not isinstance(rows, list):
    +        return None, "sdlc.py tune's output has no keys"
    +    by = {r.get("key"): r for r in rows if isinstance(r, dict)}
    +    core = []
    +    for key in CORE_TUNE_KEYS:
    +        figures = by.get(key, {}).get("figures")
    +        if not isinstance(figures, list):
    +            return None, f"sdlc.py tune names no {key} with its figures"
    +        measured = any(
    +            isinstance(f, dict) and f.get("value") is not None and not f.get("few")
    +            and "unmeasured" not in f and isinstance(f.get("n"), int) and f["n"] >= TUNE_FEW
    +            for f in figures
    +        )  # fmt: skip
    +        core.append({"key": key, "figures": figures, "measured": measured})
    +    return core, None
    +
    +
     def _settings(cfg: dict, auto: dict) -> list[tuple[str, object, object]]:
         """Every key `factory.toml` takes, in order, with its value now and its default."""
         ap = factory.autopilot

### Call 4

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py tune 2>&1 | python3 -c "
    import sys,json
    d=json.load(sys.stdin)
    print([ (c['key'],c['measured'],len(c['figures'])) for c in d['core']], d['core_why'])"; git diff db310cc...HEAD -- plugins/factory/skills skills | head -120; ls .sdlc/work/631-tunes-point-to-each-other/checks.md; cat .sdlc/work/631-tunes-point-to-each-other/reviews/round-1/behaviour.md | head -30
Exit: 0
Stages: 0 0
Output:
    ## Evidence
    - **Live run.** I ran `factory.py tune` in the worktree. The output has a new `core` array beside `keys`, and `core_why` is null.
      - `core` has exactly four entries: `commands.check`, `commands.round_check`, `commands.land_rest` and `review.sensitive`.
      - Each entry carries `figures` copied from `sdlc.py tune` and a `measured` flag. All four are true on this repo, because they have real medians. For example, the round gate takes a median of 480.8 seconds over 14 attempts.
      - The factory's own `keys`, `overall` and `warnings` print as before.
    - **Code.** In `tuning.py`, `_core()` calls `factory._sdlc(["tune"], main, pinned=True)` once. It returns `None` plus a `why` when the run isn't JSON, exits non-zero, or lacks `keys` or a key's figures. It never imports `sdlc.py` and never
      - `measured` means at least one figure has a non-null value, isn't `few`, and has no `unmeasured` marker.
      - I did not run the failure paths. The 7 passing `-k core` tests in `tests/test_factory_tune.py` cover them.
    - **Factory tune skill.**
      - Step 0 documents `core`.
      - The no-edit stop in Step 1 now includes Step 4's core line.
      - Step 4 ends with `<keys> have figures in sdlc.py tune: run /sdlc:setup tune…`, naming only `measured` keys, and omits it when none are measured or `core` is null.
      - The skill still calls only `factory.py`.
    - **Retro skill.**
      - Step 2's tune bullet gains the factory keys, tied to the counts it already holds (slot waits, base moves, ejections, share at full depth).
      - It applies only where `prose.factory_skills` is present, with disposition `/sdlc-factory:tune`, and says to run neither tune.
      - Step 3's Tune disposition names whichever tune owns the key.
      - Step 7's end line names `/sdlc:setup tune`, `/sdlc-factory:tune` or both, and is left out when there are no findings.
      - The retro reads no tune output.
    - **Files touched.** `tuning.py`, `factory.py`, both skills, `tests/test_factory_tune.py`, `tests/test_skills.py` and the factory README. `docs/FEATURES.md` and `docs/REFERENCE.md` also changed. All match the Affected list except those two

### Call 5

Command:
    uv run --group dev pytest tests/test_factory_tune.py -q -k core -n 1 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    .......                                                                  [100%]
    7 passed in 3.81s

