VERDICT: CHANGES

The prefix design works for a plain or piped Bash call: with a real `claude` 2.1.346 and a fake local model, the command saw `SDLC_MACHINE_HELD=1` and the audit was quiet. A heredoc or a `<` redirect runs without its slot, and the first one turns per-command holds off.

- CHANGE: plugins/factory/scripts/factory.py:6988: a Bash call with a heredoc (`cat <<X … X`) or a stdin redirect (`cat < /etc/shells`) runs with no slot, so the audit writes the off-marker and per-command holds end for that `claude` version. Claude Code hands these as `eval '…' && pwd -P >| <file>`, with no `< /dev/null`, so `BASH_TOOL_RE` takes them for a hook or MCP launch and `_run_unheld()` runs them. R5 says each command holds its weight, and Verification 1 says no off-marker appears.
- CHANGE: plugins/factory/scripts/factory.py:7078: a host that sets `CLAUDE_CODE_SHELL_PREFIX` in a settings file's `env` doesn't get the fallback (D11, R1), because only `os.environ` is checked. The session takes per-command holds, the host's prefix replaces the factory's, the command runs unheld, and the audit turns holds off only afterwards.

## Notes

**What I ran**, one Bash call per case, trial on, `bypassPermissions`, through `agent_hold()` and `_claude()`:

| Case | Slot taken | Audit note |
|---|---|---|
| plain | yes | none |
| pipe | yes | none |
| heredoc | **no** | holds turned off |
| `<` redirect | **no** (by the script match and the note) | holds turned off |
| background | not observed; the call launched | none |
| host prefix in settings `env` | **no** (the host's wrapper ran) | holds turned off |
| `BASH_MAX_TIMEOUT_MS` in settings `env` | yes | none |

- **Timeout override:** in the last case the session saw `MAX=600000`. A host's settings `env` overrides the raised timeout, so a held command there can be cut short, against R7's intent. `bash_timeouts()` reads only the process environment. Fixing the second CHANGE by reading settings `env` could cover this too.
- **Tests:** the gate passed although real heredoc calls miss the match. The spec's Verification 2 and `notes.md` already ask for a real script as a fixture. The fix's test should include the no-`< /dev/null` shape.

**checks.md (read, not run)**
- "The feature map lists command-run": I expect exit 0, since the diff of `docs/FEATURES.md` adds the line in the form the check looks for.

**Gate**
- `build/round-2.gate.md` records PASS with `Scope: round`. I didn't rerun the suite.

**Not run**
- `auto` mode needs a real model.
- A paid factory build (Verification 1 to 4) is still the person's.

## Evidence

$ cd <path-to-clone> && uv run --group dev python /tmp/b363r2.mYUvFR/shapes.py "$PWD" /tmp/b363r2.mYUvFR
$ cd <path-to-clone> && uv run --group dev python /tmp/b363r2.mYUvFR/dump.py "$PWD" /tmp/b363r2.mYUvFR
$ git diff HEAD -- docs/FEATURES.md
