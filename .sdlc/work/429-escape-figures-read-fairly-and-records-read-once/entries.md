# 429-escape-figures-read-fairly-and-records-read-once — entries

## [2026-12-18-3] [idea] Keep the retro memo across `-c k=v`, `tag` and `for-each-ref` reads, in the factory's and core's pinned classifier together

Left undone by 429-escape-figures-read-fairly-and-records-read-once, carried forward when it landed: The 8 repeats a change left cross a read the classifier calls a write, which empties the memo: `_workarounds()`' `git -c core.quotePath=false log …` (its verb read as `-c`), `tag --contains`/`--merged`, `for-each-ref` and `grep`. Each is a read of refs or a tree; keeping them means changing `factory.py`'s `_git_class()` and core's pinned copy together (a `-c k=v` prefix skipped before the verb, `tag --list`/`--contains`/`--merged` and `for-each-ref` kept), and `_lookback()` rereading `_change_rows()` for changes the window already sized.
See .sdlc/work/429-escape-figures-read-fairly-and-records-read-once/notes.md in its commit.
Raised 2026-12-18.
