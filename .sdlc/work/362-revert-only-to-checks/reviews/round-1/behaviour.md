VERDICT: PASS

## Notes

**End-to-end path.** The intent is Tier 1 and names no command to run. The closest path is scaffolding a spec, since the change is otherwise prompt and template prose.

- In a scratch repo, `new --tier 2` from this checkout produced a `spec.md` whose Requirements prompt has the new clause: a revert-only requirement "names a `checks.md` section, never a suite test: the process doc's *Acceptance*".
- `drift` lists nothing under `breaking`, `refresh` or `report`.
- In the diff I read, the spec-writer, reviewer-test, builder and `/sdlc:spec` texts each say what the intent's Outcome and Approach ask.
- The section they cite, *Acceptance*, is in `guide/process.md`.
- I didn't run a real spec-writer, reviewer or builder session, which would be a paid model call. So how an agent acts on the new sentences is unverified.

**Suite.** The result is in `build/round-1.gate.md`: PASS, `Scope: round`. I ran no tests of my own.

**`checks.md`.** I read these and ran none of them. Each one joins its file's lines with `tr`, greps a fixed phrase that I found in the diff, and writes nothing. The phrases are all added lines, so each check should fail without the change.

| Check | Expected | Why |
|---|---|---|
| The spec-writer sends a revert-only requirement to checks.md | exit 0 | The phrase wraps after "new test in the", and `tr` joins it. |
| The spec template asks the same | exit 0 | The phrase wraps after "names", and `tr` joins it. |
| The spec skill asks the same | exit 0 | The phrase is in the Requirements bullet. |
| reviewer-test asks for checks.md even when the spec names the test | exit 0 | The phrase wraps before "that test", and `tr` joins it. |
| The builder writes checks.md over a spec's suite test, and says so | exit 0 | The phrase wraps before "section instead", and `tr` joins it. |

**Not a failure.** `spec-writer.md` still opens the same bullet with "each naming the test that would fail without it". The new sentence a few lines down states the exception explicitly, which is what the Approach asked for.

**Open question.** The open question in `intent.md` is still unstruck, although the build answered it by editing `skills/spec/SKILL.md`.

## Evidence

$ uv run --quiet --script scripts/sdlc.py drift
$ S=$(mktemp -d) && W="$PWD" && cd "$S" && git init -q -b main && git commit -q --allow-empty -m init && uv run --quiet --script "$W"/scripts/sdlc.py new --tier 2 reopen-drafts && grep -A9 '^## Requirements' .sdlc/work/*-reopen-drafts/spec.md
$ git diff HEAD --stat
