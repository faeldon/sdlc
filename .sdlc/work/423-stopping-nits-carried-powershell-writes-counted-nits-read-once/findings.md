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

## F1. [nit] [correctness] `ac` is also a Unix program (`/usr/sbin/ac` on macOS, login accounting), and `_shell()` reads `Bash` calls too, so `ac -p` in Bash counts as a file write and the comment's "where no program shares them" is false.

scripts/metrics.py:833: `ac` is also a Unix program (`/usr/sbin/ac` on macOS, login accounting), and `_shell()` reads `Bash` calls too, so `ac -p` in Bash counts as a file write and the comment's "where no program shares them" is false. Drop `ac` (and consider `ni`, which `@antfu/ni` installs as a program), or match the aliases only for `PowerShell` calls.

Evidence: scripts/metrics.py:833
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F2. [nit] [correctness] the list of shapes `shell_edits=` counts doesn't name the PowerShell cmdlets now counted (left to the docs reviewer if they raise it).

docs/REFERENCE.md:2184: the list of shapes `shell_edits=` counts doesn't name the PowerShell cmdlets now counted (left to the docs reviewer if they raise it).

Evidence: docs/REFERENCE.md:2184
Class: code review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: code

## F3. [important] [correctness] `PS_WRITES` includes the aliases `ac` and `ni`, and `_shell()` applies it to Bash commands too, so `ac -p` and `ac -d` (BSD's accounting command, `/usr/sbin/ac` on this Mac, which only reads) and `ni --version` (@antfu/ni's binary) each count as a file write in `shell_edits=`.

scripts/metrics.py:833: `PS_WRITES` includes the aliases `ac` and `ni`, and `_shell()` applies it to Bash commands too, so `ac -p` and `ac -d` (BSD's accounting command, `/usr/sbin/ac` on this Mac, which only reads) and `ni --version` (@antfu/ni's binary) each count as a file write in `shell_edits=`. The intent allows aliases only "where unambiguous", `shell_edits=` must keep its meaning, and the comment's "where no program shares them" is false. Drop both aliases or count them only for a `PowerShell` call, and add `ac -p` as a no-write test case.

Evidence: scripts/metrics.py:833
Class: behaviour review, round 1
Disposition: fixed
By: behaviour

## F4. [important] [context] it defines `shell_edits=` by listing the shapes it counts (a redirect, `tee`, `sed -i`, `perl -i`, `patch`, `git apply`, an inline Python script) and says a shape not named isn't counted.

docs/REFERENCE.md:2183: it defines `shell_edits=` by listing the shapes it counts (a redirect, `tee`, `sed -i`, `perl -i`, `patch`, `git apply`, an inline Python script) and says a shape not named isn't counted. `metrics._shell()` now also counts PowerShell's `Set-Content`, `Out-File`, `Add-Content` and `New-Item` (not with `-ItemType Directory`), plus the aliases `ac` and `ni`, so the doc says these are uncounted when they are counted. Edit lines 2183-2184 to read: `shell_edits=` (shell commands that write a file: a redirect outside `/dev/` or a temp dir, `tee`, `sed -i`, `perl -i`, `patch`, `git apply`, an inline Python script that writes, or PowerShell's `Set-Content`, `Out-File`, `Add-Content` (or `ac`) and `New-Item` (or `ni`) but of a directory), …

Evidence: docs/REFERENCE.md:2183
Class: docs review, round 1
Disposition: fixed
By: docs
