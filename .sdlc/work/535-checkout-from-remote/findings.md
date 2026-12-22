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

Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] scripts/sdlc.py:3421 (`_run_worktree_setup`): R17 says a setup that times out gets a `⚠` line with the command and the end of its output, but the `TimeoutExpired` branch says only `timed out after 900s` and drops what the command printed.

scripts/sdlc.py:3421 (`_run_worktree_setup`): R17 says a setup that times out gets a `⚠` line with the command and the end of its output, but the `TimeoutExpired` branch says only `timed out after 900s` and drops what the command printed. `_communicate_whole()` already puts that output on the exception. Fix: use `except subprocess.TimeoutExpired as e:` and append the last 300 characters of `e.stdout`, joined on whitespace as the failure branch does, only when it is a `str` (it may be `None` or bytes if the last read gave up). In `test_a_setup_that_goes_wrong_leaves_the_worktree`, make the `times out` command `echo still-going; sleep 30`, raise the patched timeout enough for the echo to land (about 2s), and assert `still-going` is on the warned line.

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: fixed
By: code

## F2. [nit] [correctness] `cli_status` calls `load_config(home)` for `remote_changes` and again two lines later; assign `cfg` first and pass it

scripts/sdlc.py:15034: `cli_status` calls `load_config(home)` for `remote_changes` and again two lines later; assign `cfg` first and pass it

Evidence: scripts/sdlc.py:15034
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F3. [nit] [correctness] `_add_worktree`'s `made` flag means "the branch already exists", and `made` also reads as the worktree being made; `exists` would say it

scripts/sdlc.py:2982: `_add_worktree`'s `made` flag means "the branch already exists", and `made` also reads as the worktree being made; `exists` would say it

Evidence: scripts/sdlc.py:2982
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] `adopt_proposal`'s docstring ends "why they weren't written, when they already are", which doesn't parse; say the first value puts the ref and entry back, and the second is why writing them failed

scripts/closing.py:2235: `adopt_proposal`'s docstring ends "why they weren't written, when they already are", which doesn't parse; say the first value puts the ref and entry back, and the second is why writing them failed

Evidence: scripts/closing.py:2235
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [nit] [correctness] for a hand-pushed branch under `land = "pr"`, the output warns that close refuses it and then prints `next: /sdlc:close NNN`; give a next step that agrees with the warning

scripts/sdlc.py:3598: for a hand-pushed branch under `land = "pr"`, the output warns that close refuses it and then prints `next: /sdlc:close NNN`; give a next step that agrees with the warning

Evidence: scripts/sdlc.py:3598
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F6. [nit] [correctness] scripts/sdlc.py:3459 (`remote_changes`): any remote branch shaped like `NNN-slug`, such as `2024-cleanup`, is listed as a change, and `checkout` then refuses it; this follows R23 as worded, and listing only refs that hold the change's folder or end in its `Close` would fix it

scripts/sdlc.py:3459 (`remote_changes`): any remote branch shaped like `NNN-slug`, such as `2024-cleanup`, is listed as a change, and `checkout` then refuses it; this follows R23 as worded, and listing only refs that hold the change's folder or end in its `Close` would fix it

Evidence: reviews/round-1/code.md
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F7. [important] [contract] `checkout` lets a pushed branch overwrite any file the person can write.

scripts/sdlc.py:3368: `checkout` lets a pushed branch overwrite any file the person can write. `_write_state()` writes the counter to the fixed path `.sdlc/last-id.tmp` with `write_text()`, which follows symlinks, and this new call runs it in a tree whose content comes from the remote. Anyone who can push a branch `NNN-slug` can commit `.sdlc/last-id.tmp` as a symlink to, say, `~/.ssh/authorized_keys` or `~/.zshrc`, and leave `.sdlc/last-id` missing or low. When someone runs `sdlc.py checkout NNN` under local numbering, the target's content is replaced by the number. I reproduced it: a file outside the clone went from `precious` to `003`, with exit 0 and no warning. Fix it in `_write_state()`: never write through an existing temp path. Either `tmp.unlink(missing_ok=True)` and then open it with mode `"x"`, or use a fresh `tempfile.mkstemp()` name in that folder, before the `os.replace()`. Add a test in `tests/test_checkout.py` whose branch commits that symlink and asserts the target is unchanged.

Evidence: scripts/sdlc.py:3368
Class: security review, round 1
Disposition: fixed
By: security

## F8. [nit] [contract] from reading only: `opened` counts a checkout's `url` only when GitHub is unreadable.

scripts/sdlc.py:7296: from reading only: `opened` counts a checkout's `url` only when GitHub is unreadable. If another machine refreshed the pull request and it then merged, its head differs from `pushed`, so `_undroppable()` returns None and lets a merged change be dropped. Use `entry.get("number") or entry.get("url")`

Evidence: scripts/sdlc.py:7296
Class: security review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: security

## F9. [important] [correctness] R18 asks for rows with the main counter below and above the change's number, but both rows are below it.

tests/test_checkout.py:310: R18 asks for rows with the main counter below and above the change's number, but both rows are below it. The counter is committed before `_pushed()` numbers the change, so `last="009"` gives change `010-thing` with the second machine's counter at `009` (a probe printed `000`→`001-thing` and `009`→`010-thing`). Write and commit `.sdlc/last-id` in `second` after cloning, so change `001` is checked out against a counter of `000` and one of `009`. Then assert the bytes are unchanged and `next` is not lower.

Evidence: tests/test_checkout.py:310
Class: test review, round 1
Disposition: fixed
By: test

## F10. [nit] [correctness] R20 compares only the key sets of `base`'s and `preflight`'s JSON; comparing `refusals` and `stage` too would show they read the change the same way

tests/test_checkout.py:742: R20 compares only the key sets of `base`'s and `preflight`'s JSON; comparing `refusals` and `stage` too would show they read the change the same way

Evidence: tests/test_checkout.py:742
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F11. [nit] [correctness] R23 says the section comes before `■ Stalled`, but the test only asserts it comes before `■ Problems`

tests/test_checkout.py:810: R23 says the section comes before `■ Stalled`, but the test only asserts it comes before `■ Problems`

Evidence: tests/test_checkout.py:810
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F12. [important] [context] the list of "the commands `sdlc.py` runs itself", which run as `sh -c` from the repo root (with Git for Windows' `sh` on Windows), leaves out `commands.worktree_setup`.

docs/REFERENCE.md:133: the list of "the commands `sdlc.py` runs itself", which run as `sh -c` from the repo root (with Git for Windows' `sh` on Windows), leaves out `commands.worktree_setup`. `sdlc.py checkout` now runs it that way itself (`_run_worktree_setup()`, `_sh()`, `cwd=home`). Add `commands.worktree_setup` under `sdlc.py checkout` to the parenthesised list, for example after `commands.land_deploy`.

Evidence: docs/REFERENCE.md:133
Class: docs review, round 1
Disposition: fixed
By: docs

## F13. [nit] [context] it says status and the board show a proposed change as `waiting on review: …`.

docs/REFERENCE.md:379: it says status and the board show a proposed change as `waiting on review: …`. After `checkout` and before the first close on that machine, they say `its pull request was opened from another checkout: /sdlc:close NNN goes on with it`, which a half sentence could say.

Evidence: docs/REFERENCE.md:379
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F14. [nit] [context] "says so when that goes wrong" leaves out that `checkout` stops a `worktree_setup` after 15 minutes (`SETUP_TIMEOUT`), which a host with a slow setup would want to know.

docs/REFERENCE.md:1633: "says so when that goes wrong" leaves out that `checkout` stops a `worktree_setup` after 15 minutes (`SETUP_TIMEOUT`), which a host with a slow setup would want to know.

Evidence: docs/REFERENCE.md:1633
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F15. [important] [correctness] scripts/closing.py:2263 (`_read_proposal`): on a machine that used `checkout`, a teammate's fixups can't be folded, and close tells the person to force-push them away.

scripts/closing.py:2263 (`_read_proposal`): on a machine that used `checkout`, a teammate's fixups can't be folded, and close tells the person to force-push them away. A checkout's entry has a `url` and no `number`, so once a teammate pushes a commit to the open pull request, `answer["head"] != entry["pushed"]` discards the answer. `_sort_fixups()` then sees no `number` (line 2455, "nothing is proposed") and lists no fixups. It puts the commits in `c.foreign` with `_by_hand()`'s `git push --force-with-lease=… <pushed>:refs/heads/NNN-slug`, which deletes the teammate's work. The machine that proposed the change would have offered to fold them. Fix: also take the answer when it is the pull request the entry already links, that is, skip the `return None` only when `answer["state"] != "unknown"` and either `answer["head"] == entry["pushed"]` or `entry.get("url") == answer["url"]`. The number is then set, the fixups are sorted as on the first machine, the first close still asks (the record holds no `number` or `approved`), and a branch refreshed elsewhere is still refused as rewritten. Add a test in `tests/test_checkout.py`: propose, check out on the second machine, push a plain commit to the branch from a teammate clone (moving the fake pull request's head with it), then `close --check` on the second machine. It should ask the fold question and print no `--force-with-lease`. An entry with no `url` (GitHub unreadable at checkout) has the same gap, so cover it too, or make its refusal not suggest removing the commits.

Evidence: reviews/land-1/code.md
Class: code review, landing round 1
Disposition: fixed
By: code

## F16. [nit] [correctness] scripts/sdlc.py:3325 (`_checkout_commit`): if a teammate's fixups already sit on top of the `Close` commit, the tip isn't a `Close`, so `checkout` refuses with "holds no … intent.md, so it isn't that change's branch"; the refusal is safe, but the message should say the branch has commits after its `Close` and to finish on the machine that proposed it

scripts/sdlc.py:3325 (`_checkout_commit`): if a teammate's fixups already sit on top of the `Close` commit, the tip isn't a `Close`, so `checkout` refuses with "holds no … intent.md, so it isn't that change's branch"; the refusal is safe, but the message should say the branch has commits after its `Close` and to finish on the machine that proposed it

Evidence: reviews/land-1/code.md
Class: code review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: code

## F17. [nit] [contract] five lines of pasted `ls -l` output show the machine's login name, in a public repo; replace it with a neutral word

.sdlc/work/535-checkout-from-remote/build/round-2.behaviour.evidence.md:157: five lines of pasted `ls -l` output show the machine's login name, in a public repo; replace it with a neutral word

Evidence: .sdlc/work/535-checkout-from-remote/build/round-2.behaviour.evidence.md:157
Class: security review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: security

## F18. [important] [context] the new section says `checkout` works for a change waiting on its pull request, whose `Close` commit is at the tip of its branch (lines 1672-1677).

docs/REFERENCE.md:1689: the new section says `checkout` works for a change waiting on its pull request, whose `Close` commit is at the tip of its branch (lines 1672-1677). With 533 now underneath, that isn't always so. A teammate may push a fix on top of the `Close` (*A teammate's commits*, a supported state). The tip's subject is then not `Close NNN-slug`, so `_checkout_commit()` reads the tip itself, finds no folder and refuses with `holds no .sdlc/work/NNN-slug/intent.md, so it isn't that change's branch`. Add a bullet under **Its limits**, after line 1689: "**A teammate's commits on top of the `Close` aren't read yet:** `checkout` refuses such a branch, saying it holds no `intent.md`, though it is the change's. Run `/sdlc:close <NNN>` on the machine that proposed it, which folds them in (*A teammate's commits*, above), then check it out."

Evidence: docs/REFERENCE.md:1689
Class: docs review, landing round 1
Disposition: fixed
By: docs

## F19. [nit] [context] status and the board are said to show a proposed change as `waiting on review: …`.

docs/REFERENCE.md:381: status and the board are said to show a proposed change as `waiting on review: …`. After `checkout` and before the first close on that machine, they say `its pull request was opened from another checkout: /sdlc:close NNN goes on with it`.

Evidence: docs/REFERENCE.md:381
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs

## F20. [nit] [context] "says so when that goes wrong" leaves out that `checkout` stops a `worktree_setup` after 15 minutes (`SETUP_TIMEOUT`).

docs/REFERENCE.md:1670: "says so when that goes wrong" leaves out that `checkout` stops a `worktree_setup` after 15 minutes (`SETUP_TIMEOUT`).

Evidence: docs/REFERENCE.md:1670
Class: docs review, landing round 1
Disposition: minor
Reason: raised by an agent; not weighed or filed
By: docs
