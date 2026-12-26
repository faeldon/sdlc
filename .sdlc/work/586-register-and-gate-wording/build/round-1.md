I reran `sdlc.py drift` on its own and it reports nothing; I also reran the acceptance checks on their own, and both pass. The change is otherwise as reported: every place the intent named, plus one line in `docs/REFERENCE.md`, now says close takes a seed out of the register, and the arbiter and reviewer prompts say what a bisect attempt is. The touched tests (889) pass. Two full `factory.py check 586` runs were green, with the remote gate passing, but neither can be cited: one was piped and one ran before a `;`.

**Built** (Tier 1, with a `plan.md` first because the change touches more than a couple of files):

1. **The refusals.** In `scripts/sdlc.py`, the two `inbox-commit` refusals now read "its change's close retires it" and "its change's close removes it, or /sdlc:drop says why not". I updated the six pinned strings in `tests/test_bugs.py` first, and 8 test cases went red, failing on the refusal list. Then I changed the code and they went green.
2. **The docs.**
   - `guide/process.md` *Seeds*: the open change's `idea:` line marks the seed taken, and close takes the entry out of the register in its `Close` commit (on GitHub issues, it closes the issue).
   - `templates/inbox.md`'s note: "that change's close removes the entry, in its `Close` commit".
   - `skills/idea/SKILL.md`: the three sentences now say close, not ship.
   - `docs/REFERENCE.md` line 1199: "which its change retires at ship" became "which its change's close retires". The intent didn't name this one; the docs search found it.
3. **The prompts.** In `arbiter.md` and the seven `reviewer-*.md` files, the parenthesis now reads, in the same words in each: "(a landing round always runs `check`; a `Scope: bisect` attempt in its record is the bisect's, which lands nothing)". The intent says eight reviewer prompts, but there are seven, one for each reviewer the factory knows. No test pins this block word for word.
4. **The record.** I ran `sdlc.py record`, which rewrote `.sdlc/setup.json`.

**Proving each requirement can fail:**
- **Refusals:** the red run above was the code as it stood before, and `test_inbox_commit_never_retires_*` and `test_inbox_commit_retires_by_the_entry_s_kind` failed on their assertions.
- **Docs wording:** `checks.md`, "Close, not ship, takes a seed out of the register in the docs". I put "removes it at ship" back in the idea skill and it went red (exit 1), then I restored the text and it passed. Its first version passed when it should have failed, because "at ship" was split across a line break, so it now joins lines before searching.
- **Prompt clause:** `checks.md`, "Every reviewer and the arbiter name a bisect attempt as the bisect's". I cut "which lands nothing" from `reviewer-ux.md` and it went red (exit 1), then I restored the text and it passed.

`plan.md` gained the `docs/REFERENCE.md` line beyond the intent's list. Nothing went into `notes.md`. The `- RECOVER:` line the intent mentions for `templates/` is the approver's to write; `plan.md`'s Rollback gives its text: `git revert` restores the old note, and no host's copy reads it.

- UNTESTABLE: none

- SKIP REVIEW: behaviour: the diff only rewords prose and two refusal strings, whose `tests/test_bugs.py` pins are updated; no branch or condition changes.

## Evidence

```
$ uv run --group dev pytest -q -p no:xdist tests/test_bugs.py tests/test_factory_agent.py::test_no_reviewer_runs_the_gate_or_waits_in_the_background tests/test_skills.py tests/test_defaults.py
$ uv run --quiet --script scripts/sdlc.py accept 586
$ uv run --quiet --script scripts/sdlc.py drift
$ ! git grep -n -e "removes it at ship" -e "retires it at ship" -e "retire at ship" -e "change retires at ship" -e "commit deletes the entry" -- guide templates skills scripts docs README.md plugins tests
```
