# Notes

## The captured prefix scripts (R6)

Captured by the builder, 2026-12-14, under `claude` 2.1.346 (Claude Code), with one small paid
nested session, as the spec's Design §2 defaults:

- A capture prefix, `prefix.sh`, in a scratch folder outside the repo: a `sh` script that copied
  its one argument (`"$1"`) to a numbered file, then ran it with `exec bash -c "$1"`.
- `CLAUDE_CODE_SHELL_PREFIX=<scratch>/prefix.sh claude -p --model haiku --allowedTools Bash
  --max-turns 6 "<run three Bash calls verbatim: echo captured; cat <<'EOF' … EOF; cat <
  input.txt>"`, from the scratch folder, which held an `input.txt`.
- It handed the prefix eight scripts: the person's own hooks (no Bash call, so unheld, as
  `_run_unheld()` expects) and the three Bash calls. The three were kept as `plain.txt`,
  `heredoc.txt` and `redirect.txt`, with the shell snapshot's path swapped for `@SNAPSHOT@` and
  the cwd file's for `@CWD_FILE@`, nothing else changed.
- What they show: a plain call carries ` < /dev/null`; the heredoc and the `< input.txt` calls
  don't, as 2026-12-14-10 said, and the old `BASH_TOOL_RE` matched only the plain one.

The same capture also showed the harness runs a user's own `PreToolUse`/`SessionStart` hooks
through the prefix, unheld, so a host's hooks run as they did.
