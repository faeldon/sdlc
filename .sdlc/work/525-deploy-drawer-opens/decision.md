DECISION: ESCALATE

**Why:** All five round 1 reviewers passed. The deploy drawer's fix is built and tested, and the round-scope gate is green. D1 is a scope default, so only you can confirm it, and the UX review left three minor findings that are recorded nowhere else.

**Open items**
- No unresolved CHANGE from any reviewer.
- There are three minor UX findings, each listed as a look below.

**Decisions to confirm**
- ESCALATED: D1: it widens the change beyond the intent's single id fix (`openDeploy()` also clears `d-row`), and a scope call is yours. I recommend keeping the fix. Without it, a deploy drawer shows the previous change's row, and `test_a_deploys_drawer_keeps_nothing_of_the_change_before_it` covers it.

**Other reasons to escalate**
- ESCALATED: look: `scripts/board.html: render()` calling `paintDeploy()` (line 1637) — the UX review found that any board data change rebuilds an open deploy view, so keyboard focus on a copy button or a text selection can be lost. Fix it, file it or accept it.
  - RISK: low: while other runs are moving, someone copying the deploy's command or output may have to select it again.
- ESCALATED: look: `scripts/board.html: #d-pane` (line 527) — screen readers hear it as "File contents" even when it shows a deploy. Fix it, file it or accept it.
  - RISK: low: a screen reader user is told the wrong thing about the pane.
- ESCALATED: look: `scripts/board.html: openDeploy()` (line 1923) — it doesn't reset the pane's scroll position, so a deploy view may open partway down after a long file. The reviewer read this from the code and didn't confirm it in a browser.
  - RISK: low: the top of the deploy view may be out of sight until you scroll up.

**What you should see at the landing**
- SHOWN: the gate ran `./check.sh --round` only — the landing's gate runs the full suite.
- SHOWN: `tests/test_board_browser.py` wasn't run, and the behaviour reviewer expects it would likely skip on this machine — it drove a stopped deploy in installed Chrome instead.
- SHOWN: a waiting deploy wasn't tried in a browser — it goes through the same `paintDeploy()` write as the stopped one.
- SHOWN: neither screenshot has a deploy card or an open drawer — the drawer's appearance was judged from the source.

**For the person at ship**
- Look first at `paintDeploy()` and `openDeploy()` in `scripts/board.html`.
- Then check the removed `xfail` mark and the two new tests in `tests/test_board.py`.
- The `said` line is still added as text, and `board.py` and `/state.json` are unchanged.
- The change touches no published interface that needs approval.

- IMPACT: patch — clicking a deploy card opens its drawer again, and nobody has to do anything differently.
