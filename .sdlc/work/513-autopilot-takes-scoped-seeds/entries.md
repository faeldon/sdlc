# 513-autopilot-takes-scoped-seeds — entries

## [2026-12-22-1] [idea] Make `.sdlc/reports/` and its `.gitignore` before autopilot's ranking file is written

Left undone by 513-autopilot-takes-scoped-seeds, carried forward when it landed: The ranking file is ignored only through the `.gitignore` that `factory._reports()` writes in `.sdlc/reports/`. Any factory step makes it, but `--preview` is pinned to write nothing, so a host where no factory step has run yet would see `.sdlc/reports/autopilot-ranking.md` untracked until `--begin` removes it. A later change could have `factory.py config` (Step 0) or the skill make the folder with its `.gitignore` first.
See .sdlc/work/513-autopilot-takes-scoped-seeds/notes.md in its commit.
Raised 2026-12-22.

## [2026-12-22-2] [nit] the `shown` ranking block is uncapped and sits before `Bounds:`, so a long ranking can push the bounds and guards past the dialog's 40-line cut

Raised by the security review of 513-autopilot-takes-scoped-seeds, round 1: plugins/factory/scripts/autopilot.py:2161: the `shown` ranking block is uncapped and sits before `Bounds:`, so a long ranking can push the bounds and guards past the dialog's 40-line cut

Theme: robustness
Paths: plugins/factory/scripts/autopilot.py
Cost: S
Value: med
Raised by: 513-autopilot-takes-scoped-seeds (contract)
