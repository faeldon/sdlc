VERDICT: PASS

The scripted notes path did what the spec says in a scratch repo. I found no failure and have no decision to raise.

## Notes

**What the end-to-end run showed**

| Step | Result |
|---|---|
| `config` | `work.notes` names the main checkout's folder, and nothing was created (R1). |
| `inbox-commit --notes` for two seeds | It committed `File …` and reported an absolute path for each. `git status` stayed clean after the notes were written (R2, R5). |
| `factory.py seed` with both ids | The seed folder's `notes.md` held both, joined in order, and the filed files stayed (R10). |
| `take-notes 001` | Both notes moved into the worktree. A rerun left the file byte for byte the same (R6). |
| `drop --check`, `drop`, `drop` again | The check named both seeds and restored nothing. The drop gave each seed the whole text, and the rerun changed nothing (R8). |
| `close` of the dropped change | The filed notes were kept (R9). |
| Retiring one seed | Its notes were removed and named in `notes_removed` (R4). |
| `ship` and `close` of a change taking the other seed, notes still filed | Close retired the seed and removed its notes (R9). No commit held anything under `reports` (R5). |

- **Exit 1 on the scripts:** `e2e2.sh` and `e2e4.sh` end in a `grep -c` that counts 0 matches, which is the wanted result and exits 1.
- **Refusals along the way:** `drop` refused until the intent had a `## Dropped` section, and `ship` refused until it had `origin:` and `impact:`. Both are expected. My first `--discard` wrongly passed both ids and was refused.
- **Named tests:** `open-seed` removing the filed notes (R12), `seed` keeping existing notes and `--discard` leaving the filed ones (R11), and the fenced prompt line (R24) passed, 11 cases in all.
- **Not run:** the interactive filing and `/sdlc:intent` flows, and the paid `run-cases`, which the spec leaves to a person. The pull request close path and the board (R13, R14) rest on the round's gate record, PASS with `Scope: round`.

**`checks.md`, read against the changed text and not run.** I expect each section to pass:

- **Filing drafts the notes:** both filing skills have the three table rows, both source lines and the stand-alone sentence.
- **Notes follow the commit:** both run `inbox-commit … --notes <id>`, then write at the reported path and none where it is null. Both say a retirement removes the notes.
- **A short entry:** both ask for a short entry and send the reasoning to the notes.
- **Who files notes:** the diff adds `--notes` only to the idea and bug skills, and bug's two exclusions are there.
- **Intent takes the notes:** the read comes before Step 1, `take-notes` sits in Step 5 before `sync`, and `batch.md` has both.
- **Spec reads the notes:** the paragraph follows the intent read and comes before Step 1.
- **Build and drop say so:** `seed.md` starts from the written `notes.md`, and drop's Step 2 and its preview name the seeds.
- **Docs:** the four docs carry the new text, and the old wording is replaced in `AGENTS.md` and the factory README.

The scratch repo is left at `/tmp/bh545-r1`.

## Evidence

```
$ bash /tmp/bh545-r1/e2e.sh "$PWD"
$ bash /tmp/bh545-r1/e2e2.sh "$PWD"
$ bash /tmp/bh545-r1/e2e4.sh "$PWD"
$ uv run --group dev pytest -q "tests/test_factory_seed.py::test_open_seed_removes_the_filed_notes" "tests/test_factory_seed.py::test_seed_starts_from_the_filed_notes" "tests/test_factory_seed.py::test_seed_keeps_the_notes_it_has_and_discard_keeps_the_filed_ones" "tests/test_output_checks.py::test_a_fenced_prompt_line_is_no_gap"
$ git diff skills/ docs/ AGENTS.md plugins/factory/README.md
$ git diff plugins/factory/skills plugins/factory/agents plugins/factory/prompts
```
