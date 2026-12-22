# Decisions

- [x] D1 (builder round 1, default): Clear the previous change's row when a deploy's drawer opens, though the intent says only one id changes? Going ahead with the fix unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: fix it here — one line and one test, and the reopened drawer is right; slightly wider than the intent
  - OPTION: file it as a bug — keeps this change to one id; the drawer shows another change's row until that lands
  - WHY: the throw was hiding it, so fixing the id alone would expose it to the person
  - REASON: scope
- [x] D2 (approver round 1, look): `scripts/board.html: render()` calling `paintDeploy()` (line 1637) — the UX review found that any board data change rebuilds an open deploy view, so keyboard focus on a copy button or a text selection can be lost. Fix it, file it or accept it. → decided: accepted as built
  - RISK: low: while other runs are moving, someone copying the deploy's command or output may have to select it again.
- [x] D3 (approver round 1, look): `scripts/board.html: #d-pane` (line 527) — screen readers hear it as "File contents" even when it shows a deploy. Fix it, file it or accept it. → decided: accepted as built
  - RISK: low: a screen reader user is told the wrong thing about the pane.
- [x] D4 (approver round 1, look): `scripts/board.html: openDeploy()` (line 1923) — it doesn't reset the pane's scroll position, so a deploy view may open partway down after a long file. The reviewer read this from the code and didn't confirm it in a browser. → decided: accepted as built
  - RISK: low: the top of the deploy view may be out of sight until you scroll up.
