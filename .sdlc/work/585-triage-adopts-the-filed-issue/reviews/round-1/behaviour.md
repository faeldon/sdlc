VERDICT: PASS

## Notes
- `intent-leaves-its-own-issue-off-closes`: I expect it to pass. The sentence is present in `skills/intent/SKILL.md`, and my grep of it matched 1.
- `triage-says-it-adopts`: I expect it to pass. In `skills/triage/SKILL.md`, "held on that issue itself", "no second issue" and "labelled with its kind" each appear 3 times, and the check needs at least 3 of each.
- `reference-names-the-filed-issue`: I expect it to pass. In `docs/REFERENCE.md`, "held on that issue itself" and "no second issue" appear 3 times each (the check needs 2). "body is never read" and "kept below `<!-- sdlc:filed -->`" each appear once.
- `contributing-names-the-tracker-calls`: I expect it to pass. In `docs/CONTRIBUTING.md`, "- `issue(number)`:", "close=None, label=True)`" and "`keep_from`" each appear once.
- I ran none of the checks themselves. I only ran the greps their commands are built from.
- Nothing was left unrun, except the person's manual steps in the spec's Verification. Those need a real GitHub and a second account.

## Evidence
- **Gate record:** `build/round-1.gate.md` says `GATE: PASS` (attempt 1, `Scope: round`, exit 0). I did not run the gate again.
- **Spec's end-to-end path:** the spec names no command a person runs without GitHub. The closest path is the tests it names for R1–R13. I ran those, selected by name with `-k`, from `tests/test_register_github.py`, `test_archive.py`, `test_intake.py`, `test_factory_seed.py`, `test_autopilot.py` and `test_land.py`. The selection covered:
  - adoption, and the cases that open an issue of their own;
  - an adoption stopped part way;
  - reading an adopted issue as its seed, and a seed label with no entry;
  - telling the issue once;
  - intake never offering it again;
  - taking it up, sync and close keeping the filer's text, and a drop giving it back;
  - `closes:` leaving the change's own issue off;
  - the `filed` signal in the landing;
  - the file register still labelling `triaged`;
  - sync keeping the filer's title.
- **Result:** 25 passed in 16.9s, with `-n` set to my `SDLC_CPUS` share.
