VERDICT: PASS

## Notes

**Trust boundaries the change touches.** The only untrusted input here is the comments on a GitHub issue, which `view()` reads. Anyone who can comment can post a comment that starts with `<!-- sdlc:notes:<id> -->`. The notes it keeps are later shown by `entries --notes` and given to the spec-writer. I checked them against STRIDE (spoofing, tampering, repudiation, information disclosure, denial of service, elevation of privilege):

- **Spoofing or tampering by an outsider:** not possible. The new assignment sits inside the existing `if c.get("association") in TRUSTED` check (`TRUSTED = ("OWNER", "MEMBER", "COLLABORATOR")`, `scripts/register_github.py:92`). Comments from anyone else are still skipped. Switching from "first wins" to "newest wins" means a newer outsider comment could now replace older notes if it got through, so this check matters more than before. The new test `test_an_entrys_newest_notes_are_read` covers that case: a newer comment from an outsider (association `NONE`) carrying the mark does not replace the member's newer notes.
- **Spoofing by a trusted member:** a member could post notes for entry X on a different issue. Before, the lowest-numbered issue's notes won; now the newest comment on the highest-numbered issue wins. Either way only a trusted member can do this, the same trust level that already writes the entries, so nothing new is exposed.
- **Ordering:** the walk is sorted explicitly by `(created, id)` at line 323. "Newest" therefore doesn't depend on the order GitHub returns comments in.
- **The model reading the notes:** they reach the spec-writer as text, exactly as before. Only which trusted comment gets picked has changed.
- **`_notes_posted()`:** it still reads every trusted notes comment, as 621's rerun check needs. Only its docstring changed.

**The `train.py` fix.** It only adds parentheses. Before, `state.get("ready_at_begin")` returning `None` raised a `TypeError`; now it reads as an empty list. That makes the code more robust and has no security effect. `_join_refusal()` still refuses a change that was ready when the train began whenever the state records it.

**What I checked:** I read `intent.md`, `git diff` and `git status`, and the gate record `build/round-1.gate.md`. The gate passed: `Scope: round`, `./check.sh --round --remote`, exit 0. I also read the `TRUSTED` definition, the comment-sorting line in `view()`, and `notes_of()` / `_notes_posted()`. The change adds no dependencies, secrets, shell or path handling, or destructive operations. I ran no tests myself.

**What's done well:** the new test checks the trust rule together with the new "newest wins" behaviour, which is exactly the check that switching to last-wins makes necessary.
