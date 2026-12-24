VERDICT: PASS

The change does what the spec says, end to end, in a scratch host repo:

- **Filing:** `config` names `work.notes` without creating the folder. `inbox-commit --notes` commits, returns a path for each id and leaves `git status` clean. An id the commit doesn't file is refused.
- **Taking notes:** `take-notes` joined both seeds' notes after the text already in the worktree and removed the filed files. A rerun changed nothing.
- **Dropping and retiring:** `drop --check` named the seed and wrote nothing. `drop` put the notes back, closing the drop kept them, and retiring an entry removed its notes.
- **Landing:** `close` removed a note still filed for a retired seed and left another seed's alone.
- **Factory seed path:** `seed` started `notes.md` from the filed notes. A second `seed` kept what had been added, and `--discard` left the filed file. `open-seed` I covered only through its named tests, not by hand.

The named tests I ran passed, including the `AGENTS.md` map and `notes` tests in the third command below. The last gate record, `build/patch-1.gate.md`, is a passing round check (`./check.sh --round`). The full-suite record before it, `build/land-1.gate.md`, failed on one test, `test_agents_md_architecture_stays_a_map`; the patch round was made to fix that.

## Notes

I read each check in `checks.md` against the skill and doc diffs and did not run any of them. I expect all nine to exit 0:

| Check | What I found |
|---|---|
| Filing drafts the notes | Both filing skills have the three rows, both source lines and the "stand alone" sentence. |
| The question names the notes | Both have the old question, the one for notes, "Show them whole" and the credential rule. `bug` also has the multi-entry form. |
| Notes follow the commit | Both run `--notes`, write after the commit, write nothing on a null path and say a retirement removes the notes. |
| A short entry | Both have the "Keep it short" wording, and `bug` includes how to see it. |
| Who files notes | Only `idea` and `bug` pass `--notes`, and `bug` has both exclusions. |
| Intent takes the notes | Intent reads them before drafting and runs `take-notes` before `sync`. The batch file does the same. |
| Spec reads the notes | The paragraph comes after the intent and before Step 1. |
| Build and drop say so | `seed.md`, the build skill and the drop skill have the required wording. |
| Docs | `REFERENCE.md`, `FEATURES.md`, `PROCESS.md`, `AGENTS.md` and the factory README are updated. |

In my first scratch run, `close` refused because the base branch had moved, and rebasing then conflicted on `.sdlc/last-id`. Both came from how I set up the two scratch changes, and the script now resolves them. The cited run is the clean one.

I did not run `run-cases` (paid) or the by-hand session with `claude --plugin-dir`.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && uv run --no-project python /tmp/bc545r2/e2e.py "$PWD"
$ cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && bash /tmp/bc545r2/seed.sh "$PWD"
$ cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_factory_seed.py tests/test_feature_map.py tests/test_output_checks.py::test_a_fenced_prompt_line_is_no_gap -k "notes or feature_map or agents_md or fenced"
```
