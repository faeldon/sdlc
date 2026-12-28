VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:16089: `record_ui_left_out()` reads the round's existing `build/round-<N>.left-out.md` without checking that the ledger vouches for it, keeps its other lines, and then vouches the merged text. This is the exact problem `_unvouched_refusal()` was written to prevent ("a genuine attempt written after a forged one would vouch for both"). `left_out_of()`, `_judge_rounds()` and `run_state.loop_state()` then drop every role the record names from the expected reviewers, and they don't limit it to `UI_REVIEWERS`. So a builder can write `LEFT-OUT: code: x`, `LEFT-OUT: security: x` and `LEFT-OUT: behaviour: x` into that file during its round. Once a UI review is left out legitimately, those lines get vouched and the round reads complete without those reviewers. I reproduced this with a scratch test outside the repo: `missing` went from `[code, security, test, behaviour, ui, ux, docs]` to `[test, ux, docs]`, and the record read as vouched. Fix: call `_unvouched_refusal()` on the existing file first, as `record_session_start()`'s callers do, and refuse or drop an unvouched record rather than merge it. Have `left_out_of()`, or both callers, keep only roles in `UI_REVIEWERS`. Add a test where a forged line for a non-UI role, written before a real left-out, stays unvouched and leaves that role expected.
- CHANGE: plugins/factory/scripts/factory.py:16063: `shots_left_out()` decides to skip a review using files the builder can write and nothing vouches. Those are the base set under `.sdlc/reports/shots/<change>/base/` and the round's own set, which `shots()` reuses without reshooting whenever a `shots.json` with `problem: null` and the PNGs are already there. Both sit in the worktree the builder writes to with `Write` and `Bash`, and git ignores them. A builder that copies the base PNGs into `round-<N>/ui/` and adds a `{"problem": null}` `shots.json` gets the ui review left out, with the script's own vouched record, even when the page really changed. I reproduced this with the real shooter set to produce different bytes, and `left_out` was still emitted. Before this change, a reused set only changed what a reviewer looked at. Now it removes the review, which breaks the spec's contract that "a builder can't write one to skip a review". Fix: when shooting the base set, record each PNG's sha256 in a vouched record in the change folder (for example `build/base-shots.md`). Leave a review out only when `shots()` actually shot the round's set in this call, not reused it, and every round hash equals the vouched base hash. Add a test for each forgery.
- DECISION: [default: policy] Should a patch round that a sensitive path makes due still get a security read? As written, R5 gives a due round only the roles that raised what it builds. R6 and R7 give a train round that fixes a red gate no reviewer at all, even when it edits a `[review] sensitive` path. Those rounds run after the landing's yes, so builder code on a sensitive path can land with only the gate behind it. Assuming yes: add `security`, when it is in the panel, to any due round that touches a sensitive path.
  - OPTION: yes, add security on a sensitive path — keeps `[review] sensitive`'s promise for code written after the yes; costs one session on the rare sensitive patch
  - OPTION: no, as the spec has it — cheapest, and the records show 0 kept in 41; a sensitive path's patch is then judged by the gate alone
  - OPTION: the full panel on a sensitive path, the raised roles otherwise — closest to today on the risky case; costs the most there
  - WHY: `[review] sensitive` exists so that risky paths are never judged by the gate alone, and the patch-round records don't measure what sensitive paths would catch

## Notes

**Trust boundaries:** the builder's session, which writes the worktree and runs commands, and the records the script then reads as verdicts. Spoofing and tampering are the threats that matter here: a builder forging records to skip reviews. Both CHANGE findings are tampering cases. The other records this change reads are protected:
- The landing trim's gate state comes from `_land_gate_state()`, which is vouched.
- Train gate entries live in the shared git common dir.
- `land-*.gate.md` is written only at landing, and a resolved conflict brings back the full panel.
- The reviewer replies the trim reads were already trusted for the round's verdict before this change, so the trim adds no new forgery surface.

**Medium:**
- `left_out_of()` should accept only `UI_REVIEWERS` roles even from a vouched record. This is defence in depth on top of the first CHANGE.
- `.sdlc/reports/.../base/serve.log` holds the host server's output in an ignored folder, the same as round shots today. Nothing new is exposed.

**Done well:**
- Every trim errs towards running the review when a record is missing or unreadable.
- A resolved conflict still brings back the full panel.
- The R4 landing line is shown, never a risk signal, so `by=auto` reads the same signals as before.
- The board shows the new labels through `label`/`title` data, so there is no new HTML injection path.
- Patch rounds still require a vouched green gate before R7's no-review `done`.

**What I checked and ran:**
- Read `intent.md`, `spec.md` and the diffs of `factory.py`, `landing.py`, `patch_round.py`, `run_state.py`, `board.py` and `run_records.py`.
- The gate record `build/round-1.gate.md` shows PASS (`./check.sh`, exit 0).
- No `decisions.md` exists for the change.
- Reproduced both CHANGE findings with two throwaway pytest files in `/tmp`, built on `tests/test_factory_ui.py`'s helpers and run one at a time in the foreground. I deleted them afterwards and wrote nothing in the repo.
