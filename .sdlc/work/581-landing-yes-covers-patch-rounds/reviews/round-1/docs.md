VERDICT: CHANGES

- CHANGE: [context] AGENTS.md:417-425 (the factory paragraph): the diff drops the hook's description, `The factory's one hook is `SessionStart` on `compact`, which prints the supervisor's `prompts/orienting.md` whole, then the open instruction lines (`instruct --hook`)`, and leaves only `(`instruct --hook`)`. Nothing in 581 touches the hook, and `factory.py` still prints `orienting.md` (around line 8362). So the deletion is a stale revert of text from 81bb84e0. Restore the original sentence and keep the new `Bar autopilot's, a train patches in place, halting on a fourth round, a loop or changed terms (581).` sentence.

- CHANGE: [context] plugins/factory/README.md, the *Mechanism* train bullet (the `step … ejects a change the gate found at fault as your yes approved` paragraph, around line 237): the edit left a very long line, `patches in place a change the gate found at fault or whose landing review kept changes, as your yes approved, runs each change's acceptance checks again…`, with a hard line break lost. The same happened in the put-back sentence (`…of each round the train patched carried onto it (where that won't apply, `--eject` refuses…`). The content is true, so this is wrap only. Rewrap both lines at the repo's usual width (about 100 columns) when you make the other edit.

Notes
- NIT: docs/REFERENCE.md:~2805: the `ejections` and `bisections` rewrap leaves a one-word `bisections,` line {docs S low}.
- Well done: the new `patch` ejection cause, the `check` and `arbitrate` steps, `land --patched` and `train --patch` appear consistently across README, REFERENCE and PROCESS. The autopilot exception ("never patches") agrees with AGENTS.md.
- Read: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md and docs/PROCESS.md (all diffs), `plugins/factory/README.md`, and the intent. README.md and CONTRIBUTING.md need no change; their only matches were unrelated mentions of "patch".
