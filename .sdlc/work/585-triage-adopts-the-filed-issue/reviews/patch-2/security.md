VERDICT: PASS

## Notes

**Does the round fix the red gate?** Yes. All 17 failures in `land-2.gate.md` attempt 1 had one cause, at `scripts/register_github.py:650`: `TypeError: _Run.once() takes 3 positional arguments but 4 were given`. Change 587, which sits below this one, changed `once()` to `once(self, key, call)`. This change's `_Run.filed()` still passed it a `landed` callback. The round now calls `self.once(key, call)` instead. The check that `landed()` used to make now runs inline before the write, the way 587's other steps do it. The builder reports the full gate green on the stacked tree (remote run 51929705132). Per the rules I did not run the gate. No `land-*.gate.md` or `patch-2.gate.md` for this round exists yet, so the factory's next gate record is what confirms it.

**Trust boundaries the diff touches.** Only one: the fresh GitHub read in `plan()` (`self.view["issues"][first]["labels"]`), which now decides whether the `adopt:<id>:<N>` write is recorded `done` and skipped. Under STRIDE:
- **Tampering or spoofing.** Could someone outside the repo make the step skip its label edit by putting the kind label on their own issue? No. `view()` only adds an issue someone else filed to `issues` when an `adopt:` key already names it (`adopting()`). When there is no key, `filed()` returns early at `if first in self.view["issues"]`. So the new check can only fire when a run of ours was already adopting that issue, which is exactly what the removed `landed()` handled. A non-collaborator also can't apply labels on GitHub. And issues that already carry a register label are refused by `adoptable()` before any key is written.
- **Repudiation and integrity.** The check writes `state="done", number=first` into `REGISTER_SENDS`, the same shape `once()` writes after a real call. When the entry is already `done`, writing it again changes nothing. When it is `sending`, it becomes `done` with no second `edit_holder`. No send is lost and none is doubled.
- **Information disclosure, denial of service, elevation of privilege.** No new inputs, outputs, commands or permissions. Nothing is logged that wasn't before.

**What stays the same.** If a stopped run's edit landed only partly (the kind label added, theme or priority not), it would be marked done without the rest. The old `landed()` behaved the same way, and `edit_holder` adds every label in one call. So the round adds no new exposure.

**What I checked.**
- The round's diff against `b8fc22c9`: only `scripts/register_github.py` among the code paths, plus the change's own records.
- The new `once()` and its docstring, `_record()`, `plan()`, `view()`'s `adopted` parameter, `adopting()` and `adoptable()`.
- The red gate record and the builder's report.

I ran no tests. My verdict rests on reading the code.
