- KEPT: code: C1: scripts/retro.py `_mix_notes`: when no class ran in both windows, the note still blames the machine mix. It should not set `mix`, should say it can't be told, and should keep the shares, with a test case for this.
- KEPT: code: C2: tests/test_retro.py: no test asserts the wait sub-lines, the use sub-lines or the "CPU s per run" text; add wait and use rows on two classes to the speed text test.
- KEPT: test: C3: tests/test_sdlc.py `test_machine_facts_never_raises`: nothing asserts a real `cores` or `mem_gb` value; stub both readings and assert them, and check real `mem_gb` on Windows.
- KEPT: test: C4: tests/test_sdlc.py: the no-subprocess stubs raise an error that `machine_facts()` swallows; record the calls and assert there were none.
- KEPT: test: C5: tests/test_metrics.py: no test fixes the class hash to SHA-256 of `cores=<n> mem=<bucket> arch=<word>`; assert one exact digest.
- KEPT: test: C6: tests/test_retro.py: the one-group "no note" guard in `_mix_notes()` is untested; add the one-class case and the mixed-last, one-class-current case.
- KEPT: test: C7: tests/test_retro.py speed text test: its window has no wait or use rows, so deleting those `by_class` loops would pass; assert both kinds of sub-line (the same fix as C2).
- KEPT: docs: C8: docs/REFERENCE.md: "goes on the line after it" for `Sdlc-Runtime` now reads as following the machine line; move the machine paragraph down and name `Sdlc-Lead`.
- KEPT: docs: C9: docs/REFERENCE.md `pipeline`: "a change built by hand is in no other figure" is now false, since `classes` and `unknown` count it; fix it there and in the `_pipeline()` docstring.

## Notes

**What I ran**
- I read the intent, spec, plan, decisions, the gate record (green, `Scope: round`) and the diff, and searched the tests.
- For C1, I ran one inline call of `_mix_notes` and `_mix_text` with the change's own example. It printed "100% slower than the last window, from the machine mix: no class moved as much (none ran in both)".
- I did not run the gate or any test.

**C1 and spec R12**
- Read literally, R12 is met when no class ran in both windows, because no class then "moved by `MIX_MOVE`".
- I kept it because the note names a cause that nothing compared. In the example, all the previous attempts and most of the current ones are on unknown machines.
- A related case stays as the spec has it: a flat known class beside a much slower unknown group would still be put down to the mix.

**C5 and the directions**
- The prompt lists directions R1 and R2, which add the CPU model and OS name to the hash.
- `decisions.md` D1 records the later answer, "follow R2 over R1", which keeps the spec's hash of cores, memory and arch. The code matches that answer.
- So C5 pins the current decision and undoes nothing in the build.
- If the directions are still meant to hold, that conflicts with D1 and spec R2 and R3. Only the person can settle it, and C5's expected digest would change with it.
