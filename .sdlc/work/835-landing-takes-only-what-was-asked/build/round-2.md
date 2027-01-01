I made both kept docs changes and the nit. No code changed this round.

- **`docs/REFERENCE.md`:** the paragraph on what `train --begin` refuses now has the new refusal, right after the agent's-session clause (688). It says `--by person` refuses each change the last recorded landing question didn't ask about, or every change when no record reads (835). It moves nothing, and a part of the batch still begins, as `leave one out` leaves.
- **`plugins/factory/README.md`:** "The difference is only a way to read the terms: the yes approves them whole." again follows "never an agent's." as it did before this change. The refusal sentence now comes after "them whole.", and its paragraph is rewrapped. Every line is now within 98 characters; the old one was over the width.
- **The nit:** the same README fix covers it (the reflow and the move).

I didn't run the full gate for this docs-only round; the gate runs on it next.

- UNTESTABLE: none

## Evidence

`uv run --group dev pytest -q -n 4 tests/test_defaults.py tests/test_feature_map.py tests/test_nothing_local.py`: 156 passed. `awk '{print length}'` on README.md lines 46–53 gives 95, 92, 98, 92, 94, 77, 83 and 0.
