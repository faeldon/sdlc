VERDICT: PASS

## Notes

- NIT: README.md:42: the paragraph says twice that Git for Windows' `sh` runs the commands you configure. Drop the first clause, "whose `sh` runs the commands you configure", and keep the sentence that follows {docs S low}

**The fix you asked for is in both places:**
- `README.md` (Install) and `docs/REFERENCE.md` (the paragraph on commands `sdlc.py` runs) now say Claude Code may run its own commands in PowerShell or Git Bash on Windows.
- Both also say the commands a host configures still run through Git for Windows' `sh`.
- The old claim that Claude Code needs Git Bash on Windows is gone. A grep of the scripts, both READMEs and `docs/` finds no other mention of Git Bash.

**The rest of the diff:** I found no Critical or Required findings. After the rebase, the shell readers in `evidence.py`, `metrics.py` and `retro.py` still accept both `Bash` and `PowerShell`. I haven't repeated the nits already in `findings.md`.

**Done well:** the wording keeps the two shells apart, Claude Code's own and the one that runs a host's configured commands, so a Windows host won't think its config has to be PowerShell.

**What I ran:** `git status`, `git log`, `git diff ff6a2f40…HEAD` and greps. I ran no tests, since the landing fix changed only docs. I didn't run the gate; `build/land-1.gate.md` records PASS for `./check.sh` with exit 0.
