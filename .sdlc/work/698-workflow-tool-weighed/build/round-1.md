I've written the evaluation, and both halves come out **keep**: the factory's loop stays a script of its own, and the spike stays as it is. No code changed and no workflow was started. All six acceptance checks pass, and so do the 15 feature-map tests. The full check was red on the remote gate: one test failed (`test_a_hand_gate_gives_up_after_its_wait_and_records_nothing`), but it passes here when run by name. The diff is prose only, so I think it's a timing flake on the remote runner, but I haven't shown that.

**Why keep the factory's loop.** The `Workflow` tool could start a review round's agents at once and hold each reply to a fixed shape. That is the one thing it does better. But its script can't read or write files and can't ask you anything. It also resumes only in the session that started it, and it limits only its own agents. The loop depends on all of those:
- each next step is decided from the change's files;
- each reply is filed and vouched for by the script;
- your questions are asked mid-run;
- every agent works in the change's one worktree and within the machine's shared limit.

The reference names no way to put an agent in a worktree that already exists.

**Why keep the spike.** A spike's session can already use workflows if you start it that way. The spike adds what the tool doesn't: the throwaway checkout, the suite run within the machine's limit, the one question before its notes are appended, the recorded cost, and the cleanup. No spike can run in this repo for now, because the register is on GitHub issues.

- FINDING: A spike's recorded cost leaves out every agent a workflow started. The cost reader only looks under a session's `subagents/agent-*.jsonl`, matched by the id of the tool call that started each one. Workflow agents are written under `subagents/workflows/wf_<id>/` and carry no such id. I checked three sessions on this machine: 36 workflow calls and 251 sub-agent records, and none of the records names a workflow call. So a spike run with ultracode under-reports what it spent. It's proposed as a seed in `notes.md`, and the README paragraph mentions it.

**Left unknown:**
- which plans and providers offer the tool, and the first version that has it;
- what a workflow agent costs in dollars;
- whether the factory's own `claude -p` could hold a reply to a shape.

Settling cost takes paid runs on both sides, which is yours to do; `evaluation.md` describes the comparison. As the intent asked, I put no figures from past workflow runs next to factory figures.

### What changed
- **`evaluation.md`** (new): a part-by-part table for the factory, with the review round weighed on its own; a table for the spike; then cost, behaviour, availability and a verdict for each half.
- **`docs/FEATURES.md`**: both `tool:Workflow` markers changed from `unevaluated` to `keep`.
- **`plugins/factory/README.md`**: a new paragraph, "Why the loop is a script of the factory's own (698)", next to 624's.
- **`notes.md`**: three proposed seeds:
  - a bug: make the spike's cost reader count workflow agents;
  - an idea: the paid comparison of a review round run as a workflow;
  - a bug: the flaky hand-gate test.
- **`checks.md`**: six acceptance checks, one each for the two markers, no `unevaluated` Workflow marker left, the README paragraph, and each verdict.

No `plan.md`.

### Proof it can fail
This is a Tier 1 change with no code, so the Approach is proved by acceptance checks rather than tests in the suite.
- I set the spike entry's marker back to `unevaluated`. Two checks went red: "The spike entry marks the Workflow tool keep" and "No Workflow marker is left unevaluated". With the marker put back, all six passed.
- The factory marker, README paragraph and both verdicts each have their own check. Those four doc checks were also red before the edits (the verdict checks were written after the evaluation and only went green).

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff is prose only (the evaluation, notes, checks, one README paragraph) plus two marker states in `docs/FEATURES.md`; no code path changes and there is no end-to-end behaviour to run.

## Evidence

- `uv run --quiet --script scripts/sdlc.py accept 698`, run three times:
  - before the edits: 4 of 6 failed (the two verdict checks passed);
  - with the spike marker broken: 2 failed (the spike marker, none left unevaluated);
  - after restoring it: all 6 passed, with no problems or warnings.
- `uv run --group dev pytest -q tests/test_feature_map.py -n 2`: 15 passed.
- `factory.py check 698`: red on the remote, run 52745261164. One failure: `test_hand_gate.py::test_a_hand_gate_gives_up_after_its_wait_and_records_nothing` (`assert 'up to 0.5 seconds' in ''`).
- That same test run here by name: 1 passed.
- Searching this machine's transcripts: 3 sessions, 36 `Workflow` calls, 251 sub-agent `.meta.json` files. Workflow agents sit under `subagents/workflows/wf_*/`, each meta with `agentType: workflow-subagent` and no `toolUseId`. One run id appears 4 times in its parent transcript.
- `.sdlc/reports/harness-2026-12-27.json`: its session part lists `Workflow`.
- `git grep` for `tool:Workflow` and `unevaluated` across `README.md`, `docs/` and `plugins/factory/README.md`: no other place repeats these two markers.

I rewrote all six checks in `checks.md` without the `<` redirect, so the read-only list should now pass them and the factory can run them before the landing. All six pass, and `accept` reports no problems or warnings.

- **What changed:** each check now gives grep the file directly. I also turned every space in each phrase into `[[:space:]]+` and grep the file whole (`grep -qzE`), so rewrapping a line can't break a check. The first rewrite, which kept literal spaces, drew a rewrap warning on every check from `accept`.
- **The "none left unevaluated" check:** now `grep -czE '<marker>' docs/FEATURES.md | grep -qx 0`, the shape that fails if the file is renamed.
- **Proof the checks can still fail:** I set the spike entry's marker back to `unevaluated` and changed the spike's verdict to `Wrap.`. Three checks went red: the spike marker, none left unevaluated, and the spike's keep verdict. The other three stayed green. With both edits put back, all six pass.

Nothing else changed this round: the evaluation, the two markers, the README paragraph and `notes.md` are as in round 1. I didn't run the full check again.

- UNTESTABLE: none

## Evidence

- `uv run --quiet --script scripts/sdlc.py accept 698`, run four times:
  1. After the first rewrite: all 6 passed, with a rewrap warning on each.
  2. After the second rewrite: all 6 passed, no problems or warnings.
  3. With the spike marker and the spike's verdict broken: three failed (the spike marker, none left unevaluated, the spike's keep verdict); the other three passed.
  4. With both put back: all 6 passed, no problems or warnings.
- Before the first rewrite, `grep -c` found the factory entry's marker phrase and the README paragraph's heading once each.

I rewrote the two refused checks in `checks.md` so they no longer have a `\` outside single quotes. All six checks pass again, with no problems or warnings.

- **What changed:** both checks had used double quotes because their phrase holds an apostrophe (`factory's`), and their `\*` escapes then sat outside single quotes. Each is now one single-quoted `grep -qzE`, with `factory.s` matching the apostrophe. No check in the file uses a double quote now.
- **Proof they can still fail:** I changed the README heading to "of its own" and the factory's verdict to `Wrap.`. Those two checks went red and the other four stayed green. With both put back, all six pass.

Nothing else changed this round: the evaluation's text, the markers, the README paragraph and `notes.md` are as in round 1. I didn't run the full check again.

- UNTESTABLE: none

## Evidence

- `uv run --quiet --script scripts/sdlc.py accept 698`, run three times:
  1. After the rewrite: all 6 passed, no problems or warnings.
  2. With the README heading and the factory's verdict broken: those two checks failed; the other four passed.
  3. With both put back: all 6 passed, no problems or warnings.
- `grep -n '^grep' checks.md | grep -c '"'`: 0, so no check holds a double quote.
- `git diff --stat`: only `docs/FEATURES.md` (the two markers) and `plugins/factory/README.md` (the 13-line paragraph) differ from the base; the change folder's files are new.
