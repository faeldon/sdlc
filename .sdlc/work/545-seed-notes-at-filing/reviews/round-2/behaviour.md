VERDICT: PASS

The scripted notes path does what the spec says in a fresh scratch repo, after the rework. All four changes kept from last round are made.

## Notes

**Kept changes**
- **R12 test:** `test_open_seed_removes_the_filed_notes` now has a `group` case with two seeds, and it checks that a seed outside the group keeps its notes.
- **R16 wording:** `checks.md` has a new section, *The question names the notes*.
- **`AGENTS.md`:** the `close_cleanup` sentence now includes removing the filed notes.
- **`docs/REFERENCE.md`:** both *Output checks* lines now say prompt lines count only outside a code fence.

**End-to-end run**

| Step | Result |
|---|---|
| `config` | `work.notes` names the main checkout's folder and creates nothing. |
| `inbox-commit --notes` for two seeds | It committed and reported an absolute path for each, and `git status` stayed clean after the notes were written. |
| `seed`, then `take-notes` and a rerun | Both notes were joined in order and moved to the worktree. The rerun changed nothing. |
| `drop`, then a rerun | Each seed got the whole text back, and the rerun left it byte for byte the same. |
| `close` of the dropped change | The filed notes were kept. |
| Retiring one seed | Its notes were removed and named in `notes_removed`. |
| `ship` and `close` of a change taking the other seed | The seed was retired and its filed notes removed. No commit held anything under `reports`. |

- **`open-seed`:** I checked it through 14 named test cases, not in the scratch repo. They passed, including the new one for a link at the notes path.
- **Expected refusals in the scripts:** the first `--discard` passed both ids, and the first `drop` had no `## Dropped` section. `ship` refused until the intent had `origin:`, which `e2e3.sh` then added.
- **Exit 1 from `e2e2.sh`, `e2e4.sh` and `e2e3.sh`:** each ends in a `grep -c` that counts 0 matches, which is the wanted result. `e2e4.sh` stops short of landing (no `origin:` yet), and `e2e3.sh` does the landing.
- **Not run:** the interactive filing and `/sdlc:intent` flows, and the paid `run-cases`. The rest of the suite rests on the round's gate record, PASS with `Scope: round`.

**`checks.md`, read against the current text and not run.** I expect all nine sections to pass:
- **Filing drafts the notes:** both filing skills have the three rows, both source lines and the stand-alone sentence.
- **The question names the notes:** both skills have the display wording, the credential rule, and both forms of the question. Bug's form for several bugs is there too.
- **Notes follow the commit:** the order is `inbox-commit … --notes`, then the write, with none on a null path, and both say a retirement removes the notes.
- **A short entry:** both ask for a short entry and send the reasoning to the notes.
- **Who files notes:** only the idea and bug skills pass `--notes`, and bug states its two exclusions.
- **Intent takes the notes:** the skill and `batch.md` are unchanged since last round, when I read them as passing.
- **Spec reads the notes:** unchanged since last round, same expectation.
- **Build and drop say so:** the build skill now says to add after existing notes, never in their place.
- **Docs:** `AGENTS.md` still carries the sentence about `seed` starting from the filed notes.

The scratch repo is left at `/tmp/bh545-r2`.

## Evidence

```
$ bash /tmp/bh545-r2/e2e.sh "$PWD"
$ bash /tmp/bh545-r2/e2e2.sh "$PWD"
$ bash /tmp/bh545-r2/e2e4.sh "$PWD"
$ bash /tmp/bh545-r2/e2e3.sh "$PWD"
$ uv run --group dev pytest -q "tests/test_factory_seed.py::test_open_seed_removes_the_filed_notes" "tests/test_factory_seed.py::test_open_seed_never_writes_the_notes_through_a_link" "tests/test_factory_seed.py::test_open_seed_moves_the_notes_to_the_worktree" "tests/test_factory_seed.py::test_open_seed_refuses_notes_changed_since_shown" "tests/test_factory_seed.py::test_seed_starts_from_the_filed_notes"
$ git diff skills/idea/SKILL.md skills/bug/SKILL.md plugins/factory/skills/build/SKILL.md
```
