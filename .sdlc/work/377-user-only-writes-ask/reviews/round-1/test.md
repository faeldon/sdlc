VERDICT: CHANGES

- CHANGE: tests/test_guard.py: R5 is only tested with `test_metrics.cmd()`, which puts `<command-name>` first, and the guard fails on the shape real sessions write. A typed plugin skill is recorded as `<command-message>sdlc:intent</command-message>\n<command-name>/sdlc:intent</command-name>\n<command-args>…</command-args>`; all 112 typed `sdlc` commands I counted in local session transcripts start with `<command-message>`. `scripts/guard.py` `active_skill()` uses the start-anchored `metrics.COMMAND_RE.match`, so it returns `None` for that entry (I ran it), and every guarded step is denied inside its own skill. Add that shape to the R5 pass cases, and one such `sdlc-factory:land` after `/sdlc:intent` to the R6 deny cases. Then fix `active_skill()` to accept the leading `<command-message>` block while still ignoring a tag quoted inside prose.
- CHANGE: tests/test_guard.py: R6's harness cases can't fail. `task-notification`, `compaction` and `compaction-after-a-skill` put `Task done: ` or `Summary: ` before the quoted tag, so the start-anchored match rejects them with or without `metrics._harness(entry)`, and deleting that check leaves every test green. Make the harness entry's text begin with the command (`user(0, QUOTE, origin={"kind": "task-notification"})`, the same with `isCompactSummary=True`, and one ` /sdlc:intent` text form). Also add a pass case where a harness entry beginning `/other:thing` follows a typed `/sdlc:intent` and does not end its span.

## Notes

- NIT: tests/test_guard.py:1: no test reaches `decide()`'s "the plugin's skills couldn't be read" `ask`; stub `guard.guarded` to raise on a `new` call and assert `ask` {tests S med}
- NIT: tests/test_guard.py:123: `test_no_agent_or_factory_skill_runs_sdlc_by_hand` passes if its three globs match nothing; assert each finds files {tests S med}
- NIT: tests/test_guard.py:380: the end-to-end run uses `sys.executable`, not the hook's `uv run --quiet --script` command that the plan names, so the PEP 723 block is never exercised as the hook runs it {tests S low}

**Well covered:**
- R1: both hooks are pinned exactly.
- R2 and R3: the derived map is compared with `_bash_rules()`, and the `READ_ONLY` copy with `sdlc.py`'s.
- R4 and R7: deny, the reason text and the chains.
- R8: the loader stand-in that raises.
- R9: the unreadable transcript, the broken loader and odd lines.

**`checks.md`, "User-only steps are documented":** I expect it to pass on this build and fail without the change. It joins lines before matching phrases and leaves the tree unchanged. I did not run it.

**The run:** the gate record shows `PASS`, exit 0, `./round-check.sh` with `Scope: round`. Its quoted tail holds only the plugin validation output, so I have no test count. I ran no tests. My one probe called `guard.active_skill()` on the recorded command shape under `uv run --no-project --python 3.12 python -c …`, and it printed `active: None`.
