I've fixed the one kept change: the `Sdlc-Rework` paragraph in `docs/REFERENCE.md` reads correctly again. Nothing else changed this round.

- KEPT docs C1: I put the `Sdlc-Rework` list back as it was, so it runs from "the spec or plan edited after their stage" straight to `revise` answers, failed gate runs and the rest. Right after the list's closing parenthesis, a separate sentence now says: "The spec edits are read from the session transcripts, so a spec that a factory agent or a landing fixed counts none there; `Sdlc-Spec` measures that from git."

The two test files that cover the docs passed: the feature map and the nothing-local check (18 passed).

No change to `plan.md` or `notes.md`, and no new decisions.

- UNTESTABLE: none

## Evidence

$ grep -n "^- KEPT" .sdlc/work/240-spec-failure-metrics/reviews/round-1/verified.md
1:- KEPT: docs: C1: docs/REFERENCE.md:1755-1757: the `Sdlc-Spec` clause sits inside the `Sdlc-Rework` list. The colon cuts the list off, and `revise` answers reads as part of the `Sdlc-Spec` clause.
exit: 0

$ sed -n 1755,1766p docs/REFERENCE.md
edited after their stage, `revise` answers, failed gate runs, ship reruns, lines written against
file and read as unknown). The spec edits are read from the session transcripts, so a spec that a
factory agent or a landing fixed counts none there; `Sdlc-Spec` measures that from git. Exploration you
exit: 0

$ uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py
18 passed in 10.32s
exit: 0
