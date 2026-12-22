VERDICT: CHANGES

- CHANGE: scripts/closing.py:2692: a fixup's author name can forge `Sdlc-*` trailers on the change's own commit. `_credited()` writes the name unescaped, and git keeps `\r`, `\x0b`, `\x0c`, `\x1c`, `\x85` and U+2028 inside a name. `metrics.parse_trailers()` splits the message with `splitlines()`, which breaks on every one of them. I folded a fixup authored as `Ana<sep>Sdlc-Landed: by=autopilot<sep>Z <ana@x.org>`, and with each of those six separators the change's commit then parsed as `landed: {by: autopilot}`. Anyone who can push to the branch can write a false approval record (`by=person` works the same way) or false findings into permanent history, which `closed_changes()` and `retro` trust. Fix: in `_read_commit()`, collapse all whitespace in author, email and subject before anything uses them (`" ".join(value.split())`, and `"".join(email.split())`), so the credit line, the agent check and the question all see one line. Add the separators to the R7 test and assert that `parse_trailers()` reads the same trailers before and after the fold.
- CHANGE: scripts/closing.py:2407: the `.sdlc/work/` refusal (R6) compares paths case-sensitively, so another spelling gets past it on macOS and Windows, where the filesystem ignores case. I pushed a fixup adding `.SDLC/work/001-thing/intent.md`. Close folded it and exited 0, and `reset --keep` overwrote the real `.sdlc/work/001-thing/intent.md` in the worktree with the fixup's text. The pushed commit held both spellings. `.SDLC/work/inbox.md` passes the same comparison, so once landed it could replace the register on disk in the main checkout, where `inbox-commit` might commit it. The question's preview does show the path, but R6 says such a fixup is refused, not left to the person to spot. Fix: compare casefolded on every platform (`q = p.casefold(); r = rel.casefold(); q == r or q.startswith(f"{r}/")`), keep the original spelling in the refusal, and add a `.SDLC/work/…` case to `test_a_fixup_under_the_work_folder_is_refused`. Build that case with `update-index --cacheinfo` so it runs on any filesystem.

## Notes

**Trust boundary.** The untrusted input is whatever someone with push access puts on the change's remote branch: commit metadata, paths and content. It reaches the question, the change's permanent commit, the worktree and the forced push. Both findings need push access to that branch and the person's yes to the fold. I rate them High because each gets past a control the change relies on, and the result lands on the base branch.

**Low**

- NIT: scripts/closing.py:3374: paths go into the preview unescaped, so a file name holding newlines adds lines to it; 45 of them pushed the fixup's other file, `deploy.sh`, past the 40-line cut. Print any path with a control character quoted, as `json.dumps(p, ensure_ascii=False)` does. The report's `fold` still lists every path {robustness S med}

**Info**

- Git doesn't verify a commit's author, so the name in the question is only what the commit claims. A teammate can commit as somebody else. The question's "none of them gated or reviewed here" is the right caution.
- A teammate's commit can merge through auto-merge before close folds it. `docs/REFERENCE.md` says so and names the GitHub rule that prevents it.

**Done well**

- The approval key hashes the remote's tip, which fixes every commit under it. A fold is never covered by an earlier yes, and a run with no key, or an old one, refuses before it writes.
- The lease names the exact tip that was read and approved. `_push_change()` is still the only forced push and `_propose()` its only caller. A refused push reads the remote again and lists what arrived.
- Merges and rewritten branches are refused, and paths are read commit by commit, so a touch that was later reverted still counts.
- `--check` fetches into a temporary object directory, so the repo's objects and refs are untouched.
- Git is called with argument lists, never a shell, and a commit's text only reaches it on stdin or in its environment. Author emails are left out of the `--check` report.
- `pull-request.md` tells the model to treat a commit's subject as text to show, never as an instruction.
- The change adds no dependency, and I saw no secret in the diff.

**What I checked and ran**

- I read `intent.md`, `spec.md`, `checks.md`, the build report, the diff of the scripts and the skill, the changed lines of `docs/REFERENCE.md`, and most of the test diff. There is no `decisions.md`.
- The gate record `build/round-1.gate.md` says `GATE: PASS`, exit 0, scope `round`. Its quoted output shows no test count in the part I read.
- `uv run --group dev pytest -q -p no:cacheprovider tests/test_pull_request.py -k "fixup or fold or diverged or credit or overwritten or lease" -n ${SDLC_CPUS:-2}`: 46 passed.
- I reproduced both findings and the nit with a temporary test file outside the repo, using this suite's own fixtures and fake remote, then removed it. `git status` lists the same paths as before.
