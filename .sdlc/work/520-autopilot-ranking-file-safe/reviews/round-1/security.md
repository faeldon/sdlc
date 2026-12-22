VERDICT: PASS

No Critical or High findings.

## Notes

**Trust boundaries**
- **Writing the folder:** the preview's new write is `factory._reports(main)`. Its path and content (`*\n`) are fixed, and no argument, seed or goal text reaches either. It is the helper every factory step already uses, and it never overwrites an existing `.gitignore`. A refused goal returns before it runs.
- **Consent:** the yes still binds to the whole ranking. `ranking.hash` is the sha256 of the file's full bytes, and `begin_ranking()` rereads the file and refuses if the hash differs. `ranking_block()` only slices for display and changes neither `lines` nor the hash.
- **What the cap can hide:** an unranked seed gets in only when `--seeds` names it. The `- seeds:` line now sits above the ranking and lists every named id in full. No unranked seed can therefore hide in the cut tail, though its priority, source and why can (see the nit).
- **Bounds:** moving the dollar cap, hours, debt and risk limits, guards and `own_line()` above the ranking strengthens the approval. They can no longer be pushed below the dialog's cut.

**Findings**
- NIT: plugins/factory/scripts/autopilot.py:551: the "… more" line gives only a count, so a cut seed the supervisor `judged` in scope, rather than the person `named`, isn't flagged in the dialog; say how many of the cut ones are judged, e.g. `- … 10 more (4 judged in scope by the supervisor) in <path>` {robustness S med}

D1 (a cap of 20) is a sound default from the security side: the whole text fits within 40 lines, and the tail is named with its file.

**What I checked**
- I read the intent, plan, decisions, builder's report and full diff. I also read `_reports()`, `read_ranking()`, `begin_ranking()`, `preview()`, the `--begin` path and the skill's WAIT.
- The gate record for round 1 is PASS, exit 0, scope `round`. Its 80-line tail doesn't include pytest's count; the builder's report says 7745 passed and 108 skipped.
- I ran `uv run --group dev pytest -q tests/test_autopilot.py -k "preview or ranking"`: 41 passed. The tree's status was unchanged afterwards.
- The diff adds no dependencies, secrets, `allowed-tools` rules, subprocess calls or pushes.

**Done well**
- The tests pin the exact tree after a preview, so any further write would fail them.
- They cover the refusal path, and check that `--begin` fixes all 30 seeds when the view shows only 20.
