DECISION: READY

**Why:** Every outcome in `intent.md` has matching prose or code, by all three reviewers' accounts. All three round-1 verdicts are PASS, and the gate (`./check.sh --round`) passed. No script reads the Horizon: `git grep` finds nothing in `scripts` or `plugins/factory/scripts`. `sdlc.py drift` reports nothing, so `.sdlc/setup.json` matches the shipped doc. The intent's open question has its answer in `plan.md`: no new JSON field.

**Open items:** None. The only findings are two nits, listed under SHOWN.

**Decisions to confirm:** None. There is no `decisions.md`, so no blocking decision and no open default.

- SHOWN: Two minor nits are still open, and no `notes.md` carries them. (1) `skills/retro/SKILL.md:477` has a reworded line that runs past the file's wrap width (code reviewer). (2) `docs/REFERENCE.md:1582` lists "its **Horizon**" before "its **outcomes**", but the doc has the outcomes first and the Horizon last (docs reviewer). Neither affects behaviour, and both are cheap to fix at ship or later.
- SHOWN: `defaults/` is `[review] irreversible`. A host whose setup took the new `## Horizon` block keeps it after a revert. That is harmless, since nothing reads it.

**For the person at ship:**
- Look first at `defaults/PRODUCT.md`, where the `## Horizon` prompt sits after `## Bets`.
- Then look at `skills/retro/SKILL.md`: Step 1, the direction pass, and the list of what the skill never edits.
- No published interface is touched beyond the shipped doc shape that the intent's *Contracts* names.

- IMPACT: minor — a host's setup now proposes a new optional `## Horizon` section, and its retrospective can propose a first buildable piece of a long-term idea. Nobody has to do anything, and a product doc without the section stays valid.

**Undone items:** `notes.md` does not exist, so there is no `- [ ]` item to place.

- RECOVER: defaults/PRODUCT.md: fix forward: a revert doesn't reach a host that already took the `## Horizon` block, and the block is inert. A follow-up change would remove the block from `defaults/PRODUCT.md`, run `sdlc.py record`, and tell hosts they may delete the section by hand.
