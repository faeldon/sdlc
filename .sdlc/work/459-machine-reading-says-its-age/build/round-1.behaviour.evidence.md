# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2c4c40dd-e861-4c0b-af14-8d38fd2ae50a
Task: review

### Call 1

Command:
    cd .sdlc/work/459-machine-reading-says-its-age && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; git log --oneline -5; git diff --stat $(git merge-base HEAD main 2>/dev/null || echo HEAD~1) HEAD
Exit: 0
Output:
    - What staleness bound fits: a few minutes, or tied to how often a step takes a reading
      (`SLOT_GRACE_POLL`, `MEMORY_POLL`)?

    ## Approach

    In `machineLine()`, compute the reading's age from `r.at` against `state.json`'s own served-at
    time (add it to the state if it isn't there), and append ` · <dur(age)> ago` to the `mem` label
    (and to the `cpu` span's text when shown). Add `MACHINE_STALE_SECONDS` (a commented constant,
    about 5 minutes unless the bound question says otherwise); past it, give both spans a `stale`
    class drawn in the muted text colour, say `mem stale · <age> ago` / `cpu stale · <age> ago`
    rather than `ok` or the over colour, and drop the CPU bar. In `sdlc.py`'s `status`, append the
    same age to the `■ Machine` line's `cpu` part. Extend `dur()` with days past 48 hours. Tests: the
    board's existing Machine-strip tests get a fresh and a stale fixture reading; `status`'s Machine
    line gets the age; `dur()` at 59s, 59m, 47h and 49h.
    b587fb9b File 2026-12-19-17
    7ab5f3ff Close 456-answers-built-before-landing
    6b74a86a Answers are built before landing, and the landing never edits code
    d09130b2 File 2026-12-19-16
    62126edb File 2026-12-19-15

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/459-machine-reading-says-its-age && cat .sdlc/work/459-machine-reading-says-its-age/build/round-1.md | head -60; cat .sdlc/work/459-machine-reading-says-its-age/build/round-1.gate.md | head -20; git diff --stat HEAD~0 ; git status --short | head; git log --oneline -3; B=$(git merge-base HEAD $(git rev-parse --abbrev-ref origin/HEAD 2>/dev/null || echo main)); git diff $B --stat
Exit: 0
Output:
     tests/test_board.py        | 99 +++++++++++++++++++++++++++++-----------------
     tests/test_gate_queue.py   | 15 ++++---
     6 files changed, 107 insertions(+), 54 deletions(-)
     M docs/REFERENCE.md
     M plugins/factory/MACHINE.md
     M scripts/board.html
     M scripts/sdlc.py
     M tests/test_board.py
     M tests/test_gate_queue.py
    ?? .sdlc/work/459-machine-reading-says-its-age/
    b587fb9b File 2026-12-19-17
    7ab5f3ff Close 456-answers-built-before-landing
    6b74a86a Answers are built before landing, and the landing never edits code
     docs/REFERENCE.md          |  4 +-
     plugins/factory/MACHINE.md |  5 +++
     scripts/board.html         | 33 +++++++++++-----
     scripts/sdlc.py            |  5 ++-
     tests/test_board.py        | 99 +++++++++++++++++++++++++++++-----------------
     tests/test_gate_queue.py   | 15 ++++---
     6 files changed, 107 insertions(+), 54 deletions(-)

### Call 3

Command:
    git diff scripts/sdlc.py scripts/board.html
Exit: 0
Output:
    +++ b/scripts/sdlc.py
    @@ -13821,7 +13821,8 @@ def print_status(a: dict) -> None:
         # The slots live holds take, by kind, and how they were admitted (366 R13), and a newer
         # `claude`'s rule matching (425): left out while nothing holds any and the note is unset,
         # which is most of the time. The last reading's CPU load over the usable cores ends it
    -    # (449), only while the reading has both.
    +    # (449), only while the reading has both, then how long ago it was taken (459), so an old
    +    # reading never reads as current.
         if (m := a.get("machine")) and (m["used"] or m.get("rules")):
             kinds = ", ".join(f"{k} {n}" for k, n in m["by_kind"].items())
             by = m["by_admission"]
    @@ -13829,6 +13830,8 @@ def print_status(a: dict) -> None:
             cpu = ""
             if r.get("load") is not None and r.get("cores") is not None:
                 cpu = f" · cpu {r['load']:.1f}/{r['cores']}{', stalled' if r.get('stalled') else ''}"
    +            if taken := factory_records._run_time(r.get("at")):
    +                cpu += f" · {_ago(time.time() - taken.timestamp())} ago"
             print(
                 f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
                 f"slots by measured fit {by['fit']}, by fixed weight {by['weight']}{cpu}"

### Call 4

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_board.py::test_the_strip_says_its_reading_age_and_stale_past_the_bound tests/test_gate_queue.py::test_status_says_the_cpu_reading_beside_the_slots
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed in 1.05s

### Call 5

Command:
    grep -n '"at"' scripts/board.py | head; grep -n "st\.at\|\.at\b" scripts/board.html | head
Exit: 0
Output:
    172:        "board": MARKER, "repo": home.name, "repo_id": _repo_id(home), "trunk": trunk, "at": now,
    355:        if now - _since(end["at"]) >= AUTOPILOT_ENDED_SHOWN:
    358:        return {"running": False, "ended": {"at": end["at"], "reason": end.get("reason")},
    800:        rec = {**blank, "step": "build", "round": 1, "at": mtime}
    839:    start = rec.get("at") or _since(rec["since"])
    1166:      h("span", {}, `${a.ended.at}: ${a.ended.reason || "no reason given"}`),
    1210:// was served (`st.at`); past `MACHINE_STALE_SECONDS` both words read `stale`, muted, never `ok`
    1215:  const age = r ? Math.max(Math.round(now - Date.parse(r.at) / 1000), 0) : NaN;
    1219:  const when = !r ? "no memory reading yet" : `read at ${r.at}${r.stalled === true ? " · stalled" : ""}`;
    1335:  const strip = gateQueue(st.gate_queue, st.machine, st.at);
    1367:    elapsed: d.since === null || d.since === undefined ? null : Math.max(Math.round(st.at - d.since), 0) }));

