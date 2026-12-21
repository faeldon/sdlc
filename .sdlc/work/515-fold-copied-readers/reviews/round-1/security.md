I've read the full change, and it doesn't introduce a security problem: **PASS**.

VERDICT: PASS

## Notes

**Trust boundaries in this diff.** Three spots take in data a build or a model can shape:
1. **The worktree's untracked files.** The landing's stage-and-refuse decision and the gate's `Untracked:` count both depend on them. The count decides whether the landing may reuse a green build gate (484).
2. **The run's records.** These are `conflicts.md` (it produces the resolution signals that block the landing from approving itself), `decision.md`'s `- SHOWN:` lines, and `runs/parked.md`, whose deadline cap stops a change from granting its own park a longer one.
3. **The terms file.** It drives `_defused()` and `forbidden_lines()`, which keep local names out of committed records.

STRIDE on each: tampering and elevation are the risks that matter. Could a merge loosen the deadline cap, drop a resolution signal, stage a stray, or let a term through? I compared each merged pair line by line, and in each one the old and new versions behave the same:
- **`capped_park`:** `run_records.capped_park(park, cfg["park"]["deadline"])` does the same arithmetic as the deleted `parking.capped_park(park, cfg)`. `factory._stamp_time` and `_stamp_of` are the same strptime/strftime on `run_records.STAMP_FORMAT`, so the cap still holds whatever the file says.
- **`resolved_files` → `conflicts_resolved`:** same strict UTF-8 read, same `- ` rule over `text.splitlines()`, same `[]` when the file is missing. `resolution_signals()` still gets the same list, so the landing's self-approval check is unchanged.
- **`shown_items` → `decision_shown`:** same strict read, and the deleted body matches `run_records.shown_items()` exactly.
- **`_terms` → `_main_terms`:** `run_records._terms()` has the same body, including returning `[]` on `OSError` or `UnicodeDecodeError` and skipping bad regexes. Defusing doesn't weaken.
- **`untracked_outside`:** it is the old `_all_untracked_outside` with the arguments reordered. All three landing callers pass `(entries, root, folder)` correctly, so staging, `--leave` and stray refusal are unchanged. `_untracked_outside` had test callers only. A grep finds no caller left for any deleted name.
- **The gate's listing:** it now uses `git status --porcelain -z --untracked-files=all`, which reads the same ignore rules as `ls-files --others --exclude-standard` and also prints paths unquoted. When git fails, the count is still 0, as before. No new subprocess runs, and nothing untrusted reaches a shell.

`run_records.py` stays pure: only docstrings and a comment changed. No new dependencies, secrets or destructive operations.

**Low findings.**
- **Low:** `plugins/factory/scripts/factory.py:6716` — the gate's exemption now goes through `Path.resolve()`, where it used to be the literal string `work_rel(root) + "/"`. If a build replaced the tracked `.sdlc/work` with a symlink to a code folder, that folder's untracked files would drop out of the count, which could let a landing reuse a gate that couldn't see them. If the symlink pointed outside `root`, `relative_to` would raise inside the gate step. That is a crash, so it fails closed. Replacing `.sdlc/work` would be a huge diff that every reviewer sees, so this isn't realistically exploitable. The landing has always resolved its own folder the same way.
- **Info:** `git status` may refresh the index under an optional lock, where `ls-files` only read. The spec covers this (no other writer of that index during a gate), and the landing already ran the same command.

- NIT: plugins/factory/scripts/landing.py:406: `untracked_outside()` could refuse (or treat as "exempt nothing") an `own` whose resolved path leaves `root` or differs from its unresolved relative path, so a symlinked `.sdlc/work` can't widen what it exempts {robustness S low}

**What's done well:** the merges move parsing into the one pure reader, with no change in behaviour. The two exemptions are named at each call, and the docstring explains why they differ. The new tests cover both exemptions and the symlink case.

**What I checked and ran:** I read `intent.md`, `spec.md`, the full source and test diffs, and the gate record (`GATE: PASS`, `./check.sh --round`, exit 0). I compared `run_records.capped_park`, `resolved_files`, `_terms`, `STAMP_FORMAT`, `factory._stamp_time` and `_stamp_of`, and `landing._status_entries`, and grepped the plugins, scripts, docs and skills for the deleted names. I didn't run any tests.
