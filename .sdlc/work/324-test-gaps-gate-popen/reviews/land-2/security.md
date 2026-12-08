VERDICT: PASS

## Notes

This change adds tests only. It touches no script, so it crosses no trust boundary. What I weighed is whether the tests guard the boundaries they pin, and whether they weaken any guard.

**Trust boundaries the tests pin:**
- **The records ledger (Tampering, Repudiation).** `test_gate_land_refuses_a_landing_record_it_didnt_write` hand-writes a `build/land-1.gate.md` with no ledger line, then runs `cmd_gate(..., land=True)`. It asserts four things:
  - the refusal names the record;
  - the host's `check` never runs (the marker file is absent);
  - the record's bytes are unchanged;
  - once the forged record is removed, the gate runs and the marker appears.

  That last step shows the refusal is the cause, not some other failure, so deleting `_unvouched_refusal()` from the `gate --land` path would now fail the suite. Its `check` command is `touch <tmp_path>/ran`, quoted with `json.dumps`, so it runs inside pytest's temporary directory and nothing escapes into a real repo.
- **The Windows scans (shell injection, mis-decoding).** `_subprocess_calls()` covers `run` and `Popen`, a strict superset of the old `run`-only matcher, so neither scan got looser. Every line the old scans flagged is still flagged. `test_a_popen_breaking_a_rule_is_caught` shows `shell=True` and text mode without `encoding=` being caught on `Popen`, both as `subprocess.Popen(...)` and as a bare `Popen(...)`, and it shows the compliant forms passing.

**Landing resolution.** `build/land-2.md` kept `_unlf_writes`'s current signature (`Path | str`) and left out a broader annotation from a commit that isn't part of this change. That's a typing choice with no security effect. 321's `.sdlc/round-tests.py` is now in `SCRIPTS`, so the wider scans cover one more script, which helps.

**Change artifacts (Information disclosure).** I searched the `.sdlc/work/324-…` records in the diff for tokens, keys, passwords, `ghp_`/`sk-` prefixes and home-directory paths. None found.

**What I checked:**
- Read `intent.md`, `build/land-2.md` and the full diff `4aad122a…HEAD`. Only `tests/test_land.py` and `tests/test_windows.py` change outside the change folder.
- Read `build/land-2.gate.md`: `./check.sh` passed (`GATE: PASS`, exit 0, tree unchanged).
- I ran no tests myself.

The change has no Critical, High or Medium findings and no nits.
