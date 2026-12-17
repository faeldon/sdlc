
Resolved:
- *Wait inside the round, or stop for the person?* Both, in order. The reviewer's one automatic mend is the wait: it runs under the whole-session hold, so it starts only once there's room and its commands can't be refused. Only after that is it a `reask`, behind the person's yes, then `hand`. No paid run is added beyond the mend that already runs without asking.
- *What exact signal?* The session's own stream (`evidence.session_calls()`, which `_claude()` already returns for every role). The reply is unrun if every command that started exited `COMMAND_BUSY_EXIT` with `cmd_command_run()`'s own "stayed short … didn't run" line, or if at least one did and the reply opens with `UNRUN:`. The reply's own words never decide it alone.
- *Does it apply to landing reviewers?* Yes. `land_reviews()` accepts a bare CHANGES today, which then dead-ends at `arbitrate` ("asks for no change"), and landing reviewers hit the same 75s. Both rules apply there (R4, R12).
- *Nits:* the prompt offered none and the intent names none, so none are taken in and the Requirements have no `Nits taken in:` line.

Left for the person:
- **Adding `runs/unrun` to the files `verdicts` reads** (`AGENTS.md`'s factory paragraph). No invariant changes, but the list the map keeps short gets one more entry. The alternative, a full evidence record for every reviewer, adds seven committed files a round.
- **The board and `status` still count an unrun PASS** in their round counts until it is mended (out of scope here). Fixing that means changing `factory_records.py`'s copied readers in a follow-up.
- **Rule (b) (`UNRUN:` plus one refusal) can stop a run that rule (a) alone wouldn't.** That happens when a reviewer ran some commands but says it can't vouch. Dropping rule (b) means trusting such a reviewer's guessed verdict instead.
