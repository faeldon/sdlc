
**Resolved from the code:**
- **Which remote:** `[release] remote`. Close's pull-request path (`_tracker_refusals()`), `checkout` (`_checkout_target()`), `_unpushed()` and `_tag_may_trail()` all read it, and close's `_local_ahead()` compares against its tracking ref. Reading the upstream would split the two. Only the retrospective's host reading (`retro._fetch_source()`) reads an upstream, and that is for other repos.
- **Where the fetch runs:** outside the main lock, with the move under it (R10), following `_propose()`'s rule of holding the lock for writes only.
- **Tests and the network:** nobody had looked at this, and it isn't safe today. Several tests give `origin` a GitHub URL (`tests/test_adoption.py` line 122, among others) and call `new --worktree`, so the pull would reach github.com from the suite. R18 makes git refuse those transports in tests.
- **The notes' "Not read" items:** I read both. Ship's Step 0 and intent's Step 5 each get a sentence. The adoption test's `master` case has a local bare remote, so the pull runs there and must stay silent (`current`). That is R6 and R7.

**For you to decide:**
1. **The timeout.** I set `PULL_BASE_TIMEOUT` to 30 s. A shorter one gives up sooner on a slow remote. A longer one stalls each offline `new` and `base` longer, and up to twice that when ship resolves a conflict. For comparison, the update check uses 10 s for `ls-remote` and the retrospective's host fetch uses 60 s.
2. **The `ahead` line.** The intent asks for a note when the local base is ahead. On a `land = "local"` host with push off, that is every `new` and `base` until a push, and the status nudge already counts those commits. Keeping it is literal and noisy; making `ahead` silent in `new` but still in the JSON would be quieter. I kept it as the intent says.
3. **A train and other sessions.** A pull made while a train is under way (another session's `/sdlc:ship`, or `fresh` on a change outside the train) makes the train's next close count a move: it re-stacks and re-gates, and spends one of `[land] moves`. I kept that, plus R17 so the train's own bring-up never spends one. The other choice is to leave the base unmoved while a train is under way. That changes the 463 R8 rule that core never acts on the train's state, and it drops the bring-up pull the intent asks for. Seed 2026-12-30-7 would then do all of the train's syncing.
4. **`status` saying the base is behind the remote** (open question 3): not done here. The note at `new` and `base`, plus the fresher tracking ref feeding the existing nudge, may be enough. A status line is a seed of its own if you want one.
5. **The read-only readings** (open question 4): `preflight`'s cases and `land-check`'s probe run from a fresh checkout of the local base tip. With this change, that tip is as fresh as the last `new` or `base`. I left them as they are rather than add a fetch to a read-only reading.

**Where my design departs from the intent's wording:**
- **`new` prints lines, not JSON.** The intent says the note goes in "the command's JSON", but `new` prints text and has no JSON. It gets one line (R14).
- **`new` without `--worktree` doesn't pull.** That form branches from nothing, so nothing in it starts from the base (R8).
- **The guard covers more than `scripts/`.** The intent says `scripts/`; the guard covers everything autopilot watches, so that the autopilot constraint holds (R12).
- **The notes and the intent don't conflict.** Every decision in the notes is taken: the stage pull is R1–R3, offline carrying on with a note is R5 and R9, the shape of the step is the Design, the eleventh write is R20, and the own-repo hold is R12. One correction: the notes' line numbers are a few lines off (`_read_base()` is at `closing.py:2392`, `_move_base()` at `:3120`).

**Not taken:**
- **Autopilot doesn't report the pull.** Its `new` gets the pull and the guard, but its report doesn't carry the line, because the intent names only `fresh`, `open-seed` and a train's bring-up.
- **No nits.** The prompt offered none, and the intent names none, so there is no `Nits taken in:` line.

**Unread:** I couldn't read `.sdlc/reports/hybrid-landing-2026-12-30/research.json`, the research findings the notes cite. It is about 140k tokens and searching it found nothing.
