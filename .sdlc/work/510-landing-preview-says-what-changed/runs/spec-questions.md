
**Resolved from the code or by the design:**
- *What a "same batch" is:* the record is keyed by change, with the last batch kept for `new to the batch` and `left the batch` (R3, R4). Keying by batch would show a put-back change as all new, and putting a change back is the case the intent names.
- *Who writes the record:* `land-check` with `--asking`, run once at the start of Step 2, so the run that records is the run whose output is asked. `train --begin` runs only after a yes, and a separate command would rebuild `shown` a second time.
- *By line or by part:* by item, with its part head (`+ Acceptance checks: …`). Items come from `land_shown()`'s own block shape.
- *Where the full text goes:* the git common dir, beside the record, where the landing's state lives and out of reach of an agent's Write tool (R2, R6).
- *Whether `details` gets the same treatment:* no. Only `shown`, through the new `preview`. `details` and `question` stay exactly as they are (R5).
- *Nits:* the prompt offered none on these paths and the intent names none, so none are taken in and the Requirements section has no `Nits taken in:` line.
- *Design notes:* the prompt named none, so none were read.

**Left for the person:**
- *Listing the write.* `--asking` is a write before the landing's WAIT, of state in the git common dir. I treated it like the train state that `train`'s reading writes in Step 0, so it isn't added to AGENTS.md's list of eight writes before a WAIT. If you want it listed, R10 grows one AGENTS.md sentence. Leaving it out keeps that list to writes into artifacts and branches.
- *The extra run.* Step 2's `--asking` run is one more `land-check` per question, so each change's preflight and `[land] probe` run again. The alternative is to have Step 1's last run carry the flag, which saves that run but makes the rule depend on whether cases ran. I chose the simple rule. Say if the probe's cost on your hosts makes the other one worth it.
- *Step 1.* Step 1 still prints the whole batch above the question. Only the dialog's preview opens with the difference. Shortening Step 1 on a repeat showing is a separate change if you want it.
- *The first showing's cut line.* On a first showing, the preview's last line now names the file instead of "shown above". The question's wording is unchanged and the skill's existing 40-line rule already allows this. If "reads as it does today" was meant to include that line, R6 would name no file on a first showing.
