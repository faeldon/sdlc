---
id: 238
slug: retire-flag
kind: plan
created: 2026-12-04
updated: 2026-12-04
---

# 238 — A --retire flag on /sdlc:idea and /sdlc:bug · plan

> Written by the builder after reading both skills, their pins in `tests/test_skills.py`, the
> `idea` eval case and the docs that say how an entry is retired. Tier 1: the intent's Approach is
> the spec; this plan exists because the change touches more than a couple of files.

## Files to change

- `skills/idea/SKILL.md`: the description and argument hint name `--retire <id> <reason> [why]`;
  Step 0's "what the argument is" order reads `--retire` first; Step 2 says `--retire` goes
  straight to the retirement, skipping the edit-or-retire question, with the reason checked
  against the entry's kind (idea or nit), a missing reason asked for from that kind's list, and a
  `[bug]` named as `/sdlc:bug --retire`'s. The WAIT and Step 5 are unchanged.
- `skills/bug/SKILL.md`: the same, for a bug's reasons; it gains a "what the argument is" order
  in Step 0 (it had none written down: an id, a report's path, else a new bug), `--retire` read
  first; an `[idea]` or `[nit]` given to `--retire` is named as `/sdlc:idea --retire`'s.
- `tests/test_skills.py`: one new test pinning the flag in both skills (below).
- `README.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`: where they say how an entry is retired,
  name `--retire`.
- No `Bash` rule changes (the retire path still runs `inbox-commit <id> --reason`), no `sdlc.py`
  change, no eval fixture change: the `idea` case files a new idea and says nothing about retiring,
  and a new paid case is out of proportion to a wording change the suite can pin.

## Work order

1. Red: the test, failing on both skills.
2. Green: `skills/idea/SKILL.md`, then `skills/bug/SKILL.md`, running the test by name.
3. Docs: README, REFERENCE, FEATURES; rerun the feature-map and skills tests by name.

## Tests

- `test_retire_is_a_flag_in_both_skills` (`tests/test_skills.py`), for each of `sdlc:idea` and
  `sdlc:bug`: the argument hint and the description name `--retire <id> <reason>` in the same
  words; the argument order reads `--retire` before the bare id (the order sentence names
  `--retire` before "an entry's id alone"); the retire path says it asks no edit-or-retire (or
  retag) question; each lists exactly its own kind's reasons beside `--retire`; and the existing
  retirement question in the WAIT is still there word for word.
- Existing tests that already pin what must not move: one WAIT per skill, every bash command has a
  rule and every rule is used, the preview names (`PREVIEW_NAMES`), the feature map.

## Round 2: `--retag` on `/sdlc:bug` (D2, decided: add it now)

- `skills/bug/SKILL.md`: the hint and description name `--retag <id> <tag>`; the argument order
  reads it beside `--retire`, before the bare id; Step 2 gains a `--retag` bullet that goes
  straight to the retag with no retire-or-retag question. The tag is `idea` or `bug`, the kind
  the entry isn't; a missing or wrong one is asked for. A `[bug]` becoming an `[idea]` loses its
  `Severity:` line; an `[idea]` (or older `[seed]`) becoming a `[bug]` needs a severity, asked
  for from `severities`, never picked. A `[nit]` is not retagged: say so and stop. The WAIT's
  retag question (`Retag <id> as [<tag>] and commit it as "Update <id>"?`) is unchanged.
- `/sdlc:idea` gets no `--retag`: retagging is `/sdlc:bug`'s alone, as it is today.
- `tests/test_skills.py`: `test_retag_is_a_flag_on_bug` (red first): hint and description name
  `--retag <id> <tag>`; the order reads it before the bare id; its Step 2 bullet asks no other
  question, names `idea` and `bug` and the severity; the WAIT's retag question is still there.
  `/sdlc:idea` names no `--retag`. The round-1 nit: the description pin now covers each skill's
  whole sentence, tail included (`, with no <its> question`).
- Docs: README, FEATURES and REFERENCE name `--retag` beside `--retire`; REFERENCE's flag
  sentences become a paragraph of their own (the round-1 docs nit).

## Rollback

`git revert` undoes all of it: the change is text in two skills, three docs and one test. Nothing
is written outside the repo.
