VERDICT: PASS

The change does what the spec describes. In a throwaway repo, one hand-built and two factory changes each closed with `Sdlc-Machine: cores=10 mem_gb=32 arch=arm64 class=eb898ffd`, just before `Sdlc-Base`. `retro` listed that one class with 3 changes, showed core-seconds beside gate seconds (100 s and 120 s on 10 cores gave 1000 and 1200), and added no `by_class`.

I then recorded a retrospective there and closed two more changes, rewriting one commit's line to a smaller machine. `retro` split the round gates by class and reported "86% slower than the last window, from the machine mix".

## Notes

**`checks.md`, read but not run**
- `## The machine line is documented`: I expect exit 0. `scripts/metrics.py`'s docstring names `Sdlc-Machine`, and so does REFERENCE.md's *Metrics*. Its *Retrospectives* section names `Sdlc-Machine`, `by_class`, `gates.mix`, `core_seconds` and `cpu_per_run`.

**For the person at the landing**
- **Your two directions are not built.** The class hashes cores, memory and arch only, with no CPU model or OS name. This follows the answered D1 in `decisions.md`, "follow R2 over R1", which I treat as settled. In that answer "R2" and "R1" mean spec R2 over your directions, as D1's option text says. Your directions are also numbered R1 and R2, so confirm that is what you meant.
- **A complete switch of machine gets no mix note.** If every change in the last window ran on one class and every change in this one on another, each window holds one group. There is then no note and no `by_class`, and the `Machines:` line shows only the current class. R12 says exactly this, so it is not a failure, and I saw it by reading `_mix_notes()`, not by running it. The intent's "a change of machine mix" may have meant to cover this case.
- **D2 and D3 are still open defaults.** The line is the last one measuring writes, not the commit's last line. `machine_facts()` is in `closing.py`, not `sdlc.py`.

**What I didn't run**
- The whole suite and `-m portable`: `build/round-1.gate.md` records this round's gate as PASS, with scope `round`.
- `retro` on this repo itself: its configured `retro.test_times` command runs the whole suite, so I used the scratch repo.
- A reading on Windows or Linux: the run here was on macOS only.

## Evidence

$ sh <tmp>/tmp.G0LgPRNTZ8/e2e.sh "$PWD" <tmp>/tmp.G0LgPRNTZ8/final "$(uv cache dir)"
$ sh <tmp>/tmp.G0LgPRNTZ8/mixed.sh "$PWD" <tmp>/tmp.G0LgPRNTZ8/final "$(uv cache dir)"
$ uv run --group dev pytest -q tests/test_metrics.py -k machine
$ uv run --group dev pytest -q tests/test_sdlc.py::test_machine_facts_never_raises
$ uv run --group dev pytest -q tests/test_archive.py -k "machine or times_a_factory_change or close_output"
$ uv run --group dev pytest -q tests/test_retro.py -k "machine or class or mix or per_core"
