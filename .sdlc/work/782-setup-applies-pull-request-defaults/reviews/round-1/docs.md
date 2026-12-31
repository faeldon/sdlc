VERDICT: PASS

The docs match the diff. Nothing in them is now false, and I found nothing missing that a reader would need.

- **`[git] direct`:** The `config.toml` sample comment and the *Landing directly* paragraph say `"none"` means nobody may land directly. Setup writes it for a no, and it isn't offered again. `scripts/sdlc.py` defines it as `DIRECT_NOBODY`.
- **Setup flow:** *Landing through a pull request* now covers `pr_defaults`, the auto-merge clause and `sdlc.py allow-auto-merge`. It also covers the one-time offer on a repo already on `land = "pr"`, and says setup adds no ruleset, required check or branch protection.
- **Update nudge:** The *After an update* and `record` paragraphs now include the `direct` question.
- **Tracker interface:** `docs/CONTRIBUTING.md` replaces `required_checks` with `merge_requirements` and adds `allow_auto_merge`. A grep found no leftover reference to `required_checks` in the docs, scripts or plugins.
- **Feature and process maps:** `FEATURES.md` and `PROCESS.md` list `allow-auto-merge`.
- **Setup skill:** The `allow-auto-merge` rule in `SKILL.md`'s `allowed-tools`, `drafts.md`'s new clause section and `pull-request.md` agree with each other.

## Notes
- NIT: `docs/REFERENCE.md`:~511: the reflowed *Landing directly* paragraph has one short line mid-paragraph. {docs S low}
- Done well: the doc says plainly that the auto-merge setting is the one change made on GitHub, that git can't undo it, and that `direct` waits on the merge while the setting changes at once.
- I read the diff of `docs/`, `skills/setup/` and `scripts/sdlc.py` (greps only), plus `intent.md`. I read `AGENTS.md` and `README.md` for the changed topics. I ran no commands beyond greps. I did not read the whole `spec.md` or `plan.md`, and I did not run the new `pr-check`, so the exact JSON shape of `pr_defaults` rests on the docs and tests, not on a run.
