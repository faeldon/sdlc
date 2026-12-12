# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a836ff89-bbc5-4adb-aebb-4582a6271c61
Task: land-review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause; W=.sdlc/work/344-rework-spend-by-cause; ls -R $W; git status --short; git log --oneline df058679fee8645e8230d4741c25779d6571365e..HEAD; git diff --stat df058679fee8645e8230d4741c25779d6571365e...HEAD
Exit: 0
Output:
     .../runs/land-times.jsonl                          |   2 +
     .../344-rework-spend-by-cause/runs/mend-causes     |   2 +
     .sdlc/work/344-rework-spend-by-cause/runs/mended   |   2 +
     .../runs/resolver.sessions                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   3 +
     .../runs/reviewer-code.sessions                    |   2 +
     .../runs/reviewer-docs.sessions                    |   2 +
     .../runs/reviewer-test.sessions                    |   2 +
     .../344-rework-spend-by-cause/runs/spec-draft.md   | 106 +++
     .../runs/spec-questions.md                         |   9 +
     .../runs/spec-writer.sessions                      |   1 +
     .sdlc/work/344-rework-spend-by-cause/runs/step.md  |   6 +
     .sdlc/work/344-rework-spend-by-cause/spec.md       | 106 +++
     docs/REFERENCE.md                                  |  25 +-
     docs/RETRO-SCORECARD.md                            |   3 +-
     scripts/factory_records.py                         | 107 +++
     scripts/retro.py                                   |  72 +-
     tests/test_modules.py                              |   5 +-
     tests/test_retro.py                                | 366 +++++++-
     52 files changed, 3982 insertions(+), 13 deletions(-)

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause; W=.sdlc/work/344-rework-spend-by-cause; cat $W/intent.md $W/spec.md
Exit: 0
Output:
    - **The scripts run on Windows.** No new I/O: reading goes through `show`, and `fractions` is from the standard library. The new tests that need no git can be marked `portable`.

    No invariant has to change.

    ## Alternatives rejected

    - **Adding a `trigger` or `round` field to `costs.jsonl` in `factory.py`.** Every row since 174 already carries `task` and `round`, and the join to `verified.md` is exact. A new field would cover only future runs, and it would touch the fac
    - **Sharing by reviewer (each role equal, whatever its line count).** A role with one kept line would weigh the same as one with eight. Line count is the closest record of the work the builder was asked to do.
    - **A multi-cause bucket (`code+test`).** Mixed buckets multiply, each with a tiny `n`, and they can't answer which one cause sends builds back most. Shares still add up exactly.
    - **Splitting only `rework` task runs and leaving later rounds' reviews and arbitration unattributed or in their own bucket.** `ROUND_PURPOSE` puts those runs in `rework` too, so the band would leave a large share of rework without a cause.
    - **Splitting `gate-fix`, `mend` and `rerun` the same way.** Each one's part already names its cause. `gate-fix` is the red gate. Mends are already split by cause in `runs/mend-causes`, which `autonomy_counts()` reports. A `rerun` is the sa
    - **Asking an agent which findings a builder addressed, or reading the builder's report.** The intent's constraints rule out judgement after the fact, and prose isn't a record.
    - **Weighting the runs that sent a round back by their dollars.** A run can report no dollars, and the weights would then change with pricing. Equal weights per sending run are stable and come from records alone.

    ## Verification

    - `./check.sh` passes: ruff check, ruff format --check, pytest, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_retro.py -k "rework or cost or waste"` and `uv run --group dev pytest -q tests/test_modules.py` pass. The existing cost tests pass unedited (R8).
    - `uv run --group dev pytest -q -m portable` passes, as CI's Windows job runs it.
    - The person's check, on real data: in the main checkout, `uv run --quiet --script scripts/sdlc.py retro` prints JSON whose `cost.waste.rework_causes` causes add up to `cost.waste.parts.rework.usd`. `unattributed` should be a minority, exce

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause; W=.sdlc/work/344-rework-spend-by-cause; cat $W/decisions.md $W/build/land-1.md $W/build/land-1.gate.md | head -250; cat $W/runs/land-resolution $W/runs/land-resolved; ls $W/checks.md
Exit: 1
Output:
        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
    land-1
    e83bfb3e7f49e2929842cfb61fabe54ff43c0cb3 8b20dd2b7e50249f460a38911529c693f3f32476 2e351141aff2b3a6003bb4604eb5898d3634628e docs/REFERENCE.md
    70dec1365ad4acd6800e1d5c36f6262db7a3b91a 7869a36ed275252c653b2752f27a001cb9a76238 c8e8a19db8f13b9e19321b14f9edf552f404ae96 scripts/retro.py
    land-1
    docs/REFERENCE.md, scripts/retro.py
    ls: .sdlc/work/344-rework-spend-by-cause/checks.md: No such file or directory

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause; git diff df058679fee8645e8230d4741c25779d6571365e...HEAD -- docs scripts tests/test_modules.py
Exit: 0
Output:
    +++ b/tests/test_modules.py
    @@ -1350,6 +1350,8 @@ RECORD_NAMES = {
         "session_roles", "session_models", "gate_kind", "gate_seconds", "gate_attempts", "_login",
         "_terms", "placeholders", "timed_rows", "land_sinces", "autonomy_counts", "spend_rows",
         "read_gate_attempts", "resolved_files", "pipeline_counts", "specifying",
    +    # 344: rework spend shared by what sent the build back.
    +    "rework_causes", "REWORK_CAUSES", "ROUND_PURPOSE", "REWORK_MISSING",
         # 180: the overrides retro reads, and core's reader of a fix asked at landing.
         "ejections", "land_asks", "LAND_ASK_RE",
         # 222: a change parked on a host resource.
    @@ -1689,7 +1691,8 @@ def test_every_shared_name_is_the_factorys() -> None:
             if not name.startswith("__") and _comparable(getattr(records, name))
         }
         assert {"LEDGER_RE", "STOPPED", "LAND_STEPS", "NO_DECISION", "REVIEWERS", "RENAMED",
    -            "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES"} <= shared, shared  # fmt: skip
    +            "TAIL_RE", "MEND_CAUSES", "MEND_CAUSE_NAMES",
    +            "ROUND_PURPOSE"} <= shared, shared  # fmt: skip
         assert _shape(re.compile("a")) != _shape(re.compile("a", re.I)), "flags count"
         drift = sorted(
             name for name in shared if _shape(getattr(records, name)) != _shape(getattr(factory, name))

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause; cat .sdlc/config.toml; uv run --quiet --script scripts/sdlc.py retro --help; git log -1 --format='%h %s' df058679fee8645e8230d4741c25779d6571365e; git rev-parse --short main
Exit: 0
Output:
      "uv run --quiet --script .sdlc/comment-health.py",
    ]
    # Per-test run times for the pruning pass: the suite run once, its JUnit report printed alone on
    # stdout. The report goes to a temp file, so the tree stays clean for `retro-commit`; pytest's own
    # output goes to /dev/null, and `;` lets a red suite still print its times.
    test_times = ['f=$(mktemp); uv run --group dev pytest -q -n auto --junitxml="$f" >/dev/null 2>&1; cat "$f"; rm -f "$f"']
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]
    usage: sdlc.py retro [-h] [--metrics] [--report] [--insights]

    options:
      -h, --help  show this help message and exit
      --metrics   each change's measured numbers too, from its Close commit's
                  trailers
      --report    the report retro-commit would write, as Markdown
      --insights  each synthesis question with its pillar's figures, as JSON; runs
                  no host command
    df058679 Close 343-idle-and-rest-causes
    df058679

### Call 6

Command:
    S=$(mktemp -d) && echo "$S" && git clone -q <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause "$S/repo" && git -C "$S/repo" checkout -q -B main df058679fee8645e8230d4741c25779d6571365e && sed -i '' -e '/^evidence = /d' -e '/^indicators = \[/,/^\]/d' -e '/^test_times = /d' "$S/repo/.sdlc/config.toml" && sed -n '/^\[retro\]/,$p' "$S/repo/.sdlc/config.toml"
Exit: 0
Output:
    <tmp>/tmp.rtUANris8r
    [retro]
    # Reported bugs per release window for the product pass: issues labelled `bug`, not `sdlc`, split
    # by `area: setup`, `area: new` and `area: close` (O1) and `lost-work` (O2). Stops (O3) are
    # already in retro's own metrics.
    # Function-level hotspots for the architecture pass: each top-level function in the scripts
    # `function-heat.py`'s `FILES` lists, with the commits since the last retrospective that rewrote
    # some of it and its size, read from the base branch. Then comment health for the Quality pillar,
    # Cost its guardrail: each script's comment density and the files outside 0.10-0.40, docstring
    # coverage of long and hot functions, the share of comments that narrate their line, and
    # comments' share of the scripts' bytes.
    # Per-test run times for the pruning pass: the suite run once, its JUnit report printed alone on
    # stdout. The report goes to a temp file, so the tree stays clean for `retro-commit`; pytest's own
    # output goes to /dev/null, and `;` lets a red suite still print its times.
    # The suite is `tests/` alone. The conventions also count a `spec` directory, which here is the
    # spec skill's (`skills/spec/`, `evals/spec/`), not a test.
    test_paths = ["tests/"]

### Call 7

Command:
    cd "$(ls -dt <tmp>/tmp.rtUANris8r)/repo" && uv run --quiet --script <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause/scripts/sdlc.py retro > ../retro.json; echo "exit $?"
Exit: 0
Output:
    exit 0
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause

### Call 8

Command:
    cd <tmp>/tmp.rtUANris8r && python3 -I -c 'import json
    d=json.load(open("retro.json"))
    w=d["cost"]["waste"]; r=w["rework_causes"]
    print(json.dumps(r,indent=1))
    print("part",w["parts"]["rework"],"waste n",w["n"])
    print("sum usd",round(sum(c["usd"] for c in r["causes"].values()),6),"sum min",round(sum(c["minutes"] for c in r["causes"].values()),4))
    print("per_version" , "per_version" in d["cost"])'
Exit: 0
Output:
      "answer": {
       "usd": 1.221369,
       "minutes": 8.8384,
       "runs": 9,
       "rounds": 2,
       "changes": 2
      }
     },
     "n": 5,
     "coverage": {
      "measured": 5,
      "of": 5,
      "greyed": false
     },
     "missing_because": {}
    }
    part {'usd': 11.1702, 'minutes': 78.5945, 'runs': 26} waste n 8
    sum usd 11.170239 sum min 78.5945
    per_version True
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause

### Call 9

Command:
    cd <tmp>/tmp.rtUANris8r/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause/scripts/sdlc.py retro --report > ../report.md; echo "exit $?"; grep -n -i -E 'rework|waste|^## Cost|^## Coverage|plugin version' ../report.md; awk '/^## Cost/{f=1;print;next} /^## /{f=0} f' ../report.md | head -50
Exit: 0
Output:
    | Role | Runs | Dollars | Minutes | Changes |
    |---|---|---|---|---|
    | approver | 8 | 2.3115 | 4.3997 | 8 |
    | arbiter | 5 | 1.2969 | 2.7696 | 5 |
    | behaviour | 22 | 6.933 | 149.3199 | 8 |
    | builder | 21 | 44.0782 | 198.5309 | 8 |
    | code | 13 | 4.0997 | 13.3088 | 8 |
    | docs | 13 | 2.9415 | 4.8876 | 8 |
    | security | 5 | 1.7163 | 2.8403 | 3 |
    | spec-writer | 7 | 11.8735 | 28.9202 | 6 |
    | test | 10 | 3.1269 | 19.9654 | 6 |

    By model:

    | Model | Runs | Dollars | Minutes | Changes |
    |---|---|---|---|---|
    | opus | 33 | 57.668 | 230.2914 | 8 |
    | sonnet | 71 | 20.7095 | 194.651 | 8 |
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause

### Call 10

Command:
    uv run --group dev pytest -q -n auto tests/test_retro.py -k "rework or cost or waste"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................                                                 [100%]
    24 passed in 20.75s

### Call 11

Command:
    cd <tmp>/tmp.rtUANris8r/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause/scripts/sdlc.py retro --insights > ../insights.json; echo "exit $?"; grep -c 'rework_causes' ../insights.json; git status --short
Exit: 0
Output:
    exit 0
    1
     M .sdlc/config.toml
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause

### Call 12

Command:
    uv run --group dev pytest -q -n auto tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 50%]
    .......................................................................  [100%]
    143 passed in 7.35s

### Call 13

Command:
    cd <tmp>/tmp.rtUANris8r/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause/scripts/sdlc.py retro --report
Exit: 0
Output:
    - `207a4a8a` The no-tracker adoption test reads no global git config, so a person's commit signing can't fail it

    Records edited by hand: 0 of 22.

    Register entries restored: 0 of 17.

    Overrides, over 8 factory changes: ejections 1 (review 1), stops 0, fixes asked at landing 0.

    The plugin's surface used: 0.85 (skills 0.82, commands 0.67, keys 1); keys read on every run 18, only on a branch 26.

    Retire candidates, unused in 3 measured windows (3 read): skill sdlc:spec, skill sdlc-factory:spec, command sdlc.py:findings, command sdlc.py:groups, command sdlc.py:lookup, command sdlc.py:mark-spec, command sdlc.py:next, command factory.p

    Setup's footprint: 0 paths created, 14 keys set, 1832 lines.

    The surface's growth by release: no release in the window.

    ## Hosts

    Not measured: no host list (.sdlc/hosts.local).
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause

### Call 14

Command:
    cd <tmp>/tmp.rtUANris8r/repo && uv run --quiet --script <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause/scripts/sdlc.py retro > ../retro.json
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/344-rework-spend-by-cause

