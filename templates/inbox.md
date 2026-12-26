# Inbox

> Where change requests arrive, before anyone decides to act on them. Every entry is a **seed**,
> something a change may grow from, and its tag is its kind: `[idea]` a change someone proposes,
> `[bug]` something already shipped that is broken, `[nit]` a finding `/sdlc:ship` (or the
> factory's landing) approved unfixed. Each is a `## [YYYY-MM-DD-n] [idea] <title>` heading, its id the day it came in and a
> count from `sdlc.py next-entry`, then a few lines on why and where it came from. A `[bug]` has
> `Severity:` (a word from the process doc), `Paths:` and, once confirmed, `Introduced by:
> NNN-slug` lines; a `[nit]` has `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by: NNN-slug
> (pass)` lines. An idea or a bug may carry a `Theme:` line, which groups it with others in
> status, and a `Priority: high` or `Priority: low` line, which puts it before or after everything
> else. A seed that must wait for others carries an `After: <id>, <id>` line. An entry is
> named by its id, written bare, or by its title, quoted. `/sdlc:status` reads the tags and those
> lines to put forward what's next. `/sdlc:intent` promotes a seed into a change, whose type
> (`feature`, `fix`, `refactor`, `docs`, `chore`…, listed in the process doc) its kind suggests;
> the open change's `idea:` line marks the seed taken, with no edit here, and that change's close
> removes the entry, in its `Close` commit, and history keeps it. An idea tagged `[building]`,
> which older versions wrote, reads as taken too. A `[seed]` tag, from before ideas had their
> own, reads as `[idea]`.
