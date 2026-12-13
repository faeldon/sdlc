# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] (fixed in round 3: an unquoted heredoc with a body line ending in an odd number of backslashes keeps the call whole) behaviour: plugins/factory/scripts/evidence.py:613: in an unquoted heredoc, bash joins a body line ending in `\` to the next line, so a delimiter line right after it doesn't close the heredoc. `_heredoc_end()` closes there anyway. For `cat <<EOF` / `foo \` / `EOF` / `echo BODY-LINE`, bash prints `echo BODY-LINE` as text, but `command_parts()` makes it a part and `_part_run()` reports it as run with exit 0. This breaks "Never count a citation as run that no call ran"; before this change the call stayed whole. The shape is rare. Fix: for an unquoted delimiter, keep the call whole (return `None`) when a body line ends in an odd number of backslashes, and add this case to the test's stays-whole list.
- [x] pre-existing: plugins/factory/scripts/evidence.py:665: An unquoted `#` stops splitting for the rest of the whole call, not just its line. `# probe\ncat > x <<EOF\na\nEOF\npython3 x` is one part, so citing `python3 x` reads as never ran. A comment should end at its newline. A comment on the heredoc's opening line also keeps the call whole for the same reason. → bug: 2026-12-13-10
