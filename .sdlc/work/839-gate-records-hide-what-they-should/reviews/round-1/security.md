I'm done reviewing: it passes, with no Critical or High findings.

VERDICT: PASS

## Notes

**Trust boundaries I checked.** The untrusted input here is what a gate command, an acceptance check or a busy gate prints. The change under review controls that output, and it reaches records that get committed, the landing's scan for text no record may keep (`forbidden_lines()`), `defuse`, and the bisect (`tests/failed_gate.py`). The redaction patterns come from the host's `[evidence] redact`. Both scripts read those from the base branch (`_redact_at()` in `sdlc.py`, `load_config()`/`evidence_redact()` in `factory.py`), so a change can't switch off its own records' redaction. Going through STRIDE:

- **Information disclosure** is the point of the change. Every place that cuts output to its last 80 lines now cleans the whole output before the cut: `_gate_step` (with `Fallback:`'s reason), `_accept_attempt` (with the `- problem:` lines), `cmd_gate` and `parking.busy_of`. `test_every_writer_of_command_output_cleans_it` lists them by searching the code for the 80-line cut, so a new writer can't skip the cleaner without failing the gate.
- **Tampering.** `defuse` now vouches for a rewritten record only when the ledger already vouched for the file as it stands, and the rewrite is deterministic: `cleaned_record()` only changes lines indented four spaces, `Fallback:` lines and `- problem:` lines. So output can't change a `Verdict:`, `Build:` or `Exit:` line, and `defuse` can't make a hand-edited record count as the script's. The ledger counts any version it ever vouched for, so putting back an older vouched version was already possible before this change. This adds no new way to do it.
- **Bisect integrity.** The old risk was that a half-hidden test id would match nothing, and the bisect would read that as a pass. `failed_gate.named()` and `_remote()` now treat an id holding `<redacted>` as naming nothing, so the whole check runs. That closes it. A test pins `HIDDEN` to `run_records.REDACTED`.
- **Denial of service.** The new `\A(?:(?!BEGIN).)*?END` shape is anchored at the start of the text, so it scans the text roughly once. The comparison `forbidden_lines()` runs on each record (difflib's `SequenceMatcher`) is bounded by the record's size, at most 80 lines per attempt.

**Medium and Low findings:**

- **Low:** a command that prints a bare `-----END … PRIVATE KEY-----` line hides everything before it in that output block. A change can already print nothing at all, and the verdict comes from the exit code, so this hides evidence without breaking any control. No fix needed; worth knowing when a record looks empty.
- **Low:** only the factory's landing runs the scan for older records. A change built by hand and closed through `sdlc close` never has its older `build/gate.md` scanned. The intent only promises this for a landing, so it's in line with the spec. Every new hand-gate record is cleaned.
- **Info:** the credential rule is a heuristic. It hides a value after a secret-like name, or a known token shape. A secret shown with no such name beside it (for example in pytest's assertion diff, `assert 'xyz…' == expected`) is kept. That was already true and is outside this change's scope.
- **Info:** on D1 (`runs/parked.md` left out of the older-record scan), I agree with the builder's default. Any park written from now on is cleaned, and an older one seldom survives to a landing.

**Done well:**
- The credential shapes now live in one place, `run_records.py`, and both scripts use it.
- Cleaning twice gives the same text as cleaning once. A host pattern never matches inside an existing `<redacted>` mark, because the text is split on the mark before the pattern runs.
- The `==` and `::` fixes are correct. Before, `[=:]` took the first `=` of `==` and left the value showing.
- The tests build every secret from parts, so no test file holds a credential whole.

**What I checked and ran:**
- Read the diffs of `run_records.py`, `sdlc.py`, `evidence.py`, `factory.py`, `parking.py`, `train.py` and `tests/failed_gate.py`, plus the new `tests/test_record_redaction.py`.
- Checked `vouched()` and `vouched_text()` to see what the ledger counts as the script's.
- Checked that the output of `_run_setup()` (the 300-character tail of `worktree_setup`) is only printed, never committed.
- Ran `tests/test_record_redaction.py`, `tests/test_failed_gate.py` and `tests/test_hand_gate.py` in the foreground: 133 passed.
- The gate record `build/round-1.gate.md` is green (`Scope: round`, exit 0). I didn't run the gate myself.
