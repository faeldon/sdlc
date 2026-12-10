VERDICT: PASS

- DECISION: [blocking] The fix you asked for is in both places, but "the commands you configure still run through Git for Windows' `sh`" is only true of the commands the plugin's scripts run (`README.md:43-44`, `docs/REFERENCE.md:125-127`). Skills have the session run some configured commands in its own shell: `commands.check` and `commands.build` (`skills/ship/SKILL.md:132` and `:164`), `commands.worktree_setup` (`skills/intent/SKILL.md:294`), `commands.close_list` (`skills/close/SKILL.md:66`) and `commands.scan` (`skills/health/SKILL.md:41`). In a PowerShell session these would not go through `sh`. Should the two sentences be narrowed? I recommend narrowing them.
  - OPTION: Narrow both to the commands the plugin's scripts run, and say that a command a skill has the session run uses the session's shell — This is true to the code. It is a little longer, and narrower than the wording you gave. In `README.md`: "whose `sh` runs the configured commands the plugin's scripts run. A command a skill has Claude Code run itself, such as your check at ship, uses the session's shell, PowerShell or Git Bash." In `docs/REFERENCE.md`, say "these commands" instead of "the commands a host configures", and add the same second sentence.
  - OPTION: Keep the wording as it is — It matches what you asked for and needs no further round. A Windows user could write a POSIX-only `commands.check` that fails when `/sdlc:ship` runs it in PowerShell.
- WHY: The old text said Claude Code used Git Bash on Windows, so a session-run command also ran in a POSIX shell. Now that the docs say it may use PowerShell, the general claim no longer holds for those commands.

## Notes

- NIT: README.md:42: "whose `sh` runs the commands you configure" and, two lines on, "the commands you configure still run through Git for Windows' `sh` either way" say the same thing twice. Keep one; narrowing the sentences as above would also fix this. {docs S low}
- NIT: docs/REFERENCE.md:127: the rewrap left a short line followed by "as UTF-8, …". Reflow the end of the paragraph. {docs S low}

**Unsure:** I haven't seen a Windows session, so I don't know which shell an interactive session picks for a skill's command when it has both tools. Running `/sdlc:ship` on Windows with PowerShell as the primary shell, and seeing which tool runs `commands.check`, would settle it.

**Done well:**
- Both places now drop the claim that Claude Code always uses Git Bash on Windows, in matching words.
- The `sh` claim holds for the factory's own runs: its check, setup, serve and shoot commands all go through `_sh()` in `factory.py`.

**Read:**
- **Change files:** `build/land-1.ask.md`, `build/land-1.md`, `decisions.md`, `reviews/round-1/docs.md`, `intent.md` and `spec.md`. I did not reread `plan.md` this round.
- **Diff:** the diff from `ff6a2f40` for `README.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, `builder.md` and the scripts.
- **Docs:** `AGENTS.md` from context; `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` by search and the matching passages, not end to end.
- **Checks:** searches for how `sdlc.py` and `factory.py` run configured commands, and for the skill steps that run them.
