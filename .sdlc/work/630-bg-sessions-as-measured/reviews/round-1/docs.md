VERDICT: PASS

The diff changes one paragraph of `plugins/factory/README.md`, and that paragraph is now true and consistent with `intent.md`. The false claim, that a background session "runs in a worktree of its own", is gone. The measured findings replace the two unknowns from 624.

No other doc named in the prompt (`AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`) mentions `--bg` or background sessions. `docs/FEATURES.md` keeps `flag:--bg (keep)`, which matches the intent.

## Notes
- NIT: plugins/factory/README.md:1272: the intent says "one small prompt" and the README says "one-word prompt". If the spike's prompt wasn't one word, the README is more specific than the record. {docs S low}
- Done well: the figures (26%, 7.6%) are labelled as a single sample, the version and date are given, and the verdict is unchanged.
- Read: `intent.md`, the diff, `git status`, and a grep of the named docs and `docs/FEATURES.md` for `--bg` and "background session". I couldn't check the spike's figures, since the spike's notes aren't in the diff.
