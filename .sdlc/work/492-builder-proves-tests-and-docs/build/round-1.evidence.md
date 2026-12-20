# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 880cfe16-c67a-4230-8aa1-fc403015fc24
Task: build

### Call 1

Command:
    ls .sdlc/work/492-builder-proves-tests-and-docs && cat .sdlc/work/492-builder-proves-tests-and-docs/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
       each numbered requirement the slice adds (a Tier 1's Approach counts as its requirements), break
       the code its test covers with a small Edit, such as reverting the line, flipping the condition
       or returning early. Run that test by name and see it fail on its assertion, not on an import or
       a missing name. Then put the code back and run the test again green. A test that still passes
       with the code broken is rewritten until it fails. In the report, give one line per requirement
       in prose: what was broken and which test went red. Cite only the green run in `## Evidence`,
       since a failed last run is a stop.
    2. In *What you return*, before the report, add: **The lists your docs restate.** For each count,
       list or enumeration the diff adds to or changes, search the repo's docs for each place that
       restates it (`git grep -n`), bring each one in line, and cite the search in `## Evidence`. The
       docs are the docs the prompt names, `README.md` and `docs/`, and the docstrings of the modules
       the diff touches.

    Then pin both rules with a check, either a `checks.md` section or a prompt test beside the ones in
    `tests/test_factory_docs.py`, whichever the process doc's *Acceptance* rule picks. If the factory
    README says what the builder does before it reports, name both steps there too.
    ?? .sdlc/work/492-builder-proves-tests-and-docs/
    7af3030c File 2026-12-20-31
    28d25bd9 Close 487-put-back-changes-and-quiet-notices
    f6b6bed0 A put-back change names its landing, notices are said once where they hold, and the train's git bound is remeasured

### Call 2

Command:
    grep -n -i -A12 "acceptance" .sdlc/SDLC.md | head -60; grep -n "builder.md" tests/*.py | head -30; grep -n -i "builder" plugins/factory/README.md | head -30
Exit: 0
Output:
    320:- **Gated by the script, before any reviewer.** After each builder report, `factory.py gate` runs
    342:  changes the tree, starts no reviewer: the builder fixes it, at most twice a round, and a third
    584:- **Agents leave the whole suite to the gate.** The builder runs each slice's tests by name, and
    591:  every `- CHANGE:` against the code and keeps or drops it, with why. The builder reworks only what
    593:- **Later rounds read the rework.** After every builder report, `factory.py snapshot` hashes what
    601:  weights: an `S` with `med` value goes to the builder with a rework that runs anyway (never one
    623:  an undone kept change again in its own words so the script can tell), or when the builder's
    628:  afresh. A Tier 2 requirement the builder finds untestable in the round it was started for
    630:- **A requirement no run can prove is asked, in round 1.** A Tier 2 builder that finds a
    636:  agent edits the approved spec, and autopilot never answers a move. The builder is then resumed
    641:  approval on a canvas or a paid eval is the builder's `- PERSON: <what, who runs it>` line, not
    650:  changes and rounds left reworks, `verdicts` lists the run's steps as `person` (its builder
    660:  `stage: build`. A fresh builder rebuilds from round R told the approver's reasons, and the new
    663:- **A Tier 1 that needs a spec is upgraded, once.** When the builder finds a Tier 1 change bigger
    667:  plan` and scaffold `spec.md` and `plan.md` where they are missing, keeping a plan the builder
    670:  does, before anything builds on it. The builder that raised it is then resumed for round P,
    674:- **Shown, not said.** Every builder report, resolver report and behaviour check ends with
    720:| `build` | `build` | the builder's report, `build/round-<N>.md` | `AGENT_TIMEOUT` |
    722:| `fix` | `build` | the builder's fix, gated again; a third red gate in a round is a `stop` | `AGENT_TIMEOUT`, twice a round |
    725:| `rework` | `build` | the builder's report for the next round | `AGENT_TIMEOUT`, and the round limit |

### Call 3

Command:
    grep -n -i "acceptance\|checks.md" .sdlc/SDLC.md guide/process.md | head -20; sed -n 575,600p plugins/factory/README.md; sed -n 335,420p tests/test_factory_docs.py
Exit: 0
Output:
        told = factory.direction_text({"directions": [{"id": "R1", "words": "add an archive page"}]})
        for text in (told, _joined(FACTORY / "agents" / "builder.md")):
            assert "Tier 2" in text and "first option is `add a requirement:" in text, text
            assert "follow R<k> over R<n>" in text


    def test_every_raising_prompt_names_the_finding_line() -> None:
        """378 R13: the builder and every reviewer, the behaviour check among them, say when to write
        a `- FINDING:` line, and that it stops nothing."""
        files = [FACTORY / "agents" / "builder.md", *sorted((FACTORY / "agents").glob("reviewer-*.md"))]
        assert FACTORY / "agents" / "reviewer-behaviour.md" in files
        for path in files:
            text = _joined(path)
            assert "`- FINDING: <what you found" in text and "stops nothing" in text, path.name


    def test_the_build_skill_tells_directions_through_the_script() -> None:
        """378 R15: a direction is `Write`n to `runs/tell.md` and written by `tell --to direction`,
        never by `Edit` on decisions.md; a finding is reported once, without a stop, and answered by
        `tell --to <D>`."""

### Call 4

Command:
    sed -n 670,690p plugins/factory/README.md; grep -n "Prove\|Refactor\|### \|^## " plugins/factory/agents/builder.md | head -40
Exit: 0
Output:
      command is its finding instead. The rules the check applies (a chain's parts,
      `set -o pipefail`, a `! ` citation, a run the harness refused before it started, a `cd` home
      after a trip elsewhere, a failed call's move inside the checkout, a copied reply, a record never
      written) are `scripts/evidence.py`'s docstring.
      A shell call is a `Bash` one, or a `PowerShell` one where Windows gives a session
      that tool instead: each agent that runs commands lists both, the check reads both alike, and
      close counts each by its own name (`Bash:git:push`, `PowerShell:git:push`). A verdict or
      decision that follows prose is read where it stands (`opening()`). A reply
      without its evidence, or holding answers the script can't read (verdict or decision lines that
      disagree, none of them first, a reply with no verdict or decision line at all, or an arbiter's
    22:## What you're given
    30:## First: the plan (Tier 2)
    51:## Then: build it, one slice at a time
    59:3. **Refactor**, with the tests green, then run the slice's own tests by name, not the whole
    113:## <What the check proves, as its name>
    125:## Decisions that aren't yours
    215:## Rework rounds
    223:## A red gate
    234:## What you return
    306:## Evidence

### Call 5

Command:
    sed -n 290,325p guide/process.md; grep -n -i "revert\|prompt\|suite" .sdlc/SDLC.md | head -20; sed -n 51,75p plugins/factory/agents/builder.md; sed -n 234,250p plugins/factory/agents/builder.md
Exit: 0
Output:
    your session is told in `SDLC_CPUS`: a test runner's workers, or a build's jobs, no more than
    that. The whole check runs only through the `check` command your prompt names.

    ## What you return

    A short report: the slices built, the tests added and what they prove, the named tests you ran and
    their counts, what changed in `plan.md`, and anything left in `notes.md`. Leave the gate's result
    to `build/round-N.gate.md`, which the script writes after your report. In a rework round, one line
    per `- KEPT:` change saying what you did about it. Then every `- DECISION:` line you raised this
    time. The skill writes the report to `.sdlc/work/NNN-slug/build/round-N.md`, where the decisions are
    collected.

    Every answer a round builds gets one line, `- BUILT: D<n>: <what you built>`: an answer the
    person gave that changed a call (yours or another role's), a default a reviewer or the approver
    raised (a ledger line in `decisions.md` whose source isn't `builder`), and each answer a patch round
    sends you. Only that line tells `factory.py ask`, `status` and the board the build made the call:
    an answer no later round says `- BUILT:` for (or, for a line you raised, your reply once it is
    answered, which goes in the same round's report after it) reads as one the build doesn't follow,
    and sends the change back for another build, a patch round once it is at `stage: test`. Write it
    only for what the code now does, never for an answer you left alone.

### Call 6

Command:
    git grep -n -i "\*\*Refactor\*\*\|\*\*Green\.\*\*\|\*\*Red\.\*\*\|one slice at a time" -- . ':!.sdlc/work' | head; grep -n -i "red.*green\|by name" plugins/factory/README.md docs/*.md | head
Exit: 0
Output:
    plugins/factory/agents/builder.md:51:## Then: build it, one slice at a time
    plugins/factory/agents/builder.md:55:1. **Red.** Write the test the slice owes, and run it: it must fail, for the reason you expect. A
    plugins/factory/agents/builder.md:57:2. **Green.** The least code that makes it pass. Simplest thing first: no abstraction with one
    plugins/factory/agents/builder.md:59:3. **Refactor**, with the tests green, then run the slice's own tests by name, not the whole
    plugins/factory/README.md:584:- **Agents leave the whole suite to the gate.** The builder runs each slice's tests by name, and
    docs/FEATURES.md:201:- **`Sdlc-Calls`**: each role's tool calls by name. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Role`.
    docs/FEATURES.md:203:- **`Sdlc-Tool`**: each tool call by name, a plugin script's by its command, and its errors. Specified: `scripts/metrics.py`. Depends on: `change`.
    docs/FEATURES.md:234:- **`subtraction`**: what could go, `simplicity.subtraction`: the paths patched again and again, the declared rework chains, and the rules at each end of the window, each added and removed by name. Specified: `docs/REFE
    docs/REFERENCE.md:1129:and red, with a `gate green` or `gate red` badge while it is current, and beside it what the gate
    docs/REFERENCE.md:1916:readers' uses: each `sdlc.py` command that reads it by name, through every function it calls

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -20
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] id

    positional arguments:
      id          the 3-digit id, e.g. 025

    options:
      -h, --help  show this help message and exit
      --shipping  a step of /sdlc:ship: mark the change as being shipped, for the
                  board

### Call 8

Command:
    uv run --quiet --script scripts/sdlc.py accept 492
Exit: 1
Output:
          "command": "tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF '**The lists your docs restate.**' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'cite the search in `## Evidence`'",
          "exit": 1,
          "passed": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The factory README names both steps",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**Proved before it is handed back.**'",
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

### Call 9

Command:
    sed -n 245,262p plugins/factory/agents/builder.md; sed -n 225,233p plugins/factory/agents/builder.md
Exit: 0
Output:
    modules the diff touches. A search that should find nothing left is cited negated, `! git grep -n
    "<old count>" -- docs`.

    A short report: the slices built, the tests added and what they prove (with each requirement's
    broken run, *Prove it can fail*), the named tests you ran and
    their counts, what changed in `plan.md`, and anything left in `notes.md`. Leave the gate's result
    to `build/round-N.gate.md`, which the script writes after your report. In a rework round, one line
    per `- KEPT:` change saying what you did about it. Then every `- DECISION:` line you raised this
    time. The skill writes the report to `.sdlc/work/NNN-slug/build/round-N.md`, where the decisions are
    collected.

    Every answer a round builds gets one line, `- BUILT: D<n>: <what you built>`: an answer the

    ## Rework rounds

    When the supervisor resumes you, it names `.sdlc/work/NNN-slug/reviews/round-N/verified.md`: the
    arbiter has checked every `- CHANGE:` the reviewers asked for against the code, and its
    `- KEPT:` lines are the ones to address. Address each one, or, if a change is wrong after all, say
    why in `notes.md` rather than ignoring it. A `- DROPPED:` line is not yours to act on. Rerun the
    tests the kept changes touch, by name; the gate runs again on the rework.

### Call 10

Command:
    python3 - <<'EOF'
    p='plugins/factory/agents/builder.md'
    t=open(p).read()
    old='''The docs are the ones your prompt names, `README.md` and `docs/`, and the docstrings of the
    modules the diff touches. A search that should find nothing left is cited negated, `! git grep -n
    "<old count>" -- docs`.

    A short report: the slices built, the tests added and what they prove (with each requirement's
    broken run, *Prove it can fail*), the named tests you ran and
    their counts, what changed in `plan.md`, and anything left in `notes.md`. Leave the gate's result
    to `build/round-N.gate.md`, which the script writes after your report. In a rework round, one line
    per `- KEPT:` change saying what you did about it. Then every `- DECISION:` line you raised this
    time. The skill writes the report to `.sdlc/work/NNN-slug/build/round-N.md`, where the decisions are
    collected.'''
    new='''The docs are the ones your prompt names, `README.md` and `docs/`, and the docstrings of the
    modules the diff touches. A search that should find nothing left is cited negated:
    `! git grep -n "<old count>" -- docs`.

    A short report: the slices built, the tests added and what they prove, with each requirement's
    broken run (*Prove it can fail*), the named tests you ran and their counts, what changed in
    `plan.md`, and anything left in `notes.md`. Leave the gate's result to `build/round-N.gate.md`,
    which the script writes after your report. In a rework round, one line per `- KEPT:` change saying
    what you did about it. Then every `- DECISION:` line you raised this time. The skill writes the
    report to `.sdlc/work/NNN-slug/build/round-N.md`, where the decisions are collected.'''
    assert old in t
    t=t.replace(old,new)
    old2='''why in `notes.md` rather than ignoring it. A `- DROPPED:` line is not yours to act on. Rerun the
    tests the kept changes touch, by name; the gate runs again on the rework.'''
    new2='''why in `notes.md` rather than ignoring it. A `- DROPPED:` line is not yours to act on. Rerun the
    tests the kept changes touch, by name; the gate runs again on the rework. A test a kept change adds
    or rewrites is proved the same way (*Prove it can fail*), and the docs' lists are checked again
    before the report (*The lists your docs restate*).'''
    assert old2 in t
    t=t.replace(old2,new2)
    open(p,'w',newline='\n').write(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py accept 492
Exit: 0
Output:
          "command": "tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF '**The lists your docs restate.**' && tr -s '[:space:]' ' ' < plugins/factory/agents/builder.md | grep -qF 'cite the search in `## Evidence`'",
          "exit": 0,
          "passed": true,
          "seconds": 0.0,
          "left": [],
          "output": ""
        },
        {
          "name": "The factory README names both steps",
          "command": "tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**Proved before it is handed back.**'",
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

### Call 12

Command:
    git grep -n -i -E "(three|3) steps|red, green|red/green|Red\. .*Green" -- README.md docs plugins/factory/README.md plugins/factory/agents plugins/factory/skills AGENTS.md
Exit: 0
Output:
    plugins/factory/agents/builder.md:66:   requirement, in prose: what you broke and which test went red. Cite only the green run in

### Call 13

Command:
    echo "${SDLC_CPUS:-unset}"
Exit: 0
Output:
    1

### Call 14

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_docs.py tests/test_factory_depth.py tests/test_defaults.py tests/test_nothing_local.py -k "builder or prompt or finding or direction or owing or depth or nothing or local"
Exit: 0
Output:
    Using CPython 3.12.10
    Creating virtual environment at: .venv
    Installed 12 packages in 19ms
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 58%]
    ...................................................                      [100%]
    123 passed in 17.97s

### Call 15

Command:
    uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_evidence_record.py tests/test_factory_loop.py tests/test_factory_decisions.py -k "builder or prompt or agent_file or agents"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ............................................                             [100%]
    44 passed in 7.39s

### Call 16

Command:
    git diff --stat && awk 'length > 100 {print FILENAME": "FNR}' plugins/factory/agents/builder.md && git status --short
Exit: 0
Output:
     plugins/factory/README.md         |  6 ++++++
     plugins/factory/agents/builder.md | 36 ++++++++++++++++++++++++++++--------
     2 files changed, 34 insertions(+), 8 deletions(-)
    plugins/factory/agents/builder.md: 3
    plugins/factory/agents/builder.md: 112
    plugins/factory/agents/builder.md: 129
    plugins/factory/agents/builder.md: 164
    plugins/factory/agents/builder.md: 187
    plugins/factory/agents/builder.md: 218
    plugins/factory/agents/builder.md: 305
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
    ?? .sdlc/work/492-builder-proves-tests-and-docs/

