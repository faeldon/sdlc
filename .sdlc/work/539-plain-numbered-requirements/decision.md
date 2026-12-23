DECISION: ESCALATE

**Why:** The rounds ran out with an important defect still open, which both the code and behaviour reviewers raised in round 2 and the arbiter kept. I confirmed it in the code: `REQ_SHAPE_RE` (`factory.py:495-497`) no longer matches `1. **R1. Saving.** …`, so such a spec reads as plain-numbered. That breaks the intent's "A spec holding any `R<n>` item reads exactly as it does today", and no test covers the shape, so the green gate doesn't show it.

**Open items**
- code: `plugins/factory/scripts/factory.py:496`: a `<n>.` line whose bold stays open past the id is no longer counted as an `R<n>` item, although `REQ_ITEM_RE` reads it.
- behaviour: `plugins/factory/scripts/factory.py:495`: the same defect. `change R<n> to:` can erase the requirement's id and title. The reviewer counted 72 of 299 historical `spec.md` versions that now read differently; the arbiter didn't recheck that count.

**Decisions to confirm**
- None. `D1` is a finding, and there is no open default.

**Reasons to escalate**
- ESCALATED: look: `plugins/factory/scripts/factory.py: _plain_section() / REQ_SHAPE_RE` — specs written `1. **R1. Title.** text` are now read as plain lists, against the intent's constraint. You choose whether to send it back for a fix (my advice), file it or accept it.
  - RISK: high: a person's `change`, `move` or `drop` answer edits a wrongly read spec. A change can remove the `R<n>.` id and title, and where the list number and the id differ, the wrong requirement is addressed.

## Reconsider the approach

Don't keep this as built, and don't restart it: specs numbered `1. **R1. Title.**` are now read as plain lists, so an answer can erase a requirement's id and title, and a small fix to the section detection closes it.

**What kept coming back:** deciding whether a section is plain uses `REQ_SHAPE_RE`, a second pattern kept apart from `REQ_ITEM_RE`, which actually reads the items.
- **Round 1:** the pattern was too broad. An edit's words such as `R2 (list)`, or an indented wrapped line, emptied a plain spec.
- **Round 2:** narrowing it fixed both, but it now misses a line the old reader accepted.

The intent's approach and its two-shape reading are sound, so only the code should change.

**Next step:** one more focused builder round.
- In `_plain_section()`, also rule out the plain reading for any `<n>.` line that `REQ_ITEM_RE` matches. The detection then covers everything the old reader did.
- Apply that only to `<n>.` lines. `REQ_ITEM_RE` also matches an indented wrapped `R1.`, which would bring back the round 1 fault.
- Have `_plain_words()` take off an unclosed `**R<n>.` while keeping the `**`.
- Watch `R2.5 is…`: `REQ_ITEM_RE` matches it as `R2.`, and a current test expects those words to stay on a plain list. Exclude a digit after the dot.
- Add `1. **R1. Saving.** …` to the reading test and `**R2. The list** reads` to the edit-words test.

**What the person should see at the landing**
- SHOWN: an unindented wrapped line opening `R1) …` still makes a plain spec read as empty — the run stops for a hand edit, as it does today, because the line can't be told from a real `R1)` item.

**For the person at ship**
- Look first at `_plain_section()`, `REQ_SHAPE_RE` and `_plain_words()` in `plugins/factory/scripts/factory.py`.
- `factory.py instruct --set --clear check|name` is a new flag. You approved it in `intent.md` (Outcome and Approach).
- The instruct skill now passes `--clear` for a part shown as `none`, and its WAIT is unchanged, as the intent says.

**Release impact**
- IMPACT: minor — `instruct --set --clear` is new, and the factory can now edit plain-numbered specs.

**Undone items**

The second item is proposed as a seed only in case you accept the code as built. If a fix lands first, drop it as done.
- UNDONE: `metrics.requirements()` (`scripts/metrics.py`) counts an indented wrapped line opening `R1.`, `R1)` or `R1:` as an `R<n>` item, so close's `requirements=` for a plain-numbered spec holding one is wrong (1 instead of 3). The factory's reader no longer does; the two agree on every other plain spec tried. → nit: scripts/metrics.py: metrics.requirements() counts an indented wrapped id line as a requirement {correctness S low}
- UNDONE: code: [correctness] plugins/factory/scripts/factory.py:496: the rework narrowed `REQ_SHAPE_RE` on a `<n>.` line to `REQ_LABEL`, which needs either no bold or closed bold around just the id. So `1. **R1. Saving.** Keeps a draft.` no longer counts as an `R<n>` item, although `REQ_ITEM_RE` reads it. → seed: A numbered item with open bold past its R<n> id is read as a plain list
- UNDONE: behaviour: plugins/factory/scripts/factory.py:495: `REQ_SHAPE_RE` no longer counts `1. **R1. Title.** text` as an `R<n>` item, because `REQ_LABEL` needs the bold closed right after the id. `REQ_ITEM_RE` at `HEAD` does count it. The section is therefore read as plain: item text now starts `**R1. Title.**`, and `change R2 to:` writes `2. <words> (changed by D1)`, which removes the `R2.` id and title. 72 of 299 `spec.md` versions in history that have `R<n>` items now read differently, one with 14 items where `HEAD` reads 12. This breaks the intent's "A spec holding any `R<n>` item reads exactly as it does today". Fix: make every `<n>.` line that `REQ_ITEM_RE` matches, including `**R<n>.` with the bold still open, count as an `R<n>` item. Have `_plain_words()` handle that opening without garbling it, for example `**R2. Title.** x` to `**Title.** x`, so an edit's words still can't unread a plain list. Add a test with `1. **R1. Title.** text` items. → dropped: the same defect as the code reviewer's item above, which carries it
