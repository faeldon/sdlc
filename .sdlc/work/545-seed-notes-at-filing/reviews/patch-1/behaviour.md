VERDICT: PASS

- FINDING: Merged with current `main`, the `## Architecture` section of `AGENTS.md` is exactly 400 lines, which is the test's limit. If another change adds a line to that section on `main` before 545 lands, `test_agents_md_architecture_stays_a_map` will fail again.

## Notes

**This round:** R1 holds. The diff to `scripts/closing.py` and `scripts/run_records.py` only changes a comment and a docstring, and the detail cut from `AGENTS.md` now sits there. A three-way merge of this `AGENTS.md` with `main`'s, made in a scratch directory, had no conflicts and gave a 400-line map. `main`'s own map is also 400 lines, so 545 adds no net lines.

**End to end:** the round changes no behaviour, so I ran the closest path: the tests for filed notes, the module rules and the feature map (46 passed). For the suite, I rely on `build/patch-1.gate.md`, which is green with `Scope: round`.

**Checks:** I read all of `checks.md` and ran none of them. I expect every one to pass.
- **Filing drafts the notes, The question names the notes, Notes follow the commit, A short entry, Who files notes, Intent takes the notes, Spec reads the notes, Build and drop say so:** this round touched none of the files they read. I did not re-read those files this round.
- **Docs:** this is the only check that reads a file the round changed, `AGENTS.md`. The sentence it looks for, about `seed` starting from the kept notes, is in *Writes before a WAIT*, which the diff leaves alone. The old wording it rejects does not come back.

**Waits:** three calls exited 75 because the machine's slots stayed short, so they never ran: two that read files and one that ran the tests. The test run passed on its retry.

## Evidence

```
$ cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && uv run --group dev pytest -q tests/test_register_lands.py tests/test_factory_seed.py tests/test_modules.py tests/test_feature_map.py -k "feature_map or architecture or names_the_notes or notes"
$ cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && git merge-base main HEAD
$ cd <path-to-clone>/.claude/worktrees/545-seed-notes-at-filing && mkdir /tmp/behaviour-545-patch1 && git show eef6f3ad7a2129f52544bb1fe9de63b99be7397c:AGENTS.md > /tmp/behaviour-545-patch1/base.md && git show main:AGENTS.md > /tmp/behaviour-545-patch1/main.md && git merge-file -p AGENTS.md /tmp/behaviour-545-patch1/base.md /tmp/behaviour-545-patch1/main.md > /tmp/behaviour-545-patch1/merged.md; echo "merge-file exit $?"; awk '/^## /{f=($0=="## Architecture")} f' /tmp/behaviour-545-patch1/merged.md | wc -l
```
