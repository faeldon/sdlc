# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bedb4e6f-c2bf-43c3-a507-ba2dc41c232e
Task: land-review

### Call 1

Command:
    ls .sdlc/work/518-ready-wait-has-a-cause .sdlc/work/518-ready-wait-has-a-cause/build .sdlc/work/518-ready-wait-has-a-cause/reviews/*; git diff 0081dac73d78274311ad44503fa2dad970256751...HEAD --stat; git log --oneline 0081dac73d78274311ad44503fa2dad970256751..HEAD; echo $SDLC_CPUS
Exit: 0
Output:
     .../518-ready-wait-has-a-cause/runs/spec-draft.md  |  124 ++
     .../runs/spec-questions.md                         |   16 +
     .../runs/spec-writer.sessions                      |    1 +
     .sdlc/work/518-ready-wait-has-a-cause/runs/step.md |    6 +
     .sdlc/work/518-ready-wait-has-a-cause/spec.md      |  124 ++
     docs/REFERENCE.md                                  |   26 +-
     plugins/factory/README.md                          |    9 +-
     plugins/factory/scripts/factory.py                 |    7 +-
     scripts/closing.py                                 |   63 +-
     scripts/metrics.py                                 |   41 +-
     scripts/retro.py                                   |    9 +-
     scripts/run_records.py                             |   14 +-
     tests/test_archive.py                              |  102 +-
     tests/test_factory_loop.py                         |   28 +
     tests/test_metrics.py                              |  126 +-
     tests/test_modules.py                              |    2 +
     tests/test_retro.py                                |   36 +
     50 files changed, 3149 insertions(+), 48 deletions(-)
    6b4b74e2 A ready change's wait before its landing starts gets a timed cause of its own
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/518-ready-wait-has-a-cause/.sdlc/work/518-ready-wait-has-a-cause && cat intent.md spec.md checks.md decision.md build/land-1.gate.md reviews/round-1/behaviour.md findings.md
Exit: 0
Output:
    The causes that are timed (`READY_CAUSES`: `checks`, `asked`, `train`, `pool`, `memory`, `gate`,
    `slot`) say what the factory was doing. `rest` says only that it was doing none of them. So the
    retrospective can't tell whether the change sat ready because:

    - the person chose not to land it yet, or wasn't there;
    - it was held behind another change, by a hold (`runs/held.md`), a `depends_on:`, or a train it
      had to follow;
    - the factory never told anyone it was ready.

    Only the last two are the factory's to shorten. `closing.py`'s `_ready_split()` reads every record
    it has for the timed causes, but none of the records that would split `rest`.

    ## Outcome

    - `ready_wait` is split by at least one more timed cause, read from records the change or the git
      common dir already holds or that the factory starts writing, so that most of today's `rest`
      falls under a cause that says whose wait it was: the person's or the factory's.
    ...
    </persisted-output>

### Call 3

Command:
    git diff 0081dac73d78274311ad44503fa2dad970256751...HEAD -- scripts plugins docs tests
Exit: 0
Output:
     answer), `wait_train` (any landing train under way, from the train log in the git common dir,
     `sdlc-factory-trains.jsonl`), `wait_pool` and `wait_memory` (a factory step waiting for the
     machine's slots, or for cores when admitted by measured fit, or for memory, from its `runs/machine-waits.jsonl`), `wait_gate` (the hand gate
    -running, its `Seconds:` lines), `wait_slot` (the hand gate's wait for a slot, its `Waited:` lines)
    -and `wait_rest`, the minutes the others leave, so they add up to `ready_wait`. A moment two of the timed ones share counts
    -once, for the first in that order. A change built by hand, or one with no events, gets none of
    -them, since its rest would hide your time; a `Close` commit without them is unsplit, never a wait
    -of 0. The retrospective gives each cause's share of `ready_wait` over the changes whose line
    -carries the fields every split has had, `wait_checks`, `wait_asked`, `wait_train`, `wait_slot` and
    -`wait_rest` (`process.lead.ready_causes`); `wait_gate` came
    -later, and `wait_pool` and `wait_memory` later still, so each of their shares is taken only over
    -the lines that carry it, with its own count.
    +running, its `Seconds:` lines), `wait_slot` (the hand gate's wait for a slot, its `Waited:` lines),
    +`wait_depends` (a change on its `depends_on:` line not yet closed, from ready to that change's
    +`Close` commit on the base branch; 0 with no `depends_on:`, and nothing for one with no `Close`
    +commit, which was dropped), `wait_handed` (handed back, `factory.py stage <NNN> test`, and no
    +landing started, from the latest handback row in its `runs/ready-waits.jsonl` before the landing;
    +left out when there is none, as for a change built by an older factory) and `wait_rest`, the
    ...
    </persisted-output>

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/518-ready-wait-has-a-cause && git diff 0081dac73d78274311ad44503fa2dad970256751...HEAD -- scripts plugins
Exit: 0
Output:
    +    `cause`; a row without both times, or out of order, is passed over, as a handback row is
    +    (`handbacks()`, its reader)."""
         out: dict[str, list[tuple[datetime, datetime]]] = {}
         for row in _json_rows(text):
             since, until = _run_time(row.get("since")), _run_time(row.get("until"))
    @@ -2560,6 +2564,14 @@ def ready_waits(text: str) -> dict[str, list[tuple[datetime, datetime]]]:
         return out


    +def handbacks(text: str) -> list[datetime]:
    +    """When each handback row in `runs/ready-waits.jsonl`'s `text` says the change was handed
    +    back (`HANDBACK`, 518), in the file's order; a row with another `mark`, or no readable `at`,
    +    is passed over."""
    +    rows = (r for r in _json_rows(text) if r.get("mark") == HANDBACK)
    +    return [t for t in (_run_time(r.get("at")) for r in rows) if t]
    +
    +
     # The tasks whose run starts only on an answer (343): a blocking decision answered, a direction
     # given, a reask's yes (`factory.py`'s `TASKS`, which `test_answer_tasks_are_the_factorys` pins).
     # Core's own grouping of the factory's names, so no copy of a value `factory.py` holds.

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/518-ready-wait-has-a-cause && git diff 0081dac73d78274311ad44503fa2dad970256751...HEAD -- tests
Exit: 0
Output:
    +    assert causes["checks"] == {"share": 0.15, "changes": 3}, causes
    +    assert list(causes)[-3:] == ["depends", "handed", "rest"], causes
    +    template = (ROOT / "templates" / "retro.md").read_text(encoding="utf-8")
    +    text = sdlc.retro.render_report(template, {"process": _views(changes)})
    +    assert (
    +        "a change it depends on 17% (of 2), handed back, no landing started 50% (of 1), the rest "
    +        "39%." in text
    +    ), text
    +    older = _views(changes[:1])["lead"]["ready_causes"]
    +    assert "depends" not in older and "handed" not in older, older
    +    text = sdlc.retro.render_report(template, {"process": _views(changes[:1])})
    +    assert (
    +        "Ready and waiting by cause (of 1): its checks 17%, the person asked 33%, a train 0%, "
    +        "a gate slot 8%, the rest 42%." in text
    +    ), text
    +
    +
     # 343: a factory change's idle by cause, two lines with all five fields, one with none, one with
     # a part of them.
     IDLED = [

### Call 6

Command:
    uv run --group dev pytest -q tests/test_metrics.py tests/test_archive.py tests/test_retro.py tests/test_factory_loop.py tests/test_modules.py -k "late or handback or handed or depend or ready_wait or ready_split or ready_causes or machine_waits or splits or split_without or wait_and_idle or from_before_the_times or stage_edits or run_records or record"
Exit: 0
Output:
    ........................................................................ [ 55%]
    .........................................................                [100%]
    129 passed, 1145 deselected in 54.77s

### Call 7

Command:
    grep -rn "READY_CAUSES\|ready_split(\|_lead_line(\|READY_WAITS" scripts plugins/factory/scripts
Exit: 0
Output:
    scripts/closing.py:700:    close (`_lead_line()`), shown in its report and never turned into a trailer line."""
    scripts/closing.py:744:            lead, missing = _lead_line(main, branch, folder, text, way == "factory", events,
    scripts/metrics.py:140:    ready_split(ready, end, timed, slot, gate=0)  -> dict      `ready_wait`'s seconds by cause
    scripts/metrics.py:154:`READY_CAUSES`), as fields right after it: `wait_checks` (its acceptance checks run before
    scripts/metrics.py:1984:READY_CAUSES = (
    scripts/metrics.py:2027:def ready_split(
    scripts/metrics.py:2034:    """`ready_wait`, `ready` to `end`, in seconds by cause (`READY_CAUSES`): each of `timed`'s
    scripts/metrics.py:2041:    out = dict.fromkeys((c for c in READY_CAUSES if c not in READY_LATE or c in late), 0.0)
    scripts/metrics.py:2110:    359); with `ready_split()`'s `split` and a `ready_wait`, its `wait_<cause>` fields follow
    scripts/metrics.py:2116:        ("ready_wait", split, "wait_", READY_CAUSES),
    scripts/run_records.py:325:READY_WAITS = Path("runs") / "ready-waits.jsonl"
    scripts/run_records.py:326:# The word of the row `factory.py stage <NNN> test` appends to `READY_WAITS` each time it hands a
    scripts/run_records.py:2556:    """`runs/ready-waits.jsonl`'s rows (`READY_WAITS`, `precheck`'s) as `since` to `until` by
    scripts/retro.py:2065:# What a ready change waited on (`metrics.READY_CAUSES`, 308, 343, 518), as the report names
    scripts/retro.py:2115:    `ready_causes`, each of `metrics.READY_CAUSES`' share of `ready_wait` over the changes whose
    scripts/retro.py:2153:        _cause_shares(split, "ready_wait", "wait_", sdlc.metrics.READY_CAUSES)
    plugins/factory/scripts/landing.py:2272:    (`run_records.READY_WAITS`, the `checks` cause close splits `ready_wait` by). Otherwise run
    plugins/factory/scripts/landing.py:2328:    (folder / factory.run_records.READY_WAITS).parent.mkdir(parents=True, exist_ok=True)
    plugins/factory/scripts/landing.py:2329:    with (folder / factory.run_records.READY_WAITS).open("a", encoding="utf-8", newline="\n") as f:
    plugins/factory/scripts/factory.py:6983:        waits = folder / run_records.READY_WAITS

### Call 8

Command:
    grep -n "wait_depends\|wait_handed" scripts/metrics.py docs/REFERENCE.md
Exit: 0
Output:
    scripts/metrics.py:158:`Seconds:`, from 343), `wait_slot` (the hand gate's slot wait), `wait_depends` (a `depends_on:`
    scripts/metrics.py:159:change not yet closed, to its `Close` commit, from 518) and `wait_handed` (since the latest
    scripts/metrics.py:165:`wait_pool` and `wait_memory`, and one from before 518 neither `wait_depends` nor `wait_handed`,
    docs/REFERENCE.md:2748:`wait_depends` (a change on its `depends_on:` line not yet closed, from ready to that change's
    docs/REFERENCE.md:2750:commit, which was dropped), `wait_handed` (handed back, `factory.py stage <NNN> test`, and no
    docs/REFERENCE.md:2754:counts once, for the first in that order; `wait_depends` and `wait_handed` take only what the
    docs/REFERENCE.md:2762:and `wait_depends` and `wait_handed` last, so a line from before them has neither, and each of

### Call 9

Command:
    grep -n "handback" plugins/factory/README.md
Exit: 0
Output:
    767:| `handback` | `build` | `factory.py stage <NNN> test`, which the supervisor or autopilot runs once the decision is in | the next step taken: the loop names it until it runs |
    773:out is `/sdlc:ship <NNN>`, which reviews the change afresh. Never `handback` or `done` on it.
    869:  handback, while an ESCALATE goes back to build instead, with `/sdlc-factory:build NNN`. An
    1192:                                handback row, {"mark": "handback", "at": <stamp>}, each time
    1591:`precheck`, `handback`, `done` or `stop`, each a row of *The loop's states*); a busy host's park,
    1727:  `precheck` rows and its handback row, which close reads from the branch for `wait_handed`
    1728:  (`run_records.handbacks()`, 518), and, for the hand gate, the base branch's

### Call 10

Command:
    git status --short; git log -1 --format='%h %s'
Exit: 0
Output:
     M .sdlc/work/518-ready-wait-has-a-cause/build/land-accept.md
     M .sdlc/work/518-ready-wait-has-a-cause/runs/land-step.md
     M .sdlc/work/518-ready-wait-has-a-cause/runs/land-times.jsonl
     M .sdlc/work/518-ready-wait-has-a-cause/runs/machine-use.jsonl
     M .sdlc/work/518-ready-wait-has-a-cause/runs/reviewer-behaviour.sessions
     M .sdlc/work/518-ready-wait-has-a-cause/runs/session-start.jsonl
    ?? .sdlc/work/518-ready-wait-has-a-cause/build/land-1.gate.md
    6b4b74e2 A ready change's wait before its landing starts gets a timed cause of its own

