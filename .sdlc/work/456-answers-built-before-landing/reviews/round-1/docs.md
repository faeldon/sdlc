VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1128-1130: the new "The landing never edits code…" sentence runs past the surrounding wrap width. Rewrap it. {docs S low}
- NIT: docs/REFERENCE.md:2465-2467: "a factory agent or a landing from before the patch round fixed" is now a long line, and the mid-paragraph rewrap is ragged. {docs S low}

Done well:
- The diff is mostly in `plugins/factory/`, and the core docs follow it. The build-reuse rule at REFERENCE.md:491 now says "a patch round's paths, amended in" in place of "a landing fix". The `fixes` metric and the spec-edit counting each say the old landing-fix behaviour is from before the change. The step list no longer names "a fix". AGENTS.md lists the patch round among the things autopilot never does.
- The landing sentence at REFERENCE.md:1128 names the card's `unbuilt` row, the `unbuilt` signal and `/sdlc-factory:build NNN`.
- The `yes, with a change` text at REFERENCE.md:2335 still holds, because that answer now sets only the impact.

What I read:
- Docs: AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/REFERENCE.md.
- Diff: `git status`, `git diff --stat`, and the AGENTS.md and REFERENCE.md diffs.
- Change folder: `intent.md`.
- Also grepped `land-fix`, `unbuilt`, `patch round` and `kept_at_landing` across the root docs. Only the lines above mention them.

Unsure: I didn't check `plugins/factory/README.md` or the skills, which aren't in my docs list. I also didn't check whether AGENTS.md's "Writes before a WAIT" list should name the patch round's start. I'd need `spec.md` to say whether it writes before the WAIT.
