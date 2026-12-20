DECISION: READY

**Why:** All eight requirements are built. The code, test, docs and behaviour reviewers all returned PASS in round 1, and the round gate (`./check.sh --round`) is green. The change only removes things. `older_deploy()`, its test and its `[[shim]]` entry are gone, and `closing.py` is untouched. New regression tests pin the general rule that a deploy-record state no reader knows is read as written. Nothing in the reviews suggests the spec was wrong.

**Open items:**
- None. The two NITs below are optional and not carried over.
  - test reviewer: R6's `old` case uses only `OWED`, not `PENDING`.
  - docs reviewer: the REFERENCE.md claim that "the board shows it among what needs you" is checked only for `status`.

**Decisions to confirm:** `decisions.md` does not exist, so there are no blocking decisions and no open defaults.

**What the person should see at the landing:**
- SHOWN: The reviewers ran no `checks.md` section. They only read it and ran its grep parts. The builder's evidence shows both sections passing, and the gate is green. This is information only.
- SHOWN: After this lands, a host that went straight from 2.0.0 to this build with an owed deploy open will see that entry as written. It sits under Needs you, and `sdlc.py deployed <NNN>` removes it. Close never runs it and it still blocks other closes. No released version ever carried the shim, so this is the spec's intended outcome.

**A check only the person runs:**
- PERSON: After landing, run `/sdlc:release` from the main checkout. `sdlc.py release --check --version 2.1.0` should list no refusal starting `shim older-deploy-record is due by`.

**For the person at ship:**
- Look first at the `older_deploy()` removal in `scripts/sdlc.py`. Check that `deploy_record()` still returns `{}` for an unreadable or non-object file and keeps only `str` keys with `dict` values. Then check the one-sentence change in `docs/REFERENCE.md` at about line 186 and the emptied `.sdlc/deprecations.toml`.
- This change touches no published interface that needs the person's approval.

- IMPACT: none — no released version carried the shim, so nobody holding a previous release has anything to do differently. The only visible effect is on a host that updated straight from 2.0.0 with an owed deploy open, and that is the generic read-as-written path.

**Undone items:** `notes.md` does not exist, so there are no unticked `- [ ]` items to dispose of.
