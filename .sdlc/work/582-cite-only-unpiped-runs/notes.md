# Notes

> What happened while this change was built that its intent, spec and plan don't say. Free-form,
> with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
> disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
> refuses while one is still unticked.

- [x] pre-existing: [context] plugins/factory/README.md:821 only points to the rules (`set -o pipefail` among them), so it stays true. The pipefail allowance is dropped from the two prompts' wording but is still real in `evidence.py`. That is intended by the intent, so there's nothing to fix. → dropped: the reviewer's own note says nothing needs fixing: the README line only points to the rules, which are unchanged, and the intent chose to drop the pipefail mention from the prompts.
