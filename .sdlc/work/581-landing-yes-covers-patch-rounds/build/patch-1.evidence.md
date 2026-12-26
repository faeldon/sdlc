# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9ea45a85-bffb-4f69-9d47-584151546b56
Task: patch

### Call 1

Command:
    grep -rn "def test_agents_md_fits_100_columns" -A15 tests/ <path-to-clone>/tests/ | head -40
Exit: 0
Output:
    tests/test_feature_map.py-375-    """507 R1: under `## Architecture`, up to `## Invariants the tests enforce`, no block between
    tests/test_feature_map.py-376-    blank lines runs past 30 lines, and the section runs to at most 400: a rule's detail goes where
    tests/test_feature_map.py-377-    its pointer leads, so the map never regrows into the rules themselves."""
    tests/test_feature_map.py-378-    lines = _text(ROOT / "AGENTS.md").splitlines()
    <path-to-clone>/tests/test_feature_map.py:363:def test_agents_md_fits_100_columns() -> None:
    <path-to-clone>/tests/test_feature_map.py-364-    """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
    <path-to-clone>/tests/test_feature_map.py-365-    lines = _text(ROOT / "AGENTS.md").splitlines()
    <path-to-clone>/tests/test_feature_map.py-366-    assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    <path-to-clone>/tests/test_feature_map.py-367-
    <path-to-clone>/tests/test_feature_map.py-368-
    <path-to-clone>/tests/test_feature_map.py-369-# 507 R1: how long the map may grow, a block of it and the whole of it.
    <path-to-clone>/tests/test_feature_map.py-370-MAP_BLOCK_LINES = 30
    <path-to-clone>/tests/test_feature_map.py-371-MAP_LINES = 400
    <path-to-clone>/tests/test_feature_map.py-372-
    <path-to-clone>/tests/test_feature_map.py-373-
    <path-to-clone>/tests/test_feature_map.py-374-def test_agents_md_architecture_stays_a_map() -> None:
    <path-to-clone>/tests/test_feature_map.py-375-    """507 R1: under `## Architecture`, up to `## Invariants the tests enforce`, no block between
    <path-to-clone>/tests/test_feature_map.py-376-    blank lines runs past 30 lines, and the section runs to at most 400: a rule's detail goes where
    <path-to-clone>/tests/test_feature_map.py-377-    its pointer leads, so the map never regrows into the rules themselves."""
    <path-to-clone>/tests/test_feature_map.py-378-    lines = _text(ROOT / "AGENTS.md").splitlines()

### Call 2

Command:
    cd <path-to-clone> && awk 'length($0)>100{print FILENAME": "NR": "length($0)}' AGENTS.md .claude/worktrees/581-landing-yes-covers-patch-rounds/AGENTS.md; diff AGENTS.md .claude/worktrees/581-landing-yes-covers-patch-rounds/AGENTS.md
Exit: 0
Output:
    < `pr_reading.py`, `upstream.py`, `pull_review.py`, `register_file.py` and `register_github.py` are
    < bound to a live view of `sdlc.py`'s globals and call what they share as `sdlc.<name>`, so a test's
    < stand-in reaches them; the factory's modules are bound the same way to `factory.py`'s, as
    < `factory.<name>`. `metrics.py`, `indicators.py` and `run_records.py` are pure: no subprocess and no
    < import of `sdlc.py`. `run_records.py` is the one reader of a factory run's records, loaded by both
    < scripts (*The factory*, below). `closing.py`, `landing.py` and `train.py` are apart so `[review]
    < sensitive` can name them: a function lives there when it is that job's named entry, or only code
    < there calls it (`tests/test_modules.py`). Each module's docstring is its contract.
    ---
    > `board.py`, `closing.py`, `updates.py` (the update check), `ci_reading.py` (the base branch's CI),
    > `pr_reading.py` (a proposed change's pull request as GitHub has it), `upstream.py` (a bug filed on
    > the plugin's repo), `pull_review.py` (a teammate's pull request, reviewed), `register_file.py` and
    > `register_github.py` (the register as a file or as GitHub issues) are bound to a live view of
    > `sdlc.py`'s globals and call what they share as `sdlc.<name>`, so a test's stand-in reaches them;
    > `board.py` loads only when `board` runs. The factory's `landing.py`, `train.py` and `patch_round.py`
    > are bound the same way to `factory.py`'s, as `factory.<name>`, and reach each other through it
    > (`factory.train.<name>`). `metrics.py`, `indicators.py` and `run_records.py` are pure: no subprocess
    > and no import of `sdlc.py`; the board, close and retro reach `run_records.py` through their binding,
    ...
    </persisted-output>

### Call 3

Command:
    cd <path-to-clone> && python3 - <<'EOF'
    main=open('AGENTS.md',encoding='utf-8').read()
    mine=open('.claude/worktrees/581-landing-yes-covers-patch-rounds/AGENTS.md',encoding='utf-8').read()
    for name,t in (("main",main),("mine",mine)):
        print(name,[ (n,len(l)) for n,l in enumerate(t.splitlines(),1) if len(l)>100])
    # where are my two edits' original texts in main?
    base_auto="round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only list refuses."
    base_cases="breaks one fails the gate, not a paid run.\nCONTRIBUTING.md, *The skills' cases*."
    print("auto in main:", base_auto in main, "cases in main:", base_cases in main)
    import re
    for i,l in enumerate(main.splitlines(),1):
        if "NO_PATCH_AUTOPILOT" in l or "skills' cases*" in l or "not a paid run" in l: print(i,len(l),l)
    EOF
Exit: 0
Output:
    main []
    mine []
    auto in main: False cases in main: True
    310 100 *Your own skills' cases*). A host's run is trusted for its last line alone, the `Skill evals:` note.
    312 42 breaks one fails the gate, not a paid run.
    313 37 CONTRIBUTING.md, *The skills' cases*.
    346 95 steps a patch round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds

### Call 4

Command:
    cd <path-to-clone> && awk 'NR>=330 && NR<=356' AGENTS.md
Exit: 0
Output:
    nobody ranked comes in only when `--seeds` names it (`candidates()`). Its state (`AUTOPILOT_STATE`)
    and run lock (`AUTOPILOT_RUN_LOCK`) are in the git common dir, and each step is a subprocess told by
    `AUTOPILOT_RUN_ENV`, which no process it starts inherits (`take_markers()`, `loop_env()`).
    `--by autopilot` is refused to every process but the loop's children (`autopilot_running()`): a
    guard against inheriting the marker by accident, not a boundary against a same-user process. Its
    calls are always its own, never the person's: `Sdlc-Landed: by=autopilot`, `→ decided by
    autopilot:` (`DECIDED_AUTOPILOT`) and `opened_by: autopilot`. It never upgrades a change, moves,
    changes or drops a requirement, runs cases, reasks an agent, starts a session on Fable, opens or
    steps a patch round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only
    list refuses. It holds what touches `[autopilot] guards` or its own code (`hold_causes()`), and ends
    a run whose own code changes under it (`code_changed()`). Its docstring and the factory README's
    *Autopilot* say the rest.

    ## Invariants the tests enforce

    Changing a skill or the script usually means satisfying these, so know them before editing:

    - **Skills** (`tests/test_skills.py`): `name` in frontmatter equals the directory name; the
      description is >80 chars and says when *not* to use it; `disable-model-invocation: true` and
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds

### Call 5

Command:
    cd <path-to-clone> && python3 - <<'EOF'
    import difflib
    main=open('AGENTS.md',encoding='utf-8').read().splitlines()
    mine=open('.claude/worktrees/581-landing-yes-covers-patch-rounds/AGENTS.md',encoding='utf-8').read().splitlines()
    sm=difflib.SequenceMatcher(None,mine,main,autojunk=False)
    a0=mine.index("## Architecture"); a1=mine.index("## Invariants the tests enforce")
    for blk in sm.get_matching_blocks():
        if blk.size>=6 and blk.a < a1 and blk.a+blk.size > a0:
            print(f"mine {blk.a+1}-{blk.a+blk.size} main {blk.b+1}-{blk.b+blk.size}: {mine[blk.a][:70]}")
    EOF
Exit: 0
Output:
    mine 1-74 main 1-74: # AGENTS.md
    mine 91-134 main 84-127:
    mine 212-234 main 171-193: (`landing._pr_propose()`). REFERENCE.md, *Landing through a pull reque
    mine 293-308 main 230-245:
    mine 352-365 main 272-285:
    mine 382-395 main 298-311:
    mine 451-459 main 350-358:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds

### Call 6

Command:
    awk 'NR>=290 && NR<=400 && /^\*\*/ {print NR": "substr($0,1,70)}' AGENTS.md
Exit: 0
Output:
    294: **Intake: `recorded_issues()`.** Each issue the repo records has exact
    301: **Metrics: `scripts/metrics.py`.** Close's `measure` step writes a cha
    307: **Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/s
    328: **Updates: `cmd_update()` and the update hook.** The plugin's one hook
    353: **Output checks: `artifact_gaps()`.** A plain request is the person's
    365: **Ship.** Context docs are checked at ship, not close: `sdlc.py contex
    383: **The skills' cases: `evals/`.** A `claude plugin eval` suite in this
    398: **The factory: `plugins/factory/`.** `sdlc-factory`, optional by being

### Call 7

Command:
    cd <path-to-clone> && python3 - <<'EOF'
    main=open('AGENTS.md',encoding='utf-8').read().split("\n")
    mine=open('.claude/worktrees/581-landing-yes-covers-patch-rounds/AGENTS.md',encoding='utf-8').read().split("\n")
    def blocks(ls):
        a=ls.index("## Architecture"); b=ls.index("## Invariants the tests enforce")
        out=[];cur=[]
        for i in range(a+1,b+1):
            if ls[i].strip(): cur.append(i)
            elif cur: out.append(cur); cur=[]
        return out
    mb={main[b[0]][:40]:b for b in blocks(main)}
    import textwrap
    for b in blocks(mine):
        head=mine[b[0]][:40]
        m=mb.get(head)
        same = m is not None and [mine[i] for i in b]==[main[i] for i in m]
        w=len(textwrap.wrap(" ".join(mine[i].strip() for i in b),100,break_long_words=False,break_on_hyphens=False))
        print(f"{b[0]+1:4} {len(b):3} reflow {w:3} {'SAME' if same else ('diff' if m else 'gone')} {head}")
    print(len(main), mine.index("## Invariants the tests enforce")-mine.index("## Architecture"), main.index("## Invariants the tests enforce")-main.index("## Architecture"))
    EOF
Exit: 0
Output:
     127   7 reflow   7 SAME **Trackers: `tracker()`.** Each is `scri
     135  30 reflow  29 gone **Writes before a WAIT.** Ten, each a na
     166  21 reflow  21 diff **Closing: `cmd_close()`,** in `scripts/
     188  25 reflow  25 diff **Landing through a pull request: `_clos
     214   6 reflow   6 SAME **Dropping.** `/sdlc:drop` writes the re
     221  11 reflow  11 SAME **Releasing: `unreleased()`.** `closed_c
     233  23 reflow  23 diff **Retrospectives: `retro()`.** Read-only
     257  18 reflow  18 diff **The board: `scripts/board.py`.** It wr
     276  17 reflow  17 diff **The register: `inbox_entries()`.** `.s
     294   6 reflow   6 SAME **Intake: `recorded_issues()`.** Each is
     301   5 reflow   5 SAME **Metrics: `scripts/metrics.py`.** Close
     307  20 reflow  20 diff **Setup: `drift()` and `readiness`.** `s
     328  24 reflow  24 diff **Updates: `cmd_update()` and the update
     353  11 reflow  11 SAME **Output checks: `artifact_gaps()`.** A
     365  17 reflow  16 diff **Ship.** Context docs are checked at sh
     383  14 reflow  13 diff **The skills' cases: `evals/`.** A `clau
     398  30 reflow  30 diff **The factory: `plugins/factory/`.** `sd
     429  22 reflow  22 diff **Autopilot: `scripts/autopilot.py`.** `
    442 400 299
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds

### Call 8

Command:
    cd <path-to-clone> && python3 - <<'EOF'
    main=open('AGENTS.md',encoding='utf-8').read().split("\n")
    mine=open('.claude/worktrees/581-landing-yes-covers-patch-rounds/AGENTS.md',encoding='utf-8').read().split("\n")
    i=next(n for n,l in enumerate(main) if l.startswith("**The factory: "))
    j=next(n for n,l in enumerate(mine) if l.startswith("**The factory: "))
    print(repr(main[i-2]),repr(main[i-1]),main[i]==mine[j]); print(main[i]); print(mine[j])
    for s in ["**Patching in place.** A train patches a change in place, halting on a fourth round, a loop or changed terms (581).",
              "**Patching in place (581).** A landing train patches, halting on a fourth round, a loop or changed terms.",
              "**Patching in place (581).** A train patches a change, halting on a fourth round, a loop or new terms.",
              "**A train patches in place** (581), halting on a fourth round, a loop or changed terms."]:
        print(len(s), s)
    EOF
Exit: 0
Output:
    "CONTRIBUTING.md, *The skills' cases*." '' False
    **The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not, described
    **The factory: `plugins/factory/`.** `sdlc-factory`, optional by being installed or not; its README
    115 **Patching in place.** A train patches a change in place, halting on a fourth round, a loop or changed terms (581).
    105 **Patching in place (581).** A landing train patches, halting on a fourth round, a loop or changed terms.
    102 **Patching in place (581).** A train patches a change, halting on a fourth round, a loop or new terms.
    87 **A train patches in place** (581), halting on a fourth round, a loop or changed terms.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds

### Call 9

Command:
    python3 - <<'EOF'
    for s in ["**A train patches in place** (581), bar autopilot's, halting on a fourth round, a loop or changed terms.",
              "**Trains patch in place** (581), bar autopilot's, halting on a fourth round, a loop or changed terms.",
              "**Trains patch in place** (581), but autopilot's: up to 3 rounds; a fourth, a loop or new terms halt.",
              "**Patching in place.** Bar autopilot's, a train patches, halting on a fourth round, a loop or new terms.",
              "**A train patches in place** (581), bar autopilot's, halting on a fourth round, a loop or new terms."]:
        print(len(s), s)
    EOF
Exit: 0
Output:
    104 **A train patches in place** (581), bar autopilot's, halting on a fourth round, a loop or changed terms.
    101 **Trains patch in place** (581), bar autopilot's, halting on a fourth round, a loop or changed terms.
    101 **Trains patch in place** (581), but autopilot's: up to 3 rounds; a fourth, a loop or new terms halt.
    104 **Patching in place.** Bar autopilot's, a train patches, halting on a fourth round, a loop or new terms.
    100 **A train patches in place** (581), bar autopilot's, halting on a fourth round, a loop or new terms.

### Call 10

Command:
    python3 - <<'EOF'
    import textwrap
    p='AGENTS.md'
    t=open(p,encoding='utf-8').read()
    a='''round (`NO_PATCH_AUTOPILOT`: a person's or an auto train patches in place, halting on a fourth
    round, a loop or changed terms, 581), marks a change urgent or runs a check the read-only list
    refuses. It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
    '''
    b='''round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only list refuses.
    It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
    '''
    assert t.count(a)==1; t=t.replace(a,b)
    ls=t.split("\n")
    s=next(i for i,l in enumerate(ls) if l.startswith("**The skills' cases: `evals/`.**")); e=s
    while ls[e+1].strip(): e+=1
    ls[s:e+1]=textwrap.wrap(" ".join(l.strip() for l in ls[s:e+1]),100,break_long_words=False,break_on_hyphens=False)
    d=next(i for i,l in enumerate(ls) if l.startswith("**Dropping.**"))
    assert ls[d-1]=="" and "*Landing through a pull request*" in ls[d-2], ls[d-2:d]
    ls[d:d]=["**A train patches in place** (581), bar autopilot's, halting on a fourth round, a loop or new terms.",""]
    open(p,'w',encoding='utf-8',newline="\n").write("\n".join(ls))
    EOF
    python3 -c "
    ls=open('AGENTS.md',encoding='utf-8').read().splitlines()
    print([n for n,l in enumerate(ls,1) if len(l)>100], ls.index('## Invariants the tests enforce')-ls.index('## Architecture'))"
Exit: 0
Output:
    [] 400

### Call 11

Command:
    mkdir -p /tmp/581-stack && python3 - <<'EOF'
    mine=open('AGENTS.md',encoding='utf-8').read().split("\n")
    main=open('<path-to-clone>/AGENTS.md',encoding='utf-8').read().split("\n")
    base=list(mine)
    d=base.index("**A train patches in place** (581), bar autopilot's, halting on a fourth round, a loop or new terms.")
    del base[d:d+2]
    s=next(i for i,l in enumerate(base) if l.startswith("**The skills' cases: `evals/`.**")); e=s
    while base[e+1].strip(): e+=1
    ms=next(i for i,l in enumerate(main) if l.startswith("**The skills' cases: `evals/`.**")); me=ms
    while main[me+1].strip(): me+=1
    assert " ".join(base[s:e+1]).split()==" ".join(main[ms:me+1]).split(), "the block's words differ from main's"
    base[s:e+1]=main[ms:me+1]
    open('/tmp/581-stack/base.md','w',encoding='utf-8',newline="\n").write("\n".join(base))
    EOF
    cp AGENTS.md /tmp/581-stack/mine.md; cp <path-to-clone>/AGENTS.md /tmp/581-stack/main.md
    diff3 -m /tmp/581-stack/mine.md /tmp/581-stack/base.md /tmp/581-stack/main.md > /tmp/581-stack/stacked.md; echo "diff3 exit $?"
    diff /tmp/581-stack/base.md /tmp/581-stack/mine.md
Exit: 0
Output:
    > `evals/` first, `has_cases()`, 313). No command name holds `eval`, which the harness refuses from a
    > worktree session. Every run is a paid model call (by the host's contract, for a host's), so
    388,393c390,394
    < `allowed-tools`, `check.sh` or CI. A host's `scope`, offline and free by its contract, runs from
    < a fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the
    < change's checkout given to it as `{checkout}`: with the factory's `[land] probe`, which
    < `land-check` runs the same way (365), the only host commands a read-only reading
    < (`preflight`, `land-check`, read-only but under `--asking`, *Updates* above) runs, each with no
    < prompt (`_base_tree()`, 325; REFERENCE.md,
    ---
    > `allowed-tools`, `check.sh` or CI. A host's `scope`, offline and free by its contract, runs from a
    > fresh checkout of the base branch inside `preflight` and the factory's `land-check`, the change's
    > checkout given to it as `{checkout}`: with the factory's `[land] probe`, which `land-check` runs the
    > same way (365), the only host commands a read-only reading (`preflight`, `land-check`, read-only but
    > under `--asking`, *Updates* above) runs, each with no prompt (`_base_tree()`, 325; REFERENCE.md,
    396,397c397
    < breaks one fails the gate, not a paid run.
    < CONTRIBUTING.md, *The skills' cases*.
    ---
    > breaks one fails the gate, not a paid run. CONTRIBUTING.md, *The skills' cases*.

### Call 12

Command:
    python3 - <<'EOF'
    for name in ("/tmp/581-stack/stacked.md","<path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds/AGENTS.md"):
        ls=open(name,encoding='utf-8').read().splitlines()
        a=ls.index("## Architecture"); b=ls.index("## Invariants the tests enforce")
        blocks=[];cur=[]
        for l in ls[a:b]+[""]:
            if l.strip(): cur.append(l)
            elif cur: blocks.append(cur); cur=[]
        print(name.split('/')[-1], "long:", [n for n,l in enumerate(ls,1) if len(l)>100],
              "longest block:", max(map(len,blocks)), "section:", b-a,
              "581 line:", any("A train patches in place** (581)" in l for l in ls),
              "conflict markers:", any(l.startswith(("<<<<<<<",">>>>>>>","=======")) for l in ls))
    EOF
Exit: 0
Output:
    stacked.md long: [] longest block: 20 section: 299 581 line: True conflict markers: False
    AGENTS.md long: [] longest block: 30 section: 400 581 line: True conflict markers: False

### Call 13

Command:
    cat .sdlc/work/581-landing-yes-covers-patch-rounds/decisions.md; ls .sdlc/work/581-landing-yes-covers-patch-rounds/build/; cat .sdlc/work/581-landing-yes-covers-patch-rounds/build/patch-1.ask.md 2>/dev/null
Exit: 0
Output:
      - WHY: C2 asks for the hook sentence as it was, and the map's 30-line block limit leaves no room beside it
    - [x] D7 (behaviour round 2, finding): plugins/factory/README.md:238-246 (the *Mechanism* train bullet) still has ragged wrapping. Lines 244 and 246 run to 111 and 120 columns, and 238-241 are short. Last round's docs note asked for a rewra
    - [x] R2 (person, patch): rewrap AGENTS.md to fit stacked on main — the landing gate failed test_agents_md_fits_100_columns at the stacked tip (line 345 past 100 columns); rewrap 581's AGENTS.md edits so the file fits on its own tree and st
    land-1.evidence.md
    land-1.gate.md
    land-1.md
    land-accept.md
    patch-1.ask.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md
    DIRECTION: R2
    BASE-TREE: 90fe5a4cf61bf81c22a7d01f6b06a6d1360f521d

### Call 14

Command:
    python3 - <<'EOF'
    base=open('/tmp/581-stack/base.md',encoding='utf-8').read()
    a='''round (`NO_PATCH_AUTOPILOT`), marks a change urgent or runs a check the read-only list refuses.
    It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
    '''
    b='''round (`NO_PATCH_AUTOPILOT`: a person's or an auto train patches in place, halting on a fourth
    round, a loop or changed terms, 581), marks a change urgent or runs a check the read-only list
    refuses. It holds (`hold_causes()`) what touches `[autopilot] guards` (unset, the docs and `[review]
    '''
    c="breaks one fails the gate, not a paid run.\nCONTRIBUTING.md, *The skills' cases*."
    assert base.count(a)==1 and base.count(c)==1
    prev=base.replace(a,b).replace(c,"breaks one fails the gate, not a paid run. CONTRIBUTING.md, *The skills' cases*.")
    open('/tmp/581-stack/prev.md','w',encoding='utf-8',newline="\n").write(prev)
    EOF
    diff3 -m /tmp/581-stack/prev.md /tmp/581-stack/base.md /tmp/581-stack/main.md > /tmp/581-stack/prev-stacked.md; echo "diff3 exit $?"; grep -c '^<<<<<<<' /tmp/581-stack/prev-stacked.md
Exit: 0
Output:
    diff3 exit 1
    1

### Call 15

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_factory_docs.py
Exit: 0
Output:
    ..........................................................               [100%]
    58 passed in 7.42s

### Call 16

Command:
    uv run --quiet --script scripts/sdlc.py accept 581
Exit: 0
Output:
      "checks": [
        {
          "name": "The landing's docs say the train patches",
          "command": "for f in plugins/factory/skills/land/SKILL.md plugins/factory/skills/land/resume.md plugins/factory/skills/build/patch-round.md plugins/factory/README.md docs/REFERENCE.md docs/PROCESS.md AGENTS.md; do\n  text=$(tr -s '[:s
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.2,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "6545216200ef254953f5bd3e8bf4f893778c769f",
      "problems": [],
      "warnings": []
    }

### Call 17

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 581
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/581-landing-yes-covers-patch-rounds/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

