# Evidence: build/land-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7a18029a-7da8-41c0-8c57-0a770bc397c4
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/scripts/landing.py
Exit: 0
Output:
    855:<<<<<<< HEAD
    860:=======
    872:>>>>>>> 382774c4 (Acceptance checks compare against the change's own base, even when stacked in a train)

### Call 2

Command:
    git show d7e9fc1d0e40e8a22c045ae063b4f53f931b0994 -- plugins/factory/scripts/landing.py; git show 69a72409d7005589285ed0e2aaa8ae10758426b9 -- plugins/factory/scripts/landing.py
Exit: 0
Output:
    @@ -1359,7 +1376,8 @@ def land_signals(
         in a batch at all, only by hand (`excluded`): what `sdlc.py preflight` reads of its risk, its
         notes, its checks, its skills' cases and its issues, and what the run left in its folder,
         a resolved conflict no reviewer has seen among it (`resolution_signals()`), its acceptance
    -    checks only when they haven't passed on the build as it stands (`land_parts()`, 308 D3),
    +    checks only when they haven't passed on the build as it stands (`land_parts()`, 308 D3) or
    +    one carries a `warning` (511 R7),
         each hold autopilot recorded on it (`autopilot_holds()`), and a red CI on
         the base branch's tip (preflight's `ci`), and what the build doesn't follow yet
         (`unbuilt_signals()`, 456 R7). The exclusions
    @@ -1467,6 +1485,9 @@ def land_signals(
         # them again as stacked.
         if n := sum(not c["passed"] for c in parts["checks"]):
             add("checks", f"acceptance checks to run: {n}")
    +    # A check comparing against `git merge-base` can fail as stacked (511 R7): a line of the same
    +    # kind, never an exclusion.
    +    add("checks", *(c["warning"] for c in parts["checks"] if c.get("warning")))
         if n := len(parts["person"]):
             add("person", f"person's steps to run or confirm: {n}")
         # The approver's notes, which only the person's yes records as seen (465 R3): a batch holding

### Call 3

Command:
    git show HEAD:plugins/factory/scripts/landing.py | grep -n -E "def land_shown|def land_blocks|each passed one saying"; git log --oneline -3 HEAD
Exit: 0
Output:
    839:def land_shown(batch: list[dict]) -> str:
    843:    has: its checks (each passed one saying so), its person's steps, its cases and their cap,
    722da0b5 Close 508-supervisor-reads-less
    81bb84e0 The supervisor reads less: a new order of picks, orienting.md printed by its hook, and build and land split into a core and side files
    c5d92be7 File 2026-12-21-8

### Call 4

Command:
    cd plugins/factory/scripts; grep -n "land_blocks\|blocks" landing.py | head -30; git show 69a72409 --stat | head; git show 382774c4 -- plugins/factory/scripts/landing.py | grep -n "land_blocks"
Exit: 0
Output:
    861:    """What the batch's question calls `as shown`, each change's block of `land_blocks()` one blank
    863:    return "\n\n".join(land_blocks(batch))
    866:def land_blocks(batch: list[dict]) -> list[str]:
    885:    blocks = []
    937:        blocks.append("\n".join(lines))
    938:    return "\n\n".join(blocks)
    commit 69a72409d7005589285ed0e2aaa8ae10758426b9
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Mon Dec 21 22:35:16 2026 +0800

        Acceptance checks compare against the change's own base, even when stacked in a train

        A change's `checks.md` often holds a check that compares the change with where it began: "the invariants section is unchanged", "only docstrings change in the scripts", "every command the old skill ran is still said". See .sdlc/work/511-checks-know-their-base

        Shown at landing:
        - `plugins/factory/scripts/landing.py` is a `[review] sensitive` path, and this change edits it (R7). It adds a `warning` per check and one `checks` signal line, never an exclusion — the landing question should show it as a touched sens

### Call 5

Command:
    git show d7e9fc1d --stat | head -20; git show d7e9fc1d | grep -n "land_blocks"; git show 382774c4 --stat | head -5; git log --oneline -8 --all -S"land_blocks" -- plugins/factory/scripts/landing.py
Exit: 0
Output:
        How to recover:
        - defaults/PRODUCT.md: fix forward: a revert doesn't reach a host that already took the `## Horizon` block, and the block is inert. A follow-up change would remove the block from `defaults/PRODUCT.md`, run `sdlc.py record`, and tell hos

        Shown at landing:
        - Two minor nits are still open, and no `notes.md` carries them. (1) `skills/retro/SKILL.md:477` has a reworded line that runs past the file's wrap width (code reviewer). (2) `docs/REFERENCE.md:1582` lists "its **Horizon**" before "its
        - `defaults/` is `[review] irreversible`. A host whose setup took the new `## Horizon` block keeps it after a revert. That is harmless, since nothing reads it.

        Refs #512
        Sdlc-Landed: by=person

     .sdlc/PRODUCT.md                                   |   8 +
     .sdlc/setup.json                                   |   5 +-
    commit 382774c46315a4f1a6c49d1867ceeff84c69ac0a
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Mon Dec 21 22:35:16 2026 +0800

        Acceptance checks compare against the change's own base, even when stacked in a train
    8a6794f92 The landing's question leads with what changed since the last one shown
    973d19cd7 The landing's question leads with what changed since the last one shown

### Call 6

Command:
    git merge-base --is-ancestor 8a6794f92 HEAD && echo ancestor || echo not; git show 382774c4:plugins/factory/scripts/landing.py | grep -n "def land_blocks\|def land_shown"; git show 382774c4^:plugins/factory/scripts/landing.py | grep -n "def land_blocks"; git show HEAD:plugins/factory/scripts/landing.py | sed -n 836,842p; git log --oneline -3 8a6794f92
Exit: 0
Output:
    not
    855:def land_shown(batch: list[dict]) -> str:
    861:def land_blocks(batch: list[dict]) -> list[str]:
    846:def land_blocks(batch: list[dict]) -> list[str]:
        }


    def land_shown(batch: list[dict]) -> str:
        """What the batch's question calls `as shown`, for the dialog to show beside its yes: each
        change by its name and intent's title, its approver's impact (or none proposed) right under
        it (275 R1), then each part `land_parts()` gives it, only those it
    8a6794f9 The landing's question leads with what changed since the last one shown
    483aa447 Close 506-status-leaves-out-taken-nits
    3e993046 Status leaves out the nits an open change already takes

### Call 7

Command:
    python3 - <<'E'
    p="plugins/factory/scripts/landing.py"
    s=open(p,encoding="utf-8").read()
    a=s.index("<<<<<<< HEAD\n")
    b=s.index(">>>>>>> 382774c4")
    e=s.index("\n",b)+1
    new='''    """What the batch's question calls `as shown`, for the dialog to show beside its yes: each
        change by its name and intent's title, its approver's impact (or none proposed) right under
        it (275 R1), then each part `land_parts()` gives it, only those it
        has: its checks (each passed one saying so, and a check's `warning` on the line after its
        command, 511 R7), its person's steps, its cases and their cap,
    '''
    open(p,"w",encoding="utf-8",newline="\n").write(s[:a]+new+s[e:])
    E
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)|land_blocks' plugins/factory/scripts/landing.py; grep -n "warning" plugins/factory/scripts/landing.py | head -20
Exit: 0
Output:
    628:def warnings_by_check(checks: list[dict], warnings: list[str]) -> dict[str, str]:
    629:    """Each of `sdlc.py`'s `warnings` for a change's `checks` (511 R6, R7), by the check it names:
    630:    a warning starts `checks.md: ## <name>: `, matched to the longest name that fits, so a name
    634:    for warning in warnings:
    635:        name = next((n for n in names if warning.startswith(f"checks.md: ## {n}: ")), None)
    637:            out.setdefault(name, warning)
    644:    (`_accept_state()`, 308 R11; after a refused commit too, 308 D3), and its `warning`, the
    645:    line `sdlc.py` wrote of it, else None (`warnings_by_check()`, 511 R7), its person's steps
    705:    warned = warnings_by_check(checks, (pre.get("checks") or {}).get("warnings") or [])
    708:                    "warning": warned.get(c["name"])} for c in checks],
    858:    has: its checks (each passed one saying so, and a check's `warning` on the line after its
    883:            + (f"\n  warning: {k['warning']}" if k.get("warning") else "")
    1380:    one carries a `warning` (511 R7),
    1490:    add("checks", *(c["warning"] for c in parts["checks"] if c.get("warning")))
    1720:    cfg, warnings = factory.load_config(root)
    1792:        "warnings": warnings,

### Call 8

Command:
    uv run --group dev pytest -q -n 2 tests -k "landing or land_shown or land_signals or warning" -x 2>&1 | tail -5
Exit: 0
Output:
    ......s..s..........ss..............s................................... [ 47%]
    ........................................................................ [ 71%]
    ........................................................................ [ 95%]
    .............                                                            [100%]
    287 passed, 14 skipped in 107.88s (0:01:47)

