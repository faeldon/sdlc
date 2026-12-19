# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 8d67a346-2e1c-44c1-affe-6bff14e9badc
Task: review

### Call 1

Command:
    cd .sdlc/work/464-*/ && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Seconds: 224.2
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/464-machine-strip-reads-cpu-and-memory-alike && sed -n 80,200p .sdlc/work/464-*/spec.md; grep -n "mem ok\|cpu 11.7/10\|mem ok · 3m ago" plugins/factory/MACHINE.md docs/REFERENCE.md scripts/board.html | head
Exit: 0
Output:
    ## Alternatives rejected

    - **Used over total memory.** Memory in use never passes the total, because macOS compresses and every platform swaps the excess. So it would hide exactly the overflow the CPU ratio shows (intent, Problem).
    - **Returning figures, or the level, from `memory_pressure()`.** It is pinned source-for-source to the hand gate's copy, and it is the wait rule's input. Widening it would touch the wait path the constraints fix. A separate `memory_figures(
    - **`host_statistics64` through `ctypes` on macOS.** It saves a subprocess but depends on Mach's `vm_statistics64` struct layout, which a reader can't check against anything. `vm_stat`'s text is stable, the pressure reading is already a sub
    - **Setting the bar's cap in px from JS (`m.slots × 30 − 2`).** That copies the cell size and gap out of the CSS into the script, where the two drift. A shared gauge, with the cap computed from one `--slots` value in CSS, keeps the numbers
    - **Two bars, one per resource.** The intent asks for one bar, filled by what binds. A second bar would put back the clutter the one-line heading removes.
    - **Removing the bar** (the subtraction). The bar is where the factory's booking and the machine's load are seen to disagree (6 of 10 slots at 4.3×), which the intent names as the useful signal. Removing the fixed width, not the bar, is the
    - **Recording GB.** Rounding at write time loses what a later reader might want. Bytes are exact, and display is the reader's.
    - **Per-step peak memory in the machine history.** This is the entry's "later step". It changes `MACHINE_USE`'s rows and `retro`'s reading of them, and is a change of its own.

    ## Verification

    - `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict`, all green, with the collected count above zero.
    - `uv run --group dev pytest -q tests/test_board.py tests/test_gate_queue.py tests/test_machine.py tests/test_hand_gate.py tests/test_factory_gate.py`: green.
    - `uv run --group dev pytest -q -m "real_memory and portable" -k figures`: passes on this macOS machine, reading real figures. CI runs the same test on Windows and Linux.
    - `sh` of the change's `checks.md` section *The docs no longer quote the old strip*: exits 0.
    - The person's look, which isn't a requirement's check because no layout engine runs in the suite:
      1. Run `uv run --quiet --script scripts/sdlc.py board` with `[machine] slots` at 18, then at 10, while a factory step holds slots.
      2. In the browser, check that the bar's right end sits under the last cell's right edge at both sizes, and when the window is narrowed.

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/464-machine-strip-reads-cpu-and-memory-alike && python3 plugins/factory/scripts/factory.py --help >/dev/null 2>&1; python3 - <<'E'
    import importlib.util
    s=importlib.util.spec_from_file_location("f","plugins/factory/scripts/factory.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    print(m.memory_figures())
    E
Exit: 1
Output:
    Traceback (most recent call last):
      File "<stdin>", line 2, in <module>
      File "<frozen importlib._bootstrap_external>", line 850, in exec_module
      File "<frozen importlib._bootstrap>", line 228, in _call_with_frames_removed
      File "plugins/factory/scripts/factory.py", line 130, in <module>
        import tomllib
    ModuleNotFoundError: No module named 'tomllib'

### Call 4

Command:
    uv run --quiet --python 3.12 python - <<'E'
    import importlib.util
    s=importlib.util.spec_from_file_location("f","plugins/factory/scripts/factory.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    print(m.memory_figures())
    E
Exit: 0
Output:
    {'wanted': 28057824133, 'has': 34359738368, 'parts': {'in_use': 14537883648, 'compressed': 13307478016, 'compressor': 6171705344, 'swapped': 212462469}, 'critical': False}

### Call 5

Command:
    uv run --group dev pytest -q -m "real_memory and portable" -k figures -p no:cacheprovider 2>&1 | tail -5
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 7207 deselected in 1.41s

