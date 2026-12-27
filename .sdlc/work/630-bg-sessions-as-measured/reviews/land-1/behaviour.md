VERDICT: PASS

## Notes

This change edits one README paragraph and nothing else, so the end-to-end path is reading it against the intent's Outcome. The spec names no runnable command. I did not run the checks in `checks.md`. I read each one against the README as it stands:

- **"The README states what the spike measured, with its version and date"**: I expect it to pass. After whitespace is collapsed, the README holds every string the check greps for:
  - `claude 2.1.352 (2026-12-27)`
  - `` `--bg and --print conflict` ``
  - ``ignores `--session-id` ``
  - ``once `claude stop` runs ``
  - `26% more input tokens`
  - `cost 7.6% more`
  - `a single sample`
- **"The README no longer says a background session runs in a worktree of its own"**: I expect it to pass.
  - The old phrase `runs in a worktree of its own rather than the change` is gone from the diff.
  - The README now has `ran in the directory it was started in` and ``claude rm` deletes a session's worktree``.
- **"The verdict stands and the feature map keeps `--bg` at keep"**: I expect it to pass.
  - The README still says "and the factory keeps its own call", on the unchanged context line.
  - `docs/FEATURES.md:83` still has `` `flag:--bg` (keep) ``.

The paragraph also meets the intent's other points:
- The two unknowns now read as measured. The inferred points, the larger system prompt and a wrap reading the transcript, are left out.
- The 26% and 7.6% figures are one sentence, flagged as a single sample.
- The wording follows the person's patch decision R1: "a short prompt asking for a one-word reply".
- No code, test or setting changed, and the README holds no home path, host or session name.

The gate record `build/round-1.gate.md` says PASS (`./check.sh --round --remote`, exit 0). I did not run the gate again.

## Evidence

I read the whole diff from `bbe95352…` to `HEAD`. Apart from the change's own `.sdlc/work/630-…` records, it touches only `plugins/factory/README.md` (+11/−3). I read the new paragraph, `decisions.md` (R1 answered), the `checks.md` sections and the `FEATURES.md` marker. The `FEATURES.md` marker is unchanged. I ran no code, because the change is prose only.
