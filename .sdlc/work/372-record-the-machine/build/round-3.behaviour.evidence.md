# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 35396f67-dcac-44a1-a3fc-39e39c1a0b36
Task: review

### Call 1

Command:
    ls -R .sdlc/work/372-record-the-machine && git log --oneline -8 && git status --short && echo "cpus=$SDLC_CPUS"
Exit: 0
Output:
    46f743f3 Close 370-gates-share-the-turn
    e0c17982 Let gates admitted by measured fit share or skip the gate turn
    f870aba5 File 2026-12-14-21
    a2c0b9a4 File 2026-12-14-20
    1f01bc76 Retire 2026-12-10-7
    149c7b8d Close 368-undone-wrapped-lines
    78d04383 Read a wrapped `- UNDONE:` line's disposition, as a wrapped `- RECOVER:` is read
    735c44c0 Close 366-admit-by-measured-fit
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/fixtures/close-output.json
     M tests/test_archive.py
     M tests/test_metrics.py
     M tests/test_retro.py
     M tests/test_sdlc.py
    ?? .sdlc/work/372-record-the-machine/
    cpus=1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/372-record-the-machine/.sdlc/work/372-record-the-machine && cat intent.md spec.md checks.md decisions.md
Exit: 0
Output:
    ```sh
    doc=$(awk '/^"""/{n++} n<2' scripts/metrics.py) && metrics=$(awk '/^## /{on = ($0 == "## Metrics")} on' docs/REFERENCE.md) && retro=$(awk '/^## /{on = ($0 == "## Retrospectives")} on' docs/REFERENCE.md) && printf '%s' "$doc" | grep -q 'Sdlc
    ```
    # Decisions

    - [x] R1 (person, direction): add the CPU model to 372's class hash
    - [x] R2 (person, direction): add the OS name to 372's class hash too
    - [x] D1 (builder round 1, blocking): The directions R1 and R2 (CPU model and OS name in the class hash) contradict spec R2 (the hash is of cores, memory and arch alone), R3 and the Boundaries ("never … CPU model"). Which holds? Recommend f
      - OPTION: follow R2 over R1 (spec R2, R3 and Boundaries over directions R1, R2) — matches the intent's constraint against any model string; a hash of a few well-known facts can be guessed back, so a model in it would in effect be publishe
      - OPTION: follow directions R1 and R2 over spec R2 — classes tell apart same-size machines of different speed and OS; needs you to amend spec R2, R3, the Boundaries and the intent's constraint; the line still writes neither fact, but the
      - OPTION: add only the OS name (direction R2), not the CPU model — an OS word identifies no more than arch does; still contradicts spec R2's exact hash input, so it also needs your amendment
      - WHY: the intent's constraints and the spec both rule out a model string, and the spec says to settle the class's facts before landing, since changing them later splits every class
    - [ ] D2 (builder round 1, default): Put `Sdlc-Machine` last among the lines measuring writes, so close's own `Sdlc-Base`, fixes and origin lines still follow it on the `Close` commit. Going ahead with that unless told otherwise.
      - OPTION: last of measuring's lines — no existing line moves; the spec's Design places it in `finish()`; it isn't the commit's literal last line
      - OPTION: the commit's literal last line — matches R6's wording; moves it past `Sdlc-Base`, fixes and origin, which changes how close assembles its trailers
      - WHY: the spec's Boundaries forbid changing any existing trailer's order, and its Design puts the line in `finish()`
    - [ ] D3 (builder round 1, default): Put `machine_facts()` in `scripts/closing.py` rather than `sdlc.py`, as spec R5 names it. Going ahead with that unless told otherwise.
      - OPTION: `closing.py` — passes `tests/test_modules.py`'s rule that a function only close calls lives there; tests stub `sdlc.closing.machine_facts`
      - OPTION: `sdlc.py`, as R5 says — matches the spec's name; fails that module test unless something else in `sdlc.py` calls it
      - WHY: the repo's module boundary is enforced by its tests, and R5's other terms (never raises, no subprocess, `portable`) hold either way

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/372-record-the-machine/.sdlc/work/372-record-the-machine && cat build/round-3.gate.md build/round-3.files build/round-3.md build/round-1.directed.md reviews/round-2/behaviour.md
Exit: 0
Output:
    **`checks.md`, read but not run**
    - `## The machine line is documented`: I expect exit 0. `scripts/metrics.py`'s docstring names `Sdlc-Machine`, and so does REFERENCE.md's *Metrics*. Its *Retrospectives* section names `Sdlc-Machine`, `by_class`, `gates.mix`, `core_seconds`

    **For the person at the landing**
    - **Your two directions are not built.** The class hashes cores, memory and arch only, with no CPU model or OS name. This follows the answered D1 in `decisions.md`, "follow R2 over R1", which I treat as settled. There "R2" means the spec's
    - **A complete switch of machine gets no mix note.** If every change in the last window ran on one class and every change in this one on another, each window holds one group. R12 gives no note then. I take this from the code, not from a run
    - **D2 and D3 are still open defaults.** The machine line is the last one measuring writes, not the commit's last line. `machine_facts()` is in `closing.py`, not `sdlc.py`.

    **What I didn't run**
    - The suite: `build/round-2.gate.md` records this round's gate as PASS, with scope `round`.
    - Waits and use split by class: neither script produces a wait or use row, so this path doesn't show them.
    - `retro` on this repo itself: its `retro.test_times` command runs the whole suite.
    - A machine reading on Windows or Linux: these runs were on macOS only.

    ## Evidence

    $ cd <path-to-clone>/.claude/worktrees/372-record-the-machine && sh <tmp>/tmp.Y0eKZJR0rX/scripts/e2e.sh "$PWD" <tmp>/tmp.Y0eKZJR0rX "$(uv cache dir)"
    $ cd <path-to-clone>/.claude/worktrees/372-record-the-machine && sh <tmp>/tmp.Y0eKZJR0rX/scripts/mixed.sh "$PWD" <tmp>/tmp.Y0eKZJR0rX "$(uv cache dir)"
    $ cd <path-to-clone>/.claude/worktrees/372-record-the-machine && grep -n -E 'Sdlc-Machine|by_class|gates\.mix|core_seconds|cpu_per_run|^## (Metrics|Retrospectives)' docs/REFERENCE.md scripts/metrics.py

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/372-record-the-machine && W=.sdlc/work/372-record-the-machine; cat $W/build/round-1.directed.md $W/build/round-1.md | head -80; cat $W/runs/held.md; git diff --stat; grep -n 'gates\.mix\|"mix"\|def _mix_notes\|def _mix_text' docs/REFERENCE.md scripts/retro.py
Exit: 0
Output:
     docs/FEATURES.md                 |   1 +
     docs/REFERENCE.md                |  32 +++-
     scripts/closing.py               |  86 ++++++++++-
     scripts/metrics.py               |  66 ++++++++
     scripts/retro.py                 | 315 +++++++++++++++++++++++++++++++++++----
     tests/fixtures/close-output.json |  15 +-
     tests/test_archive.py            | 101 ++++++++++++-
     tests/test_metrics.py            |  58 +++++++
     tests/test_retro.py              | 196 ++++++++++++++++++++++++
     tests/test_sdlc.py               |  53 +++++++
     10 files changed, 878 insertions(+), 45 deletions(-)
    docs/REFERENCE.md:1811:span two or more. `gates.mix` holds a note per gate kind whose median moved 20% or more since the
    scripts/retro.py:1485:def _mix_notes(window: dict, previous: dict | None) -> list[dict]:
    scripts/retro.py:1515:            "mix": (not followed) if compared else None,
    scripts/retro.py:1637:    duration figures split by class only when mixed, and `gates.mix` notes a trend the machine
    scripts/retro.py:1690:            "mix": _mix_notes(_gate_seconds(found, recs), before_seconds),
    scripts/retro.py:2728:              for note in pipeline["gates"].get("mix") or []]  # fmt: skip
    scripts/retro.py:2776:def _mix_text(note: dict, said: str) -> str:
    scripts/retro.py:2790:    if note["mix"] is False:
    scripts/retro.py:2798:    if note["mix"] is None:

### Call 5

Command:
    sed -n 1480,1530p scripts/retro.py; sed -n 2720,2815p scripts/retro.py; sed -n 1795,1830p docs/REFERENCE.md; grep -n 'Sdlc-Machine\|Sdlc-Runtime' docs/REFERENCE.md; git diff docs/REFERENCE.md
Exit: 0
Output:
     Numbers, model words and `R<n>` ids only. When building it fails, the line is left out and
     `Sdlc-Coverage` gains ` spec=failed`; the close still lands.

    +The machine the change ran on goes on a line of its own, on every `Close` commit of a change that
    +isn't dropped, built by the factory or by hand, last of the lines measuring writes: `Sdlc-Machine:
    +cores=<n> mem_gb=<n> arch=<word> class=<8 hex>`. `cores` is the machine's logical cores, `mem_gb`
    +its whole GiB of physical memory and `arch` one word (`arm64`, `x86_64`); `class` is the first 8
    +hex digits of the SHA-256 of the cores, the memory rounded to the nearest power of two and the
    +arch, so two readings of one machine agree and the class says no more than the line does. It
    +never names a host, user, path or CPU model. A fact that couldn't be read is left out, never 0,
    +and the class is written only when all three were read. It is the machine close runs on, which
    +stands for the change's: every timed record close reads counts only while this clone's ledger
    +vouches for it, so a clone moved between machines mid-change, or on a disk two machines share, is
    +the limit of it. A partial reading adds ` machine=partial` to `Sdlc-Coverage`, none read
    +` machine=none` and no line, and a failure ` machine=failed` and no line. A `Close` commit without
    +it is machine unknown, never a class, and never guessed.
    +
     Where a change started is recorded as `Sdlc-Base: <sha>`: the base branch's tip just before close
     merged it, which close keeps in `refs/sdlc/base/<branch>` between its runs and removes with the
     branch. Retro's sizes, the rework `final` counts and `bugs --introduced` measure a change from

### Call 6

Command:
    S=$(mktemp -d) && cat > "$S/mix.py" <<'EOF'
    import importlib.util, sys
    spec = importlib.util.spec_from_file_location("retro_x", sys.argv[1])
    r = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(r)
    a, b, u = "aaaa1111", "bbbb2222", r.UNKNOWN_MACHINE
    def gates(groups): return {"round": groups}
    for label, now, last in [
        ("machine mix", {a: [100, 200, 200, 200], b: [200]}, {a: [100, 100, 100], b: [200]}),
        ("followed", {a: [200, 200], b: [200]}, {a: [100, 100], b: [200]}),
        ("none in both", {a: [200], b: [200]}, {u: [100, 100]}),
    ]:
        for note in r._mix_notes(gates(now), gates(last)):
            print(label, "mix=", note["mix"], "->", r._mix_text(note, "round"))
    EOF
    python3 -B "$S/mix.py" "$PWD/scripts/retro.py"; echo "exit=$? S=$S"
Exit: 0
Output:
    Traceback (most recent call last):
      File "<tmp>/tmp.YnQY0th9ut/mix.py", line 4, in <module>
        spec.loader.exec_module(r)
      File "<frozen importlib._bootstrap_external>", line 850, in exec_module
      File "<frozen importlib._bootstrap>", line 228, in _call_with_frames_removed
      File "<path-to-clone>/.claude/worktrees/372-record-the-machine/scripts/retro.py", line 32, in <module>
        import tomllib
    ModuleNotFoundError: No module named 'tomllib'
    exit=1 S=<tmp>/tmp.YnQY0th9ut

### Call 7

Command:
    S=<tmp>/tmp.YnQY0th9ut; uv run --group dev python -B "$S/mix.py" "$PWD/scripts/retro.py"
Exit: 0
Output:
    machine mix mix= False -> - Round gates: 100% slower than the last window: class aaaa1111 100% slower, class bbbb2222 flat.
    followed mix= False -> - Round gates: 100% slower than the last window: class aaaa1111 100% slower, class bbbb2222 flat.
    none in both mix= None -> - Round gates: 100% slower than the last window; no class ran in both windows, so whether the machine mix made it can't be told; attempts this window class aaaa1111 50%, class bbbb2222 50%, the last machine unknown

### Call 8

Command:
    S=<tmp>/tmp.YnQY0th9ut; sed -i '' 's/{a: \[100, 200, 200, 200\], b: \[200\]}, {a: \[100, 100, 100\], b: \[200\]}/{a: [100], b: [200, 200, 200]}, {a: [100, 100, 100], b: [200]}/' "$S/mix.py" && uv run --group dev python -B "$S/mix.py" "$PWD/scripts/retro.py"
Exit: 0
Output:
    machine mix mix= True -> - Round gates: 100% slower than the last window, from the machine mix: no class moved as much (class aaaa1111 flat, class bbbb2222 flat); attempts this window class aaaa1111 25%, class bbbb2222 75%, the last class a
    followed mix= False -> - Round gates: 100% slower than the last window: class aaaa1111 100% slower, class bbbb2222 flat.
    none in both mix= None -> - Round gates: 100% slower than the last window; no class ran in both windows, so whether the machine mix made it can't be told; attempts this window class aaaa1111 50%, class bbbb2222 50%, the last machine unknown

### Call 9

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "machine or class or mix or per_core"
Exit: 0
Output:
    ..............                                                           [100%]
    14 passed, 339 deselected in 48.12s

### Call 10

Command:
    uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    ..................                                                       [100%]
    18 passed in 27.21s

### Call 11

Command:
    S=<tmp>/tmp.YnQY0th9ut; uv run --group dev python -B "$S/mix.py" "$PWD/scripts/retro.py"
Exit: 0
Output:
    machine mix mix= True -> - Round gates: 100% slower than the last window, from the machine mix: no class moved as much (class aaaa1111 flat, class bbbb2222 flat); attempts this window class aaaa1111 25%, class bbbb2222 75%, the last class a
    followed mix= False -> - Round gates: 100% slower than the last window: class aaaa1111 100% slower, class bbbb2222 flat.
    none in both mix= None -> - Round gates: 100% slower than the last window; no class ran in both windows, so whether the machine mix made it can't be told; attempts this window class aaaa1111 50%, class bbbb2222 50%, the last machine unknown

