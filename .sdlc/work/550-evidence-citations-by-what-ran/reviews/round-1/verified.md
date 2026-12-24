- KEPT: code: C1: plugins/factory/scripts/evidence.py:929: a citation of several commands in a row inside a longer call is judged by the last command's exit alone, so an earlier one that failed, was skipped or has an untold exit passes the builder's rule
- DROPPED: test: C2: tests/test_evidence_record.py:2323: add a suite test of citation and call pairs copied from history for R4, R5 and R6 — each of the three already has a suite test over several shapes that was seen red, and the spec answers the real-reply rule with R12's replay of every committed record (the `checks.md` section *The committed records replay*), which fails on a new false refusal

## Notes

**C1, what I ran.** I called `_expected_run()` from the working copy and from `HEAD` on one recorded call that exited 0. The new judge gave each pair below a told exit of 0; the old judge left each one untold.

| Call | Citation |
|---|---|
| `false && a; b` | `a; b` |
| `true \|\| a && b` | `a && b` |
| `x \|\| a && b` | `a && b` |
| `cd x && pytest; echo done` | `pytest; echo done` |
| `cd x && false; ruff check; true` | `ruff check; true` |
| `z; false; b` | `false; b` |

- **What it breaks:** this goes against R7, the intent's constraint on chains whose exit doesn't tell, and the spec's "Never" boundary.
- **A conflict for the builder:** the spec's Design says several commands in a row take the exit of the last one, and the code follows that. The fix has to depart from that sentence: under the builder's rule, every command in the row needs its own exit told.
- **What stays as it is:** a citation that is the whole call should still take the call's exit, as before. The behaviour check only needs the call to have an exit.
- **Tests:** the fix should get a test with these shapes. The current R1 test only covers cases where the last command's exit is itself untold, or where every earlier command is joined by `&&`.

**C2, what would change my answer.** `.sdlc/REVIEW.md` asks for tests built from real replies. If the person reads that as meaning suite fixtures, and the history replay doesn't count, C2 should be kept. It is true that the replay only prints the never-ran verdicts and doesn't fail on them.

I didn't run the replay, any `checks.md` section or the gate. The replay counts and red-test claims come from `build/round-1.md`.
