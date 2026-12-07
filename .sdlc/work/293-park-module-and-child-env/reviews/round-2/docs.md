Test change done (lines 717-718 assert shared/unshared). The doc line is unchanged, so the nit still holds.

VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:228: "Every host command the factory runs (…)" reads as covering all of them, but the worktree setup, UI server and screenshot command are not given an `SDLC_CPUS` share. Naming the check and the build instead of "every host command" would remove the doubt. {docs S low}
- Done well: the rework's test now asserts which children share `jobs` and which take none (tests/test_modules.py:717-718). That matches the kept change.
- Read: AGENTS.md, docs/REFERENCE.md (SDLC_CPUS section), tests/test_modules.py (child_env tests). I did not run the gate.
