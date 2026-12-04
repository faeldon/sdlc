VERDICT: PASS

The rewording does what the intent asks. The old "ready to ship" hand-off wording is gone from every place the intent names, and each now points at `/sdlc-factory:land`. `/sdlc:ship` stays only for a change land refuses.

- **Build description:** it says "ready for the person to land with /sdlc-factory:land". Its "Not for" clause names land first and ship by hand only for a change land refuses. It is still well over 80 characters and still says when not to use it.
- **Factory README:** the approvals paragraph names land first. The flow diagram ends at `/sdlc-factory:land`. The `ready` listing now reads "ready to land".
- **Decide skill:** two places changed. Its not-at-test line now says "ready to land". Its `ship` next step names land first and ship only for a change land refuses.
- **Root README:** the factory bullet says "ready to land", then land, then ship only for a change it refuses.
- **`factory.py`:** the `ready` help text and docstring changed to "ready to land". The command name and output are unchanged, as the intent's constraint requires.
- **Status skill and land description:** each had one more "ready to ship" and is reworded.
- **Leftover wording:** the repo-wide grep for the two old phrases in README.md, plugins, skills and docs returns nothing.
- **New test:** `test_no_factory_hand_off_says_ready_to_ship` scans those files for the old wording. It also checks that build's description and the README's factory bullet name land before ship. The `tests/test_skills.py` run passes, 508 tests. The full gate record is green.

## Notes

`checks.md` does not exist in this change folder (Tier 1), so there are no acceptance checks to read.

The spec names no end-to-end command. The closest path is the skills test above, which I ran.

## Evidence

$ cat .sdlc/work/281-land-first-wording/build/round-1.gate.md
$ git diff $(git merge-base HEAD main) -- . ':!tests'
$ git diff $(git merge-base HEAD main) -- tests
$ uv run --group dev pytest tests/test_skills.py -q
$ grep -rn "ready to ship\|ready for the person to ship" README.md plugins skills docs
$ cat .sdlc/work/281-land-first-wording/intent.md
