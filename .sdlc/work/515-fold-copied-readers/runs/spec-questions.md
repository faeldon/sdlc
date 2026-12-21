
Resolved:
- **Which pairs merge?** Four: `_terms`, `resolved_files`, `shown_items`, `capped_park`. Each pair's two sides do the same thing and differ only in what they are given. Five stay apart, with sharper reasons: `landing`, `_whole`, `gate_kind`, `look_mark`, `REPLY_RE`. I read every definition in `scripts/run_records.py`, `factory.py`, `landing.py`, `autopilot.py`, `evidence.py` and `parking.py`.
- **Is one change enough?** Yes. The four merges are small and three touch `landing.py`, so they share one deep review. Nothing is left over to become seeds.
- **Where does the folded reader live?** In `landing.py`. The code answers this: it decides what the landing stages, so by the rule in `tests/test_modules.py` it is the landing's. That keeps it under `[review] sensitive`, and `landing._unlanded()` is the precedent.
- **The intent's list of differences.** It says `COUNTER` differs from `STATE_FILES`, and that one reader keeps ignored files the other leaves out. Neither is true: both name `.sdlc/last-id`, and both leave out what the checkout ignores. The only real difference is all change folders against the change's own folder. Separately, `_untracked_outside()` has no caller but a test, so the landing has three code callers, not four.
- **Nits.** The prompt offered none, and the intent names none.

Left for you:
- **Change the gate's git command, or not?** I chose to have the gate read `git status`, so both callers share one source. That is the one behaviour change: it costs one `git status` and an optional index lock, and the count stays the same. If you'd rather keep `ls-files`, the reader becomes a pure filter over a list of paths, and two git listings stay.
- **A third copy.** `patch_round.py`'s `UNTRACKED:` lines (`cmd_patch`, line 337) list untracked paths outside every change folder, with `.sdlc/last-id` not exempt. It is a third reader of the same kind, and the intent doesn't name it. It does no harm today, because `_amend_patch()` intersects it with the landing's list. I left it out. Take it into this change, or file it as a seed?
- **A possible gap I didn't check.** The module's `REPLY_RE` matches only `reviews/(round|land)-N/`. If patch-round reviewers write under `reviews/patch-N/`, the board shows no note for their replies. That is outside this change; it may be worth a `[bug]` seed once someone confirms it.
