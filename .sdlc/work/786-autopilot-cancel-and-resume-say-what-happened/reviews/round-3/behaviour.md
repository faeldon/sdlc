Both checks should pass: the phrases match across the line breaks.

VERDICT: PASS

## Notes
- Check "Step 0 names --resume as the other way on for a stopped run": I expect it to pass. SKILL.md line 90 reads "Offer both ways on for a stopped run", and the `[[:space:]]+` pattern matches across the line wrap.
- Check "The skill recommends an allow rule naming resume.command exactly": I expect it to pass. Lines 224–225 contain "recommend an allow rule of their own naming `resume.command` exactly".
- Round 3's only reworked path is `plugins/factory/README.md`. Both kept changes are made:
  - "A busy file no process holds stops nothing." now follows "a later tick carries on." directly. It sits before the new Windows and cancel-file sentences.
  - The cancel paragraph is rewrapped. It now says that a loop which reads the cancel within `CANCEL_WAIT` leaves the cancel saying the run is cancelled (`CANCEL_DONE`). It says `nothing cancelled` applies only when the run ended for another reason.
- I raised no settled point again.
- I did not run the end-to-end path. Round 3 changed docs only, and I did not rerun the gate. The round-3 gate record is `build/round-3.gate.md`, PASS, `./check.sh --round --remote`, exit 0.

## Evidence
I diffed the base commit against the README. Only two hunks changed: the `--resume`/`--run` paragraph and the `--cancel` paragraph. The prose matches the code: `autopilot.py` defines `CANCEL_WAIT = 2.0`, `CANCEL_DONE` ("run {id} is cancelled: its loop read the cancel and ended it") and `CANCEL_ENDED` ("nothing cancelled: ... had ended ({reason})"). Lines 2253 and 2255 choose between the last two by the ended reason. I read `checks.md` and grepped SKILL.md for the two phrases the checks look for, and found both. The new README lines wrap at about 100 columns, in line with the rest of the file.
