# 392-guard-command-position — entries

## [2026-12-15-20] [idea] Guard: scan a quoted heredoc body fed to a shell line by line

Left undone by 392-guard-command-position, carried forward when it landed: `bash <<'EOF'` whose body holds an unmatched apostrophe (`don't`) can't be scanned as commands, so the whole call falls back to `RUN_RE`: a plain-form run in a command position is still refused, while a run `RUN_RE` doesn't cover (behind `sudo`, say) passes. Following a quoted body line by line, as bash's own reading of the script does, would close that.
See .sdlc/work/392-guard-command-position/notes.md in its commit.
Raised 2026-12-15.

## [2026-12-15-21] [nit] Reword the guard's refusal advice so it doesn't send the model to ask for a skill when it only mentioned a step

Left undone by 392-guard-command-position, filed as a nit when it landed: pre-existing: [context] docs/REFERENCE.md:~574: the refusal text tells the model to ask the person to start the owning skill. That is correct for a real run, but it is the wrong advice for a mention. The new matching makes this case rarer, so it is not this change's to fix.
See .sdlc/work/392-guard-command-position/notes.md in its commit.

Theme: docs
Paths: docs/REFERENCE.md
Cost: S
Value: low
Raised by: 392-guard-command-position
