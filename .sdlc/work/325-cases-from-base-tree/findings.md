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

Skill evals: ran, 2 of 3; failed: ship; passed on rerun: ship-open-finding; run: .sdlc/reports/cases-2026-12-08-5

## F1. [important] [correctness] on Windows, `_kill_group()`'s fallback `pipe.close()` blocks instead of giving up.

scripts/sdlc.py:4522: on Windows, `_kill_group()`'s fallback `pipe.close()` blocks instead of giving up. `communicate()` there reads each pipe in a thread, and closing a file another thread is reading waits for that read to end. I reproduced the blocking close with a thread on a pipe on macOS: it waited until the writer closed. So a process that `taskkill /T` misses (for example one left behind by an `sh` that had already exited) still holds the 60 s limit open for as long as it lives, which is what R8 and 2026-12-08-24 set out to stop. Close the pipes only where `os.name != "nt"`; on Windows just return and leave the daemon reader threads. Add a test where the fake `Proc` has pipe objects and the Windows path never calls `close()` on them.

Evidence: scripts/sdlc.py:4522
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] only `TimeoutExpired` kills the scope.

scripts/sdlc.py:4550: only `TimeoutExpired` kills the scope. `subprocess.run`, which this replaces, also killed the child on `KeyboardInterrupt` or any other exception. Now the scope is in its own session, so a Ctrl-C or a group SIGINT no longer reaches it. An interrupted `preflight` leaves it running with no time limit, while `_base_tree()` deletes its working directory. Add `except BaseException: _kill_group(proc); raise` after the timeout branch, with a test where `communicate` raises `KeyboardInterrupt` and the group is killed.

Evidence: scripts/sdlc.py:4550
Class: code review, round 1
Disposition: fixed
By: code

## F3. [important] [contract] the comment above `READ_ONLY` still says `preflight` runs a host's `[cases] scope` "from the change's checkout, so code the change can edit runs with no prompt".

scripts/sdlc.py:10543: the comment above `READ_ONLY` still says `preflight` runs a host's `[cases] scope` "from the change's checkout, so code the change can edit runs with no prompt". This change makes that false, and it is the comment that justifies running a host command unprompted. Rewrite it to say the scope runs from a fresh checkout of the base branch's tip (`_base_tree()`, 325), with the change's checkout passed as `{checkout}`.

Evidence: scripts/sdlc.py:10543
Class: code review, round 1
Disposition: fixed
By: code

## F4. [nit] [correctness] `tempfile.mkdtemp()` and `tree.mkdir()` can raise `OSError` (temp folder full or unwritable), which would end `preflight` in a traceback instead of an `unread` scope with a reason

scripts/sdlc.py:4475: `tempfile.mkdtemp()` and `tree.mkdir()` can raise `OSError` (temp folder full or unwritable), which would end `preflight` in a traceback instead of an `unread` scope with a reason

Evidence: scripts/sdlc.py:4475
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [nit] [correctness] where symlinks can't be made, the whole test skips, including the `cd` case, which needs no symlink; parametrize the two as R3 says

tests/test_host_cases.py:311: where symlinks can't be made, the whole test skips, including the `cd` case, which needs no symlink; parametrize the two as R3 says

Evidence: tests/test_host_cases.py:311
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F6. [important] [correctness] R5's "no checkout's index changes" assertion can't fail.

tests/test_host_cases.py: R5's "no checkout's index changes" assertion can't fail. The main checkout is clean at the base tip, so `read-tree` into its real index leaves `git status --porcelain` the same. With `GIT_INDEX_FILE` dropped from `_base_tree()`'s git calls, `test_the_base_tree_is_removed_after[success]` and `[writes into its cwd]` both still pass, although a person's staged file in the main checkout is unstaged (`A  staged.txt` becomes `?? staged.txt`). Stage a file in the main checkout (`h.root`) before `_state(h)` is taken, in `test_the_base_tree_is_removed_after` and `test_a_host_run_removes_its_tree_too`, so a write to the real index fails them.

Evidence: tests/test_host_cases.py
Class: test review, round 1
Disposition: fixed
By: test

## F7. [nit] [correctness] tests/test_host_cases.py:test_the_base_tree_is_removed_after: `CASE_SCOPE_TIMEOUT = 0.5` applies to every outcome.

tests/test_host_cases.py:test_the_base_tree_is_removed_after: `CASE_SCOPE_TIMEOUT = 0.5` applies to every outcome. `success` and `writes into its cwd` fail if `sh` plus Python start takes over 0.5 s on a loaded gate, and `exit` and `not json` then pass as timeouts without testing their own path. Lower it only for `timeout`.

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F8. [nit] [correctness] tests/test_host_cases.py:test_a_timed_out_scope_takes_its_children_with_it: the fake must start Python, spawn the grandchild and write its pid within 0.5 s, or `pid_file.read_text` raises `FileNotFoundError`.

tests/test_host_cases.py:test_a_timed_out_scope_takes_its_children_with_it: the fake must start Python, spawn the grandchild and write its pid within 0.5 s, or `pid_file.read_text` raises `FileNotFoundError`. A few seconds of timeout, still well under the 30 s sleep and the 10 s bound, avoids the flake.

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F9. [nit] [correctness] tests/test_host_cases.py:test_the_scope_runs_from_the_base_tree: no test uses a checkout path with a space, so R1's "quoted for `sh`" for `{checkout}` rests only on `_fill()`.

tests/test_host_cases.py:test_the_scope_runs_from_the_base_tree: no test uses a checkout path with a space, so R1's "quoted for `sh`" for `{checkout}` rests only on `_fill()`.

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F10. [nit] [correctness] tests/test_host_cases.py:test_the_base_tree_is_made_only_to_run: the spec's edge case "no merge base: unread, and no tree made" isn't among the spied cases.

tests/test_host_cases.py:test_the_base_tree_is_made_only_to_run: the spec's edge case "no merge base: unread, and no tree made" isn't among the spied cases.

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F11. [nit] [correctness] tests/test_host_cases.py:test_the_docs_name_a_hosts_cases: `"base branch" in para` was already true before this change.

tests/test_host_cases.py:test_the_docs_name_a_hosts_cases: `"base branch" in para` was already true before this change. Assert `fresh checkout of the base branch` instead. The two absent-phrase assertions still cover R12.

Evidence: reviews/round-1/test.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F12. [important] [context] the new text tells a runner to reach the change as `git -C {checkout} diff --name-only {base}`.

docs/REFERENCE.md:115-116: the new text tells a runner to reach the change as `git -C {checkout} diff --name-only {base}`. That command leaves out untracked files, and `scope` runs at `preflight`, before ship commits. A host that copies it would not see a newly added, uncommitted skill, could print an empty scope, and no `Skill evals:` note would be asked for. The plugin's own diff reader, `changed_paths()`, adds `ls-files --others --exclude-standard` for this reason. Edit the end of the bullet to: "reaches the change through `{checkout}`: its diff is `git -C {checkout} diff --name-only {base}` together with the untracked files, `git -C {checkout} ls-files --others --exclude-standard`, since `scope` runs before the change is committed."

Evidence: docs/REFERENCE.md:115-116
Class: docs review, round 1
Disposition: fixed
By: docs

## F13. [nit] [context] "nothing installed in it" could also say that Git LFS files are left as pointers (`GIT_LFS_SKIP_SMUDGE=1`), so a runner can't read LFS fixtures from the base tree

docs/REFERENCE.md:114: "nothing installed in it" could also say that Git LFS files are left as pointers (`GIT_LFS_SKIP_SMUDGE=1`), so a runner can't read LFS fixtures from the base tree

Evidence: docs/REFERENCE.md:114
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F14. [nit] [context] the reflowed line "So one config means the same thing…" runs well past the width of the lines around it

docs/REFERENCE.md:123: the reflowed line "So one config means the same thing…" runs well past the width of the lines around it

Evidence: docs/REFERENCE.md:123
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

## F15. [nit] [context] the edited line is now longer than the file's wrap

skills/ship/cases.md:15: the edited line is now longer than the file's wrap

Evidence: skills/ship/cases.md:15
Class: docs review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs
