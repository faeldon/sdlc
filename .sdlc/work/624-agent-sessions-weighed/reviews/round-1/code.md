VERDICT: PASS

I checked the change against the requirements in `intent.md`. There is no `spec.md`; the change is Tier 1. The diff touches only `docs/FEATURES.md` and `plugins/factory/README.md`, plus the change folder. No code changed.

- **Evaluation:** `evaluation.md` has one table row per part of `factory.py agent` and per guard around it. Each row names the factory function that does it and says whether a built-in covers it, partly covers it, or doesn't.
- **Cost, behaviour, availability:** each has its own section. The cost section uses the recorded run figures and leaves the paid comparison to the person, with the command written out.
- **Verdict:** it is `Keep`, as the intent requires; it never says adopt.
- **Markers:** `docs/FEATURES.md` marks seven built-ins `keep` on the `factory` entry: `cli:agents`, `cli:stop`, `flag:--bg`, `tool:SendMessage`, `tool:ListAgents`, `tool:TaskStop` and `tool:Monitor`. The snapshot names `--bg`, `agents`, `stop`, `SendMessage`, `ListAgents`, `TaskStop` and `Monitor`.
- **README:** a short paragraph under the `factory.py agent` text says which built-ins were weighed and why the factory keeps its own call, and points to the change by number (624).
- **Seeds:** `notes.md` holds three unticked seed lines.
- **Gate:** `build/round-1.gate.md` shows PASS for `./check.sh --round --remote`, attempt 1 at exit 0.
- **Checks:** `checks.md` has three checks (markers, README paragraph, verdict). Each covers prose that only an edit undoing it could break, so none needs a suite test. I did not run them.

## Notes
- NIT: `.sdlc/work/624-agent-sessions-weighed/evaluation.md`: The evaluation cites `head_moved` as "in `run_state.py`", and that is correct. It also lists `command_audit()`, `busy_live()` and `session_edits()` as "all in factory.py", and they are. {docs S low}
- Done well: every "unknown" is stated as unknown, for example whether `--bg` takes `-p` with `stream-json`, and the plan and provider availability. The paid probe is named as the person's to run rather than guessed. The evidence is each command's own help text as read on this install.
- I ran no tests or commands that start a session. I only read files and grepped the snapshot. The snapshot is in the main checkout's `.sdlc/reports/`, not in the worktree.
