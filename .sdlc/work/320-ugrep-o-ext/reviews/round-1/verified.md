- KEPT: code: C1: plugins/factory/scripts/landing.py:1133: `ugrep --from=FILE` or `--from=-` searches files named in a list, so it reads outside the checkout and the path rule never sees those names. Add `--from` to `GREP_REFUSED_LONG`, make the comment and refusal message say so, and add the two refusal cases in tests/test_train.py

## Notes

- **The check lets it through:** I loaded this worktree's `landing.py` and called `read_only_command()`. It returned None for `ugrep --from=names.txt keep`, `cat names.txt | ugrep --from=- keep` and `grep --from=names.txt keep`.
- **ugrep really reads outside:** there is no `ugrep` binary on PATH, but this session's `grep` shell function is ugrep 7.8.4. `printf '/etc/hosts\n' | grep --from=- localhost` printed lines from `/etc/hosts`. Its `--help` says `--from=FILE` reads pathnames of files to search from FILE, or from stdin when FILE is `-`.
- **Why it counts against this change:** the `grep --from` case predates it, but admitting `ugrep` by name opens a new way in on any host that has ugrep. The intent says the list must never admit a command that reads outside the checkout. Adding `--from` to the shared set covers both names.
- **Gate:** `build/round-1.gate.md` records PASS for `./check.sh`. I did not rerun it, and I saw no test count in the part of the record I read.
- **Not checked:** I did not go through the rest of ugrep's long options for other indirect reads. Reading its full `--help` for options that take file names or follow links would settle that.
