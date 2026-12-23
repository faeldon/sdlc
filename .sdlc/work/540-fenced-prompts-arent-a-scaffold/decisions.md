# Decisions

- [x] D1 (builder round 1, default): Keep counting fenced prompts in `checks.md` alone? Going ahead with that exception unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: except `checks.md` inside `is_unfilled()` — vet, accept, status and the board all agree and the template is unchanged; one file name is special in the rule
  - OPTION: add a second prompt outside the fence in `templates/checks.md` — no special case; a host's own copy of the old template would read as written
  - WHY: the intent requires every template to still read as unfilled, and in `checks.md` the fence is the check itself, not an example
  - REASON: spec
- [ ] D2 (builder round 1, finding): The Approach as written would have broken the intent's own constraint. `templates/checks.md` has two prompts, one of them inside its `sh` fence, so skipping fences everywhere would make an untouched copy read as written, and its placeholder would be listed as a check to run.
- [ ] D3 (behaviour round 1, finding): `_scaffold_left()` in `scripts/sdlc.py` still reads inside fences. From the code, not from a run: a written spec whose fenced example quotes one of the spec template's own prompt lines word for word would still be refused as `template text left`. The intent's case, placeholder lines of the author's own, is fixed.
