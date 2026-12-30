
**Open questions resolved**

- **How `--check` reads the remote without fetching or moving anything:** `ls-remote` of `refs/heads/<base>` through `_ask_remote()`, bounded by `PULL_BASE_TIMEOUT`. This is the read `_remote_tip()` (closing.py, used by `_close_pr()`'s `--check`) and `_base_line()` already make. When the remote's tip isn't in this clone, `--check` can't tell behind from diverged, and says `behind` with `commits` null. For close that is already a refusal, since the branch can't hold a commit the clone lacks (R10).
- **`RUNNING_CODE` at a landing:** a refusal, with the hand command. In this repo read in place, `pull_base()` returns `left` with `git -C <main> merge --ff-only <remote>/<base>`. A local base left behind the remote's would land, then the push would fail and the base diverge, which is the exact failure this change removes. So every `left` refuses with its `why` and `command` (R7). From `pull_base()`, closing.py.
- **The factory train under `land = "local"`:** correct with no factory change. The train's close pulls and refuses as behind. `landing._close_here()` (plugins/factory/scripts/landing.py) then reads the base's tip rather than close's words, sees it differ from `state["expected"]`, and follows it through `_train_moved()`, or `_train_followed()` for a move of the register alone. R16 pins this. Whether `train --begin` should also pull under `local`, to gate the train on the tip it lands on and save a re-stack, is **left for you** as a factory change. I couldn't find change 683 in this checkout to see how it does this for `land = "pr"`.
- **Where the call goes** (the notes' "Still open"): in `_close_refusals()` rather than `_close_here()`, because the facts that rule a reading out are settled there (rerun, drop, an earlier refusal). For release, it goes before `_release_plan()`, so nothing is edited before it. Reordering close's steps is under Alternatives rejected.

**Left for you**

- **An unreadable remote: the intent and the notes disagree here.** The notes record your decision that "a landing is the one stage that refuses when it can't sync". The intent leaves it open, recommending a refusal only when the landing would push, and the spec takes that recommendation (R8). Why: the suite's hosts set `push = []` with an unreachable GitHub URL (tests/test_adoption.py, tests/test_archive.py, the `666 R6` test in tests/test_land.py). Under the broader rule every one of those closes would refuse, and so would any real host that chose not to push at close and is offline. Taking your rule instead means changing R8 to "refuses whenever unreadable", and moving each of those fixtures to an `insteadOf` URL that resolves to a local bare repo.
- **A release whose base is behind:** the spec has the release pull and stop, with a pull-only question in the skill (R12, R17). The other options are refusing with a hand `git pull --ff-only`, which goes against "no hand git", or pulling and carrying on with a new plan, which releases something the yes didn't see.
- **Close's question when the base moves:** the clause `bring <base> up to <remote>'s first, then` appears only when `behind` meets a branch that already holds the remote's tip, which is rare. The commits it brings in are inside the change's own range, so the commit `main` moves to is unchanged. Say if you'd rather the question always name the reading.

**Other notes**

- **Not in the intent's list:** `tests/test_release_pull_request.py::test_a_local_release_is_as_it_was` and `tests/test_push.py::test_a_refused_push_never_fails_the_close` both pin today's behaviour and change on purpose here (R15).
- **Design notes, accounted for:**
  - "Every stage syncs; a landing refuses when it can't" becomes R3–R12, narrowed for an unreadable remote as above.
  - The "Looked up" facts were checked in the code: `_step_merge()` merges with no fetch, `_step_push()` runs after the worktree and branch are gone, and `push_failed` is never undone. The `test_pull_request.py` pin is R15.
  - "Where the call goes" is resolved above.
- **Partly read:** `.sdlc/reports/hybrid-landing-2026-12-30/research.json`, which the notes cite, is one JSON line of about 140k tokens. I only searched it; I checked the notes' summary of it against the code instead.
- **Nits:** the prompt offered no open nits on these paths, and the intent names none, so the spec has no `Nits taken in:` line.
