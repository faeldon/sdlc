The review passes: I found no Critical or High issues.

VERDICT: PASS

## Notes

**Trust boundaries the diff touches**
- **Where untrusted text gets in:** whatever the remote gate prints. That is the host's own `[commands] round_remote`, `land_remote` or `bisect_remote` command, which runs `tests/remote_gate.py` in this repo. New in this change, one line of that output is always written into the committed gate record, as `Fallback: <why>`, and also into the JSON's `why`. Before, it reached the record only if it fell inside the last 80 lines.
- **Information disclosure (the main risk, since the record goes public at close):** the line is filtered twice.
  - `remote_gate.py` runs every line it prints through `Gate.say()` → `redactor(mirror)`, which takes out the mirror's URLs, its `<owner>/<name>` and the runner's checkout path. The exception path (`type(error).__name__: error`) goes through `say` too.
  - `_gate_step()` then passes the reason through `_placeholders(…, root)` (factory.py:7569). That marks the clone, home and temp paths and the login name, and `_defused()` applies the repo's term scan.
  
  So the new line is held to the same rule as the tail. `test_a_fallbacks_reason_names_no_path_here` checks the path half. No new kind of data reaches the record: the same line could already show up in the tail.
- **Tampering or forged record lines:** `remote_reason()` takes one line from `output.splitlines()`. That also splits on `\r`, `\x85` and `\u2028`, so the remote's text can't add a second line to the record (for example a fake `Verdict:` or `Remote:`). `Fallback:` decides nothing. The verdict still comes only from the local run's exit (`decided` stays `None`), so the remote can't turn a fallback into a pass.
- **`gate.yml`:** adding `timeout-minutes: 4` to the playwright install step only shortens how long a run can take. It changes no permission, token, trigger or input. An install that times out still counts as a remote fault (75), never as a red build, as the spec's constraint requires.
- **Dependencies, secrets, auth, destructive operations:** nothing new. The diff adds no dependency, credential, `gh` call or deletion.

**Low / Info**
- `Gate.tail()` adds the last three lines of `gh`'s stderr to some reasons on separate lines (for example "the gate mirror's gate.yml couldn't be read"). `remote_reason()` keeps only the marker line, so those lines don't reach `Fallback:`. They can still appear in the tail, redacted as before. This loses some detail but exposes nothing, so it's not a security finding.

**What's done well:** the new line goes through `_placeholders()`, the same path as the tail, rather than a filter of its own. A test pins it.

**What I checked:** I read `intent.md` and the full diff (`factory.py`, `gate.yml`, `remote_gate.py`'s docstring, both test files), and in `tests/remote_gate.py` I read `run()`, `say()`, `redactor()`, `tail()` and `check_workflow()`. I also read `_placeholders()` in factory.py. The gate record `build/round-1.gate.md` shows `GATE: PASS` on `./check.sh`. I ran no tests.
