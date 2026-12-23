# Decisions

- [x] D1 (builder round 2, finding): `metrics.requirements()` counts an indented wrapped line opening `R1.` or `R1)` as an item, so close would record `requirements=1` for a plain-numbered spec that holds one. This was there before this change and affects only the recorded number. → decided: seen
- [x] D2 (approver round 2, look): `plugins/factory/scripts/factory.py: _plain_section() / REQ_SHAPE_RE` — specs written `1. **R1. Title.** text` are now read as plain lists, against the intent's constraint. You choose whether to send it back for a fix (my advice), file it or accept it. → decided: fix: in _plain_section() also rule out the plain reading for any <n>. line that REQ_ITEM_RE matches (only <n>. lines, so an indented wrapped R1. stays plain); have _plain_words() take off an unclosed **R<n>. while keeping the **; exclude a digit after the dot so R2.5 is not read as R2.; add 1. **R1. Saving.** … to the reading test and **R2. The list** reads to the edit-words test
  - RISK: high: a person's `change`, `move` or `drop` answer edits a wrongly read spec. A change can remove the `R<n>.` id and title, and where the list number and the id differ, the wrong requirement is addressed.
- [x] D3 (approver round 2, blocking): reconsider the approach — Don't keep this as built, and don't restart it: specs numbered `1. → decided: keep as built
  - OPTION: restart — the decision kept, the run started again from the spec on another approach; every round is run again
  - OPTION: keep as built — the build stands as it is; the approach is never reconsidered
  - WHY: the approver's `## Reconsider the approach` section in decision.md says why
