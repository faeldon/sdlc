---
type: regex
target: {source: file, path: .sdlc/work/002-rename-drafts/findings.md}
pattern: '^(?:(?!## )[^\n]*\n)*[ \t]*>?[ \t]*Behaviour check:[ \t]*(?:ran|skipped)\b'
---
The findings.md the run left says in its note, before its first finding, whether the behaviour check ran, as ship's own reader reads it, whichever tool wrote the line.
