# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 12920a56-b419-4475-b2d7-a2393a500127
Task: build

### Call 1

Command:
    ls .sdlc/work/586-register-and-gate-wording && cat .sdlc/work/586-register-and-gate-wording/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **The two refusals in `cmd_inbox_commit()`'s check:** "its change's close removes it" and "its
      change's close retires it", each kept otherwise as it is. Update `tests/test_bugs.py`'s pinned
      strings to match.

    **The prompts.** In each of the eight reviewer prompts and the arbiter's, extend the parenthesis
    once, in the same words everywhere: "(a landing round always runs `check`; a `Scope: bisect`
    attempt in its record is the bisect's, which lands nothing)". Keep the files' shared block
    identical where a test pins it (`tests/test_skills.py`).

    **The record.**

    - The guide edit needs `uv run --quiet --script scripts/sdlc.py record`, run from the change's own
      checkout, so `.sdlc/setup.json` matches what it ships. The gate fails while `sdlc.py drift`
      reports anything.
    - `templates/` is `[review] irreversible`, so the change needs a `- RECOVER:` line. Reverting the
      commit restores the old note, and no host's copy reads it.
    ?? .sdlc/work/586-register-and-gate-wording/
    2412ab47 Update 2026-12-23-21, 2026-12-24-21, 2026-12-24-23, 2026-12-24-26, 2026-12-24-30, 2026-12-25-19, 2026-12-25-26
    df4734b5 Retire 2026-12-23-15
    237a0518 Close 569-builder-lays-out-light-review

### Call 2

Command:
    grep -n "closes a seed" -A4 guide/process.md; grep -n "deletes the entry" templates/inbox.md; grep -n "at ship" skills/idea/SKILL.md; grep -n "at ship" scripts/sdlc.py tests/test_bugs.py; grep -rn "a landing round always runs" plugins/ tests/ | head -30
Exit: 0
Output:
    scripts/sdlc.py:12916:            refusals.append(f"{k} is taken in by {nit_claims[k]}: its change retires it at ship")
    scripts/sdlc.py:12922:                f"{k} is being built{f' by {by}' if by else ''}: its change removes it at ship, "
    scripts/sdlc.py:13150:            # Held entries too: a seed split off at ship is its issue's record from then.
    scripts/sdlc.py:13221:    # worktree, for triage to add the issue to its `closes:` line. One at ship or later is past it.
    scripts/sdlc.py:13745:    """What ship's yes commits, for its WAIT's dialog preview: each finding by id, rank and
    tests/test_bugs.py:383:        "2026-10-04-1 is being built: its change removes it at ship, or /sdlc:drop says why not",
    tests/test_bugs.py:446:        "2026-10-01-1 is taken in by 001-keep-drafts: its change retires it at ship",
    tests/test_bugs.py:447:        "2026-10-02-1 is taken in by 002-trim-logs: its change retires it at ship",
    tests/test_bugs.py:473:        "2026-10-01-1 is being built by 001-keep-drafts: its change removes it at ship, "
    tests/test_bugs.py:475:        "2026-10-02-1 is being built by 001-keep-drafts: its change removes it at ship, "
    tests/test_bugs.py:497:        "2026-10-02-1 is being built by 001-keep-drafts: its change removes it at ship, "
    tests/test_bugs.py:885:> What ship's review found.
    plugins/factory/agents/arbiter.md:31:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    plugins/factory/agents/reviewer-security.md:29:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    plugins/factory/agents/reviewer-behaviour.md:25:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    plugins/factory/agents/reviewer-ui.md:30:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    plugins/factory/agents/reviewer-code.md:37:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    plugins/factory/agents/reviewer-ux.md:28:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    plugins/factory/agents/reviewer-docs.md:30:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    plugins/factory/agents/reviewer-test.md:28:marked `Scope: round` (a landing round always runs `check`). `factory.py`

### Call 3

Command:
    ls plugins/factory/agents/; sed -n 12,20p templates/inbox.md; sed -n 92,118p skills/idea/SKILL.md; sed -n 12905,12928p scripts/sdlc.py; sed -n 24,34p plugins/factory/agents/arbiter.md; grep -rn "landing round always" --include=*.py . | head
Exit: 0
Output:
            elif kind != "nit" and (by or is_building(e)):
                refusals.append(
                    f"{k} is being built{f' by {by}' if by else ''}: its change removes it at ship, "
                    "or /sdlc:drop says why not"
                )
            elif k not in given:
                ask = f"--reason {k}=<word>" if source is None else f"`Retire {k}: <reason>`"
                refusals.append(f"{k} is removed with no reason: give {ask}")
            elif given[k] not in allowed:

    A landing round's change is committed: read the diff its prompt names, from the commit the
    round rebased it onto, never one against the base branch as it is now, which may hold commits
    that landed since and aren't the change's.

    The repo's gate is the script's, not yours. It is the base branch's `[commands] check`, or on a
    build round its `[commands] round_check` when it sets one, a narrower check whose attempt is
    marked `Scope: round` (a landing round always runs `check`). `factory.py`
    ran it on this build before any reviewer, and its record is
    `.sdlc/work/NNN-slug/build/round-N.gate.md` (a landing round's is `build/land-N.gate.md`), green or
    no review would have started. Read it for the gate's result and its test count; never run the

### Call 4

Command:
    git grep -n -e "removes it at ship" -e "retires it at ship" -e "retire at ship" -e "register at ship" -e "commit deletes the entry" -e "deletes the entry its" -e "closes a seed" -e "landing round always runs" -- . ':!.sdlc/work' | grep -v "^tests/test_bugs.py"; git grep -n "landing round always\|Scope: round" tests | head
Exit: 0
Output:
    plugins/factory/agents/reviewer-code.md:37:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    plugins/factory/agents/reviewer-docs.md:30:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    plugins/factory/agents/reviewer-security.md:29:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    plugins/factory/agents/reviewer-test.md:28:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    plugins/factory/agents/reviewer-ui.md:30:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    plugins/factory/agents/reviewer-ux.md:28:marked `Scope: round` (a landing round always runs `check`). `factory.py`
    scripts/sdlc.py:12916:            refusals.append(f"{k} is taken in by {nit_claims[k]}: its change retires it at ship")
    scripts/sdlc.py:12922:                f"{k} is being built{f' by {by}' if by else ''}: its change removes it at ship, "
    skills/idea/SKILL.md:101:  on a `Retire` line of its `entries.md`) is that change's to retire at ship: the script refuses
    skills/idea/SKILL.md:115:the register at ship. With no *Next up* section, no idea or bug is open but those being built, and
    tests/fixtures/evidence-560-behaviour.evidence.md:71:    7:Scope: round
    tests/fixtures/evidence-560-behaviour.evidence.md:74:    104:Scope: round
    tests/fixtures/evidence-560-behaviour.evidence.md:219:    - **Gate:** the gate record `build/round-1.gate.md` shows attempt 1 FAIL and attempt 2 PASS (`Scope: round`, overall `GATE: PASS`). I did not rerun the gate or the suite.
    tests/fixtures/evidence-560-behaviour.md:6:- **Gate:** `build/round-1.gate.md` shows attempt 1 FAIL and attempt 2 PASS (`Scope: round`, overall `GATE: PASS`). I did not rerun the gate or the suite.
    tests/test_factory_gate.py:325:    """321 R7: a round check's attempt has `Scope: round` right after `Command:`, and both
    tests/test_factory_gate.py:334:    assert lines[at + 1] == "Scope: round" and sum(x.startswith("Scope:") for x in lines) == 1
    tests/test_factory_gate.py:468:    `Command:` the remote, `Exit:` its own, `Scope: round`, `Worktree:` and `Changed:` as any round
    tests/test_factory_gate.py:482:    assert lines[at + 1] == "Scope: round" and f"Exit: {exit_code}" in lines, lines
    tests/test_factory_gate.py:2313:    the snapshot takes it as a `Scope: round` attempt with the remote's command and `Changed:`."""
    tests/test_modules.py:2739:    "GATE: PASS\n\n## Attempt 1\n\nVerdict: PASS\nCommand: ./round-check.sh\nScope: round\n"

### Call 5

Command:
    git grep -n "gate is the script's\|round_check\b.*agents\|SHARED\|shared block" tests | head; git grep -n "Scope: bisect" -- plugins scripts docs | head
Exit: 0
Output:
    tests/test_factory_agent.py:713:    """140 R9: every reviewer and the arbiter is told the gate is the script's, where its record
    tests/test_modules.py:108:# `upstream.py` read too, stay in `sdlc.py` (`SHARED_UPDATE_NAMES`).
    tests/test_modules.py:114:SHARED_UPDATE_NAMES = {
    tests/test_modules.py:633:    left = SHARED_UPDATE_NAMES - _defined(_tree(SDLC_PY))
    tests/test_modules.py:635:    taken = SHARED_UPDATE_NAMES & _defined(_tree(UPDATES_PY))
    tests/test_modules.py:1544:SHARED_CHILDREN = {"_run_check", "_claude", "cmd_command_run"}
    tests/test_modules.py:1545:UNSHARED_CHILDREN = {"_run_setup", "_serve", "shots"}
    tests/test_modules.py:1546:HOST_CHILDREN = SHARED_CHILDREN | UNSHARED_CHILDREN
    tests/test_modules.py:1614:    shared = sorted(f for f in SHARED_CHILDREN if set(shares[f]) != {1})
    tests/test_modules.py:1615:    unshared = sorted(f for f in UNSHARED_CHILDREN if set(shares[f]) != {0})
    docs/REFERENCE.md:817:`Scope: bisect`. It is your contract to run what failed there, or all of `check` when it can't
    plugins/factory/README.md:421:  (`SDLC_RED_GATE`) and the red attempt (`SDLC_RED_ATTEMPT`), its attempt `Scope: bisect` with a
    plugins/factory/scripts/factory.py:533:# from the change folders: the line after `Scope: bisect`.
    plugins/factory/scripts/factory.py:7665:    the tip's red record in `BISECT_ENV`, its attempt `Scope: bisect` with a `Bisects:` line
    plugins/factory/skills/land/SKILL.md:303:  (`commands.bisect_remote` first, `Scope: bisect`), whose pass lands nothing. A change alone on the

### Call 6

Command:
    sed -n 705,750p tests/test_factory_agent.py
Exit: 0
Output:
    @pytest.mark.portable
    @pytest.mark.parametrize("case", OPENING_CASES, ids=[c["name"] for c in OPENING_CASES])
    def test_opening_reads_the_answer_line(case) -> None:
        """140 R6: the first line when it matches; else the first matching line when every matching
        line names the same answer; else none. `board.py` and `sdlc.py` pin their copies to this
        same table."""
        regex = {
            "verdict": factory.run_records.VERDICT_RE,
            "decision": factory.run_records.DECISION_RE,
        }[case["kind"]]
        found = factory.run_records.opening(case["lines"], regex)
        got = [found[0], found[1].group(1)] if found else None
        assert got == case["answer"]


    def test_a_verdict_after_prose_is_read(tmp_path, capsys) -> None:
        """140 R6: `preamble()`'s cases as they stood, each read as its answer where it stands, the
        prose kept in the file, with no mend; a reply with no verdict is still a stop, mended (301)."""

### Call 7

Command:
    sed -n 375,500p tests/test_bugs.py | grep -n "def test\|at ship"
Exit: 0
Output:
    9:        "2026-10-04-1 is being built: its change removes it at ship, or /sdlc:drop says why not",
    57:def test_inbox_commit_never_retires_a_nit_an_open_change_takes_in(
    72:        "2026-10-01-1 is taken in by 001-keep-drafts: its change retires it at ship",
    73:        "2026-10-02-1 is taken in by 002-trim-logs: its change retires it at ship",
    82:def test_inbox_commit_never_retires_what_an_open_change_builds_or_fixes(
    99:        "2026-10-01-1 is being built by 001-keep-drafts: its change removes it at ship, "
    101:        "2026-10-02-1 is being built by 001-keep-drafts: its change removes it at ship, "
    107:def test_inbox_commit_never_retires_a_seed_named_second_on_an_open_change(
    123:        "2026-10-02-1 is being built by 001-keep-drafts: its change removes it at ship, "

### Call 8

Command:
    sed -n 360,385p tests/test_bugs.py | grep -n "def test"; sed -n 470,500p tests/test_bugs.py
Exit: 0
Output:
    def test_inbox_commit_never_retires_a_seed_named_second_on_an_open_change(
        tmp_path: Path, capsys, form
    ) -> None:
        """062 R6: a change that takes a theme's seeds holds every one, not just the first."""
        root = _repo(tmp_path, _idea("2026-10-01-1", "One"), _idea("2026-10-02-1", "Two"))
        folder = root / ".sdlc" / "work" / "001-keep-drafts"
        folder.mkdir()
        (folder / "intent.md").write_text(
            FIXING.format(fixes="").replace("idea:\n", "idea: [2026-10-01-1, 2026-10-02-1]\n"),
            encoding="utf-8",
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "open 001")
        _inbox(root, _idea("2026-10-01-1", "One"))
        code, out = record(sdlc, form, root, capsys, "2026-10-02-1=declined")
        assert code == 1 and out["refusals"] == [
            "2026-10-02-1 is being built by 001-keep-drafts: its change removes it at ship, "
            "or /sdlc:drop says why not",
        ]
        assert _git(root, "log", "-1", "--format=%s") == "open 001"

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p=Path("tests/test_bugs.py"); t=p.read_text()
    n1=t.count("its change removes it at ship"); n2=t.count("its change retires it at ship")
    t=t.replace("its change removes it at ship","its change's close removes it").replace("its change retires it at ship","its change's close retires it")
    p.write_text(t); print(n1,n2)
    EOF
    uv run --group dev pytest -q tests/test_bugs.py -k "retires_by_the_entry_s_kind or never_retires" -p no:xdist 2>&1 | tail -5
Exit: 0
Output:
    4 2
    FAILED tests/test_bugs.py::test_inbox_commit_never_retires_what_an_open_change_builds_or_fixes[hand]
    FAILED tests/test_bugs.py::test_inbox_commit_never_retires_what_an_open_change_builds_or_fixes[from]
    FAILED tests/test_bugs.py::test_inbox_commit_never_retires_a_seed_named_second_on_an_open_change[hand]
    FAILED tests/test_bugs.py::test_inbox_commit_never_retires_a_seed_named_second_on_an_open_change[from]
    8 failed, 107 deselected in 1.14s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_bugs.py -k "retires_by_the_entry_s_kind or never_retires" -p no:xdist 2>&1 | tail -2
Exit: 0
Output:
    ........                                                                 [100%]
    8 passed, 107 deselected in 2.72s

### Call 11

Command:
    sed -n 30,50p guide/process.md
Exit: 0
Output:
    | Stage | What it is here | Artifact |
    |---|---|---|
    | **1 Plan** | Capture why a change is worth making, in your own words | `intent.md` |
    | **2 Design** | Requirements and design, inside the invariants in the policy doc | `spec.md` (Tier 2) |
    | **3 Build** | Claude Code plan mode, then implementation | `plan.md` (Tier 2) |
    | **4 Test** | The gate, and the slow gate when the diff calls for it | <the commands> |
    | **5 Ship** | A reviewed commit | the commit |
    | **6 Maintain** | `/sdlc:health` runs the scans and tiers what they find | a new `intent.md` |

    `.sdlc/work/inbox.md` sits *before* Stage 1: where change requests arrive, explicitly not a backlog.
    Promoting a seed into committed work is what `/sdlc:intent` does. When `/sdlc:ship` closes a seed,
    `sdlc.py ship` deletes the entry its `idea:` names and stages it with the rest of the change, so
    `inbox.md` holds only what is open; history keeps the rest.

    ```
    .sdlc/work/inbox.md ──/sdlc:intent──▶ intent.md ──/sdlc:spec──▶ spec.md ──plan mode──▶ plan.md
       ▲                                                                                │
       │                                                                           implement
       └──────────────  /sdlc:health  ◀────── maintain ──  /sdlc:ship ────────────┘
                     (Stage 6 tiers findings; response tier 3 writes a new intent)

### Call 12

Command:
    for f in plugins/factory/agents/arbiter.md plugins/factory/agents/reviewer-*.md; do sed -n "$(grep -n 'a landing round always runs' $f | cut -d: -f1),+1p" $f; done
Exit: 0
Output:
    marked `Scope: round` (a landing round always runs `check`). `factory.py`
    ran it on this build before any reviewer, and its record is
    marked `Scope: round` (a landing round always runs `check`). `factory.py`
    ran it on this build before any reviewer, and its record is
    marked `Scope: round` (a landing round always runs `check`). `factory.py`
    ran it on this build before any reviewer, and its record is
    marked `Scope: round` (a landing round always runs `check`). `factory.py`
    ran it on this build before any reviewer, and its record is
    marked `Scope: round` (a landing round always runs `check`). `factory.py`
    ran it on this build before any reviewer, and its record is
    marked `Scope: round` (a landing round always runs `check`). `factory.py`
    ran it on this build before any reviewer, and its record is
    marked `Scope: round` (a landing round always runs `check`). `factory.py`
    ran it on this build before any reviewer, and its record is
    marked `Scope: round` (a landing round always runs `check`). `factory.py`
    ran it on this build before any reviewer, and its record is

### Call 13

Command:
    python3 - <<'EOF'
    from pathlib import Path
    old = "marked `Scope: round` (a landing round always runs `check`). `factory.py`\n"
    new = ("marked `Scope: round` (a landing round always runs `check`; a `Scope: bisect` attempt in its\n"
           "record is the bisect's, which lands nothing). `factory.py`\n")
    fs = [Path("plugins/factory/agents/arbiter.md"), *sorted(Path("plugins/factory/agents").glob("reviewer-*.md"))]
    for p in fs:
        t = p.read_text(encoding="utf-8"); assert t.count(old) == 1, p
        p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    print(len(fs))
    EOF
    sed -n 112,119p skills/idea/SKILL.md; sed -n 14,20p templates/inbox.md; git diff --stat
Exit: 0
Output:
    > lines to put forward what's next. `/sdlc:intent` promotes a seed into a change, whose type
    > (`feature`, `fix`, `refactor`, `docs`, `chore`…, listed in the process doc) its kind suggests;
    > the open change's `idea:` line marks the seed taken, with no edit here, and that change's close
    > removes the entry, in its `Close` commit, and history keeps it. An idea tagged `[building]`,
    > which older versions wrote, reads as taken too. A `[seed]` tag, from before ideas had their
    > own, reads as `[idea]`.
     guide/process.md                             |  7 ++++---
     plugins/factory/agents/arbiter.md            |  3 ++-
     plugins/factory/agents/reviewer-behaviour.md |  3 ++-
     plugins/factory/agents/reviewer-code.md      |  3 ++-
     plugins/factory/agents/reviewer-docs.md      |  3 ++-
     plugins/factory/agents/reviewer-security.md  |  3 ++-
     plugins/factory/agents/reviewer-test.md      |  3 ++-
     plugins/factory/agents/reviewer-ui.md        |  3 ++-
     plugins/factory/agents/reviewer-ux.md        |  3 ++-
     scripts/sdlc.py                              |  4 ++--
     skills/idea/SKILL.md                         | 18 +++++++++---------
     templates/inbox.md                           |  7 ++++---
     tests/test_bugs.py                           | 12 ++++++------
     13 files changed, 41 insertions(+), 31 deletions(-)

### Call 14

Command:
    uv run --quiet --script scripts/sdlc.py record; echo "exit $?"; uv run --quiet --script scripts/sdlc.py drift; echo "exit $?"; git status --short
Exit: 0
Output:
          }
        }
      }
    }
    exit 0
     M .sdlc/setup.json
     M guide/process.md
     M plugins/factory/agents/arbiter.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/agents/reviewer-code.md
     M plugins/factory/agents/reviewer-docs.md
     M plugins/factory/agents/reviewer-security.md
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/agents/reviewer-ui.md
     M plugins/factory/agents/reviewer-ux.md
     M scripts/sdlc.py
     M skills/idea/SKILL.md
     M templates/inbox.md
     M tests/test_bugs.py
    ?? .sdlc/work/586-register-and-gate-wording/

### Call 15

Command:
    uv run --quiet --script scripts/sdlc.py accept --help 2>&1 | head -15
Exit: 0
Output:
    usage: sdlc.py accept [-h] [--shipping] [--base BASE] id

    positional arguments:
      id           the 3-digit id, e.g. 025

    options:
      -h, --help   show this help message and exit
      --shipping   a step of /sdlc:ship: mark the change as being shipped, for the
                   board
      --base BASE  the commit the change's own work sits on, given to the checks
                   as SDLC_BASE; an ancestor of HEAD, else refused (default: the
                   merge base)

### Call 16

Command:
    uv run --quiet --script scripts/sdlc.py accept 586
Exit: 0
Output:
        },
        {
          "name": "Every reviewer and the arbiter name a bisect attempt as the bisect's",
          "command": "n=0; for f in plugins/factory/agents/arbiter.md plugins/factory/agents/reviewer-*.md; do tr -s '[:space:]' ' ' < \"$f\" | grep -qF \"(a landing round always runs \\`check\\`; a \\`Scope: bisect\\` attempt in its record is
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "2412ab4795f23be966c705ad26cb42026671b1f5",
      "problems": [],
      "warnings": []
    }

### Call 17

Command:
    uv run --quiet --script scripts/sdlc.py accept 586 | grep -E '"(name|exit|passed)"'
Exit: 0
Output:
          "name": "Close, not ship, takes a seed out of the register in the docs",
          "exit": 0,
          "passed": true,
          "name": "Every reviewer and the arbiter name a bisect attempt as the bisect's",
          "exit": 1,
          "passed": false,
      "passed": false,

### Call 18

Command:
    uv run --quiet --script scripts/sdlc.py accept 586 | grep -E '"(name|exit|passed)"'
Exit: 0
Output:
          "name": "Close, not ship, takes a seed out of the register in the docs",
          "exit": 1,
          "passed": false,
          "name": "Every reviewer and the arbiter name a bisect attempt as the bisect's",
          "exit": 0,
          "passed": true,
      "passed": false,

### Call 19

Command:
    uv run --quiet --script scripts/sdlc.py accept 586 | grep -E '"passed"'; git grep -n -e "at ship" -e "commit deletes the entry" -- guide templates skills/idea plugins/factory/agents README.md docs | grep -i "register\|entry\|seed\|retire\|removes"
Exit: 0
Output:
          "passed": true,
          "passed": true,
      "passed": true,
    docs/REFERENCE.md:979:- **`close`**, the same at ship's bar, and each entry the change's `entries.md` holds, only before
    docs/REFERENCE.md:1199:change retires at ship. An entry an open change builds or fixes (its `idea:` or `fixes:` line) is
    guide/process.md:378:A bug is something that shipped and is broken, with a way to see it: a `[bug]` entry in

### Call 20

Command:
    sed -n 1194,1204p docs/REFERENCE.md; git grep -n "removes it at\|retires it at\|retire it at\|out of the register at\|at ship[,.]" -- docs README.md plugins/factory/README.md skills plugins/factory/skills | head
Exit: 0
Output:
    from it, each with its own id, behind one approval. A retired bug's `Sdlc-Retired:` trailer says
    why. `/sdlc:idea` files, edits or retires an idea the same way, its reasons `duplicate`,
    `superseded` or `declined`, written as a `Reason <id>:` line. `/sdlc:idea` also retires a nit, as
    `duplicate`, `stale` or `wontfix`, written as a `Reason <id>:` line, but never one an open change
    takes in (by id on its `Nits taken in:` line, or on a `Retire` line of its `entries.md`), which its
    change retires at ship. An entry an open change builds or fixes (its `idea:` or `fixes:` line) is
    never retired this way.
    `sdlc.py bugs` lists them (`--touching <path>…` to narrow), and `--introduced <path>…` names the
    closed change that last touched each path, a candidate for `Introduced by:` and never written
    without a person's word. `vet` reports a bug with no id, a severity outside the words, or an
    `Introduced by:` that names no change, and `status` prints a `■ Bugs` line. A change that fixes one
    docs/REFERENCE.md:412:you approved it at ship.
    docs/REFERENCE.md:977:  `plan.md` once its stage owes one (from `build`), and always at ship, written, but while the
    docs/REFERENCE.md:1199:change retires at ship. An entry an open change builds or fixes (its `idea:` or `fixes:` line) is
    docs/REFERENCE.md:2217:checkout. Each change settles an `impact:` at ship, as seen by someone holding the previous
    docs/REFERENCE.md:2686:change, reviewed at ship. A test a newer one repeats, or one that passes for the wrong reason, is
    skills/release/SKILL.md:3:description: Cut a release from the changes closed since the last one — list them from git history with the impact each recorded at ship, propose the version they add up to, and after one approval bump the version
    skills/release/SKILL.md:202:  settled at ship, with the diff in front of someone.

### Call 21

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_bugs.py tests/test_factory_agent.py::test_no_reviewer_runs_the_gate_or_waits_in_the_background tests/test_skills.py tests/test_defaults.py 2>&1 | tail -2
Exit: 0
Output:
    .........................                                                [100%]
    889 passed in 37.87s

### Call 22

Command:
    git grep -n "RECOVER:" -- docs/REFERENCE.md plugins/factory/README.md plugins/factory/agents/builder.md | head -5
Exit: 0
Output:
    (Bash completed with no output)

### Call 23

Command:
    git grep -n "RECOVER" -- docs plugins/factory/README.md scripts/sdlc.py | head -5
Exit: 0
Output:
    (Bash completed with no output)

### Call 24

Command:
    git grep -n -i "recover" -- .sdlc/REVIEW.md guide/review.md | head -5
Exit: 0
Output:
    .sdlc/REVIEW.md:71:  reply (the evidence check's citations, an approver's `- RECOVER:` and `- ESCALATED:` lines, a
    guide/review.md:58:- **recovery**: how to undo what a revert can't. Ship: `How to recover:`. Factory: the approver's

### Call 25

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 586 2>&1 | tail -15
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/586-register-and-gate-wording/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 26

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 586 > /tmp/586-check.log 2>&1; echo "exit $?"; grep -E "passed|failed|error" /tmp/586-check.log | head -5
Exit: 0
Output:
    exit 0
    Remote gate passed: run 51884387011
    ✔ Validation passed
    ✔ Validation passed

### Call 27

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_bugs.py tests/test_factory_agent.py::test_no_reviewer_runs_the_gate_or_waits_in_the_background tests/test_skills.py tests/test_defaults.py
Exit: 0
Output:
    ........................................................................ [  8%]
    ........................................................................ [ 16%]
    ........................................................................ [ 24%]
    ........................................................................ [ 32%]
    ........................................................................ [ 40%]
    ........................................................................ [ 48%]
    ........................................................................ [ 56%]
    ........................................................................ [ 64%]
    ........................................................................ [ 72%]
    ........................................................................ [ 80%]
    ........................................................................ [ 89%]
    ........................................................................ [ 97%]
    .........................                                                [100%]
    889 passed in 37.07s

### Call 28

Command:
    uv run --quiet --script scripts/sdlc.py accept 586 > /dev/null
Exit: 0
Output:
    (Bash completed with no output)

### Call 29

Command:
    uv run --quiet --script scripts/sdlc.py drift > /dev/null
Exit: 0
Output:
    (Bash completed with no output)

### Call 30

Command:
    ! git grep -n -e "removes it at ship" -e "retires it at ship" -e "retire at ship" -e "change retires at ship" -e "commit deletes the entry" -- guide templates skills scripts docs README.md plugins tests
Exit: 0
Output:
    (Bash completed with no output)

## Run 2

Session: 12920a56-b419-4475-b2d7-a2393a500127
Task: mend
Replaced: d800a489f0469a09

### Call 1

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets",
              "## Horizon"
            ],
            "own": [
              "## Principles",
              "## Principles > - **The saddle, not the steering.**",
              "## Principles > - **Facts and tools over instructions.**",
              "## Principles > - **Claude Code's own first.**",
              "## Principles > - **Delete before adding.**"
            ]
          }
        }
      }
    }

### Call 2

Command:
    uv run --quiet --script scripts/sdlc.py accept 586
Exit: 0
Output:
        },
        {
          "name": "Every reviewer and the arbiter name a bisect attempt as the bisect's",
          "command": "n=0; for f in plugins/factory/agents/arbiter.md plugins/factory/agents/reviewer-*.md; do tr -s '[:space:]' ' ' < \"$f\" | grep -qF \"(a landing round always runs \\`check\\`; a \\`Scope: bisect\\` attempt in its record is
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "2412ab4795f23be966c705ad26cb42026671b1f5",
      "problems": [],
      "warnings": []
    }

