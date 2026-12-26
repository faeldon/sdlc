VERDICT: PASS

## Notes

I read each `checks.md` section against the files as they stand and ran none of them. I expect all four to exit 0.

- **`## Grilling writes the marked line`**: expected to pass. `skills/idea/SKILL.md` has the bullet `- (needs a spike: <what would settle it>) <decision>? Recommended, not decided: …`. `grill.md` holds the three other phrases the check greps for. Line wraps vanish once whitespace is squeezed.
- **`## The build skill says the offer`**: expected to pass. `seed.md` has all six phrases:
  - the `spike_offer` sentence and "before S2";
  - the `command` run from the main checkout in a session of their own;
  - "after the spike brings in its findings";
  - the `go on` / `--without-spike` wording;
  - "On `go on`, run S1 again with `--without-spike`.";
  - "add it to `seed`'s."
- **`## A feasibility question stops the filing`**: expected to pass. The *When it stops* bullet in `grill.md` matches the greped sentence exactly, once whitespace is squeezed.
- **`## The docs say the offer`**: expected to pass. Each phrase is present:
  - the two phrases in `docs/REFERENCE.md`;
  - the three phrases in `plugins/factory/README.md`;
  - the comment above `run_records.FILED_NOTES` (`scripts/run_records.py:3834`);
  - the comment above `SEED_NOTES` (`plugins/factory/scripts/factory.py:12909`).
- **Decision D1:** it is a default the builder left open, to omit `--without-spike` from the skill's `argument-hint`. I don't see it as blocking, so I raise nothing on it.
- **What I couldn't run:** the whole `./check.sh`, which I left to the gate's own record, and the person's hand steps in the spec's Verification (a live grilling, a live spike session).

## Evidence

The gate record `build/round-1.gate.md` says `GATE: PASS` for `./check.sh --round --remote`, exit 0, with the tree unchanged. I did not rerun it.

The spec names no single command path, since the build's WAIT and the spike need a live session. So I ran the closest path its own tests exercise:

`uv run --group dev pytest -q -n 2 tests/test_factory_seed.py tests/test_factory_spike.py -k "spike or marks"`

All 62 tests passed. They cover the spec's R2–R8 requirements: the reader pinned to the idea skill's template, the shapes a model writes, `seed`'s `spikes`, the offer writing nothing, `--without-spike` and the other ways on, the GitHub-issues warnings, and the question naming findings and unanswered marks.

I also read the diff against the spec's R1, R9, R10 and R11. The prose edits are all in place:

- the template bullet in `skills/idea/SKILL.md`;
- the rule, the feasibility stop and the filing note in `skills/idea/grill.md`;
- the `spike_offer` paragraph in `plugins/factory/skills/build/seed.md`;
- the notes paragraph and build row in `docs/REFERENCE.md`;
- the seed paragraph and spike bullet in `plugins/factory/README.md`;
- the two rewritten comments above `SEED_NOTES` and `FILED_NOTES`.
