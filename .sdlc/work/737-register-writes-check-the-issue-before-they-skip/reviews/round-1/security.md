VERDICT: PASS

## Notes

I found nothing Critical or High. The change makes register writes check their issue before skipping, and it keeps the module's two security rules: issue text is untrusted, and only a member's comment counts as an entry.

**Trust boundaries checked**
- **Issue content from GitHub (untrusted):**
  - `copies` is filled only where `_entry_of()` returns an `(id, text)` tuple, and it returns one only for `TRUSTED` authors (`scripts/register_github.py:271`). So copies hold no non-member's comment, and neither do `_finish_move()`, `_retire()`'s extra marks, `_renaming()` or `_renames()`' copy fallback, which all read from it.
  - Every new check counts only members' comments: `_comment_holds`, `_posted` (through `_entry_of`), `_newest` and `_verdict_of`.
  - R7's test (`test_a_strangers_copy_never_stands_for_a_post`) passes.
  - The checks that read only labels, title or state (`_labelled`, `_unlabelled`, `_worded`, `_closed`, `_holds_seed`) apply only to issues this clone recorded or that the listing gave. A non-member can't set labels, and can't edit the title or body of an issue a member opened.
  - The worst a false "shows" can do is skip a write. It never makes one.
- **The direct read:**
  - The issue number comes from the clone's own send record or from the fresh listing, never from issue text.
  - `issue()` passes `int(number)` to `gh` as an argument list (`scripts/trackers/github.py:1109`), so nothing can be injected.
  - A failed read stops the write and leaves its record as it was (R13), and the error message carries only the `gh` failure line, no secret.
- **The send record (`sdlc-register-sends.json`):** it is local, in the git common dir, and written only behind the register write's existing yes. The new `from` and `to` fields add no new write before a WAIT. A missing state still reads as no record, so records written by the old code read unchanged (R14's test passes).
- **Writes that destroy or overwrite:**
  - A rename's body rewrite goes through `retitle()`, whose guards are unchanged: never a change's issue, an adopted one, or one filed from itself. R10's test passes.
  - The new `renamed_from` widening only accepts a marker this module wrote.
  - D2's choice (a rename's rerun needs this edit's `file:` key on record) narrows when a fresh filing can turn into editing an existing comment. That is the safer side.

**Medium (correctness, member-only)**
- `scripts/register_github.py:477`: D1 makes `_retire()` call `_shut()` on the issue of every same-text copy, which unlabels and closes any copy's issue that isn't a nit holder.
  - The problem: if a member's copy of entry X sits on idea Y's own issue, retiring X closes Y's issue, and Y leaves the register. Every holder `view()` reads is open, so a closed one drops out.
  - Who can cause it: only a member, by reposting or copying a comment by hand. That is why this is no CHANGE.
  - The fix: close a copy's issue only when it is X's own seed issue (`run.view["seeds"].get(ident) == n`) or holds no other live entry; otherwise only mark the comment.
  - This bears on D1, which is still an open default.

**What is done well**
- Moves post on the new issue before marking the old comment, so a move stopped between the two never leaves the entry on no issue.
- A copy is recognised by its comment id or its exact text, never by its id alone, so a teammate's entry under the same id is never edited or retired.
- A rename's new id is recorded before its comment is edited (`rename:` with `to`), so a rerun never takes a second id.

**What I checked and ran**
- I read `intent.md`, `spec.md`, `decisions.md`, the gate record (`build/round-1.gate.md`: PASS, round scope) and the full diff of `scripts/register_github.py`, `docs/REFERENCE.md` and `tests/fake_gh.py`.
- I read `view()`, `_entry_of()`, `_shut()` and the tracker's `issue()` and `_holder()`.
- I ran five of the new tests by name: `uv run --group dev pytest tests/test_register_github.py -q -p no:xdist -k "stranger or held_twice or unreadable or renamed_entry_on_a_filed or send_record_from_before"`. 12 passed.
