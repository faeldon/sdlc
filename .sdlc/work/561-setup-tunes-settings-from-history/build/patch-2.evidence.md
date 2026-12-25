# Evidence: build/patch-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 492473f1-d6af-487a-a829-ce5c2b35225d
Task: patch

### Call 1

Command:
    cat .sdlc/work/561-setup-tunes-settings-from-history/build/land-3.gate.md | tail -60
Exit: 0
Output:
        tests/test_feature_map.py:393: AssertionError
        _______________________ test_agents_md_fits_100_columns ________________________
        [gw11] darwin -- Python 3.12.12 <path-to-clone>/.claude/worktrees/561-setup-tunes-settings-from-history/.venv/bin/python

            def test_agents_md_fits_100_columns() -> None:
                """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
                lines = _text(ROOT / "AGENTS.md").splitlines()
        >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
        E       assert [325, 327] == []
        E
        E         Left contains 2 more items, first extra item: 325
        E         Use -v to get more diff

        tests/test_feature_map.py:366: AssertionError
        =========================== short test summary info ============================
        FAILED tests/test_feature_map.py::test_agents_md_architecture_stays_a_map - A...
        FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [3...
        2 failed in 4.72s
        check.sh --failed: running pytest alone, on the 2 test ids attempt 1 of the red gate names

### Call 2

Command:
    M=<path-to-clone>/AGENTS.md; for f in $M AGENTS.md; do awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' $f | wc -l; awk 'length>100{print FILENAME": "NR}' $f; done; diff $M AGENTS.md
Exit: 0
Output:
    > `readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false. The
    > `setup` case's fixture must stay complete (`test_the_set_up_fixture_is_complete`). A nudge in
    > `status` is never a problem: `vet --strict` refuses. Setup's one yes also commits what it wrote,
    > through `setup-commit` (`cmd_setup_commit()`): one commit on the base branch in the main checkout,
    > or proposed where `land` is `"pr"` (`closing._record_pr()`), under `_main_lock()`, of the named
    > paths that changed and `.sdlc/setup.json` alone, by literal pathspec, and only paths
    > `setup_writable()` allows, never one under `work_rel()`. Its subject is `SETUP_SUBJECTS`', no
    > trailer; every refusal is found before anything is staged. It never pushes and is never in
    > `READ_ONLY`; its `--check` writes nothing. `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`),
    > each key's figures over the last `ARCH_LOOKBACK` changes by git reads alone, and its yes files seeds
    > by `inbox-commit` before the config. REFERENCE.md, *After an update*; `cmd_readiness()`.
    488,492c487,488
    <   the deletion; and by `_push_record()` and `_drop_record_branch()`, for a retrospective's or a
    <   setup refresh's own branch alone (`RECORD_BRANCH_RE`), which the second deletes once merged, or
    <   as a new one replaces one closed unmerged, only while it holds the commit pushed there. Each
    <   names in its lease the exact commit expected there, and the base branch is always refused. Ship
    <   never pushes.
    ---
    >   the deletion. Each names in its lease the exact commit expected there, and the base branch is
    >   always refused. Ship never pushes.

### Call 3

Command:
    python3 - <<'EOF'
    import textwrap
    s=open('<path-to-clone>/AGENTS.md').read()
    a=s.index('**Setup: `drift()` and `readiness`.**'); b=s.index('\n\n',a)
    para=s[a:b]; words=' '.join(para.split())
    w=textwrap.wrap(words,100,break_on_hyphens=False,break_long_words=False)
    print(len(para.splitlines()), len(w), 100-len(w[-1]))
    # slack per paragraph in Architecture section
    lines=s.splitlines(); st=lines.index("## Architecture"); en=lines.index("## Invariants the tests enforce")
    sec='\n'.join(lines[st:en])
    for p in sec.split('\n\n'):
        pl=p.splitlines()
        ww=textwrap.wrap(' '.join(p.split()),100,break_on_hyphens=False,break_long_words=False)
        print(len(pl),len(ww),100-len(ww[-1]) if ww else 0, pl[0][:40])
    EOF
Exit: 75
Output:
    561-setup-tunes-settings-from-history: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 4

Command:
    python3 - <<'EOF'
    import textwrap
    s=open('<path-to-clone>/AGENTS.md').read()
    lines=s.splitlines(); st=lines.index("## Architecture"); en=lines.index("## Invariants the tests enforce")
    sec='\n'.join(lines[st:en])
    for p in sec.split('\n\n'):
        pl=p.splitlines()
        ww=textwrap.wrap(' '.join(p.split()),100,break_on_hyphens=False,break_long_words=False)
        print(len(pl),len(ww),100-len(ww[-1]) if ww else 0, pl[0][:40])
    EOF
Exit: 0
Output:
    8 8 39 **`.sdlc/work/` is committed, one folder
    6 6 56 **Numbering: `ids_mode()`.** It follows
    7 7 87 **Trackers: `tracker()`.** Each is `scri
    30 29 10 **Writes before a WAIT.** Ten, each a na
    21 21 35 **Closing: `cmd_close()`,** in `scripts/
    25 25 27 **Landing through a pull request: `_clos
    6 6 42 **Dropping.** `/sdlc:drop` writes the re
    11 11 52 **Releasing: `unreleased()`.** `closed_c
    23 23 19 **Retrospectives: `retro()`.** Read-only
    18 18 29 **The board: `scripts/board.py`.** It wr
    16 16 18 **The register: `inbox_entries()`.** `.s
    5 5 22 **Intake: `recorded_issues()`.** Each is
    5 5 7 **Metrics: `scripts/metrics.py`.** Close
    20 20 0 **Setup: `drift()` and `readiness`.** `s
    25 25 68 **Updates: `cmd_update()` and the update
    11 11 84 **Output checks: `artifact_gaps()`.** A
    17 16 13 **Ship.** Context docs are checked at sh
    15 13 20 **The skills' cases: `evals/`.** A `clau
    30 30 4 **The factory: `plugins/factory/`.** `sd
    21 21 87 **Autopilot: `scripts/autopilot.py`.** `

### Call 5

Command:
    grep -n "def _record_pr\|def _close_apart" scripts/closing.py | head; ls scripts/register_file.py; grep -n "def test_agents_md" tests/test_feature_map.py; awk '/^\*\*Updates:/{f=1} f&&/^$/{exit} f' AGENTS.md | tail -2
Exit: 0
Output:
    scripts/register_file.py
    363:def test_agents_md_fits_100_columns() -> None:
    374:def test_agents_md_architecture_stays_a_map() -> None:
    `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the script lists behind its WAIT, and
    setup stops on `update --installed`'s `restart_first`. REFERENCE.md, *After an update*.

### Call 6

Command:
    python3 - <<'EOF'
    import textwrap
    M=open('<path-to-clone>/AGENTS.md').read()
    s=open('AGENTS.md').read()
    def para(t,head):
        a=t.index(head); return a, t.index('\n\n',a)
    # 1. Setup paragraph: main's, verbatim
    a,b=para(s,'**Setup: `drift()` and `readiness`.**'); ma,mb=para(M,'**Setup: `drift()` and `readiness`.**')
    s=s[:a]+M[ma:mb]+s[b:]
    # 2. Updates paragraph: this branch's is main's; add tune before its pointer, rewrap the tail only
    a,b=para(s,'**Updates: `cmd_update()`')
    p=s[a:b]; assert p==M[slice(*para(M,'**Updates: `cmd_update()`'))]
    lines=p.split('\n'); cut=next(i for i,l in enumerate(lines) if l.startswith('`status` writes and the board only reads)'))
    tail=' '.join(' '.join(lines[cut:]).split())
    old='setup stops on `update --installed`\'s `restart_first`. REFERENCE.md, *After an update*.'
    assert tail.endswith(old)
    tail=tail[:-len(old)]+'setup stops on `update --installed`\'s `restart_first`; `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`). REFERENCE.md, *After an update*.'
    new=lines[:cut]+textwrap.wrap(tail,100,break_on_hyphens=False,break_long_words=False)
    print(len(lines),len(new))
    s=s[:a]+'\n'.join(new)+s[b:]
    open('AGENTS.md','w',newline='\n').write(s)
    EOF
    awk '/^## Architecture/{f=1} /^## Invariants/{f=0} f' AGENTS.md | wc -l; awk '/^\*\*Updates:/{f=1} f&&/^$/{exit} f' AGENTS.md | tail -14
Exit: 0
Output:
    25 25
         400
    `findings` only with `--shipping`, removed by `ship`, read by `shipping_of()` for the board and
    `status`, and holding ship's review rounds, which `findings --shipping` records and `preflight
    --fixes` and the question read, `review_rounds_of()`), are the four writes made with no WAIT outside
    the ten above, since each is state like the main lock, not an artifact, and dirties no checkout; on
    a deep diff a round also keeps each path's content as an unreferenced blob (`hash-object -w`), which
    `git gc` prunes. The factory makes one more write of that kind: `land-check --asking`, run once in
    the land skill's Step 2, records what that question shows in the git common dir (`LAND_SHOWN`,
    `write_shown()`, 510), so the next question leads with what changed; it is refused in an agent's
    session and under autopilot. `status` reads only the update cache (`update_nudge()`), and reaches
    the tracker for CI at most once in `CI_EVERY` per tip, and for pull requests once in `PR_EVERY`; a
    copy read in place (`in_place()`, its root has `.git`) is never checked or told. `update` writes and
    reaches the network, so it is not in `READ_ONLY`. `/sdlc:update` runs the `claude plugin` steps the
    script lists behind its WAIT, and setup stops on `update --installed`'s `restart_first`;
    `/sdlc:setup tune` reads `sdlc.py tune` (`retro.tune()`). REFERENCE.md, *After an update*.

### Call 7

Command:
    python3 - <<'EOF'
    M=open('<path-to-clone>/AGENTS.md').read(); s=open('AGENTS.md').read()
    def para(t,h):
        a=t.index(h); return a,t.index('\n\n',a)
    for h in ('**Setup: `drift()` and `readiness`.**',):
        assert s[slice(*para(s,h))]==M[slice(*para(M,h))], h
    a,b=para(M,'**Updates: `cmd_update()`'); x,y=para(s,'**Updates: `cmd_update()`')
    st=M[:a]+s[x:y]+M[b:]
    for name,t in (("branch",s),("stacked",st)):
        L=t.splitlines(); i=L.index("## Architecture"); sec=L[i:L.index("## Invariants the tests enforce")]
        bl,c=[],[]
        for l in (*sec,""):
            if l.strip(): c.append(l)
            elif c: bl.append(c); c=[]
        print(name,"section",len(sec),"longest block",max(map(len,bl)),"over 100:",[n for n,l in enumerate(L,1) if len(l)>100])
    EOF
Exit: 0
Output:
    branch section 400 longest block 30 over 100: []
    stacked section 400 longest block 30 over 100: []

### Call 8

Command:
    uv run --group dev pytest -q tests/test_feature_map.py
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed in 1.53s

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py accept 561 > /dev/null
Exit: 0
Output:
    (Bash completed with no output)

