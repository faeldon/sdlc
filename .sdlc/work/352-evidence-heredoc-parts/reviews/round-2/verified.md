- KEPT: behaviour: C1: plugins/factory/scripts/evidence.py:613: in an unquoted heredoc, a body line ending in an odd number of backslashes joins the delimiter line to it, but `_heredoc_end()` still closes there, so body text becomes a part that counts as run. Keep the call whole in that case and add it to the test's stays-whole list.

## Notes

- **Bash:** I ran `cat <<EOF` / `foo \` / `EOF` / `echo BODY-LINE`. It exited 0 and printed `foo EOF` and `echo BODY-LINE`, so the `echo` never ran as a command.
- **The script:** I loaded `evidence.py` alone with `python3 -B`. `command_parts()` returned `echo BODY-LINE` as its own part after a `;`, and `_part_run()` gave it exit 0. The code before this change kept any heredoc call whole, so the change introduced this.
- **With a later `EOF` line:** when a second `EOF` follows the `echo`, the part is still split out, but its exit reads as unknown rather than 0.
- **For the fix:** `pending` doesn't record whether the delimiter was quoted (`m.group(2)`), so the fix needs to carry that. A quoted delimiter joins no lines and should still split.
- **Other reviews:** the code review raised the same defect as a NIT. I kept it because it breaks the intent's constraint, "Never count a citation as run that no call ran", even though the shape is rare.
- **Gate and scratch files:** `build/round-2.gate.md` records PASS with `Scope: round`. I didn't run the gate or any tests. My two probe scripts are `/tmp/arb352.sh` and `/tmp/arb352b.sh`, outside the worktree.
