DECISION: READY

**Why:** All 15 requirements have a test that would fail without them, or a `checks.md` check. The round-1 gate is green (7115 passed). All seven reviewers returned PASS with no CHANGE, and what they raised is minor. The two by-hand checks are the person's at landing, and no test the repo could run stands in for either.

**Open items**
- None. Five nits (F1–F5) are filed as minor findings.

**Decisions to confirm**
- None. `decisions.md` has no open lines.

**For the person at ship**
- Look first at `scripts/closing.py`: `deploy_outcome()` and `_step_deploy()`.
  - Several trailing `SDLC-OWED:` lines now each mean one step, in order. Before, the last one alone was read. The spec's Contracts touched names this change of meaning and says no documented host relies on the old reading.
  - This is the one change in what a host already has that someone could notice.
- Then look at `scripts/board.html`: `deployCard()`, `openDeploy()` and `deployView()`. A raw tail line is host output, and it is built with `h()` and `textContent`.
- Core now reads one more of the factory's files, the train state, through `sdlc.py: _train_order()` and `factory_records.train_order()`. A test pins that copy to `read_train()`.
- By hand, as the maintainer:
  - Open `sdlc.py board` on a repo whose `sdlc-deploy.json` holds an owed entry with three steps, a failed one and a pending one. Check the three cards' wording, the drawer's copy buttons, and the "cleared" message after `sdlc.py deployed <NNN>`. Check `/sdlc-factory:land` while a train is stopped on the change.
  - In a host with a real `land_deploy` that prints several `SDLC-OWED:` lines, confirm close's report, `status` and the train's stop list them in the same order.
- Published interfaces touched: none beyond what the approved spec's Contracts touched names. It names the `SDLC-OWED:` marker meaning and the record's new keys.

- IMPACT: minor — a host's deploy can now print several `SDLC-OWED:` lines as ordered steps. The board gets a deploy drawer with copy buttons, and the record keeps the deploy command, exit and output tail. A one-marker deploy reads as before.

**Each undone item's disposition:** `notes.md` doesn't exist, so there are no unticked items.

**How to recover:** the prompt names no irreversible paths.
