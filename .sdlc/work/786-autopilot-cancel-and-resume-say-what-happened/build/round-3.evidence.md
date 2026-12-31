# Evidence: build/round-3.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: bffb3fde-f094-4d56-82c9-66f20fd1663c
Task: rework

### Call 1

Command:
    grep -n "A busy file no process holds" plugins/factory/README.md; sed -n 2028,2045p plugins/factory/README.md; echo ----; sed -n 2176,2192p plugins/factory/README.md
Exit: 0
Output:
    `sdlc-factory-autopilot.cancel`, read between steps and as a loop starts, so a cancel sent while a
    resume is starting still ends the run; `--begin` removes one left from before), the clock, the dollars spent and both
    ----
    included, so a change whose folder its close removed still counts. A budget, the dollars or the
    hours spent while a train runs, or a cancel, sends `train --cancel` once: the train stops after its
    step in flight, its unlanded changes put back at `stage: test` and held naming the budget, and the
    run never runs it again; where a change in it is already proposed, it is left under way instead,
    never `train --stop`. A budget's stop is no cancel, so builds in flight still reach `stage: test`.
    `--cancel` with no loop running ends a run its loop left unfinished, a crash, as a cancelled one
    with its summary; one that finds the lock taken writes the file, then tries the lock again for up
    to `CANCEL_WAIT` seconds, so a holder that lets go meanwhile (a `--resume`'s probe) can't leave the
    cancel unread: it answers `cancelling` only while a loop still holds the run (786). A crashed run's cancel names any train it left, with
    `/sdlc-factory:land` and `train --stop` as the ways on; `--begin` then works. `--begin` keeps a digest of every file of the code the
    run runs, wherever the plugin is read from, and the loop ends the run, starting nothing more, once
    one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.
    The run ends then, or when no candidate is left, or on a
    cancel, and writes `.sdlc/reports/autopilot/<started>/summary.md` beside `escalations.md`: how long
    it ran and what it cost, the register's count at the start and the end with what was filed and
    drained (and "The register grew faster than this run drained it" when more was filed), its goal,
    each wave's plan and what waits, what landed, what is mid-build and where, what is held and why,

### Call 2

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import textwrap
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    def wrap(t): return textwrap.fill(" ".join(t.split()), 100, break_on_hyphens=False, break_long_words=False) + "\n"
    old1_start = "under the lock, so a run a loop ended meanwhile is `ended`, never `resumed` (786). Neither\n"
    old1_end = "the task run it unasked is your setting to make.\n"
    i = s.index(old1_start); j = s.index(old1_end, i) + len(old1_end)
    prev = s.rfind("\n", 0, s.rfind("\n", 0, i)) + 1  # line before: starts "budgets and guards..."
    block = s[prev:j]
    assert block.startswith("budgets and guards the yes approved")
    text = " ".join(block.split())
    text = text.replace(" A busy file no process holds stops nothing.", "")
    text = text.replace("and a later tick carries on.", "and a later tick carries on. A busy file no process holds stops nothing.")
    # keep paragraph start aligned: rewrap from the paragraph's start
    pstart = s.rfind("\n\n", 0, prev) + 2
    para_head = " ".join(s[pstart:prev].split())
    s = s[:pstart] + wrap(para_head + " " + text) + s[j:]

    a = "`--cancel` with no loop running ends a run its loop left unfinished"
    b = "one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.\n"
    i = s.index(a); j = s.index(b, i) + len(b)
    text = " ".join(s[i:j].split())
    text = text.replace("it answers `cancelling` only while a loop still holds the run (786).",
      "it answers `cancelling` only while a loop still holds the run (786). A loop that reads the cancel and ends the run within that wait leaves the cancel saying the run is cancelled (`CANCEL_DONE`), never `nothing cancelled`, which it says only of a run that ended for another reason.")
    # i is mid-line: rewrap from that line's start
    ls = s.rfind("\n", 0, i) + 1
    pstart = s.rfind("\n\n", 0, ls) + 2
    head = " ".join(s[pstart:i].split())
    s = s[:pstart] + wrap(head + " " + text) + s[j:]
    p.write_text(s)
    EOF
    git diff plugins/factory/README.md; awk 'length > 100 {print FILENAME": "FNR": "length}' plugins/factory/README.md | head
Exit: 0
Stages: 0 0
Output:
    +cancel unread: it answers `cancelling` only while a loop still holds the run (786). A loop that
    +reads the cancel and ends the run within that wait leaves the cancel saying the run is cancelled
    +(`CANCEL_DONE`), never `nothing cancelled`, which it says only of a run that ended for another
    +reason. A crashed run's cancel names any train it left, with `/sdlc-factory:land` and `train --stop`
    +as the ways on; `--begin` then works. `--begin` keeps a digest of every file of the code the run
    +runs, wherever the plugin is read from, and the loop ends the run, starting nothing more, once one
    +differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.
     The run ends then, or when no candidate is left, or on a
     cancel, and writes `.sdlc/reports/autopilot/<started>/summary.md` beside `escalations.md`: how long
     it ran and what it cost, the register's count at the start and the end with what was filed and
    plugins/factory/README.md: 85: 119
    plugins/factory/README.md: 150: 159
    plugins/factory/README.md: 151: 101
    plugins/factory/README.md: 152: 104
    plugins/factory/README.md: 154: 103
    plugins/factory/README.md: 283: 114
    plugins/factory/README.md: 301: 101
    plugins/factory/README.md: 324: 111
    plugins/factory/README.md: 326: 120
    plugins/factory/README.md: 342: 106

### Call 3

Command:
    python3 - <<'EOF'
    import subprocess
    from pathlib import Path
    s = subprocess.run(["git","show","HEAD:plugins/factory/README.md"],capture_output=True,text=True,check=True).stdout
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    rep('''budgets and guards the yes approved, and `--begin` alone starts a run. Neither `--resume` nor
    `--run` starts a loop while another process holds a live busy lock on a change of the run that is
    neither landed nor held: an orphaned builder of the dead loop is left to finish, and a later tick
    carries on. A busy file no process holds stops nothing. `--begin` prints a `resume` (the command,
    the folder, `every: hour` and a prompt to paste) for a Claude Desktop scheduled task; the skill
    shows it after the loop starts.''', '''budgets and guards the yes approved, and `--begin` alone starts a run. Each reads the state again
    under the lock, so a run a loop ended meanwhile is `ended`, never `resumed` (786). Neither
    `--resume` nor `--run` starts a loop while another process holds a live busy lock on a change of
    the run that is neither landed nor held: an orphaned builder of the dead loop is left to finish,
    and a later tick carries on. A busy file no process holds stops nothing. A cancel file waiting for
    the run ends it as cancelled first, the busy lock or not. A start that fails is said in `loop.log`
    too. On Windows the loop is started out of its parent's job (`CREATE_BREAKAWAY_FROM_JOB`) where
    the job allows it; where it doesn't, it is started without, and `said` adds that it may end with
    the task that started it. `--begin` prints a `resume` (the command, the folder, `every: hour` and
    a prompt to paste) for a Claude Desktop scheduled task; the skill shows it after the loop starts.''')
    rep('''`--cancel` with no loop running ends a run its loop left unfinished, a crash, as a cancelled one
    with its summary, and names any train it left, with `/sdlc-factory:land` and `train --stop` as the
    ways on; `--begin` then works. `--begin` keeps a digest of every file of the code the
    run runs, wherever the plugin is read from,''', '''`--cancel` with no loop running ends a run its loop left unfinished, a crash, as a cancelled one
    with its summary, and names any train it left, with `/sdlc-factory:land` and `train --stop` as the
    ways on; `--begin` then works. One that finds the lock taken writes the file, then tries the lock
    again for up to `CANCEL_WAIT` seconds, so a holder that lets go meanwhile (a `--resume`'s probe)
    can't leave the cancel unread: it answers `cancelling` only while a loop still holds the run
    (786). A loop that reads the cancel and ends the run within that wait leaves the cancel saying the
    run is cancelled (`CANCEL_DONE`); `nothing cancelled` is said only of a run that ended for another
    reason. `--begin` keeps a digest of every file of the code the run runs, wherever the plugin is
    read from,''')
    rep('''read from, and the loop ends the run, starting nothing more, once
    one differs''', '''read from, and the loop ends the run, starting nothing more, once one differs''')
    Path("plugins/factory/README.md").write_text(s, newline="\n")
    EOF
    git diff plugins/factory/README.md | grep '^[+-]' | awk 'length > 101 {print "LONG: " $0}'; git diff --stat plugins/factory/README.md; sed -n '/^`--cancel` with no loop running/,/mixes versions/p' plugins/factory/README.md
Exit: 0
Output:
    LONG: +a prompt to paste) for a Claude Desktop scheduled task; the skill shows it after the loop starts. No skill or allow rule of the plugin's grants `--resume`: letting
    LONG: +read from, and the loop ends the run, starting nothing more, once one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.
     plugins/factory/README.md | 26 +++++++++++++++++---------
     1 file changed, 17 insertions(+), 9 deletions(-)
    `--cancel` with no loop running ends a run its loop left unfinished, a crash, as a cancelled one
    with its summary, and names any train it left, with `/sdlc-factory:land` and `train --stop` as the
    ways on; `--begin` then works. One that finds the lock taken writes the file, then tries the lock
    again for up to `CANCEL_WAIT` seconds, so a holder that lets go meanwhile (a `--resume`'s probe)
    can't leave the cancel unread: it answers `cancelling` only while a loop still holds the run
    (786). A loop that reads the cancel and ends the run within that wait leaves the cancel saying the
    run is cancelled (`CANCEL_DONE`); `nothing cancelled` is said only of a run that ended for another
    reason. `--begin` keeps a digest of every file of the code the run runs, wherever the plugin is
    read from, and the loop ends the run, starting nothing more, once one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.

### Call 4

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old[:60]
        s = s.replace(old, new)
    rep('''a prompt to paste) for a Claude Desktop scheduled task; the skill shows it after the loop starts. No skill or allow rule of the plugin's grants `--resume`: letting
    the task run it unasked is your setting to make.''', '''a prompt to paste) for a Claude Desktop scheduled task; the skill shows it after the loop starts.
    No skill or allow rule of the plugin's grants `--resume`: letting the task run it unasked is your
    setting to make.''')
    rep('''read from, and the loop ends the run, starting nothing more, once one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.''', '''read from, and the loop ends the run, starting nothing more, once one differs (a landing by hand,
    an edit, a `claude plugin update`): one run never mixes versions.''')
    p.write_text(s, newline="\n")
    EOF
    git diff plugins/factory/README.md | grep '^+' | awk 'length > 101 {print "LONG: " $0}'; git diff plugins/factory/README.md
Exit: 0
Output:
     Each pass of the loop reads the off switch (`autopilot --cancel` writes
     `sdlc-factory-autopilot.cancel`, read between steps and as a loop starts, so a cancel sent while a
    @@ -2176,9 +2181,14 @@ run never runs it again; where a change in it is already proposed, it is left un
     never `train --stop`. A budget's stop is no cancel, so builds in flight still reach `stage: test`.
     `--cancel` with no loop running ends a run its loop left unfinished, a crash, as a cancelled one
     with its summary, and names any train it left, with `/sdlc-factory:land` and `train --stop` as the
    -ways on; `--begin` then works. `--begin` keeps a digest of every file of the code the
    -run runs, wherever the plugin is read from, and the loop ends the run, starting nothing more, once
    -one differs (a landing by hand, an edit, a `claude plugin update`): one run never mixes versions.
    +ways on; `--begin` then works. One that finds the lock taken writes the file, then tries the lock
    +again for up to `CANCEL_WAIT` seconds, so a holder that lets go meanwhile (a `--resume`'s probe)
    +can't leave the cancel unread: it answers `cancelling` only while a loop still holds the run
    +(786). A loop that reads the cancel and ends the run within that wait leaves the cancel saying the
    +run is cancelled (`CANCEL_DONE`); `nothing cancelled` is said only of a run that ended for another
    +reason. `--begin` keeps a digest of every file of the code the run runs, wherever the plugin is
    +read from, and the loop ends the run, starting nothing more, once one differs (a landing by hand,
    +an edit, a `claude plugin update`): one run never mixes versions.
     The run ends then, or when no candidate is left, or on a
     cancel, and writes `.sdlc/reports/autopilot/<started>/summary.md` beside `escalations.md`: how long
     it ran and what it cost, the register's count at the start and the end with what was filed and

### Call 5

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 786 2>&1 | grep -vE "^remote-gate-time" | grep -E "passed|failed|FAILED|Validation|red" | tail -5
Exit: 0
Stages: 0 0 0 0
Output:
    Remote gate passed: run 52900992262
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    ✔ Validation passed

