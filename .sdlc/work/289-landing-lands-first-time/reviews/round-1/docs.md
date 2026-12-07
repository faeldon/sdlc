VERDICT: PASS

The docs match the diff, so there are no CHANGE lines.

## Notes
- NIT: docs/REFERENCE.md:1753: the new `[land] behind` clause makes this line much longer than the paragraph's wrap width {docs S low}.
- NIT: plugins/factory/README.md:118 and plugins/factory/skills/land/SKILL.md:239: both also run past the wrap width after the edit {docs S low}.
- The diff adds each new behaviour to the right doc, once:
  - `[land] behind` is in REFERENCE.md, the factory README (prose and config table) and the land skill's signal list.
  - Replaying a gate-ejected change's resolution is in the README and the land skill's `resolve` step.
  - `--fix` once per change is in the README's command list and the skill's steps.
  - The advice to join lines before grepping prose is in `templates/checks.md`.
- No stale lines were named, and AGENTS.md's train summary stays true: replaying a resolution is detail the README and skill already cover.
- I read AGENTS.md (by grep only for "fix"/"rewrap" and the train paragraph), docs/CONTRIBUTING.md (grep only), README.md (grep only), the REFERENCE.md and factory README diffs, and the land SKILL.md diff. I ran `git status`, `git diff --stat` and greps. I did not read the full AGENTS.md or CONTRIBUTING.md. I did not check that the `behind = 20` default or the `--fix` behaviour match `factory.py` and `landing.py`.
