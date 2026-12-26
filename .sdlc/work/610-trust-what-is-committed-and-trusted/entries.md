# 610-trust-what-is-committed-and-trusted — entries

Retire 2026-12-26-23: taken in by 610-trust-what-is-committed-and-trusted
Retire 2026-12-26-31: taken in by 610-trust-what-is-committed-and-trusted
Retire 2026-12-26-32: taken in by 610-trust-what-is-committed-and-trusted

## [2026-12-26-50] [idea] `there()` in triage's verdict and notes posters should compare what this call posts, not any earlier verdict or notes

Left undone by 610-trust-what-is-committed-and-trusted, carried forward when it landed: `there()` matches too much: `post_verdict()`'s is `number in verdicts(home)`, any verdict on the issue, and `post_notes()`'s is `ident in seen["notes"]`, any notes for the entry. A run stopped after `sending` but before a *new* verdict (or new notes) was posted, on an issue that already holds an older one, reads the older as this one and never posts it. `there()` should compare the parsed verdict (or the notes' text) with what this call posts. Outside the named function, so left here.
See .sdlc/work/610-trust-what-is-committed-and-trusted/notes.md in its commit.
Raised 2026-12-26.
