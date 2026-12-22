# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

Skill evals: ran, 1 of 1; run: .sdlc/reports/cases-2026-12-23-2
Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] `_read_fixups()` ignores the result of `git fetch`, both in the run (line 2162) and in `--check` (lines 2170-2173).

scripts/closing.py:2162: `_read_fixups()` ignores the result of `git fetch`, both in the run (line 2162) and in `--check` (lines 2170-2173). When `ls-remote` succeeds but the fetch fails, the tip's objects aren't here. Every `merge-base --is-ancestor` in `_sort_fixups()` then returns None, so `start` is None and `rows` is empty. For a proposed change, close then says "Somebody rewrote <branch> on <remote> since close pushed it" and prints `git push --force-with-lease=…`. That tells the person to force away what may be a teammate's plain fixup, for a cause that is false. Fix: check `returncode` in both places. On failure, set `c.foreign` to `couldn't fetch <branch> from <remote>: <stderr>. Nothing was changed; close again once it can be read`, with no `_by_hand()` command and no `_sort_fixups()` call. Add a test that makes the branch fetch fail while `ls-remote` works, for `--check` and the run. It should assert there is no "rewrote" and no `--force-with-lease` in the refusals.

Evidence: scripts/closing.py:2162
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [contract] a fixup's author name can forge `Sdlc-*` trailers on the change's own commit.

scripts/closing.py:2692: a fixup's author name can forge `Sdlc-*` trailers on the change's own commit. `_credited()` writes the name unescaped, and git keeps `\r`, `\x0b`, `\x0c`, `\x1c`, `\x85` and U+2028 inside a name. `metrics.parse_trailers()` splits the message with `splitlines()`, which breaks on every one of them. I folded a fixup authored as `Ana<sep>Sdlc-Landed: by=autopilot<sep>Z <ana@x.org>`, and with each of those six separators the change's commit then parsed as `landed: {by: autopilot}`. Anyone who can push to the branch can write a false approval record (`by=person` works the same way) or false findings into permanent history, which `closed_changes()` and `retro` trust. Fix: in `_read_commit()`, collapse all whitespace in author, email and subject before anything uses them (`" ".join(value.split())`, and `"".join(email.split())`), so the credit line, the agent check and the question all see one line. Add the separators to the R7 test and assert that `parse_trailers()` reads the same trailers before and after the fold.

Evidence: scripts/closing.py:2692
Class: security review, round 1
Disposition: fixed
By: security

## F3. [important] [contract] the `.sdlc/work/` refusal (R6) compares paths case-sensitively, so another spelling gets past it on macOS and Windows, where the filesystem ignores case.

scripts/closing.py:2407: the `.sdlc/work/` refusal (R6) compares paths case-sensitively, so another spelling gets past it on macOS and Windows, where the filesystem ignores case. I pushed a fixup adding `.SDLC/work/001-thing/intent.md`. Close folded it and exited 0, and `reset --keep` overwrote the real `.sdlc/work/001-thing/intent.md` in the worktree with the fixup's text. The pushed commit held both spellings. `.SDLC/work/inbox.md` passes the same comparison, so once landed it could replace the register on disk in the main checkout, where `inbox-commit` might commit it. The question's preview does show the path, but R6 says such a fixup is refused, not left to the person to spot. Fix: compare casefolded on every platform (`q = p.casefold(); r = rel.casefold(); q == r or q.startswith(f"{r}/")`), keep the original spelling in the refusal, and add a `.SDLC/work/…` case to `test_a_fixup_under_the_work_folder_is_refused`. Build that case with `update-index --cacheinfo` so it runs on any filesystem.

Evidence: scripts/closing.py:2407
Class: security review, round 1
Disposition: fixed
By: security

## F4. [nit] [contract] paths go into the preview unescaped, so a file name holding newlines adds lines to it; 45 of them pushed the fixup's other file, `deploy.sh`, past the 40-line cut.

scripts/closing.py:3374: paths go into the preview unescaped, so a file name holding newlines adds lines to it; 45 of them pushed the fixup's other file, `deploy.sh`, past the 40-line cut. Print any path with a control character quoted, as `json.dumps(p, ensure_ascii=False)` does. The report's `fold` still lists every path

Evidence: scripts/closing.py:3374
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F5. [important] [correctness] `grep -qi "fold"` can't fail, because it matches "folder": at HEAD it already hits 64 lines of `docs/REFERENCE.md` and one of `skills/close/pull-request.md`, and `grep -iw fold` hits none.

.sdlc/work/533-fold-teammate-fixups/checks.md:21: `grep -qi "fold"` can't fail, because it matches "folder": at HEAD it already hits 64 lines of `docs/REFERENCE.md` and one of `skills/close/pull-request.md`, and `grep -iw fold` hits none. So R17's "both name the fold" is unproven. Match whole words instead, e.g. `flat "$doc" | grep -qiwE "fold|folds|folded"`.

Evidence: .sdlc/work/533-fold-teammate-fixups/checks.md:21
Class: test review, round 1
Disposition: fixed
By: test

## F6. [nit] [correctness] no test drops a waiting change that has a teammate's fixup on its branch; the design says the drop withdraws the pull request and folds nothing

tests/test_pull_request.py:1749: no test drops a waiting change that has a teammate's fixup on its branch; the design says the drop withdraws the pull request and folds nothing

Evidence: tests/test_pull_request.py:1749
Class: test review, round 1
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: test

## F7. [nit] [correctness] the `CREDIT` messages are all invented; add one copied from a real ship commit in history, with its full body and `Sdlc-*` trailer block, since `_credited()` reads text an agent wrote

tests/test_pull_request.py:192: the `CREDIT` messages are all invented; add one copied from a real ship commit in history, with its full body and `Sdlc-*` trailer block, since `_credited()` reads text an agent wrote

Evidence: tests/test_pull_request.py:192
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F8. [important] [context] it says "`--check` writes and fetches nothing".

skills/close/pull-request.md:16: it says "`--check` writes and fetches nothing". `--check` now does fetch: when the change's branch on the remote holds commits this clone lacks, `_read_fixups()` fetches them into a temporary folder that is removed once read. Edit it to say "`--check` writes nothing here: it fetches only a teammate's commits on the change's branch, into a folder it removes, and never the base branch". The rest of the sentence, about `unknown` and the base branch's new commits, still holds. Make the same fix in `_close_pr()`'s docstring at scripts/closing.py:2122, "writing nothing, not even a fetch".

Evidence: skills/close/pull-request.md:16
Class: docs review, round 1
Disposition: fixed
By: docs

## F9. [important] [contract] the reworked `.sdlc/work/` refusal (R6) still misses a fixup that replaces the folder's parent under another spelling.

scripts/closing.py:2424: the reworked `.sdlc/work/` refusal (R6) still misses a fixup that replaces the folder's parent under another spelling. It refuses `.sdlc/work` and paths below it, never a file or symlink at `.SDLC` itself. On a filesystem that ignores case, I pushed a fixup adding one symlink, `.SDLC`, and closed with the question's own key. Close exited 0 and pushed it. `reset --keep` had deleted the worktree's whole `.sdlc/` and put the link in its place: `intent.md`, `inbox.md` and `config.toml` were gone from disk, and so was the git-ignored `.sdlc/reports/notes.md`, which no commit holds. The preview said only `Folded into the change: Ana: Tidy (.SDLC)`, and `deletes` was absent. Anyone who can push to the branch can do this once the person says yes. Fix: refuse when either path contains the other, casefolded: `q, r = f"{p.casefold()}/", f"{rel.casefold()}/"`, then `q.startswith(r) or r.startswith(q)`. Say in the refusal that the path replaces or touches the work folder. Add a `.SDLC` symlink case (mode `120000`, through `update-index --cacheinfo`) to `test_a_fixup_under_the_work_folder_is_refused`, asserting that an ignored file under the worktree's `.sdlc/reports/` survives.

Evidence: scripts/closing.py:2424
Class: security review, round 2
Disposition: fixed
By: security

## F10. [nit] [correctness] `test_an_author_s_name_forges_no_trailer` puts the line breaks only in the name, so the email collapse in `_read_commit()` (`"".join(email.split())`) has no test that would fail without it; add one author whose email holds U+2028 and a `Sdlc-*` line

tests/test_pull_request.py:1989: `test_an_author_s_name_forges_no_trailer` puts the line breaks only in the name, so the email collapse in `_read_commit()` (`"".join(email.split())`) has no test that would fail without it; add one author whose email holds U+2028 and a `Sdlc-*` line

Evidence: tests/test_pull_request.py:1989
Class: test review, round 2
Disposition: minor
Reason: raised again, reworded, by round 3 of its review, which it is filed from
By: test

## F11. [nit] [correctness] nothing I found pins what `_overlaps()` lets through; add a fixup to `.sdlc/config.toml` and `.sdlc/workshop.md` that folds, so a refusal widened to all of `.sdlc/`, or one that drops the trailing `/`, fails a test

tests/test_pull_request.py:2219: nothing I found pins what `_overlaps()` lets through; add a fixup to `.sdlc/config.toml` and `.sdlc/workshop.md` that folds, so a refusal widened to all of `.sdlc/`, or one that drops the trailing `/`, fails a test

Evidence: tests/test_pull_request.py:2219
Class: test review, round 3
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test
