All seven kept changes and all five nits are done. The full check passed on the final code (9236 passed, 109 skipped), and so did all four acceptance checks. Nothing is committed: the branch is still at `6ccce588`.

After the full check I tried to rerun the touched suites by name, but the machine had no free slot, so those runs never started. The full check covers them, and no file changed after it.

## Kept changes

- **C1, malformed lines:** the edit-file refusal now names every accepted form (`Retire`, `Set`, `Update` and an unfenced entry heading). There are cases for `Update <id>:`, `Set <id> theme: x` and a fenced entry, and the "stray line" case asserts the same text.
- **C2, mends:** every case in `REFUSED` now asserts what is wrong and how to fix it, in the same message. I added a fix to each message that had none, and cases for `Update <id>` given twice and for a `## ` line that isn't an entry's heading.
- **C4, `docs/REFERENCE.md`:** the template starts the register only through `inbox-commit --from` or `retro-commit --from`; close starts it with none.
- **C5, `docs/REFERENCE.md`:** `--themes` works from any checkout and commits in the main one.
- **C6, `AGENTS.md`:** the one interface is `sdlc.py`'s. It now says the factory reads the file itself and a train's `drop_entries()` edits it. I reordered and trimmed that paragraph to stay within the 400-line cap.
- **C7, `docs/CONTRIBUTING.md`:** now "the one code in `scripts/`", with the factory's readers named. I made the same correction in the docstrings of `register_file.py` and its loader.
- **C8, `docs/REFERENCE.md`:** the same correction as C6.

## Nits

- **Edit line below an entry:** an unfenced `Retire`, `Set` or `Update` line there is refused, and REFERENCE says so. One shown inside a fence still files as the entry's text.
- **Unreadable register:** `entries` and `retro-commit` now print a refusal and exit 1.
- **Bug skill:** both places now say "the whole entry as it becomes".
- **`--reason` with `--from`:** now tested.
- **Failing retrospective report:** now tested; the register is put back.

## What I broke to see each test fail

- **R4:** I let a repeated `Update` line through, then dropped the stray-line refusal, then cut the "take a new id" fix. The matching cases of `test_what_doesnt_fit_is_refused_and_nothing_written` went red each time.
- **R5:** I let an edit line below an entry through, then cut "fence it"; the same test went red. I also refused such lines inside a fence, and `test_an_edit_line_shown_in_a_fence_is_the_entrys_own_text` went red.
- **R6:** I allowed `--reason` with `--from`, and `test_a_reason_beside_a_file_is_refused` went red. I cut the fix from the missing-reason refusal, and its `REFUSED` case went red.
- **R11:** I made `entries` exit 0 on an unreadable register, and `test_entries_says_why_it_cant_read_the_register` went red.
- **R15:** I removed the undo, and `test_a_report_that_fails_puts_the_register_back` went red. I stopped catching the decoding error, and `test_retro_commit_says_why_it_cant_read_the_register` failed on the traceback itself, which is the defect.

The code was restored byte for byte after each. The other new fix texts were seen red before I wrote them.

## Plan and notes

- **`plan.md`:** says what `edit_file()` now refuses.
- **`notes.md`:** one new unticked line. `skills/idea/SKILL.md` still mentions a retag in its preview, though only `/sdlc:bug` retags.

No decisions raised. These steps for the maintainer still stand:

- PERSON: run `sdlc.py run-cases` for the idea skill, a paid run, and check its graders still see the question asked and nothing written before the yes; the maintainer
- PERSON: file one idea from a change's worktree, in a session started with `claude --plugin-dir` on this checkout. Check that the commit is `File <id>` on the base branch, that both checkouts are clean and that there is no new permission prompt; the maintainer

## Evidence

```
$ uv run --quiet --script scripts/sdlc.py accept 553
```

The full check, `factory.py check 553`, exited 0. I ran it with its output sent to a file and other commands after it, so the script may not be able to read that exit from the session.
