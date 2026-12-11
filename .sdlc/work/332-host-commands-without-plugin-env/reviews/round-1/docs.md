VERDICT: PASS

## Notes

- NIT: docs/REFERENCE.md:989: the hand gate's list of attempt lines (`Verdict:`, `Command:`, `Build:`, `Exit:`, `Seconds:`, `Tree:`) leaves out the new `Python:` line. It already left out `Waited:` before this change. Adding both, in the order written (`Exit:`, `Python:`, `Seconds:`, `Waited:`, `Tree:`), would complete it. {docs S med}
- NIT: docs/REFERENCE.md:283: the bracketed list of host commands reads as complete but leaves out `retro.evidence`, `retro.indicators` and `retro.test_times`, which `_evidence()` now runs with `host_env()` too. "Every host command" is still true, so adding "the retrospective's commands" is enough. {docs S low}

**Done well**
- The new REFERENCE section, *The environment a host's command gets*, matches the code. It says what is stripped and what is kept, and where the `Python:` line sits and what it can read.
- It states plainly the one thing that can't be undone: a `VIRTUAL_ENV` the person had set is overwritten by `uv` before the script starts.
- AGENTS.md and the factory README each got one short sentence about `host_env()` next to the existing `child_env()` text, without repeating the full rule.

**What I read**
- Change files: `intent.md` (the tool output cut off part of it), `spec.md` and `plan.md`. There is no `decisions.md`.
- Diff: `git status`, `git diff --stat`, and `git diff` for the docs, scripts and the start of the command tracker. I didn't review the test diffs.
- Docs: the AGENTS.md text, and targeted searches and sections of `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md`, not each file end to end.
- Code checks: searches for the `subprocess` calls and their `env=` arguments, and for `CLAUDE.md` and `AGENTS.md` files. None sits above a changed path except the root ones.

No stale lines were named, and I found no doc line that this diff makes false.
