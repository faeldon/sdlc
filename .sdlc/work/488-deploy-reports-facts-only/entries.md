# 488-deploy-reports-facts-only — entries

## [2026-12-20-32] [nit] make the drawer's "no open deploy" sentence neutral

Left undone by 488-deploy-reports-facts-only, filed as a nit when it landed: The board's deploy drawer, once its entry is gone, says `No open deploy for <change> now: sdlc.py deployed cleared it.` An entry also goes when a rerun's deploy exits 0, so the sentence can name the wrong cause. `test_the_deploy_drawer_is_built_by_h` pins the wording, which this change kept; a neutral `No open deploy for <change> now.` would need that pin moved.
See .sdlc/work/488-deploy-reports-facts-only/notes.md in its commit.

Theme: ux
Paths: scripts/board.html, tests/test_board.py
Cost: S
Value: low
Raised by: 488-deploy-reports-facts-only
