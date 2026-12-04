# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 06127a09-a466-4fd6-bbe5-dbc677974cba
Task: review

### Call 1

Command:
    cd .sdlc/work/255-expected-exit-evidence && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md; cat decisions.md 2>/dev/null | head -30; cat build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: cd94093e3b80d129
    Exit: 0
    Seconds: 300.0
    Waited: 1167.1
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/255-expected-exit-evidence && git diff $(git merge-base HEAD main) --stat | tail -15; grep -n "def command_parts\|def _part_run\|def evidence_problems" plugins/factory/scripts/factory.py
Exit: 0
Output:
     plugins/factory/README.md          |  3 ++
     plugins/factory/agents/builder.md  |  8 ++--
     plugins/factory/agents/resolver.md |  5 +-
     plugins/factory/scripts/factory.py | 96 +++++++++++++++++++++++++++-----------
     tests/test_evidence_record.py      | 58 +++++++++++++++++++++++
     tests/test_factory_loop.py         | 16 +++++++
     6 files changed, 155 insertions(+), 31 deletions(-)
    2090:def command_parts(command: str) -> list[tuple[str, str]]:
    2165:def _part_run(calls: list[dict], key: str) -> tuple[dict, int | None] | None:
    2215:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:

### Call 3

Command:
    git diff $(git merge-base HEAD main) -- plugins/factory/scripts/factory.py plugins/factory/agents; git diff $(git merge-base HEAD main) -- tests | grep '^+' | head -90
Exit: 0
Output:
    +    assert _parted(tmp_path, cited, [negated]) == []
    +    assert "doesn't tell" in _parted(tmp_path, cited, [{**negated, "exit": 1}])[0]
    +    assert _parted(tmp_path, cited, [_call(ABSENT, 0)], "behaviour") == []
    +++ b/tests/test_factory_loop.py
    +@pytest.mark.portable
    +def test_a_requirement_ends_at_a_heading() -> None:
    +    """Nit 2026-12-04-6: an item ends at a heading line of any level, as `requirement_items()`
    +    says, even with no blank line before it; a `#` that opens no heading is the item's text."""
    +    spec = MOVE_SPEC.replace(
    +        "  judged by eye at 375 pixels wide.\n",
    +        "  judged by eye at 375 pixels wide, #3 of 4.\n### Later\nNot an item.\n",
    +    )
    +    items = {x["id"]: x["text"] for x in factory.requirement_items(spec)}
    +    assert items == {
    +        "R1": "Saving a draft twice keeps one draft, and `test_one_draft` fails on a second.",
    +        "R2": "The drafts list reads well on a phone, judged by eye at 375 pixels wide, #3 of 4.",
    +        "R3": "A draft older than 30 days is gone, and `test_old_drafts` fails if one stays.",
    +    }, items
    +
    +

### Call 4

Command:
    uv run --group dev pytest tests/test_evidence_record.py tests/test_factory_loop.py -q -k "expect or absence or negat or bang or evidence" 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........................                                              [100%]
    27 passed, 114 deselected in 30.27s

## Run 2

Session: 2a3c1150-95d7-47e2-b906-27213d1be0d2
Task: mend

### Call 1

Command:
    cat .sdlc/work/255-expected-exit-evidence/build/round-1.gate.md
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
    ls .sdlc/work/255-expected-exit-evidence .sdlc/work/255-expected-exit-evidence/build; git log --oneline -3; git diff --stat $(git merge-base HEAD main) HEAD
Exit: 0
Output:
    .sdlc/work/255-expected-exit-evidence:
    build
    decisions.md
    intent.md
    plan.md
    reviews
    runs

    .sdlc/work/255-expected-exit-evidence/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    ada30d5 File 2026-12-04-31
    5b06617 File 2026-12-04-29, 2026-12-04-30
    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17

### Call 3

Command:
    cat .sdlc/work/255-expected-exit-evidence/build/round-1.files; git status --short | head -20; git diff HEAD --stat
Exit: 0
Output:
    51152ea5606b77249a7d232d57ec4566b58c497b80d03ff1bff188725f2e6630  plugins/factory/README.md
    13987bd06c3a600aa78a806704168b973485ccda269a12186a3cf254838295e2  plugins/factory/agents/builder.md
    8bc36a8fce37cb1c030912ba3e69a1fc1112d8c4e9e06ca9eb0cb64b739b8f2b  plugins/factory/agents/resolver.md
    ce7c79c7798d681de0904b341111e8714916ace9f1e025678cdd41ab302ebe36  plugins/factory/scripts/factory.py
    8bbf87d4c7dcb8398858206a1f0232f441b6d4ceb0561ea08965858f89f1fc88  tests/test_evidence_record.py
    f442fd14ff7ac1c65b033a630a40806b995534c7556d0838b6f94e071fc28f53  tests/test_factory_loop.py
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/resolver.md
     M plugins/factory/scripts/factory.py
     M tests/test_evidence_record.py
     M tests/test_factory_loop.py
    ?? .sdlc/work/255-expected-exit-evidence/
     plugins/factory/README.md          |  3 ++
     plugins/factory/agents/builder.md  |  8 ++--
     plugins/factory/agents/resolver.md |  5 +-
     plugins/factory/scripts/factory.py | 96 +++++++++++++++++++++++++++-----------
     tests/test_evidence_record.py      | 58 +++++++++++++++++++++++
     tests/test_factory_loop.py         | 16 +++++++
     6 files changed, 155 insertions(+), 31 deletions(-)

### Call 4

Command:
    git diff HEAD -- plugins/factory/scripts/factory.py plugins/factory/agents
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

### Call 5

Command:
    uv run --group dev pytest tests/test_evidence_record.py -q -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...........................                                              [100%]
    27 passed in 9.70s

### Call 6

Command:
    git diff HEAD -- tests/test_factory_loop.py
Exit: 0
Output:
    +@pytest.mark.portable
    +def test_a_requirement_ends_at_a_heading() -> None:
    +    """Nit 2026-12-04-6: an item ends at a heading line of any level, as `requirement_items()`
    +    says, even with no blank line before it; a `#` that opens no heading is the item's text."""
    +    spec = MOVE_SPEC.replace(
    +        "  judged by eye at 375 pixels wide.\n",
    +        "  judged by eye at 375 pixels wide, #3 of 4.\n### Later\nNot an item.\n",
    +    )
    +    items = {x["id"]: x["text"] for x in factory.requirement_items(spec)}
    +    assert items == {
    +        "R1": "Saving a draft twice keeps one draft, and `test_one_draft` fails on a second.",
    +        "R2": "The drafts list reads well on a phone, judged by eye at 375 pixels wide, #3 of 4.",
    +        "R3": "A draft older than 30 days is gone, and `test_old_drafts` fails if one stays.",
    +    }, items
    +
    +
     def _move_run(tmp_path: Path, ledger: str | None = MOVE_LINE, spec: str = MOVE_SPEC) -> Path:
         """A Tier 2 run whose builder raised a move in round 1, with the person's answer: its folder."""
         root = _change(tmp_path, 2, "build")

### Call 7

Command:
    uv run --group dev pytest tests/test_modules.py -q -p no:cacheprovider
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ..........................................................               [100%]
    58 passed in 8.09s

