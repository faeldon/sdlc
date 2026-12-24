VERDICT: PASS

The kept docs change is made. `docs/REFERENCE.md` now says `status` and a running board each ask at most once every five minutes, so at most twice with both in use. Both nits handed to the builder are done, and I found nothing the rework broke.

## Notes

**Nits**

- NIT: docs/REFERENCE.md:393: the rewritten paragraph leaves one line far longer than the lines around it, so it needs rewrapping. {style S low}

**Done well**

- `remote_proposals()` now drops changes that have a folder here before it reads the base branch's history.
- `test_the_base_s_history_is_read_only_for_one_with_no_folder` checks both sides: no history read for your own change, and exactly one once a teammate's is listed.
- The same "at most once every five minutes" shorthand is also corrected in `docs/FEATURES.md`.

**What I ran**

- I ran no tests. I read the rework's code, docs and new test, and the round-2 gate record, which shows `./check.sh --round` PASS.
- I did not run the `checks.md` section. The phrase it looks for wraps across two lines in `docs/REFERENCE.md`, but the check joins lines first. A `tr` and `grep` of my own found the phrase.
- My other commands were read-only `git`, `cat`, `grep` and `wc`. Three calls were refused with exit 75 because the machine's slots were short, and what they would have shown I got from later calls.
