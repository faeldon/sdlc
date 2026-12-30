# 686-factory-train-lands-directly-under-pr — entries

## [2026-12-30-14] [idea] Refuse `train --begin --by person` inside an agent's session. It cannot be filed as a bug because I haven't confirmed which severity words the process doc offers.

Left undone by 686-factory-train-lands-directly-under-pr, carried forward when it landed: pre-existing: plugins/factory/scripts/train.py:858: `train --begin --by person` (with or without `--way`) isn't refused in an agent's session (`AGENT_SESSION_ENV`), though recording the question it follows is; a guard like `asking_refusal()`'s at begin would close it for every way.
See .sdlc/work/686-factory-train-lands-directly-under-pr/notes.md in its commit.
Raised 2026-12-30.
