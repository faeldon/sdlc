# Notes

- [x] `_task_names()` reads `Makefile`, `makefile` and `GNUmakefile` each by `is_file()`, so on a → nit: 2026-12-30-68
  case-insensitive filesystem (macOS, Windows) one `Makefile` is read twice and `readiness` lists
  each of its tasks twice under `candidates`. Not this change's: its test compares sets, as
  `test_candidates_come_from_the_repos_own_task_files` already did.
