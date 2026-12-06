# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c72fea1e-7ef3-4c47-9b9c-855e35ebac55
Task: land-review

### Call 1

Command:
    git diff 581434e7c1b05e281b8d8abbbc5790d00709500e...HEAD --stat && ls .sdlc/work/284-status-recommends-build .sdlc/work/284-status-recommends-build/build
Exit: 0
Output:
     36 files changed, 2102 insertions(+), 39 deletions(-)
    .sdlc/work/284-status-recommends-build:
    build
    decision.md
    decisions.md
    entries.md
    findings.md
    intent.md
    notes.md
    plan.md
    reviews
    runs

    .sdlc/work/284-status-recommends-build/build:
    land-1.gate.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md

### Call 2

Command:
    cat .sdlc/work/284-status-recommends-build/build/round-1.gate.md | head -20; ls .sdlc/work/284-status-recommends-build/checks.md; git diff 581434e7c1b05e281b8d8abbbc5790d00709500e...HEAD -- scripts/sdlc.py
Exit: 0
Output:
    +    with the command that takes a theme's ideas as one change, `command`'s for them (284)."""
         rank = {i["id"]: n for n, i in enumerate(items) if i["id"]}
         rank_of_nits = {i["theme"]: n for n, i in enumerate(items) if i["rule"] == "nits"}
         by: dict[str, dict] = {}
    @@ -8183,13 +8221,13 @@ def _next_themes(
             rows += [{"rule": "nit", "label": f"nit {n['cost'] or '?'}", "title": n["title"],
                       "id": n["id"], "kind": "nit", "theme": name,
                       "age_days": _age_days({"created": n["raised"]}, today),
    -                  "command": f"/sdlc:intent pay down the [{n['theme']}] nits"}
    +                  "command": nits_command(n["theme"])}
                      for n in nits if (n["theme"] or None) == name]  # fmt: skip
             # A theme's ideas taken as one change: every id on one `idea:` line. Ideas with no theme
             # share nothing, so they are never offered together.
    -        ids = [r["id"] for r in rows if r["kind"] == "idea" and r["id"]]
    -        command = f"/sdlc:intent {' '.join(ids)}" if name and len(ids) > 1 else None
    -        grouped.append({"theme": t["theme"], "items": rows, "command": command})
    +        ideas = [r for r in rows if r["kind"] == "idea" and r["id"]]
    +        group = command(ideas) if name and len(ideas) > 1 else None
    +        grouped.append({"theme": t["theme"], "items": rows, "command": group})
         return themes, grouped

### Call 3

Command:
    grep -n "worktree_setup\|several\|more than one\|len(" plugins/factory/scripts/factory.py | grep -in "seed" | head -20; git diff 581434e7c1b05e281b8d8abbbc5790d00709500e...HEAD -- tests/test_factory_seed.py; cat .sdlc/work/284-status-recommends-build/reviews/round-1/behaviour.md
Exit: 0
Output:
    +
     # ---------------------------------------------------------------- R14, R16: the skill and docs


    VERDICT: PASS

    I found no failures.

    `status` run from this worktree names `/sdlc-factory:build <id>` for the ready seeds when the factory is enabled. The pinning test passed. It checks `seed_command()` against `cmd_seed()`'s refusals for a single seed, a group, a malformed `I

    ## Notes
    - This repo has no `checks.md`, so there are no acceptance checks to read.
    - The gate record `build/round-1.gate.md` is PASS with exit 0. I did not rerun the suite.
    - D1 to D3 in `decisions.md` are the builder's open defaults. They are not blocking, and I left them as they are.
    - D3 names build from any checkout, though build's seed path runs only from the main checkout. This is a judgment call, not a failure.
    - I did not run `status --json`, the theme-group row or the nits line, and I did not read the skill and docs rewording. The pinning test covers the group rows.

    ## Evidence
    $ uv run --group dev pytest -q tests/test_factory_seed.py -k status_names_build
    $ uv run --quiet --script scripts/sdlc.py status

### Call 4

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k status_names_build 2>&1 | tail -3
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 52 deselected in 2.24s

### Call 5

Command:
    uv run --quiet --script scripts/sdlc.py status --json 2>&1 | head -c 1500
Exit: 0
Output:
    {"next_up": {"items": [{"rule": "priority", "label": "priority high \u00b7 idea", "title": "Pay down the style and refactor nits", "id": "2026-11-22-51", "kind": "idea", "theme": "style", "issues": [], "age_days": 14, "command": "/sdlc-fact

