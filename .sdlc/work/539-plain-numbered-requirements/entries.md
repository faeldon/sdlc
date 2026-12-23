# 539-plain-numbered-requirements — entries

Retire 2026-12-22-28: taken in by 539-plain-numbered-requirements

## [2026-12-23-18] [nit] metrics.requirements() counts an indented wrapped id line as a requirement

Left undone by 539-plain-numbered-requirements, filed as a nit when it landed: `metrics.requirements()` (`scripts/metrics.py`) counts an indented wrapped line opening `R1.`, `R1)` or `R1:` as an `R<n>` item, so close's `requirements=` for a plain-numbered spec holding one is wrong (1 instead of 3). The factory's reader no longer does; the two agree on every other plain spec tried.
See .sdlc/work/539-plain-numbered-requirements/notes.md in its commit.

Theme: correctness
Paths: scripts/metrics.py
Cost: S
Value: low
Raised by: 539-plain-numbered-requirements

## [2026-12-23-19] [idea] A numbered item with open bold past its R<n> id is read as a plain list

Left undone by 539-plain-numbered-requirements, carried forward when it landed: code: [correctness] plugins/factory/scripts/factory.py:496: the rework narrowed `REQ_SHAPE_RE` on a `<n>.` line to `REQ_LABEL`, which needs either no bold or closed bold around just the id. So `1. **R1. Saving.** Keeps a draft.` no longer counts as an `R<n>` item, although `REQ_ITEM_RE` reads it.
See .sdlc/work/539-plain-numbered-requirements/notes.md in its commit.
Raised 2026-12-23.
