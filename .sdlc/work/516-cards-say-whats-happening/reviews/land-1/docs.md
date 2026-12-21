VERDICT: PASS

I found no doc that this diff makes false, and nothing a reader needs that is missing.

## Notes
- NIT: docs/REFERENCE.md:1143: the collapsed card's pill is described as "its live step, else its first badge"; a running patch round's `patching · <step>` now takes that place first, which "live step" covers only loosely {docs S low}
- NIT: docs/REFERENCE.md:1204: "its drawer adds a table of the rounds" now follows the `P<k>` row text, but the drawer's table still lists only `B` and `L` rounds; naming them would avoid expecting `P` rows there {docs S low}

**Done well:**
- **Handover deploys:** REFERENCE's account of `land_deploy_handover` matches the code. That covers the 2 to 125 range and the warning, the base-config read, the `waiting` record and `person_command`, and the `status` and board wording. The factory README's train and autopilot stops match too, since both stop on any deploy state other than `done`.
- **Patch round on the card:** REFERENCE's account of the `P<k>` rows, the `→ now: patching` line, the "builds" line and the put-back next step matches `board.py` and `board.html` after the rebase.
- **AGENTS.md:** it now says the handover line is the one thing close reads from a deploy's output.

The landing's one conflict was in `tests/test_board.py` and touches no doc. The two nits filed in the earlier round (F6 and F7, both disposed `minor`) are not raised again.

**Read:**
- **Change records:** `build/land-1.md`, the earlier docs review, `decisions.md` and `findings.md`. I saw only the opening of `intent.md`, and did not read `spec.md` or `plan.md`.
- **Diff:** AGENTS.md, `docs/`, `plugins/factory/`, `scripts/`, `skills/` and `.sdlc/setup.json`; not the tests.
- **Docs:** AGENTS.md from the session context, and targeted greps and sections of `docs/REFERENCE.md`, `docs/CONTRIBUTING.md` and README.md, not each file end to end.
- **Commands:** `git diff`, `git status`, `grep` and `sed` only; I did not run the gate or any tests.
