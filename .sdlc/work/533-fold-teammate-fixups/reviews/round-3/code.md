VERDICT: PASS

## Notes

**The kept change is done.** `_overlaps()` in `scripts/closing.py` now refuses a fixup when its path and the work folder contain each other, ignoring case. That covers a `.SDLC` symlink as well as files under the folder.

- The refusal says the path "is in or replaces `.sdlc/work/`" and shows the teammate's spelling.
- `test_a_fixup_under_the_work_folder_is_refused` has the `.SDLC` symlink case (mode `120000`), alone and reverted. It asserts that the ignored `.sdlc/reports/notes.md` survives a yes.
- Neighbouring names such as `.sdlc/config.toml` and `.sdlc/workshop.md` don't overlap, so they can still be folded.

**The rest of the rework holds up.** The wording in `docs/REFERENCE.md`, `AGENTS.md` and `_sort_fixups()`'s docstring matches the new refusal. The trailer test now covers a line break inside an author's email too. I found nothing the rework broke.

**Done well:** the symlink case builds the hostile commit through the index, so it doesn't depend on the filesystem. It also checks the thing that matters, a file no commit holds, rather than only the refusal text.

**What I ran:** `uv run --group dev pytest tests/test_pull_request.py -q -p no:cacheprovider -n "${SDLC_CPUS:-4}" -k "under_the_work or forges or hide_another or fetched_is_no"` gave 18 passed. `build/round-3.gate.md` says `GATE: PASS`, exit 0, `Scope: round`. I did not run the gate or the `checks.md` section.
