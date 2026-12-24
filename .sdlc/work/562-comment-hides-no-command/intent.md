---
id: 562
slug: comment-hides-no-command
tier: 1
impact: patch
stage: shipped
created: 2026-12-25
opened: 2026-12-24T16:13Z
updated: 2026-12-25
shipped: 2026-12-25
idea: 2026-12-24-31
depends_on:
serves: [O6]
origin: self
fixes: [2026-12-24-31]
---

# 562 — A comment with an apostrophe hides no command from the read-only list

## Problem

`landing.read_only_command()` in `plugins/factory/scripts/landing.py` passes a check whose comment holds an apostrophe and a later command. Given `true # it's`, then `rm -rf x`, then `# '`, one per line, it returns None (read-only), while `rm -rf x` alone is refused (seen on 2026-12-24 by calling the function on that text). `_simple_commands()` splits on newlines outside quotes but knows nothing of comments, so the apostrophe in `it's` opens a single quote that runs to the last line, the three lines are read as one command whose program is `true`, and `rm -rf x` is never judged. The list decides which acceptance checks `precheck` and the landing loop run with no person present, and an agent may have written `checks.md`, so a check shaped this way would run its hidden command unattended. 560's spec found it, and refuses a word starting with `#` in its own slot rule, but leaves the acceptance list as it is.

## Outcome

- `read_only_command()` refuses the text above, naming `rm` as a program the list doesn't name, and refuses any other command hidden behind a comment's quote, in any of the shapes the tests hold.
- A check with an ordinary trailing comment (`grep -q keep README.md # the keep line`) still passes, and a `#` inside a word (`echo a#b`) or inside quotes is still read as text.
- **Moves O6:** an unattended run never starts a command the read-only list was never shown.

## Adds or removes

It patches `_simple_commands()` so it reads a comment as the shell does: an unquoted `#` at the start of a word begins a comment that runs to the end of its line, so a quote inside it opens nothing and the next line is judged as a command of its own. Refusing every comment instead would also close it, but checks with a note at the end of a line are ordinary and would then never run unattended; reading comments as the shell does fixes the cause rather than the symptom.

## Affected

- **Area:** the factory's read-only list for acceptance checks.
- **Files & components:** `plugins/factory/scripts/landing.py` (`_simple_commands()`), `tests/test_train.py` (`test_read_only_command`, `test_read_only_command_passes`).
- **Downstream:** `precheck`, the landing loop's run of changed acceptance checks, and 560's slot rule, which calls `_simple_commands()`.
- **Contracts:** the read-only list's rules in `read_only_command()`'s docstring (it never runs anything and never judges intent); `landing.py` is on `[review] sensitive`, so the run is at full depth.

## Constraints

- Nothing the list refuses today may pass after.
- The comment text itself is never judged as a command, and never runs differently: the command that runs is always the check as written.
- 560's own refusal of `#` words stays as its spec says; this change doesn't rely on it or remove it.

## Open questions

- Should a comment's line end at `\n` alone, or also at `\r\n` (a `checks.md` written on Windows)?

## Approach

In `_simple_commands()`, outside any quote, a `#` that starts a word (at the text's start, or after whitespace or one of the separators `|`, `;`, `&&`, `||`, newline) skips to the next newline, which still splits; the comment's characters are left out of the part. A `#` inside a word or a quote is a character as today. Add the repro and its variants (a `"` in the comment, a comment after `&&`, a comment on the last line with no newline) to `test_read_only_command`'s refusals, and `grep -q keep README.md # the keep line` and `echo a#b` to its passes. Update `_simple_commands()`'s docstring to say it reads comments as the shell does.
