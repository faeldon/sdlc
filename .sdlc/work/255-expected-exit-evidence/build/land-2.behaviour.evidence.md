# Evidence: reviews/land-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d49c478c-b859-48f2-8c33-d316071151ab
Task: land-review

### Call 1

Command:
    cat .sdlc/work/255-expected-exit-evidence/intent.md; ls .sdlc/work/255-expected-exit-evidence .sdlc/work/255-expected-exit-evidence/build; git diff e56491c5841b6575d804c16353852afa5863d992...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/code.md                        |   14 +
     .../reviews/round-1/docs.md                        |    8 +
     .../runs/approver.sessions                         |    1 +
     .../runs/builder.sessions                          |    1 +
     .../255-expected-exit-evidence/runs/costs.jsonl    |    7 +
     .../255-expected-exit-evidence/runs/land-step.md   |    6 +
     .../runs/land-times.jsonl                          |    5 +
     .../255-expected-exit-evidence/runs/land-train.md  |    6 +
     .sdlc/work/255-expected-exit-evidence/runs/mended  |    1 +
     .../runs/reviewer-behaviour.sessions               |    3 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .sdlc/work/255-expected-exit-evidence/runs/step.md |    6 +
     plugins/factory/README.md                          |    3 +
     plugins/factory/agents/builder.md                  |    8 +-
     plugins/factory/agents/resolver.md                 |    5 +-
     plugins/factory/scripts/factory.py                 |   96 +-
     tests/test_evidence_record.py                      |   58 +
     tests/test_factory_loop.py                         |   16 +
     34 files changed, 2216 insertions(+), 31 deletions(-)

### Call 2

Command:
    cat .sdlc/work/255-expected-exit-evidence/checks.md; cat .sdlc/work/255-expected-exit-evidence/build/round-*.gate.md | tail -20
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 3

Command:
    git diff e56491c5841b6575d804c16353852afa5863d992...HEAD -- plugins tests | head -400; head -15 .sdlc/work/255-expected-exit-evidence/build/land-2.gate.md
Exit: 0
Output:
    +
    +
     def _move_run(tmp_path: Path, ledger: str | None = MOVE_LINE, spec: str = MOVE_SPEC) -> Path:
         """A Tier 2 run whose builder raised a move in round 1, with the person's answer: its folder."""
         root = _change(tmp_path, 2, "build")
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 2d78dc49dad3a44a
    Exit: 0
    Seconds: 267.8
    Waited: 641.8
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop

### Call 4

Command:
    uv run --group dev pytest -q tests/test_evidence_record.py -k "negated or evidence_prompts" tests/test_factory_loop.py::test_a_requirement_ends_at_a_heading
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed, 25 deselected in 34.40s

## Run 2

Session: ead90b5b-3cb2-48c1-bbf6-a0380b6a155e
Task: land-mend

### Call 1

Command:
    cat .sdlc/work/255-expected-exit-evidence/build/land-2.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/255-expected-exit-evidence/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cat .sdlc/work/255-expected-exit-evidence/checks.md
Exit: 1
Output:
    [31m[bat error][0m: '.sdlc/work/255-expected-exit-evidence/checks.md': No such file or directory (os error 2)

### Call 3

Command:
    cat .sdlc/work/255-expected-exit-evidence/intent.md
Exit: 0
Output:
      stand).
    - Add a sentence to each of the two briefs' `## Evidence` instructions, with the `! git grep …`
      example.
    - Nits taken in: 2026-11-22-12, 2026-11-22-29, 2026-12-04-6

    ## Constraints

    - Evidence is judged only against the session's own record (`session_calls()`, 244), never the
      reply's own `exit:` lines or copied output.
    - A cited command the record never ran still fails, `!` or not. An expected-exit form must never
      let an unrun command pass.
    - `factory_records.py`'s copies stay pinned to `factory.py`'s, if this touches any parsing
      they copy.

    ## Open questions

    - Should an `expect: <n>` note on the evidence line be accepted too, for a check whose success is
      a specific exit other than 1, or is `!` enough?
    - Should a stop that a mend can't fix (`rerun` reading the same report) say so and stop asking
      for reruns? That's a separate seed, if anyone wants it.

### Call 4

Command:
    git diff e56491c5841b6575d804c16353852afa5863d992...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/code.md                        |   14 +
     .../reviews/round-1/docs.md                        |    8 +
     .../runs/approver.sessions                         |    1 +
     .../runs/builder.sessions                          |    1 +
     .../255-expected-exit-evidence/runs/costs.jsonl    |    7 +
     .../255-expected-exit-evidence/runs/land-step.md   |    6 +
     .../runs/land-times.jsonl                          |    5 +
     .../255-expected-exit-evidence/runs/land-train.md  |    6 +
     .sdlc/work/255-expected-exit-evidence/runs/mended  |    1 +
     .../runs/reviewer-behaviour.sessions               |    3 +
     .../runs/reviewer-code.sessions                    |    1 +
     .../runs/reviewer-docs.sessions                    |    1 +
     .sdlc/work/255-expected-exit-evidence/runs/step.md |    6 +
     plugins/factory/README.md                          |    3 +
     plugins/factory/agents/builder.md                  |    8 +-
     plugins/factory/agents/resolver.md                 |    5 +-
     plugins/factory/scripts/factory.py                 |   96 +-
     tests/test_evidence_record.py                      |   58 +
     tests/test_factory_loop.py                         |   16 +
     34 files changed, 2216 insertions(+), 31 deletions(-)

### Call 5

Command:
    uv run --group dev pytest tests/test_evidence_record.py -q
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........................                                              [100%]
    27 passed in 8.56s

### Call 6

Command:
    git diff e56491c5841b6575d804c16353852afa5863d992...HEAD -- plugins/factory/scripts/factory.py
Exit: 0
Output:
    +    nit_paths: dict[str, list[tuple[int, str | None]]] = {}  # each role's nits' paths, by round
         filed = 0
         for (role, text), item in found.items():
             if item["rank"] != "nit":
    @@ -3623,10 +3663,12 @@ def agent_findings(rounds: list[dict]) -> list[dict]:
             elif nit["cost"] == "L":
                 item.update(disposition="recorded", reason=IDEA_REASON, note=True)
             elif later:
    +            if role not in nit_paths:
    +                nit_paths[role] = [(r["round"], _nit_path(role, n["text"])) for r in built
    +                                   if r["complete"] and role in r["reviews"]
    +                                   for n in r["reviews"][role].get("nits") or []]  # fmt: skip
                 path = _nit_path(role, text)
    -            again = [r["round"] for r in later
    -                     for n in r["reviews"][role].get("nits") or []
    -                     if path and _nit_path(role, n["text"]) == path]  # fmt: skip
    +            again = [rnd for rnd, at in nit_paths[role] if rnd > last and path and at == path]
                 if again:
                     item.update(disposition="minor", reason=REPEAT_REASON.format(round=again[-1]))
                 else:

