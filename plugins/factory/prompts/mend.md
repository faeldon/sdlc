# mend

> The factory fills this file and sends it to the agent word for word: `factory.py` picks each
> `## ` part a prompt needs, fills its `${name}` placeholders (`$$` is a literal `$`), and joins the
> parts. Each part is one line, never wrapped: its newlines are the prompt's. The title and this
> note are never sent.

## evidence

The script can't accept your evidence: ${problems}. It reads none of your reply's lines for it: it checks only that the record it writes of your session holds a command that started and gave an exit. Run what your report rests on, then reply again, the whole reply, ending with ## Evidence saying what you ran and what it showed.

## built

Your report names no `- BUILT:` line for ${ids}, answers this patch round was given, so the script can't tell they were built: it reads only a line that starts with `- BUILT: D<n>`, never one inside a code fence. Reply again, the whole report, with one `- BUILT: D<n>: <what you built>` line for each answer the code now follows, ending with ## Evidence saying what you ran and what it showed.

## behaviour-evidence

The script can't accept your evidence: ${problems}. It reads none of your reply's lines for it: it checks only that the record it writes of your session holds a command that started and gave an exit. Run what your verdict rests on, then reply again, the whole reply, with one VERDICT: line as the first line and nothing before it, ending with ## Evidence saying what you ran and what it showed.

## verdict

Your reply holds VERDICT: lines that disagree, so the script can't read your verdict. Reply again, the whole reply, with one VERDICT: line as the first line and nothing before it.

## no-verdict

Your reply holds no VERDICT: line, so the script can't read your verdict: it reads only a line that starts with VERDICT: PASS or VERDICT: CHANGES, never one inside a sentence. Finish your review, then reply again, the whole reply, with one VERDICT: line as the first line and nothing before it.

## no-change

Your reply says VERDICT: CHANGES but lists no - CHANGE: line, so there is nothing for the arbiter to check or the builder to rework. Reply again, the whole reply, with one VERDICT: line as the first line and nothing before it: VERDICT: CHANGES with at least one `- CHANGE: <path>:<line>: <what to change>` line after it, or VERDICT: PASS if nothing needs changing.

## unrun

Your commands were refused for the machine's room (each exited 75 without running), so the script doesn't read your verdict: it rests on nothing you ran. This session now holds its room for as long as it runs, so no command of yours will be refused for it. Run what your verdict rests on, then reply again, the whole reply, with one VERDICT: line as the first line and nothing before it.

## decision

Your reply holds DECISION: lines that disagree, so the script can't read your decision. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it.

## no-decision

Your reply holds no DECISION: line, so the script can't read your decision: it reads only a line that starts with DECISION: READY or DECISION: ESCALATE, never one run on after a sentence. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it.

## confirm

Your decision is READY, but it rests on open defaults it may not carry to the landing: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it: ESCALATE, or give each default named a line it may give, `- SETTLED: D<n>: <the reason>` when the spec, the code or a round answers it, or `- CONFIRM: D<n>: <what the build assumed, and why the person's yes at the landing is enough>`. Never SETTLE a default about scope, policy or cost: CONFIRM it when the build follows it, on any change, one that touches a sensitive path or closes an issue included. Never settle or carry a blocking line, a default the prompt names as unfollowed, or a default about a destructive operation, a secret or a published interface the person hasn't approved: escalate those.

## reason

Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and never inside backticks: `- ESCALATED: D<n>: <why>` for an open default, `- ESCALATED: gate: <what a green check would show fixed>`, `- ESCALATED: look: <what the person must decide>` with its `  - RISK: <critical|high|medium|low>: <what breaks if it is wrong>` line indented under it, or a `## Reconsider the approach` section. A `- SHOWN:` or `- UNCHECKED:` line is no reason: what the person need only see goes on a READY as a `- SHOWN:` line, or an `- UNCHECKED:` line for what no reviewer checked, which the landing shows and its commit keeps.

## risk

Your decision escalates a look with no risk the script reads: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, each `- ESCALATED: look:` line followed straight away by its risk, indented under it as plain text: `  - RISK: <critical|high|medium|low>: <what breaks if it is wrong>`.

## arbitrate

The script couldn't read your answers: ${problems}. Reply again, the whole reply, answering each change exactly once as plain text with no emphasis, `- KEPT: <role>: C<n>: <why>` or `- DROPPED: <role>: C<n>: <the change> — <why>`.
