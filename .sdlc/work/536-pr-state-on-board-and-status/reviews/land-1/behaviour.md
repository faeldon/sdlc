VERDICT: PASS

## Notes

**End to end.** The spec names no command to run by hand against a fake GitHub. I copied the scratch script from the earlier behaviour rounds into a new directory and ran it on the rebased head. It builds a `land = "pr"` repo with the suite's fake `gh`, runs `new`, `ship`, `close` and `status`, then polls a real `board` server.

- **Proposed change:** `status` gave the expected words and link for in review, changes requested, behind with auto-merge off, and merged.
- **Caching:** a second `status` within the interval made no extra pull request read or listing, and close's record was unchanged.
- **Failed read:** the line kept close's words plus `(GitHub couldn't be read: boom)`, and `On the remote` gave the reason.
- **Teammates:** `012-sort-drafts` showed with its state, checkout command and link. The fork's pull request and the branch that isn't a change's were left out.
- **Board:** the first poll answered at once with `(not read yet)`, and a later poll showed the reading and `remote_changes`. The card stayed in Landing, one change was counted, the repo's files were unchanged and the board wrote no cache.

**`checks.md`, *The docs say GitHub is read*:** I didn't run it. From the doc and skill diffs I expect it to pass: the required phrases are there, and the three it forbids are gone from the changed passages. `build/land-accept.md` also records it passing on build `4af7c04ab114153e`.

**Not run**
- The page's JavaScript in a browser.
- Real GitHub's answers, including `behind`, which the spec leaves to the person.
- Any tests. `build/round-1.gate.md` and `build/round-2.gate.md` record round-scope passes; I found no separate full-suite record for this landing round in `build/`.

## Evidence

```
$ env PYTHONDONTWRITEBYTECODE=1 uv run --quiet --group dev python /tmp/b536land.DV2cRf/script/e2e.py "$PWD" /tmp/b536land.DV2cRf/run
```
