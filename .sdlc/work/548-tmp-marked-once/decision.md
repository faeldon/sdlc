DECISION: READY

**Why:** All three reviewers passed round 1. Each Outcome that can be checked locally is built and tested: the builder saw the new tests and the `/tmp` case go red when the code was broken, and the gate record is a PASS. The one thing left is a low nit, which `findings.md` closes as `minor`, and nothing suggests the intent was wrong.

**Open items:** none. No reviewer raised a CHANGE.

**Decisions to confirm:** none. The change folder has no `decisions.md`.

**Undone items:** none. The change folder has no `notes.md`, so there is nothing to dispose of.

- SHOWN: CI's Linux job is not yet seen green; the local stand-in is 544's test passing with `TMPDIR=/tmp` on macOS. — The intent's Outcome names a green Linux job, and only a push can show it.

**For the person at ship:**
- Look first at `_marked()` in `scripts/run_records.py`, which now has a lookbehind for each of four marks. The Approach named three. `<user>` was added so that `<tmp>/pytest-of-<user>/tmp.a1` is not marked twice, which the Outcome requires.
- The code reviewer's low nit is not fixed. A path after `<term>`, `<name>` or `<dir>` can still be marked on a second pass, although the docstring says "nor right after a mark". The reviewer read this from the regex and did not run it, and it stops no later run.
- The change touches no published interface.

- IMPACT: patch — temp paths in records are now marked once, so a factory run on Linux is no longer refused on a `mktemp -d` scratch step; nobody has to do anything differently.
