# AGENTS.md

A small drafts library: `drafts.py` saves a draft by title and lists the titles.

## Commands

```bash
python3 -c 'import drafts'   # the whole gate
```

## Changes go through sdlc

A change to this repo's code, config or tooling starts with `/sdlc:intent`, which sizes it and
opens it as a change. Only a Tier 0 change (a typo, a comment, formatting) goes without, and
`.sdlc/SDLC.md` has the tiers. Asked for work with no word about the process, offer `/sdlc:intent`
first, and go without it only when told to.

## Invariants

- `save()` and `titles()` keep their signatures: other code calls them.
