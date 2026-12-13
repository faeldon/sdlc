# 352-evidence-heredoc-parts — entries

## [2026-12-13-10] [bug] A `#` comment stops command_parts() splitting the rest of the call, so a command that ran reads as never ran

Found by the review of 352-evidence-heredoc-parts.
pre-existing: plugins/factory/scripts/evidence.py:665: An unquoted `#` stops splitting for the rest of the whole call, not just its line. `# probe\ncat > x <<EOF\na\nEOF\npython3 x` is one part, so citing `python3 x` reads as never ran. A comment should end at its newline. A comment on the heredoc's opening line also keeps the call whole for the same reason.

Severity: med
Paths: plugins/factory/scripts/evidence.py
