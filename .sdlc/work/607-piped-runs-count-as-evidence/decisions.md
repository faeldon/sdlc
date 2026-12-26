# Decisions

- [x] D1 (builder round 1, default): Join the stage capture to the agent's command with `;` on its last line instead of on a new line, so commands ending in a comment, a heredoc's closing line or a backslash get no capture? Going ahead with `;` unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: `;` on the last line — output stays byte-identical in bash and zsh, `set -x` traces included; pipes ending in a heredoc or comment stay refused as today
  - OPTION: a new line, as the spec says — every pipe gets a capture; after the eval, zsh's `set -x` trace shows a line number one higher, and so does a bash `PS4` that reads `$LINENO`, which R2 forbids
  - WHY: R2 requires the same stderr bytes, and the new-line form fails that in zsh, the shell this machine's agents run in
  - REASON: spec
- [x] D2 (builder round 1, default): When a call's first matching stage line disagrees with its exit, leave that line for the next run of the same command rather than using it up? Going ahead with leaving it. → decided: the assumed default, confirmed when landing
  - OPTION: leave it — a run whose capture `set -e` stopped doesn't take the next run's line; a stage line is only ever used by a call it agrees with
  - OPTION: use it up — simpler to state; a run with no line of its own makes the next run lose its line
  - WHY: R5 says a line is attached only when it agrees; using up a line nobody was given loses evidence for nothing
  - REASON: spec
