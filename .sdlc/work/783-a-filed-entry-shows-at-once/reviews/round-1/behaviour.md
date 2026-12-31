VERDICT: PASS

## Notes
- The spec names no `checks.md`, and the change folder has none. I ran no acceptance checks.
- I did not rerun the gate. Its record, `build/round-1.gate.md`, says `GATE: PASS`, attempt 1, `Scope: round`, exit 0.
- I did not run the tests against the old code, so I can't confirm that each new test fails there. I only ran them against the change.
- The change is uncommitted in the worktree, in four files: `scripts/register_github.py`, `tests/fake_gh.py`, `tests/test_register_github.py` and `docs/REFERENCE.md`. This matches the intent's Files list, plus a `tests/fake_gh.py` edit that the intent doesn't list.

## Evidence
I ran the only test file the change touches, `tests/test_register_github.py`, with 2 workers: 184 passed.

The new tests cover each Outcome:
- **Filing:** a filed idea and a filed nit show up at once under the fake `gh`'s lag.
- **Edits:** an edit shows its new text, and a retired entry is gone.
- **Seeds:** a taken seed shows its change's labels, and a seed given back shows as a seed.
- **Failed direct read:** an unreadable issue keeps the listing's copy and doesn't fail the write.
- **Failed list read:** a failed read of the list keeps what was written.
- **Nothing written lately:** `fresh()` makes no extra read.
- **Posts:** a post is read directly, and a stranger's issue is left out.
- **Opened issue:** an issue just opened is in the copy.

I read the diff against the Approach:
- **Recording:** `_touched()` is called from `_Run.once()` (for the issue written and the one just opened), `adopt()`, `give_back()` and `_post_once()`. It saves in a `suppress(OSError)`, so a failed save doesn't fail the write.
- **Window:** `_wrote()` drops entries older than `REGISTER_EVERY` and treats a missing or damaged `wrote` as empty.
- **Keeping `wrote`:** `fresh()` reads each recent issue directly, and an issue it can't read keeps the listing's version. It keeps `wrote` through the save after a failed list read too.
- **Old and new copies:** the new field is additive, so an older version still reads the new copy. A copy with no `wrote` is read as holding none.
- **Docs:** `docs/REFERENCE.md` says an entry just written shows at once, and the module docstring says what `wrote` holds.
- **Reflowed paragraph:** the `REFERENCE.md` paragraph was reflowed (a cosmetic rewrap of unrelated lines), which makes the diff noisier than it needs to be.
