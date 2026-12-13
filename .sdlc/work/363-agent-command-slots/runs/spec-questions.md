
Resolved from the code:

- **How a command takes its slots** (open question 1): a `PreToolUse` hook passed only on `factory.py agent`'s argv. It rewrites the call to run under `factory.py command-run`, which holds the slots for the command's life. A lock can't outlive the hook, so the hold lives in the wrapper, not the hook. The fallback is the whole-session hold, chosen by Claude Code's version, the platform and an "off" marker the audit writes.
- **What a command weighs** (open question 2): one slot per Bash call, kind `agent`, from the agents' room. That is exactly what a session weighed, so no moment charges more than today. 360's per-kind figures aren't on the base branch: 360 is only an open branch, `360-measure-step-cores`.
- **Does a UI reviewer still hold 2 slots** (open question 3): only around `shots()`, which runs in `cmd_agent()` before the session starts. Its session's commands are then held one at a time. Under the fallback, nothing changes.
- **The board and the gate queue:** they need no change. A command's hold is kind `agent` and step `command`, which `read_hold()` and `read_ticket()` already accept.

Left for you:

1. **360's `agent` use row** (open question 4). 360 isn't on the base branch, so this spec neither reads nor writes its rows.
   - If 360 lands first, it could either keep its `agent` row per session (it would then show time spent thinking, not load) or add rows per command.
   - If this change lands first, 360's row would be the one to adjust.
   - Should this change add `depends_on:` 360?
2. **`COMMAND_SLOTS_FROM`'s value.** It's the first Claude Code release where `updatedInput` applies without a permission decision. The plan takes it from the harness's changelog, and your paid run confirms it.
3. **Permission modes.** If Claude Code checks permission against the rewritten command, a host's prefix rules (`Bash(pytest:*)`) stop matching under `manual`, `acceptEdits` and `dontAsk`, and headless calls would be refused. You can turn per-command holds on in every mode (the default here), or only under `auto` and `bypassPermissions`. Your Verification run under the base branch's `mode` shows which applies.
4. **Shell state.** Under the wrapper, a `cd` in one call doesn't carry to the next, and the shell snapshot's aliases are gone. The choice is to accept that (this spec's default), or to tell agents in their prompts to put a `cd` in the same call as the command that needs it.
5. **The cost per call.** Each Bash call adds two `uv run` starts. Is that worth it for the shorter gate waits? Verification step 4 measures it.
