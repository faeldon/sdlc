
**My answers to the intent's open questions**

1. *Does a shown note need its own ledger line?* No. It is a `- SHOWN:` line in `decision.md`. `land-check` shows it, and the landing's commit records it as seen in a `Shown at landing:` paragraph beside `Sdlc-Landed: by=`. Reasons are under Alternatives rejected.
2. *Do findings and departures get the same options?* Yes. Every actionable look gets the same three: accept as built, file it (as a seed or a bug), or fix it. Only the reconsider section differs: restart, or keep as built.
3. *Does "file it" file at once?* No. The person's answer is recorded in the ledger. The landing's yes holds the entry in the change's `entries.md`, and close files it in its `Close` commit, as it does the landing's other dispositions.
4. *Is "send it back for a fix" a restart?* No. It is an answer the build doesn't follow yet, built by a patch round (456), with the decision left standing. `ask` says `rebuild`.

I also changed what `status` and the board show for an open look, from `acknowledge D<n>` to `decide D<n>` (R11). An ESCALATE now always asks for a choice, and the board already handles `decide`.

**Questions for you**

- **Autopilot and shown notes.** In this spec autopilot lands a change with SHOWN notes as its own call (`by=autopilot`, counted in change risk). The stricter option is to hold any change that has one, but that holds every change whose approver wanted something seen.
- **A look with no risk line.** In this spec that's a mend stop, costing the run's one mend at worst. The alternative is to read it as "risk not given" and never stop, but then a look could reach you without its risk.
- **Shipping a factory change by hand.** In this spec `/sdlc:ship` doesn't file a look you answered `file as …`; only the factory's landing does. Making it file them would mean changing core's ship.
- **A change dropped after you answer "file it".** The filing is lost with the change; history keeps the answer in the `Drop` commit. Filing from decide at once would prevent that, at the cost described in question 3 above.
- **`[autopilot.debt_weights] look`.** It is still read but nothing uses it now. It could be retired with a warning, as `RETIRED_RISK` does.
- **Severity words for RISK.** I fixed them at critical, high, medium and low; you might prefer another set.
- **Size.** This could be split into two changes: SHOWN notes with look choices, then reconsider, `- PERSON:` and autopilot.

**Nits:** the prompt offered none, so none are taken in and there is no `Nits taken in:` line.
