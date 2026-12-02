VERDICT: CHANGES

- CHANGE: .sdlc/work/237-share-the-machine/checks.md:12: the first `grep -q 'pytest -n "${SDLC_CPUS:-auto}"' docs/REFERENCE.md` returns 1 on this machine's grep, so `accept` would fail. BSD grep treats the `$` before `{` as an anchor in a basic regex, although the line is in REFERENCE.md at line 240. Use `grep -qF` or `[$]{SDLC_CPUS:-auto}`. The `grep -q 'pytest -n "${SDLC_CPUS:-auto}"'` line in the README check has the same problem if it reaches `plugins/factory/README.md`; as written it checks only REFERENCE.md.

## Notes

- Gate: `round-1.gate.md` reads `GATE: PASS`, exit 0. I did not run the suite again.
- The named tests for share, memory and pressure (54 selected across the factory gate, factory park, autopilot and hand-gate files) all pass.
- The end-to-end path is the gate and the hand gate under `SDLC_CPUS` with a memory wait. Only the tests exercise it. I did not start a real gate, because that would run the whole suite.
- The one check in `checks.md`, "The docs name the share and the memory wait (R14)":
  - Seven of its eight greps pass when I ran each against the files. I ran the greps' patterns directly and did not run `checks.md` itself.
  - The `pytest -n "${SDLC_CPUS:-auto}"` grep does not pass here, so I expect the whole check to exit 1. The text is present in the doc, so only the check's pattern needs fixing.
- I did not run `check.sh` by hand with `SDLC_CPUS` set, because that runs the whole suite. I only read `check.sh`, which has `-n "${SDLC_CPUS:-auto}"` as R13 requires.

## Evidence

$ head -8 .sdlc/work/237-share-the-machine/build/round-1.gate.md
GATE: PASS

## Attempt 1

Verdict: PASS
Command: ./check.sh
Build: 5862566e5e56ff96
Exit: 0
exit: 0

$ uv run --quiet --group dev pytest -q -p no:cacheprovider -k "share or memory or pressure" tests/test_factory_gate.py tests/test_factory_park.py tests/test_autopilot.py tests/test_hand_gate.py | tail -8
......................................................                   [100%]
54 passed, 208 deselected in 5.57s
exit: 0

$ grep -n 'The machine.s share: `SDLC_CPUS`' docs/REFERENCE.md
226:### The machine's share: `SDLC_CPUS`
exit: 0

$ grep -c (the other seven check patterns, each against its file)
0, 1, 1, 3, 1, 1 and 2 matches, in the check's order. The first is the `pytest -n` pattern (0 matches).
exit: 0

$ grep -n 'SDLC_CPUS:-auto' docs/REFERENCE.md
240:pytest -n "${SDLC_CPUS:-auto}"
exit: 0

$ grep -q 'pytest -n "${SDLC_CPUS:-auto}"' docs/REFERENCE.md; echo "exit: $?"
exit: 1

$ grep -qF 'pytest -n "${SDLC_CPUS:-auto}"' docs/REFERENCE.md; echo "F exit: $?"
F exit: 0

$ grep -q '"${SDLC' docs/REFERENCE.md; echo "e: $?"
e: 1
