VERDICT: PASS

## Notes

No nits.

**The docs still hold after the diff:**
- **`docs/REFERENCE.md`, *Releases*, "What release keeps between its runs" (about lines 2142–2146):** this is still true. A closed release's ref stays on the leftover until the next proposal. The record now names that commit before the ref moves off it.
- **Same section, "puts the checkout back" and the steps of a proposal:** still true. No doc states the order of the record and ref writes. The new `_propose_release()` docstring states it, so no doc needs it added.
- **`AGENTS.md`, *Releasing*, and `docs/CONTRIBUTING.md`, *The lifecycle tables*:** `RELEASE_LIFECYCLE` is unchanged and nothing they say about release has moved.
- **`README.md`:** my search for leftover, ref and release-record terms found nothing there.

**One edge case, not from this change:** `docs/REFERENCE.md` (about line 2132) says the next release through a pull request names the leftover commit in its question. The builder's `notes.md` records a case where it doesn't: a proposal stopped after its record and before its push, then asked again on another plan. `_release_question()` words this the same way at `HEAD`, and `notes.md` already tracks it as a code gap, so I haven't filed it again. I read this in the code and didn't run it.

**Done well:** the new docstring says why the record is written before the ref moves, at the place where someone would be tempted to reorder them.

**Read:**
- `intent.md`, `notes.md` and `build/round-1.md`; there is no `spec.md` or `plan.md`.
- The diff and `git status`.
- The relevant parts of `docs/REFERENCE.md`, `docs/CONTRIBUTING.md`, `AGENTS.md`, `scripts/closing.py` and `scripts/run_records.py`.

**Commands:** `git`, `grep` and `sed` reads only. The first call exited 75 because the machine's slots were short, and it ran on the retry.
