VERDICT: PASS

The round-1 change was made in full. `ugrep --from` is now refused, so a changed acceptance check can no longer get a list of file names past the path rule.

- `plugins/factory/scripts/landing.py:1135`: `"--from"` is now in `GREP_REFUSED_LONG`. The check uses `program in GREPS`, so it covers both `ugrep` and a `grep` that is really ugrep. The comment above the set now says `--from` reads "the names of the files to search from a file or stdin". The refusal message now ends "read options or file names from one".
- `tests/test_train.py`: `READ_ONLY_REFUSALS` has the two cases asked for, `ugrep --from=names.txt keep` and `cat names.txt | ugrep --from=- keep`. It also has one for the spaced form, `ugrep --from names.txt keep`. The test that pins the exact refusal wording was updated to the new message.

## Notes

**Trust boundaries.** The untrusted input is a changed acceptance check's shell text, which the train may run unattended. What it can reach is the files outside the checkout and any program it can start. I went through the ugrep options this change opens up, now that `ugrep` itself is on the list:
- **Options that read a file (`-f`, `--include-from`, `--exclude-from`, `--ignore-files`):** they read patterns or globs, not names of files to search. The path rule checks their values (after `=` or glued to a short flag), so a file outside the checkout is still refused.
- **Options that run a program or read a config (`--filter`, `--pager`, `--view`, `--save-config`, `--config`, `---FILE`):** all still refused for `ugrep`, as the tests show.
- **Symlink-following (`-R`, `-S`, `--dereference*`, `dereference-recurse`):** still refused for `ugrep`. Only `-O` is let through, and only when the command word is literally `ugrep`.
- **`ug`:** stays off the list, since it loads a `.ugrep` config.
- **A full path such as `/usr/local/bin/ugrep`:** refused.
- **`-Q` (query mode):** it is interactive and gets no input when nothing is attached, so it has no path to running an editor in an unattended run. Not exploitable.

**What I checked and ran:**
- Read the diff of both reworked files.
- Read the round-2 gate record: `GATE: PASS`, `./check.sh` exited 0.
- Ran `pytest tests/test_train.py -k read_only` in the foreground: 94 passed.
- ugrep isn't installed on this machine, so I couldn't run it. I relied on the round-1 finding's own run against ugrep 7.8.4 and on the tests.

**Done well:** the `--from` refusal sits in the shared `GREPS` path, so a `grep` that resolves to ugrep is covered without an extra branch. The new refusal cases cover the `=` form, the spaced form and stdin.
