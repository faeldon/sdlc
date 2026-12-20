VERDICT: PASS

The change has no runnable end-to-end path. It edits an agent prompt and a README, and the script is untouched. So I compared the diff with the intent's Approach and Outcome, and read the three checks against the changed text.

- **Step 3 in `builder.md`:** *Prove it can fail* comes after Green. It matches the Approach: edit to break the code, run the test by name, see it fail on its assertion, restore with Edit, run it green again, and cite only the green run.
- **Constraints:** the step bans `sed -i` and `git stash`. It also bans `git checkout`, which the intent didn't list; I don't count that against the change. It exempts requirements proved by a `checks.md` check or marked `- UNTESTABLE:`. It requires leaving no change behind from the proof.
- **Rework rounds:** the rework paragraph now has kept changes follow the same proof and docs check.
- **Docs step:** *The lists your docs restate* sits in *What you return*, before the report. It uses `git grep -n` and cites the search in `## Evidence`. It also covers the negated `! git grep` form, which fits the evidence contract.
- **Report shape:** the report line kinds are unchanged, and no script was touched.
- **Renumbering:** Refactor is now step 4. The only in-file reference to a step number is "step 1", which is still correct.
- **README:** one bullet, *Proved before it is handed back*, names both steps and points to `builder.md`.
- **Gate:** the record `build/round-1.gate.md` shows PASS (Scope: round, exit 0), so I did not rerun it.

## Notes

All three `checks.md` checks are read, not run. After whitespace normalisation I expect each to exit 0:

- **The builder proves each new requirement's test can fail:** expected to pass. `builder.md` holds `**Prove it can fail.**`, `fail on its assertion` (in "see it fail on its assertion, not on an import…") and `Cite only the green run`.
- **The builder checks the counts and lists its docs restate:** expected to pass. `builder.md` holds `**The lists your docs restate.**` and ``cite the search in `## Evidence` ``.
- **The factory README names both steps:** expected to pass. The README holds `**Proved before it is handed back.**`.

## Evidence

```
$ git diff HEAD -- plugins/
$ grep -n -i "step [0-9]\|steps 1\|step 3" plugins/factory/agents/builder.md; git grep -n -i "builder.md.*step [0-9]\|Refactor\*\*" -- plugins docs tests | head
```
