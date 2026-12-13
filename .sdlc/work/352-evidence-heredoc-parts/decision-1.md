DECISION: ESCALATE

**Why:** The rounds ran out with one kept change still open. In an unquoted heredoc whose body line ends in `\`, `command_parts()` reports text bash never ran as a part that exited 0, which breaks the intent's "Never count a citation as run that no call ran". I confirmed it by reading `_heredoc_end()` and `command_parts()`: the closing-line test ignores a trailing backslash, and `pending` doesn't record whether the delimiter was quoted.

**Open items**
- CHANGE (behaviour, round 2; the code reviewer raised the same defect as a NIT): `plugins/factory/scripts/evidence.py:613`: a delimiter line after a body line ending in `\` still closes an unquoted heredoc, so body text becomes a part that counts as run.

**Decisions to confirm**
- None. The change has no `decisions.md` and no open default.

**Escalations**
- ESCALATED: look: `plugins/factory/scripts/evidence.py: _heredoc_end() / command_parts()` — an unquoted heredoc with a body line ending in `\` lets a command that never ran count as run. Fix it before landing.

## Reconsider the approach
Keep the approach and the intent, but fix the trailing-backslash case by hand before this lands, because it lets the evidence check accept a command that never ran.

- **What kept coming back:** each round found a heredoc shape where the hand-written reader and bash disagree about where the body ends or what stays joined.
  - Round 1: a delimiter read as only its prefix (`END+1`, `EOF+`), and a separator on the opening line keeping the whole call. Both are fixed.
  - Round 2: a backslash continuation before the closing line.
- **What should change:** only the code. The intent's rule is right and caught all the unsafe cases.
- **Next step:**
  - Have `pending` carry whether the delimiter was quoted.
  - For an unquoted one, return the whole call when any body line ends in an odd number of backslashes.
  - Add `cat <<EOF` / `foo \` / `EOF` / `echo BODY-LINE` / `EOF` and the shape without the second `EOF` to the stays-whole list, then run `sdlc.py gate 352`.
- **If another shape like this turns up:** prefer keeping the call whole over teaching the reader more of bash. A false "never ran" costs one mend, while a false "ran" defeats the check.

**For the person at ship**
- **Look first:** the heredoc branch of `command_parts()` and `_heredoc_end()` in `plugins/factory/scripts/evidence.py`.
- **Shapes that still stay whole:** these err on the safe side, but the intent's list doesn't name them.
  - A `#` comment on the opening line.
  - An opening line ending in `&&` or `;`.
  - Heredocs in two parts of one line.
  - A delimiter the pattern doesn't match, such as `<<\EOF`.
- **Gate:** round 2's gate passed at `Scope: round` only (`./round-check.sh`), so the full `./check.sh` hasn't run on this build.
- **Published interfaces:** none. The intent says *Contracts: none*.

- IMPACT: patch — the factory's evidence check now accepts citations of commands in a call that holds a heredoc, so fewer runs stop for a mend.

**Undone items**
- UNDONE: behaviour: plugins/factory/scripts/evidence.py:613: in an unquoted heredoc, bash joins a body line ending in `\` to the next line, so a delimiter line right after it doesn't close the heredoc. `_heredoc_end()` closes there anyway. For `cat <<EOF` / `foo \` / `EOF` / `echo BODY-LINE`, bash prints `echo BODY-LINE` as text, but `command_parts()` makes it a part and `_part_run()` reports it as run with exit 0. This breaks "Never count a citation as run that no call ran"; before this change the call stayed whole. The shape is rare. Fix: for an unquoted delimiter, keep the call whole (return `None`) when a body line ends in an odd number of backslashes, and add this case to the test's stays-whole list. → seed: Keep a heredoc call whole when a backslash joins a body line to its delimiter (drop this if it is fixed before landing)
- UNDONE: pre-existing: plugins/factory/scripts/evidence.py:665: An unquoted `#` stops splitting for the rest of the whole call, not just its line. `# probe\ncat > x <<EOF\na\nEOF\npython3 x` is one part, so citing `python3 x` reads as never ran. A comment should end at its newline. A comment on the heredoc's opening line also keeps the call whole for the same reason. → bug: med: plugins/factory/scripts/evidence.py: A `#` comment stops command_parts() splitting the rest of the call, so a command that ran reads as never ran
