VERDICT: PASS

## Notes

No doc is made false by this diff, and nothing it adds needs a doc line:
- `as_the_person` is explained in its own docstring in `tests/conftest.py`, including that it is deliberately not autouse.
- `tell`'s refusal inside an agent session is unchanged, so AGENTS.md:390, `docs/REFERENCE.md:2127` and `plugins/factory/README.md:731` still hold.
- The new real-reply rule is stated in the two agent briefs that apply it. The `reviewer-code` and `reviewer-test` summaries at `plugins/factory/README.md:776` and `:778` are still accurate.

Done well: the fixture's docstring gives the variable, the reason for it, and why a test of the refusal is unaffected.

I read `intent.md`, `plan.md` and `decisions.md` (Tier 1, no spec), plus `git status` and `git diff`. I grepped AGENTS.md, README.md, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` for `tell`, `AGENT_SESSION`, `conftest`, the two reviewer names and the agent-text wording. No stale lines were given.
