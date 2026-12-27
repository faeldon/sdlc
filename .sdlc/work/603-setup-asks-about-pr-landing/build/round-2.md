# Build report: 603, round 2 (rework)

I fixed the one kept review change: REFERENCE.md said a release that changed nothing never nudges, which stopped being true with this change. The full gate (`factory.py check 603`) passed after the edit, and nothing was edited after it.

## Kept changes
- **docs C1, `docs/REFERENCE.md`:1049–1054:** I made the edit the reviewer asked for, word for word.
  - The sentence about when `status` names `.sdlc/setup.json` now has a second case. On a repo tracked on GitHub with `[git] land` unset, the landing question is still unasked; it points to *Landing through a pull request*, To switch. This is the same rule as `complete: false`.
  - The next sentence now reads "So after a release that changed nothing under your setup, and with the landing question answered or the repo tracked locally, there is no nudge".

## Other places checked
I searched the docs for any other "no nudge" or "changed nothing" claim. The other two places already match the new rule:
- AGENTS.md:257 gives the GitHub exception.
- REFERENCE.md:965 says the nudge shows even when the release changed nothing.

## Checks
- This round added no tests and changed no code, so there is no broken run to prove.
- The acceptance checks still pass with no warnings, including *The docs name the landing question*.
- plan.md is unchanged, and notes.md still has its one line from round 1.

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script scripts/sdlc.py accept 603
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 603
```

I searched the docs with `git grep -n -i "no nudge\|changed nothing" -- README.md docs/ skills/ guide/ AGENTS.md scripts/*.py`.
