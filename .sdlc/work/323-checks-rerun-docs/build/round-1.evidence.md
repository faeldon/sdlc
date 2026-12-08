# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 49bd012f-3b16-4bba-9e6a-e5509ba9e83e
Task: build

### Call 1

Command:
    ls .sdlc/work/323-checks-rerun-docs && cat .sdlc/work/323-checks-rerun-docs/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - ~~Should the process guide say who reruns a factory change's checks (2026-12-08-14)?~~
      Resolved: yes, one sentence, since a host running the factory meets that rerun at every landing.

    ## Approach

    Edit `_run_check()`'s docstring to "the one function that runs a host's check and build", naming
    `_run_setup()` and `shots()` as `factory.py`'s other host commands. In `docs/FEATURES.md`'s
    `checks.md` entry, add that the factory landing reruns each block through `factory.py accept`,
    before its commit and again as stacked. In `guide/process.md`'s checks block, add the same sentence
    in a guide's terms, then run `sdlc.py record` from this checkout so `.sdlc/setup.json` matches.
    In `plugins/factory/skills/land/SKILL.md`, bring the fullest question's text in line with
    `land_question()`: "its slow gate run once at the tip", and the cases' approval clause, "its
    failed, inconclusive or skipped skills' cases approved as shown".

    Nits taken in: 2026-12-08-16.
    ?? .sdlc/work/323-checks-rerun-docs/
    8caafd01 Close 315-encoding-on-windows
    9fdcb8b0 Text read on Windows names its encoding, in the tests' helpers and factory_records.py's readers
    845dd160 Close 324-test-gaps-gate-popen

### Call 2

Command:
    grep -n "def _run_check" -A25 plugins/factory/scripts/factory.py | head -40; grep -n "one function that runs a host" -B3 -A6 plugins/factory/scripts/landing.py; grep -n "def _run_setup\|^def shots\|def shots" plugins/factory/scripts/*.py; sed -n 160,170p docs/FEATURES.md; grep -n "rerun\|checks.md" guide/process.md
Exit: 0
Output:
    5684-# A change parked on a host resource (222): `runs/parked.md`, written only by `gate` (vouched
    5685-# first, as a gate record is), on a build round's busy answer or a slot wait past `SLOT_WAIT`, and
    5686-# removed by the next attempt that isn't busy, by `verdicts --record` once it is stale, and by
    5687-# `park --clear` once past its deadline. Key lines, then `- NOTE:` lines, as `runs/stopped.md`;
    plugins/factory/scripts/factory.py:9856:def _run_setup(main: Path, command: str, tree: Path) -> dict:
    plugins/factory/scripts/factory.py:10247:def shots(root: Path, folder: Path, label: str, ui: dict, role: str) -> tuple[list[Path], dict]:

    - **`intent.md`**: why a change is worth making, in its originator's words; every tiered change has one. Specified: `templates/intent.md`. Depends on: nothing.
    - **`spec.md`**: a Tier 2's numbered testable requirements and design. Specified: `templates/spec.md`. Depends on: `intent.md`.
    - **`plan.md`**: a Tier 2's files, work order, tests and rollback, written after reading the code. Specified: `templates/plan.md`. Depends on: `spec.md`.
    - **`notes.md`**: free-form notes; an unticked line is left undone, and ship carries or drops each. Specified: `templates/notes.md`. Depends on: `change`.
    - **`findings.md`**: what ship's review found and what was done about each. Specified: `templates/findings.md`. Depends on: `finding`.
    - **`checks.md`**: a change's acceptance checks, each a block ship reruns before it commits. Specified: `templates/checks.md`. Depends on: `change`.
    - **`decisions.md`**: a factory change's ledger of decisions, blocking and assumed, and the person's answers. Specified: `plugins/factory/README.md`. Depends on: `factory`.
    - **`inbox.md`**: the register: every seed, ranked, committed alone on the base branch. Specified: `templates/inbox.md`. Depends on: `seed`.
    - **`process doc`**: the host's answers to the process guide: its tiers, stages and gates. Specified: `guide/process.md`. Depends on: nothing.
    - **`review doc`**: the host's answers to the review guide: its passes and what they look for. Specified: `guide/review.md`. Depends on: nothing.
    291:  added. Write it as a `## ` section of the change's `checks.md`, one `sh` block that exits 0
    292:  while the outcome holds; `/sdlc:ship` reruns it before it commits. One that can't run, such as
    307:A requirement names a check that runs with no person present: a test, a command, a `checks.md`

### Call 3

Command:
    grep -n "one function\|one place" plugins/factory/scripts/landing.py | head; sed -n 280,300p guide/process.md; sed -n 9856,9870p plugins/factory/scripts/factory.py; sed -n 10247,10256p plugins/factory/scripts/factory.py; sed -n 130,160p plugins/factory/skills/land/SKILL.md; grep -n "def land_question" plugins/factory/scripts/*.py
Exit: 0
Output:
    Only when the batch isn't clear. Ask `land-check`'s `question` literally, as printed; never word
    your own. Its fullest form, each clause there only when some change in the batch has what it
    names:

    > `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when eve

    `<moves>` is `config`'s `land.moves`.

    Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order, labelled as written, `header` the skill's name, and `land-check`'s `shown`,
    exactly as printed, as the `preview` of each yes option, so what the yes files and confirms is in
    the dialog itself, not only above it. A preview past 40 lines keeps its approving part and ends
    "… <k> more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a
    chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or
    refused is a no. If the tool is unavailable or refused, ask the same text, answers in parentheses,
    right after what the preview holds, and stop.

    **Do nothing until the person says yes.** Approval is for this batch only. `leave one out` is
    the person naming which: run Step 0 again with the rest, and ask again. To change a proposed
    plugins/factory/scripts/landing.py:962:def land_question(

### Call 4

Command:
    sed -n 10,20p plugins/factory/scripts/landing.py; sed -n 962,1060p plugins/factory/scripts/landing.py
Exit: 0
Output:
        """How many commits the base branch has that the change's branch lacks, and the paths both
        the change (`factory._changed_paths()`) and the base changed since their merge base, each
        read with `-z` and compared as POSIX paths (289 R1). (0, []) when git can't tell."""
        branch = factory.current_branch(worktree)
        count = factory._git(worktree, "rev-list", "--count", f"refs/heads/{branch}..refs/heads/{base}")
        if not (count and count.isdigit()):
            return 0, []
        fork = factory._git(worktree, "merge-base", f"refs/heads/{base}", "HEAD")
        moved = _z_listing(worktree, "diff", "--name-only", "--no-renames", "-z", fork,
                           f"refs/heads/{base}") if fork else None  # fmt: skip
        mine = set(factory._changed_paths(worktree, base))
        return int(count), [p for p in moved or [] if p in mine]


    def cmd_land_check(root: Path, idents: list[str]) -> int:
        """The batch: the ready changes in `ready`'s order (or those named), at most `land.batch`, each
        with its signals, what it is (`intent_parts()`), what the yes approves for it (`land_parts()`),
        what its last landing review kept and the offer of it as the fix (`kept`, 311 R4), whether
        it calls for the base branch's build (`build`, `build_due()`) and why any is left out, the
        question to ask (`land_question()`), the text the dialog shows beside it

### Call 5

Command:
    grep -rn "build check run once\|slow gate run once\|one place this script runs\|ship reruns\|reruns it before" --include=*.py --include=*.md . | grep -v "^./.sdlc/work/323-checks-rerun-docs"
Exit: 0
Output:
    (eval):1: no matches found: --include=*.py

### Call 6

Command:
    git grep -n -e "build check run once" -e "slow gate run once" -e "one place this script runs" -e "ship reruns" -e "reruns it before" -- . ':!.sdlc/work/323-checks-rerun-docs'
Exit: 0
Output:
    .sdlc/work/inbox.md:168:pre-existing: [correctness] plugins/factory/scripts/factory.py:5528: `_run_check()`'s docstring still calls it "the one place this script runs a host's command". `_run_setup()` and `shots()` in the same script also r
    .sdlc/work/inbox.md:182:pre-existing: [context] docs/FEATURES.md:166: the `checks.md` entry says each block is one "ship reruns before it commits". A factory change's checks are rerun by `factory.py accept` at its landing, which is the case
    docs/FEATURES.md:166:- **`checks.md`**: a change's acceptance checks, each a block ship reruns before it commits. Specified: `templates/checks.md`. Depends on: `change`.
    docs/REFERENCE.md:1966:edited after their stage, `revise` answers, failed gate runs, ship reruns, lines written against
    guide/process.md:292:  while the outcome holds; `/sdlc:ship` reruns it before it commits. One that can't run, such as
    plugins/factory/scripts/factory.py:5666:    `jobs` in `SDLC_CPUS`: the one place this script runs a host's command, for `gate` (`capture`,
    plugins/factory/scripts/landing.py:1002:        parts.append("its slow gate run once at the tip")
    plugins/factory/skills/land/SKILL.md:146:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as
    tests/test_land.py:771:    assert "give, its slow gate run once at the tip, committed" in built, built

### Call 7

Command:
    cat templates/checks.md | head -12; ls templates/plan.md && cat templates/plan.md
Exit: 0
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 8

Command:
    uv run --quiet --script scripts/sdlc.py --help 2>&1 | grep -o "accept[^,]*" | head -3
Exit: 0
Output:
    accept
    accept
    acceptance checks in checks.md

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py accept --help
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    options:
      -h, --help  show this help message and exit
      --shipping  a step of /sdlc:ship: mark the change as being shipped, for the
                  board

### Call 10

Command:
    uv run --quiet --script scripts/sdlc.py accept 323; git status --short
Exit: 0
Output:
          "exit": 1,
          "passed": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The land skill's fullest question reads as land_question() words it",
          "command": "grep -qF 'its slow gate run once at the tip, its failed, inconclusive or skipped skills' plugins/factory/skills/land/SKILL.md && ! grep -qF 'its build check run once' plugins/factory/skills/land/SKILL.md",
          "exit": 1,
          "passed": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "problems": []
    }
    ?? .sdlc/work/323-checks-rerun-docs/

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py drift | head -20
Exit: 0
Output:
    {
      "base": "manifest",
      "version": {
        "manifest": "1.13.0",
        "plugin": "1.13.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [
        {
          "what": "doc",
          "where": ".sdlc/SDLC.md",
          "class": "guide-changed",
          "guide": "<path-to-clone>/.claude/worktrees/323-checks-rerun-docs/guide/process.md",
          "detail": "the plugin's process.md changed since 1.13.0: read it"
        }
      ],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",

### Call 12

Command:
    uv run --quiet --script scripts/sdlc.py record
Exit: 0
Output:
      wrote  .sdlc/setup.json  (plugin 1.13.0, 3 doc(s))

### Call 13

Command:
    git diff --stat && uv run --quiet --script scripts/sdlc.py drift | grep -A3 '"report"'
Exit: 0
Output:
     .sdlc/setup.json                     |  2 +-
     docs/FEATURES.md                     |  2 +-
     guide/process.md                     |  4 +++-
     plugins/factory/scripts/factory.py   | 13 +++++++------
     plugins/factory/skills/land/SKILL.md |  2 +-
     5 files changed, 13 insertions(+), 10 deletions(-)
      "report": [],
      "docs": {
        "process": {
          "path": ".sdlc/SDLC.md",

### Call 14

Command:
    uv run --quiet --script scripts/sdlc.py accept 323
Exit: 1
Output:
          "command": "tr -s '[:space:]' ' ' < guide/process.md | grep -qF 'reruns it through `factory.py accept`'",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The land skill's fullest question reads as land_question() words it",
          "command": "grep -qF 'its slow gate run once at the tip, its failed, inconclusive or skipped skills' plugins/factory/skills/land/SKILL.md && ! grep -qF 'its build check run once' plugins/factory/skills/land/SKILL.md",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": false,
      "problems": []
    }

### Call 15

Command:
    uv run --quiet --script scripts/sdlc.py accept 323
Exit: 0
Output:
          "command": "tr -s '[:space:]' ' ' < guide/process.md | grep -qF 'reruns it through `factory.py accept`'",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The land skill's fullest question reads as land_question() words it",
          "command": "grep -qF 'its slow gate run once at the tip, its failed, inconclusive or skipped skills' plugins/factory/skills/land/SKILL.md && ! grep -qF 'its build check run once' plugins/factory/skills/land/SKILL.md",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "problems": []
    }

### Call 16

Command:
    uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_defaults.py tests/test_skills.py tests/test_land.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    Using CPython 3.12.12
    Creating virtual environment at: .venv
    Installed 12 packages in 13ms
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 25%]
    ........................................................................ [ 34%]
    ........................................................................ [ 43%]
    ........................................................................ [ 51%]
    ........................................................................ [ 60%]
    ........................................................................ [ 68%]
    ........................................................................ [ 77%]
    ........................................................................ [ 86%]
    ........................................................................ [ 94%]
    ...........................................                              [100%]
    835 passed in 73.05s (0:01:13)

### Call 17

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted

### Call 18

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/setup.json
     M docs/FEATURES.md
     M guide/process.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/land/SKILL.md
    ?? .sdlc/work/323-checks-rerun-docs/

### Call 19

Command:
    uv run --quiet --script scripts/sdlc.py drift --json 2>/dev/null >/dev/null; uv run --quiet --script scripts/sdlc.py drift >/tmp/323-drift.json; echo $?; python3 -c "import json;d=json.load(open('/tmp/323-drift.json'));print(d['report'],d['breaking'],d['refresh'])"
Exit: 0
Output:
    0
    [] [] []

