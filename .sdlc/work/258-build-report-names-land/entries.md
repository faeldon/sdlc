# 258-build-report-names-land — entries

## [2026-12-04-51] [idea] Sweep the remaining "ready to ship" hand-off wording to land-first (build description, factory README, decide skill, root README)

Left undone by 258-build-report-names-land, carried forward when it landed: Other places still say a factory change is "ready to ship" with ship as the hand-off, left out because the intent's Approach confines the change to build's four paragraphs: the build skill's own `description` (line 3: "ready for the person to ship", "Not for committing or shipping (/sdlc:ship, which the person runs)"), `plugins/factory/README.md` line 752 (its "changes ready to ship", which names `ready`'s own help text in `factory.py`), `plugins/factory/skills/decide/SKILL.md` (line 45) and the root `README.md` (line 171).
See .sdlc/work/258-build-report-names-land/notes.md in its commit.
Raised 2026-12-04.

## [2026-12-04-52] [idea] Reword factory README line 752 to "ready to land" (and check `ready`'s help text in `factory.py`)

Left undone by 258-build-report-names-land, carried forward when it landed: code: [correctness] plugins/factory/README.md:752: the same "ready to ship" wording the diff replaced elsewhere remains here: "the changes ready to ship and their order (`ready`)". Edit it to "ready to land" so the README is consistent with the lines changed at 60 and 72.
See .sdlc/work/258-build-report-names-land/notes.md in its commit.
Raised 2026-12-04.
