
**Resolved**

- **Is the acceptance list right for this?** It is a sound base but too narrow. The spec adds `sed -n` printing by line number and `ls`, for slots alone, and accepts absolute paths inside the working directory. `find` and `rg` keep holding a slot.
- **Should a read check memory pressure?** No. The check would bring back the wait this change removes.
- **How does the audit count an unheld read?** As any other call. `cmd_command_run()` already logs a call before it waits, and the audit only compares counts.

**For you to decide**

1. **Are `sed -n` and `ls` acceptable additions?** Your constraint says only what the list passes runs unheld, and neither is on the list today. I added them because the Problem names `sed -n` and your open question names both. Without them, `sed -n` reads go on queueing.
2. **Should common decorations count too?** A read with `2>/dev/null`, `2>&1`, `echo ---` or a leading `cd <dir> &&` still holds a slot. Agents do write these, but I found no count of how often. Allowing them would free more reads and make the rule longer. I left them out.
3. **Should reads of the plugin's own files, outside the checkout, be slot-free?** I left them holding. Allowing them means naming a second permitted folder.

**A bug found on the way, not fixed here**

- From reading `read_only_command()`, a comment with an apostrophe can hide a command from it. `true # it's`, then `rm -rf x`, then `# '` on separate lines would pass as read-only. I haven't run it. That list decides which acceptance checks run unattended, so I suggest filing it as its own bug. The slot rule here refuses such calls itself (R5).

**Design notes**

- **Two separate changes:** followed. Nothing here depends on 2026-12-24-27.
- **Weigh the trust boundary first:** followed. The acceptance list stays as it is, and the slot rule sits beside it.
- **Disagreements with the intent:** none. The notes name no image or file to read.

**Nits**

- **Taken:** none.
- **Left:** 2026-12-24-26. It is cost S, but its file, `tests/test_pull_request.py`, isn't one this design edits, and its theme is tests.
