ACCEPT: PASS

## Attempt 1

Held: The factory entry marks each weighed built-in keep: `tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -qF 'Overlaps: `tool:Workflow` (unevaluated), `cli:agents` (keep), `cli:stop` (keep), `flag:--bg` (keep), `tool:SendMessage` (keep), `tool:ListAgents` (keep), `tool:TaskStop` (keep), `tool:Monitor` (keep). Specified: `plugins/factory/README.md`.'` isn't read-only: `<` outside single quotes
Build: c0f78200ae9a4398
By: precheck

- held: The factory entry marks each weighed built-in keep: `tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -qF 'Overlaps: `tool:Workflow` (unevaluated), `cli:agents` (keep), `cli:stop` (keep), `flag:--bg` (keep), `tool:SendMessage` (keep), `tool:ListAgents` (keep), `tool:TaskStop` (keep), `tool:Monitor` (keep). Specified: `plugins/factory/README.md`.'` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: c0f78200ae9a4398

- The factory entry marks each weighed built-in keep: exit 0, passed, 0.0s
    (no output)
- The factory README says why it keeps its own call: exit 0, passed, 0.0s
    (no output)
- The evaluation ends with a keep verdict: exit 0, passed, 0.0s
    (no output)
