VERDICT: PASS

The README rework did what last round kept. I made no new findings.

- **Busy-lock sentence:** "A busy file no process holds stops nothing." now sits right after the sentence about a later tick carrying on. The cancel-file and Windows sentences follow it.
- **Rewrap:** none of the lines the diff adds runs past 100 characters. That covers the earlier ~166, ~137 and ~133-character lines.
- **CANCEL_DONE:** the cancel paragraph now says a loop that reads the cancel and ends the run within `CANCEL_WAIT` leaves the cancel saying the run is cancelled (`CANCEL_DONE`). It says `nothing cancelled` is only for a run that ended for another reason.

## Notes
- Done well: the README states the `cancelling` promise and the `CANCEL_DONE` case in one place, in the file's own wrapping.
- Ran no tests or commands beyond reading the README diff and measuring its line widths. The gate's record is the script's.
- The settled code points were not raised again.
