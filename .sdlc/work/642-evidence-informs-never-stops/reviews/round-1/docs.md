VERDICT: PASS

I found no CHANGE lines. The docs match the diff, and the stale-lines list was empty.

- **`docs/REFERENCE.md`:** `by_cause` no longer lists the citation causes as current. It now says they come only from changes built before 642. It also documents the new `record_findings` figure. The `[evidence] redact` paragraph no longer claims citations are matched.
- **`docs/CONTRIBUTING.md`:** the `evidence.py` row now describes a record plus one judgement, not a citation check.
- **`plugins/factory/README.md`:** "Shown, not said" now says proof is welcome and never required, and that `## Evidence` is prose the script never parses. It also says the record stops a report only when it is missing or untrusted, or shows a session that ran nothing. `runs/never-ran.jsonl` is marked as no longer written. The `patch-mend` row, the `evidence.py` pointer and the cross-module rules paragraph are updated to match.
- **`docs/RETRO-SCORECARD.md`, `docs/FEATURES.md` and `.sdlc/REVIEW.md`:** updated to match.
- **`AGENTS.md` and `README.md`:** neither makes an evidence-citation claim, and a grep of every other `.md` found no remaining stale reference. The retros and `DIRECTION.md` are history or direction, so I left them out of scope.

## Notes
- NIT: `plugins/factory/README.md`:~1422: the `runs/never-ran.jsonl` entry names "642" bare. That fits how the README refers to other changes, so I'm only flagging it. {docs S low}
- Done well: the old reading is kept for changes built before 642, and the retro docs say so explicitly, so history still reads true. The docstring stays the single home for the evidence rules, as before.
- Read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, the diffs of the other changed docs, `intent.md`, and a repo-wide grep for stale citation wording. I ran no commands beyond that grep.
