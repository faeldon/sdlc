VERDICT: PASS

Both changes kept last round were made, and I found nothing new that the diff makes false.

- `AGENTS.md:237-238`: the *Retrospectives* paragraph now says `cmd_retro_commit` writes the commit "(or proposes, where `land` is `"pr"`: `closing._record_pr()`; its `Sdlc-Counted` commit starts the next window)". It also points to REFERENCE.md, *A retrospective's window*.
- `docs/REFERENCE.md:2193-2194`: "everything since the last `Retrospective` commit" now adds "or since the commit its `Sdlc-Counted` line names", with a pointer to *A retrospective's window*.
- `docs/REFERENCE.md:2690`: "as the next retrospective's boundary" now carries the same pointer.
- The new REFERENCE.md sections (*A retrospective's window* and *A drop makes no commit*) match the code. `refs/sdlc/dropped/`, `sdlc-records.json` and `RECORD_BRANCH_RE` (`sdlc-retro-<date>-<hex>` and `sdlc-setup-<hex>`) all exist in `scripts/sdlc.py`.

## Notes
- NIT: docs/REFERENCE.md:849-852: the item-5 edit still leaves a short, ragged line ("`[git] land`). A refused"). Reflow it. {docs S low}
- NIT: docs/REFERENCE.md:2200-2201: the *Retrospectives* reflow leaves a short ragged line ("`rate.by_version`'s), open changes and"). Reflow the rest of that paragraph. {docs S low}
- NIT: AGENTS.md:65-71, 297-326: the diff re-wraps the Mechanism-vs-policy, Metrics and Setup paragraphs with no change in meaning, so the diff is noisier than the change. Restore the original wrapping where nothing in the text changed. {docs S low}
- My round-1 nit about `docs/CONTRIBUTING.md` no longer applies: it has no `retro-commit`, `setup-commit` or `Drop` references, so nothing in it is false.

Done well: the same `Sdlc-Counted` and `land = "pr"` rule is stated once in REFERENCE.md and pointed to from AGENTS.md and the *Retrospectives* section, not repeated. The README's "never pushes the base branch" and the AGENTS.md push-invariant paragraph (with `_push_record()` and `_drop_record_branch()`) are accurate.

I read AGENTS.md and the diffs of AGENTS.md, README.md and docs/REFERENCE.md. I ran `git status`, `git diff`, `grep` for the key names, and a `sed` of REFERENCE.md lines 846-856. I did not read `docs/CONTRIBUTING.md` this round. I did not verify the code behaviour of `_record_pr()`; I only checked that the names exist.
