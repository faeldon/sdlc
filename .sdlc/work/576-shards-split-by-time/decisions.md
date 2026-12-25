# Decisions

- [x] D1 (builder round 1, default): Read the times from the full log (`gh run view --log`), with each shard printing one tagged line per file? Going ahead with that unless told otherwise. → settled by the approver: The intent's first open question is answered in the code. `log_times()` reads the full log (`gh run view --log`) for tagged `remote-gate-time` lines, and the code and behaviour reviewers both found it fits the Outcome and raised no decision.
  - OPTION: full log plus tagged lines — one extra `gh` call after the verdict, no workflow change; the log is larger than `--log-failed`'s
  - OPTION: one compact line per shard — the same full-log read, since gh can't filter, with one long line that's harder to read
  - WHY: gh offers no narrower read without changing `gate.yml`, and one line per file is the simplest to parse and check
  - REASON: spec
- [x] D2 (builder round 1, default): Keep only each file's newest time, rather than a rolling median? Going ahead with newest unless told otherwise. → settled by the approver: The code keeps each file's newest time through `keep_times()`'s merge, which fits the intent's Outcome ("keeps those times"). The code reviewer raised no decision, and a noisy time only shifts that one file's placement until the next run refreshes it.
  - OPTION: newest per file — the simplest; one noisy run moves a file's weight
  - OPTION: median of the last few runs — steadier; adds history to the state file and code to roll it
  - WHY: noise in one file shifts only its own placement, and every round refreshes the times
  - REASON: spec
- [x] D3 (builder round 1, default): The scratch commit carries the times at `tests/remote_gate_times.json`. Going ahead unless told otherwise. → settled by the approver: The times file is at `tests/remote_gate_times.json`, in the scratch commit's index only. The behaviour reviewer confirmed the diff matches the Approach. The security reviewer confirmed it only feeds `split()`'s weights. `test_the_scratch_commit_carries_the_times` pins it, and the file is never in the working tree.
  - OPTION: `tests/remote_gate_times.json` — beside the helper that reads it; JSON, so neither ruff nor the suite reads it
  - OPTION: a dot file at the root — further from any test's view; a new name at the top of the tree
  - WHY: it keeps the file next to the code that owns it
  - REASON: spec

- [x] R1 (person, patch): test_a_full_run_s_shards_hold_the_whole_suite compares split() with no times against shard_command(), which reads the times the scratch commit carries at TIMES_PATH; on the remote runner that file exists and the test fails. Make the comparison pass the same times shard_command reads (read_times(ROOT / TIMES_PATH)), so it holds with or without the file.
