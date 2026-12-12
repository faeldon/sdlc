# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 884f6ec5-8152-49c6-a334-5805cc8965a2
Task: train-resolve

### Call 1

Command:
    git show 334e64225c6a7289df1ef1860b597755d3eb7c10:.sdlc/work/344-rework-spend-by-cause/spec.md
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

### Call 2

Command:
    git show 334e64225c6a7289df1ef1860b597755d3eb7c10 --stat && git show 334e64225c6a7289df1ef1860b597755d3eb7c10 -- scripts/retro.py docs/REFERENCE.md && git log --oneline -15
Exit: 0
Output:
    +
    +
     WORKAROUND_NAMES = {
         "outside": "Commits outside the loop",
         "hand_record": "Records edited by hand",
    df058679 Close 343-idle-and-rest-causes
    f456e88c A factory change's idle time and ready wait are split by named cause
    a84193ed Close 342-cost-by-plugin-version
    719810f9 The retrospective shows each tier's cost per change by plugin version
    9f20a037 Close 341-retro-intent-titles
    328b87d1 A retrospective's proposed intent titles are recorded and followed through
    2cde6b2e Close 340-test-helper-tidies
    6ebd6361 Three tests drift from the helpers and the list they check
    ac8072a8 File 2026-12-12-12
    69340d64 File 2026-12-12-11
    31851de9 File 2026-12-12-8, 2026-12-12-9
    207a4a8a The no-tracker adoption test reads no global git config, so a person's commit signing can't fail it
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module

### Call 3

Command:
    grep -n -E '^(<<<<<<<|\|\|\|\|\|\|\||=======|>>>>>>>)' docs/REFERENCE.md scripts/retro.py
Exit: 0
Output:
    docs/REFERENCE.md:1690:<<<<<<< HEAD
    docs/REFERENCE.md:1706:=======
    docs/REFERENCE.md:1731:>>>>>>> 334e6422 (A factory change's rework spend is split by what sent the build back)
    scripts/retro.py:971:<<<<<<< HEAD
    scripts/retro.py:1003:=======
    scripts/retro.py:1041:>>>>>>> 334e6422 (A factory change's rework spend is split by what sent the build back)
    scripts/retro.py:1047:<<<<<<< HEAD
    scripts/retro.py:1052:=======
    scripts/retro.py:1057:>>>>>>> 334e6422 (A factory change's rework spend is split by what sent the build back)
    scripts/retro.py:2600:<<<<<<< HEAD
    scripts/retro.py:2604:=======
    scripts/retro.py:2608:>>>>>>> 334e6422 (A factory change's rework spend is split by what sent the build back)
    scripts/retro.py:2666:<<<<<<< HEAD
    scripts/retro.py:2669:=======
    scripts/retro.py:2673:>>>>>>> 334e6422 (A factory change's rework spend is split by what sent the build back)

### Call 4

Command:
    git log --oneline 334e6422~1..HEAD; git log -3 --format='%h %p %s' 334e6422; git log --format='%h %s' 334e6422~1..HEAD -- scripts/retro.py docs/REFERENCE.md scripts/factory_records.py tests/test_retro.py
Exit: 0
Output:
    df058679 Close 343-idle-and-rest-causes
    f456e88c A factory change's idle time and ready wait are split by named cause
    a84193ed Close 342-cost-by-plugin-version
    719810f9 The retrospective shows each tier's cost per change by plugin version
    9f20a037 Close 341-retro-intent-titles
    328b87d1 A retrospective's proposed intent titles are recorded and followed through
    2cde6b2e Close 340-test-helper-tidies
    6ebd6361 Three tests drift from the helpers and the list they check
    ac8072a8 File 2026-12-12-12
    69340d64 File 2026-12-12-11
    31851de9 File 2026-12-12-8, 2026-12-12-9
    207a4a8a The no-tracker adoption test reads no global git config, so a person's commit signing can't fail it
    334e6422 6e470b1a A factory change's rework spend is split by what sent the build back
    6e470b1a 35ebb7ac Close 339-tests-pruned-1-14
    35ebb7ac 1336e984 The slow and drifted tests are pruned again
    f456e88c A factory change's idle time and ready wait are split by named cause
    719810f9 The retrospective shows each tier's cost per change by plugin version
    328b87d1 A retrospective's proposed intent titles are recorded and followed through

### Call 5

Command:
    git show 719810f9 --stat && git show 719810f9:.sdlc/work/342-cost-by-plugin-version/spec.md; git show f456e88c --stat
Exit: 0
Output:
     .../runs/reviewer-behaviour.sessions               |    3 +
     .../runs/reviewer-code.sessions                    |    2 +
     .../runs/reviewer-docs.sessions                    |    2 +
     .../runs/reviewer-security.sessions                |    2 +
     .../runs/reviewer-test.sessions                    |    2 +
     .../343-idle-and-rest-causes/runs/spec-draft.md    |  183 ++
     .../runs/spec-questions.md                         |   18 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/343-idle-and-rest-causes/runs/step.md   |    6 +
     .sdlc/work/343-idle-and-rest-causes/spec.md        |  183 ++
     docs/REFERENCE.md                                  |   31 +-
     scripts/closing.py                                 |   63 +-
     scripts/factory_records.py                         |   45 +
     scripts/metrics.py                                 |  175 +-
     scripts/retro.py                                   |   76 +-
     tests/test_archive.py                              |  139 +-
     tests/test_metrics.py                              |  123 +-
     tests/test_modules.py                              |   99 +
     tests/test_retro.py                                |   96 +-
     56 files changed, 5357 insertions(+), 110 deletions(-)

### Call 6

Command:
    git show 719810f9:.sdlc/work/342-cost-by-plugin-version/intent.md && git show 719810f9 -- scripts/retro.py docs/REFERENCE.md tests/test_retro.py
Exit: 0
Output:
    +    assert "By plugin version at close:\n\n" + head in cost
    +    assert cost.index("| Tier | Changes |") < cost.index(head)
    +    rows = cost.split(head, 1)[1].split("\n\n", 1)[0].splitlines()[2:]
    +    assert [r.split(" | ")[1] for r in rows] == [
    +        "1.10.0", "mixed", "unrecorded", "1.9.0", "1.10.0",
    +    ]  # fmt: skip
    +    assert "| 2 | 1.9.0 | 2 | 2 | 4 |" in rows
    +    (tmp_path / "bare").mkdir()
    +    bare = _repo(tmp_path / "bare")
    +    _close(bare, "001-reopen-drafts", trailers=FACTORY, texts={
    +        ".sdlc/work/001-reopen-drafts/runs/costs.jsonl": _row("s", 1.0, task="build") + "\n",
    +    })  # fmt: skip
    +    text = _part(_report(bare), "Cost")
    +    assert "No landed change with dollars recorded its plugin version at close." in text
    +    assert "| Tier | Plugin" not in text
    +
    +
     # ---------------------------------------------------------------- by way of building (176)

     WAYS = ("factory", "manual", "unknown")

### Call 7

Command:
    ! grep -n -E '^(<<<<<<<|=======$|>>>>>>>)' docs/REFERENCE.md scripts/retro.py && uv run --group dev ruff check scripts/retro.py && uv run --group dev ruff format --check scripts/retro.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted

### Call 8

Command:
    uv run --group dev pytest -q -n auto tests/test_retro.py tests/test_modules.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 14%]
    ........................................................................ [ 29%]
    ........................................................................ [ 44%]
    ........................................................................ [ 59%]
    ........................................................................ [ 74%]
    ........................................................................ [ 89%]
    .....................................................                    [100%]
    485 passed in 81.66s (0:01:21)

