# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 47744cf8-9fc3-403b-8338-0fadc4bf5f96
Task: train-resolve

### Call 1

Command:
    git show abb8fdeb6a29433afdd8d303ab56a564800aafaf --stat && git log --oneline -15 HEAD && git diff --stat
Exit: 0
Output:
    cce286b1 Gate slots go to a queue: landings first, then changes others wait on, then who waited longest
    c09c8c74 Close 303-held-build-continues
    6e3ac724 A held build starts on its own once what it waits on lands
    bddbcc16 Close 307-retro-figure-gaps
    9f147511 The retrospective reads fixed bugs, hand-written specs' drift, autopilot's overturns and call-only key reads
    f133fc8b Close 305-evidence-leftovers
    c875a188 The evidence check accepts a cd into the session's own checkout, reads a symlinked checkout path, and drops the echoed-exit reader
    2fe5cbf7 File 2026-12-08-6
    82a2237c Close 304-docs-followups
    51413e80 Rewrap the remaining long lines, complete CONTRIBUTING's own-script list, and name the landing in the agents' prompts
    7e2a4625 Close 298-landing-hardening
    de576a95 The landing reads a wrapped recovery line, vouches the records it trusts, and closes five small gaps
    4e8fa754 Close 306-status-seed-groups
    3ea01c94 Status names build only for a seed no draft holds, and a theme's group takes its bugs and nits
     .../work/308-ready-wait-cleared/runs/land-step.md  |   6 +-
     plugins/factory/scripts/factory.py                 | Unmerged
     plugins/factory/scripts/factory.py                 | 117 +++++++++++++++++----
     tests/test_modules.py                              | Unmerged
     tests/test_modules.py                              |  21 ++++
     3 files changed, 118 insertions(+), 26 deletions(-)

### Call 2

Command:
    git show abb8fdeb6a29433afdd8d303ab56a564800aafaf:.sdlc/work/308-ready-wait-cleared/spec.md
Exit: 0
Output:
    ## Alternatives rejected

    - **Splitting the wait by asking the person, or by summing transcript gaps.** A transcript has no record of a train or a check run. Only the factory's own records place those.
    - **Timing the person's yes from a factory record.** `land-check` is read-only. Recording when the question was asked would be a new write before the land WAIT. The dialog's `waited` already exists in the events close reads.
    - **Logging trains into every ready change's folder.** That would keep the record in history, but a landing's yes would then write into changes it never named.
    - **`accept` granted in the build skill, or `accept --ready`.** A rule for `accept` would let the supervisor run a stage-test change's checks with no prompt and no read-only guard. A flag can't be told apart by a `Bash(...)` rule.
    - **The stricter bar: read-only list plus the approver's judgement** (a `land-checks`-like session at build). It is safer against a harmless-looking command, but adds a paid session per change and a new step for autopilot too. It is the per
    - **Sending a failed `precheck` back to the builder.** The intent asks that a failing change land as today, and the landing's review already handles a failure as stacked.
    - **Folding the causes into `LEAD_PARTS`.** The shares would then count `ready_wait` twice.

    ## Verification

    - `./check.sh` is green: ruff, formatting, pytest across cores, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_factory_loop.py tests/test_modules.py tests/test_feature_map.py tests/
    - `uv run --group dev pytest -q -m portable` passes, as CI's Windows job runs it.

    The person's, after landing:
    - The next factory change with acceptance checks reports them passed in the build's Step 4. Its landing question reads `its acceptance checks passed as shown, and run again as stacked`, and its `Close` commit's `Sdlc-Lead` carries the five
    - The next retrospective names each cause's share of "ready and waiting". It also compares Tier 1's median lead with Tier 2's again (2026-11-22-43's last question), which is for the person to read, not a check.

### Call 3

Command:
    git show abb8fdeb6a29433afdd8d303ab56a564800aafaf -- plugins/factory/scripts/factory.py tests/test_modules.py
Exit: 0
Output:
     )  # fmt: skip


    @@ -1112,6 +1117,16 @@ def test_the_park_records_names_stay_pinned() -> None:
         assert park <= shared, f"no longer pinned: {sorted(park - shared)}"


    +def test_the_ready_wait_records_names_stay_pinned() -> None:
    +    """308 R4: the train log's and `precheck`'s rows' names are among those
    +    `test_every_shared_name_is_the_factorys` compares, so core reads them under the factory's
    +    names and values."""
    +    records = _load("factory_records_wait_pins", RECORDS_PY)
    +    factory = _load("factory_wait_pins_theirs", FACTORY_PY)
    +    for name in ("TRAIN_LOG", "READY_WAITS", "PRECHECK_BY"):
    +        assert _shape(getattr(records, name)) == _shape(getattr(factory, name)), name
    +
    +
     # Decisions as an approver writes them: one with the section, one without, and one where the
     # section is followed by another `## ` heading.
     DECISIONS = [

### Call 4

Command:
    git diff -- plugins/factory/scripts/factory.py tests/test_modules.py
Exit: 0
Output:
     +    "AUTOPILOT_NOTES", "AUTOPILOT_NOTE_RE",
     +    # 303: what an approving hold approves, until it is released.
     +    "APPROVES_RE", "RELEASED_RE", "held_approves",
    ++=======
    +     # 308: what a ready change waited on, for close's split of `ready_wait`.
    +     "READY_WAITS", "TRAIN_LOG", "ready_waits", "train_spans", "PRECHECK_BY", "landing_accepts",
    ++>>>>>>> abb8fdeb (A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready)
      }  # fmt: skip

      # R3: the names the copies had before, in `sdlc.py`, `closing.py` and `board.py`.
    @@@ -827,7 -827,7 +834,11 @@@ RECORD_FILES =
          "decision.md", "decisions.md", "stopped.md", "step.md", "verified.md", "costs.jsonl",
          "land-times.jsonl", "gate.md", "round-", ".sessions", "ejections.jsonl", "land-train.md",
          "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot", "held.md",
    ++<<<<<<< HEAD
     +    "autopilot.md",
    ++=======
    +     "ready-waits.jsonl", "sdlc-factory-trains",
    ++>>>>>>> abb8fdeb (A ready change's wait is measured by cause, and its acceptance checks are cleared before it reaches ready)
      )  # fmt: skip

### Call 5

Command:
    ! grep -nE '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/scripts/factory.py tests/test_modules.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    uv run --group dev pytest -q -n auto tests/test_modules.py tests/test_land.py tests/test_train.py tests/test_factory_loop.py tests/test_autopilot.py tests/test_skills.py tests/test_feature_map.py tests/test_factory_docs.py tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_factory_depth.py
Exit: 0
Output:
    ........................................................................ [ 38%]
    ........................................................................ [ 41%]
    ........................................................................ [ 45%]
    ........................................................................ [ 48%]
    ........................................................................ [ 51%]
    ........................................................................ [ 55%]
    ........................................................................ [ 58%]
    ........................................................................ [ 62%]
    ........................................................................ [ 65%]
    ........................................................................ [ 69%]
    ........................................................................ [ 72%]
    ........................................................................ [ 76%]
    ........................................................................ [ 79%]
    ........................................................................ [ 83%]
    ........................................................................ [ 86%]
    ........................................................................ [ 90%]
    ........................................................................ [ 93%]
    ........................................................................ [ 97%]
    ............................................s.................           [100%]
    2077 passed, 1 skipped in 305.05s (0:05:05)

### Call 7

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_modules.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

