# 494-instruction-names-and-panel — entries

## [2026-12-20-39] [nit] Lead `instruct --hook`'s open lines with the instruction's name

Left undone by 494-instruction-names-and-panel, filed as a nit when it landed: `instruct --hook` (after a context summary) still prints each open line's words, not its name. The intent didn't name the hook, so it was left as it is; leading its lines with the name would match `status`.
See .sdlc/work/494-instruction-names-and-panel/notes.md in its commit.

Theme: instructions
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: low
Raised by: 494-instruction-names-and-panel
