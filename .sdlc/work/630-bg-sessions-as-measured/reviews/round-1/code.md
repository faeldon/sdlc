VERDICT: PASS

## Notes
- The diff changes one README paragraph, as the intent asks (`plugins/factory/README.md`, *Why each agent is a `claude -p` of the factory's own*).
- It states the measured facts:
  - `--bg` refuses `--print`.
  - Without `--print` it prints no stream.
  - It ignores `--session-id`.
  - Its cost is written only after `claude stop`, and the session stays alive until then.
  - On one one-word prompt it read 26% more input tokens and cost 7.6% more, named as a single sample.
  - The spike's session ran in the directory it was started in.
  - `claude rm` deletes a session's worktree when it has one.
- The claim of a worktree of its own is gone, and the version (claude 2.1.352) and date (2026-12-27) are named.
- The inferences (the larger system prompt, a wrap reading the transcript) are left out, as the constraints require. The `keep` verdict and the guards sentence are untouched, and `docs/FEATURES.md` still marks `flag:--bg` as `keep`.
- No code, test or setting changed. The diff names no host, session or home path, so `tests/test_nothing_local.py` has nothing to flag.
- I couldn't check the figures against the spike's notes, because `.sdlc/reports/notes/2026-12-27-11.md` isn't in this worktree. They match the intent's wording.
- I ran no tests. The gate record (`build/round-1.gate.md`) is `GATE: PASS` for `./check.sh --round --remote`.
- NIT: plugins/factory/README.md:1267: the new sentence is long (about seven lines) and carries three separate findings. Splitting it after "its own" would read more easily. {style S low}
