
Resolved:

1. *Can `start` tell, without a paid probe, which shell a headless session will get?* No. `factory.py` passes no shell flag and reads no Claude Code setting that decides it (`_start_out()`, `_claude()`), so the platform is the only free signal. R8 says it can't tell on Windows and stays silent elsewhere.
2. *Which agent and skill lines rely on POSIX syntax?* From the code:
   - `builder.md:72` and `reviewer-behaviour.md:44`: the `$(seq 30)` loop.
   - `builder.md:246` and `resolver.md:61`: "join them with `&&`".
   - `builder.md:66` and `:70`, `resolver.md:46`, `reviewer-behaviour.md:42`: "the Bash tool's …".
   - The `; echo "exit: $?"` habit, which `ECHO_EXIT_RE` reads.

   R9 covers each. The `land/SKILL.md` lines brief the interactive supervisor and stay out of scope.
3. *Is `PowerShell` beside `Bash` enough?* Yes, as the design: the script passes no tool flags, so the frontmatter decides. Under PowerShell 5.1 the one difference that matters is that it has no `&&`, so R9 has the agent run each cited command as its own call. Whether the harness really offers `PowerShell` to an agent that lists it is the person's Windows check in Verification.

Left for the person:

4. **Where R3's fixture comes from.**
   - *Captured from a real Windows session before the build* (for example by issue #329's reporter): the tests then pin the real shape, as `.sdlc/REVIEW.md` asks.
   - *Built from `stream-bash-calls.jsonl`'s shape, with the tool name swapped:* the build can start now, with the risk confined to an exit the check reads as "no exit" (still refused). The Windows check in Verification confirms it afterwards.
5. **Whether `agent` should also read a session's `system/init` `tools` list,** and stop a shell role whose session had neither shell with a reason of its own rather than an evidence stop and a mend.
   - *Yes:* more scope, and a new state that `verdicts` reads, which is an edit to AGENTS.md's list.
   - *No (this spec's choice):* after R1 the case should not arise.
6. **Whether a judge with `PowerShell` stays inside "agents that judge have no Write"** (Contracts touched). The spec reads it as "no shell beyond what `Bash` already gives". If the person reads it more strictly, the policy needs its own decision first.
