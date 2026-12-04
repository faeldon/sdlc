# Decisions

- [x] D1 (builder round 1, default): The refusal lists every uncovered irreversible path, not just the first five. Going ahead with every path unless told otherwise. → settled by the approver: The build lists every uncovered path. Round 1's builder report shows this, and it is the intent's second open question. The Outcome's requirement that a covered change never be mis-refused over how its paths were written settles it, since it only changes refusal wording and publishes no interface.
  - OPTION: every path — the refusal can't read as if the approver skipped files it covered; a long refusal line when many paths are missing
  - OPTION: first five — a short line; hides paths, which is how 2026-11-23-1 misled the person
  - WHY: the intent's second open question, and the misreading 2026-11-23-1 reports
