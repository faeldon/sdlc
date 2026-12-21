- DROPPED: test: C1: .sdlc/work/511-checks-know-their-base/checks.md: multi-word greps break if a prose file is rewrapped — the check isn't broken today. I ran the combined block and it exits 0, and the phrases sit on single lines. The fragility is speculative. Acceptance checks run only for this change and are never rerun by a later one. Shorter tokens would be a style preference, not a defect.

## Notes
I ran the checks.md `sh` blocks by concatenating them in the foreground. That was a read-only grep, and I didn't run `accept`. The change's own `checks.md` is a new file, so the `untouched` label doesn't apply, and the drop rests on the reason above.
