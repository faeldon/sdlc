# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

## F1. [important] [correctness] A separator on the heredoc's own line keeps the whole call, because `cut()` sets `tangled`.

plugins/factory/scripts/evidence.py:642: A separator on the heredoc's own line keeps the whole call, because `cut()` sets `tangled`. So `cat > x <<'EOF' && python3 x` + body + `EOF`, citing `python3 x`, still reads "never ran". This is the only valid shell way to chain after a heredoc. `cd wt && python3 - <<'EOF' 2>&1 | tail -5` followed by `git status` also stays whole, so neither `cd wt` nor `git status` is a part. The intent says commands before and after a heredoc are parts of their own, and its list of what stays whole has no such case. Fix: when `cut()` runs while a heredoc is pending, remember which part opened it. At the line's end, attach the body through its closing line to that opener's text (the opening-line segment, a newline, then the body). Keep the later same-line parts with their own separators, and start the next part after the closing line with `;`. Add tests for `&&`, `;` and `|` on the opening line, including the `_part_exit` result for each. Also update the two docstrings and the test that expects `cat <<EOF && ls` to stay whole.

Evidence: plugins/factory/scripts/evidence.py:642
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] `HEREDOC_RE.match` accepts a prefix of the delimiter.

plugins/factory/scripts/evidence.py:658: `HEREDOC_RE.match` accepts a prefix of the delimiter. In `cat <<END+1\nfoo\nEND\nrm -rf build\nEND+1` it reads the word as `END`, closes at the body line `END`, and returns `rm -rf build` as a part. That command never ran, which breaks the intent's "Never count a citation as run that no call ran". I confirmed this by calling `command_parts()`. Fix: after the match, `return whole` unless the next character is the command's end, whitespace or one of `;&|<>`, and add this case to the test's stays-whole list. The same check covers `<<EOF''` and `<<E"O"F`.

Evidence: plugins/factory/scripts/evidence.py:658
Class: code review, round 1
Disposition: fixed
By: code

## F3. [pre-existing] [correctness] An unquoted `#` stops splitting for the rest of the whole call, not just its line.

plugins/factory/scripts/evidence.py:665: An unquoted `#` stops splitting for the rest of the whole call, not just its line. `# probe\ncat > x <<EOF\na\nEOF\npython3 x` is one part, so citing `python3 x` reads as never ran. A comment should end at its newline. A comment on the heredoc's opening line also keeps the call whole for the same reason.

Evidence: plugins/factory/scripts/evidence.py:665
Class: code review, round 1
Disposition: recorded
By: code

## F4. [important] [correctness] a delimiter that goes on past `HEREDOC_RE`'s word (`<<EOF+`) is read as `EOF`, so a body line `EOF` closes the heredoc early.

plugins/factory/scripts/evidence.py:535: a delimiter that goes on past `HEREDOC_RE`'s word (`<<EOF+`) is read as `EOF`, so a body line `EOF` closes the heredoc early. Bash prints `echo BODY-LINE` as text, but `command_parts()` makes it a part of its own. A behaviour reply citing it would count it as run, against the constraint "Never count a citation as run that no call ran". Before this change the call stayed whole. Fix: keep the call whole unless the matched delimiter is followed by whitespace, a shell metacharacter or the end of the command, and add a test.

Evidence: plugins/factory/scripts/evidence.py:535
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F5. [important] [correctness] a `&&`, `|`, `||` or `;` on the line that opens a heredoc keeps the whole call as one part.

plugins/factory/scripts/evidence.py:683: a `&&`, `|`, `||` or `;` on the line that opens a heredoc keeps the whole call as one part. This covers `cat > x.py <<'EOF' && python3 x.py` and `python3 - <<'EOF' 2>&1 | tail -5`. Commands on other lines (`cd wt` before, `git status` after) then can't be cited. The intent's Outcome says the commands before and after a heredoc are parts of their own, and its list of calls that stay whole doesn't include this one. Fix: keep the opening line's chain and the body together as needed, but still split off the commands on earlier lines and after the closing delimiter, and test both shapes.

Evidence: plugins/factory/scripts/evidence.py:683
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F6. [nit] [context] the list of heredocs "it can't read" names only an unclosed one and a split on the opening line.

plugins/factory/scripts/evidence.py:625: the list of heredocs "it can't read" names only an unclosed one and a split on the opening line. A `<<\EOF` (which `HEREDOC_RE` doesn't match) or a newline between `<<` and its word also keeps the call whole, so adding "or a delimiter `HEREDOC_RE` doesn't match" would complete it

Evidence: plugins/factory/scripts/evidence.py:625
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F7. [nit] [correctness] in an unquoted heredoc, bash joins a body line ending in `\` to the next one, so a delimiter right after it closes nothing.

plugins/factory/scripts/evidence.py:613: in an unquoted heredoc, bash joins a body line ending in `\` to the next one, so a delimiter right after it closes nothing. `command_parts()` closes there anyway: for `cat <<EOF` / `foo \` / `EOF` / `echo NEVER` / `EOF` it returns `echo NEVER` as a part, though bash only printed it. It takes a contrived body. Fix: keep the call whole when the delimiter is unquoted and the line before the closing one ends in an odd number of backslashes.

Evidence: plugins/factory/scripts/evidence.py:613
Class: code review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: code

## F8. [nit] [correctness] any `#` comment on the line that opens a heredoc keeps the whole call, as in `cat <<EOF # note`, because the `break` leaves the heredoc pending.

plugins/factory/scripts/evidence.py:678: any `#` comment on the line that opens a heredoc keeps the whole call, as in `cat <<EOF # note`, because the `break` leaves the heredoc pending. This errs on the safe side, but neither the intent's nor the docstring's list of calls that stay whole names it. Skipping to the newline while a heredoc is pending would split it.

Evidence: plugins/factory/scripts/evidence.py:678
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F9. [important] [correctness] in an unquoted heredoc, bash joins a body line ending in `\` to the next line, so a delimiter line right after it doesn't close the heredoc.

plugins/factory/scripts/evidence.py:613: in an unquoted heredoc, bash joins a body line ending in `\` to the next line, so a delimiter line right after it doesn't close the heredoc. `_heredoc_end()` closes there anyway. For `cat <<EOF` / `foo \` / `EOF` / `echo BODY-LINE`, bash prints `echo BODY-LINE` as text, but `command_parts()` makes it a part and `_part_run()` reports it as run with exit 0. This breaks "Never count a citation as run that no call ran"; before this change the call stayed whole. The shape is rare. Fix: for an unquoted delimiter, keep the call whole (return `None`) when a body line ends in an odd number of backslashes, and add this case to the test's stays-whole list.

Evidence: plugins/factory/scripts/evidence.py:613
Class: behaviour review, round 2
Disposition: fixed
By: behaviour
