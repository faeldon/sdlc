# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: [context] docs/CONTRIBUTING.md:~150: "`./check.sh --rest` (484)" is described as "run by hand". I'd call it true but unverified. I left `docs/REFERENCE.md`'s `land_rest` text alone, since it is the host-facing contract and this repo simply sets none. → dropped: the claim is true, since `--rest` is unchanged and still run by hand, and `REFERENCE.md` correctly says nothing about this repo's choice.
