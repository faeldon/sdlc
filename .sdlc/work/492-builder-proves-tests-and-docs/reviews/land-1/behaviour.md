VERDICT: PASS

Nothing in this change runs. It edits the builder's prompt and the factory README, and it adds no script, so I ran no end-to-end command. The closest check is that the new prompt text is in place and fits the surrounding text.

## Notes

The spec names no runnable path. For a path I read the diff against the intent's Approach.

- **Approach, edit 1:** `builder.md` step 3, **Prove it can fail.**, comes after Green. It matches the Approach. It requires:
  - a small Edit to break the code, and the test run by name;
  - a failure on the assertion, not on an import or a missing name;
  - the code put back with Edit, never `sed -i`, `git stash` or `git checkout`, then a green rerun;
  - the red run reported in prose and only the green run cited, so the evidence check's failed-last-run stop never fires;
  - a requirement proved by a `checks.md` check, or marked UNTESTABLE, needs no broken run;
  - no leftover change from the proof.
- **Approach, edit 2:** *What you return* now starts with **The lists your docs restate.** It names the `git grep -n` search, the docs to search (`README.md`, `docs/`, and the docstrings of the modules the diff touches), and citing the search in Evidence. It also covers a search that should find nothing, citing it negated.
- **Rework rounds:** the rework paragraph now applies both steps to a kept change.
- **Step numbers:** Refactor became step 4. Every "step 1" reference I found in `builder.md` still means the red-first step, and the other "step N" hits are in `skills/build/SKILL.md`, which has its own numbering. The README addition is accurate.
- **Gate:** `build/round-1.gate.md` is `GATE: PASS` (round scope). I did not run the gate.

`checks.md` holds three checks. I read them and did not run them.

1. **The builder proves each new requirement's test can fail.** I expect it to pass. `builder.md` has "**Prove it can fail.**", "see it fail on its assertion" and "Cite only the green run", and each phrase sits within one line.
2. **The builder checks the counts and lists its docs restate.** I expect it to pass. `builder.md` has "**The lists your docs restate.**" and "cite the search in `## Evidence`" on one line.
3. **The factory README names both steps.** I expect it to pass. The README has "**Proved before it is handed back.**".

I read all three against the diff. After whitespace collapse, each fixed string appears as the check expects.

## Evidence

```
$ git diff --stat 70037e8897d7beee44814e5c5a4cb8777d8f69e6...HEAD
$ git diff 70037e8897d7beee44814e5c5a4cb8777d8f69e6...HEAD -- plugins/
$ git grep -nE "step [0-9]|three steps|Refactor\*\*|\*\*Green" -- plugins/factory/agents/builder.md plugins/factory/README.md plugins/factory/skills docs
```
