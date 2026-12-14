VERDICT: CHANGES

- CHANGE: tests/test_sdlc.py:3655: R5's `cores` and `mem_gb` values have no test that would fail without them. A `machine_facts()` that always returns None for both passes (`is None or >= 1`), and the close tests stub the function. Stub `cpu_count` to 12 and `sysconf` to give 4096 × 4194304 with `platform` set to `linux`, then assert `cores == 12` and `mem_gb == 16`. On `os.name == "nt"`, also assert the real reading gives `mem_gb >= 1`, so the Windows job proves `GlobalMemoryStatusEx` works.
- CHANGE: tests/test_sdlc.py:3653: R5's "starts no subprocess" assertion can't fail. The patched `run` and `Popen` raise `OSError`, which `machine_facts()` swallows into a None that the next assertions accept. Have the stubs record each call in a list, then assert the list is empty.
- CHANGE: tests/test_metrics.py:2790: R2 fixes the hash as SHA-256 of `cores=<n> mem=<bucket> arch=<word>`, but the tests only compare classes with each other. Another hash, or another input such as an added OS name or CPU model, would pass them all. Assert `machine_class(8, 15, "arm64") == hashlib.sha256(b"cores=8 mem=16 arch=arm64").hexdigest()[:8]`.
- CHANGE: tests/test_retro.py:7178: R12's "no note when both windows hold one group" has no test. Removing the `len(now) < 2 and len(last) < 2` guard in `_mix_notes()`, or turning its `and` into `or`, passes all four cases. Add a case with one class in both windows, 40% slower, asserting `mix == []`. Add another with a mixed last window and a one-class current window, asserting one note.
- CHANGE: tests/test_retro.py:7197: R13 asks for a sub-line per group under each wait and use line too, but the text test's window has no wait or use rows. Deleting the `by_class` loops in `_machine_text()` and `_use_text()` passes it. Give the two-class window `machine-waits.jsonl` and `machine-use.jsonl` rows, and assert both kinds of sub-line.

## Notes

- NIT: tests/test_archive.py:3305: R7's coverage words are asserted only on `summary["coverage"]`, and `re.sub` strips them from the lines, so assert the `Sdlc-Coverage` trailer line carries ` machine=partial` {tests S med}
- NIT: tests/test_retro.py:7205: only the `mix: true` wording of `_mix_text()` is asserted; the branch naming each class's own move is never rendered {tests S med}
- NIT: tests/test_retro.py:7178: no case has a class in only one window (listed in the shares, never given a move) or an unknown group (left out of `classes`), both of which the design names {tests S low}

**The person's directions.** `decisions.md` D1 is answered "follow R2 over R1", which its option text defines as the spec's R2, R3 and Boundaries over directions R1 and R2. So the CPU model and OS name are not in the hash, and I ask for no test of them. The label could also be read as "direction R2 over direction R1". The option text is explicit, so I treat it as settled.

**Coverage.**
- R1, R3, R4, R6, R9, R10 and R11 have tests that would fail without the code.
- R3's path-and-space input is 18 characters long, so it does exercise the cut at 16.
- R7 and R8 are covered, apart from the nit on R7.
- R14 rests on `tests/test_feature_map.py`, which I did not run.

**Acceptance check (`checks.md`, "The machine line is documented", R15).** I did not run it. By reading it, I expect it to pass on this build, fail without the documentation, and leave the tree unchanged. It greps single tokens, so a rewrap won't break it.

**Gate.** `build/round-1.gate.md` records PASS with exit 0 (`./round-check.sh`, `Scope: round`, 711.3 s). Its saved last 80 lines hold only the plugin validation output, so I have no pytest count from the record.

**My run.** I ran `uv run --group dev pytest -q -p no:cacheprovider` on the 12 named R1–R7 and R9–R13 tests in `test_sdlc.py`, `test_metrics.py`, `test_archive.py` and `test_retro.py`: 12 passed. The mutations described in the changes come from reading the code; I did not run them.
