VERDICT: PASS

## Notes

**Trust boundaries in this round.** The new code reads three things:

1. **Facts about the local machine**, through `os.cpu_count()`, `os.sysconf` or `GlobalMemoryStatusEx`, and `platform.machine()`. These are written into a public `Close` commit trailer.
2. **`Sdlc-Machine` trailers from git history.** `parse_trailers` keeps `class=` as raw text, and `retro.py` uses it to group changes and prints it in the report, which the `sdlc:insight` agents also read.
3. **The person's directions R1 and R2.** These asked to add the CPU model and the OS name to the class hash.

**STRIDE, briefly:**
- **Information disclosure.** This is the risk that matters, because every `Close` commit is public. The line carries cores, whole GiB of memory and one arch word. The class hash is built only from those three, with memory rounded, so it reveals nothing the line doesn't already show (`machine_class()`, `scripts/metrics.py`). There is no host name, user, path or CPU model, and `test_metrics.py` pins the exact hash input. Directions R1 and R2 would have put the CPU model and OS into a hash of a few well-known facts, which can be guessed back. Decision D1 records the person's answer, "follow R2 over R1": keep the spec's class. The build follows that answer and doesn't go against the person's word. Adding those facts later would need the spec and the intent's constraint amended. If that happens, it should be raised again as a disclosure question.
- **Tampering / injection.** `arch_word()` passes the value through `_word()` and cuts it at 16 characters, so a strange `platform.machine()` can't add a trailer or break the line. Coming back in, the class is one word with no spaces, split from a trailer, and it only reaches a markdown report and a dictionary key. It is never used in a shell, a path or `eval`. Anyone who could plant a fake class in history can already commit to the repo.
- **Denial of service / robustness.** Each fact is read inside its own `try`/`suppress`, and `_machine_line()` turns any exception into ` machine=failed` without failing close (R7). No new dependency, network call or write is added.

**Info, not blocking.** On Windows, `platform.machine()` goes through `platform.uname()`, which calls `win32_ver()`. Where `_wmi` is unavailable, that can fall back to running `cmd /c ver` as a subprocess. Python 3.12 and later use `_wmi`, so this is rare, and the command is fixed with no input, so it can't be exploited. It does strain the docstring's "never a subprocess". Reading `os.environ.get("PROCESSOR_ARCHITECTURE")` on `win32` would keep that promise to the letter.

- NIT: scripts/closing.py:589: `platform.machine()` on Windows can start `cmd /c ver` through `uname()` when `_wmi` is missing, which contradicts "never a subprocess"; read `PROCESSOR_ARCHITECTURE` on win32 instead {robustness S low}

**The kept changes, checked as far as they bear on this pass:**
- The no-class-in-both-windows case no longer blames the machine mix (`retro.py`, the `_mix_text` "can't be told" branch).
- `test_metrics.py` asserts the SHA-256 of `cores=8 mem=16 arch=arm64`.
- `test_sdlc.py` stubs `cpu_count` to 12 and has an `os.name == "nt"` branch.
- `test_retro.py` adds `machine-waits.jsonl` and `machine-use.jsonl` rows and asserts the per-class sub-lines and "CPU s per run".
- REFERENCE.md: the `Sdlc-Runtime` paragraph now says "the line after `Sdlc-Lead`", and the `pipeline` paragraph has the "but `classes` and `unknown`" exception.

I didn't re-judge these for their own passes.

**What's done well.** The facts are read in-process. The class hashes only what the line already shows. Missing facts are left out rather than written as 0. Machine fingerprinting in public history is kept as small as it can be.

**What I checked.** I read `git status`, the full diffs of `scripts/closing.py` and `scripts/metrics.py`, the class handling in the `scripts/retro.py` diff, the test diffs, `decisions.md` and `build/round-1.directed.md`. I also read `build/round-2.gate.md`: GATE: PASS, `Scope: round`, exit 0. I ran no tests and not the gate.
