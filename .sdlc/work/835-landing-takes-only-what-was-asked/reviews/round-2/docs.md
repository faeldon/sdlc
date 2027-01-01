VERDICT: PASS

Both changes kept last round were made, and the rework left nothing false.

- `docs/REFERENCE.md` now states the `train --begin --by person` refusal (about line 645). It says it moves nothing and that a part of the batch still begins. The added `signals=` wording (about line 3949) also holds.
- `plugins/factory/README.md` now puts the new sentence after "the yes approves them whole." and wraps it at the file's width.

## Notes
- NIT: plugins/factory/skills/land/SKILL.md:244: docs {cost S, value low}. "ask again from Step 0" points at the wrong step. Step 0 is the mechanical batch, and the recorded question is asked in Step 2 (`land-check --asking`). Suggest "ask again (Step 2)". I checked this round; last round I hadn't.
- NIT: docs/REFERENCE.md:647: docs {cost S, value low}. The line "It never falls back to proposing: an offer gone, another deploy or cleanup, or a fold stops" runs past the paragraph's wrap width. It is the tail of the sentence the new text was inserted before. Rewrap it.
- Done well: both docs now say the same thing in the same terms, and the README points the reader to `/sdlc-factory:land` as the way to ask again.
- Read: the diff for `docs/REFERENCE.md` and `plugins/factory/README.md`, and the land `SKILL.md` Steps 0 to 3. I ran no commands.
