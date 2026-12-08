Round 2 is built and left uncommitted. D1 is applied in both places: the factory landing's rerun of a change's checks is now qualified to say when it actually happens. All four acceptance checks pass again, after I made three of them stricter to cover the new wording.

There was no `verified.md` this round, so I worked from the three reviews' `- CHANGE:` lines.

**What the code does, which the new wording follows**
- **Before the commit:** `_land_readiness()` asks for `accept` only when the build's `precheck` hasn't already passed the checks on the change as it stands.
- **After stacking:** the train reruns a change's checks only when it has a landing round, which a stack opens when it moves the change (`land_verdict()`'s `accept`). A change the train never moves gets no rerun.

**Each review change**
- **`guide/process.md:292` (code and docs reviews, D1):** the sentence now reads: the landing reruns it through `factory.py accept`, "before its commit unless the build's `precheck` already passed it on the change as it stands, and again once the train moves the change onto those landing ahead of it". I ran `sdlc.py record` again, so `.sdlc/setup.json` matches the edited guide.
- **`docs/FEATURES.md:166` (code and docs reviews, D1):** the same qualification, in the feature map's shorter form.
- **`plugins/factory/skills/land/SKILL.md:146` (behaviour review, plus the code review's nit):** the fullest question now says "its undone notes carried, filed as bugs or dropped", as `land_question()` does when a note is a bug.
- **Nit, `factory.py` docstring:** "Its environment" is now "A check's environment", so it no longer reads as if it meant `shots()`.
- **Pre-existing, `templates/checks.md:4`:** its note has the same unconditional wording. It is outside this change's files and every change's `checks.md` copies it, so I left it as an unticked line in `notes.md`.

I left out the behaviour review's optional extra: the ", not counting an unread scope's unknown cap" variant in the land question. No review asked for it.

**Checks and tests**
- The feature-map and guide checks now also look for the precheck and train-move wording. The land-skill check now also looks for the bugs clause.
- `tests/test_feature_map.py`, `tests/test_defaults.py` and `tests/test_skills.py`: 654 passed.
- ruff check and format check on `factory.py`: clean.

**Plan:** `plan.md` now gives the qualified wording and the code it follows, notes that D1 settled it, and adds the bugs clause to the land-skill item.

- UNTESTABLE: none

No new decisions raised.

## Evidence

$ uv run --quiet --script scripts/sdlc.py record
$ uv run --quiet --script scripts/sdlc.py accept 323
$ uv run --group dev pytest -q -n 4 tests/test_feature_map.py tests/test_defaults.py tests/test_skills.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py && uv run --group dev ruff format --check plugins/factory/scripts/factory.py
