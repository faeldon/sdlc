VERDICT: PASS

The change does what the intent says. A blank line now ends a part, and a filed reply is redacted with the host's patterns.

## Notes
- **End-to-end path.** The intent is Tier 1 and names no command a person runs, so I ran the closest paths its own tests exercise.
  - `command_parts()` on a call with a blank line between steps splits it at the blank line, so `cd wt\n\npython3 x` gives `cd wt` and `python3 x`. This is the case the intent describes.
  - A heredoc body and a quoted string that contain blank lines stay whole.
  - The three new or extended tests pass. They cover the blank-line split, the reply filed redacted with its citation still matching its run and `forbidden_lines()` flagging a leftover match, and a reply with no pattern filed byte for byte.
- **Gate.** The gate record `build/round-2.gate.md` shows a green gate and a passing plugin validation. I did not rerun the gate or the full suite.
- **`checks.md`.** The change has no `checks.md`, so there are no acceptance checks to read.
- **Settled decisions.** D1 (redact every filed reply) and D2 (an intermittent git failure on the machine) are settled in `decisions.md`, and I did not raise either again. The code matches D1: `_host_redacted()` is applied where `cmd_agent` files a reply and in `cmd_defuse`.

## Evidence
```
$ uv run --group dev pytest -q -n 1 tests/test_evidence_record.py -k "blank_line or filed_redacted or no_host_pattern"
$ python3 -I -c "
import importlib.util as u
s=u.spec_from_file_location('e','plugins/factory/scripts/evidence.py');m=u.module_from_spec(s);s.loader.exec_module(m)
for c in ['cd wt\n\npython3 x','a\n\n\nb','cat <<E\nx\n\ny\nE\n\nz','echo \"a\n\nb\"\n\nls']: print(m.command_parts(c))"
```
