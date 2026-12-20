VERDICT: PASS

## Notes

I found nothing Critical or High. The change only moves code: 55 functions go from `factory.py` into `plugins/factory/scripts/machine_pool.py`, and every caller now reaches them through the new module. It adds no input, no external command, no permission and no dependency.

**Where outside data comes in, and what changed there.** The moved code touches three outside sources:
- **Machine readings.** It runs the platform's memory-pressure, figures and process-list commands. All three `subprocess.run` calls (`machine_pool.py:1059`, `:1159`, `:1259`) still use fixed argument lists from `factory.MACOS_PRESSURE`, the figures commands and `factory.PROCESS_LIST`. None uses `shell=True`, all set `stdin=DEVNULL`, and all keep their timeouts and `encoding="utf-8", errors="replace"`. A failed reading still returns `None` rather than raising.
- **Ticket, hold and urgent files in the git common dir.** These are read by `read_ticket`, `read_hold` and `read_urgent`, which are unchanged. A file that won't parse still reads as `None` or an empty set. The lock and write primitives (`_try_lock`, `_unlock`, `_write_atomic`, `_record_write`) stay in `factory.py`, so how the locks work is untouched.
- **The `[machine]` config.** `_machine()` still reads it, as before.

**STRIDE.** Nothing is open to tampering or spoofing that wasn't before. The module is loaded from beside `factory.py` (`Path(__file__).resolve().parent / "machine_pool.py"`), the same way `parking.py` and `holding.py` are, so it gives no new way to load someone else's code. It writes nothing to logs or records that wasn't written before. The slot wait clocks are unchanged, so no new way to stall the machine. No step gained privileges.

**Sensitive paths.** `landing.py` has one edit: `factory.machine_slots(` becomes `factory.machine_pool.machine_slots(` in `cmd_precheck`. `autopilot.py` is unchanged byte for byte.

**What I checked and ran:**
- Read `intent.md`, `spec.md` and `decisions.md`. D1 is open; it is a default about how the move's own checks are worded and has no security side.
- Read `build/round-1.gate.md`: PASS, `./check.sh --round`, exit 0.
- Read the diffs of every file that isn't a test.
- `uv run --quiet python .sdlc/work/491-machine-module/move_check.py`: "against HEAD: 671 definitions, 0 problems", exit 0. Allowing only for how names are reached, every moved function parses the same as before. `factory.py`'s other top-level statements are unchanged, and `landing.py` matches except for the one reach.
- `uv run --quiet python .sdlc/work/491-machine-module/reach_check.py`: "against HEAD: 93 files, 0 problems", exit 0.
- A one-off AST scan, run with `-I` from `/tmp/491_reach.py` (written outside the repo), looked for two kinds of stale reach:
  - `factory.<moved name>` left in any factory script: none.
  - `factory.<name>` in the module where `factory.py` doesn't define the name: none. The scan flagged `_READING`, `_LAST_READING` and `DEFAULTS` at first, but those are annotated globals at `factory.py:6482`, `:6485` and `:260`. A stale reach would only crash the call (fail closed), but there are none.
- The module's only top-level assignment is `factory = None`. Its imports are all standard library, with platform modules still imported inside the functions that use them.

**Done well:** the move is checked against the base's AST rather than by reading it, and the new test `test_every_factory_script_is_checked_for_windows` stops a split-out file from quietly missing the encoding and import checks.

**Low/Info:** `.sdlc/function-heat.py`'s `TOP` drops from 11 to 10, which the spec allows. It only changes a retrospective indicator, with no security effect.
