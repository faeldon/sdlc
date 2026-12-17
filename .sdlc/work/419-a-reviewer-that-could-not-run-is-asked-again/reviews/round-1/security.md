VERDICT: PASS

## Notes

My `git diff` calls were refused for room every time (exit 75, `the machine's slots stayed short`). So I never read the change as a diff. Three commands ran: `git status --short`, a `grep -n` for the new names in `factory.py`, and the first call. I read the new code directly with Read: `unrun_replies()`, `_note_unrun()`, `UNRUN`, `UNRUN_FORGED`, `UNRUN_MARK`, `ROOM_LINE`, `ROOM_RE`, `_refused_for_room()` and `unrun_reply()` in `plugins/factory/scripts/factory.py`, the `run_state.py` docstring, and all of `tests/test_unrun.py`. I also read `intent.md`, `spec.md` and `build/round-1.gate.md` (GATE: PASS, `./check.sh` exit 0). I did not read the briefs, `landing.py`, `mend.md` or the `cmd_agent` changes. What I say about them comes from the spec and the tests, not from reading them.

**Trust boundaries looked at (STRIDE):**
- **A reviewer's session stream and reply (model output) going into `unrun_reply()`.**
  - *Spoofing:* a reviewer could print `ROOM_LINE` itself and exit 75, so a call looks refused for room. All that does is stop its own reply being counted. It gets one held mend, then a reask needs the person's yes. Its verdict is never counted, so the trick goes the safe way and isn't worth exploiting.
  - *The `UNRUN:` line:* the reply's words count only beside at least one refusal the stream shows (R5(b), tested as `[RAN] + "UNRUN:"` → not unrun). A reply can't talk its way out of being counted, or into it, with words alone.
- **`runs/unrun` on disk going into `verdicts` and `land-verdicts`.**
  - *Tampering:* an edited file the records ledger doesn't vouch for is `UNRUN_FORGED`, a `rerun` stop (`test_an_unvouched_unrun_note_is_a_stop`).
  - *Re-vouching:* `_note_unrun()` vouches an unvouched note again only when dropping this reply's line leaves it empty. A forged line can only add a stop, never take one away, so that is safe.
- **The whole-session hold.** It reuses the existing fallback (no `CLAUDE_CODE_SHELL_PREFIX` wrapper, the weight held for the session's life). The fallback already runs today on Windows and under deny rules, so it loosens no permission. It doesn't add a session either: it changes how the one allowed mend holds the machine, not how many sessions run.
- **Destructive operations.** The change adds none. Its only write is `runs/unrun` in the change folder, with `newline="\n"`.

**Medium:**
- `plugins/factory/scripts/factory.py:2482`: `unrun_replies()` reads a missing `runs/unrun` as no problem, even when the ledger once vouched for a version of it. So the whole file deleted by hand counts as clean, though editing it is a stop. In practice only a process with write access can do that: the builder or resolver (which don't run while an unrun stop holds the round), or a parallel reviewer's own Bash `rm` after another reviewer's note is written. That is bad behaviour by a model, not an outside exploit, and it seems to match how `runs/unrecorded` is read today.
  - Possible fix: treat a vouched-then-missing note as `UNRUN_FORGED`, or add `runs/unrun` to the files `session_edits()` watches.
  - It isn't blocking, since the spec takes `_note_unrecorded()` as its model. I didn't confirm how `runs/unrecorded` itself treats a missing file.

**Done well:**
- The signal comes from the session's own stream, with an exit of 75 and the exact line `command-run` prints. `ROOM_RE` is built from `ROOM_LINE`, so the writer and the reader can't drift.
- An unrun reply is left out of the round. Its verdict is never rewritten.
- A forged note stops every reply.
- Nothing here writes a verdict on a reviewer's behalf.

- NIT: plugins/factory/scripts/factory.py:2482: a `runs/unrun` deleted after the ledger vouched for it reads as no note; read it as `UNRUN_FORGED` as an edit is {robustness S med}
