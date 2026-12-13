- KEPT: code: C1: plugins/factory/scripts/evidence.py:642: a separator on the line that opens a heredoc keeps the whole call, so `python3 x`, `cd wt` and `git status` can't be cited as parts, though the intent's Outcome requires it
- KEPT: code: C2: plugins/factory/scripts/evidence.py:658: `HEREDOC_RE` matches only a prefix of the delimiter (`END+1` read as `END`), so body text becomes a part and can count as run
- KEPT: behaviour: C3: plugins/factory/scripts/evidence.py:535: a delimiter longer than the matched word (`<<EOF+`) closes the heredoc early and makes a body line a part; same defect as C2, one fix covers both
- KEPT: behaviour: C4: plugins/factory/scripts/evidence.py:683: `&&`, `|`, `||` or `;` on the heredoc's opening line keeps the whole call, including commands on other lines; same defect as C1, one fix covers both

## Notes

- **Probe:** I loaded `evidence.py` alone with `python3 -B` and called `command_parts()`.
  - `cat <<END+1`, `<<EOF+` and `<<EOF''` each returned body or later text as separate parts.
  - `cat > x <<'EOF' && python3 x` and `cd wt && python3 - <<'EOF' 2>&1 | tail -5` followed by `git status` each came back as one whole part.
- **Bash check:** `bash -c` on the `END+1` case printed `END` and `echo NOT-RUN` as heredoc text, so neither line runs as a command.
- **C2 and C3:** `<<EOF''` closes on `EOF` in bash, so that split happens to be right. Keeping it whole under the proposed next-character rule is still safe.
- **C1 and C4:** the intent's list of calls that stay whole doesn't include a separator on the opening line. The build chose that on purpose: the docstring says so, and the test expects `cat <<EOF && ls` to stay whole, so both need updating.
- **A caution for the C1 fix:** if the body is moved up to its opener, that part's text is no longer a continuous piece of the command. A citation of the whole call, or of the heredoc as the agent wrote it, should still match, so test both.
- **Gate:** `build/round-1.gate.md` records PASS with `Scope: round`. I didn't run the gate or any tests.
