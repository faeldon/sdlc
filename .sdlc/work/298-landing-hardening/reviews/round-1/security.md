I found no exploitable problems in this change, so the verdict is a pass with no requested changes.

VERDICT: PASS

## Notes

**Trust boundaries the diff touches**
- **The approver's `decision.md`.** This is model output that `read_recover()` reads.
- **Two change-folder files a builder or resolver session can write.** These are `build/land-<k>.untracked` and `runs/unrecorded`.
- **The worktree during a train replay.** A conflicted path there could be a symlink.
- **Text shown to the person.** This covers the `rm --` suggestion and the refusal wording.

**What I checked, with STRIDE**
- **Tampering with `runs/unrecorded` (R4, R6).**
  - `_note_unrecorded()` adds the ledger line before writing the file. If the ledger can't take it, the file is still written, but unvouched. `unrecorded()` treats an unvouched note as a stop for every reply. Both cases fail closed.
  - If a session deletes one line, the file's text changes and no longer matches the ledger, so it stops as `UNRECORDED_FORGED`.
  - A session that deletes the whole file or puts back an older vouched copy is caught by `WATCHED`. I checked the order in `factory.py` `agent`:
    - `watched_texts()` is read before the session (line 6924).
    - `session_edits()` runs right after it (6928).
    - The script's own `_record_evidence()` write comes after both (6968).
  - So the script's own write never trips the watch, and a builder or resolver edit always does. Agents that judge have no Write tool, so they can't reach the file.
- **Tampering with `build/land-<k>.untracked` (R3).**
  - The list is written only after its ledger line, and never rewritten.
  - On `--commit`, a list the ledger doesn't vouch for counts as no list, so every untracked file is a stray and the commit is refused. This fails closed.
- **A replay writing through a symlink (R11).**
  - `_replay()` now refuses when:
    - either stage's mode is `120000`;
    - the worktree path is a symlink;
    - the train state was kept with no modes, as a pre-298 state is.
  - The replay runs as the rebase stops, before any agent runs. Git won't track a path under a symlinked directory, so a symlinked parent isn't a way around the check.
- **Denial of service through brace expansion (R9).**
  - `out` plus `todo` is checked after every expansion step, so the work stays around 256 paths for each piece. Even one large `{…}` list is bounded by the subject's own length.
  - `None` makes the subject cover nothing, and the refusal quotes it.
- **Wrapped `- RECOVER:` lines (R1).**
  - Unwrapping goes through the existing `factory.unwrapped()`, so the approver can do nothing new: a bare line was already accepted.
  - The recovery text only reaches the preview and the commit's `How to recover:`. It never reaches a shell.
- **The `rm --` suggestion.** It is now built with `shlex.join`, so a path holding spaces or shell characters is quoted correctly when the person pastes it.
- **No new dependencies.** `contextlib` and `shlex` are from the standard library. No secrets, and no destructive operation was added.

**Medium, Low and Info**
- **Low.** A `runs/unrecorded` left in an in-flight change from before this one isn't vouched. After the upgrade it becomes `UNRECORDED_FORGED`, a stop for every reply, until the person removes it. That fails safe, and the message says what to do. It is worth one line in the release notes.

- NIT: plugins/factory/scripts/landing.py:1202: the refusal now says "grep (ugrep)", which still names ugrep for a GNU or BSD grep user; "this grep option" would be neutral, as R13 intended {docs S low}

**Done well**
- Every new check fails closed: an unvouched list counts as strays, an unvouched note is a stop, and a state with no modes isn't replayed.
- The ledger line is always added before the file is written.
- The worktree status is read once (`_status_entries()`) and passed to the stray, sed-backup and staged-deletion checks, so they can't read different states.

**What I ran**
- The four changed test files, in the foreground: `pytest -q -n auto tests/test_evidence_record.py tests/test_factory_edits.py tests/test_land.py tests/test_train.py`. 414 passed and 1 was skipped.
- The gate record `build/round-1.gate.md` shows PASS (`./check.sh`, exit 0, tree unchanged).
