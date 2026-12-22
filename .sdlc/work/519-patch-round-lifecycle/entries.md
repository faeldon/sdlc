# 519-patch-round-lifecycle — entries

## [2026-12-22-8] [nit] the status skill should say a put-back change's Landing line is a wait while its patch round runs

Left undone by 519-patch-round-lifecycle, filed as a nit when it landed: `skills/status/SKILL.md` still says a put-back change's Landing line is always `→ /sdlc-factory:land NNN`; while a patch round runs it is now the wait for that round. Left out: the spec names the land skill's prose alone, and an edit there puts `/sdlc:status`'s paid cases in scope.
See .sdlc/work/519-patch-round-lifecycle/notes.md in its commit.

Theme: docs
Paths: skills/status/SKILL.md
Cost: S
Value: med
Raised by: 519-patch-round-lifecycle
