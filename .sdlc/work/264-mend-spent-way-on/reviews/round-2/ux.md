VERDICT: PASS

Both kept changes are now in `docs/REFERENCE.md`, so I raise nothing again.

## Notes
- **Read:** `docs/REFERENCE.md` at lines 697–722 and 796–801, plus the two screenshots the prompt named. I could not render the board or `status` myself. Judging only the text, the wording is consistent with the kept changes.
- **Stop wording (kept change 1):** the `status` stop texts now list `stopped: rerun to ask an agent afresh` and `stopped: ship it by hand`. The doc says `again` is a mend whose reply still has to be read. It says `afresh` is the rerun whose yes starts one fresh paid session of the role. It says that once a role's mend and its fresh session are both used, the only step is `/sdlc:ship NNN`.
- **`mending` (kept change 2):** a `mend` or `reask` stop its supervisor is answering now reads `mending`. The doc names `agent --task mend` or `--task reask`, and the `→ the factory is mending the <role>: wait for it` line is said to apply to either.
- **Smaller finding:** at line 722, the timeout stop text and the park-deadline line run together in one long sentence. It is hard to scan, but I would not rework it.
- **Done well:** the doc ends the escalation ladder explicitly with "the only step is `/sdlc:ship NNN`", so a person is never left without a next step.
