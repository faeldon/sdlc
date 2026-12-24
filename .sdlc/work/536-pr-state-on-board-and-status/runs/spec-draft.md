---
id: 536
slug: pr-state-on-board-and-status
kind: spec
created: 2026-12-22
updated: 2026-12-22
---

# 536 — The board and status show each pull request as GitHub has it, and teammates' open ones · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none

"A proposed change" is a shipped change here with an entry in `PROPOSALS`. "A reading" is what the
tracker answered about a pull request, and when. "On" means `[git] land = "pr"` with a tracker that
reads pull requests. New tests go in `tests/test_pr_reading.py`, on `tests/test_pull_request.py`'s
helpers and the fake `gh`, unless a requirement names another file.

**What a proposed change's line says**

R1. `status`'s line and the board card give GitHub's state, the step and the link. One parametrized
test sets each state on the fake `gh` and reads both places. It fails if the words differ between
them or the link is missing. The rows, for change 001:

| GitHub says | The line |
|---|---|
| open, no review | `in review: /sdlc:close 001 once it has merged` |
| approved twice, checks passing | `approved by 2, checks passing: /sdlc:close 001 once it has merged` |
| one approval, more required | `in review, approved by 1 so far: …` |
| checks running | `in review, checks running: …` |
| changes requested | `changes requested: make them, then /sdlc:ship 001 and /sdlc:close 001` |
| checks failing | `in review, checks failing: fix them, then /sdlc:ship 001 and /sdlc:close 001` |
| conflicting | `in review, conflicts with its base: /sdlc:ship 001, then /sdlc:close 001` |
| behind | `in review, behind its base: /sdlc:close 001 brings it up to date` |
| auto-merge off, approved, checks passing | `…: Rebase and merge on GitHub, then /sdlc:close 001` |
| merged | `merged: /sdlc:close 001 finishes it` |
| closed | today's words for a closed one |

R2. With several of these at once, the line lists every fact and names one step. The first that
applies wins: conflict, changes requested, checks failing, behind, auto-merge off, wait. A
`portable` test of the pure function covers each pair.

R3. What only close knows still shows. A record with no pull request number, with `problem: shape`
or with `problem: conflict` keeps today's words whatever the reading says. A `portable` test has a
row for each.

**How often GitHub is asked**

R4. Two `status` runs within `PR_EVERY` make one `gh pr view` per proposed change. A third run makes
another only once the reading is `PR_EVERY` old, is dated in the future, or close has pushed a new
commit to the branch. The test counts the fake's calls.

R5. A reading that failed counts as one. After a failure, a raise or a timeout, the line is close's
own words plus `(GitHub couldn't be read: <why>)`, on one line. `status` exits 0, the board answers
200, and neither asks again within `PR_EVERY`. The test has a row for each failure, for `gh` missing
and for a cache file that won't parse.

R6. All the pull request reads of one `status` run share `PR_TIMEOUT` seconds. With three proposed
changes and a hanging `gh`, `status` returns within that limit plus a margin the test sets. The ones
it didn't reach keep close's words, marked `(not read yet)`, and are read first next time.

R7. Close's record stays close's. The test compares `sdlc-proposals.json` byte for byte across a
`status` run and a board poll. It also fails if `scripts/closing.py` names the new module or its
cache. A cached reading older than close's own last reading isn't shown, and costs no extra call.

**The board**

R8. A poll never waits for GitHub. With a hanging `gh`, `/state.json` answers at once with close's
words. Once the reading is in, a later poll shows it. The test holds the fake open while it polls.

R9. Twenty polls, some at the same time, make at most one `gh pr view` per proposed change and one
listing within `PR_EVERY`. When `status` has cached a newer reading, the board uses it and asks
nothing.

R10. The board still writes nothing. After a refresh, the git common dir's file list and contents,
the checkouts and `.sdlc/reports/` are as they were. `test_the_board_writes_nothing` passes unedited.

R11. A reading moves no card. A proposed change stays under Landing in each of R1's states, and its
`needs` and `column` equal those computed with no reading.

**Teammates' pull requests**

R12. The GitHub tracker lists the repo's open pull requests into the base branch in one call, each
in `proposal()`'s shape plus its `branch` and `title`. The test fails if a fork's, a closed one or
one into another branch is listed, or if a listing cut at its limit doesn't say so.

R13. A listed pull request is shown when its branch is a change's name (`DIR_RE`), no folder for it
is in `change_dirs()`, and the base holds no `Close` or `Drop` commit for it. The test has a row for
each way out, and one shown whose branch tip is a `Close` commit, where the folder is gone.

R14. `status` shows each in `■ On the remote`, one line per branch, as `012-sort-drafts  approved by
1, checks passing → sdlc.py checkout 012  <link>`. A branch 535's rule already lists gains the state
and link and isn't listed twice. One not fetched here is listed too. 535's own tests of the section
pass unedited.

R15. `/state.json` gives them as `remote_changes`, each `{change, title, said, url, command}`. The
page draws each as a card in a section of its own under the flow, `On the remote`, which is absent
when there is nothing to say. The page test checks the title, state, link and copyable command.

R16. They count as nobody's open work here. With one shown, `changes`, the header's open count,
every column's count, `N in flow` and `status`'s own counts are as they were without it. No call to
`column()` or `needs_of()` receives one.

R17. A title or link holding markup shows as text, and only an `https://` link becomes one. A poll
that changes nothing keeps focus on a link in the section. `tests/test_board.py` gains both, and
`test_the_page_is_self_contained_and_never_parses_data_as_html` passes unedited.

R18. When the listing can't be read, or was cut at its limit, both places say so in that section
with the reason, rather than showing nothing.

**What stays**

R19. With `land` unset or `"local"`, with `archive.target` `none` or `command`, and in `vet` and
`status --json` always, no pull request is read, no cache is written, and the output is
byte for byte today's. One parametrized test.

R20. `tests/test_proposal_lifecycle.py` passes with `PROPOSAL_LIFECYCLE` and its existing cells
unchanged. Each new function that reads a proposal has its row there.

R21. `AGENTS.md` names the new cache among the state writes made with no WAIT.
`test_agents_md_names_every_state_write` is changed to require it, and `four writes`.

R22. A `checks.md` section, *The docs say GitHub is read*, passes only when:
- `docs/REFERENCE.md` no longer says status and the board "never ask GitHub", and names the cache,
  the interval and the listing's limit;
- `AGENTS.md` no longer says they never read the tracker;
- `docs/CONTRIBUTING.md` describes the new method and keys;
- `docs/FEATURES.md`, `skills/status/SKILL.md` and `skills/close/SKILL.md` describe the new lines.

## Design

**What was checked in the code**

- `proposal()` gives approvals, checks, mergeability and auto-merge. It doesn't give changes
  requested or behind, and it has no timeout.
- A proposed change's remote tip is its `Close` commit, which removes the change's folder. The
  plugin puts no label on a pull request. So neither of the intent's two ways to recognise a
  teammate's change works.
- `base_ci()` caches nothing when a tracker raises. The page polls every 2 seconds, so copying that
  here would call a failing `gh` on every poll. Hence R5.
- `sdlc.py checkout` and `remote_changes()` are 535's. Its spec is written, but its code isn't on
  the base branch. This change can't be built before 535 lands.

**The tracker (`scripts/trackers/github.py`)**

- `proposal(ref, timeout=None)` gains three keys: `approved`, `changes_requested` and `behind`. They
  come from GitHub's `reviewDecision`, `latestReviews` and `mergeStateStatus`, in the same call.
  Where the repo requires no review, `reviewDecision` is empty and the reviews decide.
- A timeout or a `gh` that won't start is `unknown` with why. Close passes no timeout, so its calls
  are as they are today.
- `open_proposals(base, limit, timeout)` is one `gh pr list`: `{open, more, why}`. It shares one
  mapping function with `proposal()`, so the two can't disagree. The limit is the newest 100.

**The reading (`scripts/pr_reading.py`, new)**

Loaded by path and bound to `sdlc.py` as `ci_reading.py` is. It holds:

- `PR_CACHE = "sdlc-pull-requests.json"`, in the git common dir. It has one entry per proposed
  change (`number`, `pushed`, `checked`, `reading`) and one for the listing (`base`, `checked`,
  `reading`).
- `PR_EVERY = 300` and `PR_TIMEOUT = 10`, in seconds.
- a loader, a function that reads what is stale within the time limit, least recently read first,
  and a writer. Only `status` calls the writer.

`pushed` is the key because the record knows it before any call, and it changes exactly when close
pushes a new head. A change that is no longer proposed drops out at the next write. Two `status` runs
at once can lose one reading, which costs one more call and nothing else.

**The words**

`proposal_said()` takes an optional `reading`. Without one it is today's function. A small pure
function beside it turns a reading into its facts, and both the proposed change's line and a
teammate's card use it. A teammate's line has the facts and the checkout command, never a
`/sdlc:close` step.

"Behind" is said when GitHub says the branch must be updated before it can merge, or when this
checkout can count it as today, and then with the number. A repo that doesn't require up-to-date
branches merges such a change anyway, so GitHub doesn't report it.

**`status`**

It reads after the CI reading, only where `land` is `"pr"`, then passes each reading to
`proposal_said()`. The `■ On the remote` section joins 535's branches and the listing by branch name.

**The board**

- It takes the newer of the cache file and its own memory for each entry. When both are stale it
  starts one background thread to read, and answers the poll with what it holds.
- The result stays in memory, as `typical_times()` keeps its table. A reload of the board's code
  starts that memory again, from the cache file.
- `status` can't see the board's memory. With both in use, GitHub is asked at most twice per
  interval: once by each.
- The `On the remote` section is its own element, redrawn only when its content changes, as the
  autopilot band is.

**Skills**

`skills/status/SKILL.md` says that a line ending `once it has merged` is a wait and goes after every
other step, that any other proposal line's step is the person's, and that `■ On the remote` is
information, never a step. `skills/close/SKILL.md` stops saying that only close learns of a merge.

**Tests that change**

- `test_status_and_the_board_say_what_a_proposed_change_waits_on` asserts that no pull request is
  read, which this change ends. It keeps its rows, run with an unreadable tracker.
- `tests/conftest.py`'s fake `gh` learns the listing, the new fields and a slow `pr` call.
- The module lists in `tests/test_modules.py`, `test_sdlc.py`, `test_windows.py` and
  `test_work_folder.py` gain the new file.

**Boundaries**

- **Always:** say when a reading is unknown; keep close's words when it is.
- **Ask first:** a new config key, a proposal that moves to Needs you, any write by the board.
- **Never:** write `PROPOSALS`; fetch, check out, merge, approve or comment; count a teammate's
  change as open work here.

## Contracts touched

**Two written rules change. Approving this spec approves both.**

- **`status` and the board read the proposal record "alone, never the tracker"** (AGENTS.md,
  *Landing through a pull request*). They now also read the tracker, at most once per interval. The
  record stays the only source of what close did.
- **The board makes no network call.** It is said only in `board.py`'s `_issue_base()` docstring,
  but it is true today. The board now calls the tracker in the background. It still writes nothing,
  serves `127.0.0.1` alone, and stays out of `READ_ONLY` and `ALLOW_RULES`.

The rest hold:

- **Writes with no WAIT.** `PR_CACHE` becomes the fourth state write of this kind (R21). It decides
  nothing and dirties no checkout. The comment on `READ_ONLY` names it, since `status` stays there.
- **Core never calls `gh`.** Both reads are the tracker's. A tracker without the methods shows
  nothing new.
- **Close decides from its own reading.** R7 pins it.
- **`column()` and `needs_of()` see only changes.** R11 and R16 pin it.
- **Nothing names a host's paths.** `<why>` is one cut line of the tracker's own words. Titles and
  links come from the host's own pull requests and reach only its own terminal and page.
- **`AGENTS.md` stays a map.** Its blocks are capped at 30 lines, and *Updates* is near that, so its
  detail goes in the module's docstring.
- **`[review] sensitive`.** `scripts/trackers/` is on the list, so ship reviews this in depth.
- **Windows.** The new module follows the rules `tests/test_windows.py` checks, and the pure
  functions' tests are `portable`.

## Alternatives rejected

- **Reading GitHub on every `status`, with no cache** (the subtraction). It puts a network call on
  every read, and on every 2-second poll of the board.
- **The board only reading what `status` cached.** It needs no thread and no network call. But a
  board left open would show an old state until somebody ran `status`, which is the trip the intent
  wants to remove.
- **The board writing the cache.** One reading would serve both, but it breaks "the board writes
  nothing".
- **Taking a proposed change's state from the listing.** It would save calls, but a merged or closed
  pull request isn't in it, and on a busy repo one slow listing would hide the person's own state.
- **Finding a teammate's change by its folder.** The `Close` commit has removed it, and looking one
  commit back needs a fetch or a call per branch. `checkout` checks the branch and refuses a wrong
  one with the reason.
- **Labelling the plugin's pull requests.** It is a new write on GitHub, and misses the ones already
  open.
- **A section of its own in `status`.** One branch would then appear twice, with two rules for what
  is on the remote.
- **Teammates' cards inside Landing.** They would add to the column's count and to `N in flow`.
- **Moving a red or refused proposal to Needs you.** It changes `column()`'s rule, which the intent
  doesn't ask for.
- **A config key for the interval.** No host has needed one for CI, and adding it later breaks
  nothing.
- **Putting this in `ci_reading.py`.** That module's contract is the base branch's CI alone.

## Verification

- `uv run --group dev pytest tests/test_pr_reading.py -q`: every test passes.
- `uv run --group dev pytest tests/test_board.py tests/test_pull_request.py
  tests/test_proposal_lifecycle.py tests/test_base_ci.py tests/test_modules.py
  tests/test_skills.py tests/test_feature_map.py -q`: passes, with only the edits the Design names.
- `uv run --group dev pytest -q -m portable`: the wording and page tests are in the run.
- `./check.sh`: green in full.
- `sdlc.py accept NNN`: the docs section passes.

For the person, never a requirement's check:

- On a real repo with `land = "pr"`, open the board on a proposed change. Approve it, turn a check
  red, and merge it. The card should follow within about five minutes each time.
- On the same repo, check that GitHub reports `behind` where the base branch requires up-to-date
  branches. The fake `gh` can't prove GitHub's own answer.
- `sdlc.py run-cases` for the status and close skills, a paid run.

