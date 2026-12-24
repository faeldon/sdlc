All four kept changes and the three nits are done, and nothing is committed.

## Kept changes
- **C1 (test, R12):** `test_open_seed_removes_the_filed_notes` has a new `group` case. It seeds `[IDEA, FILED]` with notes filed for both, and checks that both files go and `BUG`'s stays. I led with `IDEA`, not `FILED`, because the shared draft names it. In the single-seed cases, `FILED`'s notes must now stay.
- **C2 (test, R16):** `checks.md` has a new section, *The question names the notes*. For both skills it reads the question with notes, the unchanged question without them, and `Show them whole, beside the entry`. It also reads bug's version of the question for several bugs from a report.
- **C3 (docs):** the `close_cleanup` sentence in `AGENTS.md` now reads as the reviewer worded it.
- **C4 (docs):** both lines in `docs/REFERENCE.md` now say the prompt lines count only outside a code fence. `AGENTS.md`'s *Output checks* paragraph made the same claim, so I corrected that too.

## Nits
- **Link at the notes path (security):** `open-seed` now removes whatever is at the target before copying. A new test, `test_open_seed_never_writes_the_notes_through_a_link`, covers it.
- **Credentials (security):** both filing skills now say notes may never hold a password, token or key. The new `checks.md` section covers this too.
- **Adding after existing notes (test):** *Build and drop say so* now checks that wording in the build skill.

## Broken runs
- **R12:** I made `open-seed` remove only the lead's notes. The `group` case went red on its assertion while the other cases passed, which is the gap C1 described. I put the code back and it is green.
- **Link fix:** its test was red before the fix, because the notes were written to the file outside the worktree. It is green now.
- **R16's wording and the build skill's rule:** `checks.md` proves these, so they needed no broken run.

## Results
- **Named tests:** 914 passed.
- **Acceptance checks:** all 9 passed.
- **Ruff:** the lint and format checks are clean.
- **Full suite:** I didn't rerun it this round.

`plan.md` now lists the group case, the link test and R16's check. There is no `notes.md`, and I raised no decisions.

The two steps for a person are the same as last round:

- PERSON: run `sdlc.py run-cases` for the changed skills, a paid run in which the `idea` case matters most, the maintainer
- PERSON: in a session started with `claude --plugin-dir` on the worktree, discuss and file an idea, see its notes in the question, check `git status` is clean, then check `/sdlc:intent <id>` moves the notes to the new worktree and removes the filed file, the maintainer

## Evidence

```
$ uv run --group dev pytest -q tests/test_factory_seed.py tests/test_skills.py tests/test_output_checks.py tests/test_defaults.py tests/test_nothing_local.py tests/test_feature_map.py
$ uv run --quiet --script scripts/sdlc.py accept 545
$ uv run --group dev ruff check .
$ uv run --group dev ruff format --check .
$ ! git grep -nE "is the one thing close deletes|no template prompt line(,|\))" -- docs README.md AGENTS.md scripts
```
