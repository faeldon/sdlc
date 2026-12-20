VERDICT: PASS

The docs still tell the truth after this diff, and I raised no CHANGE lines.

- **`plugins/factory/README.md`:** The patch-round paragraph (~line 748) and the records table entry for `build/patch-<k>.amended` (~line 1085) both say what the diff now does. A round done before the first landing goes into that landing's own commit, with its `Patched (patch-<k>): …` paragraph and its `.amended` record.
- **`docs/REFERENCE.md:506`:** "A patch round's paths, amended in" is about reusing the build, and it still holds.

## Notes
- NIT: plugins/factory/README.md:748: "the landing then commits the patch with the rest of the change" and the new sentence after it say much the same thing. {docs S low}
- Done well: the README's two edits sit where a reader looks, and the new code's docstrings carry the detail. I added no pointers to `AGENTS.md`, which fits its map-only role.
- Read: `AGENTS.md`, `docs/REFERENCE.md` (the patch lines), the diff of `landing.py` and the README, and `intent.md`. I skimmed `README.md` and `docs/CONTRIBUTING.md` only by grep for patch, amend and `patch_unamended` terms. I found no hits.
