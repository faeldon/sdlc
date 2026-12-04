I've read the change's intent, spec, the full diff and the gate record. My review follows.

VERDICT: PASS

## Notes

**Trust boundaries the diff touches.**
- **Worktree filenames.** `git status --porcelain -z` output now decides what ship stages. A tool, the builder or the person can create any of these files.
- **Paths from the person or the landing.** `--add` and `--leave` reach `sdlc.py ship` as arguments.
- **The build snapshot.** `build/round-N.files` sits in the change's folder. The script writes it, but the builder could also edit it. The landing now trusts it to say which untracked files the build wrote.
- **Model output.** The approver's `decision.md` is read through the widened `WRAPPED_RE`, `REASON_RE` and `ESCALATED_RE`, and the new `unreasoned()` backstop.

**STRIDE, briefly.**
- **Tampering and information disclosure.** This is the threat the change exists to cut. Before it, `_stage_change()` staged every untracked file, so any stray reached the commit and, through close's push, the remote. Now ship stages untracked files only when they are the change's own (its folder or `.sdlc/last-id`) or named by `--add`. A ship by hand refuses any other untracked file until it is named. The landing adds only files the snapshot names and leaves the rest, listed in `left`. Every refusal comes before `stamp_shipped`. Staging still names paths after `--` and never passes `-A`, `.` or a directory.
- **Spoofing.** The folder test is `p.startswith("<rel-folder>/")` with a trailing slash, so a sibling like `246-own-files-x/` can't pass as the change's own. git never prints `..` in a status path.
- **Elevation through the snapshot.** A builder that edits the snapshot to name a stray gets nothing it didn't have before: it already writes the tree that is reviewed and gated. The snapshot also feeds `build_hash()`, so editing it after the gate makes a new build, which is gated again.
- **Escalation parsing.** Reading wrapped lines only adds escalations, and an escalation goes to the person. `unreasoned()` turns "ESCALATE with nothing to decide" into a stop that can be mended, never `done`. Both are the safe direction. `WRAPPED_RE` accepts only the two wrapped forms, so a blockquote or a quoted example in prose still isn't read as a reason. The regex doesn't backtrack badly: each line has one anchored pair of backticks.
- **Injection.** All of it goes through list-form subprocess calls (`factory._sdlc`, `_git_err`). No shell, template or eval is involved.
- **Dependencies.** None added.

**Medium, Low and Info:**
- **Low (robustness, not exploitable):** `landing.py`'s `_ship_args()` passes each path as two separate arguments, `--add` and then the path, and `--leave` the same way. argparse won't take a value that starts with `-`. So an untracked file named like `-x.lock` makes `sdlc.py ship` exit 2, and the landing stops with `SHIP_REFUSED` instead of leaving the file out. It fails closed and nothing is committed, but one oddly named stray can block an unattended landing. The fix is to pass `--add=PATH` and `--leave=PATH`.
- **Info:** the landing checks only whether a path is in the snapshot, not that the file's hash still matches it. A file the build wrote and something rewrote after the gate would still be added. Tracked edits aren't re-hashed at landing either, so this risk existed before the change and isn't new. A train's tip gate runs again anyway.
- **Info:** D1, where a rerun after a failed commit passes no `--add` because the file is already staged, is sound. Ship's R3 would refuse the file on `--add` anyway, and as a staged path ship now stages it as a tracked edit.

- NIT: plugins/factory/scripts/landing.py:1547: pass each path joined to its flag (`--add=PATH`, `--leave=PATH`), so an untracked file whose name starts with `-` doesn't make argparse refuse ship and stop the landing {robustness S med}

**Done well:** the change narrows staging without touching close's or resolve's staging. It names the files it leaves out instead of dropping them silently. The ship-by-hand refusals all come before any write. The script copies in `factory_records.py` (`WRAPPED_RE`, `unwrapped`) and `landing.py`'s `STATE_FILES` are each pinned by a test.

**What I checked:** the intent, the spec, `decisions.md`, and the full diff of `scripts/`, `plugins/` and `skills/`. I also read `read_snapshot`, `cmd_snapshot`, `_tree_hashes` and `build_hash` to see how far the snapshot can be trusted. The gate record `build/round-1.gate.md` is green (`./check.sh`, exit 0); I didn't run the gate myself.
