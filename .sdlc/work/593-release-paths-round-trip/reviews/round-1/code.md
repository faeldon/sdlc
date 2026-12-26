VERDICT: PASS

I found no Critical or Required findings. Round 1's gate record (`build/round-1.gate.md`) is green. I ran only the six non-UTF-8 name tests in `tests/test_release_pull_request.py`, with `-k utf_8`.

## Notes

- NIT: scripts/closing.py:3989: `_release_unready()` still reads `ls-tree … -z` through the strict `sdlc._git()`, then splits on `\0` by hand. This is the one release-path read that 593 left on the strict decode. It only sees `report["files"]`, which looks empty before a release's commands run, so I couldn't show it raising. Switch it to `sdlc._git_paths()` so no path read in the release code can raise {robustness S med}
- NIT: scripts/sdlc.py:1272: `_git_paths()` and the new `_json_text()` have no unit test of their own. The release tests cover them end to end, and those tests need a filesystem that accepts the name. The `index` variant runs on any disk, but a small direct test of `_json_text` on a surrogate string would run everywhere {tests S low}

- **Open question:** D1 (builder's default, still open) answers the intent's open question. Neither the commit message nor the changelog lists file names, so only the JSON report shows a name, as a `\udcXX` escape. That fits the spec.
- **Correctness:**
  - `_tracked_changes`, `_others`, `_put_back` and `_restore_release` all read names through `_git_paths()` with `surrogateescape`, so the same `str` goes back to git.
  - `_put_back` now uses `_git_err` for the `reset` and `checkout` calls, so git's own words never raise.
  - The release record is written with `json.dumps` (default `ensure_ascii`), so a surrogate is escaped and reads back intact.
  - `closing._emit` and `cmd_release`'s `emit` both print through `_json_text`.
  - The `after_bump` and `prepare` paths are both covered, locally and through a pull request.
- **Test design:** the `index` variants keep the name in git's index alone (`skip-worktree`), so they run on macOS, whose filesystem refuses the name. The `disk` variants skip there. The tests are not marked `portable`, as the constraints require. The stray-file test checks that the names match before and after `git add -A`.
- **Contract:** `closing.py` is a sensitive file, and its only change is `_emit`. The `read-tree` and `add -f` calls already run through `_git_bytes`, and the names now match byte for byte. No literal `main` is used, and the `_git_err` change names `encoding="utf-8"`.
- **Done well:** the change leaves `_git()` alone instead of switching every git call to `surrogateescape`, and it removes the lossy `replace` reading, so one reader serves every release path.
