
**Resolved**

- **Does the board refresh a stale reading itself?** Yes, in the background and in memory only. The Outcome forbids the board to write, not to call the tracker. If you'd rather it made no network call, it would show only what `status` last cached, possibly hours old.
- **How long does a reading serve?** Five minutes, a constant of its own with no config key. CI's ten minutes felt long for a page you watch while checks run. Say if you want ten.
- **Which pull requests count as a teammate's change?** Any open one into the base branch, not from a fork, whose branch is named `NNN-slug` and has no folder here. Neither way the intent offers works: a proposed branch's tip no longer holds the folder, and the plugin labels no pull request. Your own from another machine show too.
- **535's line or a section of its own?** 535's `■ On the remote` section, one line per branch.

**For you to decide**

- **`depends_on:`.** I recommend at least 535. The cards name its `sdlc.py checkout`, which doesn't exist until it lands. 532 and 533 edit nearby code, but nothing here needs them first.
- **The two rules that change** (*Contracts touched*): `status` and the board may read the tracker, and the board may make a network call.
- **"Behind" has a gap.** GitHub reports it only where the repo requires up-to-date branches. Elsewhere it shows only once this checkout has the newer base. Closing the gap costs one more network call per reading.

**Worth knowing**

- With `status` and an open board both in use, GitHub can be asked twice per interval, once by each. Making it once would need the board to write.
- Teammates' cards sit in their own section under the flow, not in a column as seed drafts do, so no count includes them.
- One existing test asserts that nothing reads a pull request, so it has to change. `test_agents_md_names_every_state_write` changes too.
- Cards don't show who opened a pull request, since the intent doesn't ask for it.
- No nits were offered, and the prompt named no design notes.
