VERDICT: PASS

## Notes

The change only touches this repo's own test setup (`check.sh`, `tests/conftest.py`, the new `tests/static_gate.py`, guard tests and docs). Nothing in it ships to a host, and it adds no new dependency, network call, secret, or agent permission. I found nothing Critical, High or Medium.

**Where untrusted input could enter, and what it can reach**
- **`check.sh` arguments.** The new `here` value is built only from fixed text, chosen by flags the existing `case` has already checked. No caller value reaches a shell word, so nothing can be injected. The static step runs before the remote, and the `set -euo pipefail` ordering still holds: under `--remote`, a red static step ends in an explicit `exit 75`; otherwise `set -e` stops the script at it.
- **`conftest.py`, `pytest_ignore_collect`.** It compares a path against fixed test ids. It doesn't use the path to read, write or run anything. `--static` refuses `--round`, `--rest` and `--failed` with a usage error, so the selection modes can't be combined into an unexpected run.
- **Under `--remote`, a red static step exits 75.** No remote run starts, so no runner minutes are spent. The factory then runs the local gate, and its own static step fails the attempt. Spoofing: no gate record will say `Remote:` for a run that never happened, which keeps the record honest. Abuse: a change that makes its static step red only drops itself into the local gate, which is stricter. It can't skip any check. Every other non-zero exit from the static step (a `uv` failure, a usage error) also falls back to the local gate rather than passing.
- **The term scan (`test_nothing_in_the_repo_is_forbidden`) now also runs locally under `--remote`.** On failure it prints the offending repo line, and that text is already in a tracked file. It never prints the patterns in `.sdlc/terms.local`, so nothing new leaks into a gate record's tail. Running locally also means it uses the real `.sdlc/terms.local`, which a runner doesn't have. That makes the check stronger.
- **Guard subprocesses in `tests/test_static_gate.py`.** Each call passes a fixed argument list with no `shell=True`. It strips the `SDLC_*` and `PYTEST_*` variables, so a gate's red-record environment can't change what the child selects. It also passes `encoding="utf-8"`, as the Windows rule asks.

**Checked:** the full diff and the two new files; `check.sh`'s argument parsing and how the new step sits with the `--rest` and `--failed` exits; `decisions.md` (D1's 75 hand-back and D2's scope are both sensible defaults with no security cost); and `build/round-1.gate.md` (PASS, `Scope: round`, `./check.sh --round --remote`). I didn't run the gate.

**Done well:** the step fails closed. A red static step under `--remote` never counts as a pass and never runs the remote. The set's "no fixture" guard (`offenders()`) also refuses at collection time, so a scratch-repo or subprocess fixture can't be added to the pre-remote step without anyone seeing.
