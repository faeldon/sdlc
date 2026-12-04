# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 064d165d-345f-40d6-a44d-0eab79daf6f3
Task: review

### Call 1

Command:
    cd .sdlc/work/253-autopilot-intent-lines && ls . build; cat intent.md; cat checks.md; cat build/round-1.gate.md | head -30; ls decisions.md 2>&1
Exit: 0
Output:
    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight
    decisions.md

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/253-autopilot-intent-lines && git diff $(git merge-base HEAD main) --stat; git diff $(git merge-base HEAD main) -- plugins/factory/scripts/autopilot.py plugins/factory/agents/intent-writer.md; cat .sdlc/work/253-autopilot-intent-lines/decisions.md
Exit: 0
Output:
         issues = {i.get("id"): i.get("issues", []) for i in items}
         lines = {w["seed"]: w for w in (planned.get("plan") or {}).get("wave") or []}
         for seed in planned["wave"]:
             if spent(main, state):
                 break
    -        got = open_seed(main, state, seed, opened, issues.get(seed, []), lines.get(seed))
    +        got = open_seed(main, state, seed, opened, issues.get(seed, []), lines.get(seed), direction)
             if got.get("change"):
                 opened[seed] = got["change"]
                 state["calls"].append(got["call"])
    # Decisions

    - [ ] D1 (builder round 1, default): Count a `serves:` the intent-writer chose in the retrospective's outcome scoring like any other. Going ahead with that unless told otherwise.
      - OPTION: count it — `opened_by: autopilot` already marks it as autopilot's, and no reader merges autopilot's calls with the person's; the cost is that an outcome may be credited on the writer's judgment
      - OPTION: count only a `serves:` taken from the goal — scoring rests on the person's chosen goal; needs a new marker on the intent and new retrospective code
      - WHY: the intent's constraint is already met by `opened_by: autopilot`, and this change adds no new reader
    - [ ] D2 (builder round 1, default): `status` still treats a missing `serves:` as a problem on every intent, autopilot's included. Going ahead with that unless told otherwise.
      - OPTION: keep it — autopilot's intents now always carry the line, so it only fires on a real gap
      - OPTION: flag it only at landing for autopilot's intents — fewer early alarms; a second rule for one opener
      - WHY: with this change in, the false alarm the intent describes can't happen

### Call 3

Command:
    uv run --group dev pytest tests/test_autopilot.py -q -k "intent or serves or origin or heading" -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 92 deselected in 50.63s

### Call 4

Command:
    git diff $(git merge-base HEAD main) -- scripts/sdlc.py
Exit: 0
Output:
         if getattr(args, "json", False):
             # The factory's autopilot reads its candidates here (216 R10): `next_up()`'s items, in
             # rank order, each with its `id`, `group`, `rule`, `label`, `kind` and `theme`. Read-only.
    -        # Beside them, the direction doc's open goals and milestones, a run's goal (231 R1).
    +        # Beside them, the direction doc's open goals and milestones, a run's goal (231 R1), and
    +        # the product doc's open outcome ids, null with no doc: the `serves:` an intent autopilot
    +        # opens may name (253).
             cfg = load_config(home)[0]
             found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    +        product = product_doc(home, cfg)
    +        outcomes = None if product is None else [
    +            i["id"] for i in product["items"] if i["status"] == "open"
    +        ]  # fmt: skip
             print(json.dumps({"next_up": {"items": found["items"], "warnings": found["warnings"]},
    -                          "direction": direction_open(home, cfg)}))  # fmt: skip
    +                          "direction": direction_open(home, cfg),
    +                          "outcomes": outcomes}))  # fmt: skip
             return 0
         a["ready"] = ready_to_close(root) + held_by_rebase(home)
         # Unconfigured, status shows only a count, so the intents behind it aren't read.

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py status --json | python3 -c "import json,sys; d=json.load(sys.stdin); print(d['outcomes'])"
Exit: 0
Output:
    ['O1', 'O2', 'O3', 'O4', 'O5', 'O6']

## Run 2

Session: 81dc050b-b856-4849-9284-c91bdbd61bfb
Task: mend

### Call 1

Command:
    cat .sdlc/work/253-autopilot-intent-lines/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/253-autopilot-intent-lines/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cat .sdlc/work/253-autopilot-intent-lines/intent.md; ls .sdlc/work/253-autopilot-intent-lines
Exit: 0
Output:
    - `serves:` recorded on an autopilot intent is autopilot's call, not the person's. `opened_by:
      autopilot` already marks it. The retrospective must keep reading it as autopilot's (216's rule
      that its calls are never folded into the person's).
    - `opened_intent()` keeps editing frontmatter by line, never through YAML (`id: 0NN` stays as
      written).
    - Autopilot holds this change when a run builds it, since it touches the code the run runs (248).

    ## Open questions

    - Should a writer-chosen `serves:` count in the retrospective's outcome scoring at all, or only
      a goal-derived one?
    - Should `status` treat a missing `serves:` on an autopilot intent as a problem at all, or only
      at landing?
    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs

### Call 3

Command:
    git diff $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) --stat; grep -n "def opened_intent" -A60 plugins/factory/scripts/autopilot.py | head -120
Exit: 0
Output:
    1206-    _, direction, _ = status_read(main) if planned["wave"] else ([], {}, None)
    1207-    opened, done = {s: m["change"] for s, m in state["seeds"].items() if m.get("change")}, []
    1208-    issues = {i.get("id"): i.get("issues", []) for i in items}
    1209-    lines = {w["seed"]: w for w in (planned.get("plan") or {}).get("wave") or []}
    1210-    for seed in planned["wave"]:
    1211-        if spent(main, state):
    1212-            break
    1213-        got = open_seed(main, state, seed, opened, issues.get(seed, []), lines.get(seed), direction)
    1214-        if got.get("change"):
    1215-            opened[seed] = got["change"]
    1216-            state["calls"].append(got["call"])
    1217-        done.append(got)
    1218-    return {**planned, "opened": done}
    1219-
    1220-
    1221-# ---------------------------------------------------------------- landing (R15, R21)
    1222-
    1223-
    1224-def near(mine: dict) -> bool:
    1225-    """A building change nearly ready: at `approve`, or reviewed in its last round."""

### Call 4

Command:
    uv run --group dev pytest tests/test_autopilot.py -q -k "intent or serves or origin or heading"
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ......                                                                   [100%]
    6 passed, 92 deselected in 5.42s

