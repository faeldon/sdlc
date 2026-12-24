The end-to-end run matched the spec, and I've compared `checks.md` against the diff, so I'm writing up the review now.

VERDICT: PASS

## Notes

**End-to-end run.** The spec names no command to run by hand with a fake GitHub, so I wrote a scratch script. It builds a `land = "pr"` repo with a bare remote and the suite's fake `gh`, then runs `new`, `ship`, `close`, `status` and a real `board` server.
- **Proposed change:** `status` showed the expected words and link for in review, changes requested, behind with auto-merge off, and merged.
- **Caching:** a second `status` within the interval made no extra `gh pr view` or listing, and close's record was unchanged.
- **Failure:** with `gh` failing, the line kept close's words plus `(GitHub couldn't be read: boom)`, and `On the remote` gave the reason.
- **Teammates:** `012-sort-drafts` showed with its state, checkout command and link. The fork's pull request and the branch that isn't a change's were left out.
- **Board:** the first poll answered at once with `(not read yet)`, and a later poll showed the reading and `remote_changes`. The card stayed in Landing, only one change was counted, and no file under the repo changed.

I didn't run the page's JavaScript in a browser; I read it in the diff. Real GitHub's answers, including `behind`, remain the person's check, as the spec's Verification says.

**`checks.md`, *The docs say GitHub is read*:** I didn't run it. Reading the doc and skill diffs, I expect it to pass:
- The required wording is in `docs/REFERENCE.md`, `AGENTS.md`, `docs/CONTRIBUTING.md`, `docs/FEATURES.md` and both skills.
- The three old phrases it forbids are gone from the changed passages.

**Suite.** The gate record `build/round-1.gate.md` shows attempt 2 passing with round scope. I didn't run any tests myself.

## Evidence

```
$ mkdir /tmp/b536.QCu1pL/run3 && uv run --quiet --group dev python /tmp/b536.QCu1pL/e2e.py "$PWD" /tmp/b536.QCu1pL/run3
```
