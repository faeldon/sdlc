I've written `plan.md` and built the parts that don't depend on what goes into the class hash. I stopped before the rest, because your two directions contradict the approved spec and that needs your answer before I go on.

**The conflict.** Your directions in `decisions.md` say to add the CPU model (R1) and the OS name (R2) to the class hash. The spec's R2 fixes the hash input as `cores=<n> mem=<bucket> arch=<word>`. Its R3 and its Boundaries ("Never: write … CPU model") rule out the CPU model, and so do the intent's constraints ("no … model string"). I didn't build over the spec and didn't edit `spec.md`. So the hash and everything that writes the line (spec R1–R3, R5–R8) are not built yet. Docs and the acceptance check (R14, R15) wait too, since they describe the hash.

**Built so far** (the tree works; nothing committed):
- **Reading the line back (R4):** `parse_trailers()` reads `Sdlc-Machine` and keeps `class=` as text, so `01234567` keeps its leading zero. New test `test_a_machine_class_reads_back_as_written` failed first (the class came back as an int), then passed.
- **The retrospective by machine class (R9–R13), in `scripts/retro.py`:**
  - The pipeline now lists `classes`. Changes with no class, from before the line or read only in part, count only in `unknown`; none is ever guessed.
  - The gate, wait and use figures gain `by_class` only when they span two or more groups.
  - Gates gain `core_seconds` and use steps gain `cpu_per_run`.
  - `gates.mix` notes a pooled move of 20% or more and says whether the machine mix caused it.
  - The Speed text gains a `Machines:` line, a line per group, core-seconds and the mix notes.
  - Five new tests, one per requirement (R9–R13). Four failed on missing keys before the code existed. The fifth, R13's text test, I only saw pass.
- **One existing test changed:** in `test_pipeline_use_per_step`, two exact dicts gain `cpu_per_run` (400.0 and 120.0), as R11 requires.
- **`plan.md`:** one departure is recorded. `_mix_notes()` takes each window's attempt seconds by group, not the two gate dicts the spec's Design names, because a window on one machine has no `by_class` to read its group from.

**Test runs:**
- The retrospective tests this work touches: 23 passed.
- The R4 test plus `tests/test_feature_map.py`: 11 passed.
- `ruff check` and `ruff format --check` on the four changed files are clean.
- Earlier, all of `test_retro.py`, `test_metrics.py` and `test_feature_map.py` passed (593). That run isn't cited below: it used two workers against my one-core share, and a later edit only split a line in a new test. The gate's result will be in `build/round-1.gate.md`.

Nothing left in `notes.md`. If you go with your directions: macOS can read the CPU model without a subprocess (as spec R5 requires) through `ctypes` `sysctlbyname`, Linux from `/proc/cpuinfo` and Windows from `winreg`, each imported inside the function.

- DECISION: [blocking] The directions R1 and R2 (CPU model and OS name in the class hash) contradict spec R2 (the hash is of cores, memory and arch alone), R3 and the Boundaries ("never … CPU model"). Which holds? Recommend follow R2 over R1: keep the spec's class.
  - OPTION: follow R2 over R1 (spec R2, R3 and Boundaries over directions R1, R2) — matches the intent's constraint against any model string; a hash of a few well-known facts can be guessed back, so a model in it would in effect be published in every public `Close` commit; two same-size machines of different speed share a class
  - OPTION: follow directions R1 and R2 over spec R2 — classes tell apart same-size machines of different speed and OS; needs you to amend spec R2, R3, the Boundaries and the intent's constraint; the line still writes neither fact, but the class can be guessed back to them
  - OPTION: add only the OS name (direction R2), not the CPU model — an OS word identifies no more than arch does; still contradicts spec R2's exact hash input, so it also needs your amendment
  - WHY: the intent's constraints and the spec both rule out a model string, and the spec says to settle the class's facts before landing, since changing them later splits every class

## Evidence

$ uv run --group dev pytest -q tests/test_retro.py -k "machine or class or mix or per_core or pipeline"
$ uv run --group dev pytest -q tests/test_metrics.py::test_a_machine_class_reads_back_as_written tests/test_feature_map.py
$ uv run --group dev ruff check scripts/retro.py scripts/metrics.py tests/test_retro.py tests/test_metrics.py && uv run --group dev ruff format --check scripts/retro.py scripts/metrics.py tests/test_retro.py tests/test_metrics.py

I've finished the build: every `Close` commit of a landed change now gets an `Sdlc-Machine` line, and the retrospective splits its gate, wait and use durations by machine class. The class is the spec's hash of cores, memory and arch, per your answer to D1 (follow R2 over R1). So your directions to add the CPU model and the OS name are not built. The full gate passed: 6018 passed, 62 skipped, plugin validation passed, exit 0. That run finished in the background, so it isn't cited below. The named runs are, and everything is left uncommitted.

**What I built**
- **The line (R1–R4):** `machine_trailer()` writes only the facts it could read, never a missing one as 0. A `class` is written only when all three are known. `machine_class()` rounds memory to the nearest power of two, so 15 and 16 GB share a class. The arch word is cleaned so no path or space survives in the line. Reading the line back keeps the class as text, so `01234567` stays `01234567`.
- **Reading the machine (R5):** `machine_facts()` never raises and starts no subprocess. On Windows it imports `ctypes` inside the function. Its test is marked `portable`.
- **Close writes it (R6–R8):** the line goes on hand-built and factory changes, never on a `Drop` commit. A bad reading adds ` machine=partial`, ` machine=none` or ` machine=failed` to `Sdlc-Coverage` and leaves every other line as it was.
- **The retrospective (R9–R13):**
  - A change from before the line, or with only a partial reading, counts as `unknown` and is never guessed into a class.
  - Gate, wait and use figures gain `by_class` only when there are two or more groups. Gates gain `core_seconds` and use steps gain `cpu_per_run`.
  - `gates.mix` flags a gate median move of 20% or more and says when the machine mix, not the process, caused it.
  - The report's Speed section prints all of this.
- **Docs (R14, R15):** a FEATURES bullet, the contract in `metrics.py`'s docstring and REFERENCE's *Metrics* and *Retrospectives*, and the acceptance check `## The machine line is documented` in `checks.md`. I made sure the check fails when the text is removed.

**Tests:** 11 new tests, one per requirement, from R1 to R7 and R9 to R13. Each failed for the expected reason before its code, except the Speed-text test (R13), which I only saw pass.

**Existing tests changed:**
- `test_close_times_a_factory_change_from_its_run_files` now finds its lines by prefix (R8).
- `close-output.json` gains `Sdlc-Machine: <machine>` after `Sdlc-Runtime` in its four landed runs, and `_normal()` masks the line's values. I edited the fixture with a script after checking it round-trips byte for byte.
- `test_pipeline_use_per_step` gains `cpu_per_run` (R11).

**Where the build departs from the spec** (each recorded in `plan.md`):
- **`machine_facts()` lives in `scripts/closing.py`, not `sdlc.py`.** The repo's module test requires a function only close calls to live there. Tests stub `sdlc.closing.machine_facts`.
- **The line is the last one measuring writes, not the commit's last line.** Close adds its own `Sdlc-Base`, fixes and origin lines afterwards, so those still follow it. Making it truly last would mean moving close's own lines.
- **`_mix_notes()` takes each window's attempt seconds by group, not the two gate dicts the spec's Design describes.** A one-group window has no `by_class` to read its group from.
- **New `_last_lines()` helper in `closing.py`:** it joins the `Sdlc-Use` and `Sdlc-Machine` lines so `measure_change` stays under the 100-line limit.
- **Retro's attempts helper is `_kind_attempts`:** `_gate_attempts` is already a `factory_records.py` name, which the module test forbids `retro.py` from defining.

Once, I used `sed -i ''` to add an import, against the build instructions. It left no stray file.

Nothing is left in `notes.md`.

- UNTESTABLE: none
- DECISION: [default] Put `Sdlc-Machine` last among the lines measuring writes, so close's own `Sdlc-Base`, fixes and origin lines still follow it on the `Close` commit. Going ahead with that unless told otherwise.
  - OPTION: last of measuring's lines — no existing line moves; the spec's Design places it in `finish()`; it isn't the commit's literal last line
  - OPTION: the commit's literal last line — matches R6's wording; moves it past `Sdlc-Base`, fixes and origin, which changes how close assembles its trailers
  - WHY: the spec's Boundaries forbid changing any existing trailer's order, and its Design puts the line in `finish()`
- DECISION: [default] Put `machine_facts()` in `scripts/closing.py` rather than `sdlc.py`, as spec R5 names it. Going ahead with that unless told otherwise.
  - OPTION: `closing.py` — passes `tests/test_modules.py`'s rule that a function only close calls lives there; tests stub `sdlc.closing.machine_facts`
  - OPTION: `sdlc.py`, as R5 says — matches the spec's name; fails that module test unless something else in `sdlc.py` calls it
  - WHY: the repo's module boundary is enforced by its tests, and R5's other terms (never raises, no subprocess, `portable`) hold either way

## Evidence

$ uv run --group dev pytest -q tests/test_metrics.py -k machine
$ uv run --group dev pytest -q tests/test_sdlc.py::test_machine_facts_never_raises
$ uv run --group dev pytest -q tests/test_archive.py -k "machine or times_a_factory_change or close_output"
$ uv run --group dev pytest -q tests/test_retro.py -k "machine or class or mix or per_core or pipeline"
$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_windows.py tests/test_nothing_local.py tests/test_modules.py
$ uv run --group dev pytest -q -m portable
$ sh -c "$(awk '/^```sh$/{f=1;next} /^```$/{f=0} f' .sdlc/work/372-record-the-machine/checks.md)"
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
