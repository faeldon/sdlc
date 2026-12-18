
Open questions resolved:

- **Where the reason goes so every current reader still matches.** Inside the reply's brackets, `[blocking: spec]`, which keeps the question text and `(supersedes D<n>)` unchanged. In the ledger it goes on an indented `  - REASON:` line, last under the `D` line, where `LEDGER_RE` (both copies) and `sub_lines()` never read it (`factory.py` `cmd_decisions()`, `sub_lines()`, `fill()`; `factory_records.py` `LEDGER_RE`). This also keeps an older core reading a newer ledger correctly.
- **Do looks get a reason?** No. The approver files looks from `- ESCALATED: look:` lines, which have no reason slot, so they count under reason `look`. Giving them their own reasons would change the approver's contract; that's the person's call and outside this intent.
- **Split by round?** Yes, as `first` (round 1) against `later`, the intent's own suggestion, beside the role split. All `D` line sources are already `<role> round <N>` (`_reply_sources()`, `cmd_decisions()`'s look source).
- **Is a reviewer's disagreement with the builder a reason?** Not on the list: `by_role` already shows which questions reviewers raised. If one is needed later, it is a fifth word.

Left for the person:

- **The reason list.** I proposed `spec` (the spec leaves it open or has it wrong), `policy` (the policy doc or the intent's constraints don't settle it), `scope` (whether something is in this change) and `version` (approving a version of something kept outside the repo). These are the four kinds `builder.md` already names. A longer list splits finer, but the agents pick less consistently. A shorter one, such as dropping `version` into `policy`, loses the outside-approval kind the factory already treats apart (`→ decided: approved @ <version>`).
- **Unknown words file as `other` instead of verbatim.** Verbatim would keep the agent's word for a reader of the ledger. But the counts would then depend on the list at read time, and free text would sit in hosts' committed ledgers.

Nits:

- Took 2026-12-18-8 (cost S, on `scripts/factory_records.py`, which this design edits). It is R13, and it also edits `read_instructions()`'s pinned copy in `factory.py`.
- Left none: no other nit was offered.
