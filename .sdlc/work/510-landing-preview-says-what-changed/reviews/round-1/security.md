VERDICT: PASS

- DECISION: [default: policy] Should `land-check --asking`'s write go on AGENTS.md's list of writes made before a WAIT? Assuming no, as the spec chose. The spec left this to the person ("a person may want it listed"), but no ledger line records it.
  - OPTION: leave it off the list — it is factory state in the git common dir, like the train state and the gate queue. It dirties no checkout and commits nothing, and no step reads it as a verdict. The downside is that a reader checking "what writes before a WAIT" can't find it in the map.
  - OPTION: list it beside the eight, as a ninth named exception — the map stays complete for anyone auditing writes made with no prompt. The cost is a longer list of exceptions, for a write that decides nothing.
  - WHY: what the yes approves stays the full `shown` (R5), and the record is only a way to read it, so it is no artifact write.

## Notes

**Trust boundaries and STRIDE.** The change adds one input: `sdlc-factory-land-shown.json` in the git common dir. It is read on every `land-check` and written only by `--asking`. Only the person's landing session or a same-user process can write it.

- **Tampering and spoofing.** A forged record can make an item the person never saw read as `unchanged`, or put arbitrary text (`asked`, `lines`, or the record's `batch` names in `left the batch`) into the preview's opening lines. It can never narrow what the yes approves:
  - `shown`, `question`, `details` and `typed` don't depend on the record (`land_blocks()` is computed first, and `land_shown()` joins the same blocks).
  - The text file holds the full terms.
  - The precondition is write access to the git common dir, which already lets a process forge the records ledger and vouched gate records, a stronger attack. The spec names this limit, so it isn't exploitable beyond what already exists. Info.
- **Elevation.** R7's refusal in `asking_refusal()` comes before any work, for `AGENT_SESSION_ENV` and for `autopilot_running()`. Like the existing guards, it stops accidental inheritance, not a same-user process that unsets the env on purpose. This is documented. Info.
- **Injection.** There is no new subprocess, shell or `eval`.
  - Names from the record reach only `change_root()` and `find_change()`, which make argv git calls and a path check that only reads (`names_change()` gates the branch).
  - Both file names are constants. `_write_atomic()` writes through `mkstemp` and `os.replace`, so a symlink planted at either name is replaced, not followed.
- **Repudiation.** The new Step 2 rerun self-approves when it reads `clear`. That is the same `clear` rule Step 1 already uses (recorded `by=auto`), so this is no new way around the question.
- **Denial of service.** Medium, a robustness bug against R8 ("never blocks the landing"):
  - In `read_shown()`'s `entry()`, `text(e.get("asked"))` is evaluated before the `isinstance(e, dict)` guard takes effect. A record such as `{"asked":"x","batch":[],"changes":{"a":"b"}}` raises `AttributeError` and fails `land-check` outright, both reading and asking.
  - A deeply nested JSON file raises `RecursionError`, which `except (OSError, ValueError)` doesn't catch.
  - So a damaged record can block every landing question until someone removes the file.
  - Fix: test `isinstance(e, dict)` first (`isinstance(e, dict) and text(e.get("asked")) and …`), and add `RecursionError` to the caught exceptions or wrap the shape check.
  - It isn't High because only a same-user process can write the file and deleting it recovers. The correctness reviewer may want it as a CHANGE against R8.
- **Information disclosure.** The text file copies the landing terms (change names, notes, findings) into `.git/`, which is never pushed or committed. No secrets are added beyond what `shown` already prints.

- NIT: plugins/factory/scripts/landing.py:965: in `read_shown()`'s `entry()`, the non-dict guard comes after `e.get`, so the wrong shape that R8 calls a warning raises instead {robustness S med}
- NIT: plugins/factory/skills/land/SKILL.md:193: the new sentences are joined onto one line of about 160 characters, unlike the wrapping around them {style S low}

**What is done well**
- The terms are built before the record is consulted and don't depend on it.
- The write happens only for an asked, non-clear, non-empty batch.
- The refusal comes first.
- An `OSError` on the write becomes a warning.
- The preview names the file only when it was written.

**What I checked**
- I read `intent.md`, `spec.md`, `decisions.md`, the whole diff, and the gate record (`build/round-1.gate.md`: PASS, `Scope: round`, exit 0).
- I read the helpers the change calls: `_write_atomic`, `_slot_dir`, `change_root`, `find_change`, `_preview_cut`, `autopilot_running`.
- I read the land skill's Steps 2 and 3 with the Read tool.
- Four of my Bash calls exited 75 because the machine's slots stayed short. The two retries that ran gave the diff and the files above. A later grep of the new tests in `tests/test_land.py` still didn't run, so I didn't read them, and I ran no tests myself.
- The verdict doesn't depend on those tests: the code paths it rests on are all in the diff I read.
