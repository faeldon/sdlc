VERDICT: PASS

## Notes

The change widens the landing gate's private-term scan from the change folders to the code and docs a landing pushes. I found no Critical or High issue. The fix closes the gap in the bug: a gate that runs on GitHub's runner has no `.sdlc/terms.local`, so it couldn't catch a term outside a change folder. A hit now makes the gate red before anything runs, the record gives only `<path>:<line>` and never the matched text, and the terms never leave the machine. The scan runs on every kind of landing gate: remote, reused, `land_rest` or local.

**Trust boundaries checked.** Three things feed the new scan:
- **The terms file.** It is the person's own. `run_records._terms()` drops any line that isn't a valid regex, so a bad line can't crash the gate.
- **The change's files.** These come from a builder (model output), so I treated them as untrusted. The scan only reads them and never runs them.
- **git's file listing.** It uses `-z` and no shell.

**What can reach the scan.** Nothing new reaches a shell, an `eval` or the network. The gate record names only paths and line numbers, so it can't carry a term to the remote.

**Medium findings** (none blocks the change; fixes suggested):
- **The scan passes when git fails** (`plugins/factory/scripts/train.py`, `pushed_leaks()`). If `merge-base` or the `diff` call fails, the function returns `[]`, which reads as "no hits", and the gate goes on to green. That's unlikely right after a successful rebase, but a security scan should fail closed. Fix: return a hit such as `<pushed files>: git couldn't list them`, so the gate goes red with `Exit: leak`.
- **It scans the working tree, not the commit** (`pushed_leaks()`). It reads files from disk, but what gets pushed is the committed content. Two gaps follow:
  - A tracked symlink pushes its target path as text. `read_text` follows the link instead, so a term inside the target path (say, a link into a private project folder) is never checked.
  - If a dirty working tree differs from `HEAD`, the scan reads the wrong content.
  
  Fix: read each file from the commit with `git cat-file blob HEAD:<path>` (or `git show`), which also handles symlinks the right way. `forbidden_lines()` has the same symlink behaviour already, so that half isn't new.

**Low findings:**
- **File names aren't checked.** A term in a pushed file's path is never matched, only its content. `tests/test_nothing_local.py` doesn't check paths either, so this is consistent with the existing scan, but a file named after a private project would still be pushed. Fix: match `pattern` against `rel` too.
- **Only the train's final state is scanned.** In a train, if change A adds a term and change B above it removes the same line, the tip is clean but A's commit, which still holds the term, is pushed. This is contrived. Within a single change there's no such gap, because patch rounds amend into the one landing commit (`_amend_patch()`).
- **The folder skip is wider than the folder scan.** The pushed-file scan skips any path under `.sdlc/work/<x>/`, but only this change's folder and its train's live folders are scanned. A diff that wrote into some other change's folder would go unchecked. That's unlikely, since open changes' folders aren't on the base branch.
- **Non-UTF-8 files are skipped.** A term in a Latin-1 doc or a binary file isn't scanned. The spec allows this skip.

- NIT: plugins/factory/scripts/train.py:1419: `pushed_leaks()` returns [] when `merge-base` or `diff` fails, so the scan fails open; return a sentinel hit so the gate goes red {robustness S med}
- NIT: plugins/factory/scripts/train.py:1430: read each pushed file's committed content (`git cat-file blob HEAD:<path>`) rather than the working tree, so symlinks are checked by their target text and a dirty tree can't hide a hit {robustness M med}
- NIT: plugins/factory/scripts/train.py:1430: also match the terms against each pushed path, not only its lines {robustness S low}
- NIT: docs/REFERENCE.md:815: the rewrapped `commands.bisect_check` line now runs well past the doc's wrap width {style S low}

**On D1 (terms only outside the folders):** I agree with the builder's default, from the security side. The general shapes (home paths, change numbers) already run on the remote runner, in the repo's own scan. Applying them to code would block legitimate home-path text in a host's files and add nothing for this bug. I'm leaving D1 as it stands.

**Done well:**
- Change-folder hits and code/doc hits are reported in separate sections, and `defuse` is offered only for folder lines, where it actually works.
- The test checks that the gate record and the readings JSON never contain the term itself, and that the remote stand-in's output never makes it into the record.
- `--no-renames --diff-filter=d` lists a renamed file under its new name and skips deleted ones.
- `-z` listing keeps paths exact.

**What I checked and ran:**
- Read `intent.md`, `decisions.md`, the gate record (`GATE: PASS`, round scope, remote) and the whole diff.
- Read `forbidden_lines()`, `_main_terms()`, `run_records._terms()` (it drops invalid regexes), `_base()`, `_git_z()`, and how patch rounds are amended into the landing commit (`landing.py`, `patch_round.py`).
- Ran `pytest tests/test_train.py -k term_in_a_pushed_file`: 2 passed.
