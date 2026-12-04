# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 80890e44-54db-4f53-8d61-21dd45681b09
Task: review

### Call 1

Command:
    cd .sdlc/work/251-ship-rereview-reads-fixes && ls . build reviews 2>/dev/null; cat intent.md; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -20; git diff --stat $(git merge-base HEAD main)..HEAD | tail -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Build: 243fcdf5e33cebf0
    Exit: 0
    Seconds: 265.3
    Waited: 29.6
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
    cd <path-to-clone>/.claude/worktrees/251-ship-rereview-reads-fixes && sed -n 1,200p .sdlc/work/251-ship-rereview-reads-fixes/spec.md; cat .sdlc/work/251-ship-rereview-reads-fixes/build/round-1.files; cat .sdlc/work/251-ship-rereview-reads-fixes/decisions.md 2>/dev/null
Exit: 1
Output:
    - `./check.sh` exits 0: ruff, the format check, the full pytest run, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q -n auto tests/test_preflight.py tests/test_findings.py tests/test_skills.py tests/test_modules.py tests/test_board.py` passes, with each test R1–R17 names present and passing.
    - `uv run --quiet --script scripts/sdlc.py drift` reports nothing: neither `defaults/` nor `guide/` is edited.
    - **The person's:** one `/sdlc:ship` by hand on a deep diff with at least two fix rounds. Check three things:
      - The second fresh review's prompt holds only the fix diff and the findings it answers, and the note reads `Fresh review: ran, on the fixes since round 1`.
      - A fix that adds a file outside the diff brings back a full review.
      - After a round that raised only Nits, the question opens `Commit this after review round 2, filing … as nits` and still offers `fix … first` and `edit the message`.

      This is a paid, interactive pass, so it is never a requirement's check.

    89fd30e2fbce65078b4db5944c7883335c315c44bfcd954d1c29d07e3b4195a4  AGENTS.md
    1c8639ee93e4e9f60d9c2cd4c847ba8af2d277c9675df9b154f6125390d1b199  docs/REFERENCE.md
    6085c1a856c1c37fdd295ab1dbb01f7dbf804c68aead960953e4966a7992e2d7  scripts/sdlc.py
    cc91f733f4e7ca777b7039eb7f50460190734beae1814bbed06a26dcf9592d4e  skills/ship/SKILL.md
    814dd8619169fe1a13722d777b1cb39e6a38535793542af8208c5d10e82f6a0f  skills/ship/fresh.md
    6d61498b55655c04cc5a3650c9ecdd6db285d10e55c613b2b17549dc42f5ef4d  tests/test_modules.py
    ed6de63ca63c272eab31763a69f6318a3980db910a4a657872c8fda4da5a00c9  tests/test_ship_marker.py
    07e3673f18873793a51035cff409018e904bf5a01c4ed86d6147d59d9c7339c1  tests/test_ship_rounds.py
    7aacf928545ade4bfd0fddac420c538bf310ede1f0e38059d277fbc99b683bed  tests/test_skills.py

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/251-ship-rereview-reads-fixes && uv run --group dev pytest -q -n auto tests/test_ship_rounds.py tests/test_ship_marker.py 2>&1 | tail -8; grep -n "^def test" tests/test_ship_rounds.py | wc -l; grep -n "R[0-9]*\." .sdlc/work/251-ship-rereview-reads-fixes/spec.md | sed -n 7,20p | cut -c1-260
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ....................................................                     [100%]
    52 passed in 35.18s
          16
    61:7. **R7.** `scope` is `full` in each of these cases, with a `why` naming which:
    69:8. **R8.** `preflight --fixes` writes nothing in the checkout and adds no object to the store. It hashes with `git hash-object` without `-w` and reads blobs with `git cat-file`. With `--shipping`, it marks the step `review`.
    72:9. **R9.** `--fixes` is refused alongside `--question` or `--preview`, as those two already refuse each other, and the question-only flags without `--question` stay refused.
    75:10. **R10.** `_question_head()` winds down when all of the following hold. Its lead is then `Commit this after review round <n>, filing <ids> as nits` (`as a nit` for one), and its options are `yes`, then `fix <ids> first`, then `fix all
    84:11. **R11.** `SHIP_ROUNDS` is a constant, 3. At round 3 or later the head winds down under R10's other conditions, even when that round raised an Important that is no longer `fix` or `open` (dismissed or fixed).
    87:12. **R12.** The head never winds down with a finding `open`, with an Important `fix`, at round 1, or with no rounds at all. In every such case the question is the one today's code words.
    90:13. **R13.** Every head `_question_head()` can return has 2 to 4 options, `yes` first, and only `yes` commits. `fix <ids> first` and `fix all N first` lead back to the question, as `fix all N first` does today.
    93:14. **R14.** `cmd_ship_question()` reads the rounds from the change's marker itself. The skill passes no flag for them, so a skill can't leave a round out.
    96:15. **R15.** The ship skill names the new behaviour.
    105:16. **R16.** `Fresh review: ran, on the fixes since round 2` reads as ran (`findings_fresh()` gives `{"ran": True, "said": …}`), and `ship` stamps a deep diff whose note holds it.
    108:17. **R17.** AGENTS.md's *Updates* paragraph says the ship marker also holds ship's review rounds, and that `findings --shipping` writes the reviewed content's blobs to the object store on a deep diff.

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py preflight 251 --fixes 2>&1 | head -c 600; echo; grep -c "SHIP_ROUNDS\|review round" skills/ship/SKILL.md
Exit: 0
Output:
    {
      "round": 1,
      "scope": "full",
      "why": "no review round is recorded (round 1, a stale one, or no --shipping)",
      "since": null,
      "paths": [],
      "new_paths": [],
      "answers": [],
      "diff": ""
    }

    2

## Run 2

Session: 70a575b7-4b77-4c36-9da4-890d9c5cd542
Task: mend

### Call 1

Command:
    cat .sdlc/work/251-ship-rereview-reads-fixes/build/round-1.gate.md
Exit: 0
Output:
          ❯ agents: sdlc-factory:reviewer-security
          ❯ agents: sdlc-factory:reviewer-test
          ❯ agents: sdlc-factory:reviewer-ui
          ❯ agents: sdlc-factory:reviewer-ux
          ❯ agents: sdlc-factory:spec-writer

        Hosts not read for: skills (7)

        Plugin directory checks for <path-to-clone>/.claude/worktrees/251-ship-rereview-reads-fixes/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed

### Call 2

Command:
    cat .sdlc/work/251-ship-rereview-reads-fixes/intent.md
Exit: 0
Output:
      - `findings.md` is one of the named writes before a WAIT. It decides nothing, it is rewritten each run, and ids are kept across runs.
      - Never a stash (the stash stack is shared across worktrees), so the base of the last review can't be kept that way.
      - `sdlc.py ship --fixed --through` refuses when anything new was raised.
      - Every bash block still needs its exact `allowed-tools` rule.
      - Ship's skill keeps exactly one heading containing WAIT.

    ## Constraints

    - A fix round still runs the gate and still gets a fresh review. Only the review's scope gets narrower. A deep diff never lands with its fresh review silently missing, and the `Fresh review:` note line keeps its meaning.
    - The narrower scope can't let a fix's effect on paths no earlier round read go unreviewed.
    - Ending the loop stays the person's call. The new lead only changes what `yes` recommends. The other options (`fix all N first`, `edit the message`) stay available.
    - Any new record of rounds goes in a write ship already makes before its WAIT (`findings.md`, or the ship marker). It adds no new write.
    - No effect on the factory's landing or on autopilot.

    ## Open questions

    - Should N be 2 or 3, and fixed or a config key? The seed says "2 or 3".
    - Where are the round count and the base of the last review recorded? The diff under review is `git diff HEAD` in an uncommitted worktree, so "what changed since the last review" needs a snapshot taken without a stash and without a commit.
    - How are "the paths a round read" recorded, so the script, not the skill, decides when a full re-review is due?
    - In this mode, do ship's own four passes (correctness, contract, cost, context) also read only the fix diff, or does only the fresh reviewer's input narrow?

### Call 3

Command:
    ls .sdlc/work/251-ship-rereview-reads-fixes; git diff --stat $(git merge-base HEAD main)..HEAD
Exit: 0
Output:
    build
    intent.md
    plan.md
    reviews
    runs
    spec.md

### Call 4

Command:
    cat .sdlc/work/251-ship-rereview-reads-fixes/spec.md; git log --oneline -5; git status --short
Exit: 0
Output:
      - A fix that adds a file outside the diff brings back a full review.
      - After a round that raised only Nits, the question opens `Commit this after review round 2, filing … as nits` and still offers `fix … first` and `edit the message`.

      This is a paid, interactive pass, so it is never a requirement's check.

    4f994f6 Update 2026-12-04-10, 2026-12-04-12, 2026-12-04-13, 2026-12-04-14, 2026-12-04-15, 2026-12-04-16, 2026-12-04-17
    496f0eb Close 246-own-files-and-readable-escalations
    2cadb44 Ship stages only the change's own files, and an escalation always shows its reasons
    933d6b7 Close 248-autopilot-runs-its-own-code
    7886ff8 Autopilot runs the code it began with
     M AGENTS.md
     M docs/REFERENCE.md
     M scripts/sdlc.py
     M skills/ship/SKILL.md
     M skills/ship/fresh.md
     M tests/test_modules.py
     M tests/test_ship_marker.py
     M tests/test_skills.py
    ?? .sdlc/work/251-ship-rereview-reads-fixes/
    ?? tests/test_ship_rounds.py

### Call 5

Command:
    uv run --group dev pytest -q -n auto tests/test_ship_rounds.py tests/test_ship_marker.py tests/test_skills.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 11%]
    ........................................................................ [ 23%]
    ........................................................................ [ 35%]
    ........................................................................ [ 46%]
    ........................................................................ [ 58%]
    ........................................................................ [ 70%]
    ........................................................................ [ 81%]
    ........................................................................ [ 93%]
    .......................................                                  [100%]
    615 passed in 15.20s

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/251-ship-rereview-reads-fixes/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

