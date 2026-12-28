VERDICT: PASS

## Notes

I found nothing Critical or High. The change makes close stop instead of landing quietly, so it tightens a control rather than loosening one.

**Where untrusted input comes in.** The diff adds none. The decision rests on `sdlc.archive_unavailable(main, cfg)`, which reads `[archive] target` from the main checkout's config, not the change's. A change therefore can't switch off the new refusal from its own branch. The availability check uses only `shutil.which("gh")` and `git remote -v`, with no network call.

**The refusal message.** It holds only the tracker's fixed reasons ("gh isn't installed" or "no remote on github.com") and fixed text. It shows no remote URL, token or path, so the factory's stop record (`land_step`'s `problems`) and close's JSON report reveal nothing new.

**STRIDE checks:**
- **Tampering:** a change can't use its own config to turn `github` into `none`'s "kept_because" path. The target still comes from the main checkout's config, which this diff doesn't touch.
- **Denial of service:** the new refusal can stop a close, but only before anything is written. That is the intent's stated trade, and a rerun resumes. Before the merge, `main`, the base ref, the worktree and the branch are left untouched. `_untouched()` in `test_archive.py` pins this for the local close (with and without `--check`) and for a drop. The landing and pull-request tests assert nothing merged or was pushed.
- **Repudiation:** this is the improvement. Before, an issue could be left open with nothing recorded; now the refusal is in the close report and in the train's stop record.

**The removed check in `_tracker_refusals()`.** It used to refuse when `c.unavailable` was set. That case can't happen now:
- With target `github`, a non-`None` `unavailable` is refused in `_close_target()`, and `_close_pr()` returns on those refusals (`if c.report["refusals"]: return _emit(...)`) before `_tracker_refusals()` runs.
- With target `none`, `unavailable` is still set, but `none`'s tracker has no `propose`/`proposal`, so the first check in `_tracker_refusals()` refuses it.
- An invalid target is refused in `_close_target()`.

So removing it opens no way to push or propose without GitHub. `test_a_pr_close_with_github_unreachable_refuses_with_the_archive_refusal` confirms the refusal comes before anything is pushed.

**Drops.** A drop landing locally goes through `_close_here()`, which runs `_close_refusals()`; that returns `bool(report["refusals"])`, which already holds the archive refusal. A drop through a pull request returns at `_close_pr()`'s early check before reaching `_close_dropped()`. The `c.unavailable` branches left in `_close_dropped()`, `_no_issue()` and the archive step can now only run for target `none`, where they still behave correctly. They are mostly dead code now, but harmless.

**A close already past its merge.** It refuses until GitHub can be reached, which matches the resolved open question. `test_a_rerun_past_its_merge_with_github_unreachable_refuses_then_lands_archived` checks that `main` stays where it was and that the rerun then lands archived. A landed change is held up, not lost.

- NIT: scripts/closing.py:1280: the field comment ("why there is no archive: past `_close_target()`, `none`'s") is cramped. Saying it is non-`None` only when the target is `none` would make the leftover `c.unavailable` branches easier to follow {docs S low}

**What I checked.** I read `intent.md`, `spec.md` and the full diff: `closing.py`, the close skill, `REFERENCE.md` and the three test files. I also read `_close_target`, `_close_refusals`, `_close_pr`, `_close_dropped`, `_no_issue`, `_tracker_refusals`, `sdlc.archive_unavailable` and the GitHub tracker's `unavailable()`/`_remotes()`. `build/round-1.gate.md` shows GATE: PASS, scope round, tree unchanged. There is no `decisions.md` yet. I did not run the gate.
