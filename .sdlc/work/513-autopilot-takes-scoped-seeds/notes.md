# Notes

- [x] The ranking file is ignored only through the `.gitignore` that `factory._reports()` writes → seed: 2026-12-22-1
  in `.sdlc/reports/`. Any factory step makes it, but `--preview` is pinned to write nothing, so a
  host where no factory step has run yet would see `.sdlc/reports/autopilot-ranking.md` untracked
  until `--begin` removes it. A later change could have `factory.py config` (Step 0) or the skill
  make the folder with its `.gitignore` first.
