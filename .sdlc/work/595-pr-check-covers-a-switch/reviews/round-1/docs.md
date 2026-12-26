VERDICT: PASS

I checked the docs against the diff, and none of them is now false. `docs/REFERENCE.md` is the only doc the diff touches. I found nothing to change.

## Notes
- NIT: docs/REFERENCE.md:~559: a host can still set `land = "pr"` while its register is in the file. `pr-check` now flags that, but only `land-check` and `train --begin` refuse on it. The removed "commits only the local base branch has" limit was still true for a host that skipped `pr-check`. The *To switch* register line now covers it, so this is optional. {docs S low}
- Well done: the *To switch* list gains the two new prerequisites. It describes the numbers check's actual behaviour: how many issues short GitHub is, and that it files none itself.
- The removed "Its limits" bullet is replaced by the register prerequisite. The remaining limit, the factory train proposing one change at a time, still holds.
- Nothing else in README.md, AGENTS.md, `plugins/factory/README.md` or the skills describes `pr-check`'s list, so none repeats the old limit. The factory README's `pr-check` mentions are general and still true.
- Read: `intent.md`, the full diff, REFERENCE.md lines 466–560, and grep hits for `pr-check` and the removed wording across the docs and skills. I ran no commands beyond reading and grep.
