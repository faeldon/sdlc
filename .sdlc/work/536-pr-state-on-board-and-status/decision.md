DECISION: READY

**Why**

Round 2 is all `VERDICT: PASS`, the one change kept from round 1 (the five-minute limit's wording in `docs/REFERENCE.md`) is made, and the gate passed on `./check.sh --round`. By the builder's and reviewers' account, R1–R21 have tests and R22 has its `checks.md` section. The build follows your direction (R1) and D1: R13–R18 are built on 535's code, and the two written rules that change are the ones the approved spec's *Contracts touched* names.

**Open items**

None. There is no unresolved CHANGE and no `notes.md`, so there is nothing to dispose of.

**Decisions to confirm**

None. D1 is decided, and D2 is a note that asks nothing.

**What the person should see at the landing**

- SHOWN: `status` now makes one GitHub list call every five minutes in PR mode, even when nothing is proposed here — a teammate's pull request may be open, so this is a network call you might not expect.
- SHOWN: with `status` and a running board both in use, GitHub can be asked twice in five minutes, once by each — the board keeps its reading in memory and writes nothing.
- SHOWN: the board says `(not read yet)` until its first reading is in, and `/state.json` gains `remote_note` beside `remote_changes` — the spec names neither, and `plan.md` explains both.
- SHOWN: the new `On the remote` section was never seen rendered — neither screenshot reaches it, so phone width and dark theme are judged from the code alone.
- SHOWN: `tests/test_release_pull_request.py` now lets `status` make the one listing call — the builder checked that it still fails if `status` looks up the release's own pull request.

**Checks only a person runs**

- PERSON: on a real repo with `land = "pr"`, open the board on a proposed change, then approve it, turn a check red and merge it; the card should follow within about five minutes each time — you.
- PERSON: on a repo whose base branch requires up-to-date branches, check that GitHub reports `behind` — you.
- PERSON: `sdlc.py run-cases` for the status and close skills, a paid run — you.
- PERSON: look at the board's `On the remote` section in a real browser, at phone width and in the dark theme — you.

**For the person at ship**

- Look first at `scripts/pr_reading.py`, `remote_proposals()` and the proposal words in `scripts/sdlc.py`, and `open_proposals()` in `scripts/trackers/github.py`, which is on a sensitive path.
- You approved these in the spec's *Contracts touched*:
  - `status` and the board now read the tracker, not only the proposal record.
  - The board now makes a background network call.
  - The new cache is a fourth state write with no WAIT.
- Two small robustness findings are recorded in `findings.md` as minor:
  - F2: control characters in a tracker's error text reach the terminal.
  - F3: a listing holding a non-dict row makes `status` and the board raise. The GitHub tracker can't produce such a row, so it takes a hand-damaged cache. The reading is replaced once it is five minutes old, so I did not treat it as a stop.
- The branch had conflicts when brought onto `main`, listed in `conflicts.md`: `AGENTS.md`, two docs, `github.py` and three tests.

- IMPACT: minor — with `land = "pr"`, `status` and the board now show what GitHub says of each pull request, and teammates' open ones; nothing changes with `land = "local"`.
