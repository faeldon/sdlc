# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d7d86626-9402-4f6d-a6a4-246252aff6ca
Task: train-resolve

### Call 1

Command:
    git diff --name-only --diff-filter=U; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' docs/REFERENCE.md plugins/factory/scripts/factory.py
Exit: 0
Output:
    docs/REFERENCE.md
    plugins/factory/scripts/factory.py
    docs/REFERENCE.md:749:<<<<<<< HEAD
    docs/REFERENCE.md:759:=======
    docs/REFERENCE.md:776:>>>>>>> cec468bf (A round gate that runs on GitHub holds one core, not a gate's share)
    docs/REFERENCE.md:2664:<<<<<<< HEAD
    docs/REFERENCE.md:2669:=======
    docs/REFERENCE.md:2673:>>>>>>> cec468bf (A round gate that runs on GitHub holds one core, not a gate's share)
    plugins/factory/scripts/factory.py:7111:<<<<<<< HEAD
    plugins/factory/scripts/factory.py:7143:=======
    plugins/factory/scripts/factory.py:7162:>>>>>>> cec468bf (A round gate that runs on GitHub holds one core, not a gate's share)

### Call 2

Command:
    git show cec468bf1a0782b38ec1193ac2519691bc9ce163 --stat | head -30
Exit: 0
Output:
        Shown at landing:
        - D1 and D2 (builder findings) — a red gate with `Exit: 75` on this change means the mirror couldn't run, not that the code is wrong.
        - A worktree branched before this lands still has the old `check.sh`, whose `--remote` falls back inline. Once the base names `round_remote`, its local suite runs inside one agent slot with `SDLC_CPUS=1`, which is slow and could hit `GA
        - When the fallback's gate wait passes `SLOT_WAIT`, the park's retry runs the remote again and spends mirror minutes again. The spec says so (R8), but the park message doesn't (code review nit).

        Findings seen:
        - D1 (builder round 1): This change's own round gates still read the base branch's config, `round_check = "./check.sh --round --remote"` with no `round_remote`, but run this worktree's `check.sh`, which now hands 75 back. So if the mirr
        - D2 (builder round 1): Until this change lands, its own round gates will fail outright if the mirror can't run. They read the base branch's config, which still says `round_check = "./check.sh --round --remote"` and has no `round_remote

        Refs #567
        Sdlc-Landed: by=person

     .sdlc/SDLC.md                                      |   14 +-
     .sdlc/config.toml                                  |   14 +-
     .sdlc/setup.json                                   |    1 +
     .../build/land-accept.md                           |   19 +
     .../build/round-1.behaviour.evidence.md            |  112 ++
     .../build/round-1.evidence.md                      | 1230 ++++++++++++++++++++
     .../build/round-1.files                            |   17 +

### Call 3

Command:
    sed -n 740,780p docs/REFERENCE.md; sed -n 2655,2678p docs/REFERENCE.md; sed -n 7100,7170p plugins/factory/scripts/factory.py
Exit: 0
Output:
                    # check runs here on a gate's share, admitted as any gate is (R4, R7).
                    if runs[0]["code"] == REMOTE_FALLBACK_EXIT and not runs[0]["changed"]:
                        held = {**pool, "kind": "gate", "step": "gate"}
                        runs.append(_held_run(held, base, command, cpus, extra, land))
                        fallback = (
                            f"[commands] round_remote couldn't run (exit {REMOTE_FALLBACK_EXIT}), so "
                            "[commands] round_check ran here"
                        )
                else:
                    held = {**pool, "kind": "gate", "step": "build" if build else "gate"}
                    runs.append(_held_run(held, base, command, cpus, extra, land))
    >>>>>>> cec468bf (A round gate that runs on GitHub holds one core, not a gate's share)
            except SlotWaitExpired as e:
                # The check never ran (or, after a remote's 75, never ran here), so it changed nothing.
                busy = dict(
                    run_records.MEMORY_BUSY
                    if isinstance(e, MemoryWaitExpired)
                    else run_records.SLOT_BUSY
                )
            else:

### Call 4

Command:
    cd plugins/factory/scripts; grep -n "_held_run\|ran_on\|unseen\|record=" factory.py | head -60; sed -n 7162,7260p factory.py
Exit: 0
Output:
            out["why"] = fallback
        out["to"] = path.relative_to(root).as_posix()
        return emit(out, 0 if verdict == "PASS" else 1)


    @memo_call
    def cmd_gate(
        root: Path, ident: str, land: bool = False, build: bool = False, patch: bool = False
    ) -> int:
        """Run the base branch's `[commands] check` in the change's worktree on its newest build, and
        add the attempt to `build/round-<N>.gate.md`; with `land`, on the change as a landing rebased
        it, into `build/land-<n>.gate.md`. With `land` and `build`, its `[commands] build` instead,
        once at a landing train's tip (`landing._train_build()`), into `build/land-<n>.build.md`,
        first line `BUILD:`; never in a build round. A build round runs `[commands] round_check` in
        `check`'s place when the base branch names both (`_round_command()`, 321), its attempt marked
        `Scope: round`, and the output names the `scope` (and `why`, when the round fell back to
        `check`). Where the base branch also names `[commands] round_remote`, the round check run off
        this machine, it runs first, told the same, holding one agent slot (`step: remote-gate`), and
        decides the attempt on any exit but `REMOTE_FALLBACK_EXIT`; on that, with the tree as it found
        it, `round_check` runs here on a gate's weight, in the same attempt: its `Command:` and

### Call 5

Command:
    cd plugins/factory/scripts; sed -n 6960,7030p factory.py; sed -n 7036,7099p factory.py | grep -n "_landing_hashes\|before\|after"; sed -n 7175,7180p factory.py
Exit: 0
Output:
        folder, refusal = find_change(root, ident)
        if refusal:
            return emit({"refusals": [refusal]}, 1)
        if patch and (land or build):
            return emit({"refusals": ["--patch gates a patch round: never with --land or --build"]}, 1)
        if patch and autopilot_running(root):
            return emit({"refusals": [NO_PATCH_AUTOPILOT]}, 1)
        if build and not land:
            why = "--build runs only with --land: the build runs once at a landing train's tip"
            return emit({"refusals": [why]}, 1)
        base = _base(root)
        if base is None:
            return emit({"refusals": ["no base branch: set [git] base in .sdlc/config.toml"]}, 1)
        key = "build" if build else "check"
                    command = remote
                slot, code, exit_text = last["slot"], last["code"], last["exit_text"]
                ran_on, unseen = runs[0]["ran_on"], runs[0]["unseen"]
                seconds = round(sum(r["seconds"] for r in runs), 1)
                waited = round(sum(r["waited"] for r in runs), 1)
                output = "".join(

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/567-remote-gate-holds-one-core; grep -n "def _untracked_count" -A12 plugins/factory/scripts/factory.py; grep -n "def untracked_outside" plugins/factory/scripts/landing.py; git show cec468bf -- plugins/factory/scripts/factory.py | grep -n "untracked" 
Exit: 0
Output:
    5825:def _untracked_count(root: Path) -> int | None:
    5826-    """How many paths outside the change folders are untracked, which a check reading git's index
    5827-    can't see until they are committed (484), by the landing's own reader, every change folder
    5828-    exempt (515 R2); None when git can't say."""
    5829-    entries = landing._status_entries(root)
    5830-    if entries is None:
    5831-        return None
    5832-    return len(landing.untracked_outside(entries, root, root / work_rel(root)))
    5833-
    5834-
    5835-def _check_stale(root: Path, folder: Path, n: int, base: str, row: dict, gated: bool) -> str | None:
    5836-    """Why the check `row` can't stand for round `n`'s gate, or None when it can (559): the round
    5837-    is the newest build round, unreviewed; the check passed, by the base branch's `[commands]
    3494:def untracked_outside(entries: list[tuple[str, str]], root: Path, own: Path) -> list[str]:
    53:+    on (`ran_on`, None at a landing) with its untracked count (`unseen`), and the paths it
    66:+        unseen = 0 if land else len(landing.untracked_outside(
    127:-                unseen = 0 if land else len(landing.untracked_outside(

### Call 7

Command:
    python3 - <<'E'
    import re
    p='plugins/factory/scripts/factory.py'
    s=open(p).read()
    a=s.index('<<<<<<< HEAD\n            with machine_pool')
    m=s.index('=======\n',a)
    e=s.index('>>>>>>> cec468bf',m)
    eend=s.index('\n',e)+1
    s=s[:a]+s[m+8:e]+s[eend:]
    old='''        unseen = 0 if land else len(landing.untracked_outside(
                landing._status_entries(root) or [], root, root / work_rel(root)
            ))  # fmt: skip
    '''
    assert old in s
    s=s.replace(old,'        unseen = 0 if land else _untracked_count(root) or 0\n')
    s=s.replace('''        # What a check reading git's index can't see until it is committed (484), by the
            # landing's own reader, every change folder exempt (515 R2); 0 when git can't say.
    ''','''        # What a check reading git's index can't see until it is committed (484); 0 when git
            # can't say.
    ''')
    open(p,'w').write(s)
    p='docs/REFERENCE.md'
    s=open(p).read()
    # block 1
    a=s.index('<<<<<<< HEAD\nback to'); m=s.index('=======\n',a); e=s.index('>>>>>>> cec468bf',m); eend=s.index('\n',e)+1
    head=s[a+13:m]; mine=s[m+8:e]
    new=mine.replace('''They are read from the base branch alone, and ship, the hand gate and `factory.py check`
    still run `check`. So does a factory landing's gate, but for''','''They are read from the base branch alone, and ship, the hand gate and `factory.py check`
    still run `check`. A green `factory.py check` with nothing edited since stands for the round's gate,
    whichever of the two it would run, its attempt marked `From: check`. A factory landing's gate runs
    `check` too, but for''')
    s=s[:a]+new+s[eend:]
    a=s.index('<<<<<<< HEAD\n`commands.round_check`'); m=s.index('=======\n',a); e=s.index('>>>>>>> cec468bf',m); eend=s.index('\n',e)+1
    new='''`commands.round_check`, or `commands.round_remote` (their `Scope: round` line, which one doesn't
    say where it ran); an attempt from before `Waited:` counts in
    `seconds` alone, and the hand gate's `build/gate.md` is in neither. The round gates' `from_check`
    counts the attempts taken from a `factory.py check` (their `From: check` line, *Configuration*),
    which are in neither `seconds` nor `wait`: that run's time is the builder's own. `machine` is those changes'
    '''
    s=s[:a]+new+s[eend:]
    open(p,'w').write(s)
    E
    grep -n '^<<<<<<<\|^=======$\|^>>>>>>>' docs/REFERENCE.md plugins/factory/scripts/factory.py; sed -n 746,775p docs/REFERENCE.md
Exit: 0
Output:
    contract that `round_remote` checks what `round_check` does, and never exits 75 having judged the
    build. They are read from the base branch alone, and ship, the hand gate and `factory.py check`
    still run `check`. A green `factory.py check` with nothing edited since stands for the round's gate,
    whichever of the two it would run, its attempt marked `From: check`. A factory landing's gate runs
    `check` too, but for a change alone on the base whose
    round gate passed on the tree that lands, but for the register and its own folder (the base moved
    by the register alone, no conflict resolved while stacking, no `[commands] build` due, and no path
    outside the change folders untracked as the round ran, since a check reading `git ls-files`
    never saw it): that gate is
    reused and nothing runs, or, where the round ran `round_check` (or passed on `round_remote`),
    `commands.land_rest` runs in
    `check`'s place, told the same `SDLC_CHANGED` (checked by digest) and `SDLC_FORK`. `land_rest` is
    your contract that `round_check` and `land_rest` together check what `check` does, on the same tree
    and paths; without it a round check's gate is never reused. So nothing lands unless `check`, or
    `round_check` and `land_rest`, passed on its tree as it lands. Every factory landing gate, a
    reused one included, first scans the change folders it covers for a home path, a change cited by
    its bare number and a term in the main checkout's `.sdlc/terms.local`, and is red on a hit, with
    nothing run (`Exit: leak`). `commands.bisect_check`, when you set it beside `check`, narrows a
    factory landing train's bisect: when the tip's `check` is red, each prefix below it that the reuse
    rules don't settle runs it in `check`'s place, told the absolute path of the tip's red gate record

### Call 8

Command:
    python3 - <<'E'
    p='docs/REFERENCE.md'
    s=open(p).read()
    s=s.replace('''`check` too, but for a change alone on the base whose
    round gate passed on the tree that lands, but for the register''','''`check` too, but for a change alone on the base whose
    round gate passed on the tree that lands, but for the register''')
    open(p,'w').write(s)
    E
    uv run --group dev pytest -q -x tests/test_factory.py -k "gate" -n 2 2>&1 | tail -5; ls tests | grep -i gate
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...


    no tests ran in 0.16s
    failed_gate.py
    remote_gate.py
    round_gate.py
    test_factory_gate.py
    test_failed_gate.py
    test_gate_queue.py
    test_hand_gate.py
    test_remote_gate.py
    test_round_gate.py

### Call 9

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py tests/test_round_gate.py tests/test_factory_gate.py -n 2 2>&1 | tail -5
Exit: 0
Output:
    ........................................................................ [ 28%]
    ........................................................................ [ 57%]
    ........................................................................ [ 86%]
    .................................                                        [100%]
    249 passed in 43.65s

