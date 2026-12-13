VERDICT: PASS

## Notes

No nits.

**Done well**
- Each new sentence points at the process doc's *Acceptance* instead of copying its definition, and the place it points to exists (`guide/process.md:290`).
- The hand route (`skills/spec/SKILL.md`, `templates/spec.md`) and the factory route (spec-writer, builder, reviewer-test) now say the same thing.
- `.sdlc/setup.json` carries a new hash for `templates/spec.md` alone.

**Docs against the diff**
- `docs/REFERENCE.md:1063-1064` says `checks.md` holds proof only a deliberate revert could break, which the suite shouldn't carry. That is still true, and it already tells a reader the rule.
- `plugins/factory/README.md:590` says `reviewer-test` checks that every requirement is proven by a test that can fail, and reads `checks.md`. The diff doesn't make this false.
- I found no line in `AGENTS.md`, `README.md` or `docs/CONTRIBUTING.md` that the diff makes false. None of them needs a new line, since the rule is already in `guide/process.md` and `docs/REFERENCE.md`.

**What I read**
- The change's `intent.md`, `plan.md`, `checks.md`, `build/round-1.md` and `build/round-1.gate.md`. It is Tier 1, so there is no `spec.md`.
- `git status` and `git diff`.
- Targeted greps of the four named docs and `plugins/factory/README.md`, then the matching parts of `docs/REFERENCE.md`, the factory README and `guide/process.md`. I did not read the four docs end to end.

I did not run the gate, the tests or the acceptance checks.
