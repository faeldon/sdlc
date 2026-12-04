# 244-evidence-from-transcript — entries

## [2026-12-04-20] [idea] Retire read_evidence() and the old-rules evidence fallback

Left undone by 244-evidence-from-transcript, carried forward when it landed: Retire `read_evidence()`, `is_read()` and the fallback once no run in flight predates 244 (the spec's *Ask first*).
See .sdlc/work/244-evidence-from-transcript/notes.md in its commit.
Raised 2026-12-04.

## [2026-12-04-21] [idea] Name a missing evidence record in evidence_problems() instead of falling back

Left undone by 244-evidence-from-transcript, carried forward when it landed: The agent being checked can force the old-rules fallback for its own reply: a directory at its record's path, or an edit to an earlier run's section, makes the next write fail, and then a typed `exit: 0` passes again (the security review's round-1 note, not kept as a change). `land` catches an edited record but not a missing one. Record a failed write under `runs/` and have `evidence_problems()` name the missing record.
See .sdlc/work/244-evidence-from-transcript/notes.md in its commit.
Raised 2026-12-04.

## [2026-12-04-22] [idea] Narrow the evidence redaction's over-matching on names like max_tokens

Left undone by 244-evidence-from-transcript, carried forward when it landed: The credential redaction (round 1, security C1) errs wide: a line such as `max_tokens: 4096` in a call's output is redacted too. Narrow it if a record shows that costing a reader.
See .sdlc/work/244-evidence-from-transcript/notes.md in its commit.
Raised 2026-12-04.
