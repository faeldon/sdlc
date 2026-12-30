# 689-paid-evals-in-setup-and-the-real-reply-rule — entries

## [2026-12-30-68] [nit] `_task_names()` lists a Makefile's tasks twice on a case-insensitive filesystem

Left undone by 689-paid-evals-in-setup-and-the-real-reply-rule, filed as a nit when it landed: `_task_names()` reads `Makefile`, `makefile` and `GNUmakefile` each by `is_file()`, so on a case-insensitive filesystem (macOS, Windows) one `Makefile` is read twice and `readiness` lists each of its tasks twice under `candidates`. Not this change's: its test compares sets, as `test_candidates_come_from_the_repos_own_task_files` already did.
See .sdlc/work/689-paid-evals-in-setup-and-the-real-reply-rule/notes.md in its commit.

Theme: readiness
Paths: scripts/sdlc.py
Cost: S
Value: low
Raised by: 689-paid-evals-in-setup-and-the-real-reply-rule
