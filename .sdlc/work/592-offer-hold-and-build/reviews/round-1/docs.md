VERDICT: PASS

I found nothing false or missing in the docs after this diff.

- **Stale lines:** none were named, and none turned up. I grepped the docs for the old "hold is typed only" wording. The factory README's overlap paragraph, `build/SKILL.md` and `build/hold.md` were all rewritten in this diff and agree with the new `held_question()` behaviour. That behaviour is both answers offered, `hold.recommended` naming which comes first, and the overlap's answers `typed` now holding only `plain`.
- **Left as is:** the README line that says `hold until <numbers> land, then ask me`, typed, "holds without approving" still holds. `hold.plain` stays typed, as the intent says.
- **Root docs:** `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` don't describe this question's answers, so none of them goes stale.

## Notes
- NIT: plugins/factory/skills/build/SKILL.md:~262: the edited sentence "`hold.answer` is a yes option and carries the same preview as `yes`." runs long on its line, and the line wrap is uneven. Reflow it. {docs S low}
- NIT: plugins/factory/README.md:~71-78: the README's wrap is uneven after the edit. The `land`. line is short, and the `The hold's answer approves…` line is long. {docs S low}

Done well:
- The factory docs cover every place that described the old behaviour: the README, `SKILL.md`, `hold.md` and the docstrings.
- The `hold.recommended` field is documented where `hold.first` is.
- The `(Recommended)` label is described as no part of the answer, which keeps the typed-answer matching unambiguous.

Read: `AGENTS.md` (as loaded in the session), `intent.md`, and the diffs of `plugins/factory/README.md`, `holding.py`, `build/SKILL.md` and `build/hold.md`. I also grepped the docs for hold and `typed` mentions. I didn't open `README.md`, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md` in full, and `plan.md` only appeared in grep output. The grep found no hold or overlap wording in them.
