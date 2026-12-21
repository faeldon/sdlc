
Resolved from the code:

- **Does `drop R<n>` strike the line, or replace its text with the mark alone?** It strikes the text in place and keeps the prefix outside the strikethrough: `R3. ~~…~~ (dropped by D<n>)`. Striking the id too would hide R3 from `REQ_ITEM_RE` and `REQ_ID_RE` (`factory.py`, lines 469–476), and `amend_spec()` could then give the number out again. Replacing the text with the mark alone, as `move` does, would lose the words, which `move` keeps in Verification and a drop can't keep anywhere else.
- **Does the retired skill need a deprecation entry?** No. `.sdlc/deprecations.toml`'s header and `deprecations()` / `shims_due()` (`scripts/sdlc.py`, around line 8630) define an entry as a shim with a `remove_in` that release refuses to carry past, and retiring a skill keeps no code. **This departs from the Outcome's line "with a `.sdlc/deprecations.toml` entry".** Since the intent left this as an open question, I answered it from the code. If you still want an entry, it would have to point at a stub skill (see Alternatives rejected).
- **Where do the board and `metrics.py` still name `sdlc-factory:spec`?** `scripts/board.py` lines 1367–1376 are next-step advice, so they change to `/sdlc-factory:build` (R6). `scripts/metrics.py`'s `BY_HAND_OPENERS`, `SKILL_STAGE`, `GATES` and `SPEC_SKILLS` (lines 324, 335, 359, 1594) read past transcripts, so they stay for good (R5). The retrospective's `surface` is built from the skill folders, so the skill drops out of it with no edit; only `tests/test_surface.py`'s example changes.

Left for you:

- **The step's and command's name, `rewrite`.** I didn't use `revise`, because the spec draft's `revise a requirement` answer and its `(person, revise)` lines already use it. `reword` reads wrongly for a drop. Any other name is a rename across R8–R18.
- **Removing `start --for spec` (R2).** It goes beyond the folder, but only the retired skill called it. Keep it only if you know of a host script that calls it.
- **Ids that share the `R` prefix.** The person's direction lines in `decisions.md` are also numbered `R<n>` (`- [x] R2 (person, direction): …`). In `change R<n> to:` and `drop R<n>`, the id always means the spec's requirement, and the builder offers it that way. A longer form such as `change requirement R<n> to:` would remove the ambiguity, but I kept the intent's shorter wording.
- **`impact: major` at ship**, for the removed skill.
- **Nits:** the prompt offered none and the intent names none, so none were taken in and the Requirements section has no `Nits taken in:` line.
- **Design notes:** the prompt named none, so none were read.
