DECISION: READY

**Why:** Every requirement R1–R11 has a test that would fail without it. The round-1 reviewers (code, test, behaviour, docs, ui, ux) all gave PASS, and the gate record is green. The memory figures sit apart from the pinned `memory_pressure()` and are read only for display, so no ratio can reach an admission path. The board look that needs a browser is the spec's own Verification step for a person, and no test the repo could run stands in for it.

**Open items:** None. No CHANGE is unresolved.
- Minor nits that are not in `notes.md`:
  - code reviewer, `factory.py:7495`: on macOS, a failed pressure-level `sysctl` also drops the memory figures.
  - code reviewer, `factory.py:7487`: `vm.swapusage` is parsed with `[\d.]+`, which a decimal-comma locale would fail.
  - docs reviewer: a very long joined line at `REFERENCE.md:1273`.
  - docs reviewer: `FEATURES.md:173` still says "the CPU load".
- None of these would stop a later run.

**Decisions to confirm:**
- CONFIRM: D1: The build assumed the bar's fill colours `--bar-cpu` #4a6a86 and `--bar-mem` #8a4fa3 (light), and #8fb3d1 and #d0a2e6 (dark). R8 asks only for a colour per class in each theme. The ui and ux reviewers found both themes define them, and the person's yes at the landing is enough because they will see the colours in the board look.

**For the person at ship:**
- Look first at the board look in the spec's Verification:
  - Run `sdlc.py board` with `[machine] slots` at 18 and at 10 while a step holds slots.
  - Check that the bar and `cpu …× · mem …×` end under the last cell, including in a narrowed window.
  - Read each hover.
  - No screenshot showed a populated, over-1×, critical or stale strip, so those states were judged from the code alone.
- Then read `plugins/factory/scripts/factory.py`: `figures_of()`, `memory_figures()` and `_read_memory()`.
- Then read `scripts/board.html`: `machineLine()` and the `.m-gauge` CSS.
- No published interface needs the person's approval. The new `mem_*` keys in `MACHINE_READING` are additive, and an older reading still reads.

- IMPACT: patch — the Machine strip now shows memory beside CPU, with a bar as wide as its meter. Nothing anyone must change, and no new capability beyond a better display.

There are no unticked items in `notes.md`, which does not exist, so there are no UNDONE lines.
