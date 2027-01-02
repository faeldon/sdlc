VERDICT: PASS

## Notes

This change has no Critical or High finding. It narrows the authorization model and does not widen it. One Low hardening point is raised below as a nit.

**Trust boundaries the diff touches**
- **The landing-question record** (`LAND_SHOWN`, in the git common dir). It is local state that the same user can write. This change makes its answer usable once: a person's begin marks it, and `asked_refusal()` and `way_refusal()` refuse a marked record. That closes the reuse the seed describes, where a second `train --begin --by person` ran days later with no new question.
  - A damaged mark fails closed: any value that is neither absent nor `null` counts as used, including `false`, `0` and `[]`.
  - The mark is written after every refusal and before the train state is first written. A write that fails refuses and moves nothing.
  - A crash between the mark and the state write leaves a used answer with no train. That costs one more question and never lands anything unasked, which is the right direction.
  - `--by auto` and `--by autopilot` never read or write the mark, so autopilot gains nothing here.
- **The approver's notes in `summary.md`.** They come from the landing commit's message (`commit_notes()`), and the approver agent wrote them, so they are model output. They are printed as Markdown list items, one line each, because `commit_notes()` splits on lines, so a note can't add a section of its own.
  - The whole text still goes through `factory._placeholders()` before the write, and R12's test pins it. The summary still names no machine and no host.
  - `git log -1 <sha>` takes a sha from `closes()`, not text a person typed, so nothing can be injected as an option.
- **The first landing's refusal wording.** The old words already offered `stage it with git add`, so the new words don't newly allow any landing. They only drop `remove`, which would have lost the round's reviewed edit.
  - A file staged this way still lands with the `unreviewed` signal and `unreviewed=1` on its `Sdlc-Landed` line. R15's test checks both. A batch can't pass itself with that signal, so the file never lands uncredited.
  - Whether the landing refuses is unchanged.

**Medium / Low**
- Low: `mark_shown()` checks only that `asked` still matches. It doesn't check whether another begin has marked the record since. `_train_begin()` takes no lock, so two person begins run at the same moment could both pass `asked_refusal()`. The second would then overwrite the first one's `train_began` and go ahead. By the same gap, the undo in the "every change left out" branch (`mark_shown(..., None)`) could erase another begin's mark. This needs two begins typed by the same user at once, and running two begins together is already possible without this change, so it isn't exploitable in any real sense.
  - Fix: when marking, refuse a record that `shown_used()` already says is used. When unmarking, drop the field only while `train_began` still equals this begin's `began`.

- NIT: plugins/factory/scripts/train.py:1132: `mark_shown()` re-reads the record but marks one that was marked meanwhile, and its undo clears whichever mark is there. Refuse to mark an already-used record, and unmark only while `train_began == began`, so two begins at once can't share one answer or clear each other's mark {robustness S med}

**What is done well**
- The mark's place in `_train_begin()` is chosen carefully: only git reads and dict work sit between it and the state's first write.
- `used_refusal()` names every change given, so a used record never reads as the "didn't ask about" refusal.
- A new `land-check --asking` builds a fresh dict, so a new question never inherits the mark, and a test pins this.

**What I checked and ran**
- I read the intent, the spec, `decisions.md` (the builder's D1 puts the helpers in `train.py`; it has no security bearing) and the round-1 gate record (PASS, `./check.sh --round --remote`).
- I read the diff of `train.py`, `landing.py`, `autopilot.py` and `train_driver.py`, and the new `test_land_base.py` tests. I also read `read_shown()`'s shape check, the start of `_train_begin()` and the order of its refusals, the summary's final `_placeholders()` pass, and `commit_notes()`.
- I ran the new one-use tests on their own, in the foreground with one core: `pytest tests/test_train.py -k "begins_one_train or used_record_covers or cant_mark or any_mark_reads or used_answer_holds or refused_before_its_train"`. 27 passed.
