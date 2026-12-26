VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:3192 (`panel_reading()` / `_apply_panel()`): the builder can now leave a light build round with no reviewer at all. The floor and the skippable set come from the base branch's config, but `before` and `run["reviewers"]` come from `cfg`, which `verdicts` and `run_state.loop_state()` load from the change's own checkout (`load_config(root)`). A builder, or a prompt injection that steers it, needs to do two things. First, edit `.sdlc/factory.toml` in the change to set `[light] reviewers = ["behaviour"]`. Before this change that already dropped `code`, but it could never empty the panel, because `_depth_keys()` refuses an empty list. Second, write `- SKIP REVIEW: behaviour: prose only` in the first report. The base branch's config counts `behaviour` as skippable, so the skip stands and the run's reviewers become `[]`. With `docs`, `ui` and `ux` not joining, `_judge_rounds()` then marks the round complete, since `set([]) <= …` is always true. The build rounds pass to the approver with no reviewer, and only the landing's behaviour round ever reads the code. That breaks the spec's constraint that no reviewer a rule requires is ever left out on the builder's word. I confirmed it in-process: a stubbed base config at the defaults, the change's config set as above, and a vouched `SKIP: behaviour: prose only` record give `skipped=[behaviour]`, `refused=[]` and `run["reviewers"] == []`. Fix: let a skip stand only while the run's reviewers still hold every reviewer of the base branch's floor, `base_config(root)["light"]["reviewers"]`. Otherwise refuse every skip with a fixed why, for example `the run's light panel lacks the base branch's floor`. Or take `before` and the reviewers the skips come off from `light_reviewers(base_config(root), tier)` rather than from `cfg`. Add a test in `tests/test_factory_depth.py` with this case (the change's own `[light] reviewers = ["behaviour"]` plus a `behaviour` skip) that expects the reviewers not to be empty.

- PREEXISTING: plugins/factory/scripts/factory.py:1066: `[light]` and the top-level `reviewers` are read from the change's own `.sdlc/factory.toml`. `[models]`, `[mode]`, `[ui]` and others are read from the base branch, with a warning when the checkout differs. So a change can already narrow its own review panel at either depth (for example `reviewers = ["code"]`), against the rule that a change can't lighten its own review. It belongs in its own change: read `reviewers` and `[light]` from the base branch the way the other tables are.

## Notes

**Trust boundaries looked at.** The skip lines are model output (the builder's report). From there they reach the panel record, `runs/step.md`'s `SKIPPED:` lines, the board's label and title, the landing question's `Review:` line, and the retrospective's `by_panel`.

- **Spoofing and tampering.** The panel record is written by the script alone, from `agent --task build`, and vouched before it is written. A later round's builder that edits it makes it unvouched, and an unvouched record reads as none, so the run gets the whole panel; that fails safe. A builder that writes the record ahead of time is overwritten by `record_panel()`. Restarts and upgrades read their own first round's record. The floor and skippable set are read from the base branch, apart from the gap above.
- **Injection into the step record.** The reason has its whitespace collapsed (`' '.join(why.split())`) in both `panel_text()` and `step_text()`. `str.split()` and `splitlines()` split on the same characters, so a reason can't plant a `STEP:` or `REVIEWERS:` line in `runs/step.md`. Reviewer names are held to `[a-z]+` and `REVIEWERS`.
- **Leaking secrets.** The reason comes from the reply after `_host_redacted()` and `_placeholders()`, so it carries no more than the committed report already does.
- **Elevation.** Skipping is subtract-only. `docs`, `ui` and `ux` can never be skipped, and a sensitive path still forces full depth. `beyond` is still judged against the panel before skips, and a landing after a resolved conflict puts the skipped reviewers back (`unskipped()`).
- **Board.** The label and title are set with `textContent` and `setAttribute` through `h()`; no HTML is built from a string.
- **Landing.** A skip is not a risk signal (by the spec's design), so `Sdlc-Landed: by=auto` is decided as before. The landing still runs `behaviour` on every change.

Low:
- The ledger vouches every text it ever recorded for a path. If `agent --task build` ever ran twice for one first round, a later builder could put back the older vouched panel. Nothing in the normal flow does this, and it's the same for every vouched record, so it's not a new class of problem.
- NIT: plugins/factory/scripts/factory.py:5518: `RECORD_GLOBS` doesn't list `build/round-*.panel.md`, so `forged_records()` won't flag a tampered panel record at land. A tampered one already reads as none, so the run is never lightened by it {robustness S low}
- NIT: plugins/factory/scripts/landing.py:503: a skip reason goes onto the landing question's `Review:` line with no length limit, so a very long reason could push the rest of the block down {robustness S low}

**Done well.**
- Naming the skips rather than the reviewers means a missing or garbled line can only over-review.
- One bad line voids the whole list.
- The panel is fixed once per run, and its record is vouched.
- The floor comes from the base branch.
- The digest now includes `skippable`, so a yes given before this change is asked again.

**What I checked.**
- Read the intent, spec, `decisions.md` (D1–D6, none conflicts with the finding), the gate record (PASS, `./check.sh` and the round scope), and the diffs of `factory.py`, `landing.py`, `run_state.py`, `run_records.py`, `board.py` and `board.html`.
- Read `load_config()` and `_depth_keys()` to see where the config comes from, `_judge_rounds()` for how a round counts as complete, and `_vouch()` and `RECORD_GLOBS` for the ledger.
- Ran one in-process check of `panel_reading()` and `_apply_panel()` with stubbed `base_config` and `vouched`. It showed the empty panel described above.
- I didn't run the gate.
