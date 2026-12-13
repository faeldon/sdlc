DECISION: READY

**Why:** The one change left open when the rounds ran out, the trailing backslash in an unquoted heredoc, is fixed. `_heredoc_end()` now keeps such a call whole, the test's stays-whole list covers it, and all three round-3 reviewers pass. I read the code and found no finding that lets a command that never ran count as run.

**Open items**
- None is an unresolved CHANGE. The code reviewer's round-3 NIT stands: a `#` comment on a heredoc's opening line keeps the whole call, which errs on the safe side.

**Decisions to confirm**
- There is no open default and no blocking question. D1 and D2 are still unticked, but they are the earlier approver's two looks at the backslash case, which round 3 fixed.

**For the person at ship**
- **Look first:** the heredoc branch of `command_parts()` and `_heredoc_end()` in `plugins/factory/scripts/evidence.py`.
- **Still kept whole, though valid bash:** each of these can still cost a mend, but none counts anything falsely. The intent's list of calls that stay whole doesn't name them.
  - A `#` comment on the opening line.
  - An opening line ending in `&&` or `;`.
  - Heredocs in two parts of one line.
  - A delimiter the pattern doesn't match, such as `<<\EOF`.
- **Gate:** round 3's record is PASS at `Scope: round` (`./round-check.sh`) only. The builder says `./check.sh` also exited 0, but no vouched record I read shows it.
- **Findings file:** F7 is marked `minor`, but it is the same backslash fault as F9, which is fixed.
- **Published interfaces:** none. The intent says *Contracts: none*.

- IMPACT: patch — the factory's evidence check now accepts citations of commands in a call that holds a heredoc, so fewer runs stop for a mend.

**Undone items**
- UNDONE: pre-existing: plugins/factory/scripts/evidence.py:665: An unquoted `#` stops splitting for the rest of the whole call, not just its line. `# probe\ncat > x <<EOF\na\nEOF\npython3 x` is one part, so citing `python3 x` reads as never ran. A comment should end at its newline. A comment on the heredoc's opening line also keeps the call whole for the same reason. → bug: med: plugins/factory/scripts/evidence.py: A `#` comment stops command_parts() splitting the rest of the call, so a command that ran reads as never ran
