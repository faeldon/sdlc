
**Resolved**

- **When is the attempt written?** At neither moment the intent names. `snapshot`, which already runs after every builder report, writes it. The attempt must name the build's hash, which doesn't exist when the check passes (`build_hash()`), and `verdicts`' reading writes nothing (`run_state.py`).
- **Does a failed `check` count as a red attempt?** No. The intent's Outcome says it counts for nothing. The script still records it, so an older pass on the same tree can't be used after it.
- **Does a whole `check` satisfy a `round_check` round?** Yes, as the Outcome says. The attempt is recorded as a full one, so a lone change's landing can reuse it without running `land_rest`.

**For you to decide**

1. **May a landing stand on a gate that came from a builder's check?** The spec says yes, following the intent's "the landing still reuses or runs gates as today".
   - **Yes:** a change landing alone can land with no run of `check` outside the builder's session. A variable the builder set by accident could have narrowed that run.
   - **No:** such a change runs the full check once at landing, which gives back part of the saving. It also needs an edit to `train.py`, one of your `[review] sensitive` files.
   - I'd keep yes for ordinary changes. Choose no if you want every landing to rest on a run outside an agent's session.
2. **Is it right that an edit to `plan.md` or `notes.md` after the check voids it?** I read "any path git sees" strictly. The only exceptions are `build/`, `runs/` and `decisions.md`, which the script itself writes in between. Exempting the two notes files would save more gates, but a check that reads them could then miss an edit.

**Worth knowing**

- The script can't tell who ran `check`, because an agent's session marker doesn't name its role. The attempt therefore says `From: check`, not "the builder's check". A check you run yourself on the same unchanged tree counts too.
- I added one small figure, `from_check`, to the retrospective, to meet the constraint that these attempts are told apart.

**Nits**

- Taken: none.
- Left: 2026-12-24-26 (cost S). Its path, `tests/test_pull_request.py`, isn't one this design edits, and its theme is tests, not machine.

**Design notes**

- The notes' one decision, building this and the read-only slot change as two separate changes, is kept: the slot change is out of scope here.
- Their request to weigh the trust boundary first is answered under *Contracts touched* and in question 1.
- I found no disagreement with the intent, and the notes name no image or file.
