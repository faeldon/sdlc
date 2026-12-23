VERDICT: PASS

I found no doc line that the diff makes false. Nothing the diff adds is missing from the docs a reader would check.

- **Plain-numbered specs:** `docs/REFERENCE.md` (lines 2817-2818) and `plugins/factory/README.md` (lines 993-995) say such a spec reads each item as `R<n>`. They also say `amend` writes `<k>.`, and that `move` and `rewrite` keep the plain number. This matches `requirement_items()`, `amend_spec()` and `rewrite_spec()`.
- **`instruct --set --clear`:** `docs/REFERENCE.md`, the factory README and `docs/FEATURES.md` describe it, including the refusal beside a file that sets the same part. This matches `cmd_instruct_set()`.
- **Unchanged text that still holds:** `docs/REFERENCE.md:3034` already says close counts the top-level `<n>.` items when there are no `R<n>` ones. `AGENTS.md` still correctly says `move`, `amend` and `rewrite` are the only edits to an approved spec. `README.md` and `docs/CONTRIBUTING.md` turned up nothing about either behaviour in my searches.

## Notes

- NIT: docs/REFERENCE.md:2818: the new sentence sits before "It is the second fixed edit of an approved spec beside `move`", so "It" now seems to point at `rewrite` or the plain number; write "`amend` is the second…" {docs S low}
- NIT: docs/REFERENCE.md:2818: the edited line, and `plugins/factory/README.md:995`, run well past the wrap width of the lines around them; rewrap them {docs S low}

**Done well:** every place that described the `R<k>.` line or the `instruct --set` behaviour that I found was updated in this change, including `skills/build/answers.md` and the instruct skill. The old "replaced but not removed" wording is gone from the skill.

**Read:**
- The full `git diff` and `git status`.
- `intent.md`, `plan.md` and `build/round-1.md`. This Tier 1 change has no `spec.md`, and there is no `decisions.md`.
- The relevant passages of the four named docs, found by searching them and reading around the hits, not end to end. I also searched `docs/FEATURES.md` and the factory README.

**Commands run:** `git status`, `git diff`, `grep`, `sed`, `awk`, `cat` and `ls`. I ran no tests or gate.
