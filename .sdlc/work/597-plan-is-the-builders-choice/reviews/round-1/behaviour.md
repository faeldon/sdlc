VERDICT: PASS

## Notes

I read each `checks.md` section and did not run any of them. Where a section is a set of greps over files, I checked its phrases by hand.

- **The plan's build-time exceptions are gone (R7).** I expect it to pass. `grep -rn 'first_build\|upgraded_build' scripts plugins` returns nothing.
- **The builder's plan is its choice (R10).** I expect it to pass. Every required phrase is in `builder.md`, and none of the three banned ones is. The `## First:` section is 169 words, against 216 at `main`.
- **Agents read plan.md as optional (R11).** I expect it to pass.
  - The five agent files each carry the "when there is one" wording.
  - The approver has the new ESCALATE phrase and the Rollback fallback.
  - `reviewer-test.md` has "its Verification included".
  - `prompts/build.md` has no `plan.md` at all, and `factory.py` has neither "plan.md against it" nor "rewrites plan.md".
- **The docs say the plan is the factory builder's choice (R12).** I expect it to pass. All 15 positive phrases are present across `AGENTS.md`, `REFERENCE.md`, `guide/process.md`, the factory README, the build skill, the status skill and `FEATURES.md`. The negated phrase "but while the factory is still writing it" is absent from `REFERENCE.md`, as the check wants. `sdlc.py drift` reports `breaking` and `refresh` both empty.

I did not run the full suite. The gate record `build/round-1.gate.md` shows PASS for this round (`Scope: round`, exit 0).

The change is still uncommitted in the worktree, so I read the working tree rather than a commit.

## Evidence

The spec describes no single end-to-end command, so I ran the named tests that exercise its paths. I used `SDLC_CPUS=2 uv run --group dev pytest -n 2` over `test_output_checks`, `test_run_records`, `test_land`, `test_metrics`, `test_board` and `test_stage_lifecycle`, with `-k "plan or built_by or factory or trailer or upgrade or hides"`.

- **Result:** 150 passed, 22 skipped, 0 failed.
- **What they cover:** the factory Tier 2 with no plan passing `vet`, `ship` and the landing. They also cover a hand-built Tier 2 still being refused, `built_by`, `plan_owed` following the table, the status and board hiding of an unwritten plan, and the `plan=` trailer.
- **Absent exceptions:** the grep confirms `first_build` and `upgraded_build` are gone from `scripts/` and `plugins/`.
