VERDICT: PASS

## Notes

**Trust boundaries.** The change touches one boundary: the worktree state that `land-fix --commit` turns into an amended commit. That state is files the builder (a model) wrote, plus files a gate run or anything else left behind. The change makes the control stricter. Before, every untracked path outside the change's folder was amended into the commit (`fixed = dirty`). Now an untracked path is amended only if `--ask` didn't list it, and with no list, nothing untracked is amended. Under STRIDE, the threat that matters is tampering: unrelated content gets into a commit that close then lands on the base branch. This change reduces that threat and adds none. No input reaches a shell, `eval` or a template. The new file's path is fixed (`build/land-<k>.untracked`, where `k` is an int). git is called with `-z` and a list of arguments, never `shell=True`.

**What I checked**
- `_status_entries()` runs with `--untracked-files=all`. Untracked directories are therefore listed file by file and can't hide inside a collapsed `dir/` entry, so the "listed" comparison is exact.
- `_amend_record()` still refuses anything dirty that is outside the folder and not in `also`, so it remains a second guard behind the new check. `git add -- rel *also` keeps the `--` separator, so a path starting with `-` can't be read as an option.
- The list is written only when it is missing, so rerunning `--ask` after the builder has run can't relabel the builder's files as strays.
- On refusal, `HEAD` is left unchanged. The test asserts this both with the list and without it.
- Gate record `build/round-1.gate.md`: PASS, `./check.sh`, exit 0. I didn't run it again.

**Low / Info**
- Low: the builder can write files, and `build/land-<k>.untracked` sits inside the change folder. A builder could therefore empty the list and get a stray amended in. This gives it no new power, because it could just write that content as its own new file. The list guards against accidents, not against an adversarial builder. Nothing to fix. A comment saying so would only make the intent clearer.
- Info: the list is one path per line. A path that contains a newline would be split, would miss the `p in listed` check, and would be amended in as the builder's file. Git allows such names, but a gate leftover would almost never have one. The list could be written NUL-separated if that matters.
- Info: the `.untracked` list is amended into the change's commit along with the rest of the folder. It holds only path names of local untracked files, never their content. Exposure is negligible.
- Correctness, not security, so I'm only noting it: an untracked `.sdlc/last-id` used to be swept into the amend. Now it is left out of `fixed`, which means `_amend_record()` would refuse it as "uncommitted outside the change's folder". That only matters if `last-id` can still be untracked when a fix lands. The correctness reviewer should confirm `_ship_args()` (line ~1532) always tracks it first.

- NIT: plugins/factory/scripts/landing.py:1939: the untracked list is newline-separated, so a path containing a newline escapes the stray check; NUL-separated would be exact {robustness S low}

**Done well:** the refusal uses the same plain-line shape as `UNSNAPPED`. A missing list fails closed, and the test covers all three cases (listed stray, no list, stray removed).
