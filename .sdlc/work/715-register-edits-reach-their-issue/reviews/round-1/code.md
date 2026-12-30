VERDICT: PASS

I found no Critical or Required findings. I did not run any tests. I judged the change from the diff and the round gate record, `build/round-1.gate.md`, which reads `GATE: PASS` for `./check.sh --round --remote`.

- Both faults in the intent are fixed in `scripts/register_github.py`.
  - **Title and kind:** `_Run.retitle()` rewrites an idea's or a bug's issue title and body. `_update()` calls it after the labels step.
  - **Edit back to an earlier value:** `_supersede()` forgets the records of the replaced values once a write is `done`. The newest record stays, so a rerun still skips it.
- `retitle()` leaves alone an issue a change has taken, an `adopt:` issue, and one the entry was filed from. It checks the entry both as it was and as it becomes, so a dropped `Issue:` line doesn't expose the filer's words.
- D1 adds one more guard: it requires the seed's own marker in the body. The body can only stop a write, never cause one, so this stays within the "never by the body alone" constraint. The default is sound.
- The title goes to `gh` as its own `--title` argument.
- No extra call is made when the title and body already match. The comparison trims whitespace and normalises line endings.
- The tests in `tests/test_register_github.py` cover each Outcome line: new title and kind, no extra call, a filer's issue (also with the `Issue:` line dropped), a change's issue, A→B→A→B for text, priority and theme, and stopped-run reruns.
- The tracker and reference docs were updated.

## Notes
- DECISION D2 and D3 (see `decisions.md`) record two further things for the person: `_forget_holder()` and the skip-for-good fault in `_post_once()`. Both are outside the intent's stated scope, so the person should read them.
  - **D2:** `_forget_holder()` fixes a closed holder being handed back. It is reasonable, and `close()` now calls it.
  - **D3:** `_post_once()`, which posts design notes and triage verdicts, still skips a post set back to earlier text. It is outside this change's files and is listed in `notes.md`.
- NIT: `scripts/register_github.py:~470`: `SETS` and `_supersede()` parse keys by splitting on `:`. A target containing a colon would break this silently, because only keys with exactly two colons count. {robustness S low}
- Done well: the tests are built on the fake `gh`, and the worked cases are the ones that failed before, including the "another machine" case.
