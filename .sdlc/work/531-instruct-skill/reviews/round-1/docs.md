VERDICT: PASS

## Notes

No doc I read now says something false because of this diff. The script found no stale lines, and I found none by search.

- NIT: docs/REFERENCE.md:2691: "a file whose part is none left empty" is hard to parse; "leaving empty any file whose part the line has none of" reads more clearly. {docs S low}
- NIT: docs/FEATURES.md:83: this rewritten line says `instruct --set` re-ranks a line or gives it new how-to-check words, but omits the new name. The new skill entry at line 116 does list renaming. The omission predates this change. {docs S low}

**Done well**
- `skills/build/words.md` now points to the instruct skill instead of keeping a second copy of the rules. `prompts/orienting.md` points to the same place, and a test enforces it.
- The factory README adds the command to its list of skills and leads *Your instructions about the queue* with it. It matches the new `SKILL.md` on the four files, the empty-file rule and `--clarified`.
- The board's new title is carried through `docs/REFERENCE.md` and the factory README, and I found no "Focus priorities" or focus-panel title left in the docs I searched.
- `AGENTS.md`'s list of writing skills now includes `instruct`.

**Read**
- The change folder's `intent.md` (truncated in the output), `spec.md`, `plan.md` and `checks.md`. There is no `decisions.md`.
- The whole diff, including the new `plugins/factory/skills/instruct/SKILL.md`.
- The relevant parts of `README.md`, `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` (by search) and `plugins/factory/README.md`. `AGENTS.md` came from the session context and the diff.
- The top of the gate record, `build/round-1.gate.md`, which shows PASS.

**Commands:** `git status`, `git diff`, `git diff --stat`, `git ls-files --others --exclude-standard`, and `grep` and `sed` reads. I did not run the gate, any tests or the `checks.md` section.
