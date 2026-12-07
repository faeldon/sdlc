# Decisions

- [x] D1 (builder round 1, default): Leave `plugins/factory/scripts/evidence.py` out of `[review] sensitive`? Going ahead without it unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: leave it out — the same review depth the code had inside `factory.py`; the most frequent stop's code gets no deeper review
  - OPTION: add it — every change to the evidence code gets the full review depth; more review rounds and cost for each one
  - WHY: the spec lists it under "Ask first", and the move itself changes no behaviour
- [x] D2 (builder round 1, default): Add no row for `evidence.py` to `docs/CONTRIBUTING.md`'s file table? Going ahead without one unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: no row — the table stays as it is (it lists `landing.py` alone of the factory's modules); the new module is found through the README and AGENTS.md
  - OPTION: add a row — a contributor finds the module from CONTRIBUTING.md too; one more list that has to be kept in step
  - WHY: the spec lists it under "Ask first", and the README and AGENTS.md already point to the module
