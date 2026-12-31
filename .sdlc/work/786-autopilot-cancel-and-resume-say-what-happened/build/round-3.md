I've made both README fixes. The full `check` passed, and I edited nothing after it. This round changed only `plugins/factory/README.md`.

My first try reflowed whole paragraphs, which changed lines this change never touched and split `` `train --stop` `` across two lines. So I rebuilt the file from the branch's last commit and wrapped by hand only the lines this change touches.

- **Resume paragraph (~2031):** "A busy file no process holds stops nothing." is back right after "…and a later tick carries on." The new sentences, about the waiting cancel, the failed start and Windows, now come after it. The paragraph is wrapped within 100 columns.
- **Cancel text (~2182):** The original sentence about a crashed run is back as it was. The new cancel sentences follow it, wrapped to fit the file. I added the sentence you asked for: if a loop reads the cancel and ends the run within `CANCEL_WAIT`, `--cancel` reports the run as cancelled (`CANCEL_DONE`). It says "nothing cancelled" only of a run that ended for another reason.

No decisions raised, nothing in `notes.md`.

- UNTESTABLE: none

## Evidence

- `git diff plugins/factory/README.md | grep '^+' | awk 'length > 101'`: no added line runs past the wrap width. The diff is only the two hunks above.
- `factory.py check 786`: `Remote gate passed: run 52900992262`, `✔ Validation passed`.
