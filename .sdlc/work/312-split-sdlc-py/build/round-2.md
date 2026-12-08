I fixed the R13 check in `checks.md`, the one KEPT change from round 1. It now fails when `scripts/sdlc.py` has no diff, instead of passing without the change.

- **KEPT (test, `checks.md`, the R13 check passes without the change):** the awk program now saves the difference on each line and decides only at `END`: `awk '{ n = $2 - $1 } END { exit !(n >= 600) }'`, as the reviewer suggested. With no diff it reads nothing, `n` stays unset, which awk treats as 0, so the check exits 1.

**Checks I ran**
- The new check on this tree exits 0.
- The same awk program on empty input exits 1, so the negated command passes.

No code or tests changed this round, so I didn't run the suite. `plan.md` is unchanged. Nothing new in `notes.md`.

No decisions raised. No `- UNTESTABLE:`, `- PERSON:` or `- BUILT:` lines.

## Evidence

$ git diff --numstat "$(git merge-base HEAD main)" -- scripts/sdlc.py | awk '{ n = $2 - $1 } END { exit !(n >= 600) }'
$ ! printf '' | awk '{ n = $2 - $1 } END { exit !(n >= 600) }'
